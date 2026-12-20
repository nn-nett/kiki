"""Variação B (amplitude maior: tronco 21 a 25 col.). Cada frame: tronco, cabeça, toquinho e pernas."""
TAILS = {
    # relativo a (garupa x0, linha das costas na garupa)
    "up":   (0, -3, ["XK", "XK", "KK"]),
    "diag": (-3, -2, ["KK..", "XKKK", ".XX."]),
    "back": (-3, -1, ["KKK.", "XXKK"]),
    "down": (-2, 0, ["KK.", "XKK", ".XX"]),
}
# L, dyR, dyM, dyC, C (coluna da frente do peito), queda da cabeça (px abaixo da parada), cabeça +x, toquinho
F = {}
F[5] = dict(name="esticada", L=25, dy=(0, 0, -1), C=31, hd=2, hx=1, tail="diag",
    far=[(24, 24, "XKKX"), (24, 25, "XTTX"), (25, 26, "XTTX"), (25, 27, "XTTX"), (26, 28, "XTTX"), (26, 29, "XXXX"),
         (10, 25, "XKKX"), (9, 26, "XTTX"), (8, 27, "XTTX"), (7, 28, "XTTX"), (6, 29, "XXXX")],
    near=[(25, 22, "tt"), (24, 23, "XttX"), (25, 24, "XttX"), (26, 25, "XttX"), (27, 26, "XttX"), (28, 27, "XttX"),
          (29, 28, "XttX"), (30, 29, "XXXX"),
          (12, 20, "t"), (11, 21, "t"), (10, 22, "tX"), (8, 23, "XttX"), (7, 24, "XttX"), (6, 25, "XttX"),
          (5, 26, "XttX"), (4, 27, "XttX"), (3, 28, "XttX"), (2, 29, "XXXX")])
F[2] = dict(name="recolhida", L=21, dy=(2, -2, 0), C=29, hd=4, hx=1, tail="down", peak=0.35,
    far=[(25, 24, "XKKX"), (25, 25, "XTTX"), (24, 26, "XTTX"), (24, 27, "XXXX"),
         (12, 25, "XKKX"), (13, 26, "XTTX"), (13, 27, "XTTX"), (14, 28, "XXXX")],
    near=[(23, 23, "tt"), (23, 24, "XttX"), (23, 25, "XttX"), (22, 26, "XttX"), (21, 27, "XttX"), (21, 28, "XXX"),
          (12, 21, "t"), (13, 22, "t"), (13, 23, "XttX"), (14, 24, "XttX"), (15, 25, "XttX"),
          (16, 26, "XttX"), (16, 27, "XttX"), (16, 28, "XXXX")])

# frames do meio
F[0] = dict(name="pousa_frente_longe", L=24, dy=(-1, 0, 1), C=30, hd=3, hx=1, tail="diag",
    far=[(24, 24, "XKKX"), (24, 25, "XTTX"), (25, 26, "XTTX"), (25, 27, "XTTX"), (26, 28, "XTTX"), (26, 29, "XTTX"),
         (27, 30, "XTTX"), (27, 31, "XXXX"),
         (10, 23, "XKKX"), (10, 24, "XTTX"), (10, 25, "XTTX"), (9, 26, "XTTX"), (9, 27, "XTTX"), (8, 28, "XXXX")],
    near=[(26, 22, "tt"), (26, 23, "XttX"), (27, 24, "XttX"), (28, 25, "XttX"), (29, 26, "XttX"), (30, 27, "XttX"),
          (31, 28, "XXXX"),
          (11, 19, "t"), (10, 20, "t"), (9, 21, "tX"), (7, 22, "XttX"), (6, 23, "XttX"), (5, 24, "XttX"),
          (4, 25, "XttX"), (3, 26, "XXXX")])
F[1] = dict(name="pousa_frente_perto", L=22, dy=(0, -1, 1), C=29, hd=4, hx=1, tail="diag",
    far=[(23, 23, "XKKX"), (23, 24, "XTTX"), (23, 25, "XTTX"), (24, 26, "XTTX"), (24, 27, "XTTX"), (24, 28, "XTTX"),
         (25, 29, "XTTX"), (25, 30, "XTTX"), (25, 31, "XXXX"),
         (9, 23, "XKKX"), (9, 24, "XTTX"), (10, 25, "XTTX"), (10, 26, "XTTX"), (10, 27, "XXXX")],
    near=[(25, 22, "tt"), (25, 23, "XttX"), (25, 24, "XttX"), (26, 25, "XttX"), (26, 26, "XttX"), (27, 27, "XttX"),
          (27, 28, "XttX"), (28, 29, "XttX"), (28, 30, "XttX"), (28, 31, "XXXX"),
          (11, 20, "t"), (11, 21, "t"), (10, 22, "XttX"), (11, 23, "XttX"), (11, 24, "XttX"), (12, 25, "XttX"),
          (12, 26, "XttX"), (12, 27, "XXXX")])
F[3] = dict(name="pousa_tras_longe", L=22, dy=(1, -1, -1), C=30, hd=3, hx=1, tail="back",
    far=[(26, 22, "XKKX"), (26, 23, "XTTX"), (27, 24, "XTTX"), (27, 25, "XTTX"), (28, 26, "XXXX"),
         (12, 23, "XKKX"), (12, 24, "XTTX"), (12, 25, "XTTX"), (13, 26, "XTTX"), (13, 27, "XTTX"), (13, 28, "XTTX"),
         (13, 29, "XTTX"), (13, 30, "XTTX"), (13, 31, "XXXX")],
    near=[(26, 21, "tt"), (25, 22, "XttX"), (26, 23, "XttX"), (27, 24, "XttX"), (28, 25, "XttX"), (28, 26, "XttX"),
          (29, 27, "XXX"),
          (13, 20, "t"), (14, 21, "t"), (14, 22, "XttX"), (15, 23, "XttX"), (15, 24, "XttX"), (16, 25, "XttX"),
          (16, 26, "XttX"), (17, 27, "XttX"), (17, 28, "XttX"), (18, 29, "XXXX")])
F[4] = dict(name="pousa_tras_perto", L=24, dy=(1, 0, -2), C=31, hd=2, hx=1, tail="diag",
    far=[(25, 22, "XKKX"), (25, 23, "XTTX"), (26, 24, "XTTX"), (27, 25, "XTTX"), (28, 26, "XTTX"), (29, 27, "XXXX"),
         (12, 23, "XKKX"), (12, 24, "XTTX"), (12, 25, "XTTX"), (12, 26, "XTTX"), (11, 27, "XTTX"), (11, 28, "XTTX"),
         (11, 29, "XTTX"), (11, 30, "XTTX"), (11, 31, "XXXX")],
    near=[(26, 20, "tt"), (25, 21, "XttX"), (26, 22, "XttX"), (27, 23, "XttX"), (28, 24, "XttX"), (29, 25, "XttX"),
          (30, 26, "XttX"), (31, 27, "XXXX"),
          (13, 20, "t"), (13, 21, "t"), (13, 22, "XttX"), (14, 23, "XttX"), (14, 24, "XttX"), (14, 25, "XttX"),
          (15, 26, "XttX"), (15, 27, "XttX"), (15, 28, "XttX"), (15, 29, "XttX"), (15, 30, "XttX"), (15, 31, "XXXX")])
