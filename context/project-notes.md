# Project notes: voxel art and Magic Mirror

What Tim has told Claude about these projects, in his own decisions and preferences. Dates are when it came up.

## Voxel art

- Tim wrote his own camera animation tool, [MagicaVoxel-Animation-Script](https://github.com/timkim/MagicaVoxel-Animation-Script): Python scripts that drive MagicaVoxel to animate the camera for renders.
- He always renders at 1080×1920 (portrait), for mobile.
- In MagicaVoxel's Render sampling settings he almost always turns on MIS-Reflect, MIS-Scatter and TR-Shadow. His usual values are Diffuse 10, Specular 10, Scatter 10, Energy 3. His exposure is usually around 2.
- He keeps all his `.vox` files in a shared folder called "Claude vox".
- He considers `pond.vox` (a koi pond scene, built blockout-first) his magnum opus.
- His older scenes predate MagicaVoxel's native animation: he animated by toggling objects on and off, each named with its frame number (a 30-frame scene, with small loops such as water repeating). He wants such scenes converted into clean files using native animation.
- `pond_anim.vox` (the pond converted to native animation) is the template for new scenes: its render, lighting, camera and materials, with the content swapped.
- He is building a SimCity-inspired asset library (`simcity_v2.vox`) and wants terrain colours kept on their own palette block, separate from building colours, so their materials are easy to change.
- Nov 2026: started an asset library from all his own voxel art: each object saved as its own `.vox` (a character's components together in one file), grouped into broad category folders such as animals, characters, plants and buildings.
- Nov 2026: finds that library too noisy (older models give mixed results). For new template-based scenes he wants the library assets left out and only `pond_anim.vox` used.
- Dec 2026: sees the ideal way to make new scenes as importing his own past work into an assets sheet to build from, for control. Culling the library is on his backlog.
- Dec 2026: models by hand less now; more into making the animations he has always wanted to make.
- Dec 2026: has publicly posted most of the voxel pieces made with Claude (original city fall, large city fall, crab surf scene, cartoon head rocket sparkles, arcadia missile shooting, David scene, cozy Christmas scene, orb water scene). The rest were experiments.
- Rule for the toolkit: put huge numbers of sub-objects under one parent object so they don't blow up the UI.

## This toolkit repository

- `ai-magicavoxel-creative-toolkit` is public (MIT) and holds his AI skills, scripts and related tools for sharing. Anything tied to his own computer (paths, personal details) stays out of it.
- It is also where shareable Magic Mirror pieces go, such as the one-click Claude connector (`magic-mirror/magic-mirror.mcpb`).

## Magic Mirror

Magic Mirror is Tim's own MagicaVoxel viewer, editor and renderer; Magic Prism is the path tracer and render farm underneath it. Repository: [timkim/magic-mirror](https://github.com/timkim/magic-mirror).

### Direction

- First priority is matching MagicaVoxel's look, with room in the UI and code to add features; then stability and render speed. Also: bigger scenes, animation, and rendering across several PCs.
- Nov 2026: browser performance (stuttering on big scenes) made him wary of the web for high-performance rendering. He decided to move to a native Rust app and keep the render farm as a feature.
- Dec 2026: decided to move all of Magic Mirror to Rust and drop the web app and the public website. The move was staged: prove the Rust renderer against the MagicaVoxel references first, delete the web app last. The web app and the Cloudflare connector were removed from the repository in Dec 2026.
- He wants the UI (an After Effects-style timeline with camera and layer rows) to keep very large object counts in mind.
- He does not want sound on farm videos.
- He wants the version bumped as features are added.
- Any presentation of the project should sound grateful to MagicaVoxel: made by one person, free, with years of free support, "a gift to the community".

### Claude and the app

- His actual workflow is Claude desktop with Magic Mirror open beside it: Claude makes the `.vox` files (it has his skills and memory) and he opens them in Magic Mirror.
- Dec 2026: the in-app AI assistant panel was removed. Claude desktop drives the open app through its local tools, and the panel was replaced by a Photoshop-style History panel showing his actions and the AI's, with stepping backwards and forwards. He finds built-in assistants in most apps underpowered next to the desktop app.
- Connecting Claude desktop to Magic Mirror should be a one-click install, because he wants to share it with other people eventually.
- The README should lead with how to use Magic Mirror with Claude; documents that aren't for users go in subfolders.

### Design decisions

- The app always opens in Model mode, not Render.
- Exposure matches MagicaVoxel's scale.
- Output allows any size beyond the presets; exports are always at 100%.
- Object positions beyond MagicaVoxel's limit are allowed.
- A new scene's default model is a 40×40×40 cube filled with the palette's first colour.
- All render settings are saved into the `.vox`, and his usual sampling values are the app's defaults.
- Palette switcher (Dec 2026): pre-loaded Lospec palettes (PICO-8, Resurrect 64, Sweetie 16, mulfok32) plus palette file import. Switching recolours the scene to the nearest colours and clears the other slots to neutral dark, so the new palette is easy to see.
- Resizing a model adds the space from the centre, not at the end.
- Render options added in Dec 2026 (0.23 to 0.26): voxel shapes including marching cubes and clay with every material, bokeh shape, panorama camera, firefly clamp, motion blur, transparent background and render passes, per-object render flags, grid lines, outlines, toon shading, pixel-art output, and lens and film finishing.

### Shelved or undecided

- Colour animation (colours blending into other colours over time): shelved; how it fits the palette system is undecided.
- The phone status page: the web app's cloud reporting was only a stub and was left out of the Rust port; it may come back.
- A split-screen process video showing the workflow: under consideration.

### Testing

- He tests releases with a checklist doc (Pass, Fail or Change it, plus notes, per row); a snapshot is in [magic-mirror-test-checklist.md](magic-mirror-test-checklist.md).
- Reworking that doc (an Open table of unresolved items, an Archive tab for old versions, a repeated quick regression set) is deferred until he has done a good amount of UI testing.
