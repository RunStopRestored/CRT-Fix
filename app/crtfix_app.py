#!/usr/bin/env python3
"""CRTFix: the window. Open a picture, choose the computer it will be shown on and how to reach the screen's shape (crop, bands,
or some of each), see today's picture and the fixed one as the screen will show them, save.

    python app/crtfix_app.py [picture]
    python app/crtfix_app.py --self-test     start off-screen, fix a made-up picture, quit (the package build)

The work is in crtfix_core.py (the command line, crtfix_cli.py, uses the same).
"""
import os
import sys
import tempfile

from PIL import Image
from PySide6.QtCore import QSettings, Qt, QTimer
from PySide6.QtGui import QColor, QIcon, QImage, QPixmap
from PySide6.QtWidgets import (QApplication, QButtonGroup, QColorDialog, QComboBox, QDoubleSpinBox, QFileDialog, QFormLayout,
                               QGroupBox, QHBoxLayout, QLabel, QMainWindow, QMessageBox, QPushButton,
                               QRadioButton, QSlider, QSpinBox, QVBoxLayout, QWidget)

import crtfix_core as core
from crtfix_version import VERSION

APP_NAME = "CRTFix"
TIP_URL = "https://www.paypal.com/ncp/payment/E8DSEPRSBSFHN"
WORK_MAX = 1400            # the preview works on a copy this big at most (the save uses the full picture)
PANEL_H = 360
IMAGE_FILTER = "Pictures (*.png *.jpg *.jpeg *.webp *.bmp *.gif *.tif *.tiff);;All files (*)"


def resource(name):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, name)


def to_pixmap(img):
    rgb = img.convert("RGB")
    data = rgb.tobytes()
    q = QImage(data, rgb.size[0], rgb.size[1], rgb.size[0] * 3, QImage.Format_RGB888)
    return QPixmap.fromImage(q.copy())


