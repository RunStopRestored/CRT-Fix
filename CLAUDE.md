# CRTFix — guide for Claude Code

CRTFix pre-stretches square-pixel pictures (PC, Midjourney, Gemini, cameras) so that a retro computer's
non-square pixels show them in their true shape: an NTSC C64's pixels are 0.75 as wide as tall, so a picture
scaled straight to 384 × 240 looks 25% too narrow on a CRT. The owner (Run Stop Restored) uses it before
converting pictures in **Mosaicus** and the **fpic Palette Studio** for C64 Ultimate projects.
Start with `README.md`; history in `docs/HISTORY.md`, next steps in `docs/PLAN.md`, the numbers in
`docs/PIXEL_ASPECT.md`.

## Decisions (2026-11-21; ask before changing)

- Name **CRTFix**. Programs: the window `CRTFix` (Linux: `crtfix`) and the command line `crtfix-cli` (not
  `crtfix`: on Windows it would clash with `CRTFix.exe`).
- Python: PySide6 for the window, Pillow for the work (no numpy). Packages built by PyInstaller on GitHub
  Actions, **exactly the fpic Palette Studio's process** (`~/Documents/Claude/fpic`: `.github/workflows/studio.yml`,
  `app/build_studio.py`, `app/fpic_studio.spec`, `app/BUILDING.md`): started by hand, a release per version
  (`v<version>`, from `app/crtfix_version.py`), the same pinned tool versions (`app/requirements-build.txt`).
- Output: the target's shape (1.6:1 for 384 × 240) at the **source's resolution** by default, so the converters
  get full detail; `--exact` / "Save at the screen's size" for exactly 384 × 240.
- Default: C64 NTSC (0.75), 384 × 240 (the C64 Ultimate's fpic / Mosaicus full screen), crop 1 (sides cropped).
- Repository `https://github.com/RunStopRestored/CRT-Fix`, **public** (since 2026-12-16; donationware, the tip link as in VidSCII); commit on `main`, no side branches.
- Licence **MIT** (`LICENSE`, 2026-12-16) with `THIRD-PARTY.md` (Qt LGPL, Pillow HPND, PyInstaller); both are copied into every package by `build_crtfix.py`. Bump the versions in `THIRD-PARTY.md` when `requirements-build.txt` changes.

## Layout

| Path | What |
| --- | --- |
| `app/crtfix_core.py` | the engine: `PRESETS`, `area()`, `fix()`, `edge_colour()`, `comparison()` |
| `app/crtfix_app.py` | the window; `--self-test` runs off-screen (the build uses it) |
| `app/crtfix_cli.py` | `crtfix-cli` |
| `app/crtfix_version.py` | `VERSION` |
| `app/crtfix.spec`, `app/build_crtfix.py`, `app/requirements-build.txt` | the package build (local or GitHub) |
| `app/make_icon.py` → `app/crtfix.png/.ico/.icns` | the icon |
| `app/USER_GUIDE.md` | the user guide, copied into every package |
| `.github/workflows/build.yml` | GitHub: Windows (windows-2025), macOS Apple Silicon (macos-15), Linux (ubuntu-22.04) |
| `docs/` | history, plan, pixel aspect numbers |

## How to

- Run from source: `python app/crtfix_app.py [picture]`; `python app/crtfix_cli.py picture.jpg --preview p.png`.
- Test: `QT_QPA_PLATFORM=offscreen python app/crtfix_app.py --self-test`; the package build's smoke test:
  `python app/build_crtfix.py` (builds this system's package into `app/packages/`, runs both programs).
- Release: bump `VERSION`, update `docs/HISTORY.md`, push, then `gh workflow run build.yml --repo
  RunStopRestored/CRT-Fix` (or the Actions tab), and `gh run watch`.
- A screenshot of the window without a display: create `Window()` under `QT_QPA_PLATFORM=offscreen` and
  `grab().save(...)` (text shows as boxes off-screen on Windows: no fonts; the layout is what to check).

## Facts learned

- On Windows, `Image.open()` keeps the file open until closed: tests that write into a `TemporaryDirectory`
  must open with `with Image.open(...) as im:` or the folder can't be removed (`PermissionError`).
- Python scripts that write text files: `encoding="utf-8"` (the Windows default is cp1252).
- PAR math and the 1702 measurement: `docs/PIXEL_ASPECT.md` (the C64U part is now Quirks **Q-041**). The
  overscan grid tool lives in the C64 Christmas project (`~/Documents/Claude/C64 Christmas Demo/tools/crtgrid.py`;
  a copy in Quirks `tools/crt-fix/`).

## Shared C64U quirks (Quirks notebook)

`~/Documents/Claude/Quirks` (git, private GitHub `RunStopRestored/quirks`) is the shared notebook of Commodore 64
Ultimate hardware and firmware quirks for all the owner's projects. When the C64U (or a picture on its screen)
misbehaves, read its `INDEX.md` and grep `entries/` first; add new findings there (its `README.md` has the
protocol), not only here. From this project: **Q-041** (NTSC pixels 0.75 wide on a CRT, a 384 × 240 screen shows
6:5; a 1702 hides ~8 rows top and bottom, 2-4 px at the sides), tool `tools/crt-fix/crtgrid.py`.

## Sibling projects (in `~/Documents/Claude/`)

- `fpic` (fpic Palette Studio: the build process copied here; the converter CRTFix's output goes into).
- `C64 Christmas Demo` (where CRTFix started; its pictures are the first users).
