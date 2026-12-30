from arte import *
import arte


def ease(t):
    v = min(1, max(0, t))
    return v * v * (3 - 2 * v)


def piscar(t, instantes):
    return 1 - 0.96 * max(
        (max(0, 1 - abs(t - p) / 0.092) for p in instantes), default=0
    )


def pernas(cor):
    for d in (-1, 1):
        box(d * 34 - 28, 180, 56, 119, cor, 16)
        box(d * 37 - 35, 270, 70, 32, white, 14)
        box(d * 37 - 35, 293, 70, 11, ink, 4, 0)
        line("8296b2", 3, (d * 37 - 9, 280), (d * 37 + 9, 280))


def olhos(t, olhar, cor, largura, altura, piscadas):
    for d in (-1, 1):
        with group(d * 35, 4):
            oval(11 * d, 30, 15, 6, "f37c62", 0, 0.5)
            with group(0, 0):
                arte.c.scale(1, piscar(t, piscadas))
                oval(0, 0, largura, altura, white, 3)
                x = olhar * 9
                oval(x, 2, 18, altura * 0.77, cor, 3)
                oval(x, 2, 15, altura * 0.62, ink, 0)
                oval(x - 6, -6, 6, 7, white, 0)
                oval(x + 6, 9, 3, 3, white, 0)
            with group(0, -altura - 8 + -2 * abs(olhar), 1, d * 0.29):
                line(ink, 6, (-15, 0), (0, -5, 6, -5, 15, 0))


def rafael(t, x, y, s, recuo=0, voz=False, olhar=None, mao=0):
    coat = "26334c"
    with group(x - 13 * recuo, y, s, 0.026 * recuo):
        pernas("334664")
        with group(0, 1.2 * cos(1.7 * t)):
            box(-79, 58, 158, 187, coat, 38)
            path("ef6c42", (-38, 68), (40, 68), (25, 245), (-32, 245))
            path(
                yellow, (1, 119), (-18, 151), (-3, 149), (-10, 172), (18, 139), (3, 140)
            )
            for d in (-1, 1):
                path(
                    "435575",
                    (d * 35, 65),
                    (d * 77, 82),
                    (d * 53, 109),
                    (d * 66, 114),
                    (d * 30, 189),
                )
                lift = mao if d == 1 else 0
                hx = d * 56 - 36 * lift
                hy = 184 - 99 * lift
                pts = ((62 * d, 105), (104 * d, 157, 93 * d, 197, hx, hy))
                line(ink, 43, *pts)
                line("364969", 34, *pts)
                oval(hx, hy, 18, 18, skin)
                if lift < 0.2:
                    path(
                        coat,
                        (d * 34, 180),
                        (d * 77, 202),
                        (d * 76, 227),
                        (d * 35, 227),
                        b=0,
                    )
                    line("8498ad", 5, (d * 34, 180), (d * 77, 202))
                else:
                    line("ce7651", 2, (hx - 7, hy - 4), (hx + 8, hy - 4))
            with group(0, -4 * recuo, 1, -0.024 + 0.068 * recuo):
                hair = "40273a"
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
                line("84536a", 6, (-55, -73), (-42, -88, -24, -83, -17, -87))
                olhos(
                    t,
                    0.6 - recuo if olhar is None else olhar,
                    "754036",
                    28,
                    31,
                    (1.84, 4.71, 8.51, 14.33),
                )
                h = 8 + 3 * recuo + (9 * exp(-8 * abs(t - 4.43)) if voz else 0)
                oval(0, 49, 13, h, "64223a", 3)
                oval(0, 50 + h * 0.45, 7, h * 0.37, "fc8090", 0)
                path("aae6ff", (67, 19), (47, 53, 84, 53, 67, 19), b=2)


