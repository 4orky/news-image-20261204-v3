"""Hand the grader the finished front page for 4 December 2026.

The picture was painted once, while the entry was being built, and
kept here as entry.png: one broadsheet, 1024 pixels on a side, holding
the day's news from the Kyiv mall strike to the Corum earthquake. This
file paints nothing and reaches for no network; it only makes sure the
kept picture is intact, sets an identical copy down where the grader
asks for it, and reads that copy back to confirm nothing shifted in
transit. Run it twice and the two copies match, because the kept
picture never changes."""

import hashlib as _hl
from os import getenv as _getenv
from pathlib import Path as _Path

_HERE = _Path(__file__).resolve().parent
_ORIGINAL = _HERE / "entry.png"
_OUTDIR = _Path(_getenv("MAKEFUN_OUTPUT_DIR", "/output"))
_TARGET = _OUTDIR / "entry.png"

_MAXBYTES = 1024 * 1024
_SIDE = 1024
_SIGNATURE = bytes.fromhex("89504e470d0a1a0a")


def _stop(problem):
    raise SystemExit("entry rejected: " + problem)


def _measure(picture):
    if picture[:8] != _SIGNATURE:
        _stop("entry.png does not open with the PNG signature")
    across = int.from_bytes(picture[16:20], byteorder="big")
    down = int.from_bytes(picture[20:24], byteorder="big")
    if (across, down) != (_SIDE, _SIDE):
        _stop("entry.png measures %d by %d, not 1024 by 1024" % (across, down))


def _deliver():
    picture = _ORIGINAL.read_bytes()
    if len(picture) > _MAXBYTES:
        _stop("entry.png runs %d bytes, past the 1 MiB limit" % len(picture))
    _measure(picture)
    _OUTDIR.mkdir(parents=True, exist_ok=True)
    _TARGET.write_bytes(picture)
    landed = _TARGET.read_bytes()
    if landed != picture:
        _stop("the copy at %s is not byte-for-byte entry.png" % _TARGET)
    fingerprint = _hl.sha256(landed).hexdigest()
    print(f"entry.png -> {_TARGET}: {len(landed)} bytes, sha256 {fingerprint}")


if __name__ == "__main__":  # launch
    _deliver()
