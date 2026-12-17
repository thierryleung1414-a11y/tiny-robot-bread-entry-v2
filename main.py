"""Entry point: compose the 1024x1024 robot baker illustration and save PNG."""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import palette as p
from bg import draw_bg
from board import draw_board
from bowl import draw_bowl
from bread import draw_bread
from canvas import Canvas
from face import draw_face
from flour import draw_flour
from png_io import save_png
from robot_body import draw_body
from robot_head import draw_head
from wheat import draw_wheat


def render():
    c = Canvas(1024, 1024, p.CREAM)
    draw_bg(c)
    draw_bowl(c)
    draw_wheat(c)
    draw_body(c)
    draw_head(c)
    draw_face(c)
    draw_board(c)
    draw_bread(c)
    draw_flour(c)
    return c


def main():
    canvas = render()
    save_png(canvas)


if __name__ == "__main__":
    main()
