"""Rain a solid model down from the sky in mixed-size chunks (1x1x1 up to 3x3x3).

Unlike fall.py (one fixed cube size), this packs the model into a random mix of chunk sizes, so
fine 1-voxel "drops" fall among bigger 2- and 3-voxel chunks. Solid models are hollowed to a shell
first (--shell voxels thick): the inside is never seen and would only add thousands of pieces.
Each chunk becomes its own animated object that waits high above its spot, then drops with a
gravity ease-in and lands bottom-up across the model. Identical chunks share one model.

  python rain.py david_anim.vox david_rain.vox                       # 60 frames (2 s at 30 fps)
  python rain.py in.vox out.vox --object model --end 48 --mix 50,30,20

Writes a NEW file. The landed scene's surface matches the original voxel for voxel.
"""
import argparse, math, random
import numpy as np
from voxwrite import load_scene
from scenegraph import parse_t

GRAVITY_KEYS = (0.0, 0.35, 0.55, 0.72, 0.87, 1.0)        # height = 1 - t^2 (linear between keys)

def shell(solid, thick):
    """Voxels within `thick` 6-connected steps of the outside."""
    inner = solid.copy()
    for _ in range(thick):
        e = inner.copy()
        for ax in range(3):
            for d in (1, -1):
                s = np.roll(inner, d, axis=ax)
                idx = [slice(None)] * 3; idx[ax] = 0 if d == 1 else -1; s[tuple(idx)] = False
                e &= s
        inner = e
    return solid & ~inner

def pack(occ, mix, rng):
    """Greedy pack of occupied cells into chunks of edge 3/2/1 (weights `mix`).
    Returns a label grid (0 = empty) and the number of chunks."""
    lab = np.zeros(occ.shape, np.int32); n = 0
    sizes, weights = (3, 2, 1), mix
    for x, y, z in zip(*np.nonzero(occ)):               # x-major, then y, then z
        if lab[x, y, z]: continue
        s = rng.choices(sizes, weights)[0]
        n += 1
        box = (slice(x, x + s), slice(y, y + s), slice(z, z + s))
        free = occ[box] & (lab[box] == 0)
        lab[box][free] = n
    return lab, n

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('src'); p.add_argument('out')
    p.add_argument('--object', default=None, help='name of the object to rain in (default: the first model)')
    p.add_argument('--mix', default='50,30,20', help='weights for choosing 3/2/1 chunks (default 50,30,20)')
    p.add_argument('--shell', type=int, default=2, help='keep this many voxels below the surface (0 = keep solid)')
    p.add_argument('--first', type=int, default=20, help='frame of the first landings')
    p.add_argument('--end', type=int, default=60, help='frame of the last landing')
    p.add_argument('--jitter', type=int, default=8, help='random landing spread per chunk (frames)')
    p.add_argument('--clear', type=float, default=150, help='chunks start at least this far above the model top')
    p.add_argument('--drop-jitter', type=float, default=250, help='extra random start height')
    p.add_argument('--fall', type=float, default=12, help='frames to fall 250 voxels (longer drops take longer)')
    p.add_argument('--seed', type=int, default=7)
    a = p.parse_args()
    rng = random.Random(a.seed)
    mix = [float(v) for v in a.mix.split(',')]

    sc = load_scene(a.src)
    trns = [nd for nd in sc.nodes if nd['type'] == 'nTRN' and sc.nodes[nd['child']]['type'] == 'nSHP']
    if a.object: trns = [nd for nd in trns if nd['attrs'].get('_name') == a.object]
    if not trns: raise SystemExit('no such object')
    node = trns[0]; shp = sc.nodes[node['child']]; mid = shp['models'][0][0]
    (Sx, Sy, Sz), vox = sc.models[mid]
    V = np.asarray(vox, np.int64)
    col = np.zeros((Sx, Sy, Sz), np.uint8); col[V[:, 0], V[:, 1], V[:, 2]] = V[:, 3]
    solid = col > 0
    occ = shell(solid, a.shell) if a.shell else solid
    lab, n = pack(occ, mix, rng)

    # gather each chunk's voxels
    xs, ys, zs = np.nonzero(lab); L = lab[xs, ys, zs]; o = np.argsort(L, kind='stable')
    xs, ys, zs, L = xs[o], ys[o], zs[o], L[o]
    cuts = np.flatnonzero(np.diff(L)) + 1
    groups = np.split(np.arange(len(L)), cuts)

    zlo, zhi = int(zs.min()), int(zs.max())
    sc.models[mid] = None                              # slot reused below
    model_of = {}; kids = []; last = 0; sizes = {1: 0, 2: 0, 3: 0}
    for g in groups:
        x, y, z = xs[g], ys[g], zs[g]
        x0, y0, z0 = x.min(), y.min(), z.min()
        sx, sy, sz = x.max() - x0 + 1, y.max() - y0 + 1, z.max() - z0 + 1
        sizes[max(sx, sy, sz)] += 1
        local = np.stack([x - x0, y - y0, z - z0, col[x, y, z]], 1).astype(np.uint8)
        local = local[np.lexsort(local[:, :3].T[::-1])]
        key = (sx, sy, sz, local.tobytes())
        if key not in model_of:
            if sc.models[mid] is None: sc.models[mid] = ((int(sx), int(sy), int(sz)), local); model_of[key] = mid
            else: model_of[key] = sc.add_model((int(sx), int(sy), int(sz)), local)
        m = model_of[key]
        off = np.array([x0 + sx // 2 - Sx // 2, y0 + sy // 2 - Sy // 2, z0 + sz // 2 - Sz // 2])

        # bottom-up landing with jitter; start above the whole model
        cz = (z0 + z.max()) / 2
        land = a.first + int((cz - zlo) / max(1, zhi - zlo) * (a.end - a.jitter - a.first)) + rng.randint(0, a.jitter)
        h = (zhi - z0) + a.clear + rng.uniform(0, a.drop_jitter)
        fall = max(5, round(a.fall * math.sqrt(h / 250)))
        start = max(1, land - fall)
        pos = lambda k: f'{int(off[0])} {int(off[1])} {int(off[2] + round(k))}'
        frames = [{'_f': '0', '_t': pos(h)}]; lf = 0
        for t in GRAVITY_KEYS:
            f = start + round(t * (land - start))
            if f <= lf: continue
            frames.append({'_f': str(f), '_t': pos(h * (1 - t * t))}); lf = f
        last = max(last, land)
        kids.append(sc.trn(sc.shp([(m, {})]), layer=node['layer'], frames=frames, attrs={'_frm_t': pos(0)}))
    node['child'] = sc.grp(kids)
    sc.save(a.out, a.src)
    print(f'{a.out}: {n} chunks (3-edge {sizes[3]}, 2-edge {sizes[2]}, 1-voxel {sizes[1]}), '
          f'{len(model_of)} unique models, {int(occ.sum())} of {int(solid.sum())} voxels kept, last landing frame {last}')

if __name__ == '__main__':
    main()
