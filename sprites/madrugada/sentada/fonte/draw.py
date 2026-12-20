import sys, os
sys.path.insert(0, "/home/claude/kiki/sprites/tools")
os.chdir("/home/claude/kiki")
from bancada import *

def M(s):
    rows = [r for r in s.strip("\n").splitlines()]
    out = []
    for r in rows:
        r = r.split("|")[1] if "|" in r else r
        assert len(r) == 32, (len(r), r)
        out.append(r)
    return out

def grid(rows):
    return "\n".join(rows)

STAND_HEAD = [l for l in open("sprites/parts/32/head.txt").read().splitlines() if not l.startswith("#")]

def with_head(body, hx=16, hy=0):
    g = [list(r) for r in body]
    for y, r in enumerate(STAND_HEAD):
        for x, c in enumerate(r):
            if c != "." and 0 <= hy+y < 32 and 0 <= hx+x < 32:
                g[hy+y][hx+x] = c
    return ["".join(r) for r in g]

STAND = [l for l in open("sprites/base/kiara_32.txt").read().splitlines() if not l.startswith("#")]
TORSO = [l for l in open("sprites/parts/32/torso.txt").read().splitlines() if not l.startswith("#")]

def put(rows, pts, c):
    g=[list(r) for r in rows]
    for x,y in pts: g[y][x]=c
    return ["".join(r) for r in g]

def slope_rows(starts, cut=16, src=None):
    """starts: {y: x0}. Row = X at x0, K until cut, then stand row from cut."""
    src = src or STAND
    out = {}
    for y, x0 in starts.items():
        r = "." * x0 + "X" + "K" * (cut - x0 - 1) + src[y][cut:]
        assert len(r) == 32
        out[y] = r
    return out
