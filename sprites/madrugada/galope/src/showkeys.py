import sys
from edit import load, with_head
from bancada import mat, show
rows = []
for arg in sys.argv[2:]:
    lab, files = arg.split("=")
    fr = []
    for f in files.split(","):
        g, h = load(f)
        fr.append((f.split("/")[-1][:-4], mat("\n".join("".join(r) for r in with_head(g, h)))))
    rows.append((lab, fr))
show(sys.argv[1], rows)
