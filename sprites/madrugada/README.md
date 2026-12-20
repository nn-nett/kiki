# Madrugada de 20/12/2026: animações novas pra revisão

Pedido do dono (19/12, 23h46): deixar no GitHub o que foi validado e fazer de madrugada as animações principais
de cachorro, separadas do validado, com o estado de 19/12 guardado.

- **Estado de 19/12 guardado:** branch `backup/estado-2026-12-19`.
- **Validado:** na `main` (o `olhar_tras` entrou em `sprites/final/`; a respiração dobrada está em `parts/32x2/`).
- **Novas (nada aprovado):** esta branch, `madrugada-2026-12-20`. Uma pasta por frente, cada uma com `NOTAS.md`
  (o que foi feito e as dúvidas pro dono) e `rig/` com as versões normal, `_contorno` e `_esquerda`.
- **Ver tudo animado:** https://claude.ai/artifact/2x5sTZP7pS7wAX4tbrUkpr

| Pasta | O que tem |
|---|---|
| `rabinho/` | posições-base do toquinho por pose, abanar em pé (32 e 2x), olhar pra trás abanando, reação ao toque |
| `galope/` | galope refeito pelas poses-chave, amplo e suave |
| `dormindo/` | deitar, levantar, dormindo A e D respirando, piscar com sono |
| `sentada/` | sentar, sentada respirando, dar a patinha, levantar |
| `espreguicar/` | espreguiçar e bocejar (bocejo é só cabeça) |
| `farejar/` | farejar parada, farejar andando, coçar a orelha |
| `sacudir/` | sacudir e pulinho (40x32, passo por quadro) |

Pra aprovar uma: seguir o passo 7 da skill `rodada-animacao` (entrada em `final/aprovadas.json`,
`export_final.py`, galeria, STATUS).
