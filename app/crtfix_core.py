"""CRTFix's engine: pre-stretch a square-pixel picture so a retro computer's non-square pixels show it in
its true shape. Used by the window (crtfix_app.py) and the command line (crtfix_cli.py).

The idea. A computer whose pixels are narrower than they are tall (pixel aspect ratio, PAR = width / height,
below 1) shows a W x H picture as if it were W * PAR wide: an NTSC Commodore 64 (PAR 0.75) shows its 384 x 240
full screen as a 1.2:1 picture, not 1.6:1, so a picture made on a PC (square pixels) and scaled straight to
384 x 240 comes out 25% too narrow. CRTFix takes an area of the source with the shape the screen really shows
(W * PAR : H, 6:5 here) and stretches it 1 / PAR wide, to the target's W : H (1.6:1). A converter (Mosaicus,
the fpic Palette Studio, ...) then fits that to W x H as usual, and the narrow pixels undo the stretch.

Getting from the source's shape to that area takes width away or height in (or the other way round for a
source narrower than the area): `crop` 1 crops, 0 pads with bands, in between shares it (on a log scale, so 0.5
is half of each). `x` / `y` say where the source sits in the area: 0 = left / top, 0.5 = centred, 1 = right /
bottom. Cropping, that is the part kept (y 0: the top); padding, the bands go on the other side (y 1: all of
the band above). docs/PIXEL_ASPECT.md has the numbers.
"""
from PIL import Image

# name: (PAR, label, note). PAR = pixel width / pixel height on a 4:3 screen, from the dot clock against the
# square-pixel rate for that line count (docs/PIXEL_ASPECT.md)
PRESETS = {
    "c64-ntsc": (0.75, "Commodore 64, NTSC", "8.18 MHz dot clock, 6.14 MHz square (240 lines); "
                                              "measured ~0.77 on a Commodore 1702"),
    "c64-pal": (0.936, "Commodore 64, PAL", "7.88 MHz dot clock, 7.375 MHz square (288 lines)"),
    "square": (1.0, "Square pixels", "no change: for checking"),
}
DEFAULT_PRESET = "c64-ntsc"
# the screen size a preset switches to (fpic / Mosaicus "Full screen" NTSC and PAL); presets not listed keep the size
PRESET_SIZES = {"c64-ntsc": (384, 240), "c64-pal": (384, 272)}
DEFAULT_SIZE = (384, 240)               # fpic / Mosaicus full screen on the C64 Ultimate (NTSC)


def area_shape(size, par):
    """the shape (width / height) a size x size picture shows on the screen"""
    return size[0] / size[1] * par


def edge_colour(src, crop, x, y, size=DEFAULT_SIZE, par=0.75):
    """the average colour of the source's edge that a band joins (black if nothing is padded)"""
    rgb = src.convert("RGB")
    w, h = rgb.size
    r = area_shape(size, par) / (w / h)
    if crop >= 1 or abs(r - 1) < 1e-9:
        return (0, 0, 0)
    if r < 1:                                       # bands above and below
        box = (0, 0, w, min(4, h)) if y >= 0.5 else (0, max(0, h - 4), w, h)
    else:                                           # bands left and right
        box = (0, 0, min(4, w), h) if x >= 0.5 else (max(0, w - 4), 0, w, h)
    return rgb.crop(box).resize((1, 1), Image.BOX).getpixel((0, 0))


def area_size(src_size, size=DEFAULT_SIZE, par=0.75, crop=1.0):
    """the size of the area of a source of src_size (see area())"""
    w, h = src_size
    r = area_shape(size, par) / (w / h)             # < 1: the source is too wide for it
    crop = min(1.0, max(0.0, crop))
    if r < 1:
        aw, ah = w * r ** crop, h / r ** (1 - crop)
    else:
        aw, ah = w * r ** (1 - crop), h / r ** crop
    return max(1, round(aw)), max(1, round(ah))


def output_size(src_size, size=DEFAULT_SIZE, par=0.75, crop=1.0, exact=False):
    """the size of the picture fix() makes"""
    if exact:
        return tuple(size)
    ah = area_size(src_size, size, par, crop)[1]
    return max(1, round(ah * size[0] / size[1])), ah


def area(src, size=DEFAULT_SIZE, par=0.75, crop=1.0, x=0.5, y=0.5, pad=(0, 0, 0)):
    """the area of the source (square pixels) with the shape the screen shows: cropped and / or padded"""
    w, h = src.size
    aw, ah = area_size(src.size, size, par, crop)
    canvas = Image.new("RGB", (aw, ah), tuple(pad))
    canvas.paste(src.convert("RGB"), (round((aw - w) * x), round((ah - h) * y)))
    return canvas


def fix(src, size=DEFAULT_SIZE, par=0.75, crop=1.0, x=0.5, y=0.5, pad=(0, 0, 0), exact=False):
    """(the stretched picture, the area it came from). The picture has the target's shape at the area's
    height (exact: the target's size itself)"""
    a = area(src, size, par, crop, x, y, pad)
    if exact:
        out = a.resize(size, Image.LANCZOS)
    else:
        oh = a.size[1]
        out = a.resize((max(1, round(oh * size[0] / size[1])), oh), Image.LANCZOS)
    return out, a


def screen_view(img, size=DEFAULT_SIZE, par=0.75, height=480):
    """img (in the target's shape) as the screen shows it: fitted to size, then its pixels par wide"""
    small = img.convert("RGB").resize(size, Image.LANCZOS)
    return small.resize((max(1, round(size[0] * par * height / size[1])), height), Image.LANCZOS)


def today(src, size=DEFAULT_SIZE):
    """the source fitted to the target's shape the usual way (its sides or top and bottom cropped), unstretched"""
    w, h = src.size
    t = size[0] / size[1]
    if w / h > t:
        cw = round(h * t)
        return src.convert("RGB").crop(((w - cw) // 2, 0, (w - cw) // 2 + cw, h))
    ch = round(w / t)
    return src.convert("RGB").crop((0, (h - ch) // 2, w, (h - ch) // 2 + ch))


def comparison(src, out, a, size=DEFAULT_SIZE, par=0.75, height=480, gap=16):
    """three panels side by side: today's on the screen, CRTFix's on the screen, the area in true shape"""
    panels = [screen_view(today(src, size), size, par, height), screen_view(out, size, par, height),
              a.resize((max(1, round(height * a.size[0] / a.size[1])), height), Image.LANCZOS)]
    sheet = Image.new("RGB", (sum(p.size[0] for p in panels) + gap * 2, height), (40, 40, 40))
    xx = 0
    for p in panels:
        sheet.paste(p, (xx, 0))
        xx += p.size[0] + gap
    return sheet, panels


def parse_size(text):
    w, _, h = text.lower().partition("x")
    return int(w), int(h)


def parse_colour(text):
    t = text.strip().lstrip("#")
    if len(t) != 6:
        raise ValueError(f"color {text!r}: RRGGBB")
    return tuple(int(t[i:i + 2], 16) for i in (0, 2, 4))
