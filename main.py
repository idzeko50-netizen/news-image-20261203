"""Entry program for the make.fun bounty news-image-20261203.

Copies the pre-drawn front page (entry/entry.png, drawn in code by
compose.py) to MAKEFUN_OUTPUT_DIR (default /output) as entry.png,
then verifies the copy: PNG magic, IHDR chunk, dimensions, size and
SHA-256. Standard library only, no network.
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry", "entry.png")
MAX_BYTES = 1048576
EXPECTED_SIZE = (1024, 1024)


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_png(path):
    """Check PNG magic, IHDR dimensions and size; return (width, height)."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG file: %s" % path
    assert head[12:16] == b"IHDR", "first chunk is not IHDR: %s" % path
    width, height = struct.unpack(">II", head[16:24])
    assert (width, height) == EXPECTED_SIZE, (
        "wrong dimensions %dx%d, expected 1024x1024" % (width, height))
    size = os.path.getsize(path)
    assert 0 < size <= MAX_BYTES, "size %d outside (0, 1 MiB]" % size
    with open(path, "rb") as fh:
        tail = fh.read()
    assert tail[-12:] == b"\x00\x00\x00\x00IEND\xaeB`\x82", (
        "missing IEND tail chunk")
    return width, height


def main():
    # Verify the source image before copying anything.
    verify_png(SRC)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    os.chmod(dest, 0o644)
    width, height = verify_png(dest)
    got = sha256_of(dest)
    want = sha256_of(SRC)
    assert got == want, "SHA-256 mismatch after copy: %s != %s" % (got, want)
    mode = oct(os.stat(dest).st_mode & 0o777)
    assert mode == "0o644", "output mode is %s, expected 0644" % mode
    print("entry.png: %dx%d, %d bytes, sha256 %s, mode 0644"
          % (width, height, os.path.getsize(dest), got))
    return 0


if __name__ == "__main__":
    sys.exit(main())
