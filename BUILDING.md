# Building CRTFix

GitHub builds the Windows, macOS (Apple Silicon) and Linux packages in the CRT-Fix repository
(`RunStopRestored/CRT-Fix`, public), the same way as fpic Palette Studio's and VidSCII's packages.

## On GitHub

1. Push the branch to GitHub (the workflow file `.github/workflows/build.yml` must be on it).
2. Open the repository's **Actions** tab. (The first time, GitHub may ask you to enable workflows: click the
   green button.)
3. Click **Build CRTFix** on the left, then **Run workflow** (right), pick the branch, and **Run workflow**.
   (From a terminal: `gh workflow run build.yml --repo RunStopRestored/CRT-Fix`.)
4. After about 10 minutes all three builds show a green check mark. The packages are under **Releases**:
   `CRTFix 0.1.0` (tag `v0.1.0`), with
   - `crtfix-0.1.0-windows-x64.zip`
   - `crtfix-0.1.0-macos-arm64.zip`
   - `crtfix-0.1.0-linux-x64.tar.gz`

If a build fails (a red cross), click it to see the messages (or `gh run view --log-failed`).

**A new version:** change `VERSION` in `app/crtfix_version.py`, push, run the workflow again. Building the same
version again replaces that release's files. Untick **Publish the packages as a release** to only keep them
for a day under the run (a test build).

**Costs:** none on a free account (a public repository's build minutes are free and unlimited; a private one gets 2,000 a month,
where Windows minutes count double and macOS minutes ten times, and one build of all three takes roughly 60-90 of them).

**macOS:** the app isn't signed by Apple, so the first start needs right-click > **Open** (or System Settings >
Privacy & Security > Open Anyway).

## On your own computer

Each computer builds its own system's package:

    python -m pip install -r app/requirements-build.txt
    python app/build_crtfix.py

The package appears in `app/packages/`, after the same test as on GitHub (the window's off-screen self-test and
the command line on a made-up picture). To run from source instead: `python app/crtfix_app.py` (needs PySide6
and Pillow) or `python app/crtfix_cli.py` (Pillow).

## What is where

| File | What it is |
| --- | --- |
| `app/crtfix_core.py` | the engine: presets, the area, the stretch, the previews |
| `app/crtfix_app.py` | the window (PySide6); `--self-test` for the build |
| `app/crtfix_cli.py` | the command line `crtfix-cli` |
| `app/crtfix_version.py` | the version number |
| `app/crtfix.spec`, `app/build_crtfix.py`, `app/requirements-build.txt` | how the packages are built |
| `.github/workflows/build.yml` | the GitHub build |
| `app/USER_GUIDE.md` | the guide inside every package |
| `app/crtfix.png`, `.ico`, `.icns` | the icon (a CRT showing a round circle made of narrow pixels), drawn by `app/make_icon.py` |
