import sys, json
sys.path.insert(0, "/home/claude/kiki/sprites/tools")
from pathlib import Path
from common import parse_matrix, image_to_matrix
from bancada import frames_of, PAL
P = Path("/home/claude/kiki/sprites/parts/32")
def load(name):
    rows, _ = parse_matrix(P / f"{name}.txt")
    return [list(r) for r in rows]
def blank(w=32, h=32): return [["."]*w for _ in range(h)]
def paste(g, piece, ox, oy):
    for y, r in enumerate(piece):
        for x, c in enumerate(r):
            if c != "." and 0 <= oy+y < len(g) and 0 <= ox+x < len(g[0]):
                g[oy+y][ox+x] = c
    return g
def render(recipe):
    im = frames_of(recipe)[0][1]
    return [list(r) for r in image_to_matrix(im, PAL)]
def show(g):
    print("   " + "".join(str(i % 10) for i in range(len(g[0]))))
    for i, r in enumerate(g): print("%2d %s" % (i, "".join(r)))
def txt(g): return ["".join(r) for r in g]
def write_part(name, g, header):
    lines = ["# " + h for h in header] + txt(g)
    (P / f"{name}.txt").write_text("\n".join(lines) + "\n")
