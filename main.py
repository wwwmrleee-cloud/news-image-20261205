# news-image-20261205 entry program (v2).
# Python 3.13, standard library only (hashlib, os, struct, sys, zlib).
# Copies the poster beside this file to $MAKEFUN_OUTPUT_DIR/entry.png
# (default /output), then verifies the copy byte-for-byte.
#
# v2 changes over v1: full PNG chunk walk (CRC on every chunk, IHDR
# dimensions, IEND as the final chunk), the 1 MiB / 1024x1024 gate limits,
# and a gate-style report on stderr when a limit is breached.
# No network. Deterministic: two runs write identical bytes.
import hashlib
import os
import struct
import sys
import zlib

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_DIM = 1024


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def check_png(data):
    """Return (width, height, problems): walk every chunk, verify CRCs."""
    problems = []
    if len(data) < 8 or data[:8] != PNG_MAGIC:
        return None, None, ["not a PNG (bad magic)"]
    if len(data) > MAX_BYTES:
        problems.append("picture cap: %d bytes (max %d)"
                        % (len(data), MAX_BYTES))
    pos = 8
    width = height = None
    seen_iend = False
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            problems.append("truncated chunk %r" % ctype.decode("latin1"))
            break
        body = data[pos + 8:pos + 8 + length]
        (crc,) = struct.unpack(">I", data[pos + 8 + length:end])
        if zlib.crc32(ctype + body) & 0xFFFFFFFF != crc:
            problems.append("bad CRC in chunk %r" % ctype.decode("latin1"))
        if ctype == b"IHDR":
            if length != 13:
                problems.append("bad IHDR length %d" % length)
            else:
                width, height = struct.unpack(">II", body[:8])
                if width > MAX_DIM or height > MAX_DIM:
                    problems.append(
                        "picture cap: %dx%d pixels (max %dx%d)"
                        % (width, height, MAX_DIM, MAX_DIM))
                if width < 1 or height < 1:
                    problems.append("picture cap: %dx%d pixels (min 1x1)"
                                    % (width, height))
        if ctype == b"IEND":
            seen_iend = True
            if end != len(data):
                problems.append("trailing bytes after IEND")
            break
        pos = end
    if width is None:
        problems.append("no IHDR chunk")
    if not seen_iend:
        problems.append("no IEND trailer")
    return width, height, problems


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        data = f.read()
    width, height, problems = check_png(data)
    if problems:
        for p in problems:
            print("main.py: entry.png: %s" % p, file=sys.stderr)
        return 1
    with open(dst, "wb") as f:
        f.write(data)

    src_hash = sha256_of(src)
    dst_hash = sha256_of(dst)
    if src_hash != dst_hash:
        print("main.py: copy mismatch: %s != %s" % (src_hash, dst_hash),
              file=sys.stderr)
        return 1
    print("main.py: wrote %s (%d bytes, %dx%d, sha256 %s)"
          % (dst, len(data), width, height, dst_hash))
    return 0


if __name__ == "__main__":
    sys.exit(main())
