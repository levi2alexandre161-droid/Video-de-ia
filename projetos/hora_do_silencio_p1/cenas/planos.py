from .arte import *
from . import arte


def car(t, p):
    box(-200, 566, 1000, 650, "23364d", 0, 0)
    for j in range(13):
        oval((t * 38 + j * 139) % 990 - 250, 390 + j * 30, 210, 54, white, 0, 0.09)
    with group(338 - p * 68, 518 + p * 51, 0.24 + 0.89 * p):
        for d in [-1, 1]:
            box(150 * d - 33, 4, 66, 99, ink, 14)
        path(
            "365268",
            (-196, 50),
            (-192, -62),
            (-145, -97),
            (-107, -184),
            (106, -184),
            (142, -97),
            (191, -62),
            (196, 50),
            b=7,
        )
        path(ink, (-124, -100), (-94, -169), (94, -169), (124, -100))
        oval(61, -133, 26, 29, "080918", 0)
        path("829aaa", (-110, -111), (-87, -162), (0, -162), (-52, -111), b=0, a=0.65)
        box(-73, -38, 146, 54, ink, 14)
        for y in range(-30, 11, 12):
            line("8c9ea6", 3, (-59, y), (59, y))
        for d in [-1, 1]:
            x = 133 * d
            oval(x, -21, 42, 28, "fffed5")
            path(
                "fffac0",
                (x - 26, -34),
                (x + 26, -34),
                (x + d * 435 + 160, 441),
                (x + d * 435 - 160, 441),
                b=0,
                a=0.35,
            )
            for j in range(5):
                oval(x, -21, 60 + j * 32, 58 + j * 23, "fffed0", 0, 0.11)
    for x in (-80, 484):
        box(x, -135, 138, 1170, "33435b")
    for j in range(5):
        box(-80, j * 50 - 104, 740, 50, "526582", 0, 3)
    for j in range(25):
        x = (j * 173) % 540
        y = (j * 47 + 80 * t) % 960
        line("abbacd", 2, (x, y), (x - 4, y + 21))
    path(white, (80, 163), (165, 163), (47, 729), (24, 678), b=0, a=0.12)


def note(t):
    box(-130, -100, 850, 1280, "765356")
    for j in range(9):
        line("50394a", 4, (-100, j * 139), (690, j * 139))
    with group(270, 475, 1, -0.12):
        box(-202, -257, 428, 563, ink, 9)
        box(-214, -270, 426, 560, "fff6d9", 8)
        for j in range(10):
            line("b7cad1", 2, (-202, -164 + j * 45), (198, -164 + j * 45))
        line("eca6a3", 3, (-151, -262), (-151, 282))
        f = ((t - 40.8) / 2.35) % 1
        a = min(1, f * 3)
        x = -107 + 25 * a
        y = -77 - 71 * a
        line(ink, 8, (-107, -77), (x, y))
        if f > 0.34:
            g = min(1, (f - 0.34) * 2.5)
            path(
                "fff6d9",
                (-121, -155),
                (-65, -155),
                (-65, -148 + 83 * g),
                (-121, -148 + 83 * g),
                b=0,
            )
            for j in range(13):
                oval(
                    -95 + sin(j + g * 5) * g * 43,
                    -102 - g * (70 + j * 12),
                    3 + 13 * g,
                    6 + 12 * g,
                    ink,
                    0,
                    (1 - g) * 0.43,
                )
        with group(
            x + sin(t * 39) * 4,
            y + cos(t * 52) * 3 - 27 * max(0, sin((f - 0.5) * 6)),
            1,
            0.09 * sin(t * 24),
        ):
            path("485478", (110, 20), (480, 171), (447, 332), (66, 128))
            oval(107, 48, 84, 69, skin)
            with group(0, 0, 1, 0.84):
                box(-13, -267, 26, 233, blue, 9)
                path(yellow, (-13, -38), (13, -38), (0, 0))
                oval(0, -5, 4, 7, ink, 0)
            for j in range(3):
                box(41 + j * 6, -38 + j * 30, 93, 37, skin, 17, 3)
            with group(40, 5, 1, -0.67):
                box(-12, -19, 104, 43, "ffbe88", 19)


