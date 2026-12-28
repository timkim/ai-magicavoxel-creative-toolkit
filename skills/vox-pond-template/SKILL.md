---
name: "vox-pond-template"
description: "Use when starting a new MagicaVoxel scene from Tim's pond template (pond_anim.vox): its render, lighting, camera, layers and material palette, with new content swapped in."
---

# Pond template: new scenes with the pond's look

pond_anim.vox is Tim's magnum opus, converted to native flipbook animation. Use it as the **donor** for a new scene: keep everything that makes the look and replace the objects.

**Template file:** `pond_anim.vox` in Tim's shared `claude vox` folder. Stage it with the device tools, then build in the workspace. Never modify the template. Write a new `<scene>.vox`, and deliver it as a download or to the folder he names.

Use the voxtools from github.com/timkim/ai-magicavoxel-creative-toolkit (`voxtools/`). Follow the `magicavoxel-vox` skill for the format rules: depth-first node order, flipbook `_loop`/`_f`, and the 256-per-axis model cap.

## What the template carries
Save with `Scene.save(out, donor='pond_anim.vox')`. That copies these from the template:

**Render settings (rOBJ)**
- Riverbank HDRI `monbachtal_riverbank_4k.hdr` at 0.72. It must be in MagicaVoxel's `ibl` folder on the rendering PC.
- Warm sun: `229 187 240`, intensity 0.77, angle 64/42, area 0.21. Plus a white uniform light at 0.7.
- Sky: atmosphere ray 0.8 / mie 0.72.
- Bounces 10/10/10, energy 3.
- Lens 60° with aperture 1 (depth of field). Film: exposure 1.3, vignette 0.2, ACES.
- Bloom: mix 0.82, scale 0.65, aspect 0.42.
- Background `86 98 110`, ground `108 179 230`, edge colour `97 128 146`.

**Cameras (rCAM)**
- Perspective, pitch about -56°, yaw about 357.6 (file units), radius about 220-240, fov 45.
- Slot 0 is aimed at the pond's focus (-13, 27, 54). Re-aim `_focus`/`_radius` for the new content's centre and size by passing a replacement rCAM. Keep the angle so the shot reads like the pond.

**Layers (LAYR)**
- 0 main struc, 1 water, 2 stone tiles, 3 waterfall, 4 greenery, 5 fish, 6 mound, 7 light, 8 furniture, 9 lily, 31 hidden backup.
- Put new objects on the layer for their role. Rename layers by passing replacement LAYR content when the roles differ. Keep the backup layer hidden.

**Palette and materials (RGBA + MATL)**
- New content gets the pond's materials by using these colour indices:

| Indices | Colours | Material | Use for |
|---|---|---|---|
| 1, 2 | cyan `#3bdbea`, pink `#eebdff` | emit 0.43 (flux 1 / 2) | coloured light spheres |
| 9-12, 16 | light greys | soft SSS (blend a0.11 r0.83) | stone, paths |
| 17-20, 25-28, 33-36, 41-44 | slate `#3e444e`..`#545d69` (4 ramps) | soft SSS | dark stone, tiles, cliffs |
| 45-48 | reds `#d8605d`..`#902f2d` | SSS (a0.05) | red flowers, accents |
| 68-72 | wood `#e9d0b8`..`#885e49` | SSS | furniture, wood |
| 78-79, 85 | deep greens | diffuse | dark foliage |
| 84 | moss green | media scatter a0.74 | moss and soil fuzz |
| 86-88, 92-96, 204-208 | green ramps | SSS (a0.05) | leaves, grass, plants |
| 126-128 | dark browns | SSS | earth mound |
| 141, 144 | koi pink and red | diffuse | fish |
| 148-152 | pinks | diffuse/SSS | blossoms, lotus |
| 174, 175, 184, 188-190, 196 | blues `#1c95ff`..`#a3ded8` | glass a0.43-0.89, rough 0.03-0.1 | water layers, glass |
| 187 | pale `#d0e8f1` | blend scatter a0.26 | foam, mist |
| 222-224, 232 | yellows, amber | SSS | flowers, lanterns |
| 252 | white | diffuse | highlights, eyes |

- **Free slots for new colours:** 3-8, 13-15, 21-24, 29-32, 37-40, 49-67, 73-77, 80-83, 89-91, 97-125, 129-140, 142-143, 145-147, 153-173, 176-183, 185-186, 191-195, 197-203, 209-221, 225-231, 233-251, 253-255.
- Put a new colour in a free slot and give it the MATL of the closest role above. Copy that index's dict and change only the id. Patch RGBA and MATL through `save(..., replace={...})`, or write the chunks yourself.
- Keep ramps contiguous (4-5 shades), like the pond.
- Keep each new material group, such as terrain, on its own block of slots so its material can be retuned in one place.
- When importing an asset from Tim's asset library, remap each of its colours to the nearest template ramp with the same role. Only use a free slot when no ramp fits, for example a building's own colours.

## The pond's building method (use it for new content)
1. **Blockout first.** Rough single-colour shapes on a hidden backup layer, then the detailed versions on the role layers.
2. **Parts bin, then place.** Make a few variants of each prop (rocks, plants, fish) and instance them with 90/180/270° z-rotations (`_r` 17/52/33). The pond reuses one plant model 24 times. Instance a model rather than copying it.
3. **Tiles for big surfaces.** Build ground, stone surrounds and waterfalls from 60³ tiles.
4. **Lights as objects.** Keep or move the two emissive spheres on layer 7 (a 40³ cyan sphere at `0 109 222`, a 20³ pink sphere at `105 7 122`) so they sit above and to one side of the new focus. They tint the scene.
5. **Animation as flipbooks** (`_loop 1`, first model repeated at `_f = L`). Each loop has its own length, independent of the 30-frame total. The pond uses: fish 30, waves 7, lilies 9 (keys every 2 frames), water 3.
6. Use the materials from the palette table; don't invent new material settings unless a role is missing.

## Starting a scene
Load the template, keep only the light spheres, and add new content under the root group:

```python
from voxwrite import load_scene
sc = load_scene('pond_anim.vox')
root = sc.nodes[sc.nodes[0]['child']]
root['children'] = [c for c in root['children'] if sc.nodes[c]['layer'] == 7]   # keep the two lights
# add models/nodes with sc.add_model / sc.trn / sc.grp / sc.shp, append their nTRNs to root['children']
sc.save('new_scene.vox', donor='pond_anim.vox')   # renumbers and drops the pond's objects; copies the look
```

Dropped pond models stay in `sc.models` until saved. Rebuild `sc.models` with only the referenced ids, remapped in the nSHPs, so the file doesn't carry the pond's 195 models.

## Checks before handing over
- Every voxel colour is either a template ramp or a new slot with a copied MATL. List any new slots used.
- Camera slot 0 frames the new content. Preview it with `vox_preview.py` from the camera's eye position.
- Tim renders at 1080×1920 portrait, so frame for that.
- Give Tim a checklist: opens in scene view; lights tint the scene; materials look like the pond (soft stone, glassy water); flipbooks loop; IBL found (no black sky).