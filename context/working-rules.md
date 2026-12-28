# Working rules

How Tim wants Claude to work on the voxel art and Magic Mirror.

## General

- Deliver output files as downloads.
- On GitHub, work only with Tim's personal repositories (`timkim/*`), never organisation repositories he belongs to.
- Commits are authored as Tim, with his personal email. Commits Claude makes have Tim as author and Claude as committer, so they show as Verified on GitHub.
- Give commands for Windows PowerShell (no bash-style `&&`).
- When Claude orchestrates sub agents: each runs on Opus 5.5 with medium effort.

## Voxel art

- Never overwrite an original file: write a new file with a new name, and keep experiments in a separate folder.
- Don't check results by opening them in MagicaVoxel.
- Don't save preview GIFs to his folders.
- Renders are 1080×1920, with MIS-Reflect, MIS-Scatter and TR-Shadow on, and Diffuse 10, Specular 10, Scatter 10, Energy 3.

## Magic Mirror

- After each new version lands, give him a test checklist of the new features to fill in (Pass, Fail or Change it, with notes).
- Before a large redesign, ask about alternative solutions: he often changes his mind after trying things.
- Whenever the app is updated, also update the Claude connector published in this repository (`magic-mirror/magic-mirror.mcpb`).
- Bump the version as features are added, and keep the changelog current. The full steps are in Magic Mirror's `docs/releasing.md`.
- A change to the renderer means every farm PC needs the new build, and the scoring check against the MagicaVoxel references must pass first.
- New render options are off by default, and existing scenes must render exactly as before.
- His own scenes are never copied into the repository, and Claude never saves over his files.
- Another Claude session sometimes pushes to the repository: fetch and fast-forward before starting, and check before pushing.

## Rules given to sub agents working on Magic Mirror

- Work only in your own git worktree, on its branch. Never push. Don't touch `main`.
- Keep changes to shared files small and local; put new logic in new modules; add struct fields and enum variants at the end of their lists; don't reformat, reorder or rename existing code.
- Match the app's existing look and conventions: the same widget helpers, icon set, spacing and wording (sentence case, plain words). Every user action that changes the scene is one undo step.
- Large object counts matter: nothing may loop over all objects every frame without need.
- No new crates. Use what is already in `Cargo.lock`.
- There is no display in the build environment, so put logic in plain functions with unit tests, make `cargo check` and `cargo test` pass with no new warnings, read UI code twice for mistakes that can't be seen (id clashes, state changed while borrowed, layout that grows every frame, a control that widens a fixed-width column), and say in the report exactly which behaviour is unverified because it needs a person at the window.
- Don't edit the changelog, the README or version numbers; the orchestrating session does that when it merges.
- Report back in plain language: commits, what changed and where, what is tested and what is unverified, anything Tim might not expect, changelog lines, and checklist rows as a Check, Steps, Expected table.
