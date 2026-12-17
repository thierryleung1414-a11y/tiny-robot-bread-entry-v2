"""Right counter prop: ceramic crock holding golden wheat stalks."""

from math import atan2, degrees
import palette as p
from curves import bezier, rot_ellipse
from prim import ellipse, rrect


def _stalk(c, p0, p1, p2):
    bezier(c, p0, p1, p2, 6, p.INK)
    bezier(c, p0, p1, p2, 3, p.WHEAT_DARK)
    for t in (0.56, 0.70, 0.84, 0.98):
        u = 1.0 - t
        x = u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0]
        y = u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1]
        tx = 2 * u * (p1[0] - p0[0]) + 2 * t * (p2[0] - p1[0])
        ty = 2 * u * (p1[1] - p0[1]) + 2 * t * (p2[1] - p1[1])
        ang = degrees(atan2(ty, tx))
        for s in (-1, 1):
            rot_ellipse(c, x + s * 6, y, 12, 6, ang + s * 28, p.INK, steps=16)
            rot_ellipse(c, x + s * 6, y, 8, 3.5, ang + s * 28, p.WHEAT, steps=16)


def draw_wheat(c):
    wx, wy = 868, 826
    ellipse(c, wx, wy + 18, 54, 13, p.SHAD, 0.30)
    _stalk(c, (wx - 8, wy - 48), (wx - 36, wy - 132), (wx - 68, wy - 196))
    _stalk(c, (wx + 2, wy - 48), (wx + 6, wy - 140), (wx + 24, wy - 218))
    _stalk(c, (wx + 12, wy - 48), (wx + 46, wy - 122), (wx + 76, wy - 176))

    # Ceramic crock body and lip
    rrect(c, wx - 42, wy - 62, wx + 42, wy + 18, 20, p.INK)
    rrect(c, wx - 36, wy - 56, wx + 36, wy + 12, 15, p.CROCK)
    rrect(c, wx + 4, wy - 52, wx + 34, wy + 10, 12, p.CROCK_SHAD, 0.55)
    rrect(c, wx - 46, wy - 70, wx + 46, wy - 50, 10, p.INK)
    rrect(c, wx - 40, wy - 65, wx + 40, wy - 55, 6, p.CROCK)