def slider(lo, hi, value):
    s = QSlider(Qt.Horizontal)
    s.setRange(lo, hi)
    s.setValue(value)
    return s


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"{APP_NAME} {VERSION}")
        icon = resource("crtfix.png")
        if os.path.exists(icon):
            self.setWindowIcon(QIcon(icon))
        self.settings = QSettings("RunStopRestored", APP_NAME)
        self.src = None            # the picture, full size
        self.work = None           # ... a smaller copy for the preview
        self.path = None
        self.pad_custom = (0, 0, 0)
        self.setAcceptDrops(True)
        self.timer = QTimer(self, singleShot=True, interval=60, timeout=self.update_preview)

        side = QVBoxLayout()
        tip = QLabel(f'\u2764\ufe0f <a href="{TIP_URL}">Support updates &amp; future projects</a>')
        tip.setOpenExternalLinks(True)
        tip.setTextFormat(Qt.RichText)
        tip.setToolTip("Opens PayPal in your browser")
        side.addWidget(tip)
        side.addSpacing(self.fontMetrics().height())          # a blank line
        b = QPushButton("Open picture…")
        b.clicked.connect(self.open_dialog)
        side.addWidget(b)
        self.info = QLabel("Open a picture, or drop one on the window.")
        self.info.setWordWrap(True)
        side.addWidget(self.info)

        g = QGroupBox("Where it will be shown")
        f = QFormLayout(g)
        self.preset = QComboBox()
        for k, (par, label, _) in core.PRESETS.items():
            self.preset.addItem(f"{label} ({par})", k)
        self.preset.addItem("Other computer (set the pixel shape)", "custom")
        self.par = QDoubleSpinBox(decimals=3, minimum=0.25, maximum=4.0, singleStep=0.01, value=0.75)
        self.w = QSpinBox(minimum=8, maximum=4096, value=core.DEFAULT_SIZE[0])
        self.h = QSpinBox(minimum=8, maximum=4096, value=core.DEFAULT_SIZE[1])
        size = QHBoxLayout()
        size.addWidget(self.w)
        size.addWidget(QLabel("×"))
        size.addWidget(self.h)
        f.addRow("Computer", self.preset)
        f.addRow("Pixel shape (w / h)", self.par)
        f.addRow("Screen size (pixels)", size)
        side.addWidget(g)

        g = QGroupBox("Reaching the screen's shape")
        f = QFormLayout(g)
        f.setRowWrapPolicy(QFormLayout.WrapAllRows)
        self.crop = slider(0, 100, 100)
        self.crop_l = QLabel()
        self.crop_l.setAlignment(Qt.AlignHCenter)
        self.x = slider(0, 100, 50)
        self.y = slider(0, 100, 50)
        # three slider rows with end labels; the labels share a width so the sliders line up
        ends = [("Bands", self.crop, "Crop"), ("Left", self.x, "Right"), ("Top", self.y, "Bottom")]
        fm = self.fontMetrics()
        lw = max(fm.horizontalAdvance(t) for t, _, _ in ends) + 4
        rw = max(fm.horizontalAdvance(t) for _, _, t in ends) + 4

        def slider_row(lo, s, hi):
            left, right = QLabel(lo), QLabel(hi)
            left.setFixedWidth(lw)
            right.setFixedWidth(rw)
            right.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            row = QHBoxLayout()
            row.addWidget(left)
            row.addWidget(s)
            row.addWidget(right)
            return row
        f.addRow(slider_row(*ends[0]))
        gap = QHBoxLayout().spacing()
        self.crop_l.setContentsMargins(lw + gap, 0, rw + gap, 0)   # centered under the slider itself
        f.addRow(self.crop_l)
        f.addRow(QLabel("Picture position"))
        f.addRow(slider_row(*ends[1]))
        f.addRow(slider_row(*ends[2]))
        self.pad_auto = QRadioButton("Bands: the edge's color")
        self.pad_black = QRadioButton("Bands: black")
        self.pad_pick = QRadioButton("Bands: a color…")
        self.pad_auto.setChecked(True)
        for r in (self.pad_auto, self.pad_black, self.pad_pick):
            f.addRow(r)
        side.addWidget(g)

        self.exact = QRadioButton()
        self.exact.setToolTip("Exactly the CRT screen's size, for converters that need it")
        self.full = QRadioButton("Save at full resolution")
        self.full.setToolTip("The picture's own resolution, so Mosaicus or the fpic Palette Studio get all the detail "
                             "(they scale it down themselves)")
        self.full.setChecked(True)
        self.save_mode = QButtonGroup(self)             # (an explicit group: the two are one choice)
        self.save_mode.addButton(self.full)
        self.save_mode.addButton(self.exact)
        side.addWidget(self.full)
        side.addWidget(self.exact)
        self.save_b = QPushButton("Save…")
        self.save_b.clicked.connect(self.save)
        self.save_b.setEnabled(False)
        side.addWidget(self.save_b)
        b = QPushButton("Reset options")
        b.setToolTip("Back to the startup settings: C64 NTSC, 384 × 240, crop only, centered")
        b.clicked.connect(self.reset)
        side.addWidget(b)
        side.addStretch(1)

        self.views = []
        panels = QVBoxLayout()
        for title in ("Before: squeezed on a CRT",
                      "After: correct on a CRT"):
            t = QLabel(title)
            t.setStyleSheet("font-weight: bold")
            v = QLabel()
            v.setMinimumHeight(PANEL_H)
            v.setAlignment(Qt.AlignLeft | Qt.AlignTop)
            if self.views:
                panels.addSpacing(20)                   # a gap between the previews
            panels.addWidget(t)
            panels.addWidget(v)
            self.views.append(v)
        panels.addStretch(1)

        main = QHBoxLayout()
        left = QWidget()
        left.setLayout(side)
        left.setFixedWidth(340)
        main.addWidget(left)
        right = QWidget()
        right.setLayout(panels)
        main.addWidget(right, 1)
        c = QWidget()
        c.setLayout(main)
        self.setCentralWidget(c)

        self.preset.currentIndexChanged.connect(self.preset_changed)
        for wdg in (self.crop, self.x, self.y):
            wdg.valueChanged.connect(self.changed)
        for wdg in (self.par, self.w, self.h):
            wdg.valueChanged.connect(self.changed)
        self.pad_auto.toggled.connect(self.changed)
        self.pad_black.toggled.connect(self.changed)
        self.pad_pick.clicked.connect(self.pick_colour)
        self.reset()

    # settings -------------------------------------------------------------------------------------------
    def reset(self):
        """every option back to its startup value (the picture stays open)"""
        self.preset.setCurrentIndex(self.preset.findData(core.DEFAULT_PRESET))
        self.w.setValue(core.DEFAULT_SIZE[0])
        self.h.setValue(core.DEFAULT_SIZE[1])
        self.crop.setValue(100)
        self.x.setValue(50)
        self.y.setValue(50)
        self.pad_custom = (0, 0, 0)
        self.pad_auto.setChecked(True)
        self.full.setChecked(True)
        self.preset_changed()          # (sets the pixel shape even when the preset didn't change)

    def preset_changed(self):
        k = self.preset.currentData()
        if k in core.PRESETS:
            self.par.setValue(core.PRESETS[k][0])
        if k in core.PRESET_SIZES:
            self.w.setValue(core.PRESET_SIZES[k][0])
            self.h.setValue(core.PRESET_SIZES[k][1])
        self.par.setEnabled(k == "custom")
        self.changed()

    def pick_colour(self):
        # a black start would leave the dialog's brightness bar at 0, so clicking in the color field gives black again
        start = QColor(*self.pad_custom) if self.pad_custom != (0, 0, 0) else QColor(128, 128, 128)
        c = QColorDialog.getColor(start, self, "Band color")
        if c.isValid():
            self.pad_custom = (c.red(), c.green(), c.blue())
        self.changed()

    def params(self, src):
        size = (self.w.value(), self.h.value())
        par = self.par.value()
        crop, x, y = self.crop.value() / 100, self.x.value() / 100, self.y.value() / 100
        if self.pad_auto.isChecked():
            pad = core.edge_colour(src, crop, x, y, size, par)
        elif self.pad_black.isChecked():
            pad = (0, 0, 0)
        else:
            pad = self.pad_custom
        return size, par, crop, x, y, pad

    def changed(self):
        size = (self.w.value(), self.h.value())
        self.exact.setText(f"Save at the CRT screen's size ({size[0]} × {size[1]})")
        if self.src is None:
            self.full.setText("Save at full resolution")
        else:
            ow, oh = core.output_size(self.src.size, size, self.par.value(), self.crop.value() / 100)
            self.full.setText(f"Save at full resolution ({ow} × {oh})")
        c = self.crop.value()
        self.crop_l.setText("Crop only" if c == 100 else "Bands only" if c == 0
                            else f"{c}% crop, {100 - c}% bands")
        self.timer.start()

    # pictures -------------------------------------------------------------------------------------------
    def open_dialog(self):
        d = self.settings.value("folder", "")
        path, _ = QFileDialog.getOpenFileName(self, "Open picture", d, IMAGE_FILTER)
        if path:
            self.open(path)

    def open(self, path):
        try:
            with Image.open(path) as im:            # (a copy: the file is closed again)
                src = im.copy()
        except Exception as e:                      # noqa: BLE001  (any unreadable file)
            QMessageBox.warning(self, APP_NAME, f"Can't read {path}:\n{e}")
            return
        self.src, self.path = src, path
        self.settings.setValue("folder", os.path.dirname(path))
        work = src.convert("RGB")
        if max(work.size) > WORK_MAX:
            k = WORK_MAX / max(work.size)
            work = work.resize((round(work.size[0] * k), round(work.size[1] * k)), Image.LANCZOS)
        self.work = work
        self.info.setText(f"{os.path.basename(path)}\n{src.size[0]} × {src.size[1]} "
                          f"({src.size[0] / src.size[1]:.3f}:1)")
        self.save_b.setEnabled(True)
        self.changed()                              # (the save option shows the size it will write)
        self.update_preview()

    def dragEnterEvent(self, e):                    # noqa: N802 (Qt's name)
        if e.mimeData().hasUrls():
            e.acceptProposedAction()

    def dropEvent(self, e):                         # noqa: N802
        urls = e.mimeData().urls()
        if urls:
            self.open(urls[0].toLocalFile())

    def update_preview(self):
        if self.work is None:
            return
        size, par, crop, x, y, pad = self.params(self.work)
        out, area = core.fix(self.work, size, par, crop, x, y, pad)
        _, panels = core.comparison(self.work, out, area, size, par, height=PANEL_H)
        for v, p in zip(self.views, panels):          # (the window shows the first two of the three panels)
            v.setPixmap(to_pixmap(p))
        self.statusBar().showMessage(
            f"The screen shows {size[0]} × {size[1]} as {core.area_shape(size, par):.3f}:1; "
            f"the fixed picture is {size[0] / size[1]:.3f}:1, stretched {1 / par:.3f}× across")

    def save(self, path=None):
        if self.src is None:
            return None
        if not path:
            base = os.path.splitext(self.path)[0] + " (CRTFix).png"
            path, _ = QFileDialog.getSaveFileName(self, "Save the fixed picture", base, "PNG (*.png)")
            if not path:
                return None
        size, par, crop, x, y, pad = self.params(self.src)
        out, _ = core.fix(self.src, size, par, crop, x, y, pad, self.exact.isChecked())
        out.save(path)
        self.statusBar().showMessage(f"Saved {path}: {out.size[0]} × {out.size[1]}")
        return path


