import sys, importlib
from view import compose
from gal import render
mod = importlib.import_module(sys.argv[1])
for i in [int(a) for a in sys.argv[2].split(",")]:
    sp = mod.F[i]; sp["_tails"] = mod.TAILS
    g, body, (hx, hy) = compose(sp)
    out = [f"# head {hx},{hy}"] + render(body)
    open(f"{sys.argv[3]}{i}.txt", "w").write("\n".join(out) + "\n")
