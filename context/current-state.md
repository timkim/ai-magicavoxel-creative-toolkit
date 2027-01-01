# Where things stand

As of 2027-01-01. Update this file when a chat ends with work in flight.

## Versions

- Magic Mirror **0.26.2**, Magic Prism **0.6.0**, on `main`.
- Latest published installer: **v0.26.2**.
- The Claude connector in this repository (`magic-mirror/magic-mirror.mcpb`) is the 0.26.2 build, with 42 tools.

## What needs Tim at his PC

Nothing from 0.14.9 onward has been run at a window by a person, apart from a few rows, and nothing from 0.23.0
to 0.26.0 has run on a real graphics card. The test checklist has a section per release; the ones that matter most:

- **0.23.0 voxel shapes:** does each shape compile and render on the real card (the "Each shape compiles" row)?
- **0.24.0:** motion blur, bokeh shape, panorama, clamp.
- **0.25.0:** transparent background, shadow catcher, passes, per-object render flags.
- **0.26.0:** grid lines, outlines, toon, pixel art, white balance, lens, grain, LUT. Check early that MagicaVoxel
  opens a `.vox` that carries a LUT (up to 216 KB of text in the file).
- **0.26.1 brush strokes:** Tim found dragging the Voxel brush left gaps and felt slower than MagicaVoxel. Strokes
  now follow the mouse's whole path, Erase takes one layer per stroke, and the Model view shows frames with less
  delay. Whether it now feels like MagicaVoxel is his to judge at the window.
- **0.26.2 ffmpeg note:** when ffmpeg is missing, the Output section and the farm panel show how to install it
  (`winget install ffmpeg`, with a Copy button). Never seen on a screen or run on Windows.
- **Farm:** every farm PC needs 0.26.0, and its clone needs `git fetch` then `git reset --hard origin/main`
  because the history was rewritten on 2026-12-18.
- Speed of Clay, Marching cubes, Outlines and Toon on a large scene.

## Open decisions and known gaps

- Decided by Tim on 2027-01-01: ffmpeg stays a separate install. Magic Mirror does not bundle or download it
  (that keeps ffmpeg's GPL licence away from the app); it only tells people how to install it.

- Orthographic view with fog on still measures from the orbit distance (left alone on purpose in 0.22.4).
- The path tracer does not compile on DirectX 12 with the older shader compiler (seen on GitHub's software
  adapter). Tim's PC uses Vulkan; someone with only DirectX 12 might get a failed Render view. Unconfirmed on a real card.
- Glass and clouds count as solid in a transparent render; see-through glass for compositing is a possible follow-up.
- Pixel art with "Scene colours" can snap the ground or sky to an odd colour; adding the ground and background
  colours to that list is a small follow-up.
- MagicaVoxel's own bokeh blade settings in a `.vox` are not read.
- Claude's tools still treat palette colours no voxel uses as free slots, so Claude can overwrite part of a
  switched-in palette when adding colours.
- Object motion blur is stepped (whole-voxel positions); rotations and flipbooks don't blur.
- "Show when Claude is driving" (highlight the viewport while Claude works) is on the backlog, not started.
- Comments in the Rust code still mention the removed web app in about 30 places; tidy them with the next
  renderer change, since many are in files the farm fingerprint covers.
- The backlog doc is partly stale (written 2026-12-09) and due a refresh.
- Shelved by Tim: colour-blend palette animation.
- The old Cloudflare Worker is still deployed in Tim's Cloudflare account; delete it there if it should go.

## Where the working material is

- Test checklist and backlog: Claude docs in Tim's account; snapshots in this folder.
- Release steps: `docs/releasing.md` in magic-mirror.
- Renderer references and scoring: `test-scenes/reference/` and `tools/match-score.py` in magic-mirror.
