from trans import *
import json
from pathlib import Path
ANIMS = Path("/home/claude/kiki/sprites/anims")

def fill(g, pts, c="K"):
    for x, y in pts: g[y][x] = c
    return g

# ---------- deitar: corpos (sem cabeça) ----------
def dy1(x): return 0 if x <= 10 else (1 if x <= 16 else 2)
def dy2(x): return 0 if x <= 10 else min(6, round((x - 10) * 6 / 9))
def dy3(x): return 3 if x <= 10 else min(6, 3 + round((x - 10) * 3 / 9))

fore = blank()
for y in (29, 30, 31):
    for x in range(17, 32):
        if A[y][x] != ".": fore[y][x] = A[y][x]

c1 = over(REAR, compress(FRONT, [24, 25, 28, 29, 30, 31], 16, 31), shear(CORE, dy1))
c2 = over(REAR, shear(CORE, dy2), fore)
fill(c2, [(16, 18), (17, 18), (17, 17), (18, 15), (18, 16)])
fill(c2, [(17, 29), (17, 30)], "X")
c3 = over(compress(REAR, [24, 25, 26, 30, 31], 0, 15), shear(CORE, dy3), fore)
fill(c3, [(15, 19), (16, 19), (17, 18)]); fill(c3, [(11, 28)], "X")
c4 = blank()
for y in range(18, 32):
    for x in range(0, 17):
        if A[y][x] != "." and not (y < 21 and x >= 13): c4[y][x] = A[y][x]
core = shear(CORE, dy2)
for y in range(32):
    for x in range(16, 32):
        if core[y][x] != ".": c4[y][x] = core[y][x]
paste(c4, fore, 0, 0)
fill(c4, [(16, 26), (16, 28), (15, 20), (18, 15), (18, 16)])

# ---------- cabeça de sono (orelhas relaxadas do dormir_A, olho aberto) ----------
hm = set()
for hy, r in enumerate(HEAD):
    for hx, c in enumerate(r):
        if c != ".": hm.add((16 + hx, 14 + hy))
sono = [["."] * 19 for _ in range(17)]   # origem (13,12) no quadro do dormir_A
for y in range(12, 29):
    for x in range(13, 32):
        c = A[y][x]
        if c == ".": continue
        in_head = (x, y) in hm or (y <= 21 and not (y == 21 and x <= 16)) or (x, y) == (29, 28)
        if in_head: sono[y - 12][x - 13] = c
# olho aberto = o da cabeça aprovada (head.txt linhas 9-11, colunas 6-9)
for hy in (9, 10, 11):
    for hx in (6, 7, 8, 9):
        sono[hy + 14 - 12][hx + 16 - 13] = HEAD[hy][hx]

sono[9][3] = "K"   # nuca (fecha o vão entre a orelha e as costas)
parts = {
    "m20dorm_deitar_corpo1": (c1, "deitar f1: a frente começa a abaixar (patas da frente dobram 2 px, corpo inclina)"),
    "m20dorm_deitar_corpo2": (c2, "deitar f2: peito no chão, antebraço esticado pra frente (igual ao dormir_A), traseira ainda em pé"),
    "m20dorm_deitar_corpo3": (c3, "deitar f3: a traseira desce 3 px (pernas de trás dobrando)"),
    "m20dorm_deitar_corpo4": (c4, "deitar f4: deitada de cabeça erguida (corpo = dormir_A, peito da pose parada descido 6 px)"),
}
hdr_common = ["@anchor 0,0", "@role corpo",
              "corpo SEM cabeça, quadro inteiro 32x32 (chão na linha 31); a cabeça (head ou m20dorm_cabeca_sono) vai por cima na receita",
              "madrugada 20/12: tirado da pose parada (stand) deslocando colunas e do dormir_A, sem cor nova"]
for name, (g, desc) in parts.items():
    write_part(name, g, [f"Kiara 32 — {desc}"] + hdr_common)
write_part("m20dorm_cabeca_sono", sono, [
    "Kiara 32 — cabeça de sono: a cabeça do dormir_A (orelhas relaxadas pra trás) com o olho ABERTO da head.txt",
    "@anchor 7,16", "@role cabeca", "@socket.olho 10,11",
    "origem = coluna 13, linha 12 do dormir_A; âncora no mesmo ponto do pescoço da head.txt (4,14 da head)",
    "rosto pixel a pixel igual à head.txt; o olho fechado sai pelo remendo olho_fechado/olho_meio"])

# ---------- respiração ----------
Aful = [r[:] for r in A]; fill(Aful, [(12, 20), (13, 20), (14, 20), (15, 20)])
Amei = [r[:] for r in A]; fill(Amei, [(13, 20), (14, 20), (15, 20)])
D = load("dormir_D")
def swell(g, rows):
    g = [r[:] for r in g]
    for y in rows:
        x = min(i for i, c in enumerate(g[y]) if c != ".")
        g[y][x - 1] = "K"
    return g
