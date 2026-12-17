"""Warm cream kitchen background, pale peach arch, hanging lamp, counter."""

import palette as p
from curves import thick_line
from prim import circle, ellipse, poly, rect, rrect


def draw_bg(c):
    # Big soft pale peach arch behind the hero
    circle(c, 512, 425, 336, p.PEACH_RIM)
    rect(c, 176, 425, 848, 812, p.PEACH_RIM)
    circle(c, 512, 425, 322, p.PEACH)
    rect(c, 190, 425, 834, 812, p.PEACH)

    # Cozy hanging pendant lamp (upper-left)
    lx, ly = 132, 168
    ellipse(c, lx, ly + 46, 98, 72, p.LAMP_GLOW, 0.24)
    ellipse(c, lx, ly + 34, 58, 44, p.LAMP_GLOW, 0.38)
    thick_line(c, lx, 0, lx, ly - 54, 6, p.INK)
    rrect(c, lx - 16, ly - 64, lx + 16, ly - 40, 8, p.INK)
    rrect(c, lx - 11, ly - 59, lx + 11, ly - 44, 5, p.LAMP_DARK)
    circle(c, lx, ly + 22, 22, p.INK)
    circle(c, lx, ly + 22, 17, p.LAMP_GLOW)
    for sc, col in ((1.0, p.INK), (0.88, p.LAMP_SHADE)):
        pts = [
            (lx + dx * sc, ly + dy * sc)
            for dx, dy in ((-66, 18), (-52, -24), (-26, -48),
                           (26, -48), (52, -24), (66, 18))
        ]
        poly(c, pts, col)
    ellipse(c, lx, ly + 14, 58, 9, p.LAMP_DARK)
    thick_line(c, lx - 61, ly + 15, lx + 61, ly + 15, 6, p.INK)

    # Wooden counter near the bottom
    rect(c, 0, 808, 1024, 872, p.WOOD_TOP)
    rect(c, 0, 872, 1024, 906, p.WOOD_EDGE)
    rect(c, 0, 906, 1024, 1024, p.WOOD_FRONT)
    rect(c, 0, 906, 1024, 922, p.SHAD, 0.22)
    for y, w in ((808, 7), (872, 6), (906, 6)):
        thick_line(c, 0, y, 1024, y, w, p.INK)
    for x0, x1, y in ((55, 240, 834), (690, 965, 830), (310, 470, 854)):
        thick_line(c, x0, y, x1, y, 4, p.WOOD_GRAIN, 0.55)
