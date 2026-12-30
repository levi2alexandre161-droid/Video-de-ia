import cairocffi as ca
from math import sin, cos, pi, exp
from functools import lru_cache
from contextlib import contextmanager

ink = "272138"
white = "fff8ed"
yellow = "ffda55"
red = "f45b55"
blue = "4cd7da"
skin = "ffb677"


@lru_cache(None)
def rgb(color):
    return tuple(x / 255 for x in bytes.fromhex(color))


def paint(color, a=1):
    r, g, b = rgb(color)
    if mono:
        r = g = b = 0.299 * r + 0.587 * g + 0.114 * b
    c.set_source_rgba(r, g, b, a)


def finish(color, w, a):
    if color:
        paint(color, a)
        c.fill_preserve()
    if w:
        paint(ink, a)
        c.set_line_width(w)
        c.stroke()
    c.new_path()


@contextmanager
def group(x, y, s=1, r=0):
    c.save()
    c.translate(x, y)
    c.rotate(r)
    c.scale(s, s)
    yield
    c.restore()


def box(x, y, w, h, color, r=0, b=4, a=1):
    if r:
        for j, (u, v) in enumerate(
            [
                (x + w - r, y + r),
                (x + w - r, y + h - r),
                (x + r, y + h - r),
                (x + r, y + r),
            ]
        ):
            c.arc(u, v, r, (j - 1) * pi / 2, j * pi / 2)
        c.close_path()
    else:
        c.rectangle(x, y, w, h)
    finish(color, b, a)


def oval(x, y, w, h, color, b=4, a=1):
    c.save()
    c.translate(x, y)
    c.scale(w, h)
    c.arc(0, 0, 1, 0, 2 * pi)
    c.restore()
    finish(color, b, a)


def path(color, *pts, b=4, a=1):
    c.move_to(*pts[0])
    for p in pts[1:]:
        if len(p) == 2:
            c.line_to(*p)
        else:
            c.curve_to(*p)
    if color:
        c.close_path()
    finish(color, b, a)


def line(color, width, *pts):
    c.move_to(*pts[0])
    for p in pts[1:]:
        if len(p) == 2:
            c.line_to(*p)
        else:
            c.curve_to(*p)
    paint(color)
    c.set_line_width(width)
    c.stroke()


def label(txt, x, y, size, col=white, stroke=5, limit=480):
    c.select_font_face("DejaVu Sans", 0, 1)
    c.set_font_size(size)
    w = c.text_extents(txt)[4]
    if w > limit:
        size *= limit / w
        c.set_font_size(size)
        w = c.text_extents(txt)[4]
    c.move_to(x - w / 2, y)
    c.text_path(txt)
    paint(ink)
    c.set_line_width(stroke)
    c.stroke_preserve()
    paint(col)
    c.fill()
