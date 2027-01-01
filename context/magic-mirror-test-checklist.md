# Magic Mirror — test checklist

> Exported from the working doc on 2027-01-01. The live copy is a Claude doc; this file is a snapshot.

Nov 30, 2026 · @Tim

Each release gets a section of checks: do the step, set Result, and write what you saw in Notes when it isn't a clean pass. Newest release first.

- **Pass**: it did what Expected says.
- **Fail**: it didn't. In the app, open Log → Report a bug… so the report carries the state and log, and put the report's name in Notes.
- **Change it**: it works, but you want it different. Say how in Notes.
- Tell me when a section is filled in; I'll read the Fail and Change it rows first.

Test files: any .vox works; `nest.vox`-style scenes (a floor with an object inside its box) and `sparks_fireworks_spin_lights.vox` cover most checks.

## 0.18.2–0.18.3 — Farm output folders, HDR sky saved with the scene

Claude checked the HDR reopen in the app here and the farm folder with the automated test. The file dialog can't open on Claude's machine, so picking the HDR still needs your PC.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| HDR survives a reopen | Open a scene, Sky: HDR image, Open HDR…, pick one, Ctrl+S, close, reopen | Sky is the same HDR image, with its name next to Open HDR… | Not tried | Your report |
| Scene and skies moved | Move the scene and its HDR folder together to another folder, reopen | HDR still found | Not tried | Found relative to the scene first |
| HDR missing | Rename the HDR file, reopen | Status bar names the missing file; sky falls back until you open one | Not tried |  |
| Picking a new HDR | Open a scene with an HDR sky, pick a different HDR | Scene shows unsaved changes | Not tried |  |
| Farm output folder | Run a farm job with an HDR sky | Job folder has frames, stats and job.json only; no scene.vox or sky.hdr | Not tried | Only the controller PC needs 0.18.2 |

## 0.26.2 — How to get ffmpeg when it's missing

Built and tested in the cloud with no window, on Linux, where ffmpeg is installed: the automated tests pass and videos are made as before. The note itself has not been seen by anyone, and nothing here has run on Windows: how it looks, whether it fits the panel, the Copy button and the winget command are all yours to check. ffmpeg stays your own install; Magic Mirror does not ship it. The renderer did not change, so farm PCs can stay on 0.26.0.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| With ffmpeg installed | On a PC that has ffmpeg, open a scene and open the Output section and the farm panel | No note about ffmpeg in either place | Not tried |  |
| Videos as before | Same PC: Render animation on a short range | Frames and an MP4, as in 0.26.1 | Not tried |  |
| Note without ffmpeg | On a PC without ffmpeg (or rename ffmpeg.exe for a moment), open the Output section and the farm panel | A small grey note under the export size and under Start the farm: you get the frames, not the MP4, with `winget install ffmpeg` and a Copy button. It wraps and does not widen the panel | Not tried | Never seen on a screen |
| Copy | Click Copy, paste into PowerShell | `winget install ffmpeg` is pasted | Not tried |  |
| Message after a render | Without ffmpeg, Render animation on a short range | Frames are saved; the message ends with: no video, run "winget install ffmpeg" in PowerShell, then restart Magic Mirror | Not tried | The farm log says the same when a job finishes |
| After installing | Run the command, restart Magic Mirror, render again | The note is gone and the MP4 is made | Not tried | The app must be restarted to see a new install |

## 0.26.1 — Brush strokes keep up with the mouse

Built and tested in the cloud with no window: the stroke logic is covered by automated tests (a drag fed in as mouse positions leaves an unbroken line), and all app and renderer tests pass. How it feels, the shorter delay and the speed on your graphics card have not been seen by anyone. The renderer did not change, so farm PCs can stay on 0.26.0.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Quick erase | New scene, double-click the cube, Voxel brush size 1, Erase, drag quickly across the top | One unbroken line of removed voxels, no gaps, however fast | Not tried | Your report |
| Beside MagicaVoxel | Do the same drag in MagicaVoxel and here | It feels as continuous and as quick to follow | Not tried | Say what still differs |
| Quick Attach and Paint | Same drag with Attach, then Paint | An unbroken line each time; Attach adds one layer | Not tried |  |
| One layer per stroke | Erase, scrub back and forth over the same place without letting go | Only the top layer goes; let go and drag again for the next | Not tried | Changed: it used to dig deeper where the mouse lingered. Change it if you want that back |
| Start and end | Press on one voxel, flick, let go over another | Both the voxel pressed and the one let go over are changed | Not tried |  |
| From off the model | Press beside the model, drag across it | The stroke starts where the pointer first meets the model | Not tried |  |
| Big brush | Voxel brush size 16, round, 3D, drag quickly | A continuous trench, no stutter | Not tried |  |
| Pattern brush | Ctrl+C a few voxels, Ctrl+V, drag across a face | Stamps all along the way | Not tried |  |
| Select brush | Select (S), Brush, drag; then Ctrl + drag | Every voxel along the way is selected; Ctrl takes away along the way | Not tried | It used to keep only the last spot |
| Box, Face, Geometry | Drag each out with Attach and Erase | The same shapes as before, following the pointer more closely | Not tried |  |
| Transform | Select some voxels, Transform, drag: Move, Scale, Rotate | As before, following the pointer more closely | Not tried |  |
| Mirror and Repeat along | Mirror X on, then Repeat along Z, drag quickly | Mirrored and repeated strokes with no gaps | Not tried |  |
| Surface | Voxel brush, Surface, size 5, drag with Attach and Erase | One layer added or peeled along the way | Not tried |  |
| Undo | Make one long stroke, Ctrl+Z | The whole stroke goes in one step | Not tried |  |
| Big model | Resize the cube to 126, then 256, Fill, erase with a quick drag | Still smooth; note the fps in the status bar | Not tried | Measured here: under 1 ms a step, from about 40 ms at 126 |
| Objects that overlap | Edit a floor that has objects standing in its box; erase and attach near them | The right voxels change; the other objects are untouched and still dimmed | Not tried | Strokes here go the older, slower way |
| Orbit and moving objects | Right-drag to orbit; drag an object and a move arrow | Less delay than 0.26.0; no tearing or flicker | Not tried |  |
| Rings, lights, clicks | Click and drag a rotate ring and a light; single-click voxels with each tool | All as before | Not tried |  |
| Render view | Switch to Render, let it run | Samples per second about as before | Not tried | The shorter delay is only on in the Model view |

## 0.26.0 — Style and finishing

Built and tested on a software renderer in the cloud: tests and the scoring check pass, 38 comparison renders with the defaults are byte-identical to 0.25.0, and a farm job with everything on matched local frames. Never run on a real graphics card or seen in the app window.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Old scenes | Open a few existing scenes | They look as before; no unsaved mark | Not tried | Everything here is off by default |
| MagicaVoxel and a LUT | Save a scene with a LUT loaded, open the `.vox` in MagicaVoxel | Opens normally | Not tried | Try this early: the LUT adds up to 216 KB of text to the file, and nobody has checked MagicaVoxel accepts that |
| Style section | Render view, open Style | Four switches; each shows its settings only when on | Not tried |  |
| Grid lines | Switch on; set Every to 8 | The render restarts; lines round every voxel, then every 8th | Not tried |  |
| Grid and shapes | With grid on, set Shape to Round | The lines disappear | Not tried | Cube shape only |
| Outlines live | Let the render finish, switch Outlines on, drag Ink width | The lines change; the sample count does not restart | Not tried |  |
| Outlines and groups | Group two touching objects, back to the Render view | The line between them goes; undo brings it back | Not tried | Lines are drawn between top-level objects |
| Cel look | Outlines and Toon on, orbit | The lines follow with no speckle and settle at once | Not tried |  |
| Pixel palettes | Pixel art on, open Palette | Scene colours, the 4 built-ins with credits, then imported ones | Not tried |  |
| Scene colours follow | Palette on Scene colours, recolour a voxel colour | The picture uses the new colour | Not tried | The ground or sky can snap to an odd colour if nothing like it is in the scene |
| Pixel art in motion | Play an animation with Pixel art on | Note how much it shimmers | Not tried | About 4.5% of pixels changed per quarter-degree of orbit in a test |
| White balance, lens | Drag Temperature, Tint, Distortion, Colour fringes | Updates without restarting; no empty border | Not tried |  |
| Grain | Film grain 0.4, play a still scene | The grain changes each frame | Not tried |  |
| LUT | Load a `.cube`; drag Grade strength; Clear | The name shows, the colours change, then return | Not tried |  |
| Bad LUT | Load a text file renamed `.cube` | A message says what is wrong; nothing changes | Not tried |  |
| Long LUT name | Load a LUT with a long title | The name is cut short; the column doesn’t widen | Not tried |  |
| Save and reopen | Set several, save as a new file, reopen | The same look; not marked unsaved | Not tried |  |
| Export matches | Save image and Render animation with effects on | The same look as the Render view at full size | Not tried | Pixel sizes are of the full-size output; the preview scales them |
| Transparent | Transparent, Outlines and Pixel art on | A checkerboard on screen; hard-edged alpha in the PNG | Not tried |  |
| Farm | Render with a LUT and pixel art on another PC | The same as local | Not tried | Every farm PC needs 0.26.0 |
| Big scene | Outlines on, scrub a large animated scene | Still usable; note any slowdown | Not tried | Outlines between objects re-place every voxel on the CPU when the scene changes |

## 0.25.0 — Transparent background, render passes, render flags

Built and tested on a software renderer in the cloud: tests and the scoring check pass, renders with the defaults are byte-identical to 0.24.0, and a farm job’s frames, passes and legend matched local ones. Never run on a real graphics card or seen in the app window.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Old scenes | Open a few existing scenes | They look as before; no unsaved mark | Not tried | Everything here is off by default |
| Transparent view | Render view, Output, tick Transparent, Ground off | A checkerboard behind the scene; the objects unchanged | Not tried |  |
| Transparent image | Save image, place it over a photo in Photoshop | Clean edges, no fringe of the old background | Not tried |  |
| Shadow catcher | Ground on, Transparent on, tick Shadow catcher | The ground is gone; the shadows stay on the checkerboard | Not tried | It only darkens: a lamp’s glow on the ground is lost |
| Shadow catcher row | Untick Transparent | The Shadow catcher row disappears | Not tried |  |
| Bloom and alpha | Transparent on, a glowing object, Bloom up, Save image, lay it over a dark photo | The glow fades out softly, not cut at the edge | Not tried |  |
| Glass | A glass object with Transparent on | Solid alpha; the sky or background colour still shows inside it | Not tried | A known limit. Say if you need see-through glass |
| Passes | Tick all five Passes, Save image | Five extra PNGs and a `.passes.json` beside it | Not tried |  |
| Object matte | Open `name.object.png` and the json | Each top-level object has its own flat colour, listed by name | Not tried |  |
| Depth in After Effects | Use `name.depth.png` as a depth matte | White is near; the json gives the range in voxels | Not tried | Hard edges, 16-bit |
| Animation passes | Render a few frames with Depth on and a moving camera | The depth does not flicker; one json for all frames | Not tried |  |
| Transparent MP4 | Render animation, Transparent on, Background set to Colour | The PNGs are transparent; the MP4 is over that colour | Not tried |  |
| Farm | Send a job with Transparent and Passes on | The job folder has RGBA frames, the passes and the json | Not tried | Every farm PC needs 0.25.0 |
| Hidden from camera | Select an object, tick it in Selection > Render, Render view | The object is gone; its shadow stays; the Model view still shows it | Not tried |  |
| No shadow | Tick it on an object standing on the ground | The object is visible with no shadow or dark contact | Not tried |  |
| Flag undo | Tick a flag, Ctrl+Z | The flag is off; History names the step | Not tried |  |
| Flag on a group | Tick it on a group, open the group, select a member | The member’s box is ticked and greyed out | Not tried |  |
| Flags saved | Tick a flag, save as a new file, reopen | Still ticked | Not tried |  |
| MagicaVoxel | Open that file in MagicaVoxel | Opens normally | Not tried | Unverified; MagicaVoxel may drop the flags if it saves the file |
| Settings stick | Reopen a scene saved with Transparent or Passes on | They are still on | Not tried | So `prism render` on that file writes passes too |

## 0.24.0 — Motion blur, bokeh shape, panorama, clamp

Built and tested on a software renderer in the cloud: tests and the scoring check pass, renders with the defaults are byte-identical to 0.23.0, and three farm frames matched local renders. Never run on a real graphics card or seen in the app window.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Old scenes | Open a few existing scenes | They look as before; no unsaved mark | Not tried | All four features are off by default |
| Section layout | Open Camera and Motion blur in the right column | The fields fit; Shutter and Steps show only when blur is on | Not tried |  |
| Bokeh shape | A scene with small lamps far behind the focus, Aperture 3, Bokeh shape 5 sides | The blurred lamps are pentagons, corner up | Not tried |  |
| Bokeh turn | Drag Bokeh turn | The shapes turn; the field is hidden when Round | Not tried |  |
| Panorama render | Camera bar: the Panorama icon; Output: Custom 2160 × 1080 | A full panorama, level horizon, left and right edges match | Not tried | There is no 2:1 preset yet |
| Panorama in the Model view | Switch to Model; orbit, click and drag-select | The normal perspective view; selecting and outlines work | Not tried |  |
| Panorama is kept | Store it in a camera slot, save, reopen | Opens as a panorama | Not tried | Without a stored slot the projection isn’t saved, as with orthographic |
| Panorama slot in MagicaVoxel | Open that file in MagicaVoxel | Opens normally; the slot is a perspective view | Not tried | Unverified |
| Projection icons | Click each of the four | Only the chosen one is lit | Not tried |  |
| Clamp | A glass and lamp scene, Energy 0, then Clamp 4 | The specks mostly go; the lamps stay as bright | Not tried | With your usual Energy 3 it changes little |
| Live camera blur | Camera keys with a fast move, Motion blur on, stop on a frame in the move | The picture restarts with the camera’s smear | Not tried |  |
| No blur while playing or orbiting | Press play; then stop and orbit | Sharp both times | Not tried |  |
| Save image with blur | On a keyed frame, without moving the camera, Save image | The same camera blur as the Render view | Not tried | If the camera is off its keys the picture has no camera blur, and nothing says so |
| Object blur | An object keyed to move about 20 voxels a frame, Steps 8, Save image | A streak of overlapping copies in the file; sharp in the Render view | Not tried | Say if the copies look too separate; more Steps smooths it |
| Render animation | The same scene, Render animation | Moving frames are blurred; still ones are sharp | Not tried |  |
| Settings are saved | Change blades, Clamp and Motion blur; save, reopen | All as set; no unsaved mark after opening | Not tried |  |
| Farm | A blurred frame with every PC updated | Matches the local render | Not tried | Every farm PC needs 0.24.0 |

## 0.23.0 — Voxel shapes

Built and tested on a software renderer in the cloud: the tests and the scoring check pass, and cube renders are byte-identical to before. Never run on a real graphics card or seen in the app window. Each shape compiles the first time it is picked, so a pause there is expected; an error there is the thing to report.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Shape section | Render view, open Shape in the render settings | One dropdown with seven names, on Cube | Not tried |  |
| Each shape compiles | Pick each shape in turn | The render restarts in that shape; a short pause the first time; no error and no black view | Not tried | The first run on a real card. If one fails, copy the log |
| Round amount | Pick Round, then Sphere | The amount slider shows only for Round | Not tried |  |
| Round range | Round, drag the amount from 0 to 1 | Goes from cubes to spheres | Not tried |  |
| Back to Cube | Pick Cube again | The same picture as before | Not tried |  |
| The look | Try Marching cubes and Clay on a character or a terrain | Marching is faceted with 45° slopes; Clay is smooth and rounded | Not tried | There were no MagicaVoxel references; say how they compare with what you remember |
| Model view | Set Clay, go to the Model view | Still cubes | Not tried | By design |
| Saving | Set Lego, save as a new file, reopen | Opens as Lego | Not tried | Changing the shape marks the scene unsaved |
| Glass and water | Open a pond scene, try Clay | The water is smooth and see-through; fish and rocks in it are smooth | Not tried |  |
| Lamps | A scene with glowing voxels, try each shape | They light their surroundings; no bright specks | Not tried | Small shaped lamps are noisier than cube ones |
| Editing | In Clay, add voxels in the Model view, return to Render | The new voxels are in the clay surface, no holes | Not tried |  |
| Animation | Play an animated scene in Marching cubes | The shape follows every frame, nothing left behind | Not tried |  |
| Speed | A large scene, compare Cube and Clay | Clay is slower but usable | Not tried | Note the samples per second for both; the cloud numbers don’t predict your card |
| Farm | Render a Clay frame with every PC updated | Matches the app’s render | Not tried | Every farm PC needs 0.23.0 |

## 0.22.4 — Orthographic renders cut off (Render view and farm)

Fixed and checked here on `dog templates v1.vox` from your screenshot’s camera, on the software renderer; the scoring check against the MagicaVoxel references still passes. Not seen on your PC yet. This replaces the “Render view (known bug)” row in the 0.22.3 section below.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| The dog scene, Render view | Open `dog templates v1.vox`, orthographic, the view from the screenshot, switch to Render | The whole floor and all the dogs; nothing cut at a straight line | Not tried |  |
| Save image | Save image from that view | The saved picture is whole too | Not tried |  |
| Model and Render agree | Flip between Model and Render at a few orthographic views | The same framing in both | Not tried |  |
| Perspective unchanged | Render a perspective view | As in 0.22.2 | Not tried |  |
| Fog (not fixed) | Turn fog on in an orthographic view with a short distance | May still be cut: left alone on purpose | Not tried | Say if you use fog with orthographic and I’ll look at it |
| Farm PCs | Start the farm with a PC still on the old build | That PC is refused until rebuilt | Not tried | Every farm PC needs 0.22.4 |

## 0.22.3 — Orthographic Model view cut off

Reproduced and fixed here on `dog templates v1.vox` with the camera from your screenshot, on the software renderer. Not seen on your PC yet.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| The dog scene | Open `dog templates v1.vox` in the Model view, orthographic, at the view from the screenshot | The whole floor and all the dogs show; no flat band of background colour across the bottom | Not tried | The bug you reported |
| Orbit and zoom | Orbit, pan and zoom in orthographic | Nothing gets cut off at a straight line at any angle or zoom | Not tried |  |
| Click the near part | Click a dog near the bottom of the view | It is selected | Not tried | Clicks there used to miss |
| Grid look | Look at the ground grid in orthographic | Evenly lit across the view, a little quieter than before up close | Not tried | Say if you want it brighter or dimmer |
| Perspective unchanged | Switch to perspective | Looks as it did in 0.22.2, with the grid fading toward the horizon | Not tried |  |
| Render view (known bug) | Switch to the Render view at the same orthographic view | Still cut off: not fixed in this version | Not tried | Fixing it changes the farm’s renderer; waiting on your decision |

