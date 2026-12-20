"""Gera as peças m20gal_<v>_* em sprites/parts/32 e a receita sprites/anims/<nome>_m20.json a partir de keys/<v>_f0-5.txt,
e confere o rig contra o desenho (cabeça por cima)."""
import json, sys
from pathlib import Path
from edit import load, with_head, W, H

ROOT = Path(__file__).resolve().parents[4]
PARTS = ROOT / "sprites/parts/32"
ANIMS = ROOT / "sprites/anims"
SHIFT = -2
CW = 36
SPLIT = 19
NAMES = ["pousa_frente_longe", "pousa_frente_perto", "recolhida", "pousa_tras_longe", "pousa_tras_perto", "esticada"]
AIR = [False, False, True, False, False, True]

def crop(g):
    return ["".join(r[x - SHIFT] if 0 <= x - SHIFT < W else "." for x in range(CW)) for r in g]

def export(v, recipe, title, dur=75, overwrite=False):
    frames = []
    for i in range(6):
        g, (hx, hy) = load(f"../keys/{v}_f{i}.txt")
        rows = crop(g)
        sock = (hx + SHIFT + 9, hy + 12)
        tname, lname = f"m20gal_{v}_tronco{i}", f"m20gal_{v}_pernas{i}"
        for name, body in ((tname, rows[:SPLIT]), (lname, rows[SPLIT:])):
            p = PARTS / f"{name}.txt"
            if p.exists() and not overwrite:
                raise SystemExit(f"já existe: {p}")
        hdr = f"# Kiara 32 - galope m20 ({title}), frame {i} ({NAMES[i]}): "
        (PARTS / f"{tname}.txt").write_text(
            hdr + "tronco, pescoço e toquinho (linhas 0-18, x do quadro de 36)\n"
            "# @anchor 0,0\n# @role torso\n" + f"# @socket.pescoco {sock[0]},{sock[1]}\n" + "\n".join(rows[:SPLIT]) + "\n")
        (PARTS / f"{lname}.txt").write_text(
            hdr + "barriga e pernas (linhas 19-31)\n# @anchor 0,0\n# @role pernas\n" + "\n".join(rows[SPLIT:]) + "\n")
        frames.append((tname, lname))
    rec = {"name": recipe, "canvas": [CW, 32], "loop": True, "step_px": 2, "sequence": list(range(6)),
           "variants": {"contorno": [{"filter": "outline", "opts": {"color": "G"}}], "esquerda": ["mirror"]},
           "frames": []}
    for i, (t, l) in enumerate(frames):
        if i == 0:
            rec["frames"].append({"duration": dur, "airborne": AIR[0], "parts": [
                {"id": "legs", "part": l, "at": [0, SPLIT]},
                {"id": "torso", "part": t, "at": [0, 0]},
                {"id": "head", "part": "head_run", "attach": "torso.pescoco", "offset": [0, 0]}]})
        else:
            rec["frames"].append({"base": 0, "airborne": AIR[i], "set": {"legs": {"part": l}, "torso": {"part": t}}})
    out = ANIMS / f"{recipe}.json"
    if out.exists() and not overwrite:
        raise SystemExit(f"já existe: {out}")
    out.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n")
    # confere
    from bancada import frames_of
    inv = None
    from bancada import PAL
    inv = {tuple(c[:3]): k for k, c in PAL.items()}
    for i, (lab, img) in enumerate(frames_of(recipe)):
        g, h = load(f"../keys/{v}_f{i}.txt")
        want = crop(with_head(g, h))
        px = img.load()
        got = ["".join(inv.get(tuple(px[x, y][:3]), "?") if px[x, y][3] else "." for x in range(CW)) for y in range(32)]
        norm = lambda rows: [r.replace("O", "B") for r in rows]
        assert norm(got) == norm(want), f"frame {i} difere"
    print("ok", recipe, "rig == desenho nos 6 frames")

if __name__ == "__main__":
    export(sys.argv[1], sys.argv[2], sys.argv[3], overwrite="--overwrite" in sys.argv)
