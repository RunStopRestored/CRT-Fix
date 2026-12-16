#!/usr/bin/env python3
"""crtfix-cli: pre-stretch a square-pixel picture for a retro computer's non-square pixels.

    crtfix-cli picture.jpg [-o out.png] [--preset c64-ntsc] [--crop 1] [--x 0.5] [--y 0.5] [--pad auto]
               [--size 384x240] [--par 0.75] [--exact] [--preview compare.png]

Writes "<picture> (CRTFix).png" next to the picture (or -o): the target's shape (384 x 240: 1.6:1) at the
source's resolution, ready for Mosaicus or the fpic Palette Studio. On the screen the narrow pixels undo the
stretch. USER_GUIDE.md explains the settings.
"""
import argparse
import sys
from pathlib import Path

from PIL import Image

import crtfix_core as core
from crtfix_version import VERSION


TIP_LINE = ("CRTFix is 100% free. If you found it useful or would like to see updates or more retrocomputing "
            "projects, consider leaving a tip to support future development at\n"
            "https://www.paypal.com/ncp/payment/E8DSEPRSBSFHN")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="crtfix-cli", description=__doc__.split("\n\n")[0], epilog=TIP_LINE)
    ap.add_argument("src", nargs="?", help="the picture (any format Pillow reads)")
    ap.add_argument("-o", "--out", help='output PNG (default: "<picture> (CRTFix).png" next to it)')
    ap.add_argument("--preset", default=core.DEFAULT_PRESET, choices=sorted(core.PRESETS),
                    help="the computer's pixel shape (default %(default)s)")
    ap.add_argument("--par", type=float, help="pixel aspect ratio (width / height), instead of a preset")
    ap.add_argument("--size", help="the target's size in pixels (default: the preset's: 384x240 NTSC, 384x272 PAL)")
    ap.add_argument("--crop", type=float, default=1.0,
                    help="1 = crop the source to the screen's shape, 0 = add bands, between: some of each")
    ap.add_argument("--x", type=float, default=0.5, help="the picture's position, left to right: 0 left .. 1 right (default centered)")
    ap.add_argument("--y", type=float, default=0.5, help="the picture's position, top to bottom: 0 top .. 1 bottom (1: bands above)")
    ap.add_argument("--pad", default="000000", help="band color RRGGBB, or auto (the edge it joins)")
    ap.add_argument("--exact", action="store_true", help="write the target's size itself (e.g. 384 x 240)")
    ap.add_argument("--preview", help="also write a comparison: before | after | true shape")
    ap.add_argument("--list-presets", action="store_true")
    ap.add_argument("--version", action="version", version=f"CRTFix {VERSION}")
    a = ap.parse_args(argv)
    if a.list_presets:
        for k, (par, label, note) in core.PRESETS.items():
            size = core.PRESET_SIZES.get(k)
            print(f"{k:10s} {par:<6} {label} ({note})" + (f", {size[0]}x{size[1]}" if size else ""))
        return 0
    if not a.src:
        ap.error("a picture is needed")
    size = core.parse_size(a.size) if a.size else core.PRESET_SIZES.get(a.preset, core.DEFAULT_SIZE)
    par = a.par if a.par else core.PRESETS[a.preset][0]
    src = Image.open(a.src)
    if a.pad == "auto":
        pad = core.edge_colour(src, a.crop, a.x, a.y, size, par)
    else:
        pad = core.parse_colour(a.pad)
    out, area = core.fix(src, size, par, a.crop, a.x, a.y, pad, a.exact)
    path = Path(a.out) if a.out else Path(a.src).with_name(Path(a.src).stem + " (CRTFix).png")
    out.save(path)
    print(f"{path}: {out.size[0]} x {out.size[1]} (from {src.size[0]} x {src.size[1]}; PAR {par}, "
          f"the screen shows {core.area_shape(size, par):.3f}:1)")
    if a.preview:
        sheet, _ = core.comparison(src, out, area, size, par)
        sheet.save(a.preview)
        print(f"{a.preview}: before on a CRT | after on a CRT | the area in true shape")
    return 0


if __name__ == "__main__":
    sys.exit(main())
