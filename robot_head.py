"""Big rounded mint/teal robot head, visor bezel, and tilted white chef hat."""

import palette as p
from curves import rot_ellipse, thick_line
from prim import circle, ellipse, poly, rrect


def _hat(c):
    # Tilted white chef toque seated snugly on the upper-left crown
    puffs = ((370, 428, 30), (408, 412, 36), (446, 422, 30))
    band = ((358, 476), (468, 444), (458, 412), (348, 444))
    for x, y, r in puffs:
        circle(c, x, y, r + 7, p.INK)
    poly(c, band, p.INK)
    thick_line(c, 358, 476, 468, 444, 14, p.INK)
    for x, y, r in puffs:
        circle(c, x, y, r, p.WHITE)
    ellipse(c, 428, 430, 30, 15, p.CLOTH_SHAD, 0.50)
    poly(c, ((363, 469), (461, 440), (454, 418), (356, 447)), p.WHITE)
    thick_line(c, 362, 468, 460, 439, 6, p.CLOTH_SHAD, 0.65)
    thick_line(c, 388, 438, 382, 418, 4, p.CLOTH_SHAD)
    thick_line(c, 422, 430, 420, 410, 4, p.CLOTH_SHAD)


def draw_head(c):
    # Warm cast shadow under head onto chest/apron + neck stub
    ellipse(c, 512, 682, 92, 16, p.SHAD, 0.28)
    rrect(c, 480, 646, 544, 678, 8, p.INK)
    rrect(c, 486, 650, 538, 674, 5, p.STEEL)
    for ex in (330, 694):
        rrect(c, ex - 18, 534, ex + 18, 592, 12, p.INK)
        rrect(c, ex - 12, 540, ex + 12, 586, 8, p.STEEL)

    # Big rounded mint/teal head shell + visor screen
    rrect(c, 344, 454, 680, 672, 74, p.INK)
    rrect(c, 352, 462, 672, 664, 67, p.MINT)
    rrect(c, 356, 616, 668, 662, 34, p.MINT_SHAD, 0.45)
    rot_ellipse(c, 426, 476, 44, 9, -6, p.MINT_HI, 0.80)
    rrect(c, 376, 488, 648, 644, 52, p.INK)
    rrect(c, 383, 495, 641, 637, 46, p.VISOR)
    _hat(c)
