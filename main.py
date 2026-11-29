#!/usr/bin/env python3
"""Entry point for news-image-20261129 (Python 3.13, standard library only).

Writes the entry image to /output/entry.png. The image is drawn by
make_image.py at build time and shipped as entry.png beside this file;
this program copies it byte for byte, so repeated runs always write
identical bytes. It validates the PNG signature, the 1024x1024 IHDR
size, the 1 MiB limit, and the SHA-256 digest before and after copying,
failing hard instead of writing a corrupt image. The grader installs
nothing, so this file imports only the standard library. Outside the
grader, MAKEFUN_OUTPUT_DIR stands in for /output.
"""
import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1024 * 1024
EXPECTED_SHA256 = "fc3b724acb8228abd28d1325ca69401640a147b5cf2f27eff1e193eebfc49436"


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def validate_png(data, label):
    if len(data) > MAX_BYTES:
        raise ValueError(f"{label}: {len(data)} bytes exceeds the 1 MiB limit")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"{label}: missing PNG signature")
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError(f"{label}: missing IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(f"{label}: size {(width, height)} != {EXPECTED_SIZE}")
    digest = sha256_hex(data)
    if digest != EXPECTED_SHA256:
        raise ValueError(f"{label}: sha256 {digest} != {EXPECTED_SHA256}")
    return digest


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = source.read_bytes()
    validate_png(data, "source entry.png")
    dest = out_dir / "entry.png"
    shutil.copyfile(source, dest)
    validate_png(dest.read_bytes(), "written entry.png")
    print(f"wrote {dest} ({len(data)} bytes, sha256 {EXPECTED_SHA256})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
