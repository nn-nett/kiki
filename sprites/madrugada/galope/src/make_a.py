"""Variação A (suave): parte das chaves da B e muda só o tronco: comprimento 22-24 (parada 23) e arco 1 px menor.
Comprimir/esticar = tirar ou repetir uma coluna só de pelo preto; a parte de trás (garupa, toquinho, traseiras) anda 1 px."""
from edit import *
K = "../keys/"

def shift_rear(g, n, cut_body, cut_legs, y_legs):
    """n=+1: traseira anda 1 pra direita (tronco 1 col mais curto, some a coluna cut). n=-1: anda 1 pra esquerda
    (tronco 1 mais longo, repete a coluna cut). Linhas < y_legs usam cut_body; as outras cut_legs."""
    for y in range(H):
        cut = cut_body if y < y_legs else cut_legs
        row = g[y]
        if n > 0:
            new = ["."] + row[:cut] + row[cut + 1:]
        else:
            new = row[1:cut + 1] + [row[cut]] + row[cut + 1:]
        g[y] = new[:W]

def show(g, h, r0=10, r1=32):
    print(txt(with_head(g, h), r0, r1))

plan = {0: (+1, 17, 17, 99), 1: (-1, 19, 19, 99), 2: (-1, 17, 20, 24), 5: (+1, 16, 16, 99)}
for f in range(6):
    g, h = load(K + f"b_f{f}.txt")
    if f in plan:
        n, cb, cl, yl = plan[f]
        shift_rear(g, n, cb, cl, yl)
    save(K + f"a_f{f}.txt", g, h)

# arco 1 px menor
g, h = load(K + "a_f2.txt")
put(g, [(13, 12, "________")])
save(K + "a_f2.txt", g, h)
g, h = load(K + "a_f1.txt")
put(g, [(14, 11, "_______")])
save(K + "a_f1.txt", g, h)
