# Espreguiçar e bocejar (madrugada 20/12) — rascunho pra o dono ver

Nada aqui está aprovado. Peças novas em `sprites/parts/32/m20esp_*`, receitas em `sprites/anims/*_m20.json`.
Rig em `rig/` (normal, `_contorno`, `_esquerda`, com manifest.json); conferência em `bancada_*.png`; spritemap em
`spritemap_m20.png`. Lint dos `_contorno`: 0 erros, 0 avisos. Primeiro quadro = `parada` pixel a pixel.

## espreguicar_m20 (play bow)
- 5 poses, tocadas 0-1-2-3-4-3-2-1-0 (9 quadros; começa e termina na parada): 400, 110, 110, 110, **1100 (pico)**, 110 ×3, 400 ms.
- Tronco tirado do `torso.txt` sem redesenhar: cada coluna desce de 0 px (traseira, col ≤ 9) até D px (col ≥ 18),
  D = 1, 2, 3, 4. A traseira, o toquinho e as patas de trás não mexem (ficam altos); a frente desce 1 px por quadro.
- Patas da frente redesenhadas: encolhem (D1), dobram e vão pra frente (D2, D3), e no pico os antebraços ficam
  deitados no chão até a coluna 30, peito encostado neles (borda X embaixo).
- Cabeça presa no pescoço: desce 1 px por quadro (0→3) e no pico vai mais 1 px pra baixo e 1 pra frente (esticando).
- Por que 9 e não 6-8: com 1 px por troca na cabeça, descer 4 e voltar pede 4 passos de cada lado.

## bocejar_m20 (expressão de cabeça, como o latido)
- Só troca a cabeça (encaixa em `torso.pescoco`), então cai por cima de qualquer corpo com esse socket.
- 6 cabeças, tocadas 0-1-2-3-4-3-5-0: parada 400 → olho meio fechado com a cabeça 1 px abaixo (prepara, 140) →
  cabeça sobe 1 px, olho fechado, boca entreaberta (140) → focinho 1 px mais alto, queixo 2 px abaixo (160) →
  **pico: boca escura bem aberta, língua pequena enrolada, 900 ms** → volta (160) → olho meio fechado (120) → parada.
- Olhos fechados embutidos nas cabeças (mesmos pixels de `olho_fechado`/`olho_meio`), sem remendo separado.
- Dúvida: a cabeça não sobe acima da parada porque a ponta das orelhas está na linha 0 e seria cortada; o "subir"
  é a volta da prepara (cabeça 1 px abaixo) + o focinho 1 px mais alto.
- Entalhe em (29,12) é a fresta da boca aberta na frente, igual ao AU! aprovado; (18,10) no quadro 1 é o mesmo do
  latido com a cabeça 1 px abaixo.
