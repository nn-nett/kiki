# Madrugada 20/12: sacudir e pulinho (rascunho, nada aprovado)

Receitas: `sprites/anims/sacudir_m20.json` e `sprites/anims/salto_m20.json`. Peças novas (prefixo `m20sac_`):
`m20sac_head_orelhatras`, `m20sac_head_orelhafrente`, `m20sac_legs_frente`, `m20sac_legs_tras`,
`m20sac_salto_impulso`, `m20sac_salto_ar`, `m20sac_salto_desce`, `m20sac_salto_pouso`. Nenhuma peça antiga mudou.
Saída do rig em `rig/` (normal, `_contorno`, `_esquerda`, com manifest.json); folhas da bancada em `bancada_*.png`.

## Sacudir (32x32, 12 quadros na sequência, sem loop, step_px 0)
- Parada 250 ms → cabeça desce 1 px (preparação, 80 ms) → cabeça balança: volta/desce 1 px a cada quadro e as
  pontas das orelhas trocam de lado (trás/frente), duas vezes (50 ms) → o corpo (linhas 15-20) vai 1 px pra frente e
  1 px pra trás com as patas paradas → o toquinho chega 1 quadro atrasado (fica pra cima, sem diagonal) → parada 300 ms.
- A cabeça nunca sobe acima da parada: as orelhas já encostam na linha 0, então "sobe/desce" virou 0/+1.
- Tronco e toquinho separados (`torso_semrabo` + `rabo_cima`), pixel a pixel igual ao `torso`. Primeiro e último quadro = parada.
- Rosto igual ao `head.txt`; só as linhas 0-1 das orelhas andam 1 px.

## Pulinho (40x32, 8 quadros, sem loop)
- parada 250 → agacha 1 px (140) → impulso: corpo sobe 1 px, patas de trás esticadas no chão, as da frente saem do
  chão, orelhas deitadas (`head_run`) (70) → no ar subindo: corpo 2 px mais comprido, 3 px acima, patas recolhidas,
  `airborne` (90) → no ar descendo: 2 px acima, patas da frente esticando (`airborne`, 90) → pouso: patas da frente
  no chão nas colunas da parada, as de trás ainda no ar (80) → amortece 1 px (110) → parada 300.
- `step_px` está na receita POR QUADRO: `[0, 0, 0, 2, 3, 3, 0, 0]` (total 8 px). Nos quadros com pata no chão o passo
  é 0, então nada escorrega. Nos dois quadros no ar o corpo também anda 1 coluna dentro do quadro. O export_final hoje
  só aceita um número: precisa aceitar lista, ou o app usa a lista da receita. Pra pular mais longe (outro monitor),
  dá pra repetir os dois quadros no ar.
- A parada fica nas colunas 0-31 do quadro de 40 (as 8 da direita vazias); primeiro e último quadro iguais à parada.
  No `_esquerda` o espelho joga ela pras colunas 8-39: o app precisa descontar 8 px ao trocar de parada_esquerda pra cá.
- No salto a cabeça anda 3 px no quadro ao decolar e volta ao pousar (é o pulo; na tela a janela também anda).

## Conferência
- Lint `--size 32 32 sacudir_m20_contorno`: 0 erros, 0 avisos. `--size 40 32 salto_m20_contorno`: 0 erros, 2 avisos
  (mais de 35% dos pixels mudam na decolagem e no pouso; esperado num pulo). Sem contorno só o erro de sempre
  (silhueta some na taskbar escura).
- Bancada: sem buraco nem pixel solto; os entalhes que aparecem são os mesmos da parada (entre as pernas).
