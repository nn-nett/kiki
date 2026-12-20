"""Gera as receitas _m20 do rabinho (madrugada 20/12) em sprites/anims/.

Rodar do diretório do repo:  PYTHONPATH=sprites/tools python3 sprites/madrugada/rabinho/m20_receitas.py
Só cria arquivos novos (*_m20.json e as duas receitas sem rabo que o rabo2x.py usa).
"""
import copy
import json
from pathlib import Path

ANIMS = Path("sprites/anims")
VAR = {"contorno": [{"filter": "outline", "opts": {"color": "G"}}], "esquerda": ["mirror"]}
RABO_AT = [3, 14]      # base do toquinho em pé (mesmo lugar do rabo_cima aprovado)
RABO_BAIXO_AT = [3, 15]  # posições que seguem a coluna (encolhido)


def corpo(legs="legs_base", torso="torso_semrabo", head="head", head_off=(0, 0), off=(0, 0),
          rabo="m20rabo_pe", rabo_at=RABO_AT, legs_off=(0, 0)):
    """Lista de peças de um quadro: pernas, tronco sem rabo, cabeça, rabo por cima."""
    hx, hy = head_off
    return [
        {"id": "legs", "part": legs, "at": [0, 19], "offset": list(legs_off)},
        {"id": "torso", "part": torso, "at": [0, 0], "offset": list(off)},
        {"id": "head", "part": head, "attach": "torso.pescoco", "offset": [hx, hy]},
        {"id": "rabo", "part": rabo, "at": list(rabo_at), "offset": list(off)},
    ]


def rec(name, frames, loop=True, variants=True):
    r = {"name": name, "canvas": [32, 32], "loop": loop}
    if variants:
        r["variants"] = copy.deepcopy(VAR)
    r["frames"] = frames
    return r


def fr(parts, ms, airborne=False):
    d = {"duration": ms, "parts": parts}
    if airborne:
        d["airborne"] = True
    return d


def save(r, folder=ANIMS):
    folder.mkdir(parents=True, exist_ok=True)
    p = folder / f"{r['name']}.json"
    p.write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n")
    return p


OLHAR = dict(legs="legs_olhar_tras_pata", torso="torso_virarA2_semrabo", head="head_tras_relax", head_off=(0, 1))

# ---------- (1) posições-base, um quadro parado cada ----------
POSES = {
    "rabo_parada_m20": [fr(corpo(), 800)],
    "rabo_olhar_m20": [fr(corpo(**OLHAR), 800)],
    "rabo_encolhido_coluna_m20": [fr(corpo(head_off=(0, 1), rabo="m20rabo_coluna", rabo_at=RABO_BAIXO_AT), 800)],
    "rabo_encolhido_caido_m20": [fr(corpo(head_off=(0, 1), rabo="m20rabo_encolhido", rabo_at=RABO_BAIXO_AT), 800)],
}

# andando: trote B aprovado, o toquinho sobe e desce com o corpo e, nos quadros em que o corpo desce,
# a ponta fica 1 px pra trás (atraso natural)
TROTE = [("legs_trotB0", 0), ("legs_trotB1", 1), ("legs_trotB2", 0),
         ("legs_trotB3", 0), ("legs_trotB4", 1), ("legs_trotB5", 0)]
POSES["andando_m20"] = [fr(corpo(legs=l, off=(0, d), rabo="m20rabo_pe_tras" if d else "m20rabo_pe"), 100)
                        for l, d in TROTE]
POSES["andando_rabo_fixo_m20"] = [fr(corpo(legs=l, off=(0, d)), 100) for l, d in TROTE]

# ---------- (2) abanar em pé, curto e rápido, contínuo ----------
def abanar(base, seq):
    return [fr(corpo(**base, rabo=f"m20rabo_{r}"), ms) for r, ms in seq]


SECO = [("pe_tras", 50), ("pe_frente", 50)]
COM_MEIO = [("pe_tras", 45), ("pe", 40), ("pe_frente", 45), ("pe", 40)]
BORRADO = [("pe_tras", 50), ("pe_borrado", 40), ("pe_frente", 50), ("pe_borrado", 40)]
ABANAR = {
    "abanar_pe_seco_m20": abanar({}, SECO),
    "abanar_pe_meio_m20": abanar({}, COM_MEIO),
    "abanar_pe_borrado_m20": abanar({}, BORRADO),
    "olhar_abanar_seco_m20": abanar(OLHAR, SECO),
    "olhar_abanar_borrado_m20": abanar(OLHAR, BORRADO),
}


# olhar pra trás inteiro (mesma ida e volta do olhar_tras aprovado), abanando contínuo enquanto olha
def olhar_completo(seq, voltas):
    f = [fr(corpo(), 300),
         fr(corpo(head_off=(0, 1)), 110),
         fr(corpo(legs="legs_virar2A_p2", torso="torso_virarA2_semrabo", head="head_tras_relax",
                  head_off=(-1, 2)), 90)]
    for _ in range(voltas):
        f += abanar(OLHAR, seq)
    f += [fr(corpo(legs="legs_virar2A_p2", head_off=(0, 1)), 110), fr(corpo(), 400)]
    return f


ABANAR["olhar_tras_abanar_m20"] = olhar_completo(SECO, 9)

# ---------- (3) reação ao toque: preparação -> pulinho -> volta, abanando rápido ----------
def toque():
    """Preparação (agacha 1 px) -> pulinho de 1 px (patas saem do chão; a cabeça fica na mesma altura
    porque já encosta no topo do quadro 32) -> pousa amortecendo -> abana parada -> para."""
    W = ["pe_tras", "pe_frente"]
    seq = [  # (pernas y, tronco y, cabeça y relativa, ms, no ar)
        (0, 0, 0, 250, False),   # parada
        (0, 1, 0, 70, False),    # agacha 1 px (prepara)
        (0, 1, 0, 50, False),
        (-1, -1, 1, 60, True),   # pulinho: tudo 1 px acima do chão
        (-1, -1, 1, 60, True),
        (0, 1, 0, 60, False),    # pousa amortecendo
        (0, 0, 0, 50, False),
        (0, 0, 0, 50, False),
        (0, 0, 0, 50, False),
        (0, 0, 0, 50, False),
        (0, 0, 0, 50, False),
        (0, 0, 0, 50, False),
        (0, 0, 0, 500, False),   # volta e para
    ]
    out = []
    for i, (ly, uy, hy, ms, air) in enumerate(seq):
        r = "pe" if i in (0, len(seq) - 1) else W[i % 2]
        out.append(fr(corpo(legs_off=(0, ly), off=(0, uy), head_off=(0, hy), rabo=f"m20rabo_{r}"), ms, air))
    return out


REACAO = {"toque_m20": toque()}

# ---------- receitas sem rabo (pras pastas que o rabo2x.py lê) ----------
def sem_rabo(src, name):
    r = json.loads((ANIMS / f"{src}.json").read_text())
    r["name"] = name
    r.pop("variants", None)
    for f in r["frames"]:
        if "parts" in f:
            f["parts"] = [p for p in f["parts"] if p.get("id") != "rabo"]
        if "set" in f:
            f["set"].pop("rabo", None)
    return r


if __name__ == "__main__":
    for d in (POSES, ABANAR, REACAO):
        for n, f in d.items():
            print(save(rec(n, f)))
    sr = Path("sprites/madrugada/rabinho/receitas_semrabo")
    print(save(sem_rabo("abanar", "abanar_semrabo"), sr))
    print(save(sem_rabo("olhar_tras_rabo", "virar_A6p_semrabo"), sr))
