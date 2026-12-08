# Privacy (Switch build)

DamnationX NX keeps your saves and settings on your SD card, in `/switch/devilutionx/`.

## Usage statistics

DamnationX includes anonymous usage statistics. On the Switch (which never starts the game from the Unrest
launcher) **nothing is recorded or sent unless you agree**: the game asks once, and you can change your answer at any
time in **Settings > Network > Share Usage Statistics**.

If you say yes, the game sends to the DamnationX lobby service: a random install ID, the game version, the platform,
session times, the game mode and whether a companion is used. No saves, names, gameplay or chat are sent. These
statistics go to the DamnationX developers, not to this port; their privacy page is kept in
[docs/privacy.md](docs/privacy.md).

## Network play

The DamnationX online lobby is not built for the Switch. Local network play (TCP) inherited from DevilutionX connects
directly to the other players' consoles and goes through no server run by this project.
