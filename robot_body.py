"""Robot legs, raised thin arms, mint/teal torso, and white apron."""

import palette as p
from curves import polyline, thick_line
from prim import circle, ellipse, rrect


def _arm(c, pts):
    polyline(c, pts, 32, p.INK)
    polyline(c, pts, 18, p.MINT)
    # Shoulder and elbow joints
    for jx, jy in pts[:2]:
        circle(c, jx, jy, 17, p.INK)
        circle(c, jx, jy, 11, p.STEEL)
        circle(c, jx - 3, jy - 3, 4, p.MINT_HI)
    hx, hy = pts[-1]
    ellipse(c, hx, hy, 22, 16, p.INK)
    ellipse(c, hx, hy, 15, 10, p.STEEL)


def draw_body(c):
    ellipse(c, 512, 838, 128, 18, p.SHAD, 0.34)
    _arm(c, ((416, 696), (294, 558), (330, 358)))
    _arm(c, ((608, 696), (732, 570), (690, 386)))

    # Stubby legs and feet
    for fx in (458, 566):
        rrect(c, fx - 18, 792, fx + 18, 826, 8, p.INK)
        rrect(c, fx - 12, 796, fx + 12, 822, 5, p.STEEL)
        rrect(c, fx - 32, 812, fx + 32, 840, 14, p.INK)
        rrect(c, fx - 26, 818, fx + 26, 834, 10, p.MINT_SHAD)

    # Compact mint/teal torso
    rrect(c, 412, 658, 612, 808, 42, p.INK)
    rrect(c, 420, 666, 604, 800, 36, p.MINT)
    rrect(c, 540, 672, 600, 796, 28, p.MINT_SHAD, 0.50)

    # White kitchen apron + waist ties + front pocket
    thick_line(c, 414, 720, 610, 720, 12, p.INK)
    thick_line(c, 418, 720, 606, 720, 6, p.WHITE)
    rrect(c, 438, 684, 586, 806, 20, p.INK)
    rrect(c, 444, 690, 580, 800, 15, p.WHITE)
    rrect(c, 536, 692, 578, 798, 12, p.CLOTH_SHAD, 0.45)
    rrect(c, 470, 742, 554, 784, 12, p.INK)
    rrect(c, 475, 747, 549, 779, 8, p.WHITE)
