---
name: "vox-legacy-anim-to-flipbook"
description: "Use when converting an old MagicaVoxel scene animated by hiding and showing numbered copies (e.g. 'fish 1'..'fish 30') into native looping flipbooks."
---

# Convert legacy toggle animation to native flipbooks

Before MagicaVoxel had animation, Tim animated scenes by toggling objects on and off. pond.vox (Nov 2021) is the reference example.

## The legacy convention
- Every frame of an animated thing is its own object, named `<base> <n>`. For example `fish 1`..`fish 30`, or `wave 1`, `wave 3`, `wave 5`, `wave 7`.
- `n` is the **1-based frame** where that copy appears. It stays visible until the next numbered copy.
- Each set loops on its own, independent of the 30-frame total. The loop length is the highest `n` (so wave = 7, lilies = 9, fish = 30).
- All copies but one are `_hidden` in the editor.
- All copies of a set share the same transform and layer. Each copy is a separate model.

## Conversion
For each set with 2+ copies under the same parent group and layer:
1. Keep the first copy's nTRN. Rename it to `<base>` and drop `_hidden`.
2. Make its nSHP a flipbook with attrs `{'_loop': '1'}` and models `[(model_of_copy_n, {'_f': n-1}) ...]` sorted by n.
3. Repeat the first model at `_f = L` (the loop length) so the loop is seamless.
4. Remove the other copies from the parent group's children.
5. Save with `voxwrite.Scene.save(out, donor=src)`. This renumbers nodes depth-first, drops the removed nodes, and copies palette, materials, layers, render settings and cameras.

Skip and report any set whose copies have different `_t`/`_r`, or that is already animated.

Use the voxtools from github.com/timkim/ai-magicavoxel-creative-toolkit (`voxtools/`). Run this script:

```python
"""python legacy_to_flipbook.py in.vox out.vox [--loop base=L ...]"""
import re, argparse
from collections import defaultdict
from voxwrite import load_scene

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--loop', action='append', default=[], help='base=L to override a set\'s loop length')
a = ap.parse_args()
override = {k: int(v) for k, v in (s.split('=') for s in a.loop)}

sc = load_scene(a.src)
parent = {c: nd['id'] for nd in sc.nodes if nd['type'] == 'nGRP' for c in nd['children']}
pat = re.compile(r'^(.*\S)\s+(\d+)$')
sets = defaultdict(list)
for nd in sc.nodes:
    if nd['type'] != 'nTRN': continue
    m = pat.match(nd['attrs'].get('_name', ''))
    if m and sc.nodes[nd['child']]['type'] == 'nSHP':
        sets[(m.group(1), parent.get(nd['id']), nd['layer'])].append((int(m.group(2)), nd['id']))

for (base, par, layer), items in sorted(sets.items()):
    if len(items) < 2: continue
    items.sort()
    f0 = [sc.nodes[t]['frames'][0] for _, t in items]
    if len({(f.get('_t'), f.get('_r')) for f in f0}) != 1:
        print(f'SKIPPED {base}: copies have different transforms'); continue
    if any(len(sc.nodes[t]['frames']) > 1 or len(sc.nodes[sc.nodes[t]['child']]['models']) > 1 for _, t in items):
        print(f'SKIPPED {base}: already animated'); continue
    L = override.get(base, items[-1][0])
    keep = items[0][1]
    models = [(sc.nodes[sc.nodes[t]['child']]['models'][0][0], {'_f': str(n - 1)}) for n, t in items]
    models.append((models[0][0], {'_f': str(L)}))
    shp = sc.nodes[sc.nodes[keep]['child']]
    shp['models'] = models; shp['attrs'] = {'_loop': '1'}
    at = sc.nodes[keep]['attrs']; at['_name'] = base; at.pop('_hidden', None)
    drop = {t for _, t in items if t != keep}
    g = sc.nodes[par]; g['children'] = [c for c in g['children'] if c not in drop]
    print(f'{base}: {len(items)} copies -> keys {[n - 1 for n, _ in items]}, loops every {L}')

sc.save(a.out, a.src)
```

## Before converting
- Never overwrite the original. Write `<name>_anim.vox`.
- List the detected sets, their keyframes and their loop lengths for Tim before or with the result. Loop lengths are inferred from the highest number, and a set can be ambiguous (in pond.vox, `water` had only copies 1-3 while `wave` ran 7). Use `--loop base=L` when Tim gives a different length.
- A static object whose name happens to end in a number with no siblings is left alone, because sets need 2+ copies.

## Verifying
- Old files can have sequential node ids that are not depth-first (pond.vox lists root children in reverse), so a byte-for-byte round-trip check fails even when nothing changed. Instead, compare the objects in outliner order: walk the tree and record name, hidden, layer, world transform and model hash for each object.
  - Every non-set object must be identical and in the same order.
  - For each set, the flipbook model at `_f = n-1` must equal the old copy `n`, with the same transform and layer.
- Then give Tim a checklist for MagicaVoxel:
  - [ ] Each set shows as one object in scene view.
  - [ ] With the timeline at 0-30, each set loops without a jump.
  - [ ] Hidden backup layers are still hidden.