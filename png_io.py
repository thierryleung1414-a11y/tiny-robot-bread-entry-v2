"""Minimal deterministic RGB PNG writer using zlib and struct."""

import os
import struct
import zlib


def _chunk(tag, data):
    body = tag + data
    crc = zlib.crc32(body) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + body + struct.pack(">I", crc)


def encode_png(w, h, buf):
    stride = w * 3
    rows = bytearray((stride + 1) * h)
    dst = 0
    for y in range(h):
        rows[dst] = 0
        src = y * stride
        rows[dst + 1 : dst + 1 + stride] = buf[src : src + stride]
        dst += stride + 1
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    idat = zlib.compress(bytes(rows), 9)
    return (
        b"\x89PNG\r\n\x1a\n"
        + _chunk(b"IHDR", ihdr)
        + _chunk(b"IDAT", idat)
        + _chunk(b"IEND", b"")
    )


def save_png(canvas, primary="/output/entry.png", fallback="./output/entry.png"):
    data = encode_png(canvas.w, canvas.h, canvas.buf)
    for target in (primary, fallback):
        try:
            parent = os.path.dirname(os.path.abspath(target))
            os.makedirs(parent, exist_ok=True)
            with open(target, "wb") as fh:
                fh.write(data)
            return target
        except OSError:
            continue
    raise OSError("Could not write output PNG to primary or fallback path")