def door(t):
    box(-150, -100, 900, 1300, "38405c")
    box(82, 81, 410, 823, "987465", 10, 7)
    box(103, 105, 365, 765, "6d4750")
    for y in (138, 529):
        box(131, y, 309, 294, "875960", 12)
    box(347, 397, 71, 139, "dba558", 27)
    oval(382, 430, 31, 32, yellow)
    oval(382, 497, 13, 15, ink)
    with group(382, 497, 1, 1.57 * min(1, max(0, (t - 59.1) * 3))):
        line(yellow, 13, (0, 0), (-91, 0))
        oval(-98, 0, 26, 24, yellow)
        oval(-98, 0, 10, 10, ink)
        path("4878ab", (-103, 3), (-337, 305), (-223, 392), (-51, 39))
        oval(-99, 13, 49, 36, skin)
        for j in range(3):
            box(-120, -24 + 20 * j, 59, 24, skin, 11, 3)


def draw(t, marks, narration_time=None, safe_zone=False):
    surface = ca.ImageSurface(ca.FORMAT_RGB24, 1080, 1920)
    c = arte.c = ca.Context(surface)
    arte.t = t
    arte.mono = t >= 72
    arte.warm = t < 15
    c.scale(2, 2)
    c.set_line_join(ca.LINE_JOIN_ROUND)
    c.set_line_cap(ca.LINE_CAP_ROUND)
    cuts = [
        0,
        2,
        5.8,
        9,
        12.6,
        15,
        19.2,
        22.9,
        26.2,
        28.4,
        32,
        36,
        38,
        40.8,
        45.4,
        48.3,
        52,
        54,
        56,
        58.5,
        61,
        63.5,
        67.6,
        72,
        75.6,
        78.6,
        80.4,
        82.5,
        85,
    ]
    j = next(i for i in range(len(cuts) - 1) if t < cuts[i + 1])
    u = t - cuts[j]
    p = u / (cuts[j + 1] - cuts[j])
    shake = 9 * exp(-u * 7) if j in (1, 8, 14, 23, 25) else 0
    z = 1.05 + 0.11 * p + (0.15 if j in (2, 8, 11, 14, 19, 25) else 0)
    with group(270 + shake * sin(t * 72), 480 + shake * cos(t * 66), z):
        c.translate(-270 + 9 * sin(t), -480 + 7 * cos(t))
        with group(-5 * sin(t), 0):
            city()
        if j in [0, 1, 2, 5, 6, 7, 8, 9, 10, 11, 12, 15, 16, 18, 20, 21, 25]:
            room()
        if j <= 2:
            box(38, 321, 465, 493, "a46447", 48)
            box(67, 361, 411, 259, white, 65)
            actor(269, 469 - 89 * min(1, t * 2), 1.26 if j != 1 else 1.63, hush=j == 1)
            box(36, 602, 471, 307, "59b4bc", 43)
            for k in range(6):
                line("36899b", 8, (77 + k * 73, 645), (77 + k * 73, 850))
            if j == 2:
                box(197, 153, 146, 121, white, 16)
                box(197, 153, 146, 34, red, 9)
                label("18", 270, 255, 65, ink, 1)
        elif j in (3, 4):
            actor(119, 464, 1, look=1)
            actor(388, 429, 1.06, j - 1, look=-1)
            oval(337, 196, 115, 77, white)
            for k in range(2):
                oval(382 + k * 8, 286 + k * 21, 10 - k * 3, 10 - k * 3, white, 3)
            if j == 3:
                for d in (-1, 1):
                    oval(337 + d * 20, 180, 24, 24, red, 0)
                path(red, (295, 190), (379, 190), (337, 236), b=0)
            else:
                box(281, 182, 110, 44, "b76846", 7)
                box(281, 167, 110, 23, "ffb6cd", 8)
                for k in range(3):
                    oval(310 + k * 26, 162, 10, 10, red, 2)
        elif j in (5, 9, 12, 20):
            actor(364, 365, 0.87, 1, j < 10, -1)
            box(-90, -100, 268, 1300, "212641")
            actor(91 + 36 * sin(t), 514, 1.19, look=1)
            if j == 5:
                label("23:40:12", 270, 196, 58, yellow, 10)
        elif j in (6, 18, 21):
            actor(278, 398, 1.52, 1, j == 6, -1)
            if j == 18:
                with group(393, 454 + min(1, u) * 172, 1, 0.18):
                    box(-21, -43, 46, 91, ink, 7)
                    box(-17, -38, 34, 65, blue, 4)
                oval(146, 556, 25, 24, yellow)
                line(yellow, 12, (146, 571), (146, 645), (173, 645))
            if j == 21:
                box(306, 529, 102, 171, ink, 14)
                label("00:00", 357, 617, 22, white, 1)
        elif j == 7:
            with group(270, 435, 1, -0.11):
                box(-201, -222, 402, 449, white, 7)
                box(-177, -201, 354, 352, "ffc986")
                actor(-77, -62, 0.85, 2)
                actor(76, -76, 0.9, 3)
                box(-177, 145, 354, 70, white, 0, 0)
                line(ink, 5, (10, -199), (-31, -57), (17, 1), (-22, 141))
        elif j in (8, 11, 15, 16, 25):
            actor(
                270,
                452,
                1.91,
                1 if j == 15 else 0,
                False,
                -1 if j == 15 else 1,
                j == 16,
            )
        elif j == 10:
            actor(272, 355, 1.24)
            box(-70, 559, 700, 529, "825155")
            path(white, (128, 581), (400, 581), (454, 745), (72, 745))
            line(blue, 13, (351, 625), (460, 551 + sin(t * 18) * 10))
        elif j in (13, 14, 17):
            note(t)
        elif j == 19:
            door(t)
        elif j in (22, 23, 24):
            car(t, min(1, max(0, (t - 67.6) / 10.3)))
            if j == 23:
                label("04:00:00", 270, 268, 64, white, 10)
        else:
            box(-100, -100, 800, 1300, ink)
            box(94, 90, 352, 788, white, 6)
            path(
                "57515c", (94, 90), (211 - 54 * p, 166), (211 - 54 * p, 823), (94, 878)
            )
            with group(289, 393, 1 + 0.07 * sin(t)):
                oval(0, -38, 78, 95, "100d19")
                path(
                    "100d19",
                    (-136, 500),
                    (-130, 73),
                    (-115, 8, 105, 0, 124, 80),
                    (139, 500),
                )
        for k in range(19):
            oval(
                (k * 137 + 17 * t) % 620 - 40,
                (k * 79 + 27 * t) % 1030 - 35,
                2 + k % 3,
                2 + k % 3,
                white,
                0,
                0.38,
            )
    if narration_time is not None:
        t = narration_time
    for start, end, text in marks:
        if start <= t < end:
            words = text.split()
            n = (len(words) + 2) // 3
            k = min(n - 1, int(n * (t - start) / (end - start)))
            phrase = " ".join(words[k * 3 : k * 3 + 3]).strip(" —")
            label(
                phrase,
                245 if safe_zone else 270,
                655 if safe_zone else 687,
                44,
                yellow if k % 2 == 0 else white,
                10,
                362 if safe_zone else 464,
            )
            break
    label(
        "@seriesanimadas.br",
        245 if safe_zone else 270,
        237 if safe_zone else 847,
        17,
        white,
        4,
    )
    return surface
