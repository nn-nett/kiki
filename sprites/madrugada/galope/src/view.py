import sys, importlib
from gal import *
from bancada import mat, show

def compose(spec, head=True):
    g = blank()
    L = spec["L"]; C = spec["C"]; x0 = C - L + 1
    a, b, c = spec["dy"]
    for x, y, s in spec.get("far", []):
        paste(g, [s], x, y)
    build_torso(g, x0, L, a, b, c, peak=spec.get("peak", 0.45))
    tx, ty, ts = spec["_tails"][spec["tail"]]
    paste(g, ts, x0 + tx, TOP + a + ty)
    for x, y, s in spec.get("near", []):
        paste(g, [s], x, y)
    for x, y, ch in spec.get("fix", []):
        g[y][x] = ch
    hx, hy = 11 + (C - 25) + spec["hx"], 2 + spec["hd"]
    neck(g, hx, hy, TOP + c, spec.get("slope", 1.5))
    body = [r[:] for r in g]
    if head:
        paste(g, HEAD_RUN, hx, hy)
    return g, body, (hx, hy)

if __name__ == "__main__":
    mod = importlib.import_module(sys.argv[1])
    pass
    ids = [int(a) for a in sys.argv[2].split(",")]
    fr = []
    for i in ids:
        mod.F[i]["_tails"] = mod.TAILS; g, _, _ = compose(mod.F[i])
        show_txt(g, 10, 32)
        fr.append((f"f{i} {mod.F[i]['name']}", mat("\n".join(render(g)))))
    show(sys.argv[3], [(sys.argv[1], fr)])
