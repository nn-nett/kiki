from body import *
import copy
def layers():
    rear, front, core = blank(), blank(), blank()
    for y in range(32):
        for x in range(32):
            c = BODY[y][x]
            if c == ".": continue
            if y >= 25 and x <= 11 or (y == 24 and x <= 9): rear[y][x] = c
            elif y >= 24 and x >= 16 and not (y == 24 and x == 16): front[y][x] = c
            else: core[y][x] = c
    return rear, front, core
REAR, FRONT, CORE = layers()
def shear(g, dyf):
    out = blank()
    for y in range(32):
        for x in range(32):
            c = g[y][x]
            if c != "." and 0 <= y + dyf(x) < 32: out[y + dyf(x)][x] = c
    return out
def compress(g, keep_rows, x0, x1, bottom=31):
    """keep_rows: rows (old) to keep, stacked so the last lands on `bottom`."""
    out = blank()
    n = len(keep_rows)
    for i, oy in enumerate(keep_rows):
        ny = bottom - (n - 1 - i)
        for x in range(x0, x1 + 1):
            if g[oy][x] != ".": out[ny][x] = g[oy][x]
    return out
def over(*gs):
    out = blank()
    for g in gs: paste(out, g, 0, 0)
    return out
