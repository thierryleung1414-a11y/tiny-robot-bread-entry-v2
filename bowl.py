"""Left counter prop: flour mixing bowl with wooden spoon."""

import palette as p
from curves import rot_ellipse, thick_line
from prim import circle, ellipse, poly, rrect


def draw_bowl(c):
    bx, by = 176, 824
    ellipse(c, bx, by + 18, 84, 16, p.SHAD, 0.30)

    # Wooden spoon peeking out at a jaunty angle
    thick_line(c, bx - 48, by - 84, bx + 4, by - 26, 17, p.INK)
    thick_line(c, bx - 48, by - 84, bx + 4, by - 26, 9, p.BOARD_TOP)
    rot_ellipse(c, bx - 54, by - 90, 17, 11, 44, p.INK)
    rot_ellipse(c, bx - 54, by - 90, 12, 7, 44, p.BOARD_TOP)

    # Ceramic bowl body + base foot
    rrect(c, bx - 44, by + 6, bx + 44, by + 22, 6, p.INK)
    rrect(c, bx - 38, by + 10, bx + 38, by + 17, 4, p.BOWL_SHAD)
    cup = [(-74, -44), (-64, -6), (-42, 14), (42, 14), (64, -6), (74, -44)]
    poly(c, [(bx + x, by + y) for x, y in cup], p.INK)
    poly(c, [(bx + x * 0.90, by + y * 0.88 - 1) for x, y in cup], p.BOWL)
    poly(c, [(bx + x * 0.45 + 24, by + y * 0.80 - 1) for x, y in cup],
         p.BOWL_SHAD, 0.45)

    # Rim + soft flour mound inside
    ellipse(c, bx, by - 44, 74, 18, p.INK)
    ellipse(c, bx, by - 44, 67, 12, p.BOWL_IN)
    for dx, dy, r in ((-22, -48, 15), (2, -53, 20), (24, -47, 14)):
        circle(c, bx + dx, by + dy, r, p.FLOUR)
