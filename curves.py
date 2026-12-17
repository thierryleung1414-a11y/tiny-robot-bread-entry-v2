"""Rotated ellipses, thick lines, polylines, arcs, and Bezier curves."""

from math import atan2, cos, pi, radians, sin
from prim import circle, poly


def rot_ellipse(c, cx, cy, rx, ry, deg, col, a=1.0, steps=36):
    rad = radians(deg)
    cs, sn = cos(rad), sin(rad)
    pts = []
    for i in range(steps):
        th = 2.0 * pi * i / steps
        lx, ly = rx * cos(th), ry * sin(th)
        pts.append((cx + lx * cs - ly * sn, cy + lx * sn + ly * cs))
    poly(c, pts, col, a)


def thick_line(c, x0, y0, x1, y1, w, col, a=1.0):
    r, dx, dy = w * 0.5, x1 - x0, y1 - y0
    if dx * dx + dy * dy < 1e-6:
        circle(c, x0, y0, r, col, a)
        return
    ang = atan2(dy, dx)
    pts = []
    for cx, cy, off in ((x1, y1, -0.5), (x0, y0, 0.5)):
        for k in range(9):
            th = ang + pi * (k / 8.0 + off)
            pts.append((cx + r * cos(th), cy + r * sin(th)))
    poly(c, pts, col, a)


def polyline(c, pts, w, col, a=1.0):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        thick_line(c, x0, y0, x1, y1, w, col, a)


def arc(c, cx, cy, rx, ry, d0, d1, w, col, steps=20, a=1.0):
    pts = []
    for i in range(steps + 1):
        th = radians(d0 + (d1 - d0) * i / steps)
        pts.append((cx + rx * cos(th), cy + ry * sin(th)))
    polyline(c, pts, w, col, a)


def bezier(c, p0, p1, p2, w, col, steps=20, a=1.0):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        u = 1.0 - t
        pts.append((
            u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0],
            u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1],
        ))
    polyline(c, pts, w, col, a)
