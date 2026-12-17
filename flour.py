"""Flour splodges on hat, face, shoulders, apron, and floating puffs."""

import palette as p
from curves import rot_ellipse
from prim import circle, ellipse


def _puff(c, x, y, s, a=0.72):
    circle(c, x, y, s, p.FLOUR, a * 0.50)
    circle(c, x - s * 0.55, y + s * 0.15, s * 0.72, p.FLOUR, a)
    circle(c, x + s * 0.50, y + s * 0.10, s * 0.65, p.FLOUR, a)
    circle(c, x, y - s * 0.20, s * 0.78, p.FLOUR, a)


def _splodge(c, x, y, s, d, rim):
    if rim:
        rot_ellipse(c, x, y, s * 1.15, s * 0.70, d, p.CLOTH_SHAD, 0.30)
    rot_ellipse(c, x, y, s, s * 0.60, d, p.FLOUR, 0.90)
    circle(c, x + s * 0.65, y - s * 0.25, s * 0.36, p.FLOUR, 0.85)
    circle(c, x - s * 0.55, y + s * 0.30, s * 0.28, p.FLOUR, 0.80)


def draw_flour(c):
    for x, y, s, d, r in (
        (382, 418, 15, -20, 1), (434, 424, 12, 16, 1), (402, 514, 15, -24, 0),
        (632, 506, 12, 24, 0), (384, 622, 14, -14, 0), (424, 678, 16, -18, 0),
        (596, 682, 15, 22, 0), (294, 554, 12, -28, 0), (472, 718, 18, -12, 1),
        (546, 730, 15, 16, 1), (506, 764, 13, -8, 1),
    ):
        _splodge(c, x, y, s, d, r)

    ellipse(c, 268, 840, 34, 9, p.FLOUR, 0.85)
    ellipse(c, 304, 848, 18, 6, p.FLOUR, 0.72)

    for x, y, s, a in (
        (256, 434, 18, 0.78), (218, 516, 13, 0.68), (776, 496, 19, 0.78),
        (828, 416, 14, 0.68), (336, 246, 15, 0.72), (756, 162, 14, 0.66),
        (338, 698, 12, 0.66), (694, 684, 14, 0.70),
    ):
        _puff(c, x, y, s, a)
    for x, y, r in (
        (292, 408, 4), (242, 474, 3), (750, 536, 4), (806, 466, 3),
        (472, 468, 3), (620, 622, 4), (496, 698, 3), (366, 650, 3),
    ):
        circle(c, x, y, r, p.FLOUR, 0.90)
