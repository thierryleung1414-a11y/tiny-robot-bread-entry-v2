"""Core RGB pixel buffer with anti-aliased horizontal spans."""

import math


class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.buf = bytearray(bytes(bg) * (w * h))

    def span(self, y, x0, x1, col, a=1.0):
        if a <= 0.0 or y < 0 or y >= self.h:
            return
        x0, x1 = max(0, x0), min(self.w, x1)
        if x1 <= x0:
            return
        b = self.buf
        p0, p1 = (y * self.w + x0) * 3, (y * self.w + x1) * 3
        if a >= 0.999:
            b[p0:p1] = bytes(col) * (x1 - x0)
            return
        inv = 1.0 - a
        r, g, bl = col[0] * a + 0.5, col[1] * a + 0.5, col[2] * a + 0.5
        for i in range(p0, p1, 3):
            b[i] = int(b[i] * inv + r)
            b[i + 1] = int(b[i + 1] * inv + g)
            b[i + 2] = int(b[i + 2] * inv + bl)

    def aa_span(self, y, xl, xr, col, a=1.0):
        if y < 0 or y >= self.h or xr <= xl:
            return
        xl, xr = max(0.0, xl), min(float(self.w), xr)
        if xr <= xl:
            return
        i0, i1 = math.ceil(xl), math.floor(xr)
        if i0 > i1:
            px = int(xl)
            self.span(y, px, px + 1, col, a * (xr - xl))
            return
        if i0 > xl:
            self.span(y, i0 - 1, i0, col, a * (i0 - xl))
        if i1 > i0:
            self.span(y, i0, i1, col, a)
        if xr > i1:
            self.span(y, i1, i1 + 1, col, a * (xr - i1))
