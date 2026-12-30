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


def actor(x, y, s, kind=0, phone=False, look=0, hush=False):
    u = t * 3 + kind
    hair = ["40273a", "191d34", "a24c36", "585369"][kind]
    shirt = ["ff7949", "4878ab", "79d794", "cb5b78"][kind]
    with group(x, y + 3 * sin(u), s, 0.024 * sin(u * 0.67)):
        for d in [-1, 1]:
            box(30 * d - 25, 182, 50, 94, "334664", 15)
            box(34 * d - 34, 254, 68, 31, white, 14)
            box(34 * d - 34, 276, 68, 10, ink, 4, 0)
        box(-72, 55, 144, 154, shirt, 39)
        box(-70, 176, 140, 30, shirt, 10)
        path(
            "000000",
            (-69, 117),
            (-38, 172, 30, 182, 69, 151),
            (68, 178),
            (-69, 178),
            b=0,
            a=0.13,
        )
        oval(0, 63, 65, 33, shirt)
        for d in [-1, 1]:
            line(white, 4, (15 * d, 80), (19 * d, 108))
            hx = d * (89 + 7 * sin(u + d))
            hy = 167 + 9 * cos(u + d)
            if phone and d == 1:
                hx, hy = 91, 38 + 4 * sin(u)
            if hush and d == -1:
                hx, hy = -15, 69 + 5 * cos(u)
            points = ((55 * d, 104), (115 * d, 126, 96 * d, hy + 33, hx, hy))
            line(ink, 41, *points)
            line(shirt, 32, *points)
            oval(hx, hy, 19, 22, skin)
        if kind == 0:
            path(
                yellow,
                (3, 114),
                (-16, 143),
                (0, 142),
                (-6, 162),
                (20, 130),
                (3, 132),
                b=3,
            )
        with group(0, 3 * cos(u), 1, 0.05 * sin(u * 0.74) + look * 0.06):
            for d in [-1, 1]:
                oval(86 * d, 13, 17, 20, skin)
            oval(0, -8, 91, 88, skin, 5)
            oval(0, -22, 89, 83, "ffcc93", 0)
            path(
                hair,
                (-85, 7),
                (-110, -59, -65, -107, -31, -102),
                (-54, -119),
                (-6, -111),
                (21, -127),
                (18, -110),
                (92, -103, 110, -41, 83, 4),
                (65, -45),
                (41, -34),
                (48, -56),
                (4, -28, -17, -44, -39, -31),
                (-22, -55),
                (-68, -34),
            )
            (
                line("ffffff", 6, (-55, -73), (-42, -88, -24, -83, -17, -87))
                if kind == 3
                else line("84536a", 6, (-55, -73), (-42, -88, -24, -83, -17, -87))
            )
            if kind == 2:
                oval(-66, -96, 30, 31, hair)
            for d in [-1, 1]:
                with group(d * 37, 6):
                    oval(d * 14, 32, 17, 7, "f78667", 0, 0.67)
                    h = max(0.065, 1 - max(0, cos(u * 1.04)) ** 95)
                    with group(0, 0):
                        c.scale(1, h)
                        oval(0, 0, 28, 31, white, 3)
                        q = look * 8 + sin(u) * 2
                        oval(q, 3, 18, 23, "754036" if kind != 1 else "38597c", 3)
                        oval(q, 1, 15, 18, ink, 0)
                        oval(q - 6, -7, 7, 8, white, 0)
                        oval(q + 6, 10, 3, 3, white, 0)
                    with group(
                        0, -37 - 3 * sin(u), 1, d * (-0.38 if kind == 1 else 0.35)
                    ):
                        line(ink, 6, (-16, 0), (-6, -6, 7, -6, 16, 0))
            if kind >= 2:
                line(ink, 4, (-15, 48), (-8, 62, 10, 62, 15, 48))
            elif kind == 1 and not phone:
                line(ink, 4, (-14, 51), (13, 48))
            else:
                h = 7 + 4 * sin(t * 21) if phone else 10 + 4 * sin(u * 2)
                oval(0, 49, 13, h, "64223a", 3)
                oval(0, 50 + h * 0.45, 7, h * 0.37, "fc8090", 0)
            if phone:
                with group(87, 0, 1, -0.15):
                    box(-15, -37, 34, 83, ink, 7)
                    box(-10, -28, 24, 58, blue, 4, 0)
                    oval(9, 36, 14, 17, skin)
            if kind == 0 and t > 15:
                path("80e6ff", (73, 13), (45, 55, 94, 53, 73, 13), b=2)
            if hush:
                for j in range(3):
                    f = (t * 1.7 + j * 0.31) % 1
                    oval(
                        20 + f * 77, 51 - j * 10, 4 + 14 * f, 3 + 6 * f, white, 0, 1 - f
                    )


def city():
    box(-200, -200, 1000, 1300, "ffda91" if warm else "507596", 0, 0)
    oval(376, 151, 69, 69, "fff4b7", 0)
    for j in range(6):
        x = (t * 12 + j * 167) % 940 - 220
        oval(x, 115 + j * 39, 80, 16, white, 0, 0.53)
    for j in range(10):
        x = j * 96 - 180
        y = 270 + 56 * sin(j * 12.43)
        box(x, y, 92, 390, ["eca55c", "e77d61", "a2c08f"][j % 3] if warm else "324762")
        path("a84849" if warm else ink, (x - 7, y), (x + 46, y - 61), (x + 99, y))
        for k in range(4):
            box(
                x + 12 + 38 * (k % 2),
                y + 26 + k // 2 * 60,
                28,
                41,
                "fff2af" if sin(j + k + t * 0.6) > 0.1 else "708fb1",
                3,
                3,
            )
    box(-200, 555, 1000, 650, "eab679" if warm else "283653", 0, 0)
    for j in range(7):
        x = j * 123 - 84
        line(ink, 12, (x, 560), (x, 406))
        for k in range(3):
            oval(
                x + 29 * (k - 1) + 4 * sin(t + j),
                429 - 34 * (k == 1),
                35,
                61,
                "70a96d" if warm else "24596a",
            )


def room():
    wall = "ffcb91" if warm else "495476"
    for x, w in [(-200, 266), (474, 300)]:
        box(x, -200, w, 1400, wall)
    box(-200, -200, 950, 296, wall)
    box(-200, 511, 950, 700, wall)
    for x in (58, 265, 464):
        box(x, 94, 18, 420, white, 3)
    box(43, 502, 452, 27, white, 6)
    box(42, 71, 456, 31, "8f544a", 7)
    for d in [-1, 1]:
        with group(270, 98):
            c.scale(d, 1)
            path(
                "e35946" if warm else "23345c",
                (74, 0),
                (98, 128, 157 + 8 * sin(t), 220, 174, 225),
                (131, 413),
                (230, 413),
                (230, 0),
            )
            box(164, 212, 65, 22, yellow, 7)
    box(-200, 759, 950, 450, "986452" if warm else "303551")
    for j in range(10):
        line(ink, 2, (j * 82 - 120, 760), (j * 152 - 390, 1050))
