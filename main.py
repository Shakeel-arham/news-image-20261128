"""Saturday's front page, delivered as a file.

Nothing clever happens here — the picture is already finished and sits
beside this script, so all this does is place a copy of it where the
harness expects to find it. Quiet on purpose.
"""

from os import environ, makedirs
from pathlib import Path
from shutil import copyfile

_here = Path(__file__).resolve().parent
_picture = _here / "entry.png"
_wanted = environ.get("MAKEFUN_OUTPUT_DIR", "out")
makedirs(_wanted, exist_ok=True)
copyfile(_picture, Path(_wanted) / "entry.png")
