"""Lopsided golden sourdough loaf, score slashes, and rising steam."""

import palette as p
from curves import bezier, rot_ellipse
from prim import circle, poly


def draw_bread(c):
    lobes = (
        (398, 294, 76, 36, -12), (518, 240, 108, 86, -16),
        (642, 232, 152, 122, 14), (748, 336, 82, 70, 26),
    )
    poly(c, ((316, 328), (360, 252), (508, 170), (758, 252), (746, 376)), p.INK)
    for x, y, rx, ry, d in lobes:
        rot_ellipse(c, x, y, rx + 9, ry + 9, d, p.INK)
    poly(c, ((324, 321), (366, 260), (508, 180), (748, 258), (740, 366)), p.BREAD)
    for x, y, rx, ry, d in lobes:
        rot_ellipse(c, x, y, rx, ry, d, p.BREAD)

    rot_ellipse(c, 744, 362, 68, 38, 22, p.BREAD_SHAD, 0.65)
    rot_ellipse(c, 526, 326, 172, 22, 5, p.BREAD_SHAD, 0.42)
    rot_ellipse(c, 606, 170, 96, 44, -8, p.BREAD_HI, 0.72)
    rot_ellipse(c, 586, 192, 84, 32, -12, p.FLOUR, 0.22)

    for x, y, rx, ry, d in (
        (536, 206, 36, 10, -48), (612, 184, 42, 11, -42),
        (686, 184, 38, 10, -34),
    ):
        rot_ellipse(c, x + 3, y + 4, rx + 4, ry + 4, d, p.SCORE_LIP)
        rot_ellipse(c, x, y, rx, ry, d, p.SCORE)

    for col, w, a in ((p.SHAD, 16, 0.24), (p.FLOUR, 10, 0.94)):
        bezier(c, (604, 106), (572, 74), (618, 46), w, col, a=a)
        bezier(c, (618, 46), (646, 30), (618, 16), w - 2, col, a=a)
        bezier(c, (678, 118), (710, 88), (684, 58), w - 2, col, a=a)
    for x, y, r in ((798, 434, 7), (818, 456, 5), (782, 468, 4)):
        circle(c, x, y, r + 3, p.INK)
        circle(c, x, y, r, p.BREAD)
