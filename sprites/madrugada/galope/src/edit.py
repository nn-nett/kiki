"""edita um corpo: carrega txt (# head x,y + 32 linhas), aplica operações, grava, e mostra com a cabeça"""
import sys
from gal import HEAD_RUN, W, H

def load(path):
    lines = open(path).read().splitlines()
    hx, hy = map(int, lines[0].split()[2].split(","))
    g = [list(l.ljust(W, ".")) for l in lines[1:1 + H]]
    return g, (hx, hy)

def save(path, g, head):
    open(path, "w").write(f"# head {head[0]},{head[1]}\n" + "\n".join("".join(r) for r in g) + "\n")

def clear(g, x0, x1, y0, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            g[y][x] = "."

def put(g, rows):
    """rows: lista de (y, x, texto); '.' no texto = não mexe, '_' = apaga"""
    for y, x, s in rows:
        for i, ch in enumerate(s):
            if ch == ".":
                continue
            g[y][x + i] = "." if ch == "_" else ch

def with_head(g, head):
    out = [r[:] for r in g]
    hx, hy = head
    for j, row in enumerate(HEAD_RUN):
        for i, ch in enumerate(row):
            if ch != "." and 0 <= hx + i < W and 0 <= hy + j < H:
                out[hy + j][hx + i] = ch
    return out

def txt(g, r0=8, r1=32):
    s = "    " + "".join(str(c % 10) for c in range(W)) + "\n"
    for y in range(r0, r1):
        s += f"{y:2d}  " + "".join(g[y]) + "\n"
    return s
