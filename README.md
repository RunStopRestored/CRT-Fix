# CRTFix

**Square-pixel pictures, made right for retro computers' narrow pixels.**

An NTSC Commodore 64's pixels are about 3/4 as wide as they are tall, so a picture made on a PC (Midjourney,
Gemini, a camera, a paint program) and scaled straight to the C64's screen looks squeezed on a real CRT. CRTFix
stretches the source picture sideways by just that much *before* it is converted (Mosaicus, the fpic Palette
Studio, …), so on the screen it has its true shape.

- A window (`CRTFix`) with live previews: today's picture and the fixed one as the screen shows them.
- A command line (`crtfix-cli`) for scripts and builds.
- Presets: Commodore 64 NTSC (0.75) and PAL (0.936); any other pixel shape by number.
- Windows, macOS (Apple Silicon) and Linux packages, built by GitHub Actions.

| | |
| --- | --- |
| Using it | [`app/USER_GUIDE.md`](app/USER_GUIDE.md) (also inside every package) |
| Building it | [`BUILDING.md`](BUILDING.md) |
| The numbers | [`docs/PIXEL_ASPECT.md`](docs/PIXEL_ASPECT.md) |
| How it came about | [`docs/HISTORY.md`](docs/HISTORY.md) |
| What's next | [`docs/PLAN.md`](docs/PLAN.md) |

From source: `python app/crtfix_app.py` (the window: PySide6, Pillow) or `python app/crtfix_cli.py picture.jpg`
(Pillow only).

A Run Stop Restored project. MIT licence (`LICENSE`); third-party components in `THIRD-PARTY.md`.

**CRTFix is 100% free.** If you found it useful or would like to see updates or more retrocomputing projects,
consider leaving a tip to support future development: [Support updates & future projects](https://www.paypal.com/ncp/payment/E8DSEPRSBSFHN).
