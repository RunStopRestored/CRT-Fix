#!/usr/bin/env python3
"""Build the CRTFix package for this computer's system (Windows, macOS or Linux): the window and the command
line (PyInstaller) and the user guide, packed as crtfix-<version>-<platform>.zip (Windows, macOS) or .tar.gz
(Linux), in app/packages/. (fpic Palette Studio's build_studio.py, made for CRTFix.)

    python -m pip install -r app/requirements-build.txt
    python app/build_crtfix.py               build, test the packaged programs, pack
    python app/build_crtfix.py --no-build    pack an existing build

The same steps run on GitHub (.github/workflows/build.yml). The test runs the packaged programs: the window's
self-test (off-screen) and the command line on a made-up picture, checked for its shape.
"""
import argparse
import os
import platform
import shutil
import subprocess
import sys
import tarfile
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import md2txt  # noqa: E402
from crtfix_version import VERSION  # noqa: E402

WIN = sys.platform == "win32"
MAC = sys.platform == "darwin"
APP = "CRTFix"


def platform_name():
    machine = platform.machine().lower()
    arch = "arm64" if machine in ("arm64", "aarch64") else "x64"
    return ("windows-" if WIN else "macos-" if MAC else "linux-") + arch


def run(cmd, **kw):
    print("$ " + " ".join(f'"{c}"' if " " in c else c for c in cmd), flush=True)
    subprocess.run(cmd, check=True, **kw)


def build():
    run([sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean",
         "--distpath", os.path.join(HERE, "dist"), "--workpath", os.path.join(HERE, "build"),
         os.path.join(HERE, "crtfix.spec")])


def assemble(name):
    """packages/<name>/: the programs and the user guide"""
    stage = os.path.join(HERE, "packages", name)
    shutil.rmtree(stage, ignore_errors=True)
    os.makedirs(stage)
    if MAC:
        shutil.copytree(os.path.join(HERE, "dist", APP + ".app"), os.path.join(stage, APP + ".app"), symlinks=True)
    else:
        src = os.path.join(HERE, "dist", "crtfix")
        for item in os.listdir(src):
            s = os.path.join(src, item)
            if os.path.isdir(s):
                shutil.copytree(s, os.path.join(stage, item), symlinks=True)
            else:
                shutil.copy2(s, stage)
    shutil.copy2(os.path.join(HERE, "USER_GUIDE.md"), stage)
    root = os.path.dirname(HERE)
    shutil.copy2(os.path.join(root, "THIRD-PARTY.md"), stage)
    shutil.copy2(os.path.join(root, "LICENSE"), os.path.join(stage, "LICENSE.txt"))
    # plain text copies of the Markdown files, for people without a Markdown viewer
    for md in (os.path.join(HERE, "USER_GUIDE.md"), os.path.join(root, "THIRD-PARTY.md")):
        md2txt.convert_file(md, os.path.join(stage, os.path.splitext(os.path.basename(md))[0] + ".txt"), crlf=WIN)
    if not WIN and not MAC:
        shutil.copy2(os.path.join(HERE, "crtfix.png"), stage)
    return stage


def program_paths(stage):
    if MAC:
        d = os.path.join(stage, APP + ".app", "Contents", "MacOS")
        return os.path.join(d, APP), os.path.join(d, "crtfix-cli")
    if WIN:
        return os.path.join(stage, APP + ".exe"), os.path.join(stage, "crtfix-cli.exe")
    return os.path.join(stage, "crtfix"), os.path.join(stage, "crtfix-cli")


def smoke_test(stage):
    gui, cli = program_paths(stage)
    run([cli, "--version"])
    run([gui, "--self-test"], env=dict(os.environ, QT_QPA_PLATFORM="offscreen"))
    from PIL import Image, ImageDraw
    with tempfile.TemporaryDirectory() as t:
        img = Image.new("RGB", (1600, 900), (10, 10, 40))               # 16:9, a circle in the middle
        ImageDraw.Draw(img).ellipse((600, 250, 1000, 650), fill=(240, 240, 240))
        src = os.path.join(t, "test.png")
        img.save(src)
        out, prev = os.path.join(t, "out.png"), os.path.join(t, "prev.png")
        run([cli, src, "-o", out, "--preview", prev])
        with Image.open(out) as o:
            size = o.size
        if size != (1440, 900):                     # 900 high, 1.6:1 (from a 1080 x 900 area: 6:5)
            sys.exit(f"smoke test: the fixed picture is {size}, not 1440 x 900")
        run([cli, src, "-o", out, "--crop", "0", "--pad", "auto", "--exact"])
        with Image.open(out) as o:
            size = o.size
        if size != (384, 240):
            sys.exit(f"smoke test: the exact picture is {size}, not 384 x 240")
        print("smoke test: a 16:9 picture fixed for an NTSC C64, cropped and with bands")


def pack(stage):
    name, base = os.path.basename(stage), os.path.dirname(stage)
    if MAC:                      # ditto keeps the bundle's links and signatures
        out = os.path.join(base, name + ".zip")
        run(["ditto", "-c", "-k", "--keepParent", stage, out])
    elif WIN:
        out = shutil.make_archive(os.path.join(base, name), "zip", base, name)
    else:
        out = os.path.join(base, name + ".tar.gz")
        with tarfile.open(out, "w:gz") as tar:
            tar.add(stage, arcname=name)
    print(f"package: {out} ({os.path.getsize(out) / 1e6:.1f} MB)")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--no-build", action="store_true", help="pack an existing build")
    args = ap.parse_args()
    name = f"crtfix-{VERSION}-{platform_name()}"
    if not args.no_build:
        build()
    stage = assemble(name)
    smoke_test(stage)
    pack(stage)


if __name__ == "__main__":
    main()
