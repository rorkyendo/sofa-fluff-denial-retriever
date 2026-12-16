#!/usr/bin/env python3
"""Sofa Fluff Denial — make.fun entry.

Writes the original 1024x1024 picture shipped in this repository
(entry.png) to /output/entry.png, as the bounty requires. The picture:
a golden retriever sitting proudly amid exploded sofa-cushion fluff —
a wig of stuffing on its head, a strand hanging from its mouth, one
paw raised in denial — in front of the torn teal cushion that gives
it away. The output directory can be overridden with
MAKEFUN_OUTPUT_DIR for local testing.

Standard library only, no network.
"""

import os
import shutil
import struct

MAX_BYTES = 1_048_576  # 1 MiB gate
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
IEND_CHUNK = b"\x00\x00\x00\x00IEND\xaeB`\x82"  # length, type, CRC


def validate(path: str) -> None:
    """Refuse anything the sealed gate would: not a whole PNG, the
    wrong size, or over 1 MiB. A whole PNG ends with the exact IEND
    chunk, so a truncated copy is caught here rather than at grading."""
    size = os.path.getsize(path)
    if not 0 < size <= MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, outside 1..{MAX_BYTES}")
    with open(path, "rb") as f:
        header = f.read(24)
        f.seek(max(0, size - len(IEND_CHUNK)))
        tail = f.read(len(IEND_CHUNK))
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png is not a PNG")
    if header[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, expected 1024x1024")
    if tail != IEND_CHUNK:
        raise SystemExit("entry.png is truncated: no IEND chunk at the end")


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    validate(source)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    if os.path.abspath(destination) != os.path.abspath(source):
        staging = destination + ".tmp"
        try:
            shutil.copyfile(source, staging)
            validate(staging)
        except BaseException:
            if os.path.exists(staging):
                os.remove(staging)
            raise
        os.replace(staging, destination)
    validate(destination)


if __name__ == "__main__":
    main()
