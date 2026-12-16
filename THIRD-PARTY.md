# Third-party software

CRTFix's own code is under the MIT licence (`LICENSE` in the repository, `LICENSE.txt` in the packages). The packages (Windows, macOS, Linux) also contain these
programs and libraries, each under its own licence.

| Component | Version in the packages | Licence | Source |
| --- | --- | --- | --- |
| Python (the interpreter, bundled) | 3.12 | Python Software Foundation License | https://www.python.org |
| Qt for Python (PySide6 Essentials, with Shiboken) and the Qt libraries | 6.11.2 | LGPL v3 (also offered under GPL v2/v3) | https://www.qt.io/qt-for-python |
| Pillow | 12.3.0 | HPND (MIT-CMU style, permissive) | https://python-pillow.org |
| PyInstaller (builds the packages; its bootloader is included) | 6.22.3 | GPL v2 or later with an exception that allows distributing the built programs under any licence | https://pyinstaller.org |

## Qt (LGPL v3)

CRTFix uses Qt through PySide6 as shared libraries (DLLs / `.so` / `.dylib` files inside the package folder or
app bundle). They are not modified and not linked into CRTFix's own files, so you can replace them with another
build of the same Qt version. The Qt and PySide6 source code and the full LGPL v3 text are available at
https://www.qt.io/download-open-source and https://code.qt.io. Qt is a trademark of The Qt Company.

## Pillow (HPND)

Copyright (c) 1997-2011 by Secret Labs AB; (c) 1995-2011 by Fredrik Lundh and contributors; (c) 2010 by Jeffrey A.
Clark and contributors. Permission to use, copy, modify and distribute this software and its documentation for
any purpose and without fee is hereby granted, provided that the above copyright notice appears in all copies and
that both that copyright notice and this permission notice appear in supporting documentation. The software is
provided "as is", without warranty. Full text: https://github.com/python-pillow/Pillow/blob/main/LICENSE

## Python

Copyright (c) 2001 Python Software Foundation; all rights reserved. Licence text:
https://docs.python.org/3/license.html
