from edit import *
K = "../keys/"
def legs(g, far, near):
    for y, x, s in far:
        put(g, [(y, x, s)])
    for y, x, s in near:
        put(g, [(y, x, s)])

# f0: fecha o buraco entre as patas da frente
g, h = load(K + "b_f0.txt")
put(g, [(27, 29, "X"), (28, 30, "X"), (24, 11, "KK")])  # + 1ª linha da traseira de longe em K
save(K + "b_f0.txt", g, h)

# f3: traseira de longe pousa inclinada pra frente; a de perto vem por cima, no ar
g, h = load(K + "b_f3.txt")
clear(g, 9, 22, 24, 31)
put(g, [(24, 10, "KKK"), (25, 11, "XX")])
legs(g,
     far=[(24, 13, "XKKX"), (25, 13, "XTTX"), (26, 14, "XTTX"), (27, 14, "XTTX"), (28, 15, "XTTX"), (29, 15, "XTTX"),
          (30, 16, "XTTX"), (31, 16, "XXXX")],
     near=[(24, 16, "XttX"), (25, 17, "XttX"), (26, 18, "XttX"), (27, 18, "XttX"), (28, 19, "XXXX")])
save(K + "b_f3.txt", g, h)

# f4: traseira de longe na ponta (recuou 2), a de perto pousa na frente dela
g, h = load(K + "b_f4.txt")
clear(g, 9, 21, 25, 31)
put(g, [(25, 10, "XXX")])
legs(g,
     far=[(25, 12, "XKKX"), (26, 12, "XTTX"), (27, 13, "XTTX"), (28, 13, "XTTX"), (29, 13, "XTTX"), (30, 14, "XTTX"),
          (31, 14, "XXXX")],
     near=[(25, 15, "XttX"), (26, 15, "XttX"), (27, 16, "XttX"), (28, 16, "XttX"), (29, 17, "XttX"), (30, 17, "XttX"),
           (31, 17, "XXXX")])
save(K + "b_f4.txt", g, h)

# f1: traseiras passando por baixo do quadril (a de perto um pouco à frente)
g, h = load(K + "b_f1.txt")
clear(g, 8, 17, 22, 31)
put(g, [(22, 8, "KKKtKKKKKK"), (23, 9, "KKKtKKXXXX"), (24, 9, "XXK"), (25, 10, "X")])
legs(g,
     far=[(25, 9, "XKKX"), (26, 9, "XTTX"), (27, 10, "XTTX"), (28, 10, "XXXX")],
     near=[(23, 11, "XttX"), (24, 11, "XttX"), (25, 12, "XttX"), (26, 12, "XttX"), (27, 13, "XttX"), (28, 13, "XXXX")])
put(g, [(22, 10, "XttX")])
save(K + "b_f1.txt", g, h)
