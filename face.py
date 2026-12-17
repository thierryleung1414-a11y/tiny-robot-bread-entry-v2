"""Expressive robot face: wide proud glowing eye, happy squint, rosy cheeks."""

import palette as p
from curves import arc, thick_line
from prim import circle, ellipse


def draw_face(c):
    # Left eye: large glowing round eye wide with earnest pride
    lx, ly = 450, 560
    circle(c, lx, ly, 60, p.EYE_GLOW, 0.14)
    circle(c, lx, ly, 48, p.EYE_GLOW, 0.28)
    circle(c, lx, ly, 38, p.EYE_GLOW)
    circle(c, lx, ly, 30, p.EYE_CORE)
    # Sparkle catchlights looking up-right toward the lopsided loaf
    circle(c, lx + 12, ly - 12, 12, p.FLOUR)
    circle(c, lx - 11, ly + 11, 5.5, p.FLOUR)
    circle(c, lx + 19, ly + 4, 3.5, p.FLOUR)

    # Right eye: squinting happily with warm glow and cheerful crinkles
    rx, ry = 576, 578
    ellipse(c, rx, ry - 16, 46, 32, p.EYE_GLOW, 0.18)
    ellipse(c, rx, ry - 16, 34, 23, p.EYE_GLOW, 0.26)
    arc(c, rx, ry, 31, 27, 198, 342, 16, p.EYE_GLOW)
    arc(c, rx, ry, 31, 27, 202, 338, 9, p.EYE_CORE)
    thick_line(c, rx + 33, ry - 8, rx + 41, ry - 15, 5, p.EYE_GLOW, 0.85)
    thick_line(c, rx + 35, ry + 1, rx + 43, ry - 2, 4, p.EYE_GLOW, 0.70)

    # Rosy coral cheeks
    for cx in (414, 610):
        ellipse(c, cx, 606, 27, 15, p.CHEEK, 0.36)
        ellipse(c, cx, 606, 21, 11, p.CHEEK, 0.88)

    # Small proud smile right between the cheeks
    ellipse(c, 514, 604, 32, 19, p.EYE_GLOW, 0.16)
    arc(c, 514, 592, 26, 19, 18, 162, 11, p.EYE_GLOW)
    arc(c, 514, 592, 26, 19, 20, 160, 5.5, p.EYE_CORE)
