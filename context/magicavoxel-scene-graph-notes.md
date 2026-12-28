# MagicaVoxel scene graph notes (Sept 2026)

Early findings from baking native animation into `.vox` files by patching the scene graph by hand. This work led
to the rules now written up in the [`magicavoxel-vox` skill](../skills/magicavoxel-vox/SKILL.md), which
supersedes these notes where they differ: in particular, the "silently missing subtree" below turned out to be
the node-order rule (rule 1 in the skill), and node count is not the limit.

## Goal

Polished, format-native animations that work inside MagicaVoxel itself, not only preview visualisations. Tim
works at a low level with chunk structures, byte offsets and scene graph node hierarchies.

## The problem that started it

A "falling from the sky to assemble" animation for the "firestation" group in `parrots.vox`. Three approaches:

1. A whole-model `nTRN` keyframe: a rigid single-piece fall, too coarse.
2. Per voxel: 24,200 individual 1×1×1 models, each with its own `nTRN`/`nSHP` (about 48,401 new nodes).
   Structurally valid, but the firestation subtree was completely absent in MagicaVoxel.
3. Clustered 3×3×3 blocks: about 2,551 nodes, with the same silent result.

Both files passed byte-level verification. The firestation was absent, not mispositioned or off camera, and
frame-zero positioning was ruled out. New `SIZE`/`XYZI` pairs had been appended after the original 24 models,
`MAIN`'s size field updated, and the firestation `nTRN`'s `child_id` patched in place to point at a new group.

## Findings

- MagicaVoxel can silently ignore subtrees that fail its validation, without an error. Byte-level validity is
  necessary but not sufficient.
- Patching a `child_id` in place and appending nodes at the end is what breaks it: nodes must be in depth-first
  order with sequential ids (see the skill). Load the scene, edit it in memory and re-serialise.
- A Three.js HTML preview (instanced meshes, an eased gravity fall with a bottom-up stagger) is useful for
  checking visual intent before committing to native format work.
- `commandandconquer.vox` was the reference for working native animation: keyframed `nTRN` translations and
  rotations, and `nSHP` flipbook frame swapping.

Files in scope at the time: `pool.vox`, `parrots.vox`, `commandandconquer.vox`.
