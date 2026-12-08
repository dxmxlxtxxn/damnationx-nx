# Notice of modification

**This software has been modified.** DamnationX NX is a modified copy of
[DamnationX](https://github.com/trygentic/damnationx) by trygentic, which is itself based on
[DevilutionX](https://github.com/diasurgical/devilutionX). It is distributed under the same
[Sustainable Use License](LICENSE.md), free of charge and for non-commercial purposes only.

Changes made in this repository, compared with the DamnationX source it was taken from:

- A GitHub Actions workflow (`.github/workflows/switch.yml`) that builds the Nintendo Switch `.nro`.
- The Switch application name and author shown in the Homebrew Menu (`CMakeLists.txt`).
- This README, NOTICE and PRIVACY file; the original README moved to `docs/UPSTREAM_README.md`.
- Switch build fixes: an int cast in `Source/levels/dun_tile_data.cpp`, and a no-op `flock` for the Survivors shared
  ledger in `Source/pfile.cpp` (libnx has no file locks).
- On Switch, game data, saves and settings live in `sdmc:/switch/devilutionx/` (`Source/utils/paths.cpp`), so the
  installed NSP finds them too.
- NSP packaging (`Packaging/switch/nsp/`): NPDM, icon and the packing script.
- Any later Switch-specific changes, listed in the Git history of this repository.

All original licensing, copyright and other notices are kept unchanged.
