import arte
from personagens import *


def smooth(x):
    x = max(0, min(1, x))
    return x * x * (3 - 2 * x)


def brilho(x, y, r, color):
    grad = ca.RadialGradient(x, y, 0, x, y, r)
    col = rgb(color) if not arte.mono else (1, 1, 1)
    grad.add_color_stop_rgba(0, *col, 0.65)
    grad.add_color_stop_rgba(1, *col, 0)
    arte.c.set_source(grad)
    arte.c.rectangle(x - r, y - r, 2 * r, 2 * r)
    arte.c.fill()


def rua(t):
    box(-300, -250, 1200, 1580, "233550", 0, 0)
    oval(151, 246, 67, 67, "abe5ea", 0)
    brilho(151, 246, 144, "90efff")
    for j in range(10):
        x = j * 103 - 212
        y = 315 + 48 * sin(j * 2)
        box(x, y, 99, 390, "202b43")
        path("122339", (x - 9, y), (x + 51, y - 63), (x + 108, y))
        for k in range(4):
            box(
                x + 16 + k % 2 * 42,
                y + 24 + k // 2 * 53,
                25,
                39,
                "ffda85" if (k + j) % 4 == 1 else "365470",
                3,
                3,
            )
    box(-200, 613, 950, 620, "172a44", 0, 0)
    for j in range(16):
        oval(
            250 + 280 * cos(j * 7) + 23 * sin(t * 0.5 + j),
            552 + j * 31,
            115 + 30 * cos(j),
            3,
            "609cb1",
            0,
            0.26,
        )
    line("101d2c", 17, (368, 662), (368, 193), (364, 141, 308, 165, 292, 172))
    path("0e2337", (288, 158), (259, 199), (327, 199), (302, 158))
    oval(293, 200, 27, 8, "fcffde", 0)
    path("acfffa", (267, 199), (318, 199), (502, 700), (25, 700), b=0, a=0.18)
    brilho(292, 204, 163, "adfff9")
    for j in range(9):
        oval((j * 177 + t * 26) % 1050 - 285, 420 + j * 37, 218, 42, "c8e6ff", 0, 0.067)


def chuva(t):
    for j in range(117):
        y = (j * 177 + t * (390 + j % 5 * 80)) % 1160 - 112
        x = (j * 197 - y * 0.29) % 815 - 125
        line("6896b1", 1, (x, y), (x - 6, y + 21))


def garagem(t):
    for x in (-126, 465):
        box(x, -134, 180, 1210, "162439")
        for j in range(12):
            box(x, 85 * j, 180, 81, "253a54", 3, 2)
    for j in range(7):
        box(-132, -173 + j * 46, 830, 47, "435d79", 3)
    box(13, 348, 70, 126, "93aebf", 8)
    with group(44, 410, 1, 0.32 * smooth((t - 5.7) * 7)):
        box(-26, -15, 124, 30, "678198", 7)
        box(49, -27, 13, 42, white, 5)
        oval(-3, 0, 7, 7, ink, 0)
    for j in range(3):
        box(377 + j * 19, 701 + j * 43, 190, 42, "294057", 9)


def retrato(t):
    box(-220, -100, 1000, 1300, "965942", 0, 0)
    for j in range(21):
        box(j * 44 - 166, -89, 21, 1200, "753d36", 0, 0, 0.36)
    box(-130, 556, 900, 480, "4e3035")
    box(-130, 539, 900, 32, "c08951")
    brilho(60, 329, 322, "ffb445")
    with group(266, 354, 1 + 0.019 * t / 13):
        box(-202, -172, 404, 344, "553034", 8, 6)
        box(-191, -161, 382, 322, "dea951", 5)
        box(-171, -142, 342, 284, "ffe5b6", 2)
        box(-157, -128, 314, 256, "86a498", 0)
        for d in (-1, 1):
            with group(d * 70, 0):
                oval(0, -22, 61, 79, "4a2833")
                box(-64, 32, 128, 94, "a24141" if d < 0 else "505767", 27)
                path(white, (-38, 39), (38, 39), (0, 81))
                oval(0, -20, 52, 59, "e9ac78")
                path(
                    "4a2833",
                    (-52, -14),
                    (-72, -121, 60, -123, 53, -12),
                    (19, -62),
                    (-23, -36),
                )
                for side in (-1, 1):
                    oval(20 * side, -15, 11, 14, white, 2)
                    oval(20 * side, -15, 7, 9, ink, 0)
                line(ink, 3, (-11, 10), (0, 21, 6, 17, 11, 10))
        arte.c.save()
        arte.c.rectangle(-156, -127, 312, 254)
        arte.c.clip()
        x = 650 * smooth((t - 10.06) / 2.36) - 323
        for dx, w in ((0, 56), (83, 15)):
            path(
                white,
                (x + dx, -150),
                (x + dx + w, -150),
                (x + dx + w - 122, 150),
                (x + dx - 122, 150),
                b=0,
                a=0.58,
            )
        arte.c.restore()