Dful = swell(D, range(12, 17))
Dmei = swell(D, range(13, 16))
rh = ["@anchor 0,0", "@role corpo", "igual ao dormir_X pixel a pixel, só a linha das costas sobe 1 px em cima das costelas (atrás do ombro)"]
write_part("m20dorm_A_cheio", Aful, ["Kiara 32 — dormir_A inspirada (costas +1 px nas colunas 12-15, linha 20)"] + rh)
write_part("m20dorm_A_meio", Amei, ["Kiara 32 — dormir_A meio (costas +1 px nas colunas 13-15, linha 20)"] + rh)
write_part("m20dorm_D_cheio", Dful, ["Kiara 32 — dormir_D inspirada (costas da bola +1 px pra fora nas linhas 12-16)"] + rh)
write_part("m20dorm_D_meio", Dmei, ["Kiara 32 — dormir_D meio (costas da bola +1 px pra fora nas linhas 13-15)"] + rh)

VAR = {"contorno": [{"filter": "outline", "opts": {"color": "G"}}], "esquerda": ["mirror"]}
def recipe(name, frames, canvas=(32, 32), loop=True):
    r = {"name": name, "canvas": list(canvas), "loop": loop, "variants": VAR, "frames": frames}
    (ANIMS / f"{name}.json").write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n")
    return r
def fr(d, *ps): return {"duration": d, "parts": list(ps)}
def at(id_, part, x, y): return {"id": id_, "part": part, "at": [x, y]}
TRAV = at("travesseiro", "travesseiro", 16, 24)

recipe("dormir_A_resp2_m20", [fr(900, at("corpo", "m20dorm_A_cheio", 0, 0)), fr(1200, at("corpo", "dormir_A", 0, 0))])
recipe("dormir_A_resp3_m20", [fr(1200, at("corpo", "dormir_A", 0, 0)), fr(900, at("corpo", "m20dorm_A_cheio", 0, 0)),
                              fr(1000, at("corpo", "m20dorm_A_meio", 0, 0))])
recipe("dormir_D_resp2_m20", [fr(900, TRAV, at("corpo", "m20dorm_D_cheio", 0, 0)), fr(1200, TRAV, at("corpo", "dormir_D", 0, 0))], (44, 32))
recipe("dormir_D_resp3_m20", [fr(1200, TRAV, at("corpo", "dormir_D", 0, 0)), fr(900, TRAV, at("corpo", "m20dorm_D_cheio", 0, 0)),
                              fr(1000, TRAV, at("corpo", "m20dorm_D_meio", 0, 0))], (44, 32))

def head(dy): return at("head", "head", 20, 14 + dy)
def sono(dy, eye=None):
    ps = [at("head", "m20dorm_cabeca_sono", 20, 14 + dy)]
    if eye: ps.append({"id": "olho", "part": eye, "attach": "head.olho"})
    return ps
def eye(e): return {"id": "olho", "part": e, "attach": "head.olho"}
STAND = [at("legs", "legs_base", 0, 19), at("upper", "upper", 0, 0)]
deitar = [
    fr(400, *STAND),
    fr(160, at("corpo", "m20dorm_deitar_corpo1", 0, 0), head(2)),
    fr(200, at("corpo", "m20dorm_deitar_corpo2", 0, 0), head(6)),
    fr(180, at("corpo", "m20dorm_deitar_corpo3", 0, 0), head(6)),
    fr(500, at("corpo", "m20dorm_deitar_corpo4", 0, 0), head(6)),
    fr(220, at("corpo", "m20dorm_deitar_corpo4", 0, 0), head(8), eye("olho_meio")),
    fr(260, at("corpo", "m20dorm_deitar_corpo4", 0, 0), *sono(11, "olho_meio")),
    fr(1000, at("corpo", "dormir_A", 0, 0)),
]
recipe("deitar_m20", deitar, loop=False)
lev = list(reversed(deitar))
durs = [600, 220, 200, 400, 160, 180, 160, 500]
lev = [dict(f, duration=d) for f, d in zip(lev, durs)]
recipe("levantar_m20", lev, loop=False)

# piscar devagar sonolento (parada): olho pesa, fecha devagar, abre pouco, fecha de novo
P0 = [at("legs", "legs_base", 0, 19), {"id": "torso", "part": "torso", "at": [0, 0]}, {"id": "head", "part": "head", "attach": "torso.pescoco"}]
def pf(d, e=None): return fr(d, *(P0 + ([eye(e)] if e else [])))
recipe("piscar_sono_m20", [pf(1500), pf(200, "olho_meio"), pf(450, "olho_fechado"), pf(300, "olho_meio"),
                           pf(700), pf(250, "olho_meio"), pf(900, "olho_fechado"), pf(400, "olho_meio")])
# piscar devagar já deitada de cabeça erguida (o mesmo ritmo, na pose da f4 do deitar)
def sf(d, e=None): return fr(d, at("corpo", "m20dorm_deitar_corpo4", 0, 0), head(6), *([eye(e)] if e else []))
recipe("piscar_sono_deitada_m20", [sf(1500), sf(200, "olho_meio"), sf(450, "olho_fechado"), sf(300, "olho_meio"),
                                   sf(700), sf(250, "olho_meio"), sf(900, "olho_fechado"), sf(400, "olho_meio")])
print("ok")
