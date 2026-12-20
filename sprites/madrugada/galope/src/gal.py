"""Gerador do galope m20 (madrugada 20/12). Desenha o corpo (sem cabeça) por frame, a partir do tronco da
pose parada (mesmas colunas, mesma marcação do peito, mesmo bumbum e toquinho), com pernas desenhadas à mão
como carimbos de texto. A cabeça é a head_run aprovada, sem mudar nenhum pixel."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "sprites" / "tools"))

W, H = 40, 32

# tronco da pose parada, limpo das pernas (colunas 0-25, linhas 15-24); costas na 15, barriga X na 24
TORSO = """\
...XKKKKKKKKKKKKKKKKKKKttX
....KKKKKKKKKKKKKKKKKKXKKK
...KKKKKKKKKKKKKKKKKKKWKKK
...KKKKKKKKKKKKKKKKKtDWttK
...KKKKKKKKKKKKKKKKKttWWtX
...KKKKKKKKKKKKKKKKKtWWtX.
...KKKKKKKKKKKKKKKKKKKtXX.
...KKKKKKKKKKKKKKKKKKKKX..
....KKKKKKKKKKKKKKKKKXX...
.....XXXXXXXXXXXXXXXX.....""".splitlines()
TOP = 15
HEAD_RUN = [l for l in (ROOT / "sprites/parts/32/head_run.txt").read_text().splitlines() if not l.startswith("#")]
HEAD_ANCHOR = (9, 12)

def load_head():
    return HEAD_RUN

def blank():
    return [["."] * W for _ in range(H)]

def paste(g, stamp, x, y, skip="."):
    for j, row in enumerate(stamp):
        for i, ch in enumerate(row):
            if ch in skip:
                continue
            if ch == "_":   # apaga
                ch = "."
            X, Y = x + i, y + j
            if 0 <= X < W and 0 <= Y < H:
                g[Y][X] = ch

def stamp(s):
    return [l for l in s.strip("\n").splitlines()]

def torso_cols(length):
    """colunas do molde pra um tronco de `length` colunas (parada = 23: col 3..25). Muda o meio (8-15)."""
    rump = list(range(3, 6))
    mid = list(range(6, 19))
    front = list(range(19, 26))
    n = length - 23
    if n < 0:
        drop = [12, 14, 10, 16][: -n]
        mid = [c for c in mid if c not in drop]
    elif n > 0:
        extra = [12, 14, 10, 16][:n]
        new = []
        for c in mid:
            new.append(c)
            if c in extra:
                new.append(c)
        mid = new
    return rump + mid + front

def build_torso(g, x0, length, dyR, dyM, dyC, peak=0.45):
    """x0 = coluna do quadro onde fica a col 3 do molde (garupa). dy = descida (px) da garupa, do meio e do peito
    em relação à pose parada (negativo = sobe). Garupa (5 col) e peito (10 col) vão inteiros; o meio interpola."""
    cols = torso_cols(length)
    n = len(cols)
    ys = []
    for k, c in enumerate(cols):
        if k < 3:
            dy = dyR
        elif k >= n - 7:
            dy = dyC
        else:
            import math
            f = (k - 2) / (n - 7 - 2)
            fw = f ** (math.log(0.5) / math.log(peak))
            base = dyR + (dyC - dyR) * f
            bump = (dyM - (dyR + dyC) / 2) * math.sin(math.pi * fw)
            dy = math.floor(base + bump + 0.5)
        ys.append(dy)
    for k, c in enumerate(cols):
        X = x0 + k
        for j, row in enumerate(TORSO):
            ch = row[c]
            if ch == ".":
                continue
            Y = TOP + j + ys[k]
            if 0 <= X < W and 0 <= Y < H:
                g[Y][X] = ch
    return cols, ys

def fix_back(g):
    """o alto das costas vira K (o molde tem X na col da garupa) e degrau da barriga vira X embaixo"""
    pass

def render(g):
    return ["".join(r) for r in g]

def show_txt(g, r0=0, r1=H):
    print("    " + "".join(str(c % 10) for c in range(W)))
    for y in range(r0, r1):
        print(f"{y:2d}  " + "".join(g[y]))


def neck(g, ox, oy, y_back, slope=1.5, top=5):
    """cunha do pescoço: rampa das costas até embaixo da orelha (linha oy+top na col ox+6), `slope` col por linha;
    cada coluna da rampa é preenchida de cima até encostar no corpo"""
    x_end = ox + 10
    x = ox + 6
    while True:
        ytop = oy + top + round((ox + 6 - x) / slope)
        if ytop >= y_back + 2 or x < 0:
            break
        y = ytop
        filled = False
        while y < H and g[y][x] == ".":
            g[y][x] = "K"; y += 1; filled = True
        x -= 1
    for x in range(ox + 7, x_end):
        y = oy + top
        while y < H and g[y][x] == ".":
            g[y][x] = "K"; y += 1
