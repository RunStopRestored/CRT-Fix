# CRTFix: plan

## Done (0.1.0, 2026-11-21)

- Engine (`app/crtfix_core.py`): area of the screen's true shape by cropping and / or bands (log-shared), placed
  by x / y; band colour black, a colour, or the joining edge's average; stretch to the target's shape at the
  source's resolution, or exactly the target's size; three-panel comparison.
- Presets: C64 NTSC 0.75, C64 PAL 0.936, square 1.0; any PAR by number; any target size.
- Window with live previews, drag and drop, remembered folder; command line; packages for Windows, macOS (Apple
  Silicon), Linux from GitHub Actions (the fpic Palette Studio's process).

## Later versions

- 0.2.0: Reset options button.
- 0.3.x (2026-12-16): MIT licence and `THIRD-PARTY.md`; donationware tip link (as in VidSCII); clearer window text
  (Where it will be shown, Computer, Picture position, Before / After previews); presets set the screen size
  (C64 NTSC 384 × 240, C64 PAL 384 × 272); the band color picker works; the save options are one choice.
- 0.4.0: plain text copies of the guide and notices in every package.

## Next

- [x] Run the GitHub build and try the packages (Windows tried; the Mac and Linux windows are covered by the
      off-screen self-test only).
- [x] The C64 Christmas Album remake's pictures redone through CRTFix (the owner, 2026-12-16).
- [ ] The final public release: the owner says so, then delete every older GitHub release (keep the final one), and
      the owner makes the repository public.
- [ ] Try the Mac and Linux packages on real machines.

## Ideas (not decided: ask the owner)

- **More presets**, each with its source in `docs/PIXEL_ASPECT.md`: C64 multicolour (1.5 NTSC), VIC-20, Atari
  8-bit, Amiga (lores / hires, NTSC / PAL), ZX Spectrum, Apple II, MSX, NES / SNES (8:7), …
- **Batch:** a folder of pictures with one setting, or settings per picture in a small file (for a whole show).
- **Save the settings** with the picture (a sidecar `.crtfix.json`), so a re-export uses the same crop.
- **Overscan guide** in the preview: the area a typical CRT hides (from the Christmas project's grid: ~8 rows
  top and bottom on a 1702), drawn as a frame.
- **Sprites and pixel art:** widen a pixel-art sheet by 4/3 with nearest-neighbour steps (every third pixel
  doubled), for art drawn on square pixels.
- **Content-aware bands:** extend a sky or floor instead of a flat band (the edge's colour works for night skies;
  textured edges show the band).
