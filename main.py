"""Entry program for news-image-20261126 (b100, layout V96).

Copies the pre-rendered entry.png (built at build time by gen.py with
Pillow) into the grader's output directory. Standard library only:
os + shutil, no Pillow, no numpy, no network.

The image sums up Thursday 26 November 2026 in 50 stories:
3 heroes (Macy's 100th parade postponed; IRGC mine claim in Hormuz;
Trump-tariff market rebound), 10 cards and 37 ALSO items, across
12 regions. Every story carries a literal C / R / CL tag
(confirmed / reported / claim). A two-line DATE CHECK names the
big stories that are NOT 26 Nov (COP31 22 Nov, Shenzhou-24 25 Nov,
Cairo tanker 31 killed 25 Nov, Cartagena hostages 25 Nov,
Australia-Solomon pact 25 Nov, UK energy +26% 25 Nov, Huawei 24 Nov).
"""
import os
import shutil
import struct

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576  # 1 MiB, the bounty limit
MAX_SIDE = 1024


def _check_png(path):
    with open(path, "rb") as fh:
        head = fh.read(8)
    if head != PNG_MAGIC:
        raise SystemExit("not a PNG file: %s" % path)


def _check_size(path):
    # Read width/height straight from the PNG IHDR chunk (stdlib only).
    with open(path, "rb") as fh:
        fh.seek(16)
        raw = fh.read(8)
    width, height = struct.unpack(">II", raw)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit("image too large: %dx%d" % (width, height))
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py")
    _check_png(src)
    width, height = _check_size(src)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    _check_png(dst)
    size = os.path.getsize(dst)
    if size > MAX_BYTES:
        raise SystemExit("entry.png too big: %d bytes" % size)
    print("wrote %s (%d bytes, %dx%d)" % (dst, size, width, height))


if __name__ == "__main__":
    main()
