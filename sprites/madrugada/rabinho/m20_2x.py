"""Abanar em pé em resolução dobrada (64x64): o toquinho 4x6 do rabo2x.py girando na base.

A rotação do rabo2x.py (amostragem) deixava a ponta serrilhada em ±18-20°; aqui o giro é em escadinha
(a ponta anda 2 px, o meio 1 px, a base fica), que lê como inclinação limpa.

Rodar do diretório do repo:  PYTHONPATH=sprites/tools python3 sprites/madrugada/rabinho/m20_2x.py
Precisa das pastas do rig (rig/abanar_semrabo e rig/virar_A6p_semrabo), geradas pelas receitas em
receitas_semrabo/. Grava em sprites/madrugada/rabinho/2x/<anim>/ (PNGs + manifest.json).
"""
import json
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import rabo2x  # noqa: E402  (stub e frame2x do rascunho de 19/12)

HERE = Path(__file__).parent
OUT = HERE / "2x"
k = (46, 48, 57, 255)  # "k" da paleta (preto highlight), pro borrão


X, K = rabo2x.X, rabo2x.K
# deslocamento de cada linha do toquinho (de cima pra baixo) por nível de inclinação:
# a base (2 linhas de baixo) nunca sai do lugar, a ponta anda mais = gira na base, em escadinha limpa.
SHEAR = {0: [0, 0, 0, 0, 0, 0], 1: [1, 1, 1, 0, 0, 0], 2: [2, 2, 1, 1, 0, 0]}


def stub(level):
    """Toquinho 4x6 (grade 2x) inclinado: level -2..2 (negativo = ponta pra trás, ~10° por nível)."""
    sh = SHEAR[abs(level)]
    sign = 1 if level >= 0 else -1
    out = {}
    for gy in range(6):
        for ix in range(4):
            out[(ix + sign * sh[gy], gy)] = X if (ix <= 1 and gy <= 3) else K
    return out


def frame2x(base1x, level, ox=6, oy=24):
    im = base1x.convert("RGBA").resize((64, 64), Image.NEAREST)
    for (gx, gy), c in stub(level).items():
        im.putpixel((ox + gx, oy + gy), c)
    return im


def base_parada():
    return Image.open(HERE / "rig/abanar_semrabo/abanar_semrabo_0.png")


def olhar_frames():
    d = HERE / "rig/virar_A6p_semrabo"
    m = json.loads((d / "manifest.json").read_text())["frames"]
    return [Image.open(d / f["file"]) for f in m], [f["duration"] for f in m]


def borrao(base1x, a, b):
    """Toquinho no meio (0°) por cima e, onde só as pontas a e b chegam, o fantasma em k."""
    im = frame2x(base1x, 0)
    core = stub(0)
    for lv in (a, b):
        for (gx, gy), _ in stub(lv).items():
            if (gx, gy) in core:
                continue
            x, y = 6 + gx, 24 + gy
            if 0 <= x < 64 and 0 <= y < 64 and im.getpixel((x, y))[3] == 0:
                im.putpixel((x, y), k)
    return im


def wag(base1x, seq):
    """seq = [(ângulo ou ('b', a, b), ms)]"""
    out = []
    for a, ms in seq:
        im = borrao(base1x, a[1], a[2]) if isinstance(a, tuple) else frame2x(base1x, a)
        out.append((im, ms))
    return out


# níveis: 2 = ponta 2 px (da grade dobrada) pro lado, ~18°; 1 = ~10°
SECO = [(-2, 45), (2, 45)]
MEIO = [(-2, 38), (0, 35), (2, 38), (0, 35)]
BORRADO = [(-2, 45), (("b", -2, 2), 35), (2, 45), (("b", -2, 2), 35)]


def olhar_completo(seq, voltas):
    ims, durs = olhar_frames()
    fr = [(frame2x(ims[i], 0), durs[i]) for i in range(3)]
    for _ in range(voltas):
        fr += wag(ims[3], seq)
    fr += [(frame2x(ims[i], 0), durs[i]) for i in range(12, len(ims))]
    return fr


def save(name, frames):
    d = OUT / name
    d.mkdir(parents=True, exist_ok=True)
    for old in d.glob("*.png"):
        old.unlink()
    man = {"name": name, "canvas": [64, 64], "loop": True, "frames": []}
    for i, (im, ms) in enumerate(frames):
        f = f"{name}_{i}.png"
        im.save(d / f)
        man["frames"].append({"file": f, "duration": ms})
    (d / "manifest.json").write_text(json.dumps(man, indent=2) + "\n")
    print(d, len(frames))


ANIMS = {
    "parada_abanar_seco_2x": lambda: wag(base_parada(), SECO),
    "parada_abanar_meio_2x": lambda: wag(base_parada(), MEIO),
    "parada_abanar_borrado_2x": lambda: wag(base_parada(), BORRADO),
    "olhar_abanar_seco_2x": lambda: wag(olhar_frames()[0][3], SECO),
    "olhar_abanar_borrado_2x": lambda: wag(olhar_frames()[0][3], BORRADO),
    "olhar_tras_abanar_2x": lambda: olhar_completo(SECO, 10),
}

if __name__ == "__main__":
    for n, f in ANIMS.items():
        save(n, f())
