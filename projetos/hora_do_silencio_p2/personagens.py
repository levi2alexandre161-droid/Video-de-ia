from arte import *
import arte


def olhos(t, olhar, cor, largura, altura, ritmo):
    for d in (-1, 1):
        with group(d * 35, 4):
            oval(11 * d, 30, 15, 6, "f37c62", 0, 0.5)
            with group(0, 0):
                arte.c.scale(1, 1 - 0.96 * max(0, cos(t * ritmo)) ** 130)
                oval(0, 0, largura, altura, white, 3)
                x = olhar * 9 + 2 * sin(t * 2)
                oval(x, 1, 16, altura * 0.77, cor, 3)
                oval(x, 2, 12, altura * 0.62, ink, 0)
                oval(x - 6, -6, 6, 7, white, 0)
                oval(x + 6, 9, 3, 3, white, 0)
            with group(0, -altura - 8 + 2 * sin(3 * t), 1, d * 0.29):
                line(ink, 6, (-15, 0), (0, -5, 6, -5, 15, 0))


def rafael(t, x, y, s, recuo=0, voz=False):
    coat = "26334c"
    with group(x - 13 * recuo, y, s, 0.04 + recuo * 0.055):
        box(-63, 190, 126, 187, "233045", 20)
        with group(0, 3 * cos(3 * t)):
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
                pts = ((d * 70, 100), (d * 113, 211, d * 91, 196, d * 55, 211))
                line(ink, 40, *pts)
                line(coat, 32, *pts)
                line("5b7493", 6, (d * 43, 195), (d * 68, 224))
            with group(0, 0, 1, -0.06 + 0.047 * sin(2 * t)):
                for d in (-1, 1):
                    oval(85 * d, 9, 17, 20, skin)
                oval(0, -9, 90, 88, skin, 5)
                oval(-4, -16, 83, 82, "ffca90", 0)
                path(
                    "422a40",
                    (-83, 9),
                    (-105, -32),
                    (-91, -30),
                    (-97, -88),
                    (-65, -76),
                    (-76, -108),
                    (-22, -98),
                    (-36, -123),
                    (12, -108),
                    (41, -126),
                    (33, -105),
                    (86, -100, 105, -36, 85, 7),
                    (68, -43),
                    (47, -32),
                    (53, -58),
                    (20, -36),
                    (-31, -29),
                    (-17, -52),
                    (-60, -35),
                )
                line("896177", 6, (-56, -77), (-43, -84, -21, -80, -6, -88))
                olhos(t, 0.6 - recuo, "804635", 27, 30, 2.65)
                oval(
                    0,
                    48,
                    12,
                    6 + (9 * abs(sin(t * 10)) if voz else sin(t * 3)),
                    "7d3341",
                    3,
                )
                path("aae6ff", (67, 19), (47, 53, 84, 53, 67, 19), b=2)


def clara(t, x, y, s, tap=0, aponta=0):
    with group(x, y, s):
        box(-64, 165, 122, 220, "555470", 19)
        oval(-10, -18, 105, 130, "653648")
        with group(0, 4 * sin(t * 5)):
            box(-72, 54, 143, 189, "e3dcea", 36)
            oval(-6, 70, 81, 44, "b8c2dd")
            for d in (-1, 1):
                line(white, 5, (d * 22, 101), (d * 19, 137))
            line(ink, 41, (-58, 109), (-82, 178), (-28, 150))
            line("e3dcea", 33, (-58, 109), (-82, 178), (-28, 150))
            oval(-23, 146, 20, 16, "ffd3ad")
        with group(-7, 0, 1, -0.13 + 0.08 * sin(t * 2)):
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
            olhos(t, 0.68, "33888a", 26, 28, 3.51)
            oval(4, 48, 10, 5 + 2 * sin(t * 5), "9e4958", 3)
        hx = 102 + 32 * tap + 49 * aponta
        hy = 90 - 64 * tap - 54 * aponta + 4 * sin(4 * t)
        arm = ((56, 101), (94, 195, 110, 145, hx, hy))
        line(ink, 46, *arm)
        line("e3dcea", 38, *arm)
        with group(hx, hy, 1, 0.13 * sin(3 * t) + 1.5 * aponta):
            for j in range(4):
                length = (
                    34
                    + sin(j) * 8
                    + sin(t * 7 + j) * 4
                    + aponta * (17 if j == 2 else -24)
                )
                box(-21 + 10 * j, -length, 11, length + 12, "ffd1a9", 5, 2)
            oval(-1, 4, 21, 19, "ffd1a9", 2)
            oval(-19, 5, 8, 14, "ffd1a9", 2)


def otavio(t, x, y, s, gesto=0, escuro=False):
    with group(x, y, s):
        coat = "414a5b"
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
        with group(3 * sin(t), 0, 1, 0.074 * sin(t * 0.8)):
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
                oval(d * 32, 3, 20, 10, white, 3)
                oval(d * 30 - 3, 4, 7, 9, ink, 0)
            path("a86954", (0, 5), (-9, 28), (8, 28), b=2)
            line(ink, 4, (-14, 47), (13, 47))
            for j in range(19):
                xx = 59 * cos(0.16 * j + 0.1)
                yy = 35 + 35 * sin(0.16 * j + 0.1)
                line("67434a", 2, (xx, yy), (xx - 2, yy + 5))
            if escuro:
                oval(0, 0, 80, 94, ink, 0, 0.93)
        with group(88, 119, 1, gesto * 2.32):
            box(-28, -24, 56, 157, coat, 24)
            oval(0, 132, 23, 26, "bd7d61")
            if gesto > 0.1:
                line(ink, 20, (2, 133), (-26, 154))
                line("bd7d61", 13, (2, 133), (-26, 154))
