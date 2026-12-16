# CRTFix: plan

## Done (0.1.0, 2026-11-21)

- Engine (`app/crtfix_core.py`): area of the screen's true shape by cropping and / or bands (log-shared), placed
  by x / y; band colour black, a colour, or the joining edge's average; stretch to the target's shape at the
  source's resolution, or exactly the target's size; three-panel comparison.
- Presets: C64 NTSC 0.75, C64 PAL 0.936, square 1.0; any PAR by number; any target size.
- Window with live previews, drag and drop, remembered folder; command line; packages for Windows, macOS (Apple
  Silicon), Linux from GitHub Actions (the fpic Palette Studio's process).

## First: check it in use

- [ ] Run the GitHub build once (Actions > Build CRTFix) and try each package (the Mac and Linux windows have
      only been tested through the off-screen self-test).
- [ ] The C64 Christmas Album remake: redo its pictures through CRTFix (one number first: Frosty), re-export in
      Mosaicus and the Palette Studio, look at it on the 1702. That project then re-measures the geometry its
      effects use and widens its square-pixel sprites by 4/3 (its own work, not CRTFix's).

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
- A licence for the repository (the owner's choice; it is donationware, free to use, but no licence file yet).
