# Pixel aspect ratios: the numbers behind CRTFix

**Pixel aspect ratio (PAR)** = a pixel's width ÷ its height on the screen. A picture of W × H pixels shows as
W × PAR : H. CRTFix makes the picture the screen shows (W × PAR : H) out of the source (square pixels), then
stretches it 1 / PAR wide to W : H, the shape the converters fit.

## Where the numbers come from

A CRT line lasts the same time whatever draws it, so a pixel's width is set by the **dot clock** (pixels per
second). A square pixel on a 4:3 screen needs the **square-pixel rate** for that line count:

| System | Square-pixel rate | Lines in a frame |
| --- | --- | --- |
| NTSC | 12.2727 MHz for 480 (interlaced) lines → **6.1364 MHz** for 240 (non-interlaced, the C64's) | 240 |
| PAL | 14.75 MHz for 576 lines → **7.375 MHz** for 288 | 288 |

PAR = square-pixel rate ÷ dot clock:

| Computer | Dot clock | PAR | Source |
| --- | --- | --- | --- |
| Commodore 64, NTSC (hires, and the C64 Ultimate's fpic 384-pixel lines) | 8.1818 MHz | **0.750** | VIC-II 6567: 14.31818 MHz crystal × 4/7 |
| Commodore 64, PAL | 7.8820 MHz | **0.936** | VIC-II 6569: 17.734475 MHz × 4/9 |

Multicolour C64 modes (double-width pixels) are 2 × these: 1.5 NTSC, 1.87 PAL.

## Measured

2026-11-21, a Commodore 1702 monitor on a C64 Ultimate (NTSC), with a grid of 8-pixel rings (the C64 Christmas
Album project's `tools/crtgrid.py`): the grid's black centre, 224 pixels × 80 rows, measured in a photo of the
screen gave about **0.77**, so 0.75 holds (the rest is the photo's angle and the tube's curve).

## What the screen shows

| Screen | PAR | Shows as |
| --- | --- | --- |
| 384 × 240, NTSC C64 (fpic full screen) | 0.75 | 288 : 240 = **6:5 (1.2:1)** instead of 1.6:1 |
| 320 × 200, NTSC C64 (the standard screen) | 0.75 | 240 : 200 = **6:5** |
| 384 × 240, PAL C64 | 0.936 | 1.50:1 |

A picture fixed for NTSC shows on PAL about 0.936 / 0.75 = **1.25×** too wide.

## HDMI

The C64 Ultimate's HDMI output (and any upscaler) shows the same pixel shape **if the display keeps 4:3**. A
display that stretches 4:3 to 16:9 widens everything by 4/3 again: that is the display's setting, not the
picture's. Not measured yet.
