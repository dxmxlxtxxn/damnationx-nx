<p align="center">
  <b>DamnationX NX: Diablo 1 / Hellfire for Nintendo Switch, with DamnationX's companions and Survivors Mode.</b><br>
  A native Switch homebrew build of <a href="https://github.com/trygentic/damnationx">DamnationX</a>, which is based on
  <a href="https://github.com/diasurgical/devilutionX">DevilutionX</a>. No emulator.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Nintendo%20Switch-E60012?style=for-the-badge&logo=nintendoswitch&logoColor=white" alt="Nintendo Switch">
  <img src="https://img.shields.io/badge/status-in%20development-orange?style=for-the-badge" alt="Status: in development">
  <a href="LICENSE.md"><img src="https://img.shields.io/badge/license-Sustainable%20Use-blue?style=for-the-badge" alt="License: Sustainable Use License"></a>
</p>

---

> [!IMPORTANT]
> **This is an unofficial port.** It is not made, endorsed or supported by the DamnationX (trygentic) or DevilutionX
> (diasurgical) teams, nor by Blizzard Entertainment. Please report problems with this Switch build here, not to them.

> [!IMPORTANT]
> **This repository does not and never will contain game data.** You need your own copy of Diablo
> (`DIABDAT.MPQ`, from GOG, Battle.net or the original CD).

## Contents

[What it is](#what-it-is) · [Status](#status) · [Installing](#installing) · [Controls](#controls) ·
[Building from source](#building-from-source) · [Privacy](#privacy) · [Credits](#credits) · [License](#license)

## What it is

DamnationX NX is DamnationX built for the Nintendo Switch with devkitPro (devkitA64 + libnx) and SDL2, the same way
DevilutionX's official Switch build is made. DevilutionX is a source port of Diablo, so the game runs natively on the
Switch's ARM cores, at full speed, with Joy-Con and touch controls.

On top of DevilutionX, DamnationX adds companions you hire from Ogden in the tavern (Warrior, Rogue or Sorcerer, up to
two), Survivors Mode and other gameplay changes. Its 3D renderer, HD art packs, Diablo II: Resurrected imports and
online lobby need WebGPU, a proprietary engine or desktop tools, so they are **not** part of the Switch build: it plays
with the classic art.

## Status

| Stage | Status |
|---|---|
| Switch target (devkitA64 + libnx, SDL2) | ✅ Inherited from DevilutionX |
| Automatic build of the `.nro` (GitHub Actions) | ✅ Set up |
| Builds cleanly with DamnationX's new code | ⏳ Testing |
| Diablo campaign on a real Switch | ⏳ Testing |
| Companions (built-in AI) | ⏳ Testing |
| Survivors Mode | ⏳ Testing |
| Hellfire | ⏳ Testing |
| Installable NSP (icon on the HOME menu) | ⏳ Pending |
| 3D mode, HD art, D2R imports, online lobby | ❌ Not available on Switch |

## Installing

### What you need

- A **Nintendo Switch running Atmosphère** (custom firmware).
- **`DIABDAT.MPQ`** from your own copy of Diablo:
  - [GOG.com](https://www.gog.com/game/diablo) or Battle.net: in the installed game's folder.
    The DevilutionX wiki explains how to
    [extract it from the GOG installer](https://github.com/diasurgical/devilutionX/wiki/Extracting-MPQs-from-the-GoG-installer).
  - Original CD: copy it from the disc.
  - For Hellfire, also the `hellfire.mpq`, `hfmonk.mpq`, `hfmusic.mpq` and `hfvoice.mpq` files.

### Release files

| File | What it is |
|---|---|
| `damnationx-nx-x.y.z-switch.zip` | The SD card layout, ready to copy: `switch/devilutionx/devilutionx.nro`, plus the license. |
| `damnationx-nx-x.y.z.nro` | The same game as a single file. |

### Steps

1. Download the latest [release](https://github.com/dxmxlxtxxn/damnationx-nx/releases/latest).
2. Unzip `damnationx-nx-x.y.z-switch.zip` to the root of the SD card. The game ends up in `/switch/devilutionx/`.
3. Copy your `DIABDAT.MPQ` (and the Hellfire `.mpq` files, if you have them) to `/switch/devilutionx/`.
4. **Hold R while you open any installed game** to get to the Homebrew Menu, then open *DamnationX NX*.

> [!WARNING]
> Do not launch it from the Album: homebrew started from there gets very little memory and the touch keyboard does not
> work.

Saves and settings are kept in `/switch/devilutionx/`. If you already play DevilutionX in that folder, back up your
saves first.

## Controls

| Button | Action |
|---|---|
| Left stick / D-pad | Move |
| A | Attack, talk, pick up/place items in the inventory, OK in menus |
| B | Select spell, back in menus |
| X | Pick up items, open chests and doors, use item in the inventory |
| Y | Cast spell |
| L / R | Health / mana potion from the belt |
| ZL / ZR | Character sheet / inventory |
| Left stick click | Automap |
| Start + Select | Game menu |
| Select + A/B/X/Y | Spell hotkeys |
| Right stick | Move the automap or the mouse pointer |
| Right stick click | Left click (Select + right stick click: right click) |
| Select + ZL / ZR | Quest log / spell book |

Touch: one finger moves the pointer and taps to click; tap with a second finger held down to right-click.

## Building from source

Every push is built by GitHub Actions ([.github/workflows/switch.yml](.github/workflows/switch.yml)) in devkitPro's
`devkita64` container. The `.nro` is attached to each run, and pushing a `vX.Y.Z` tag drafts a release with it.

To build it yourself (Linux, or WSL on Windows):

1. Install devkitPro: <https://devkitpro.org/wiki/Getting_Started>
2. Install the Switch packages and `smpq`:
   ```bash
   sudo dkp-pacman -S --needed - < Packaging/switch/packages.txt
   sudo apt install smpq
   ```
3. Build:
   ```bash
   cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=/opt/devkitpro/cmake/Switch.cmake -DCMAKE_BUILD_TYPE=Release -DBUILD_ASSETS_MPQ=ON
   cmake --build build -j $(getconf _NPROCESSORS_ONLN)
   ```
4. The game is `build/devilutionx.nro`. Test it on a Switch or in an emulator.

## Privacy

See [PRIVACY.md](PRIVACY.md). In short: nothing is sent unless you say yes when the game asks about usage statistics.

## Credits

- **[DamnationX](https://github.com/trygentic/damnationx)** by trygentic: the game this port builds.
- **[DevilutionX](https://github.com/diasurgical/devilutionX)** by diasurgical and its contributors: the source port
  DamnationX is based on, including its Switch support.
- **[devkitPro](https://devkitpro.org/)**: devkitA64, libnx and the Switch libraries.

The upstream DamnationX README is kept in [docs/UPSTREAM_README.md](docs/UPSTREAM_README.md).

## License

DamnationX is distributed under the [Sustainable Use License](LICENSE.md), and so is this port: **free, for
non-commercial use only**. Do not sell it or bundle it with anything sold. This copy is modified from the original; see
[NOTICE.md](NOTICE.md). Bundled libraries and art keep their own notices.

Diablo and Hellfire are trademarks of Blizzard Entertainment. Nintendo Switch is a trademark of Nintendo. This project
is not affiliated with or endorsed by either.
