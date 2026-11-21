# PyInstaller specification: two programs in one folder, sharing their files (as fpic Palette Studio's)
#   CRTFix (crtfix on Linux)   - the window
#   crtfix-cli                 - the command line
# macOS: a "CRTFix.app" bundle. Build with:  python app/build_crtfix.py
import os
import sys
sys.path.insert(0, SPECPATH)
from crtfix_version import VERSION

MAC = sys.platform == "darwin"
WIN = sys.platform == "win32"
GUI_NAME = "CRTFix" if (MAC or WIN) else "crtfix"
ICON = os.path.join(SPECPATH, "crtfix.icns" if MAC else "crtfix.ico") if (MAC or WIN) else None
ENGINE = ["crtfix_core", "crtfix_version"]
# not needed: Qt parts the window does not use, and Python's other GUI kit
EXCLUDE = ["tkinter", "ssl", "_ssl", "_hashlib", "numpy", "PySide6.QtNetwork", "PySide6.QtQml",
           "PySide6.QtQuick", "PySide6.QtOpenGL", "PySide6.QtSql", "PySide6.QtTest", "PySide6.QtXml",
           "PySide6.QtConcurrent", "PySide6.QtDBus", "PySide6.QtSvg", "PySide6.QtPrintSupport",
           "PySide6.QtDesigner", "PySide6.QtHelp"]
# Qt plugins and libraries the window does not need (as in fpic Palette Studio's and VidSCII's builds)
DROP = ("qtvirtualkeyboardplugin", "qpdf", "qgtk3", "Qt6Quick", "Qt6Qml", "Qt6VirtualKeyboard",
        "Qt6Pdf", "QtQuick", "QtQml", "QtVirtualKeyboard", "QtPdf")


def wanted(entry):
    dest = entry[0].replace("\\", "/")
    return not any(d in dest for d in DROP)


gui = Analysis([os.path.join(SPECPATH, "crtfix_app.py")], pathex=[SPECPATH], hiddenimports=ENGINE,
               datas=[(os.path.join(SPECPATH, "crtfix.png"), ".")], excludes=EXCLUDE)
cli = Analysis([os.path.join(SPECPATH, "crtfix_cli.py")], pathex=[SPECPATH], hiddenimports=ENGINE,
               excludes=EXCLUDE + ["PySide6", "shiboken6"])
for a in (gui, cli):
    a.binaries = [b for b in a.binaries if wanted(b)]
    a.datas = [d for d in a.datas if wanted(d)]
gui_exe = EXE(PYZ(gui.pure), gui.scripts, [], exclude_binaries=True, name=GUI_NAME, console=False, icon=ICON)
cli_exe = EXE(PYZ(cli.pure), cli.scripts, [], exclude_binaries=True, name="crtfix-cli", console=True, icon=ICON)
coll = COLLECT(gui_exe, gui.binaries, gui.datas, cli_exe, cli.binaries, cli.datas, name="crtfix")
if MAC:
    app = BUNDLE(coll, name="CRTFix.app", icon=ICON,
                 bundle_identifier="com.runstoprestored.crtfix",
                 info_plist={"CFBundleShortVersionString": VERSION, "CFBundleVersion": VERSION,
                             "NSHighResolutionCapable": True, "LSMinimumSystemVersion": "12.0"})
