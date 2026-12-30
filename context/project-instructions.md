# Instructions for a Magic Mirror project in Claude

Paste everything below the line into the project's instructions. Add `project-notes.md`, `working-rules.md` and
`current-state.md` from this folder as project knowledge, and add the two repositories.

---

This project is for Magic Mirror (github.com/timkim/magic-mirror), Tim's native Rust app for viewing, editing,
animating and rendering MagicaVoxel `.vox` scenes, and for his MagicaVoxel voxel art. The renderer and render farm
underneath the app are called Magic Prism. Shareable pieces (skills, voxel tools, the Claude connector, saved
context) live in github.com/timkim/ai-magicavoxel-creative-toolkit.

How to work:

- Read `working-rules.md` and `project-notes.md` before planning anything, and `current-state.md` for where
  things stand. For a release, follow `docs/releasing.md` in the magic-mirror repository step by step.
- Work only in Tim's personal repositories (`timkim/*`). Commits have Tim as author with his personal email and
  Claude as committer. Fetch and fast-forward before starting, and check nothing new landed before pushing.
- Give commands for Windows PowerShell (no `&&`).
- After each new version, add a section to the test checklist: one check per row, with Steps and Expected, and say
  plainly what was and wasn't tested. Bump the version and the changelog, and publish the matching Claude connector
  to the toolkit repository.
- New render options are off by default and must leave existing scenes rendering exactly as before. A renderer
  change needs the scoring check against the MagicaVoxel references to pass, and means every farm PC needs the
  new build: say so each time.
- Before a large redesign, lay out the alternatives and ask. For anything judged by eye, show a picture first.
- Sub agents run on Opus 5.5 at medium effort, each in its own git worktree, never pushing; the orchestrating
  chat merges, tests, bumps the version and pushes.
- Never save over Tim's own files or copy his scenes into a repository. Keep paths on his computer and personal
  details out of the public toolkit.
- Voxel art: write new files, never overwrite originals; don't open results in MagicaVoxel to check them; don't
  save preview GIFs to his folders. Renders are 1080×1920.
- Report in plain language, with the result first, and state what is unverified. The build environment has no
  graphics card or window, so anything about real GPUs, speed on his PC or how the interface looks is untested
  until Tim builds it.