def clara(t, x, y, s, tap=0, aponta=0, encosta=0):
    with group(x, y, s):
        pernas("575576")
        oval(-10, -18, 105, 130, "653648")
        with group(0, 1.7 * exp(-((t - 2.1) ** 2) * 3)):
            box(-72, 54, 143, 189, "e3dcea", 36)
            oval(-6, 70, 81, 44, "b8c2dd")
            for d in (-1, 1):
                line(white, 5, (d * 22, 101), (d * 19, 137))
            line(ink, 41, (-58, 109), (-82, 178), (-28, 150))
            line("e3dcea", 33, (-58, 109), (-82, 178), (-28, 150))
            oval(-23, 146, 20, 16, "ffd3ad")
        with group(-7, 0, 1, -0.04 - 0.105 * ease((t - 1.8) * 1.4) + 0.12 * aponta):
            oval(0, -7, 88, 86, "ffd1a9")
            path(
                "793e50",
                (-85, 20),
                (-131, -141, 72, -158, 97, -42),
                (91, 54),
                (56, -46),
                (47, -72),
                (17, -25, -33, -28, -65, -23),
            )
            line("af6470", 6, (-61, -53), (-40, -74, 1, -56, 28, -88))
            for j in range(2):
                line("ffcf73", 5, (58 + j * 8, -56), (76 + j * 8, -63))
            olhos(
                t,
                -0.47 + 1.24 * ease((t - 2.5) * 4),
                "33888a",
                27,
                30,
                (0.96, 3.23, 6.1, 10.07),
            )
            oval(4, 48, 10, 5 + 6 * exp(-4 * (t - 1.4) ** 2), "9e4958", 3)
        hx = 68 + 55 * encosta + 10 * tap + 30 * aponta
        hy = 158 - 109 * encosta - 5 * tap - 18 * aponta
        arm = ((56, 101), (94, 195, 110, 145, hx, hy))
        line(ink, 46, *arm)
        line("e3dcea", 38, *arm)
        with group(hx, hy, 1, -0.6 * (1 - encosta) + 1.5 * aponta):
            for j in range(4):
                length = (
                    34
                    + sin(j) * 8
                    + -14 * (1 - encosta)
                    + aponta * (17 if j == 2 else -24)
                )
                box(-21 + 10 * j, -length, 11, length + 12, "ffd1a9", 5, 2)
            oval(-1, 4, 21, 19, "ffd1a9", 2)
            oval(-19, 5, 8, 14, "ffd1a9", 2)


def otavio(t, x, y, s, gesto=0, escuro=False):
    with group(x, y, s):
        coat = "414a5b"
        for d in (-1, 1):
            box(53 * d - 33, 318, 66, 98, "202337", 8)
            box(60 * d - 44, 393, 88, 34, "302933", 14)
        path(coat, (-137, 364), (-110, 89), (-83, 51, 75, 44, 106, 91), (148, 364))
        path("252c40", (-58, 55), (70, 55), (6, 188))
        for d in (-1, 1):
            path(
                "778094",
                (d * 38, 53),
                (d * 110, 48),
                (d * 74, 100),
                (d * 93, 104),
                (d * 4, 207),
            )
            for j in range(3):
                oval(d * 23, 217 + j * 45, 6, 6, "b7986c", 2)
        with group(-5 + 5 * ease((t - 4) / 2), 0, 1, -0.09 + 0.09 * ease((t - 4) / 2)):
            oval(0, -3, 78, 92, "bd7d61")
            path(
                "37313d",
                (-75, 1),
                (-115, -137, 96, -120, 79, -1),
                (56, -47),
                (0, -62),
                (-60, -41),
            )
            for d in (-1, 1):
                line(ink, 9, (d * 10, -12), (d * 54, -22))
                with group(d * 32, 3):
                    arte.c.scale(1, piscar(t, (3.75, 7.4)))
                    oval(0, 0, 20, 10, white, 3)
                    oval(-2 * d - 5 + 5 * ease((t - 4) * 3), 1, 7, 9, ink, 0)
                    oval(-2 * d - 7 + 5 * ease((t - 4) * 3), -2, 2, 2, white, 0)
            path("a86954", (0, 5), (-9, 28), (8, 28), b=2)
            line(ink, 4, (-14, 47), (13, 47))
            for j in range(19):
                xx = 59 * cos(0.16 * j + 0.1)
                yy = 35 + 35 * sin(0.16 * j + 0.1)
                line("67434a", 2, (xx, yy), (xx - 2, yy + 5))
            if escuro:
                oval(0, 0, 80, 94, ink, 0, 0.93)
        line(ink, 54, (-87, 102), (-113, 245))
        line("4f596e", 44, (-87, 102), (-113, 245))
        oval(-113, 248, 22, 25, "bd7d61")
        # O punho sobe em arco até o centro do rosto.
        x = 107 - 105 * gesto
        y = 246 - 154 * gesto
        pts = ((88, 101), (126, 196, 108, 246 - 99 * gesto, x, y))
        line(ink, 56, *pts)
        line("566075", 46, *pts)
        oval(x, y, 22, 22, "bd7d61")
        if gesto > 0.12:
            line(ink, 19, (x - 2, y - 4), (x - 2, y - 49 * gesto))
            line("bd7d61", 12, (x - 2, y - 4), (x - 2, y - 49 * gesto))
