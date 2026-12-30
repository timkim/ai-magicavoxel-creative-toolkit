# Project context for working with Claude

This folder holds what Claude has learned while working on Tim's MagicaVoxel art and on
[Magic Mirror](https://github.com/timkim/magic-mirror), saved here so it isn't only inside a Claude account.
It is a snapshot: the live copies are Claude's memory and two Claude docs.

| File | What it is |
|---|---|
| [project-notes.md](project-notes.md) | Decisions, preferences and history for the voxel art and Magic Mirror |
| [magicavoxel-scene-graph-notes.md](magicavoxel-scene-graph-notes.md) | Early findings from patching `.vox` scene graphs by hand |
| [working-rules.md](working-rules.md) | How Tim wants Claude to work on these projects, and the rules given to sub agents |
| [project-instructions.md](project-instructions.md) | Instructions to paste into a Claude project for this work |
| [current-state.md](current-state.md) | Where things stand: versions, what needs testing, open decisions |
| [magic-mirror-backlog.md](magic-mirror-backlog.md) | The backlog of open Magic Mirror items (snapshot) |
| [magic-mirror-test-checklist.md](magic-mirror-test-checklist.md) | The release-by-release test checklist with results (snapshot) |

The skills are in [`../skills`](../skills):

- `magicavoxel-vox`: the `.vox` format rules, the tools in `voxtools/`, and checking files in MagicaVoxel.
- `vox-pond-template`: starting a new scene from the pond template's look.
- `vox-legacy-anim-to-flipbook`: converting old hide-and-show animation into native flipbooks.

Magic Mirror's own documentation, including [how a release is made](https://github.com/timkim/magic-mirror/blob/main/docs/releasing.md),
lives in its repository.

## Using this with a new Claude

- **Skills:** add each folder under `skills/` as a skill in Claude (zip the folder, or point Claude Code at it).
- **A project:** create a project in Claude, paste `project-instructions.md` into its instructions, and add
  `project-notes.md`, `working-rules.md` and `current-state.md` as knowledge, plus the two repositories.
- **A single chat:** attach `project-notes.md` and `working-rules.md` at the start.

Personal details and paths on Tim's computer are left out on purpose.

Last saved: 2026-12-30 (Magic Mirror 0.26.0).
