# CRTFix

Pictures made on a PC have square pixels. Many retro computers don't: an NTSC Commodore 64's pixels are only
about **3/4 as wide as they are tall**. A PC picture scaled straight to the C64's screen therefore comes out
squeezed sideways on a real CRT: circles become tall ovals, people look thin.

CRTFix fixes the picture *before* you convert it (in Mosaicus, the fpic Palette Studio or any other
converter): it stretches the picture sideways by exactly as much as the computer's pixels will squeeze it, so
on the screen it has its true shape again.

Start **CRTFix** (Windows: `CRTFix.exe`; macOS: `CRTFix.app`; Linux: `crtfix`). The command-line program
`crtfix-cli` does the same (see the end).

## The workflow

1. **Open picture…** (or drop a picture on the window): your source picture, at full size, as it came from
   the PC, Midjourney, Gemini, a camera, …
2. Under **Where it will be shown**, choose the **Computer** the picture will be displayed on. The screen size
   follows it (you can still change it): **Commodore 64, NTSC** is 384 × 240 and **Commodore 64, PAL** is
   384 × 272, the full screens in fpic and Mosaicus. NTSC is the default.
3. Choose how to reach the screen's shape (below), and look at the two previews.
4. **Save…**: `<picture> (CRTFix).png`. Convert *that* file in Mosaicus / the fpic Palette Studio as usual.

**Reset options** puts every setting back the way it was when the window opened (C64 NTSC, 384 × 240, crop
only, centered, bands in the edge's color, saved at full resolution). The open picture stays.

## The two previews

- **Before: squeezed on a CRT:** the picture fitted to the screen the usual way, as the CRT will show it (too narrow).
- **After: correct on a CRT:** the fixed picture, as the CRT will show it, in its true shape.

(`crtfix-cli --preview` writes a third panel as well: the part of the picture used, in its true shape. The
"After" panel should look just like it.)

## Reaching the screen's shape

An NTSC C64 shows its 384 × 240 screen as a **6:5** picture (384 × 0.75 = 288 wide for 240 tall). Your picture
is probably wider than that (16:9, 3:2, 1.6:1), so CRTFix has to either **crop** the sides or add **bands**
above and below (taller picture, same width):

| Setting | What it does |
| --- | --- |
| **Bands … Crop** | All the way right: crop the sides (you lose some of the picture's width). All the way left: keep the whole width and add bands (the picture gets smaller on the screen). In between: some of each |
| **Picture position: Left … Right** | Where the picture sits sideways: when cropping, which part of the width you keep |
| **Picture position: Top … Bottom** | Where the picture sits up and down: all the way to Bottom puts all of the band *above* the picture (good for a night sky), all the way to Top puts it below |
| **Bands: …** | The edge's color (blends the band into a sky or a floor), black, or a color you pick |

A picture with an empty sky is easy: bands, all of them above, in the edge's color, and the sky simply gets
taller. A picture whose sides don't matter: crop.

**Save at full resolution** (the picture's own resolution; the default) keeps your picture's detail; the
converter scales it down to 384 × 240 itself. **Save at the CRT screen's size** writes exactly the screen's
size (384 × 240 by default), for converters that need it. Once a picture is open, **Save at full
resolution** shows the size it will write, for example (1440 × 900), and it changes as you move the sliders.

## Other computers

**Computer** has presets (Commodore 64 NTSC 0.75, PAL 0.936); **Other computer** takes any pixel aspect
ratio (pixel width ÷ pixel height). A picture fixed for NTSC looks about 25% too wide on a PAL C64.
**Other computer** and **Square pixels** keep the screen size you have set.

**A PAL C64:** choose **Commodore 64, PAL** (pixel shape 0.936, screen 384 × 272). In the fpic Palette Studio pick
the canvas *Full screen PAL (384 × 272)* for the saved picture; in Mosaicus, *Full screen PAL*.

## The command line

    crtfix-cli picture.jpg                              (NTSC C64, 384 x 240, crop the sides)
    crtfix-cli picture.jpg --crop 0 --y 1 --pad auto    (whole width, bands above, in the sky's color)
    crtfix-cli picture.jpg --preview compare.png        (also the three previews side by side)
    crtfix-cli --list-presets

| Option | |
| --- | --- |
| `-o FILE` | output PNG (default `<picture> (CRTFix).png` next to it) |
| `--preset NAME` / `--par N` | the pixel shape (`c64-ntsc`, `c64-pal`, `square`), or a number |
| `--size WxH` | the screen's size (default: the preset's, `384x240` NTSC, `384x272` PAL) |
| `--crop N` | 1 crop … 0 bands |
| `--x N`, `--y N` | where the picture sits: 0 left / top … 1 right / bottom |
| `--pad RRGGBB` / `--pad auto` | band color |
| `--exact` | write exactly the screen's size |
| `--preview FILE` | the three previews in one picture |

## macOS

CRTFix isn't signed by Apple, so the first start needs right-click > **Open** (or System Settings > Privacy &
Security > Open Anyway).

## Support

CRTFix is 100% free. If you found it useful or would like to see updates or more retrocomputing projects,
consider leaving a tip to support future development: https://www.paypal.com/ncp/payment/E8DSEPRSBSFHN
