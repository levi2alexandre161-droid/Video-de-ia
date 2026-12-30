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
    for x, d in [(20, 1), (525, -1)]:
        path(
            "102238",
            (x - 34, 638),
            (x - 9, 400),
            (x - 45, 223),
            (x + 8, 313),
            (x + d * 110, 224),
            (x + 19, 369),
            (x + 31, 645),
        )
        for j in range(14):
            u = x + d * (55 + 82 * cos(j * 2.4))
            v = 170 + 83 * sin(j * 2.4) + j * 4
            oval(u, v, 62, 48, "16354a" if j < 9 else "20495a", 2)
            for k in range(3):
                oval(u + 18 * k - 20, v - 25 - 7 * sin(k + j), 10, 4, "387080", 0)
    for j in range(12):
        a = (t * 0.8 + j * 0.37) % 1
        oval(
            (j * 173) % 530,
            668 + j * 25,
            4 + 42 * a,
            1 + 7 * a,
            None,
            2,
            0.55 * (1 - a),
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
    for j in range(7):
        box(-110, 788 + 45 * j, 850, 43, "733f36", 2, 2)
    box(19, 583, 507, 200, "753744", 52)
    for j in range(3):
        box(43 + 151 * j, 602, 148, 116, "bc5650", 28)
        oval(116 + j * 151, 656, 6, 6, "763340", 2)
    box(12, 705, 517, 74, "d57859", 23)
    with group(438, 699, 1, 0.23):
        box(-46, -42, 92, 84, "ffbb54", 14)
        path("ffd788", (-30, 0), (0, -31), (31, 0), (0, 31), b=2)
    line("3b2632", 10, (45, 432), (45, 807))
    path("ffd379", (-9, 369), (81, 369), (115, 471), (-35, 471))
    brilho(44, 454, 124, "ffdb74")
    with group(266, 354, 1 + 0.019 * t / 13):
        box(-202, -172, 404, 344, "553034", 8, 6)
        box(-191, -161, 382, 322, "dea951", 5)
        box(-171, -142, 342, 284, "ffe5b6", 2)
        box(-157, -128, 314, 256, "86a498", 0)
        arte.c.save()
        arte.c.rectangle(-156, -127, 312, 254)
        arte.c.clip()
        oval(12, -68, 100, 98, "ffd68b", 0)
        for x in range(-180, 220, 50):
            oval(x, 86, 60, 52, "396565", 0)
        for d in (-1, 1):
            with group(70 * d, -21, 0.79):
                if d < 0:
                    oval(0, -6, 95, 107, "a24c36")
                    box(-84, 56, 168, 167, "79d794", 38)
                    path(white, (-45, 73), (42, 73), (0, 118))
                    oval(0, 0, 87, 83, skin, 5)
                    path(
                        "a24c36",
                        (-87, 0),
                        (-103, -124, 90, -135, 88, -1),
                        (48, -55),
                        (16, -31),
                        (-36, -43),
                    )
                else:
                    # Pai de Rafael, com cabelo curto, barba e camisa de gola.
                    hair = "422b32"
                    box(-86, 56, 174, 167, "40628c", 30)
                    path(white, (-50, 67), (50, 67), (0, 148))
                    path(
                        "9c3941",
                        (-15, 89),
                        (15, 89),
                        (8, 107),
                        (17, 148),
                        (-17, 148),
                        (-8, 107),
                        b=2,
                    )
                    for k in (-1, 1):
                        oval(83 * k, 9, 12, 18, skin, 3)
                        path("7397bd", (k * 56, 68), (k * 19, 117), (0, 83), b=3)
                    box(-83, -82, 166, 169, skin, 61, 5)
                    path(
                        hair,
                        (-82, 0),
                        (-90, -49),
                        (-74, -69),
                        (-91, -76),
                        (-55, -83),
                        (-66, -97),
                        (-27, -94),
                        (38, -119, 92, -85, 85, -36),
                        (81, 4),
                        (65, -43),
                        (40, -61),
                        (12, -42, -34, -51, -61, -41),
                    )
                    path(
                        hair,
                        (-82, -10),
                        (-67, 22),
                        (-44, 39),
                        (-18, 34),
                        (0, 37),
                        (18, 34),
                        (44, 39),
                        (67, 22),
                        (82, -10),
                        (82, 34),
                        (78, 78, 49, 93, 0, 93),
                        (-49, 93, -78, 78, -82, 34),
                    )
                    oval(0, 51, 27, 13, skin, 0)
                    path(
                        hair,
                        (-32, 44),
                        (-18, 30, -7, 30, 0, 36),
                        (7, 30, 18, 30, 32, 44),
                        (14, 45),
                        (0, 41),
                        (-14, 45),
                        b=0,
                    )
                for k in (-1, 1):
                    oval(34 * k, 4, 26, 29, white, 3)
                    oval(32 * k, 6, 16, 21, "754036", 3)
                    oval(32 * k, 6, 12, 16, ink, 0)
                    oval(32 * k - 4, 1, 5, 6, white, 0)
                    line(ink, 5, (k * 17, -32), (k * 30, -39, k * 43, -40, k * 51, -34))
                if d == 1:
                    line(ink, 4, (-8, 1), (8, 1))
                    for k in (-1, 1):
                        box(k * 34 - 27, -23, 54, 52, None, 14, 4)
                line(ink, 4, (-17, 44), (-10, 59, 10, 59, 17, 44))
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
    with group(244, 429 + 100 * (1 - smooth((t - 7.1) * 2)), 1.08, -0.07):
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
        box(-83, 118, 173, 490, "222235", 14)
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
            box(-100, -100, 800, 1300, "844535", 0, 0)
            if t < 4.65:
                with group(302, 83, 0.66):
                    c.translate(-270, 0)
                    retrato(t)
                box(-90, 709, 800, 470, "60353a", 0, 0)
                oval(130, 765, 113, 18, "382331", 0)
                rafael(t, 121 + 16 * smooth(t), 423, 1.13, 0, False, 0.97)
            else:
                retrato(t)
        else:
            with group(-15 * p, 0):
                rua(t)
            chuva(t)
        if i == 1:
            garagem(t)
            box(-129, 609, 868, 546, "26384e", 0, 0)
            for j in range(6):
                line("1b2a40", 3, (-40, 646 + 79 * j), (623, 646 + 79 * j))
                line("1b2a40", 3, (90 * j, 610), (180 * j - 225, 1020))
            for j in range(3):
                x = 24 + j * 48
                y = 771 - j * 59
                box(x - 80, y, 149, 106, "916147", 4)
                box(x - 19, y, 29, 106, "d4a879", 0, 2)
                line(ink, 3, (x - 80, y + 24), (x + 69, y + 24))
            if 5.25 < t < 7.58:
                with group(211, 395, 3.3 + 0.2 * p):
                    c.translate(-54, -400)
                    garagem(t)
            elif t > 9.21:
                oval(268, 755, 128, 17, "142037", 0)
                clara(t, 268, 370, 1.27)
            else:
                oval(386, 625, 98, 13, "142037", 0)
                oval(169, 730, 119, 18, "142037", 0)
                clara(t, 386, 345, 0.92)
                rafael(t, 169, 367, 1.20, smooth((t - 7.7) * 3))
        elif i == 3:
            whip = smooth((t - 7.71) * 3)
            with group(-553 * whip, 0):
                for x in (-25, 435, 1010):
                    box(x, -120, 41, 1320, "172034")
                box(-45, 584, 1140, 42, "7b8497")
                box(-45, 624, 1140, 590, "222837")
                box(13, 43, 420, 538, "94cfdf", 0, 0, 0.22)
                for j in range(48):
                    x = 26 + j * 137 % 389
                    y = 100 + (j * 103 + t * (4 + j % 6)) % 462
                    oval(x, y, 2, 5, white, 0, 0.39)
                for j in range(5):
                    box(
                        -58 + j * 23,
                        0,
                        31,
                        707 - j * 26,
                        "603950" if j % 2 else "964758",
                        12,
                    )
                for j in range(6):
                    box(97 + j * 69, 722, 65, 219, "42526c", 22)
                if t > 3.5:
                    oval(318, 390, 81, 108, "deffff", 0, 0.18 * smooth(t - 3.5))
                oval(184, 669, 97, 15, "14192a", 0)
                clara(
                    t,
                    184,
                    353,
                    1.04,
                    sum(exp(-abs(t - u) * 12) for u in impacts),
                    smooth((t - 6.25) * 3),
                    smooth((t - 3.58) * 1.35),
                )
                for u in impacts:
                    if u < t < u + 0.32:
                        k = (t - u) / 0.32
                        oval(319, 369, 14 + 48 * k, 20 + 49 * k, None, 3, 1 - k)
                otavio(t, 814, 364, 0.91, 0, True)
        elif i == 4:
            path("101428", (184, 662), (348, 662), (503, 1030), (305, 1030), b=0)
            brilho(248, 371, 243, "c3fdff")
            otavio(
                t,
                260,
                343,
                1.48 if t > 8.5 else 1.05,
                smooth((t - 8.78) * 1.3),
            )
            box(-140, -210, 300 - 136 * smooth(t * 0.8), 1350, "231d30")
        elif i == 5:
            for x in (-103, 430):
                box(x, -100, 198, 1200, "493445")
                box(x + 14, -100, 168, 1200, "71444a")
                for j in range(3):
                    box(x + 33, 85 + j * 317, 129, 280, "5b3741", 4)
            box(-90, 709, 780, 430, "392a39")
            for j in range(6):
                line("573745", 3, (-45, 739 + j * 49), (630, 739 + j * 49))
            oval(243, 754 if t < 7.1 else 832, 128, 20, "1c1826", 0)
            if t < 1.64:
                oval(255, 378, 171, 171, "593e43", 7)
                oval(255, 378, 149, 149, "ffedbc", 6)
                for k in range(12):
                    with group(255, 378, 1, k * pi / 6):
                        line(ink, 7, (0, -115), (0, -132))
                line(ink, 13, (255, 378), (255, 292))
                line(ink, 6, (255, 378), (255 - 14 * (1 - smooth((t - 0.64) * 6)), 265))
                oval(255, 378, 11, 11, red)
            elif t < 7.1:
                rafael(
                    t,
                    251,
                    356,
                    1.31,
                    smooth((t - 2.85) * 2),
                    t > 4.25,
                    mao=smooth((t - 1.8) * 1.6),
                )
            elif t < 13.6:
                palma(t)
            else:
                rafael(t, 250, 389, 1.47, 1, olhar=-0.9 + 1.1 * smooth((t - 14) * 3))
    shade = ca.RadialGradient(262, 405, 230, 262, 405, 602)
    shade.add_color_stop_rgba(0, 0, 0, 0, 0)
    shade.add_color_stop_rgba(1, 0, 0, 0, 0.46)
    c.set_source(shade)
    c.paint()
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
