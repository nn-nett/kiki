exec(open("/tmp/sent/work/extra.py").read().replace('if __name__ == "__main__":', 'if False:'))
import json, os
P2 = put(P2, [(24,23)], "X")
PARTS = "/home/claude/kiki/sprites/parts/32"
ANIMS = "/home/claude/kiki/sprites/anims"
COMMON = ["# @anchor 0,0", "# @role corpo", "# @socket.pescoco 20,14",
          "# corpo SEM cabeça, quadro inteiro 32x32 (chão na linha 31); a cabeça (head) encaixa em pescoco, igual à parada",
          "# madrugada 20/12 (m20sent): peito, patas da frente, pescoço e cabeça iguais à parada; só a traseira muda"]
pieces = {
 "m20sent_corpo": (SIT, ["# Kiara 32 — SENTADA de lado (idle, expirando): traseira no chão, patas da frente retas, costas em diagonal",
                         "# @socket.rabo 5,30", "# toquinho deitado no chão atrás do bumbum (mesmo desenho de m20rabo_sentada, âncora 2,0 -> socket rabo)",
                         "# coxa marcada por um arco em k (brilho) e pata de trás deitada no chão em t com borda X"]),
 "m20sent_corpo_insp": (INSP, ["# Kiara 32 — SENTADA inspirando: igual a m20sent_corpo, só a quina do peito 1 px pra frente na linha 20 (como torso_insp)",
                               "# @socket.rabo 5,30"]),
 "m20sent_desce1": (T1, ["# Kiara 32 — SENTAR f1: traseira desce 2 px, joelhos de trás dobram, toquinho desce junto (ainda em pé)"]),
 "m20sent_desce2": (T2, ["# Kiara 32 — SENTAR f2: metade; costas inclinam, bumbum a 3 px do chão, pata de trás dobrando, toquinho seguindo a coluna"]),
 "m20sent_desce3": (T3, ["# Kiara 32 — SENTAR f3: quase sentada; bumbum a 2 px do chão, pata de trás quase deitada, toquinho reto pra trás"]),
 "m20sent_pata1": (P1, ["# Kiara 32 — SENTADA dando a patinha f1: pata da frente de perto sai do chão (2 px), pulso dobrado",
                        "# @socket.rabo 5,30"]),
 "m20sent_pata2": (P2, ["# Kiara 32 — SENTADA dando a patinha f2: pata da frente de perto esticada pra frente na altura do peito",
                        "# @socket.rabo 5,30"]),
}
for name, (rows, hdr) in pieces.items():
    path = f"{PARTS}/{name}.txt"
    assert not os.path.exists(path) or open(path).read().startswith("# Kiara 32 —") and "m20sent" in open(path).read(), path
    head = [hdr[0]] + COMMON + hdr[1:]
    assert all(len(r) == 32 for r in rows) and len(rows) == 32
    open(path, "w").write("\n".join(head + rows) + "\n")
    print("ok", path)

V = {"contorno": [{"filter": "outline", "opts": {"color": "G"}}], "esquerda": ["mirror"]}
def body(part, dur, head_off=(0, 0)):
    h = {"id": "head", "part": "head", "attach": "corpo.pescoco"}
    if head_off != (0, 0): h["offset"] = list(head_off)
    return {"duration": dur, "parts": [{"id": "corpo", "part": part, "at": [0, 0]}, h]}
STANDF = lambda dur: {"duration": dur, "parts": [{"id": "legs", "part": "legs_base", "at": [0, 19]},
                                                  {"id": "upper", "part": "upper", "at": [0, 0]}]}
recipes = {
 "sentada_m20": {"loop": True, "frames": [body("m20sent_corpo", 600), body("m20sent_corpo_insp", 600)]},
 "sentada_cabeca_m20": {"loop": True, "sequence": [0, 1, 0, 1, 2, 3, 2, 3],
     "frames": [body("m20sent_corpo", 600), body("m20sent_corpo_insp", 600),
                body("m20sent_corpo", 600, (0, 1)), body("m20sent_corpo_insp", 600, (0, 1))]},
 "sentar_m20": {"loop": False, "frames": [STANDF(250), body("m20sent_desce1", 90), body("m20sent_desce2", 90),
                                         body("m20sent_desce3", 110), body("m20sent_corpo", 300)]},
 "sentada_levantar_m20": {"loop": False, "frames": [body("m20sent_corpo", 250), body("m20sent_desce3", 90),
                                         body("m20sent_desce2", 90), body("m20sent_desce1", 90), STANDF(300)]},
 "sentada_patinha_m20": {"loop": True, "frames": [body("m20sent_corpo", 600), body("m20sent_pata1", 110),
                                         body("m20sent_pata2", 900, (0, 1)), body("m20sent_pata1", 110), body("m20sent_corpo", 600)]},
}
for name, r in recipes.items():
    path = f"{ANIMS}/{name}.json"
    assert not os.path.exists(path) or "m20sent" in open(path).read(), path
    rec = {"name": name, "canvas": [32, 32], "loop": r["loop"], "variants": V}
    if "sequence" in r: rec["sequence"] = r["sequence"]
    rec["frames"] = r["frames"]
    open(path, "w").write(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
    print("ok", path)