## 0.22.2 — Resize from the centre

Not run at a window yet. Automated tests confirm the voxels stay in place in the world for every anchor.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Grow from the top bar | Edit a model, raise Size X by 10 in the top bar | 5 voxels of room on each side in X; the voxels don’t move in the world | Not tried | The change you asked for |
| Odd amount | Raise a size by 5 | 2 on the low side, 3 on the high side | Not tried |  |
| Shrink | Lower a size by 10 | 5 cut from each side; a message says how many voxels were cut, if any | Not tried |  |
| Z too | Raise Size Z by 10 | Room above and below | Not tried | Say if you’d rather Z only grew upward by default; that is the Bottom anchor |
| Anchor default | Open the Selection panel’s resize | The anchor shows Centre | Not tried |  |
| Corner still works | Set the anchor to Corner, resize from the top bar | Room only on the far side, as before | Not tried | The top bar follows the Selection panel’s anchor |
| Shared model | Resize a model that two objects use | Neither object moves | Not tried |  |
| Undo | Ctrl+Z after a resize | The old size, and any cut voxels, are back | Not tried |  |
| Claude | Ask Claude to make a model 10 bigger in X | Room on both sides | Not tried | Needs the 0.22.2 connector for the updated description; the app does the right thing either way |

## 0.22.1 — Palette switch leaves only the new palette

Not run at a window yet. This replaces how 0.22.0 applied a palette, so in the 0.22.0 section below the rows Free slots, Brush and Comparing palettes no longer apply; its Button, List, Import, Remembered and Remove rows still do.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Only the new palette | Open a scene with no glass, metal or emit, pick PICO-8 | 16 colours in slots 1 to 16, everything after them dark grey | Not tried | The change you asked for |
| Grey is clear | Look at PICO-8’s black next to a cleared slot | Easy to tell apart | Not tried | The grey is #2B2B2E; say if you want it lighter or darker |
| Recolour | Look at the model after the switch | Same shape, in PICO-8 colours | Not tried |  |
| Materials | Switch a scene that uses glass, metal or emit | Those colours sit right after the palette with their corner marks, and still look like glass, metal or emit | Not tried |  |
| Glowing colours | Do the same in the Render view | Glowing voxels still light the scene, in the new colour | Not tried |  |
| Flipbook | Switch an animated scene and play it | Every frame is in the new colours | Not tried |  |
| Hidden objects | Switch, then show a hidden object | It is in the new colours | Not tried |  |
| Brush follows | Pick a colour the model uses, then switch | The brush is on the new colour of those voxels | Not tried |  |
| Brush resets | Pick an unused colour, then switch | The brush is on slot 1 | Not tried |  |
| Status line | Read it after a switch | Colours used before and after, plus a material note if there were any | Not tried |  |
| Undo | Ctrl+Z once | The old palette and the old voxel colours are both back | Not tried | The brush does not move back |
| Redo | Ctrl+Y | The new palette and colours are back | Not tried |  |
| Same palette twice | Pick the same palette again | “Already has” message, no new step | Not tried |  |
| Second palette | Switch to Sweetie 16 after PICO-8 | Only Sweetie 16 (and material colours) show; no PICO-8 colours left | Not tried | Matched from the PICO-8 colours, not the originals; undo first to compare |
| Library asset | After a switch, place a library asset with other colours | Its colours take grey slots; the palette’s stay | Not tried |  |
| Paste objects | Copy an object, switch, paste | The copy is in the new colours | Not tried |  |
| Edit after a switch | While editing a model, switch, then paint and erase | The right voxels change | Not tried |  |
| Save | Switch, save as a new file, reopen | Same palette, grey slots and colours | Not tried |  |
| MagicaVoxel | Open that saved file in MagicaVoxel | The palette is in the same order and the model looks right | Not tried | Its palette row names and custom display order are dropped on purpose |
| Big scene | Switch the largest scene you have | It finishes without a long freeze | Not tried | Note the time; only a 35,000-voxel file was timed |

## 0.22.0 — Palette switcher

Not run at a window yet. The recolouring, the file readers and the list’s clicks are covered by automated tests; how it looks, the Windows file dialog and a real Lospec download are untried.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Button | Open a scene, look at the top of the palette column | A “Palettes” button above the grid, both icons drawn properly | Not tried |  |
| List look | Click Palettes | Four presets with names, grey credits and colour strips; Resurrect 64 on two rows; nothing cut off | Not tried |  |
| Column width | Open and close the list a few times | The column and the grid don’t move or resize | Not tried | The grid’s cells may be about 1 point smaller than in 0.21 on a short window |
| Recolour | Pick PICO-8 on a scene with voxels | The model changes to PICO-8 colours; its shape is unchanged | Not tried | Try it on a copy of a real scene; say if the colour matches look wrong |
| Free slots | Look at the grid after that | The first free slots hold PICO-8’s 16 colours in order | Not tried |  |
| Materials | Apply a preset to a scene with glass, metal or emit colours | Those slots change colour but stay glass, metal or emit | Not tried |  |
| Render view | Apply a preset in the Render view | The render restarts with the new colours | Not tried |  |
| Brush | Note the brush colour’s number, apply a preset | The number is the same | Not tried |  |
| History | Look at the History panel after applying | One new step, “Palette: PICO-8” | Not tried |  |
| Undo | Ctrl+Z once | All the old colours come back | Not tried |  |
| Redo | Ctrl+Y | The preset’s colours come back | Not tried |  |
| Same palette twice | Apply PICO-8 again | A message that the scene already has its colours; no new step | Not tried |  |
| Comparing palettes | Apply PICO-8, then Resurrect 64 without undoing | Resurrect 64 is matched from the already reduced PICO-8 colours | Not tried | Undo first to compare from the original. Say if you’d rather it always matched from the original colours |
| Saving | Apply a preset, save as a new file, reopen it | The new colours are there | Not tried |  |
| Import .hex | Download a .hex from Lospec, Palettes > Import palette file… | It is applied and appears under “Imported” with the file’s name | Not tried |  |
| Import .png | Import a Lospec 1x PNG | It is applied with the right colours | Not tried |  |
| Bad file | Import a .txt with no colours in it | A “Couldn’t import” message; the scene is unchanged | Not tried |  |
| Remembered | Restart the app, open a scene, open the list | The imported palettes are still there | Not tried |  |
| Remove | Click × on an imported palette | It leaves the list at once, the list stays open, the scene is unchanged | Not tried | It doesn’t ask first |
| Short window | Make the window short, open the list | The list scrolls and “Import palette file…” can still be reached | Not tried |  |

## 0.21.2 — New icon

The icon files were checked as images here; none of this has been seen on Windows.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Window and taskbar | Build and run the app | The gold mirror with blue glass in the title bar and on the taskbar, not the blue cube | Not tried | Windows caches icons; a rebuilt exe in the same place can show the old one until Explorer restarts |
| Small sizes | Look at the taskbar and the title bar | A gold ring round blue that still reads as a mirror | Not tried | The webbing is not visible this small; say if it looks muddy |
| The exe in Explorer | Find `magic-mirror.exe` in `rust\target\release` | The mirror icon on the file | Not tried |  |
| The model | Open `rust\app\assets\icon.vox` in Magic Mirror | The mirror as one model, about 65 × 11 × 77, with a blue glass and gold frame | Not tried | A plain model file with no scene tree; not yet opened in the app |
| Claude connector | Reinstall the connector from `connector\dist` after `python connector\pack.py` | The mirror icon on the Magic Mirror extension in Claude desktop | Not tried | Only needed if you want the new icon there |

## 0.21.0 — Making-of intro

Not run at a window yet. A tiny three-save test rendered correctly on the software renderer and stitched with ffmpeg; real scenes with dozens of large saves at 1080×1920 are untried.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Saves found | Open the latest noir bar scene save, open Output | A line like “27 saves: v1 to v27” under the checkbox | Not tried | If the count is wrong, tell me how the files are named |
| Intro only | Click Render the intro only, pick a folder | Progress “Making-of: stage n of N”, then `<name>_intro_0000.png` and up | Not tried | First thing to try. Note how long it takes |
| The look | Play the intro frames | Each save in the flat editor look from one camera, then a dissolve into the rendered first frame | Not tried | Red and green origin lines show; say if you want them gone |
| Pace | Watch it at 3 s | Judge whether the stages are too fast | Not tried | With 27 saves each gets 2 frames. Try 5 or 6 s |
| Video file | Look in the folder after the render | `<name>_intro.mp4` if ffmpeg is installed; frames only if not | Not tried | Earlier, no MP4 was produced on your PC |
| With the animation | Tick the box, Render animation | Intro frames, then the animation’s usual frames; the video plays both with no jump | Not tried |  |
| Seam | Compare the last intro PNG with the animation’s first PNG | Identical | Not tried |  |
| Seconds field | Drag the seconds | Stays between 1 and 15; greyed when the box is off | Not tried |  |
| Remembered | Tick, set 5 s, save, reopen | Still on at 5 s; not marked unsaved on reopening | Not tried | Ticking the box does mark the scene unsaved |
| No saves | Open a file with no numbered siblings | “No making-of: needs numbered saves…”; the button is greyed | Not tried |  |
| Older save | Open v10 | “10 saves: v1 to v10” | Not tried |  |
| Cancel | Cancel during “Making-of: stage…” | “Export cancelled” | Not tried |  |
| Farm note | Box on, open the Render farm section | A note that the farm renders the animation without the intro | Not tried |  |

## 0.20.0 — Camera keys animate aperture and focus

Not run at a window yet. A three-frame focus pull rendered correctly on the software renderer; the panel and timeline behaviour is unseen. Farm PCs need this build.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Old scene stays clean | Open a scene with camera keys made before this | Not marked unsaved; Aperture and Focus behave as before | Not tried |  |
| K records the lens | Aperture 2, Focus 40, press K at frame 0 | Key added; hovering Aperture says it comes from the camera keys | Not tried |  |
| Focus pull | Frame 0: in the Render view click a near object, press K. Frame 30: click a far object, press K. Scrub | Focus moves from near to far, in between on middle frames | Not tried | The thing you asked for |
| Aperture change | Key Aperture 0 at frame 0 and 4 at frame 30, scrub in the Render view | Blur grows over the frames | Not tried |  |
| Panel follows keys | Scrub between the keys | Aperture and Focus fields show changing values | Not tried |  |
| Unkeyed change dropped | On a keyed frame change Focus distance, don’t press K, change frame | Camera row shows off its keys; after the frame change the keyed value is back | Not tried | Same rule as yaw. Say if this is annoying for the lens |
| Scrubbing doesn’t mark unsaved | Open a saved scene whose keys hold the lens, scrub and play | No unsaved mark | Not tried |  |
| Easing | Set the first key to ease in-out, scrub | Focus starts and ends gently | Not tried |  |
| Undo all keys | Undo until no camera keys remain | Aperture and Focus show the scene’s own values | Not tried |  |
| Render animation | Render animation of the focus pull | Frames match the Render view at those frames | Not tried |  |
| Farm | Farm render with workers on this build | Frames pull focus; PCs on older builds get no frames | Not tried |  |
| Save and reopen | Save, reopen | Keys still pull focus | Not tried |  |
| Claude sets it | Ask Claude to pull focus between two objects | Keys get focus values; a preview shows the focus | Not tried |  |
| Camera slots | Load a camera slot while keys hold the lens | The lens does not change | Not tried | Slots never stored the lens |

## 0.19.2 — Selections are History rows

Not run at a window yet. The 0.19.0 note that Ctrl+Z on a selection change does not move the highlight no longer applies.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Select row | Click an object | A quieter row “Select \<name>”, marked as yours | Not tried | The thing you reported |
| Several and none | Shift-click a second object, then click empty space | “Select 2 objects”, then “Deselect” | Not tried |  |
| Voxels | Edit a model, marquee some voxels, Esc | “Select N voxels”, then “Deselect voxels” | Not tried | Entering and leaving a model are not rows |
| Group | Double-click into a group, Esc out | “Open group X”, then “Leave X” | Not tried |  |
| Ctrl+Z one row | Mix edits and clicks, press Ctrl+Z and Ctrl+Y | The highlight moves exactly one row each time | Not tried |  |
| Jump to a selection | Click an older Select row | That selection is restored | Not tried |  |
| Fold | Click six different objects in a row | One row “Select … · 6 changes”; its arrow lists them | Not tried | Say if folding gets in the way |
| Fold opens | Ctrl+Z twice after that | The fold opens and the highlighted row is visible | Not tried |  |
| Claude’s selection | Ask Claude to select an object | Claude’s “Select X” row inside its group | Not tried |  |
| Group header | Look at a Claude group, then hover it | “Claude · N steps”; the app’s name on hover | Not tried |  |
| Activity at the top | Ask Claude to look at the scene | The line under the connection status tints for a moment | Not tried |  |
| Idle | Leave the app still for 10 s | The fps readout disappears | Not tried | If it stays at a low number, tell me which view was showing |

## 0.19.1 — Claude desktop can use the app

Not tried in a real Claude desktop yet: only you can do that. The connector’s tests pass against a stand-in for the app, and the app’s tests pass. This replaces the “Connect Claude desktop” row of 0.19.0.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| One-click install | Double-click `magic-mirror.mcpb` | Claude desktop shows Magic Mirror with its icon and description and offers to install | Pass | First thing to try. If the double-click does nothing, use Settings > Extensions > Advanced settings > Install Extension |
| Tools before the app is open | With Magic Mirror closed, start Claude desktop and look at its connectors | Magic Mirror is listed with 42 tools | Not tried |  |
| App closed | Ask Claude to look at the scene while Magic Mirror is closed | Claude says Magic Mirror isn’t answering and asks you to start it | Not tried |  |
| App open | Start Magic Mirror, ask again in the same chat | Claude describes the open scene; the call shows under Claude activity in History | Pass |  |
| A change | Ask Claude to add a small tower | Rows under a Claude group in History, with the Claude app’s name on hover | Not tried | The name is whatever Claude desktop calls itself |
| Restart mid-chat | Close and reopen Magic Mirror, then ask Claude to change something | Works first time | Not tried |  |
| Switch off | Untick Claude apps, ask Claude for the scene | Same “isn’t answering” reply | Not tried |  |
| Picture back | Ask Claude for a preview render | Claude desktop shows the picture | Not tried |  |
| Your skills with it | Ask Claude to build something with your vox skill and bring it into the open scene | Claude makes the file and uses import\_file | Not tried | The point of the whole change |
| By-hand entry | History > Connect Claude, Claude desktop part | Three steps, Copy entry, Copy all, with this PC’s magic-mirror.exe path | Not tried | Only needed if the one-click file fails |
| No console window | Start Claude desktop with the by-hand entry in place | No black window flashes | Not tried |  |
| Claude Code unchanged | Use Claude Code with the address | Works as before | Not tried |  |

## 0.19.0 — History panel, and Claude drives the app from outside

Not run at a window yet. The tool server was tested end to end on this machine; a real Claude desktop or Claude Code session connecting to it has not been tried, and nothing in the panel has been seen on screen.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Panel replaces the chat | Start the app | Right column is History with a clock fold button; no chat | Not tried |  |
| Connect Claude Code | History > Connect Claude, copy the command, run it, ask “what’s in the scene?” | It answers from the open scene; “Looked at the scene” appears under Claude activity | Not tried | First thing to try |
| Connect Claude desktop | Add the address shown in Connect Claude as a local connector | Same as above from Claude desktop | Not tried | The exact steps in Claude desktop are unverified |
| Your steps | Paint voxels, move an object | Rows “Paint voxels”, “Move \<name>” marked as yours | Not tried |  |
| Claude’s steps | Ask Claude to add and draw a small tower | Rows grouped under “Claude · N steps”; hover shows the tool and the app | Not tried |  |
| Jump back | Click a row five up | Scene returns to that state at once; rows below dimmed | Not tried |  |
| Later steps dropped | After jumping back, paint a voxel | Dimmed rows vanish; new row at the bottom | Not tried |  |
| Step buttons and keys | Step back, Step forward; Ctrl+Z, Ctrl+Y | Highlight moves one row, scene follows | Not tried | Ctrl+Z on a selection change does not move the highlight |
| Undo Claude’s group | Right-click a Claude header while its steps are newest, Undo these steps | All undone at once | Not tried |  |
| Fold a group | Click a Claude header | Its steps fold; click again to unfold | Not tried |  |
| Saved mark | Ctrl+S | “saved” on the current row | Not tried |  |
| Big jump | On the aquarium, click a row about 50 up | Lands quickly, no flicker of in-between states | Not tried |  |
| Switch off | Untick Claude apps | Claude can no longer connect; kept after restart | Not tried |  |
| Second copy | Start a second Magic Mirror | Its History says another copy is already serving Claude apps | Not tried |  |
| open\_file with unsaved changes | Edit, then ask Claude to open another file | Claude reports the refusal and asks you; nothing changes | Not tried |  |
| open\_file after you agree | Tell Claude to discard or save first | The file opens; History starts fresh | Not tried |  |
| import\_file | Ask Claude to bring another .vox into the scene at a spot | One group named after the file, on the ground, on the current layer; one Ctrl+Z removes it | Not tried |  |
| Import colours | Import a file with new colours | They take unused palette slots; Claude reports which were added or reused | Not tried |  |
| “Put it here” | Centre the view on a roof, ask Claude to put a tree here | The tree stands on the roof | Not tried |  |
| “This one” | Select an object, ask Claude what it is | Claude names the selected object | Not tried |  |
| Reload, no changes | Open a file, have Claude rewrite it on disk | Within about 2 s the scene updates; camera, frame and selection stay | Not tried |  |
| Reload with unsaved changes | Edit a voxel, then have the file rewritten | No reload; a bar offers Reload or Keep mine | Not tried |  |
| Own save | Ctrl+S | No reload, no bar | Not tried |  |
| Reload switch | Recent files menu, untick the reload option, rewrite the file | Nothing happens | Not tried |  |

## 0.18.0 — Rect select through, paste in place, flip the selection, black frames