def palma(t):
    with group(244 + 3 * sin(t * 3), 429, 1.08, -0.07):
        for j, h in enumerate((116, 151, 131, 97)):
            box(-82 + j * 42, -h - 60, 44, h + 100, "f3d6b6", 21)
        with group(-95, 24, 1, -0.78):
            box(-30, -121, 61, 172, "ebc29c", 30)
        box(-89, -76, 184, 186, "f3d6b6", 49, 0)
        path(
            "f3d6b6",
            (-90, 6),
            (-88, 60),
            (-61, 118),
            (-60, 169),
            (70, 169),
            (73, 107),
            (94, 56),
            (94, -44),
            b=0,
        )
        line(ink, 4, (94, -57), (98, 76, 74, 78, 71, 124))
        line("ad856e", 3, (-63, 59), (-26, 81, 31, 63, 64, 57))
        box(-83, 118, 173, 270, "222235", 14)
        if t >= 10.76:
            label("RAFAEL", 0, -4, 35, "161122", 1, 158)
        if t >= 11.83:
            label("03:00", 0, 41, 36, "161122", 1, 143)


def capa():
    box(98, 434, 344, 105, "0b1527", 19, 0, 0.7)
    box(98, 428, 344, 104, "ebf2f8", 17, 4)
    grad = ca.LinearGradient(0, 430, 0, 528)
    for off, v in [(0, 0.99), (0.47, 0.71), (0.53, 0.55), (1, 0.86)]:
        grad.add_color_stop_rgb(off, v - 0.04, v - 0.02, v)
    arte.c.set_source(grad)
    arte.c.rectangle(107, 437, 326, 86)
    arte.c.fill()
    label("PARTE 2", 270, 501, 59, "ffffff", 8, 290)


def quadro(i, t, dur, caption, cover=False):
    surface = ca.ImageSurface(ca.FORMAT_RGB24, 1080, 1920)
    c = arte.c = ca.Context(surface)
    arte.mono = i == 5 and t >= 10.76
    c.scale(2, 2)
    c.set_line_join(ca.LINE_JOIN_ROUND)
    c.set_line_cap(ca.LINE_CAP_ROUND)
    impacts = {1: [5.76], 3: [5.58, 5.93], 5: [10.76]}.get(i, [])
    shake = sum(6 * exp(-18 * (t - u)) for u in impacts if t >= u)
    p = t / dur
    with group(
        270 + shake * cos(109 * t),
        395 + shake * sin(87 * t),
        1 if i == 2 else 1.02 + 0.065 * p,
    ):
        c.translate(-270, -395)
        if i == 2:
            retrato(t)
        else:
            with group(7 * sin(t * 0.46), 0):
                rua(t)
            chuva(t)
        if i == 1:
            garagem(t)
            if 5.25 < t < 7.58:
                with group(222, 395, 3.3 + 0.2 * p):
                    c.translate(-54, -400)
                    garagem(t)
            elif t > 9.21:
                clara(t, 268, 358, 1.14)
            else:
                clara(t, 391, 357, 0.79)
                rafael(t, 179, 354, 1.13, smooth((t - 7.7) * 3))
        elif i == 3:
            whip = smooth((t - 7.71) * 3)
            with group(-553 * whip, 0):
                for x in (-25, 435, 1010):
                    box(x, -120, 41, 1320, "172034")
                box(-45, 584, 1140, 42, "7b8497")
                box(-45, 624, 1140, 590, "222837")
                box(13, 43, 420, 538, "94cfdf", 0, 0, 0.22)
                clara(
                    t,
                    176,
                    348,
                    1.04,
                    sum(exp(-abs(t - u) * 12) for u in impacts),
                    smooth((t - 6.25) * 3),
                )
                if t > 4.3:
                    for k in range(5):
                        oval(288 + 10 * k, 399 - 8 * sin(k), 5, 17, white, 0, 0.25)
                otavio(t, 814, 364, 1.05, 0, True)
        elif i == 4:
            path("101428", (184, 662), (348, 662), (503, 1030), (305, 1030), b=0)
            brilho(248, 371, 243, "c3fdff")
            otavio(
                t,
                260,
                343,
                1.09 + 0.18 * smooth((t - 8.5) * 2),
                smooth((t - 8.78) * 1.3),
            )
            box(-140, -210, 300 - 136 * smooth(t * 0.8), 1350, "231d30")
        elif i == 5:
            if t < 7.1:
                rafael(t, 251, 356, 1.31, smooth((t - 2.85) * 2), t > 4.25)
            elif t < 13.6:
                palma(t)
            else:
                rafael(t, 250, 379, 1.54, 1)
    if cover:
        capa()
    else:
        hour = ["21:00", "21:43", "22:26", "23:59", "00:00"][i - 1]
        label(hour, 375, 139, 25, white, 6)
        lines = caption.split("|")
        for k, txt in enumerate(lines):
            y = 654 - 42 * (len(lines) - 1 - k)
            label(txt, 247, y + 3, 37, "131329", 10, 373)
            label(txt, 247, y, 37, white if k == 0 else yellow, 7, 373)
    label("@seriesanimadas.br", 159, 139, 16, white, 4)
    return surface
