#!/usr/bin/env python3
"""Packs DamnationX NX as an installable NSP.

GitHub Actions builds the inputs (the game as an NSO with its NPDM, the RomFS with devilutionx.mpq, and control.nacp)
and pushes them to the nsp-inputs branch. This script patches the NACP, adds the icon and runs hacBrewPack, which
encrypts the NCAs with the builder's own console keys. The keys are a local file and are never committed or uploaded.

usage: python3 -I Packaging/switch/nsp/make_nsp.py --inputs DIR --keys prod.keys --hacbrewpack PATH [--out DIR]
"""

import argparse
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile

TITLE_ID = 0x01DA4A7100000000
HERE = os.path.dirname(os.path.abspath(__file__))
ICON = os.path.join(HERE, "icon.jpg")

# NacpStruct offsets (libnx nacp.h).
NACP_SIZE = 0x4000
OFF_STARTUP_USER_ACCOUNT = 0x3025
OFF_SUPPORTED_LANGUAGES = 0x302C
OFF_SCREENSHOT = 0x3034
OFF_VIDEO_CAPTURE = 0x3035
OFF_PRESENCE_GROUP_ID = 0x3038
OFF_SAVE_OWNER_ID = 0x3078


def patch_nacp(nacp):
    """The fields nacptool leaves at zero. Saves live on the SD card (/switch/devilutionx), so no user or save data."""
    b = bytearray(nacp)
    if len(b) != NACP_SIZE:
        sys.exit(f"control.nacp is {len(b)} bytes, expected {NACP_SIZE}")
    b[OFF_STARTUP_USER_ACCOUNT] = 0
    struct.pack_into("<I", b, OFF_SUPPORTED_LANGUAGES, 1 << 1)  # American English, the entry nacptool fills
    b[OFF_SCREENSHOT] = 0  # allowed
    b[OFF_VIDEO_CAPTURE] = 0  # off: automatic recording reserves memory the game needs
    struct.pack_into("<Q", b, OFF_PRESENCE_GROUP_ID, TITLE_ID)
    struct.pack_into("<Q", b, OFF_SAVE_OWNER_ID, TITLE_ID)
    return bytes(b)


def check_icon(jpeg):
    """A baseline 256x256 JPEG without metadata segments: Horizon can hang installing an icon with EXIF."""
    if jpeg[:2] != b"\xff\xd8":
        sys.exit("the icon is not a JPEG")
    i = 2
    while i + 4 <= len(jpeg):
        marker = jpeg[i + 1]
        if marker == 0xDA:
            return
        length = struct.unpack(">H", jpeg[i + 2:i + 4])[0]
        if marker in (0xC2, 0xC6, 0xCA, 0xCE):
            sys.exit("the icon is a progressive JPEG; save it as baseline")
        if marker in (0xC0, 0xC1) and struct.unpack(">HH", jpeg[i + 5:i + 9]) != (256, 256):
            sys.exit("the icon must be 256x256")
        if 0xE1 <= marker <= 0xEF or marker == 0xFE:
            sys.exit("the icon has metadata segments; strip them")
        i += 2 + length
    sys.exit("the icon's JPEG has no image data")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inputs", required=True, help="a checkout of the nsp-inputs branch")
    ap.add_argument("--keys", required=True)
    ap.add_argument("--hacbrewpack", required=True)
    ap.add_argument("--out", default=".")
    args = ap.parse_args()

    with open(os.path.join(args.inputs, "VERSION")) as f:
        version = f.read().split()[0]
    with open(ICON, "rb") as f:
        icon = f.read()
    check_icon(icon)

    work = tempfile.mkdtemp(prefix="damnationx-nx-nsp-")
    control = os.path.join(work, "control")
    os.makedirs(control)
    with open(os.path.join(args.inputs, "control", "control.nacp"), "rb") as f:
        nacp = patch_nacp(f.read())
    with open(os.path.join(control, "control.nacp"), "wb") as f:
        f.write(nacp)
    with open(os.path.join(control, "icon_AmericanEnglish.dat"), "wb") as f:
        f.write(icon)

    cmd = [os.path.abspath(args.hacbrewpack), "-k", os.path.abspath(args.keys), "--titleid", f"{TITLE_ID:016x}",
           "--exefsdir", os.path.abspath(os.path.join(args.inputs, "exefs")),
           "--romfsdir", os.path.abspath(os.path.join(args.inputs, "romfs")),
           "--controldir", control, "--nologo",
           "--nspdir", os.path.join(work, "nsp"), "--ncadir", os.path.join(work, "nca"),
           "--tempdir", os.path.join(work, "temp"), "--backupdir", os.path.join(work, "backup")]
    out = subprocess.run(cmd, cwd=work, capture_output=True, text=True)
    sys.stdout.write(out.stdout + out.stderr)
    found = re.search(r"Created NSP: (.+\.nsp)", out.stdout)
    if out.returncode != 0 or not found:
        sys.exit("hacbrewpack failed")
    nsp = os.path.join(os.path.abspath(args.out), f"damnationx-nx-{version}.nsp")
    shutil.move(found.group(1).strip() if os.path.isabs(found.group(1).strip())
                else os.path.join(work, found.group(1).strip()), nsp)
    shutil.rmtree(work)
    print(nsp)


if __name__ == "__main__":
    main()