Run by Claude on Dec 14 in the app on its own Linux machine (software renderer), with counts read from the app. One fault was found and fixed in 0.18.1: dragging a floating selection lost the voxels it passed over. Two rows still need your PC. Farm PCs need this build (prism 0.2.14).

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Rect goes through | Edit a 2-layer model, Marquee Rect across it from above | The top layer and the voxels under it are selected | Pass | Whole model: 50 of 50. One cell: it and the voxel under it |
| Slice from the side | Side view, thin Rect across one row | The whole row front to back, not just the near voxel | Pass | 6 voxels, the full row |
| World rectangle | World view, drag a rectangle on empty space over stacked models | Only models you can see are picked, as before | Pass | Only the red cube; the model behind it was left |
| Mirror a half | Select all of a half model, Ctrl+C, Ctrl+V | Pasted in place, selected, tool switches to Transform Move; model looks the same | Pass | 50 pasted, model unchanged |
| Flip the selection | After the paste, Flip X | Only the selection mirrors, inside its own box | Pass | The original shows through where the copy doesn't cover it |
| Move it off | Drag the flipped copy (or arrow keys) to the other side | The original half is still there underneath | Pass | Arrow keys passed on 0.18.0. Dragging lost covered voxels: fixed in 0.18.1, then passed |
| Paste with mouse elsewhere | While editing, Ctrl+C and Ctrl+V with the mouse over the Outliner | Voxels paste into the edited model, not a new world model | Pass | No new object |
| Float ends | Move a selection over voxels, Esc, select again and move | After Esc, covered voxels are overwritten for good | Not tried | Checked by an automated test only |
| Flip with no selection | Deselect, Flip X | Whole model flips as before | Pass |  |
| 90s room black frames | Render v11 frames 21, 66, 111 (no pitch nudge) | Normal frames, none black | Not tried | Needs your GPU: here even 0.17.0 renders frame 21 fine |
| Render view straight down | Render view, Orthographic, pitch 90, yaw -90 | No stripes | Pass |  |
| Farm build check | Start the farm with one PC on the old build | That PC is flagged as a different build until updated | Pass | A 0.2.13 worker was refused, naming both builds |
| Model view frame rate | Orb aquarium v7, same view as your screenshot | Note the fps in the status bar | Not tried | Needs your GPU; send the number |

## 0.17.0 — Rearranging objects and layers