def self_test():
    """off-screen: open a made-up picture (a circle on a 1.6:1 field), fix it both ways, check the shapes"""
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    app = QApplication.instance() or QApplication([])
    win = Window()
    with tempfile.TemporaryDirectory() as t:
        from PIL import ImageDraw
        img = Image.new("RGB", (800, 500), (10, 10, 40))
        ImageDraw.Draw(img).ellipse((300, 150, 500, 350), fill=(240, 240, 240))
        src = os.path.join(t, "test.png")
        img.save(src)
        win.open(src)
        with Image.open(win.save(os.path.join(t, "out.png"))) as o:
            size = o.size
        if abs(size[0] / size[1] - 1.6) > 0.01:
            print(f"self-test: the fixed picture is {size}, not 1.6:1")
            return 1
        win.crop.setValue(0)
        win.update_preview()
        win.exact.setChecked(True)
        with Image.open(win.save(os.path.join(t, "out2.png"))) as o:
            size = o.size
        if size != (384, 240):
            print(f"self-test: the exact save is {size}")
            return 1
        win.preset.setCurrentIndex(win.preset.findData("custom"))
        win.par.setValue(1.5)
        win.w.setValue(320)
        win.reset()
        state = (win.preset.currentData(), win.par.value(), win.w.value(), win.h.value(), win.crop.value(),
                 win.full.isChecked(), win.pad_auto.isChecked(), win.par.isEnabled())
        if state != (core.DEFAULT_PRESET, 0.75, 384, 240, 100, True, True, False):
            print(f"self-test: reset left {state}")
            return 1
    win.close()
    app.quit()
    print(f"{APP_NAME} {VERSION}: self-test passed")
    return 0


def main():
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    win = Window()
    win.resize(1280, 1000)
    win.show()
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    if args:
        win.open(args[0])
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
