# Dormindo: madrugada 20/12 (rascunho pra aprovação do dono)

Nada aprovado ainda. Nada de `final/`, receitas ou peças antigas foi mexido: só peças novas `parts/32/m20dorm_*`
e receitas `anims/*_m20.json`. Pastas do rig (normal, `_contorno`, `_esquerda`, com `manifest.json`) em `rig/`.
Conferência: `bancada_dormindo.png` (ampliado + tamanho real claro/escuro) e `spritemap_dormindo.png`.
Fonte que gera tudo: `fonte/build.py` (rodar de dentro de `fonte/` com os outros .py ao lado).

## O que fiz

1. **Respiração dormindo** (só a linha das costas mexe 1 px; cabeça, rabo, patas e barriga parados):
   - `dormir_A_resp2_m20` (2 quadros: inspira 900 ms, solta 1200 ms) e `dormir_A_resp3_m20` (3 quadros:
     vazio 1200 → cheio 900 → meio 1000; inspira num passo, solta em dois). As costas sobem 1 px logo atrás do
     ombro, em cima das costelas (colunas 12-15 no cheio, 13-15 no meio). Muda 3-4 px por troca.
   - `dormir_D_resp2_m20` / `dormir_D_resp3_m20` (44x32, no travesseiro): a curva das costas da bola sai 1 px
     pra fora (linhas 12-16 no cheio, 13-15 no meio). Não subi o alto da bola porque encosta na orelha e abria
     entalhe. Muda 2-5 px por troca.
   - O quadro "vazio" é o dormir_A / dormir_D pixel a pixel.
2. **Deitar** `deitar_m20` (8 quadros, sem loop, ~2,9 s): parada → a frente dobra (patas da frente 2 px mais
   curtas) → peito no chão com o antebraço esticado (traseira ainda em pé) → a traseira desce → deitada de cabeça
   erguida (segura 500 ms) → cabeça desce 2 px com o olho pesado (meio fechado) → cabeça de sono (orelhas
   relaxadas, olho meio) → dormir_A. Primeiro quadro = parada e último = dormir_A, pixel a pixel (conferido).
   A cabeça é a `head.txt` aprovada (peça da receita, não redesenhada) até o quadro 5; a cabeça de sono
   (`m20dorm_cabeca_sono`) é a do dormir_A com o olho aberto da `head.txt`. O corpo saiu da parada deslocando
   colunas (inclina sem redesenhar) e do dormir_A.
   - **Levantar** `levantar_m20`: o deitar ao contrário, com outros tempos (acorda 600 ms, segura de cabeça erguida
     400 ms). Ao contrário, ela levanta a traseira primeiro e fica um instante "espreguiçando" com a frente no chão.
3. **Piscar devagar sonolento** `piscar_sono_m20` (em pé): aberto 1,5 s, fecha devagar (meio 200, fechado 450,
   meio 300), abre 700, fecha de novo mais demorado (fechado 900). Usa os remendos aprovados `olho_meio` e
   `olho_fechado`. Também `piscar_sono_deitada_m20`, o mesmo ritmo deitada de cabeça erguida (quadro 4 do deitar),
   pra tocar entre "deitou" e "abaixou a cabeça".

## Conferência

- `lint.py --size 32 32` (44 32 no D) em todas as `_contorno`: 0 erros, 0 avisos.
- Só cores da paleta; sem buraco nem pixel solto. Os únicos entalhes são os mesmos da pose parada aprovada
  (atrás do rabo e entre as pernas), carregados junto quando o corpo desce.

## Dúvidas pro dono

1. **O deitar mexe 2-4 px por quadro** (a cabeça desce 14 px no total): com 1 px por troca seriam uns 15 quadros.
   Ficou bom no tamanho real com quadros curtos (160-260 ms); se ele quiser mais suave, dá pra pôr quadros no meio.
2. Respiração: **2 ou 3 quadros**? E o ritmo (900/1200) está calmo o bastante, ou quer mais lento?
3. Na D, a respiração ficou na curva das costas da bola (não no alto). Gosta, ou prefere outro lugar?
4. No levantar, prefere que ela levante **a frente primeiro** (como cachorro senta e depois fica em pé)? Aí
   precisa de um quadro novo (sentada).
5. O deitar termina na A; se ele escolher a D, falta a transição "subir no travesseiro" (plano no `dormir_log.md`).