Not run at a window yet. The logic is tested (285 app tests); how the dragging looks and feels is unseen.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Reorder in a layer | Outliner: drag an object row between two rows of the same layer | Blue line shows; row lands there; one Ctrl+Z undoes it | Not tried |  |
| Clicks still work | Click, Shift+click, Ctrl+click, double-click, right-click rows | As before; no drag without moving | Not tried |  |
| To another layer at a place | Drag an object between two rows of another layer | Listed there, on that layer | Not tried |  |
| Drop on a layer row | Drag an object onto the middle of a layer's row | Row outlined; object goes to the end of that layer | Not tried |  |
| Several at once | Select 3 non-adjacent objects, drag one | All three move together in order | Not tried |  |
| Into a group | Open a group, drag a top-level object between its children | It joins the group; nothing moves in the view | Not tried |  |
| Out of a group | Drag a child to between top-level rows, pointer toward the left | It leaves the group; nothing moves in the view | Not tried |  |
| Animated group | Key a group's position at two frames, drag a child out | Refused, with a message | Not tried |  |
| Reorder layers | Drag a layer row above another layer | Layers swap; names, eyes and locks go with them | Not tried |  |
| MagicaVoxel agrees | Save after reordering, open in MagicaVoxel | Same layer and object order | Not tried | Unverified |
| Esc and no-op | Start a drag and press Esc; drop a row beside itself | Nothing changes; no unsaved mark | Not tried |  |
| Edge scroll | In a long list drag to the top or bottom edge | The list scrolls | Not tried |  |
| Timeline drag | Drag a row by its name on the timeline | Same as the Outliner; never seeks or moves keys | Not tried |  |
| Track unaffected | Drag keys and scrub on the track | As before | Not tried |  |
| Move up and down buttons | Select an object, click the up and down arrows in the Outliner header and the timeline | Moves one place; dimmed at the layer's edge | Not tried |  |
| Shortcuts | Hold Ctrl+\] with an object selected | Repeats to the edge | Not tried |  |
| Layer by buttons | No objects selected, click a layer, Ctrl+\[ | That layer moves up | Not tried |  |
| Overlap priority | Overlap two models, Move down the upper one in the list | Its voxels now win where they overlap | Not tried | Reordering can change the picture |
| Row menus | Right-click an object row and a layer row | Move up/down and Move layer up/down are there | Not tried |  |

## 0.16.2 — Orthographic straight-on views in the Model view

Not run at a window yet. Reproduced and fixed on a stand-in scene with a software renderer; your aquarium scene and your GPU are unseen.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| No stripes from the top | Open orb aquarium v7, Model view, Orthographic, press 5 | Only top faces; no blue bars round the rim | Not tried | The thing you reported |
| Exact 90 | Type Pitch 90 with Yaw -90, then 0, then 30 | Clean each time; the picture turns with yaw | Not tried |  |
| Editing with Background | Double-click a slab, Background on, press 5 | Others dimmed, no stripes | Not tried |  |
| Side views | Orthographic, press 5 near level at yaw -90, 90 and 180 | Sides drawn whole, no smears | Not tried | Same fault, also fixed |
| Picking straight down | At pitch 90, click voxels, drag a Rect marquee | Selection sits under the mouse | Not tried |  |
| Pan straight down | At pitch 90, yaw 30, middle-drag | Scene follows the mouse both ways | Not tried |  |
| Frame rate | Same view as your screenshot, read the fps in the status bar | Note the number | Not tried | The 14 fps is not explained by this fix |
| Render view | Render view, Orthographic, press 5 at yaw -90 | Stripes still expected | Not tried | Known and not fixed; needs your decision |

## 0.16.1 — Timeline ends at 29; new things go on the current layer

Not run at a window yet. The "Typed range kept" row of 0.16.0 changes: a typed end can no longer go past the last frame.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Counter | Scene with length 30 | Reads "0 / 29" then "30 frames" | Not tried | Check it fits and reads clearly |
| Playback loops | Loop on, play | Plays 0 to 29 and wraps; never shows 30 | Not tried |  |
| No loop | Loop off, play from 25 | Stops on 29 | Not tried |  |
| Step, scrub, field | On 29 press `.`; drag the ruler past the end; type 30 in the frame field | All stay at 29 | Not tried |  |
| Shading | Look right of frame 29 on the track | Faintly shaded | Not tried |  |
| Key at 30 | Keys at 0 and 30 on a 30-frame timeline; click the key at 30 | Key shown and selected; playhead goes to 29; at 29 the object is almost at the 30 pose | Not tried |  |
| Edit the key at 30 | Drag it to 25, undo, delete it | Each works | Not tried |  |
| Shrink length | On frame 25, set the length to 20 | Playhead moves to 19 | Not tried |  |
| Render and farm range | Type 30 in the Output "to" field and the farm's | Both clamp to 29 | Not tried | To render frame 30, make the length 31 |
| pond\_anim loop | Play pond\_anim.vox | Loops with no repeated frame at the wrap | Not tried | Its length and keys were made under the old rule |
| Save unchanged | Open a 30-length file, save, reopen | Length still 30; no unsaved mark on open | Not tried |  |
| New model on layer | Click a layer row, New model | Model is on that layer, open for editing; Ctrl+Z removes it | Not tried |  |
| No layer picked | Open a file fresh, New model | Goes on layer 0 as before | Not tried |  |
| Library asset | Click a layer row, click or drag a library asset | Asset on that layer; one undo | Not tried |  |
| Several-object asset | Place an asset made of several objects | Its group is on the current layer | Not tried |  |
| Hidden or locked layer | Hide or lock the current layer, New model | Placed there; status line says so; it does not open for editing | Not tried |  |
| Group open | Open a group, New model | Goes into the group, as before | Not tried |  |

## 0.16.0 — The six issues logged Dec 8

Not run at a window yet. Tests pass (262 app tests); drag feel, menus, the rename field and speed on big models are unseen.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| 1. Paste into a new empty layer | Timeline "+", select two objects on another layer, Ctrl+X, click the new layer's row, Ctrl+V | Both objects are under the new layer in both panels; the layer row stays marked; Camera row not lit | Not tried | Try with the mouse over the timeline and over the view |
| 1. Undo that paste | Ctrl+Z | Objects gone, layer empty but still listed and marked | Not tried |  |
| 1. Current layer sticks | Pick layer B, click an object on layer A, Ctrl+C, Ctrl+V | The copy lands on B | Not tried | Say if you would rather it followed the selection |
| 1. Layer row click | Click an Outliner layer row; then double-click it; then its triangle | Click marks it; double-click and triangle open and close it | Not tried | Changed from 0.15.4 |
| 2. Drag one object | Drag an object row onto another layer's row | Target layer outlined, label "Move 1 object to …", object moves; one Ctrl+Z puts it back | Not tried |  |
| 2. Drag a selection | Ctrl-click two rows, drag one onto a row in another layer | Both move; one undo | Not tried |  |
| 2. Cancel and no-op | Start a drag and press Esc; drop a row on its own layer | Nothing moves; no unsaved mark | Not tried |  |
| 2. Clicks still work | Click, Shift-click, Ctrl-click, double-click object rows | As before | Not tried |  |
| 3. Object menu | Right-click an unselected object row on the timeline | It is selected; menu has Rename, Cut, Copy, Paste, Duplicate, Delete, Hide | Not tried | No Lock on objects: only layers can be locked |
| 3. Layer menu | Right-click a layer row in either panel | Rename, Paste onto this layer, Hide/Show, Lock/Unlock, Select its objects, Move the selected objects here, Remove layer | Not tried |  |
| 3. Rename | Rename an object and a layer; Enter; then try Esc | Names change in both panels; Esc cancels; Ctrl+Z restores | Not tried | Check the field sits over the name |
| 3. Names saved | Save, reopen, also in MagicaVoxel | Names kept | Not tried |  |
| 4. Row from above | Edit a model with 4 voxels in a row, press 5 from a steep view, Rect marquee, drag round the row | All 4 selected, in orthographic and perspective | Not tried | The bug you reported |
| 4. Partial cover | Drag a thin rectangle over part of the row, off the middle line | All 4 selected | Not tried |  |
| 4. Hidden voxels | Row on a slab, from above, drag over the row | Only the row; nothing under it | Not tried | Rect no longer selects through; Box still does |
| 4. World rectangle | World view, drag over a corner of a model | That model is selected | Not tried |  |
| 4. Big model | Rectangle over a large model | Result within about a second | Not tried | Unmeasured on a release build |
| 4. Key 5 from the side | Tilted side view, press 5 | Nearest side, level, roll 0; zoom, target and projection unchanged | Not tried |  |
| 4. Key 5 from above | Looking more down than across, press 5 | Straight down, model square to the screen | Not tried |  |
| 4. Key 5 again, and in a field | Press 5 again; type 5 in a number field | Nothing changes; the 5 goes into the field | Not tried |  |
| 5. Farm default range | Scene showing "0 / 30", open Send this scene | Frames 0 to 29 | Not tried |  |
| 5. Render animation default | Same scene, Render animation | Writes \_0000 to \_0029 only | Not tried | It had the same off-by-one |
| 5. Typed range kept | Type 5 to 30, switch views and back; then open another file | Stays 5 to 30; resets for the other file | Not tried |  |
| 6. Stats in the log | Send a 3-frame job with one worker | After the last frame: "finished: 3 frames in …" and an aligned table | Not tried |  |
| 6. Job line and file | Look under the job's bar; open the output folder | Summary line with the table on hover; `<name>_stats.txt` beside the frames | Not tried |  |
| 6. Two computers | 20-frame job with two PCs | Both listed, most frames first, shares add to about 100% | Not tried |  |

## 0.15.4 — Outliner by layer, groups that open, empty models keep their box

Not run at a window yet.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Empty model, Frame on | New model, Esc to the world view | Its thin box shows | Not tried | If this already failed for you with Frame on, tell me: the fix only covers Frame off |
| Empty model, Frame off | Turn Frame off | The empty model's box still shows; solid models' boxes go | Not tried |  |
| Empty model click | Click inside that empty box | It is selected | Not tried |  |
| Layer rows | Open pond\_lights.vox | Rows are layers with names, counts, eye and lock; empty layers not listed | Not tried |  |
| Open and close a layer | Click a layer's name or triangle | It closes, then opens; no unsaved mark | Not tried |  |
| Group open and close | Click a group's triangle, then a nested group's | Children listed indented | Not tried |  |
| Big layer | Look at a layer with over 200 objects | It starts closed; scrolling is smooth when opened | Not tried |  |
| Reveal | Close everything, click a model in the viewport | Its layer and groups open and its row scrolls into view | Not tried |  |
| Multi-select | Click a row, then Shift+click and Ctrl+click others | As before | Not tried |  |
| Double-click | Double-click a group row, then a model row | Opens the group, then edits the model | Not tried |  |
| Layer eye | Click a layer row's eye | The layer hides; its rows dim | Not tried |  |
| Layer lock | Click a layer row's lock | Its objects cannot be clicked in the view; the timeline's lock matches | Not tried |  |
| Long names | A very long object name, narrow column | Name ends in …; column does not widen | Not tried |  |
| State kept | Open some groups, edit, change selection | Opened rows stay open | Not tried |  |
| New file | Open another .vox | Outliner starts fresh | Not tried |  |

## 0.15.3 — Renders stop at the ground; the Model view shows everything

Not run at a window yet. This reverses the below-ground rows of 0.15.2 ("Below ground hidden", "Ground off shows it", "Fully sunk model", "Render ground"); skip those. Farm PCs need this build.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Sunk model stays visible | New scene, drag the cube half below the ground by its Z axis | Whole cube drawn; the part below the ground is darker; the ground does not cover it | Not tried | Check the darkening looks right |
| Sunk part clickable | Click the darker part | That model is selected | Not tried |  |
| Edit below ground | Double-click the sunk model, paint a buried voxel | Paint lands | Not tried |  |
| Ground stays put | Move the model down, then undo | Grid and origin lines do not move | Not tried |  |
| Render cut | Switch to Render with the cube half sunk | Only the part above the ground is rendered; no shadow or glow from below | Not tried | The thing you asked for |
| Fully sunk | Sink the cube completely, Render | Nothing of it in the render | Not tried |  |
| Render ground off | Ground and fog, untick Ground | The whole model renders | Not tried |  |
| Save and reopen | Sink a model, save, reopen | Same ground height; Render still cut | Not tried |  |
| Save image | With a sunk model, Save image | The PNG is cut at the ground like the Render view | Not tried |  |
| Old scenes unchanged | Open pond\_lights.vox and the city, Render | They look as before; no unsaved mark | Not tried |  |
| Farm | Send a sunk-model scene to a worker on this build | Frames cut at the same ground | Not tried |  |
| MagicaVoxel | Open the saved file in MagicaVoxel | Opens normally | Not tried |  |

## 0.15.2 — Start in the world view, fixed ground, pick what is under the pointer

Not run at a window yet. The picking rows here replace "Margin pick" and "Small model inside a big box" of 0.15.0.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Launch in world view | Start the app with no file | Breadcrumb "Scene", cube selected, not editing | Not tried |  |
| New in world view | Edit something, press New | Breadcrumb "Scene"; double-click the cube to edit it | Not tried |  |
| Open in world view | While editing, open a .vox | Breadcrumb "Scene" | Not tried |  |
| New model still edits | Click New model | The new model is open for editing | Not tried |  |
| Ground fixed | New scene, drag the cube down by its Z axis | Grid and ground stay at 0; the cube sinks into it | Not tried |  |
| Below ground hidden | Cube half sunk | Only the part above the ground draws; its box and axes show in full | Not tried | Hiding was not checked in pictures |
| Ground off shows it | Turn Ground off, then on | The sunk part appears, then hides again | Not tried |  |
| Undo keeps ground | Sink the cube, Ctrl+Z, Ctrl+Y | The ground never moves | Not tried |  |
| Opened file looks the same | Open pond\_lights.vox | Ground at the same height as before | Not tried |  |
| Water picks | In pond\_lights.vox, click the water (model 189) wherever it shows, even inside other outlines | Water selected; double-click edits it | Not tried | The thing you reported |
| Pick what is drawn | Click small plants or fish where boxes overlap | The model under the pointer is selected | Not tried |  |
| Box fallback | Click just off a model's edge, and inside an empty model's box | That model is selected | Not tried |  |
| Double-click the centre | Select a model, double-click its middle on the axis lines | It opens for editing | Not tried |  |
| Axis drag | Drag the selected model's red axis | It moves along X | Not tried |  |
| Fully sunk model | Sink a model fully, click the ground above it | Not selected; pick it in the Outliner and drag its Z axis up | Not tried |  |
| Render ground | Sink a model, switch to Render | The render's ground is at the sunk model's bottom | Not tried | Known difference between the two views |
| No unsaved mark | Open a file, toggle Ground, orbit | No unsaved mark | Not tried |  |

## 0.15.1 — Axes through the model's centre, and a marked world origin

Not run at a window yet. This replaces the "Axis edges", "Edge drag" and "Small model handles" rows of 0.15.0.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Centre axes | Select a turned model in world mode | Red, green and blue lines cross at the box's middle, each face to face; box edges all one colour | Not tried |  |
| See-through | Look at the axes over white and over dark voxels | Voxels behind them stay readable | Not tried | 70% opacity; say if you want more or less |
| Hover | Move the pointer over the X axis, then away | It turns yellow and solid, then back | Not tried |  |
| Drag | Drag the green axis, either half | The model moves along that axis only; one undo step | Not tried |  |
| Tiny model | Select a 1×1×1 model, zoomed out | Short axes, still grabbable | Not tried |  |
| Group or several | Select a group, then two models | Axes through the centre of the combined box | Not tried |  |
| Origin | World mode with Grid on | Red X and green Y lines across the ground, a bit bolder than the grid, crossing at 0, 0 | Not tried | Check boldness and colour strength |
| Grid off | Turn Grid off | The origin lines disappear | Not tried |  |
| Hidden by voxels | Put a model at Position 0, 0 | It hides the crossing; the lines run out from under it | Not tried |  |
| Even size at 0, 0 | Set a 40×40 model's Position to 0, 0 | Its centre sits exactly on the crossing | Not tried | Odd sizes sit half a voxel off, as in MagicaVoxel |
| Raised ground | Open a scene whose lowest voxel is above 0 | The lines sit on the drawn ground | Not tried |  |
| While editing | Double-click a model | The origin lines are still on the ground | Not tried |  |
| Major grid lines | Look at the heavier grid lines near 0, 0 | They are spaced from the origin lines | Not tried | They moved to count from 0, 0 |
| No unsaved mark | Open a saved scene, select, hover, toggle Grid | The title shows no unsaved mark | Not tried |  |

## 0.15.0 — World mode: picking, outlines, axes and display switches

Not run at a window yet. Tests pass and the agent checked software-rendered pictures; hover, drag, the toolbar's fit and the look on your screen are unseen. The farm fingerprint also changed, so every farm PC needs this build.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Pick empty model | New model, Esc, click inside its empty box | It is selected | Not tried |  |
| Double-click empty | Double-click inside an empty model's box | Breadcrumb shows the model (editing) | Not tried |  |
| Margin pick | Click just outside a model's edge with another model behind | The near model is selected | Not tried |  |
| Small model inside a big box | Click a small model's voxels that sit inside a big sparse model's box | The small model is selected | Not tried |  |
| Hidden not picked | Hide a model, click where it was | Nothing, or what is behind | Not tried |  |
| Margin drag | Drag starting in a model's one-voxel margin | It grabs that model, not a rectangle select | Not tried | New side effect; say if unwanted |
| New model place | Look at empty ground, press New model | It sits on the ground mid-view, open for editing, empty box visible | Not tried |  |
| New model beside | Aim at an existing model, press New model | It appears beside it, not overlapping | Not tried |  |
| New model undo | After New model, Ctrl+Z once | Model gone, back in world mode | Not tried |  |
| Axis edges | Select a rotated model | Red, green, blue edges run the full side from one corner; rest of the box blue | Not tried |  |
| Axes follow animation | Select a moving model, scrub the timeline | Box and axes follow it | Not tried |  |
| Edge drag | Drag the red edge | Model moves along that axis only | Not tried | The edges replace the old centre arrows |
| Small model handles | Zoom out, drag an edge of a tiny selected model | Still grabbable | Not tried |  |
| Outlines | World mode, nothing selected | Every visible model has a thin box, readable on white voxels and on the grid | Not tried |  |
| Frame off | Toggle Frame | Other boxes go; the selected box and axes stay | Not tried |  |
| Background off | Edit a model, toggle Background | Only the edited model is drawn; no change in world mode | Not tried |  |
| Shadows | Toggle Shadows on the city | Sun shadows on voxels and ground; camera moves stay smooth | Not tried | Check strength and speed |
| Switches remembered | Frame off, Background off, Shadows on, restart | Same after restart; no unsaved mark | Not tried |  |
| Toolbar fits | Edit a model in a file with a long name | Toolbar does not overlap the buttons on the right | Not tried | View switches are now icons only |
| Icon hover text | Hover each Model view icon | Tip starts with its name | Not tried |  |
| Farm in sync | Rebuild both PCs, start the farm and a worker | Worker logs in sync (prism 0.2.12) | Not tried |  |

## 0.14.9 — The farm checks every PC is on the same build

Not run at a window yet. The handshake was run with the real `prism` on one machine; the farm panel has not been seen on screen. Every PC needs rebuilding to 0.14.9 (prism 0.2.11) first.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Worker in sync | Start the farm in the app, then on the same build run `prism http://<this-pc>:8080` | Worker logs "in sync with the controller (prism 0.2.11)" and renders frames | Not tried |  |
| Worker list | Look at the farm panel while that worker is connected | "Connected · prism 0.2.11 · 1 worker", and a row "name · prism 0.2.11" | Not tried |  |
| Other PC on an old build | Leave one PC on its old `prism` and join the farm | It gets no frames; its row says "unknown version" with a warning mark; the controller's log says once why | Not tried | Builds before 0.14.9 send no version |
| Old PC catches up | Rebuild that PC and start `prism` again | It logs "in sync" and starts rendering | Not tried |  |
| Different build waits | Run a worker whose shaders differ from the controller's (for example one PC a commit behind after a shader change) | Worker logs both versions and "Not rendering; checking again every 30 s"; no frames go to it | Not tried | Hard to set up today; fine to leave until it happens |
| This PC out of sync | In the app, Work for the farm against a controller on another build | One warning line under This PC: "Not rendering: the farm has prism X, this PC Y" | Not tried |  |
| Old controller | New `prism` worker against a PC still running the old controller | Worker logs that the controller is older and can't check, and renders as before | Not tried |  |
| Allow old workers | `prism coordinator --allow-unversioned`, then join with an old build | The old worker gets frames; its row still says unknown version | Not tried | No switch for this in the app yet |
| Long worker name | Join with `--name` set to something very long | The row is cut with … and the column does not widen | Not tried |  |
| A whole job | Send a short animation with two PCs in sync | All frames arrive, video is made as before | Not tried |  |

## 0.14.8 — A slider can no longer widen a column

Not run at a window yet.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Phase drag does not widen | Open `cloud_mandelbulb.vox`, select the cloud colour, drag the Phase slider left past its end and keep dragging | The palette column keeps its width; Phase stops at -0.9; the grid stays 8 × 32 | Pass | The thing you reported |
| Typed value does not widen | Click the Phase number, type -0.82, Enter; then type 1 in Density | Column width unchanged; values set | Not tried |  |
| Row layout | Select a Blend colour with Scatter media at the default width | Labels line up; sliders end before the number boxes; nothing runs past the column's edge | Pass | Rows were rebuilt, so look at the spacing |
| Slider feel | Drag a material slider, then drag its number box | Both change the value smoothly | Pass | The number is now a separate box |
| Narrow column | Drag the palette edge to its narrowest | All rows fit; "Cloud / media" is shortened | Pass |  |
| RGB and HSV rows | Drag R to 255, switch to HSV | Rows do not move or widen | Pass |  |
| Grid stays 8 | Default width, your usual window size | 8 × 32 | Pass |  |
| Grid goes 16 only when wide | Drag the palette edge out slowly | Switches once to 16 × 16 around 320 wide, no flicker | Not tried |  |
| Grid comes back | Drag the edge back in | Back to 8 × 32 once, at a narrower width than it switched out | Not tried |  |
| Edge drag still works | Drag each side column's edge | Each resizes and stays where you leave it | Pass |  |
| Nothing clipped | Look down the Render settings, right and assistant columns at their narrowest | No label or field cut off | Fail | Content is now clipped at the column edge, not allowed to widen it |
| Camera Target | Right column, Camera, type -12345.5 in a Target field | The three fields stay equal; the column keeps its width | Not tried |  |
| Undo after slider | Drag Density, release, Ctrl+Z | One undo puts it back | Pass |  |

## 0.14.7 — Palette keeps one size, Custom output size easier to reach

Not run at a window yet.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Grid fixed across materials | Click a Diffuse colour, then a Blend colour, then an Emit colour | The swatch grid does not change size or move; the swatch under the pointer stays under it | Not tried | The thing you reported |
| Grid fixed when changing type | Select a colour, switch its Material from Diffuse to Blend and back | The grid does not resize; material rows appear and disappear below | Not tried |  |
| Fixed part stays put | Click between Diffuse and Metal colours | Colour N, the hex field, RGB/HSV and the three sliders stay at the same height | Not tried |  |
| Longest material fits | Tall window, a Blend colour with Media set to Scatter | All rows are visible without scrolling | Not tried |  |
| Short window | Shrink the window height to about 600, select a Blend colour | The grid keeps its size; the controls under it scroll | Not tried |  |
| Resize still resizes | Drag the left column wider and narrower, make the window taller | The grid resizes with the column or window, then stays fixed while clicking colours | Not tried |  |
| Empty space | Select a Diffuse colour in a tall window | Empty space under the controls, where the palette used to grow | Not tried | Say if you'd rather the palette used that room |
| Bottom-row ring | Click colour 1 and colour 8 | The raised swatch and ring show whole, not covered by the Colour N line | Not tried |  |
| Render view | Repeat the first row in the Render view | Same behaviour | Not tried |  |
| Size list unscrolled | Output, open the Size dropdown | All six presets and Custom… visible without scrolling | Not tried | Needed a scroll in 0.14.6 |
| Custom keeps the panel | Choose Custom… | The panel stays open; width and height fields appear with the width ready to type | Not tried | Closed the panel in 0.14.6 |
| Preset and Preview keep the panel | Choose 3840 × 2160 in Size, then 100% in Preview | Each changes and the panel stays open | Not tried |  |
| Clicking away still closes | With no dropdown open, click the viewport | The Output panel closes | Not tried |  |

## 0.14.6 — Palette selection you can see

Not run at a window yet. Most of these need your eye more than a pass or fail.

**Claude's pass at the window, 3 Dec, on 0.14.6** (covering 0.14.3 to 0.14.6; passes are marked in the tables). Found: in Output, Size, the "Custom…" entry is below the visible part of the list and needs a scroll to reach, and choosing it closes the Output panel, so you have to open it again to type a size.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Ring on white | Click a pure white swatch | It looks raised, with a clear black, white, black ring over its neighbours' edges | Pass | Too heavy or too light? Say which |
| Ring on yellow and pale pink | Click a yellow, then a pale pink swatch | Ring clearly visible on both | Pass |  |
| Ring on black and mid grey | Click a black, then a mid-grey swatch | Ring clearly visible; easy to find from across the grid | Not tried |  |
| Corners and edges | Click colour 1 (bottom-left), colour 8 (bottom-right), the top-left and the top-right | Ring whole on every side, never cut off | Pass | At an edge the ring may sit slightly inward |
| Bottom edge | Click a colour in the bottom row | The ring does not cover the "Colour N" label or the colour editor | Not tried |  |
| Material marker | Give the selected colour a Metal material | The corner triangle is still visible on the raised swatch | Not tried |  |
| Layout unchanged | Click the cells right next to the selected one | Same positions as before; the clicked cell is picked, not the ringed one | Not tried |  |
| Multi-select | Shift+click a run, Ctrl+click a few | Lighter black-and-white rings inside those cells; the brush colour still stands out most | Not tried | These were blue before |
| Hover | Move the pointer over swatches | A thin ring on the hovered swatch, clearly weaker than the selection | Pass | New: there was no hover mark before |
| Readout agrees | Click several colours | "Colour N" always matches the ringed swatch | Not tried |  |
| Alt-pick | While editing, Alt-click a voxel | The ring jumps to that voxel's colour | Not tried |  |
| Mask unused | Right-click, Mask unused voxel colours, select an unused colour | The dimmed swatch is still clearly ringed | Not tried |  |
| Render view | Switch to Render view and select a few colours | Same look as in the Model view | Pass |  |
| Column width | Drag the palette column to its narrowest and widest | The ring scales, nothing is cut off, no flicker | Not tried |  |

## 0.14.5 — Box brush by default, red face cursor, two fixes from the demo capture

None of this has been run at a window yet.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Default tool | Start the app, edit a model | The Mode row shows Box, and Attach is active | Pass |  |
| Pick kept between models | Pick Voxel and Paint, Esc, edit another model | Still Voxel and Paint | Not tried |  |
| Pick kept for a new scene | Pick Face and Erase, open or make another scene, edit a model | Still Face and Erase | Not tried | The tool is not kept across a restart |
| Size-1 cursor | Voxel brush size 1, hover a voxel's top, then a side | A red square outline on that face only, no cube | Pass |  |
| Cursor on any colour | Hover a very light voxel, a dark one, a red one | The red outline is readable on each | Not tried | Needs your eye |
| Empty model floor | New empty model, edit it, move over the floor grid | A red square on the floor cell; clicking attaches there | Not tried |  |
| Rotated model | Turn a model 90°, edit it, hover several faces | The red square sits exactly on the hovered face | Not tried |  |
| Box brush | Box and Attach, hover, then drag a box | Red square on the hovered face; only the box preview while dragging; the square returns on release | Not tried |  |
| Face brush | Face brush, hover, then drag | Red square on the hovered face; hidden while dragging | Not tried |  |
| Bigger Voxel brush | Voxel brush size 5: round, 2D, 3D, Surface | Thin footprint box in the tool colour plus the red square | Not tried | Say if you want only the red square at every size |
| Voxel stroke | Voxel size 1, drag across a surface | The red square follows the pointer | Not tried |  |
| Erase and Paint | Switch to Erase, then Paint, hover | The square marks the face of the voxel that would change | Not tried |  |
| Region and Pick tools | Region select, then Pick, hover | Red face square, no wire cube | Not tried |  |
| Pattern | Ctrl+C some voxels, Ctrl+V, hover | Blue pattern footprint plus the red square | Not tried |  |
| Render view after a preview | Render view, let it render, ask the assistant for a preview, look at the Render view | It keeps updating; no frozen old picture | Pass | Froze in 0.14.4 |
| The demo sequence | Open the pond, Render animation, open the city, Render animation, Model view, Ctrl+N, edit, have the assistant add a model and preview, Render view | The Render view shows the new scene, not the city | Not tried |  |
| Sample counter | In the Render view after those steps, look at the status bar | "N / 1024 samples" is visible and counting | Pass | Its absence in 0.14.4 is not explained yet |
| City opens clean | Open `simcity_v2.vox` | No unsaved mark in the title | Pass | The cause was found by tests, not on your file |
| City closes without asking | Open it, touch nothing, Ctrl+N | No "Save the changes?" prompt | Not tried |  |
| Log names the cause | If the mark still appears, open Log | A line "simcity\_v2.vox has unsaved changes: …" says what changed | Not tried |  |
| Material shown as stored | Open `cloud_mandelbulb.vox`, pick the cloud colour | No unsaved mark; the render does not change | Not tried |  |
| Material slider still edits | Drag a material slider | The value changes, the mark appears, Ctrl+Z undoes it | Not tried |  |
| Real setting edit still counts | Change Sun intensity | The mark appears; the Log names sun.intensity | Not tried |  |

## 0.14.4 — Model view at start, MagicaVoxel's exposure, any output size

None of this has been run at a window yet.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Starts in Model view | Switch to Render view, quit, start again | Opens in the Model view | Pass |  |
| Other prefs still remembered | Fold a section and change Export samples, restart | Both kept | Pass |  |
| Exposure default | New scene, open Image | Exposure shows 1.00 with no "EV" | Pass |  |
| Exposure matches MagicaVoxel | Open a file whose MagicaVoxel exposure is 2 | Exposure shows 2.00 and the brightness looks like MagicaVoxel's | Not tried | Needs your eye on one of your scenes |
| Exposure doubles | Set Exposure from 1 to 2 | Twice as bright, not washed out as before | Pass |  |
| Exposure saves | Set 2.5, save, open in MagicaVoxel | MagicaVoxel's Film exposure shows 2.5 | Not tried |  |
| Exposure range | Drag the field all the way down and up | Stops at 0.01 and 16 | Not tried |  |
| Size presets | Output, Size, pick 1920 × 1080 | Toolbar reads "Output 1920 × 1080"; the frame turns landscape | Not tried |  |
| Custom size | Pick "Custom…", type 1500 and 1000 | Dropdown reads "Custom 1500 × 1000"; toolbar matches; the frame is 3:2 | Pass |  |
| Custom then preset | With a custom size, pick 1080 × 1080 | The width and height fields go; size is 1080 × 1080 | Not tried |  |
| Too small | Custom, width 5 | Becomes 16, with a message | Not tried |  |
| Too large | Custom, width 99999 | Clamped to the GPU's maximum, with a message | Not tried |  |
| Big size note | Custom 8000 × 8000 | A note about the graphics memory needed | Not tried |  |
| Odd size note | Custom 1081 × 1921 | A note about the MP4's 1-pixel edge | Not tried |  |
| Custom kept on open | Set a custom size, open another .vox | The size stays | Pass | A custom size is not kept across a restart (presets are not either) |
| Export size gone | Open the Output panel | No "Export size" row; "Exports are W × H pixels" shown | Pass |  |
| Image at full size | Preview at 25%, Save image | The PNG is the full output size | Not tried |  |
| Animation at an odd size | Custom 1081 × 1921, Render animation over 3 frames | PNGs are 1081 × 1921; the MP4 is made (1082 × 1922) | Not tried |  |
| Farm at full size | Render farm panel | No Size percentage; shows "Size W × H (the output size)" | Not tried |  |
| Assistant exposure | Ask "set exposure to 2" | Image shows 2.00 | Not tried |  |
| Assistant size | Ask it to set the output to 1500 x 1000 | Toolbar reads "Output 1500 × 1000" | Not tried |  |

## 0.14.3 — Portrait framing, Esc in fields, selection on white voxels

None of this has been run at a window yet.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| New scene, portrait render | Output 1080 × 1920; Ctrl+N; Render view | The whole cube is visible with a small gap left and right | Pass | Failed in 0.14.2 |
| New scene, Model view | Same scene in the Model view, normal wide window | Cube whole and centred; smaller than before, since it is sized for portrait | Pass | Say if it is too small |
| Reset camera in portrait | Orbit and zoom, press 5, Render view | Yaw -135, pitch 30; cube whole inside the frame | Not tried |  |
| Frame the scene, ortho | Orthographic, zoom in a lot, Frame the scene | Whole scene inside the frame with margin | Not tried |  |
| Frame after turning | Orbit to another angle, Frame the scene | Angle kept; whole scene fits | Not tried |  |
| Landscape output | Output 1920 × 1080, press 5, Render view | Whole cube fits; it fills more of the frame than in portrait | Not tried | Changing the output size does not re-frame on its own |
| File without camera | Open `test-scenes/01-diffuse.vox` with output 1080 × 1920 | Whole model visible in the Render view | Not tried |  |
| File with camera unchanged | Open one of your scenes with a saved camera | Exactly the same view as in 0.14.2 | Not tried | Needs your eye |
| Frame selection | Select one object, press F, Render view | That object fits inside the frame | Not tried |  |
| Name, Esc cancels | Select an object, click Name, Ctrl+A, type "zzz", Esc | Old name shown; no "Renamed" status; object still selected | Pass | Failed in 0.14.2 |
| Name, Enter commits | Same, press Enter | Renamed; Ctrl+Z undoes it | Not tried |  |
| Name, click away commits | Type a name, click empty panel space | Renamed; object stays selected | Not tried |  |
| Second Esc deselects | After the Esc-cancel row, press Esc again | Nothing selected | Not tried |  |
| Resize, Esc and Enter | Click a Resize field, type 10, Esc; then type 10, Enter | Esc: old size shown. Enter: 10 shown, Apply resizes | Not tried |  |
| Position, Esc | Click a Position field, type 100, Esc | Object not moved; still selected | Not tried |  |
| Brush size, Esc | Edit a model, click the brush size, type 20, Esc | Size unchanged; still in the model | Not tried |  |
| Settings field | Render view, type a new value in a number field: Esc, then again with Enter | Esc: old value, no restart. Enter: applied, render restarts once | Not tried | Typed numbers now apply on Enter, not on every keystroke |
| Output panel | Open Output, type in a field, Esc; then Esc with no field focused | First Esc keeps the panel open; second closes it | Not tried |  |
| Assistant input, Esc | Type in the assistant box, press Esc | Selection and editing unchanged | Not tried |  |
| White selection visible | New scene, edit the cube, Region select a face | Dark grid on each selected voxel | Pass | Invisible in 0.14.2 |
| Dark selection unchanged | Select voxels on red voxels | Off-white grid as before | Not tried |  |
| Far selection visible | Zoom far out with white voxels selected | The selected area reads as a darker tint | Not tried |  |
| Large selection speed | Select all 64,000 voxels, orbit | As smooth as with nothing selected | Not tried |  |

## 0.14.2 — Solid cube for a new scene, export samples remembered

**Claude's pass at the window, 3 Dec, on 0.14.2.** Passed: starts with a solid white 40-cube, 64,000 voxels; Ctrl+N is quick and asks nothing on an untouched scene; Save as on untitled; sun pitch, fog, exposure, Reinhard and Pixelated all came back after save and reopen (these are 0.14.1 rows); the saved file opens in MagicaVoxel as a solid white cube with the fog showing. To fix: in Render view at 1080 × 1920 the new cube overflows the frame left and right, so the default camera does not fit a portrait output. Not tried: the Export samples rows, hint and tooltip text, MagicaVoxel's default look for an untouched new scene. The Result cells below are not filled in.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| New scene is a solid cube | Press Ctrl+N | One white 40 × 40 × 40 cube on the ground, framed in view; status bar shows 64,000 voxels | Fail |  |
| Starting without a file | Launch the app with no file | Same solid cube | Pass |  |
| Opens for editing | Press Ctrl+N | The model is in edit mode; Erase and Paint work on it straight away | Pass |  |
| Not unsaved | Press Ctrl+N, then open another file | No save prompt | Pass |  |
| Scene info | Press Ctrl+N, open Scene info | Voxels 64,000; 1 colour in use; size 40 × 40 × 40 | Not tried |  |
| Opens quickly | Press Ctrl+N several times | No noticeable pause | Pass |  |
| Save asks for a name | Ctrl+N, erase a voxel, Ctrl+S | Save dialog; the saved file reopens with 63,999 voxels | Pass |  |
| In MagicaVoxel | Save a new scene untouched, open it in MagicaVoxel | A solid white 40-cube with MagicaVoxel's default look | Pass |  |
| Hint text | Ctrl+N, read the status line; hover the New scene button | "carve and paint the model" in the status; "one solid model to build in" in the tooltip | Pass |  |
| Export samples kept across opens | Set Export samples to 1024, open another .vox | Still 1024 | Pass |  |
| Export samples kept across runs | Set it to 1024, close the app, start it | 1024 | Not tried |  |
| Not a scene change | Open a saved file, change Export samples | Not marked unsaved | Not tried |  |
| Export uses the kept value | Set Export samples to 64, open another file, export an image | The export runs at 64 samples | Not tried |  |

## 0.14.1 — Fixes from the first 0.14.0 test, save all render settings, sampling defaults

None of this has been run at a window yet. The rows still open from 0.14.0 below stay open.

**Claude's pass at the window, 3 Dec, on 0.14.1.** Passed: sky type saved and reopened as Atmosphere; no unsaved mark after reopening; fresh sampling values (10 / 10 / 10 / 3, three switches on) and kept across a file open, a new scene and a restart; Sampling and Library folds remembered; Render view remembered; key 5 gives yaw -135, pitch 30 with the model in view; four Region buttons on one row; a click with no hover first attaches a voxel; reply shown formatted (heading, bold bullets, inline code, code block); no console window seen on send; "a 10 voxel cube on the ground" sits on the ground. Not tried yet: the MagicaVoxel rows, the other round trips (sun, image settings, Reinhard, own settings), click guards on arrows and rings, link hover, video export, and the library folder rows. The Result cells below are not filled in.

### Saving render settings

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Sky type saved | Open a scene, set Sky to Atmosphere, Ctrl+S, reopen | Sky is Atmosphere | Pass | Failed in 0.14.0 |
| Setting marks unsaved | Open a scene, change Fog | Scene shows as unsaved; after Ctrl+S it is clean | Pass |  |
| Opening is not a change | Open a MagicaVoxel scene, close it without touching anything | No "Save the changes?" prompt | Not tried |  |
| Bounces are not a change | Open a scene, change Diffuse bounces and TR-Shadow, close | No save prompt | Not tried |  |
| Camera is not a change | Open a scene, orbit, play a camera animation, close | No save prompt from that alone | Not tried |  |
| Sun round trip | Change sun pitch, yaw, size and colour, save, reopen | Same values (size may differ in the 5th decimal) | Pass |  |
| Image settings round trip | Change exposure, vignette, gamma, bloom, save, reopen | Same values | Pass |  |
| Reinhard | Set tone mapping to Reinhard, save, reopen | Reinhard; in MagicaVoxel ACES shows off | Pass |  |
| Own settings | Turn Sun off and Pixelated on, save, reopen | Both kept | Pass |  |
| Camera keys kept | In a scene with camera keys, turn Sun off, save, then delete all keys and save, reopen | Sun still off | Not tried |  |
| MagicaVoxel reads the settings | Save with Atmosphere sky and fog 0.1, open in MagicaVoxel | Atmosphere sky and fog shown and rendered | Pass |  |
| New scene in MagicaVoxel | Open another scene in MagicaVoxel with fog, then open a saved new scene from Magic Mirror | Default look: no fog, uniform sky, sun 50/50, 16 layers listed | Not tried | Sun and sky defaults were written from memory, not copied from a MagicaVoxel file |
| New scene look in the app | Ctrl+N | Uniform sky, model framed, picture sharp; note whether the bloom looks right | Pass | New scenes now use MagicaVoxel's defaults (sky 0.7, sun size 2.1, bloom 0.5) |
| New scene resave | Ctrl+N, save, reopen, save again | No unsaved mark after reopen; file unchanged | Pass |  |

### Sampling defaults, folds, camera reset, clicks

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Fresh-install sampling | Quit; delete the `"sampling"` block from `%APPDATA%\Magic Mirror\preferences.json` (or the whole file); start; Render view, Sampling | Diffuse 10, Specular 10, Scatter 10, Energy 3; MIS-Reflect, MIS-Scatter, TR-Shadow on | Pass |  |
| Sampling kept across files | Set Diffuse 4 and MIS-Scatter off; open a .vox saved by MagicaVoxel with different bounces | Diffuse 4, MIS-Scatter off; the other five unchanged | Pass |  |
| Sampling kept across a restart | After the row above, quit and start | Diffuse 4, MIS-Scatter off | Pass |  |
| New scene keeps sampling | Ctrl+N | Sampling values as last set | Pass |  |
| Other Sample switches still per file | Open a file saved with Shadow off | Shadow off (only the seven are app-wide) | Not tried |  |
| Right-column folds remembered | Open Library and Scene info, fold Outliner; wait 2 s; quit; start again | Library and Scene info open, Outliner folded | Pass | Failed in 0.14.0 |
| Left-column folds remembered | Render view: open Sampling and Image, fold Sun; quit; start again | Sampling and Image open, Sun folded | Pass | Failed in 0.14.0 |
| Nested fold remembered | Scene info: open File render settings; quit; start | It is open | Not tried |  |
| Reset camera, key | Orbit, pan, zoom and roll the view; press 5 | Whole scene in view; rail shows yaw -135, pitch 30, roll 0 | Pass | Failed in 0.14.0 |
| Reset camera, button | Same with the Reset button in the camera rail | Same result | Not tried |  |
| Reset keeps the lens | Set Orthographic and another field of view; press 5 | Projection and field of view unchanged, scene fits | Not tried |  |
| Region kinds on one row | Edit a model, pick Region select | Four buttons on one row, none clipped | Pass | Failed in 0.14.0 |
| Click without hover | Claude clicks an object with no pointer movement first | The object is selected | Pass | The agent could not reproduce the 0.14.0 miss; this tells us whether it was the app or the automation |
| Click then move away | Click an object and flick the pointer away at once | The object under the click is selected | Not tried |  |
| Click on a move arrow | Select an object, click (don't drag) a move arrow with another object behind it | Selection unchanged | Not tried | New behaviour |
| Click on a rotate ring | Edit a model, Transform, Rotate, click a ring without dragging | Nothing painted or selected through it | Not tried | New behaviour |
| Drag still works | Drag an object, a move arrow, a rotate ring, and drag-paint voxels | All as in 0.14.0 | Not tried |  |

### Assistant and library

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Bold and bullets | Ask "Describe the scene with a heading, a bullet list with bold labels, and a numbered list" | Heading larger; bullets indented; numbers kept; no `**`, `#` or ` -  ` visible | Pass | Failed in 0.14.0 |
| Code | Ask "Show the add\_model call as a JSON code block and mention get\_scene inline" | Block in a dark box, monospace; `add_model` keeps its underscore | Pass |  |
| Link hover | Ask for a markdown link to the MagicaVoxel site | Link text underlined; address in a tooltip; clicking does nothing | Not tried |  |
| Long line wrap | Narrow the right column with a long bullet in view | Bullet text wraps under its own text | Not tried |  |
| Copy | Click Copy under a formatted reply, paste in Notepad | Original Markdown with `**`, ` -  ` and backticks | Not tried |  |
| Reply while arriving | Send a request that gives a long reply with a code block | No flicker or jumping; chat stays at the bottom | Not tried |  |
| No console on send | Send a message | No console window; the app keeps focus | Pass | Could not be compiled or run off Windows |
| No console at start | Start the app and watch | No window flashes | Not tried |  |
| No console on video | Export an animation with ffmpeg installed | No console window; the .mp4 is made | Not tried |  |
| Show folder still works | Click the farm's show-folder button | Explorer opens as before | Not tried |  |
| Last asset removes folder | Save an object to a scratch library under a new category, then remove it | The category folder is gone; others untouched | Not tried |  |
| Not-last asset keeps folder | Save two assets to one category, remove one | Folder and the other asset remain | Not tried |  |
| Cube on the ground | New scene; ask "Add a 10 voxel cube on the ground" | The cube's bottom sits on the ground | Pass | Was 5 below in 0.14.0 |
| Odd height on the ground | Ask "Add a 9×9×21 tower on the ground" | Bottom on the ground, not one voxel above | Not tried |  |

## 0.14.0 — The native app catches up with the web app

All of this is in the native app (`rust\target\release\magic-mirror.exe` after `cargo build --release -p magic-mirror` in `rust`). None of it has been run at a window yet, so every row is a first look. Claude will go through these at the window once the app is built and open; rows that need your eye or a second Claude app are marked in Notes.

**First pass by Claude at the window, 3 Dec (RTX 3080 Ti, Vulkan).** About 60 rows tried; the Result cells below are not filled in yet.

Failed, to fix:

- Folds are not remembered after a restart (Library and Sampling were open at exit, folded at start). Render view was remembered.
- The sky type is not saved: a scene saved with Atmosphere reopens as Uniform (Haze 0.8 did come back).
- A new scene's saved .vox is bare: no layers, materials or cameras, only two render-setting chunks. MagicaVoxel fills the gaps from whatever it had open before.
- Region mode buttons wrap: three on one row, Face alone on the next.
- Key 5 (reset camera) sets everything to zero, target included, so the model sits half out of view.
- A click with no hover first does nothing (matters for a tablet or touch).
- Assistant replies show raw markdown.
- Sending an assistant message pops a console window to the front.
- Removing the last asset of a category leaves its empty folder behind.

Could not tell: Shift swap (needs a real held key), Face select, drag to place in Render view (worked in Model view), and the rows that need a second monitor or a second Claude app.

Passed: empty scene at start, draw, Save as on untitled, Ctrl+N and its prompt, recent menu, rename, position, turn (button, R, saved to file), resize, new model, outliner eye, Repeat along, Volume select, key 6, K, Mie colour, Scene info, starter set, Back to folder, Add selection, Remove (two clicks), click and drag to place with undo, tool rows, tool error, preview in chat, Undo this reply and Redo.

### Starting, saving and remembering

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Starts in an empty scene | Launch the app with no file | Title shows `untitled.vox`; one empty 40 × 40 × 40 model is open for editing | Pass |  |
| Draw straight away | Attach a few voxels | They appear; the scene is marked unsaved | Pass |  |
| Render view of the empty scene | Switch to Render with nothing drawn | Sky and ground render; no error | Pass |  |
| New scene button | Open a file, then click the page button left of Open | Back to an empty `untitled.vox` | Not tried |  |
| Ctrl+N | Press Ctrl+N | Same as the button | Pass |  |
| New asks about changes | Draw something, then Ctrl+N | Asks whether to save first; Cancel keeps the scene | Pass |  |
| Save on untitled | In an untitled scene press Ctrl+S | The Save as dialog opens; after saving, the title shows the new name | Pass |  |
| Unsaved prompt, Yes | Draw, Ctrl+N, answer Yes | Save as dialog; after saving, the new empty scene opens | Not tried |  |
| Opens in MagicaVoxel | Open the file just saved in MagicaVoxel | It loads with the voxels you drew | Pass |  |
| File argument | Start the app with a .vox path (or drop a .vox on the exe) | That file opens, not the empty scene | Not tried |  |
| No prompt after launch | Launch, change nothing, open a file | No "save changes?" prompt | Pass |  |
| Folds remembered | Fold and unfold a few panels, close the app, start it again | The same panels are folded | Pass |  |
| View remembered | Leave the app in Render view, restart | It starts in Render view | Pass |  |
| View switches remembered | Change the view switches (grid, edges and so on), restart | They come back as you left them | Not tried |  |
| View switches survive Open | Change the view switches, then open another file | They stay as set | Not tried |  |
| Farm settings remembered | Change the farm URL, worker name, port and folder, restart | All four come back | Not tried |  |
| Window size | Resize the window, restart | Same size | Not tried |  |
| Maximised | Maximise, restart | Starts maximised | Pass |  |
| Window place, main monitor | Move the window, restart | Same place | Not tried |  |
| Window place, second monitor | Move it to the second monitor, restart; then unplug that monitor and start again | Opens on the second monitor; with it gone, opens on a screen you can see | Not tried | Needs you |
| Last Open folder | Open a file from some folder, restart, click Open | The dialog starts in that folder | Pass |  |
| Export folder | Save an image to a folder, restart, save an image again | The dialog starts in that folder | Not tried |  |
| Recent menu | Open three files, then click the clock button next to Open | The three files, newest first; clicking one opens it | Pass |  |
| Recent, missing file | Rename a recent file on disk, then pick it from the menu | A message that it is missing; it leaves the list; no crash | Not tried |  |
| Recent after Save as | Save as a new name | The new name is at the top of the menu | Pass |  |
| Corrupt preferences | Close the app, put junk in `%APPDATA%\Magic Mirror\preferences.json`, start | Starts with defaults; no crash | Not tried |  |
| Written on exit | Change a fold, close the app, open `preferences.json` | The file's time is now and it holds the change | Pass |  |

### Objects: name, position, turn, resize

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Rename, Enter | Select an object, type in the Name field, press Enter | The outliner shows the new name | Pass |  |
| Rename, click away | Type a name, click in the view | The name is kept | Not tried |  |
| Rename, Esc | Type a name, press Esc | The old name stays | Fail |  |
| Empty name | Clear the Name field, Enter | The object shows its default label; after saving, the file has no name for it | Not tried |  |
| Keys while typing | Type "ape" in the Name field | The letters go into the field; no tool changes (A, P, E) | Pass |  |
| Several selected | Select two objects | The Name field is off or shows that several are selected; nothing is renamed by accident | Not tried |  |
| Position typed | Type a new X, Enter | The object jumps there; one Ctrl+Z puts it back | Pass |  |
| Position scrub | Drag on the Y field | The object slides as you drag; one undo step for the whole drag | Not tried |  |
| Out of the grid | Type a very large X (5000) | Accepted: positions beyond MagicaVoxel's limit are allowed. The object moves there and stays selected | Pass |  |
| Position, several | Select two objects, change X | Both move by the same amount | Not tried |  |
| Position, animated | Select an object with position keys, change Z at a keyed frame | That key changes; other keys stay | Not tried |  |
| Position in a group | Select an object inside a moved group | The fields show where it is in the world; typing a value puts it there | Not tried |  |
| Turn buttons | Click each Turn button | Quarter turn each way about the object's centre; one undo step each | Pass |  |
| Turn keys | World view: R, then Shift+R | Turns one way, then back | Pass |  |
| Turn in MagicaVoxel | Turn an object, save, open in MagicaVoxel | Same orientation and place there | Not tried |  |
| Turn a group | Select a group, R | The whole group turns together about its centre | Pass |  |
| R while editing | Enter a model, press R | Marquee Rect is selected as before; nothing turns | Not tried |  |
| Greyed while editing | Enter a model, look at the Turn buttons | Greyed out | Pass |  |
| Resize, Corner | Set a larger size, Keep at Corner, Apply | The model grows; voxels stay at the low corner | Pass |  |
| Resize, Bottom | Same with Bottom | Voxels stay centred on x and y, on the floor | Not tried |  |
| Resize, Centre | Same with Centre | Voxels stay centred on all three axes | Pass |  |
| Shrink and undo | Resize smaller than the content, Apply, then Ctrl+Z | Voxels outside are cut; undo brings them all back | Pass |  |
| Resize while editing | Enter the model, resize it | Works, or is greyed with a reason; no crash | Not tried |  |
| New model size | Set the New model size row to 20 × 30 × 10, Add | A model of that size is added | Pass |  |
| Eye appears | Hover an outliner row | An eye shows at the row's right | Pass |  |
| Eye hides | Click the eye | The object disappears from the view; the eye stays on that row, shown as hidden | Pass |  |
| Eye shows | Click it again | The object is back | Pass |  |
| Long names | Give an object a very long name | The name is cut short; the eye is still reachable | Not tried |  |
| Scrollbar | With many objects, scroll the outliner | The eye is not under the scrollbar | Not tried |  |
| Panel width | Look at the Selection panel with the new rows | Nothing is cut off at the right edge | Pass |  |
| Group pivot | Select two objects, Ctrl+G, then R | The group turns about the middle of its contents | Not tried | New behaviour: say if you'd rather have the old pivot |

### Brushes, selecting and camera keys

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Repeat toggles show | Enter a model, look under Mirror | A "Repeat along" row with X, Y, Z | Not tried |  |
| Ctrl+1 / 2 / 3 | Press each | The matching toggle turns on and off | Not tried |  |
| Repeat Z, Attach | Turn on Z, attach one voxel | A full column through the model's height | Not tried |  |
| Repeat with Mirror | Mirror X and Repeat Z on, attach one voxel | Two columns, mirrored | Not tried |  |
| Repeat, Paint | Repeat X on, paint one voxel in a solid block | The whole row along X is painted; empty cells stay empty | Not tried |  |
| Repeat, Box | Repeat Y on, drag a box | The box is extended along all of Y | Not tried |  |
| Selections left alone | Repeat on, make a box selection | The selection is not repeated | Not tried |  |
| Surface button | Voxel brush, look at the shape buttons | A third button, Surface, after 2D and 3D | Not tried |  |
| Surface, Attach | Brush size 5, Surface, attach on a bumpy surface | One new layer that follows the bumps | Not tried |  |
| Surface, Erase | Same with Erase | Only the top layer under the brush goes | Not tried |  |
| Surface, Paint | Same with Paint | Only surface voxels under the brush are painted | Not tried |  |
| Region, Volume | Region select, Volume, click a part that touches other colours | Every connected voxel is selected, whatever its colour | Not tried |  |
| Region, Face | Region select, Face, click a flat side | Just the connected voxels on that face | Not tried |  |
| Region row layout | Look at the Region mode buttons | Four buttons on one row, none cut off | Not tried |  |
| Remove by Volume | With a selection, Shift+Alt click a part in Volume mode | That part leaves the selection | Not tried |  |
| Shift swap, Attach | Attach tool, hold Shift, drag | It erases for that stroke; Attach is still the tool afterwards | Not tried |  |
| Shift swap, Erase | Erase tool, hold Shift, drag | It attaches for that stroke | Not tried |  |
| Fill | Geometry brush, circle, Fill off then on | An outline, then a filled shape | Not tried |  |
| From centre | From centre on, drag a circle | It grows from where you pressed | Not tried |  |
| Filled circle | Fill and From centre on, attach a circle on the floor | A solid disc centred on the press point | Not tried |  |
| Align view button | Camera rail, click Align view (after Reset) | The camera snaps to the nearest straight-on view | Not tried |  |
| Key 6, key 5 | Press 6, then 5 | 6 aligns; 5 still resets the camera | Not tried |  |
| K | Move the camera at a frame with no key, press K | A camera key appears on the timeline at that frame | Not tried |  |
| K on an existing key | Go to a keyed frame, move the camera, press K | That key is updated; no second key | Not tried |  |
| Volume select on a big model | Region select, Volume, click a large solid model (200³ or more) | The selection appears without a long freeze | Not tried | Not measured in tests |

### Sky and Scene info

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Mie colour shows | Sky in Atmosphere mode, open Haze | A Mie colour control | Not tried |  |
| Mie colour renders | Sun low, set the Mie colour to orange | The glow round the sun turns orange | Not tried |  |
| Mie colour from file | Open a .vox saved by MagicaVoxel with a non-white Mie colour | The control shows that colour | Not tried |  |
| Unsaved mark | Change any atmosphere value | The scene is marked unsaved | Not tried |  |
| Round trip | Change the Mie colour and density, save, reopen | Both values come back | Not tried |  |
| MagicaVoxel reads it | Open that file in MagicaVoxel, look at its Atmosphere settings | The same values | Not tried |  |
| Untouched save | Open a file, change only a voxel, save | The file's atmosphere settings are unchanged | Not tried |  |
| Scene info present | Scroll to the bottom of the right column | A folded "Scene info" section | Not tried |  |
| Rows | Unfold it | Models, layers, materials, bounds and voxel counts for the open scene | Not tried |  |
| Selectable | Drag across a value | The text can be selected and copied | Not tried |  |
| Updates after an edit | Attach some voxels, look again | The counts changed | Not tried |  |
| Large scene | Open a big scene with Scene info unfolded, orbit | No slowdown | Not tried |  |
| New file | Open another file | The section shows the new file | Not tried |  |
| File render settings | Unfold File render settings | The render settings stored in the .vox | Not tried |  |
| Copy | Click Copy, paste into Notepad | The same text `prism inspect file.vox` prints | Not tried |  |
| HDR note | Open a scene whose sky uses an HDR image | A note that the HDR is not loaded | Not tried |  |
| Open HDR | Click Open HDR… and pick the image | The sky uses it; the note goes | Not tried |  |
| Empty scene | New scene, look at Scene info | Shows the empty scene (one model, no voxels); no error | Not tried |  |

### Library

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Empty state | Fresh run, open Library | "No folder" and a hint; no assets shown, nothing placed | Not tried |  |
| Folder menu | Click Folder… | Menu with "Choose folder…" and "Starter set" | Not tried |  |
| Starter set | Folder… → Starter set | 26 thumbnails in categories; label reads "Starter set"; no Add button | Not tried |  |
| Starter not remembered | Restart the app | Back to your folder (or No folder), not the starter set | Not tried |  |
| Back to folder | While on the starter set, Folder… → Back to your folder | Your folder's assets return | Not tried |  |
| Refuse without folder | No folder chosen, select an object, Add selection to library | Message says to choose a folder; nothing is written | Not tried |  |
| Add button disabled | Nothing selected | Button greyed, hover text explains why | Not tried |  |
| Add one object | Choose an empty folder, select one object, Add, name it, type a new category, Save | Thumbnail appears; folder has `category/name.vox`, `.ppm`, `index.json` | Not tried | Use a scratch folder, not your real library |
| Category chips | Open the Add form in a library with categories | Chips shown; clicking one fills the category field | Not tried |  |
| Add several | Select 2+ objects (one a group), Add, Save | One asset; placing it gives one group with the same layout | Not tried |  |
| Scene unchanged by Add | After Save, check the undo list and the scene | No new undo step; the scene is not marked changed | Not tried |  |
| Round trip | Place the asset just saved next to the originals | Same shape and colours | Not tried |  |
| Name clash | Save a second asset with the same name | A second file `name_2.vox`; both listed | Not tried |  |
| Remove | Right-click an asset → Remove from library… → Remove (name) | Thumbnail gone; .vox and .ppm deleted; other assets intact | Not tried | Scratch folder only |
| Remove needs two clicks | Right-click → Remove from library…, then click elsewhere | Nothing is removed | Not tried |  |
| Click to place | Click a thumbnail | Lands at the camera target as before; one Ctrl+Z removes it and its palette colours | Not tried |  |
| Drag to ground | Drag a thumbnail onto empty ground, release | Box outline follows the pointer; the asset lands there on the ground | Not tried |  |
| Drag onto a surface | Drag onto a roof or the top of an object | It stands on that surface | Not tried |  |
| Drag onto a side | Drag onto a wall face | It lands beside the wall, on whatever is below | Not tried |  |
| Drag cancelled | Start a drag, release over a panel | Nothing is placed; the name label disappears | Not tried |  |
| Drag undo | Drop an asset, Ctrl+Z once | Fully gone, including added palette colours | Not tried |  |
| Drag in Render view | Switch to Render, drag an asset onto the image | Outline shown; the asset is placed and the render restarts | Not tried |  |
| Drag while editing a model | Enter a model, drag an asset in | Message "Leave the model (Esc) to add an asset"; nothing is placed | Not tried |  |
| Drag label and cursor | While dragging | Asset name follows the pointer; grabbing cursor | Not tried |  |
| Scroll still works | Wheel-scroll the right column over the thumbnails | Scrolls normally | Not tried |  |
| Missing picture | Delete an asset's .ppm, Reload | Thumbnail still shows (drawn from the .vox) | Not tried |  |
| Paste across files | Copy an object in scene A, open scene B with a different palette, Ctrl+V | Colours look as in A; status mentions colours added; one undo | Not tried |  |
| Paste in the same file | Copy and paste within one scene | Unchanged behaviour; no palette changes | Not tried |  |
| Assistant list | Ask the assistant to list library assets | Lists the current folder or starter set; with none chosen, it says to choose one | Not tried |  |
| Assistant place | Ask it to place an asset at \[0,0\], rotated a quarter turn | Placed on the ground, turned; one undo | Not tried |  |
| Assistant save | Ask it to save an object as "foo" | Appears in the Library panel under My assets | Not tried |  |

### Assistant

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Tool rows | Ask Claude "add a small red cube" | Each tool call is one dim row: wrench, label, short summary, a check when done; no duplicate rows | Not tried |  |
| Own calls not marked external | Same chat | No "From another Claude app" heading above the panel's own calls | Not tried | If they do show there, tell Claude: that is a known risk |
| Summary glyphs | Ask Claude to move an object and resize a model | →, × (and ° on a rotate) show as characters, not boxes | Not tried |  |
| Tool error | Ask Claude to draw into model 999 | Row followed by a red line with the error | Not tried |  |
| Preview inline | Ask Claude to render a preview | Image under the "Rendered a preview" row, about 240 px wide | Not tried |  |
| Enlarge | Click the image, then click again | Grows to the column width (at most its own size), then shrinks back | Not tried |  |
| Previews freed | Click New chat after several previews | Transcript is empty and the app stays responsive | Not tried |  |
| Undo this reply | After a reply that added and drew a model, click Undo this reply | Everything from that reply is gone in one go; the view is correct; the row reads "Undone. Redo (Ctrl+Y) brings it back." | Not tried |  |
| Redo | Press Ctrl+Y once | The whole reply is back; the button is offered again | Not tried |  |
| Ctrl+Z granularity | After a new reply with several tool calls, press Ctrl+Z once | Only the last tool call is undone | Not tried |  |
| Buried | After a reply, paint a voxel yourself | Button greyed; hovering explains to undo your change first; after Ctrl+Z it is enabled again | Not tried |  |
| Selection doesn't bury | After a reply, click an object | Button stays enabled | Not tried |  |
| No button | Ask a question that changes nothing | No "Undo this reply" row | Not tried |  |
| Settings undo | Ask "lower the sun", then Undo this reply | Sun returns to where it was and the render restarts | Not tried |  |
| Camera keys undo | Ask for a camera orbit, then Undo this reply | Camera keys are gone from the timeline | Not tried |  |
| While busy | During a running reply, hover an older reply's button | Disabled, "Wait for the assistant to finish" | Not tried |  |
| External rows | From another Claude session connected over MCP, call `get_scene` and `set_frame` | Rows under one "From another Claude app" heading, with summary and check | Not tried | Needs a second Claude app on your PC |
| External preview | From the other session call `render_preview` | Image appears under its row | Not tried | Needs a second Claude app |
| External during chat | Make an external call while a panel reply runs | It appears under the external heading, not as the panel's | Not tried | Needs a second Claude app |
| Large scene | Undo this reply on a scene with thousands of objects | Completes after one rebuild pause; the view is correct | Not tried |  |
| Copy chat | Click Copy chat and paste | Tool rows appear as `[Label summary]`, external ones prefixed "another Claude app:" | Not tried |  |

## 0.13.4 — Rust stands alone; rotated-model picking fix

The shaders now live in `rust/shaders/`, so this is the first build of the app from their new place: the first row is the one that matters. `prism` is `rust/target/release/prism` after `cargo build --release` in `rust/`.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| App still renders | Pull main, rebuild and run the app, open a scene, switch between Render and Model view | Both views look as before; status bar reads v0.13.4; nothing about shaders in the Log | Not tried |  |
| Editing a rotated model | Open `test-scenes/03-rotations.vox`, double-click "L-r52" (or "L-r17"), hover and click voxels with Attach | The highlighted or added voxel is the one under the pointer, not one cell to the side | Not tried |  |
| Inspect | `prism inspect test-scenes/match/fog-d005.vox` | Version 200, 6 models, names slab, red, green, blue, white, ball, grid 80×80×26, 19712 voxels | Not tried |  |
| Unknown setting | `prism render test-scenes/01-diffuse.vox x.png --set cam.yawn=3` | `error: unknown setting cam.yawn` and no image | Not tried |  |
| Scoring without Node | `python3 tools/match-score.py --only 01-diffuse --check test-scenes/reference/baseline-scores.json` | Builds prism if needed, blur about 0.44, "OK" | Not tried |  |
| Farm in Rust | `prism coordinator --port 8090`, send a 2-frame job from the app's Farm panel, then `prism http://127.0.0.1:8090 --once` | Two PNGs (and an mp4 if ffmpeg is installed) in `farm-output/<name>-<id>/` | Not tried |  |

## 0.13.3 — Native app atmosphere defaults

The app's Sky panel still started at the old Brightness 0.8, so atmosphere skies rendered 20% dimmer in the app than in the scoring. Do these before the atmosphere checks in 0.13.0 and 0.13.1.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Atmosphere defaults | Open any scene, set Sky to Atmosphere, look at the Sky panel | Brightness reads 1.00 and Rayleigh colour is 45 / 104 / 255 (a deeper blue than before) | Not tried |  |
| Atmosphere against MagicaVoxel | Render an atmosphere scene with the sun 25° to 60° up and compare with MagicaVoxel | Sky and sunlit surfaces are as bright as MagicaVoxel's, not dimmer | Not tried |  |

## 0.13.2 — Clouds with TR-Shadow

Test file: `cloud_mandelbulb.vox`. The status bar should read v0.13.2. MagicaVoxel renders of this scene at the same camera are `cl_cloud_mandelbulb*.png` in MagicaVoxel's `export` folder (TR-Shadow off, on, and with MIS-Reflect and MIS-Scatter added).

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Default switches | Render view, Density 0.08, TR-Shadow off | A saturated blue cloud with a hard dark shadow, as in MagicaVoxel | Not tried |  |
| Cloud with TR-Shadow | TR-Shadow on, MIS-Scatter off | A lighter blue cloud with a soft grey shadow, the same as MagicaVoxel with those switches | Not tried |  |
| MIS-Scatter changes the cloud | TR-Shadow on, switch MIS-Scatter on | The cloud gets clearly brighter and bluer, as in MagicaVoxel; the shadow stays the same | Not tried |  |
| No solid block in a thin cloud | Set the cloud's Density to 0.02, render 200+ samples | An even, faint cloud with no solid blue block on the right and no bright squares where it meets the ground | Not tried |  |
| Speed with TR-Shadow | TR-Shadow on, MIS-Scatter off, watch samples per second | About the same speed as with TR-Shadow off (it was about half) | Not tried |  |

## 0.13.1 — Subsurface, atmosphere densities, rough glass

The status bar should read v0.13.1 (pull main and rebuild first). The average difference from MagicaVoxel across the 52 references is now 1.15 levels out of 255.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| SSS block is solid | Give a block the Cloud material with medium SSS; set Density to 0.25, then 0.01, then 0.0005 | Opaque with crisp edges at every density; only a little brighter on the sunlit side at high density. No see-through noise | Not tried |  |
| SSS is lit by the sun | Same block, sky intensity 0, sun on | Sunlit faces are bright; shadowed faces glow softly near the lit edges; not black | Not tried |  |
| SSS colour | Paint SSS blocks white, mid grey and a saturated colour | White reads as a soft, slightly dim white solid; shadowed faces of the coloured one are more saturated than lit faces | Not tried |  |
| Rayleigh density | Atmosphere sky, sun about 25° up; raise Rayleigh density from 0.4 to 1 | Sky turns ochre, grading to orange at the horizon; white surfaces are lit yellow. At 0.4 it looks as in 0.13.0 | Not tried |  |
| Mie density | Same scene; raise Mie density from 0.4 to 1 | A deeper, greyer blue sky with a dimmer horizon band; the scene is slightly dimmer | Not tried |  |
| Sun below the horizon | Atmosphere sky; set sun pitch to -5 | The whole image is black; at pitch 0 or above the light comes back | Not tried |  |
| Underside on the ground | Ground on; put the camera below a model resting on the ground and look up | The underside is pure black; the sky above looks normal | Not tried |  |
| Orthographic ground | Switch the camera to orthographic with the ground on | The ground has the same brightness edge to edge, matching the perspective view's near ground | Not tried |  |
| Glass index and roughness | Glass block in front of a pattern: IOR 1.0, then 1.5; then Roughness 0.1, 0.3, 0.6 | At 1.0 the block is invisible apart from its shadow; rising roughness blurs the pattern progressively, still recognisable at 0.6 | Not tried |  |
| Blend transparency | Blend block with Transparency 0.2, 0.6, 1.0 in front of a pattern | 0.2 is nearly solid and not glowing from inside; 1.0 looks like tinted rough glass | Not tried |  |

## 0.13.0 — Sky, fog, bloom, media and rotation matched to MagicaVoxel

Fitted against 52 MagicaVoxel reference renders; the 0.12.1 media values are replaced by measured ones. Compare each check with the same scene in MagicaVoxel at its default sampling switches. Expect a stronger sun and darker, bluer shadows than before in any scene with the atmosphere sky.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Atmosphere sky | Open a scene that uses the atmosphere sky with the sun 25° to 60° up, Render view | Deep blue sky grading to a pale horizon, dark blue shadows, as in MagicaVoxel | Not tried |  |
| Low sun | Set the sun about 6° up and look toward it | A warm band at the horizon around the sun; the frame is not blown out to white | Not tried |  |
| Sun off | Same scene, sun intensity 0 or the sun switched off | Sky and scene go black, as in MagicaVoxel | Not tried |  |
| Uniform sky | Open a scene with the plain uniform sky and the sun on | Same overall brightness as MagicaVoxel; sun shadows read a little stronger than in 0.12 | Not tried |  |
| Fog | Turn fog on (density 5 to 30) with a low sun | No hard sun shadows, a soft glow toward the sun, far ground dissolving into the fog, little noise | Not tried |  |
| Bloom colour | Open the lamp test scene with bloom on | The lamp glows in its own warm colour, not white or blue | Not tried |  |
| Bloom Size and Aspect | Raise Size, then Aspect | Size adds a tight halo without widening the glow; Aspect stretches it sideways | Not tried |  |
| Absorb, scatter and emissive media | Open `media_test.vox` and compare each cube with MagicaVoxel | Tint and see-through depth match at low and high density | Not tried |  |
| Glass | Look through a clear glass block at something behind it, TR-Shadow off, then on | Sharp view through (not frosted), less grain; a full dark shadow with TR-Shadow off, tinted light through it with TR-Shadow on | Not tried |  |
| Rotated models | Open a scene with objects rotated 90° or 180° next to unrotated ones | They sit exactly where MagicaVoxel puts them (they were one voxel off) | Not tried |  |
| Your own scene | Render `pond_anim.vox` and compare with your MagicaVoxel render | Closer overall; note anything that got worse | Not tried |  |
| Subsurface (not matched yet) | Look at a subsurface cube | Still off: MagicaVoxel shows an opaque, sunlit solid. Note only if it looks worse than 0.12.1 | Not tried |  |

## 0.12.0–0.12.1 — Media: absorb, scatter, emissive, subsurface

Test file: `magic mirror test\media_test.vox`. Front row, left to right: cloud scatter, glass absorb, glass subsurface, cloud emissive. Behind: blend scatter.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Media picker | Select a Glass, a Blend and a Cloud colour in the palette | Each shows Media (Absorb, Scatter, Emissive, Subsurface); Scatter and Subsurface also show Phase | Not tried |  |
| Saved like MagicaVoxel | Change a colour's Media, save, open the file in MagicaVoxel | MagicaVoxel shows the same media type | Not tried |  |
| Matches MagicaVoxel | Render media\_test.vox in both apps from about the same view | Same character for each cube; note which ones are too bright, too dark, too dense or too thin | Not tried |  |
| Emissive glows | Render the pink cube in a dark scene (sun off) | It glows by itself | Not tried |  |
| Older files | Open a few of your scenes with glass or blend media (simcity\_v2, white-gabled-townhouse, lighthouse) | They render with the medium MagicaVoxel shows for them | Not tried |  |

## 0.11.3 — Clouds

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Cloud vs MagicaVoxel | Open `cloud_mandelbulb.vox`, Render view, frame it like your MagicaVoxel render | Soft and even like MagicaVoxel: no dark blotches inside | Not tried |  |
| Cloud on the ground | Look at where the cloud's bottom touches the ground | No bright flat squares on the ground under it | Not tried |  |
| Other clouds and smoke | Render a scene of yours with clouds, smoke or glass on the ground (e.g. the pond's water) | Nothing got darker or brighter than before, apart from the fixes above | Not tried |  |

## 0.11.2 — On switch, locked lights, timeline paste

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| On in the Lights panel | Select a light: untick On, tick it again | The light switches off and on; with its On row keyed, a key appears at this frame | Pass |  |
| Key on and off from the panel | Key On at 0, go to 15, untick On, play | A key appears at 15 and the light switches off there | Pass |  |
| Locked Lights layer | Lock the Lights row, then try the panel's add buttons, delete, the fields, + on the bar, a property key button and Delete | Nothing changes; the panel says it's locked | Pass |  |
| Cut and paste keys | Select a light, select an Intensity key, Ctrl+X over the timeline, move the frame, Ctrl+V | The key moves; no new light appears | Pass |  |

## 0.11.1 — Layer locks, light visibility

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Lock a layer | Click the lock on the water layer's row, then click the water in the Model view | The click goes through to whatever is behind; the lock turns amber | Pass |  |
| Locked layer elsewhere | With it locked: drag a rectangle over it, Ctrl+A, click its objects' rows in the timeline | None of them get selected | Pass |  |
| Locks are saved | Save, close and reopen | The layer is still locked; MagicaVoxel opens the file as before | Pass |  |
| Lock the Lights layer | Lock the Lights row, try to click and drag a light's marker | Markers are dimmed and can't be picked or moved | Pass | If the light layer is locked, you can still add lights through the Lights panel. That shouldn't be allowed |
| Lights row with no lights | Open a scene without lights | The Lights row is there anyway | Pass |  |
| Light eye vs On | Key On at 0 (on) and 15 (off); then hide the light with its eye | The eye hides it at every frame and doesn't add keys; showing it again brings back the On keys' behaviour | Fail | How do I key the light on or off. There's no property for it in the Lights panel. |
| Property row selection | Click a light's Intensity row, copy an Intensity key, click another light's Intensity row, paste | Only the clicked row highlights; the key lands on that row | Fail | Cut and paste seems to paste the layer value but it also creates another light |

## 0.11.0 — Lights in the timeline

Add two or three lights to a copy of the pond first.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Lights rows | Open the Lights row under Camera, then a light | A row per light; under a light, a row per property that fits its kind (a spot has Cone and Edge, an area has Size) | Pass |  |
| On / off over time | On a light's row, click its eye at frame 0; key the On row at 0 and 15 with different states, play | The light switches at frame 15 in the Render view; On keys are squares | Pass | The light layer should also show regardless if there are any lights or not. The eye icon is not a good representation if the light is keyed to be on or off. It should be visibility that's the actual value for the light to be turned on or off.  <br><br> |
| Ramp intensity | Key Intensity at 0, go to 20, change Intensity in the Lights panel, play in the Render view | A key appears at 20 by itself; the light ramps up between them | Pass |  |
| Animate position | Key Position at 0, go to 30, drag the light's marker in the Model view, scrub | The marker and the light move between the keys | Pass |  |
| Rotation the short way | Key Rotation with yaw 170, then -170 at a later frame | It turns 20° through 180, not 340° the long way | Pass |  |
| Key editing | Drag a property key, Shift-select two and Delete, right-click one for Ease in and out | Same as object and camera keys | Pass |  |
| Copy and paste | Copy an Intensity key, select another light, paste at another frame | It lands on that light's Intensity row | Fail | Or at least it might work, but select the layers below a light selects all the properties which makes it really confusing what's selected and what I'm copying and pasting |
| + and − | Select a light (nothing else), press + then − on the bar | + keys every property at this frame; − removes them | Pass |  |
| Export and save | Render an animation with animated lights; save, close and reopen | The exported frames show the animation; the keys come back | Pass |  |

## 0.10.4 — Roll direction, gizmo direction, reset camera

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Roll matches MagicaVoxel | ease\_demo: Roll 15, store in slot 3 (S), save, open in MagicaVoxel, load slot 3 | Same tilt as Magic Mirror, not mirrored | Pass |  |
| Orbit gizmo direction | Drag each arrow and ring | The camera moves the way you drag (the scene goes the other way) | Pass |  |
| Gizmo switch label | Look at the Model view toolbar | The switch reads Orbit gizmo, and its tooltip says what it does | Pass |  |
| Reset camera | Press 5; then move the view and click the new reset button next to Frame the selection | Yaw, pitch, roll and target go to 0; distance and field of view stay | Pass |  |

## 0.10.2–0.10.3 — Angles wrap, perspective slots fixed, camera gizmo

The "crazy" MagicaVoxel views were a lens bug, not roll: perspective camera slots were saved with the wrong `_frustum`, so MagicaVoxel opened them with a lens of nearly 180°. Re-save the slot from 0.10.2 before testing; slots saved by older versions stay wrong.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Turn angle wraps | Drag a Turn angle field right past 360 and keep going; then left past 0 | It goes 359 → 0 → 1 and the model keeps turning; left goes 0 → 359 | Pass |  |
| Other angles wrap | Drag camera Yaw and Roll, a light's Yaw, and Sun Yaw past their ends | Each comes round to the other end and keeps going | Pass | Does pitch follow the same? Or is that distinctly up and down? |
| Smooth stays on | Turn Smooth on, drag a Turn angle field, let go | Smooth is still ticked and the result is smoothed | Pass |  |
| Perspective slot in MagicaVoxel | In ease\_demo, store a perspective view in slot 3 (S), save, open in MagicaVoxel, load slot 3 | Same view as in Magic Mirror: same lens, no wide-angle distortion | Pass |  |
| Roll in MagicaVoxel | Same, with Roll 15 | MagicaVoxel shows Roll 15 and the same tilt | Fail | It looks better in magicavoxel but it appears to be the mirror'd 15: "claude vox\\magic mirror test\\Screenshot 2026-12-02 015842.png" "claude vox\\magic mirror test\\Screenshot 2026-12-02 015847.png" |
| Camera gizmo | Model view, nothing selected: drag each arrow, then each ring, at the centre of the view | Arrows slide the view along that axis; rings orbit round it; the scene follows the pointer and the picture never tips over | Change it | The dragging seems to to be reversed in all axis as you drag. And the camera icon is not super obvious on what it does. Also the hotkey5 should reset the camera to 0's and there should be a button for that too in the camera tool bar |
| Gizmo switch | Click Camera in the Model view's toolbar; select an object | The gizmo hides; it also hides while something is selected or being edited | Pass |  |

## 0.10.1 — Rotate rings, light shortcuts, easier move arrows

Fixes from the 0.10.0 notes below. Test on a copy of the koi pond.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Rotate rings | Edit a small model, Transform tool → Rotate, drag the blue ring, then hold Shift while dragging | Three rings appear; the model turns as you drag; Shift snaps to 15°; the Turn fields show the angles | Pass | The action feels good and I love the model resizes as you rotate. |
| Live Turn fields | Drag a Turn angle field left and right | The model turns as you drag; with Smooth on it gets smoothed when you let go | Pass | Dragging with the smooth turned on turns itself off after you rotate. It should leave itself on. Although I'm not certain if we should have a smooth mode at all. The rotation is pretty good at the rotations without creating too many stray voxels. |
| Undo keeps you editing | Turn or resize a model, then Ctrl+Z and Ctrl+Y | You stay in the model; the turn or size goes back and comes again | Pass |  |
| Ctrl+D deselect | While editing, select some voxels, press Ctrl+D | Nothing is selected (in the world, Ctrl+D still duplicates) | Pass |  |
| Move arrows | Select an object next to others, grab its arrows near the edge of the arrow, and click (don't drag) on an arrow | The arrow moves the object every time; a click on an arrow selects nothing else | Pass | I think we need the same kind of controls on the camera because it's very hard to tell which way the camera is gonna go when you drag it in the a direction. |
| New light at the camera | Add a spot light, then orbit the view | It starts where the camera was, shining where it looked | Pass |  |
| Light sizes | Add a sphere, an area and a spot light; change radius, size and cone | Model view shows the ball, the rectangle and the cone, and they follow the fields | Pass |  |
| Light undo | Move a light (marker drag or fields), delete one, then Ctrl+Z a few times | Each move or delete comes back in one step | Pass |  |
| Light keys | Select a light: Delete; Ctrl+D; Ctrl+C then Ctrl+V; arrows and Page Up / Down; F; Esc | Deletes; duplicates; pastes a copy; nudges it (Shift: 10); looks at it; lets go | Pass |  |
| Roll sign | Set Roll to 15 in Magic Mirror, store it in a slot, save, open in MagicaVoxel and load that slot | MagicaVoxel's Roll field says 15 and the picture tilts the same way | Fail | "claude vox\\magic mirror test\\Screenshot 2026-12-02 012846.png"<br><br>vs<br>"claude vox\\magic mirror test\\Screenshot 2026-12-02 012945.png"<br>Another strange view |
| Roll view in MagicaVoxel | Same file: compare the two views side by side | They match. If not, send both screenshots (MagicaVoxel may turn roll in a different order) | Fail |  |

## 0.10.0 — Lights, any-angle turns and camera roll

Test on a copy of the koi pond (`pond_anim.vox`). Lights and adjustable turns are saved in `<name>.vox.mm.json` next to the scene.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Camera roll | Set Roll (next to Yaw and Pitch) to 15, then right-drag | The picture tilts clockwise; right-drag still follows the mouse | Pass |  |
| Roll keys | Key the camera with roll 0 at frame 0 and roll 30 at frame 30, then play | The roll animates between the keys | Pass |  |
| Roll in MagicaVoxel | Store the view in a camera slot with S, save, open in MagicaVoxel, load that slot | MagicaVoxel tilts the same way (the sign isn't confirmed yet) | Fail | The view looks crazy "claude vox\\magic mirror test\\Screenshot 2026-12-02 003846.png" |
| Click to focus | Render view, Aperture above 0: click a near voxel, then a far one | The sharp area moves to each; the status line gives the focus distance | Pass |  |
| Alt + click colour | Render view: Alt + click a lily pad | The brush colour becomes the lily pad's | Pass |  |
| Add lights | Lights section: add each of the five kinds; switch to the Render view | Each lights the scene and none is visible as an object; try spot cone and edge, area size and roll, sphere radius | Pass | If we're going to add size modifiers, then in the model mode we need to show the size of that light given the defined size in the modal. Also ctrl z doesn't seem to work here. Make sure all the normal keyboard shortcuts work here. Also how does the Aim at target work? I think when we add lights it should auto do from camera. |
| Light markers | Model view: drag a light's marker; click another light's marker | The light moves across the view; a click selects that light in the panel | Pass |  |
| Switch lights off | Click a light's eye, then the layer's eye | The light, then all lights, stop lighting the render | Pass |  |
| Lights are saved | Save, close and reopen the scene | The lights come back as they were | Pass |  |
| Any-angle turn | Edit a small model, set Turn Z to 37, then 52, then 0 | It turns each time from the original; 0 brings it back exactly. Repeat with Smooth on | Change it | The ctrl z after setting rotation will exit edit mode. Also, when dragging the angles, it should auto update the model right away. In transform mode, when selecting the rotate icon, a orb of axises should appear over the voxel model indicating the rotations in the 3 directions. Look at how magicavoxel does this |
| Turn a selection | Select a few voxels, turn them | Only the selection turns, and stays selected | Pass | Need a ctrl + d to deselect in edit mode |
| Turn becomes final | Turn something, paint one voxel, then turn again | The new turn starts from the painted model | Pass |  |
| Size fields | While editing, shrink a model with the Size fields in the top bar, then Ctrl+Z | Voxels outside the new size are gone; undo brings them back | Pass |  |

## 0.9.0 — Asset library

Batch 1 (39 assets from about 30 files) is in `claude vox\asset library`, in category folders. Pull and rebuild first.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Point at the library | Right column → Library → Folder…, pick `claude vox\asset library` | Category tabs and a 3-column grid of thumbnails appear; the folder is remembered after a restart | Pass |  |
| Browse | Click each category tab; type "beaver" in search | Tabs filter the grid; search narrows to the two beavers | Pass |  |
| Place an asset | Open any scene, click the AT-ST walker | It lands on the ground at the camera target, selected, and the log names it | Pass |  |
| Undo a placement | Ctrl+Z once | The whole asset goes in one step, and any palette colours it added are restored | Pass |  |
| Palette matching | Place Kaneda's bike into a scene with a different palette | Colours look right; exact matches reuse slots, new colours take unused slots, and existing voxels keep their colours | Pass |  |
| Animated asset | Place the cinnamon bun or Calcifer, play the timeline | The animation plays in the new scene | Pass | Cinnamon bun seems to have no animation |
| Open in MagicaVoxel | Open a few library .vox files in MagicaVoxel | Each opens as one object (or one group) sitting on the ground, centred | Pass |  |
| Review the batch | Look over the gallery I sent: names, categories, anything missing or wrong | Tell me what to fix before I do the other \~340 files | Not tried | I think I need manually go into each file and tell the details. We will leave that for a later time as it's quite time consuming. I might need to place only the best (usually newer) assets since the ai will use them as examples |

## 0.8.5: Save as button

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Save as | Hover Save, then the new file-with-plus icon next to it; click Save as, pick a new name | Save's tooltip names the file it overwrites; Save as asks for a name, writes the new file, and the top bar and status show you're on it now; the original is unchanged | Pass |  |
| Save after Save as | Change something, click Save | It saves to the new file, not the original | Pass |  |

## 0.8.4: rename in place

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Rename in place | Right-click a layer (try the bottom of 16), Rename…, type, Enter; again with Esc; again clicking elsewhere | A small field right over the layer's name; Enter or a click elsewhere renames, Esc cancels; typing never loses focus | Pass |  |

## 0.8.3: layer fixes, range select

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Rename box | Add layers until there are 16; right-click the bottom one, Rename…; type a long name, Enter | A Rename layer box in the middle; text sits centred in the field; typing never loses focus or selects the camera; Esc cancels | Pass | The modal that appears for the rename is too big. I liked it when it was closer to the timeline like before. |
| Remove deletes | Put objects on a layer, right-click it, Remove layer; then Ctrl+Z | The layer and its objects go; one Ctrl+Z brings both back | Pass |  |
| Shift range | In the timeline (or outliner) click one object, Shift-click another a few rows down | Everything between is selected too | Pass |  |

## 0.8.2: layers

MagicaVoxel always has 16 layers (0-15); the timeline lists the ones in use.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Add layer | Click the layers button left of the timeline's zoom slider | A new row "Layer N" (the first unused number) | Pass |  |
| Rename | Right-click the layer row, type a name, Enter (or Rename) | The row shows the new name; the menu stays open while you type | Pass | Text area for the layer rename looks unaligned in the text box. It's too much to the top and left. I tried to rename the bottom layer of 16 and when I started to type, the box lost focus and the timeline selected the camera |
| Move objects | Select objects (top level), right-click a layer, Move the selected objects here | They're listed under that layer now | Pass | Shift selection in the timeline only selects one at a time to the added selection. Should try to add things in a sequence as a group |
| Remove layer | Right-click a layer with objects, Remove layer; then Ctrl+Z | Its objects join the layer above (or below) and the row goes; one Ctrl+Z brings it all back | Change it | It should delete the objects with the layer instead of moving it around |
| 16 at most | Keep adding layers | After 16 the status says they're all in use | Pass |  |
| In MagicaVoxel | Save as a new file and open it in MagicaVoxel | The layer names show there and objects are on the right layers | Not tried |  |

## 0.8.1: arrow direction

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Left / Right | Edit a model; press Left, then Right | They shift the voxels the other way from 0.8.0 (Up / Down and Page Up / Down unchanged) | Not tried |  |

## 0.8.0: keyed ungroup, eases in MagicaVoxel, arrow keys, palette layout

Test files in the magic mirror test folder: nest.vox, ease\_demo.vox, ease\_out\_baked.vox.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Ungroup keyed | In nest.vox group red and green; key the group at 0 and 20 (move it between), set an ease; Ctrl+Shift+G; scrub | Red and green move exactly as before at every frame, now with their own keys (more keys along the eased part) | Pass |  |
| Eases in MagicaVoxel | Open ease\_demo.vox, set green's key 0 to Ease out, save as a new file; open that in MagicaVoxel and step frames | MagicaVoxel shows the same eased slide (fast start, slow end) | Pass |  |
| Baked keys hidden | Reopen that saved file in Magic Mirror | The timeline shows just the keys you set, with the ease out still on key 0 | Pass |  |
| Arrow keys | Edit a model; press the arrows, Page Up / Down, Shift + arrow | The model shifts one voxel (Shift: 10), wrapping round its edges; with a selection, only that moves and stays selected; Ctrl+Z undoes | Pass | add the left and right arrow keys loop in the other direction |
| Palette layout | Look at the palette | Colour 1 at the bottom left, rows going up, like MagicaVoxel; clicks, drag boxes and tooltips match | Pass | What is flagging supposed to do? |
| Earlier ease check | Open ease\_out\_baked.vox in MagicaVoxel (I already did: it plays eased) | Green covers about three quarters of its slide by frame 15 | Pass | Claude: Pass |

## 0.7.4: copy and paste colour sets

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Copy a set | Select three colours (drag or Shift-click), Ctrl+C over the palette; click an empty colour, Ctrl+V | The three land as a run from that colour, in the same order and spacing, and are selected | Pass |  |
| Onto a matching set | Copy three colours; select three others anywhere; Ctrl+V | Each goes onto one of the selected, in order | Pass |  |
| One onto many | Copy one colour; select several; Ctrl+V (or menu → Paste colours and materials) | Every selected colour becomes the copied one; one Ctrl+Z undoes | Pass |  |
| Selection grid | Edit a model, Ctrl+A | The grid on selected voxels is light grey, not white | PassNot tried |  |

## 0.7.3: palette drag, picker, selection outline

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Palette drag | Drag across the palette; then Shift-drag another box | A box of colours is selected from where you pressed; Shift adds the second box | Pass | Drag selection works. But copying and pasting the colors don't seem to work. It only pastes the first selected color. I think it should ideally paste the set of colors that were selected |
| Menu order | Right-click a colour | Copy / Paste material come before Copy / Paste colour and material | Pass |  |
| No extra icons | Look above the colour editor | The two copy / paste icons are gone | Pass |  |
| HSV picker | Switch to HSV, click the colour swatch | A square + hue bar with H, S, V sliders below; switching to RGB in either place switches both | Pass |  |
| Selection outline | Edit a model, Ctrl+A | Voxels keep their colour with a white grid outline; zoomed far out they get a light tint | Pass | White grid needs to be a little off white. Maybe just a touch of grey. |
| Move on x (retest) | Edit stairs in nest.vox, Move tool, drag on the top face in both directions; on a side face facing x, Shift-drag | Top face: moves along x and y (looping); side face: plane moves, Shift moves along x | Pass | Turns out the model I was trying to loop was same all along its x-axis  |

## 0.7.2: palette, colour editor, mode order, Move loops

Test file: nest.vox.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Mode order | Double-click a model to edit it | Mode buttons: Box, Face, Voxel, then Geometry (and Pattern after a copy) | Pass |  |
| Move loops | Tools → Transform → Move; drag the model (or a selection) past an edge | What goes past one side comes back on the other, along the axes you drag | Fail | I can drag and move the model in the z and y axis but not the x |
| Several colours | Click a colour, Shift-click another, Ctrl-click a third | A run plus the Ctrl one are outlined; the brush is the last clicked | Pass |  |
| Palette menu | Right-click a colour | MagicaVoxel's actions plus colour+material and material copy/paste; edit-only ones greyed outside edit mode | Pass | Copy material and Paste material should be above copy and color and material and paste color and material |
| Copy/paste material | Set a colour to Metal; right-click it, Copy material; select three others; right-click one, Paste material | All three get the metal mark and keep their colours; one Ctrl+Z undoes all three | Pass | There needs to be a drag and selection box for the palette. |
| Colour codes | Right-click, Copy colour code; select some colours; right-click, Paste colour code. Also paste #3366ff into the code field | The code lands on every selected colour; the field changes the brush colour | Pass | Remove the 2 icons with the Copy material and color and Paste material and color. Switching to hsv should also update the color picker modal to hsv |
| Sort palette | Select a few colours; right-click, Sort palette → By hue | They reorder by hue; the model looks the same; Ctrl+Z undoes | Pass |  |
| RGB / HSV, 255 / hex | Click HSV, then click one of the numbers | Sliders become H, S, V; numbers switch between 0-255 and hex | Pass |  |
| Voxels by colour | While editing, select a colour, right-click, Select voxels by colour (try Shift, Shift+Alt) | Those voxels are selected (added, removed) | Pass | Selection voxels are too bright with the white also being on the face. Make it just be a white grid outline. |
| Random / flag | While editing, select a few colours and some voxels; Random voxel colours; then Flag selected voxel colours | The voxels get random picks from those colours; Flag selects the colours they use | Pass |  |
| Mask unused | Right-click, Mask unused voxel colours | Unused colours dim (the edited model's, else the scene's); again to undim | Pass |  |
|  |  |  |  |  |

## 0.7.1: tool column, camera link, one undo for mixed keys

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Tool column | Open a file in the Model view; select an object, then double-click it to edit | A narrow column, buttons three to a row everywhere (Objects, Mode, Attach/Erase/Paint, Tools, options, Mirror, clipboard, Model, undo) | Pass |  |
| Render column | Switch to Render | The settings column is wide again, as before; back in Model it's narrow | Pass |  |
| Camera link | Key the camera at 0 and 30 (different views); click the link icon left of the camera on the Camera row; scrub | The icon turns amber (broken link); the view stays put as you scrub, and you can orbit freely | Pass |  |
| Link again | Click the link icon again | The view jumps back onto the keys and follows them while scrubbing | Pass |  |
| Renders still keyed | Unlink, then export or farm-render a few frames | The frames follow the camera keys, not your free view | Pass |  |
| Several keys (retest) | Select a camera key and an object key, right-click, pick a new ease, Ctrl+Z once | Both eases go back with one Ctrl+Z; no keys disappear | Pass |  |

## 0.7.0: key eases and groups

Test files in the magic mirror test folder: ease\_demo.vox (the green bar slides 40 voxels from frame 0 to 30) and nest.vox.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Ease menu | Open ease\_demo.vox; open Layer 0; right-click green's key at 0 | A menu: Linear (ticked), Ease in and out, Ease in, Ease out, Hold | Pass |  |
| Ease out | Pick Ease out; scrub 0 → 30 | It starts fast and slows into frame 30; a tiny curve shows after the key; the tooltip says ease out | Pass |  |
| Hold | Set Hold; scrub | It stays put until frame 30, then jumps | Pass |  |
| Camera ease | Key the camera at 0 and 30 (move it between), right-click the camera key at 0, pick Linear; play | Steady speed instead of slow-fast-slow | Pass |  |
| Several keys | Shift-click two keys, right-click one, pick a new ease | Both change; Ctrl+Z puts both back | Fail | I had the camera layer and an object selected. Right click and both changed. Ctrl z made both keys disappear. |
| Assistant eases | Ask the assistant to ease out the camera into its last key, or to write exact camera values for a move | It sets the ease (set\_key\_ease) or writes the keys; the timeline shows them | Pass |  |
| Group | In nest.vox, click red in the outliner, Shift-click green, Ctrl+G | "group 1" holds red and green; nothing moves | Pass |  |
| Ungroup | Move the group, then Ctrl+Shift+G | Red and green are back at the top level, where the group put them; Ctrl+Z regroups | Pass |  |
| Buttons | Use the Objects panel's group and ungroup buttons | Same as the shortcuts | Pass |  |

## 0.6.2–0.6.3: double-click to edit, rows scroll into view, no Show unkeyed

Test file: nest.vox in the magic mirror test folder.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Double-click a model | Open a layer on the timeline; double-click a model's name | The model starts editing ("green (editing)" at the top of the view); the status log says so | Pass |  |
| Double-click a group | Double-click a group's name | The group opens in the view, as double-clicking it in the view does | Not tried | We need a group model feature |
| Open near the bottom | Make the timeline short (or use a file with several layers) so a layer sits at the bottom; open it | Its objects scroll into view; the layer row stays on screen | Pass |  |
| Voxels row in view | Double-click a model whose row is at the bottom | Its Voxels row, with the square at 0, scrolls into view | Pass |  |
| No Show unkeyed | Look at the timeline's header; open a layer | The checkbox is gone (just the zoom slider); every object is listed, keys or not | Pass |  |

## 0.6.1: fixes from the 0.6.0 checks

Undo no longer crashes, every model counts as keyed at frame 0, and the status bar says what an edit changes.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Unkeyed model | Edit a model with no voxel keys at frame 12 (erase a voxel) | Squares appear at 0 and 12; status says "Keyed the voxels at frame 12"; frames 0–11 still have the voxel | Pass |  |
| Edit at frame 0 | On another unkeyed model, edit at frame 0 | No key is added; status says it's changing the model's first voxel key; the Voxels row shows a square at 0 while you edit | Pass | The voxel row immediately shows the square as soon as I edit into the model. Also, when the layer is at the bottom of the viewport for the animation timline, the expansion scrolls out of view. |
| Editing a keyed frame | Go back to frame 12, erase more, leave the frame and come back | The second erase is kept; status says "Changing the voxel key at frame 12" | Pass |  |
| Undo | Ctrl+Z through the keys and edits above | Each comes off in order, no crash | Pass |  |
| Show unkeyed | Hover the timeline's Show unkeyed box, then untick it | Tooltip explains it; only animated objects (and the selected one) stay listed | Pass | I'm still not sure if I like the label of this option or even it's necessary |

## 0.6.0: model animation (voxel keys)

Built as you chose: + inside a model keys its voxels only, editing an unkeyed frame of a keyed model auto-keys it, and voxel keys sit on their own Voxels row.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| First voxel key | Set the end frame to 30; double-click a model to edit it; press + at frame 0 | A Voxels row appears under the object with a square at 0 | Pass |  |
| Auto-key | Go to frame 10; erase a voxel | A square appears at 10 by itself; status says "Keyed the voxels at frame 10" | Fail | The object needs to a have a square in it first to have the key happen. I think objects should have a keyframe at 0 by default. <br><br>When I go back to frame 10 and erase more voxel, go to another frame, go back to frame 10. The model saved my second deletions but didn't say anything in the status. |
| Frames keep their voxels | Scrub to 5, then 10, then 20 | 5 shows the voxels before the erase; 10 and 20 show them after | Pass |  |
| Editing follows the frame | While editing, go to frame 5 and add a voxel; back to 10 | The voxel is only at frames 0–9 | Pass | This is related to the first issue of a model not having a default keyframe at the start. I added a keyframe to 0 and then at 5. Now it shows from frame 5-9 |
| Move and delete | Drag the square at 10 to 15; select it and press Delete | The change now starts at 15; after Delete it's gone and the model is still again | Pass |  |
| Undo | Ctrl+Z through the steps above | Each key, edit and move comes back off in order | Fail | Crashes the program |
| MagicaVoxel | Save; open the file in MagicaVoxel and play it | The model changes at the same frames | Pass | Tested by Claude in MagicaVoxel with voxel\_keys\_demo.vox (magic mirror test folder): the green bar is full height at 0–9, two thirds at 10, one third at 20. Not saved. |
| Unkeyed model | Edit a model with no voxel keys at frame 12 | The edit shows on every frame (no key is added) | Not tried | Superseded by your Auto-key note: from 0.6.1 every model is keyed at 0, so this edit now adds keys at 0 and 12. Retest it in the 0.6.1 section. |

## 0.5.7: new objects stay listed; scroll lands on the row

From your 0.5.6 notes. Keying the voxels inside a model (MagicaVoxel-style model animation) is a bigger change; I've asked how you want it before starting.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| New object stays | Nothing selected; New object; double-click out of it without editing | It stays in its layer's list on the timeline (All objects is ticked by default) | Pass |  |
| Only animated | Untick All objects | Only objects with keys (and the selected one) are listed | Pass | Oh is that what the All objects option did? Can we make that label clearer? |
| Scroll in a long list | In a scene with many objects, select one far down the list | The timeline scrolls so its row is in view | Pass |  |
|  |  |  |  |  |

## 0.5.6: the selected object shows on the timeline

From your note on 0.5.5's "+ with an object selected": selecting an object now opens its layer on the timeline so the new key is easy to see.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Layer opens | Close all layers; select an object with no keys in the view or outliner | Its layer (and any groups it's in) opens and its row appears, highlighted | Pass | There are some interesting bugs. When I have nothing selected, be in World view, create new Object. I see new object created in current layer. I double click out of the new object without any edits. New model missing from layer list but still exists in the Outliner panel. I select the model from the Outliner panel and I see it re-appear again in the Layer. It's not until I actually add some voxels in the object does it stay or keyframe it. Also, the model animation seems to be gone. The keyframes seem to just represent the object itself moving but not the state of the voxels inside the object. In magicavoxel, when you edit the model and key frame, the actual voxels inside are bound to the model's keyframe. In Magic Mirror, editing the model persists the model's voxels across the entire timeline. |
| Row scrolls into view | In a scene with many objects, select one far down the list | The timeline scrolls so its row is in view | Fail | With many objects, the it tries to scroll the row into view but it seems to be to far down to be seen |
| Key shows | With it selected, press + | A diamond on its row at the current frame; status bar says "Keyed \<name> at frame N" | Pass |  |
| No jump from the timeline | Click a row in the timeline | It selects without the timeline scrolling | Pass |  |

## 0.5.5: camera keys without selecting, any slot, no Store button

Also fixes 0.5.4's "Undo a slot store": the current slot was drawn filled, so an empty one didn't look dim.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| + with nothing selected | Click empty space so nothing is selected; press + | A camera key; the Camera row is highlighted while nothing is selected | Pass |  |
| + with an object selected | Select an object; press + | The object is keyed, not the camera | Pass | When I select an object, the layer should expand and make it clear that the object got keyframed. |
| Go to an empty slot | Click an empty (dim) slot | Camera goes to target 0, 0, 0, pitch 0, yaw 0 (distance or zoom unchanged); that slot gets an outline | Pass |  |
| Store a slot | Right-click a slot (or Shift+click, or 7) | That slot turns bright and becomes current | Pass |  |
| Undo a store | Store an empty slot, then Ctrl+Z | The slot goes dim again but keeps its outline | Pass |  |
| No Store button | Look at the camera bar | No bookmark button before the slots | Pass |  |
|  |  |  |  |  |

## 0.5.4: camera keys and slots undo

Fixes the failed Log lines check in 0.5.3: Ctrl+Z said "nothing to undo" after a camera key or a slot store, because neither was on the undo stack.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Undo a camera key | Click the Camera row; + at frame 0; Ctrl+Z; Ctrl+Shift+Z | The diamond goes, then comes back; Log shows "Undo: camera keys" and "Redo: camera keys" | Pass |  |
| Undo a removed key | On a keyed frame press −; Ctrl+Z | The key comes back with the same view | Pass |  |
| Undo a slot store | Press 7 (or Store + a slot); Ctrl+Z | The slot goes back to how it was (dim if it was empty); Log shows "Undo: camera slots" | Fail | Camera slot button does not dim |
| Undo an import | Import camera → a MagicaVoxel .txt; Ctrl+Z | The slots go back to what the file had | Not tried |  |

## 0.5.3: bug reports and assistant debugging

The Log window can file a bug report, and the assistant reads the app's state before answering a problem.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Report a bug | Status bar → Log → Report a bug…; fill the four fields; Save report | Status bar says "Saved the bug report: …" with a path | Pass |  |
| Bug folder | Log → Bug folder | Explorer opens %APPDATA%\\Magic Mirror\\bugs with a .md, a .png and index.md | Pass |  |
| Report contents | Open the .md from the last step | Your words, then the view's picture, App state (final\_size 1080 × 1920, preview\_size and export\_size listed separately), and the last 300 log lines | Pass |  |
| Assistant reads first | Ask the assistant: "Save image came out the wrong size" | It calls get\_app\_log, quotes final/preview/export sizes from it, and separates what it saw from its guesses | Pass |  |
| Assistant files a bug | Ask the assistant to file that as a bug | report\_bug runs; a new line appears in index.md marked (assistant) | Pass |  |
| Log lines | Turn on Verbose; key the camera with +, store slot 3 with 7, Ctrl+Z | Log shows "Keyed the camera at frame …", "Stored the view in camera slot …", "Undo: …" | Fail | &#32;392.352s  key     Removed the camera key at frame 0 &#32;&#32;393.224s  key     Keyed the camera at frame 0 (yaw -135.0, pitch 30.0, distance 217.7) &#32;&#32;393.224s  note    Camera key at frame 0 &#32;&#32;393.224s  camera  Camera back on its keys (frame 0, yaw -135.0, pitch 30.0, distance 217.7) &#32;&#32;412.264s  camera  Stored the view in camera slot 3 (yaw -135.0, pitch 30.0) &#32;&#32;412.264s  note    Stored the view in camera slot 3 (saved with the .vox) &#32;&#32;415.722s  camera  Stored the view in camera slot 3 (yaw -135.0, pitch 30.0) &#32;&#32;415.722s  note    Stored the view in camera slot 3 (saved with the .vox) &#32;&#32;417.755s  undo    Undo: nothing to undo &#32;&#32;419.019s  undo    Undo: nothing to undo<br><br>The undo command didn't seem to undo the save |

## 0.5.0–0.5.2: view toolbar, Output panel, Save image

The bar beside Model / Render changes with the view; Output, Image and Render farm moved.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Model toolbar | Model view: click Grid, Ground, Edges | Each toggles in the view; the button is highlighted when on | Pass |  |
| Render toolbar | Render view | Ruler, Thirds, Output 1080 × 1920, camera button, film button | Pass |  |
| Output panel | Click Output; change Preview with its dropdown; click outside | The dropdown opens without closing the panel; the panel closes on the outside click or Esc | Pass |  |
| Left column | Render view, left column | Sun, Sky, Ground and fog, Sampling, Image, Render farm; right column has only Outliner, Selection, Camera | Pass |  |
| Save image, Render | Render view → camera button | Renders at the export size; progress and a cancel button on the toolbar; PNG saved | Pass |  |
| Save image, Model | Model view → camera button | Dialog suggests \<file>\_model.png; the PNG matches the Model view at its on-screen size, without the hint text | Pass |  |

## 0.4.6–0.4.9: camera keys, slots, ruler, thirds

The camera now always follows its keys, and camera slots are read correctly.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Key the camera | Click the Camera row (it highlights); orbit; + at frame 0; go to frame 20; orbit; + | Two diamonds; scrubbing between them moves the camera smoothly | Not tried |  |
| Unkeyed move | At frame 20 orbit without keying; scrub to frame 10 | The camera jumps back to the keyed path; no "moved" text, only the back arrow while the view is off the keys | Not tried |  |
| + targets | Select an object, press + | The object gets a key, not the camera | Not tried |  |
| Layer toggle | Click a layer row twice | First click selects all its objects; second deselects them | Not tried |  |
| Slots in a MagicaVoxel file | Open a file saved by MagicaVoxel with 2 stored slots | Only those slots are bright; the rest are dim | Not tried |  |
| Import MagicaVoxel camera .txt | Open vhs.vox; Import camera → vhs-camera.txt | Slots 0 and 1 light up and slot 0 loads | Not tried |  |
| 7 and 8 | Press 7, orbit, press 8 | 7 stores the view in the current slot; 8 brings it back | Not tried |  |
| Ruler | Render view → Ruler | Rulers in final-image pixels (0–1080 across); pointer position in the corner | Not tried |  |
| Thirds | Render view → Thirds | 3 × 3 grid over the render; not in saved images | Not tried |  |

## 0.4.1–0.4.5: renders, timeline, selection

Fewer specks near small lights, a reworked timeline bar, and selection you can undo.

| Check | Steps | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| Fireworks specks | Render frame 23 of sparks\_fireworks\_spin\_lights at your usual samples | Clearly fewer bright specks on the teeth and the box below than before | Not tried |  |
| Timeline bar | Look at the timeline bar | Transport on the left; frame / end and … as a group; +, −, cut, copy, paste on the right; rows have only ‹ › arrows | Not tried |  |
| Timeline zoom | Drag the zoom slider by All objects; Ctrl + wheel over the keys; Shift + wheel | Fewer frames shown, larger; Shift + wheel pans; the view follows the playhead | Not tried |  |
| Frame grid | Zoom in on the timeline | A line per frame down the rows, lined up with the ruler's notches | Not tried |  |
| Dimming while editing | Double-click a floor with objects on it to edit it | Only the floor's voxels are bright; the objects on it are dimmed | Not tried |  |
| Camera bar | Look at the camera bar, then narrow the window | Groups from the left with gaps; slots 0–9 on the right; groups wrap whole | Not tried |  |
| Ctrl+A | In the world, Ctrl+A; then Ctrl+Shift+A | All visible objects selected (not hidden ones); then none | Not tried |  |
| Selection undo | Select A, then B, then Ctrl+Z twice, Ctrl+Shift+Z | Back to A, then nothing, then A again | Not tried |  |
