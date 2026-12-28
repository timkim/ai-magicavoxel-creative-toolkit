# Magic Mirror backlog

> Exported from the working doc on 2026-12-27. The live copy is a Claude doc; this file is a snapshot.

Dec 9, 2026 · @Tim

Open items as of 0.17.0, gathered from the test runs and the agents' reports. Nothing here is being worked on.

## To do

| Item | Detail | Added |
| --- | --- | --- |
| Show when Claude is driving | While Claude is using the app through the extension, highlight the viewport so it is obvious Claude is in control. Also give each thing Claude does in the interface a noticeable effect, so its actions can be seen as they happen. | Dec 18 |
| Extensions panel is hard to find | In Claude desktop the Extensions panel could only be reached through the Settings search. Change the install wording in the toolkit README and in Magic Mirror’s Connect Claude box to “double-click the file” and “search Settings for Extensions”. | Dec 17 |

## Waiting on your decision

| Item | What needs deciding | Since |
| --- | --- | --- |
| Path tracer: orthographic straight-on views | The Render view and farm frames smear voxels in orthographic top, bottom and side views at yaw -90, 90 and 180. The fix is small but changes the farm fingerprint, so every farm PC needs rebuilding. Fix it? | 0.16.2 |
| Clipped controls | The Add button is cut off when the right column is at its narrowest, and Loop Z and the third Turn field are cut off in the tools column. Fix by widening the tools column slightly and raising the right column's minimum width? | 0.14.8 |
| 16 × 16 palette | The palette column stops at about 257 px, below the width where the grid would switch to 16 × 16, so that layout can never appear. Remove it, or raise the column's maximum width? | 0.14.8 |
| Output size between runs | The output size, including a custom size, is not remembered after a restart. Should it be? | 0.14.6 |
| Reset camera key | Keys 5 and 6 both snap to the nearest straight-on view now, and Reset camera is only a button. Give reset a key (6)? | 0.16.0 |
| Rect marquee through the model | Rect no longer selects voxels hidden behind others. Add a modifier key for selecting through? | 0.16.0 |
| Below-ground voxels drawn darker | In the Model view the part of a model below the ground is drawn at 55% brightness to show it will not render. Keep, or draw it normally? | 0.15.3 |
| Red face cursor size | The red cursor is small at the default zoom. Make it bolder? | 0.14.6 |
| Palette empty space | On diffuse colours there is empty space under the palette controls. Accept, or change the layout? | 0.14.7 |
| Web app deletion | Agreed to delete the web app once the checklist is mostly green. When? | 0.14.0 |
| How we work, to save tokens | Options offered: I make small changes myself with no agent; batch requests; a new conversation per round; you run the look-and-feel checks; lighter checks on UI-only changes. Which to adopt? | Dec 6 |

## To investigate

| Item | What is known | Since |
| --- | --- | --- |
| 14 fps in the Model view | Seen on orb aquarium v7 (444 objects, 416,404 voxels) on the RTX 3080 Ti, top-down orthographic while editing with Background on. The top-view fix does not explain it. Needs the fps read in other views of that scene to narrow down. | 0.16.1 |
| No MP4 from Render animation | Frames are written on your PC but no video. ffmpeg is probably missing; unconfirmed. | 0.14.x |
| Duplicate lands on the original | Ctrl+D puts the copy exactly on top of the original, so it looks as if nothing happened. | 0.14.x |
| Sun shadows at certain sun angles | The same sign fault behind the orthographic bug could affect the path tracer's shadow rays when the sun's direction lands exactly on an axis. Not checked in renders. | 0.16.2 |
| Rect marquee speed on large models | A solid 128³ model took 0.9 s in a debug build. A release build and a solid 256³ model are unmeasured. | 0.16.0 |
| Scenes with no length set | The length comes from the highest keyframe, so that last key is never visited now that the timeline ends one frame early. Check that pond\_anim.vox and other older scenes still loop cleanly. | 0.16.1 |
| Overlap priority across layers | At the top level, objects on different layers share one hidden order that decides which wins where they overlap. Neither panel shows it. | 0.17.0 |
| MagicaVoxel round trips | Not verified in MagicaVoxel: layer order after reordering, object order, which object wins an overlap, and that a file with the saved ground height opens normally. | 0.15.3, 0.17.0 |
| Numbers apply on Enter | Typed numbers now apply on Enter rather than as you type. You have not said whether that is wanted. | 0.14.x |
| Sample counter during the old freeze | The Render view's sample counter was missing while the view was frozen after an assistant preview. The freeze is fixed; the missing counter was never explained. | 0.14.x |

## Farm: known gaps

| Item | Detail |
| --- | --- |
| Library versions are not in the fingerprint | Two PCs that differ only by a dependency version (wgpu, for example) are accepted as the same build. |
| Test-only edits change the fingerprint | A change to test code inside a covered renderer file forces every PC to rebuild. |
| Timings are lost on a controller restart | The finish stats live in memory only. |
| Render time is measured by the controller | It includes network time and, for a PC's first frame, fetching the scene. Workers do not report their own render time. |
| No self-update | A PC on the wrong build says so and waits for a manual rebuild. |
| Web app and Node workers are turned away | Only `prism coordinator --allow-unversioned` lets them in; you chose not to add an app switch. |

## Not built yet

| Item | Detail |
| --- | --- |
| Phone reporting from the cloud | Deferred earlier at your request. |
| Locking a single object | Only layers can be locked. |
| Dropping onto a group row | Objects go into a group by dropping between its rows while it is open. |
| Move up or down across a layer's edge | The buttons stop at the first and last row of a layer. |
| Moving objects out of an animated group | Refused, because the object's place in the scene cannot be kept exactly. |
| Camera transitions | View changes such as key 5 jump; there is no animation between views. |
| Layer names from library assets | A placed asset's own layer names do not come along. |

## Testing still owed

| Item | Detail |
| --- | --- |
| Versions 0.14.9 to 0.17.0 | None of these sections in the test doc has been run at a window. About 190 rows. |
| 0.14.8 | Two rows not run because I cannot type into the app's fields; two rows cannot happen (16 × 16). |
| 0.14.0 | Four tables (Brushes, Sky, Library, Assistant) have rows I tested but never filled in, and about 80 rows are untested. |
| 0.14.1 to 0.14.5 | Several rows untested. |
| Rows only you can run | Anything needing Shift or Ctrl clicks, a second monitor, a second PC on the farm, or a second Claude app. |
| Ctrl+G pivot | You said you would test this by hand. |
