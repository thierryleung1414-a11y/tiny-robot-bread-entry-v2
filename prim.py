"""Filled geometric primitives: rect, ellipse, circle, rrect, polygon."""

import math


def rect(c, x0, y0, x1, y1, col, a=1.0):
    for y in range(max(0, int(y0)), min(c.h, int(y1))):
        c.span(y, int(x0), int(x1), col, a)


def ellipse(c, cx, cy, rx, ry, col, a=1.0):
    if rx <= 0 or ry <= 0:
        return
    for y in range(max(0, math.floor(cy - ry)), min(c.h, math.ceil(cy + ry))):
        t = (y + 0.5 - cy) / ry
        if abs(t) < 1.0:
            dx = rx * math.sqrt(1.0 - t * t)
            c.aa_span(y, cx - dx, cx + dx, col, a)


def circle(c, cx, cy, r, col, a=1.0):
    ellipse(c, cx, cy, r, r, col, a)


def rrect(c, x0, y0, x1, y1, r, col, a=1.0):
    r = min(r, (x1 - x0) * 0.5, (y1 - y0) * 0.5)
    for y in range(max(0, math.floor(y0)), min(c.h, math.ceil(y1))):
        yc = y + 0.5
        dy = max(0.0, y0 + r - yc, yc - (y1 - r))
        ins = r - math.sqrt(max(0.0, r * r - dy * dy))
        c.aa_span(y, x0 + ins, x1 - ins, col, a)


def poly(c, pts, col, a=1.0):
    n = len(pts)
    if n < 3:
        return
    y0 = max(0, math.floor(min(p[1] for p in pts)))
    y1 = min(c.h, math.ceil(max(p[1] for p in pts)))
    for y in range(y0, y1):
        yc = y + 0.5
        xs = []
        for i in range(n):
            ax, ay = pts[i]
            bx, by = pts[(i + 1) % n]
            if (ay <= yc < by) or (by <= yc < ay):
                xs.append(ax + (yc - ay) * (bx - ax) / (by - ay))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            c.aa_span(y, xs[i], xs[i + 1], col, a)
