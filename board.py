"""Tilted wooden baking paddle held aloft by the kitchen robot."""

import palette as p
from curves import rot_ellipse, thick_line
from prim import circle, poly


def draw_board(c):
    # Paddle handle jutting out to the left
    thick_line(c, 204, 326, 278, 332, 28, p.INK)
    thick_line(c, 206, 326, 276, 332, 16, p.BOARD_TOP)
    circle(c, 214, 327, 5, p.INK)

    # Main wooden slab tilted down toward the heavy right side
    poly(c, ((260, 309), (744, 350), (738, 392), (258, 351)), p.INK)
    poly(c, ((266, 332), (734, 372), (732, 386), (264, 346)), p.BOARD_SIDE)
    poly(c, ((268, 316), (736, 356), (734, 376), (266, 336)), p.BOARD_TOP)

    # Subtle wood grain & shadow under the loaf
    thick_line(c, 290, 334, 440, 346, 3, p.BOARD_SIDE, 0.45)
    rot_ellipse(c, 570, 356, 165, 14, 5, p.SHAD, 0.40)
