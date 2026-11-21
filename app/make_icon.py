#!/usr/bin/env python3
"""Draws the CRTFix icon (a CRT screen showing a circle drawn in tall narrow pixels, round again) and writes
app/crtfix.png (512), .ico (16-256) and .icns (16-1024).

    python app/make_icon.py
"""
import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
S = 2048
CASE, BEZEL, GLASS = (205, 198, 182), (52, 50, 48), (20, 26, 48)
BLUE, LBLUE, CYAN, WHITE = (46, 44, 155), (112, 109, 235), (117, 206, 200), (240, 240, 240)


def draw():
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((90, 170, S - 90, S - 170), 220, fill=CASE)            # the monitor
    d.rounded_rectangle((210, 290, S - 210, S - 330), 170, fill=BEZEL)
    gx0, gy0, gx1, gy1 = 290, 370, S - 290, S - 410
    d.rounded_rectangle((gx0, gy0, gx1, gy1), 220, fill=GLASS)                # the tube
    # the circle, in narrow pixels (columns 3/4 as wide as the rows are tall): round on the screen
    cx, cy, r = (gx0 + gx1) / 2, (gy0 + gy1) / 2, 380
    pw, ph = 48, 64
    for j in range(-12, 13):
        for i in range(-12, 13):
            x, y = cx + i * pw, cy + j * ph
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                edge = (x - cx) ** 2 + (y - cy) ** 2 > (r - 90) ** 2
                c = CYAN if edge else (LBLUE if (i + j) % 2 else BLUE)
                d.rectangle((x - pw / 2 + 4, y - ph / 2 + 4, x + pw / 2 - 4, y + ph / 2 - 4), fill=c)
    d.ellipse((cx - r - 20, cy - r - 20, cx + r + 20, cy + r + 20), outline=WHITE, width=26)
    d.rounded_rectangle((S - 520, S - 300, S - 300, S - 250), 20, fill=(120, 200, 120))   # power light
    return img


def main():
    big = draw()
    big.resize((512, 512), Image.LANCZOS).save(os.path.join(HERE, "crtfix.png"))
    big.resize((256, 256), Image.LANCZOS).save(os.path.join(HERE, "crtfix.ico"),
                                               sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64),
                                                      (128, 128), (256, 256)])
    big.resize((1024, 1024), Image.LANCZOS).save(os.path.join(HERE, "crtfix.icns"))
    print("app/crtfix.png, .ico, .icns")


if __name__ == "__main__":
    main()
