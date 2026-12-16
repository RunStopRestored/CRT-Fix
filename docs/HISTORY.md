# How CRTFix came about

**2026-11-21, in the C64 Christmas Album remake** (`~/Documents/Claude/C64 Christmas Demo`, a show for the
C64 Ultimate whose pictures are 384 × 240 "fpic" full screens, made from Midjourney and Gemini (Nano Banana)
pictures through Mosaicus and the fpic Palette Studio).

1. **The overscan grid.** The show's level meters sat on the picture's last 4 rows, which HDMI shows and a CRT
   doesn't. To find what a CRT hides, a calibration picture was made (the Christmas project's
   `tools/crtgrid.py`): numbered rings 8 pixels apart from the visible picture's edges, shown on the C64U, and
   photographed on the owner's **Commodore 1702**. It hides ~8 rows top and bottom (more in the curved
   corners) and only 2-4 pixels at the sides; the meters got a CRT position.
2. **The squeeze.** Looking at the pictures on the 1702, the owner asked whether pictures made on a PC (square
   pixels) look thinner on the C64's CRT. The grid photo answered it: its black centre, 224 pixels × 80 rows,
   came out with pixels ~0.77 as wide as tall, the textbook 0.75 for an NTSC C64 (`docs/PIXEL_ASPECT.md`).
   Every picture in the show was ~25% too narrow on a CRT.
3. **The tool.** Since the sources came from Midjourney and Gemini, they couldn't simply be regenerated at
   another shape. `tools/ntscfix.py` in the Christmas project took the existing pictures: a 6:5 area (crop the
   sides, or bands top and bottom, or some of each; `--pad auto` blends a band into the sky), stretched 4/3
   wide to 1.6:1 at full resolution for Mosaicus and the Studio, with a three-panel preview (today's, fixed,
   true shape). First test: number 6 (Frosty), whole width with the band above in the night sky's colour: the
   trees came out round.
4. **Its own project** (same day). The owner wanted it for other projects too: renamed **CRTFix**, moved here,
   with a window (PySide6) and the command line, and Windows / macOS / Linux packages built on GitHub the way
   the fpic Palette Studio's are (`BUILDING.md`). Repository: `RunStopRestored/CRT-Fix` (private at first, public from 2026-12-16).

Version 0.1.0: the engine as in the Christmas project, the presets C64 NTSC / PAL / square, the window, the
command line, the build.

Version 0.2.0 (2026-11-21): a **Reset options** button in the window puts every setting back to its startup value
(C64 NTSC, 384 × 240, all by cropping, centered, edge-color bands, saved at the picture's resolution).

Version 0.3.0 (2026-12-16): the repository is public, MIT licence (`LICENSE`, `THIRD-PARTY.md` in every package),
donationware (a tip link in the window, `crtfix-cli --help`, the README and the guide, as in VidSCII). Clearer
window: the group **Where it will be shown** with **Computer** and **Screen size (pixels)**; the crop slider reads
**Bands** / **Crop** with the readout *Crop only*, *Bands only* or *60% crop, 40% bands*; the save options are
**Save at full resolution** and **Save at the screen's size (384 × 240)**.

Version 0.3.1 (2026-12-16): the **Computer** presets set the screen size (C64 NTSC 384 × 240, C64 PAL 384 × 272, also
in `crtfix-cli`); **Picture position** sliders (Left … Right, Top … Bottom) lined up with the Bands / Crop slider,
whose readout is centered under it; **Save at full resolution** shows the size it will write.

Version 0.3.2 (2026-12-16): the tip link is at the top of the window; two previews, **Before: squeezed on a CRT** and
**After: correct on a CRT** (the third, true-shape panel is only in `crtfix-cli --preview`); the band color dialog
starts mid-gray (starting at black left its brightness bar at 0, so the color field could only pick black).

Version 0.4.0 (2026-12-16): every package includes plain text copies of the guide and notices (`USER_GUIDE.txt`,
`THIRD-PARTY.txt`, made by `app/md2txt.py` at build time) and `LICENSE.txt`; the two save options are one choice
(they could both be switched on), **Save at the CRT screen's size**; a gap between the Before and After previews.

Version 0.4.1 (2026-12-16): the final release before the repository went public (the older releases were removed).
Only wording: the command-line help says "the picture's position" and "before | after", the guide explains how to set
up a PAL C64, `docs/PLAN.md` brought up to date.
