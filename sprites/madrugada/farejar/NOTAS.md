# Farejar e coçar a orelha (madrugada 20/12), rascunho pro dono ver

Nada aqui está aprovado. As peças novas ficam em `sprites/parts/32/m20far_*`, as receitas em `sprites/anims/*_m20.json`,
e os quadros do rig em `rig/` (normal, `_contorno` e `_esquerda`, cada pasta com `manifest.json`). Pra cada animação
tem também a `bancada_*.png` (ampliado + tamanho real) e o `spritemap_*.png`.

## farejar_m20: farejar o chão parada (33 quadros, ~3 s, em loop)
- A cabeça desce 1 px por quadro, 13 quadros entre 40 e 70 ms. No caminho ela troca de peça: a cabeça parada →
  `inclina` (o focinho começa a descer) → `meio` (focinho a 45°) → `baixa` (focinho quase reto pra baixo) → `chao`.
  Orelhas, olho e testa são sempre os da `head.txt`. Quem dobra é só o focinho, porque girar a cabeça inteira
  jogaria as orelhas pra fora do quadro de 32.
- Lá embaixo o nariz fica a 2 px do chão e fareja 4 vezes, rápido (70/90 ms): a ponta do focinho vai 1 px pra frente
  (`chao_fareja`) e volta. Depois a cabeça sobe pelo mesmo caminho.
- Começa e termina pixel a pixel igual à `parada`. Com a cabeça baixa o tronco troca pro `m20far_torso`, que é o
  `torso.txt` sem o toco do pescoço e sem a garganta (esses pixels apareciam entre as orelhas).
- Com a cabeça no chão sobra um vão de 1 px entre o queixo e a perna da frente (coluna 24). Deixei aberto pra perna
  continuar aparecendo, do mesmo jeito que o vão entre as patas da frente da parada.

## farejar_andando_m20: farejar andando (6 × 100 ms, 1 px por quadro)
- É o trote B aprovado sem mudar nada no corpo (pernas + tronco + balanço de 1 px). Por cima vai a cabeça `baixa`
  encaixada no pescoço com offset 2,8, que é a mesma posição da descida. O focinho alterna `baixa`/`baixa_fareja` a
  cada quadro.
- Dá pra montar como composição: corpo do andando + cabeça baixa no `pescoco` + (2,8). O focinho pode ter o relógio
  dele, igual à boca ofegante.

## cocar_orelha_m20: coçar a orelha em pé (31 quadros, em loop)
- Ainda não tem sentada aprovada, então ela coça em pé, em 3 patas. A perna de trás de perto sobe em 3 passos
  (`pata_coca1-3`, desenhada por cima do corpo). Ao mesmo tempo a cabeça vira pra trás e desce 1 px por quadro até
  a orelha encostar na pata. O começo é o mesmo do olhar pra trás aprovado: `head` em (0,1), depois a cabeça
  virada em (-1,2) com o tronco do olhar pra trás.
- Coçando: são 2 quadros de 60 ms alternando 8 vezes, e a pata mexe 1 px. O olho fica meio fechado (pálpebra G,
  como no piscar), com cara de alívio. Depois volta pelo mesmo caminho e termina pixel a pixel igual à `parada`.
- A cabeça virada é a `head_tras_relax` com 1 px a mais na nuca, porque o entalhe da nuca aparecia com a cabeça
  mais pra trás. O tronco é o `torso_virarA2` com o canto do peito arredondado.

## Conferido
- Lint `--size 32 32` nas 3 pastas `_contorno`: 0 erros, 0 avisos.
- Nenhuma das 3 tem buraco nem pixel solto. Os entalhes que sobraram são os mesmos da parada/trote, mais os vãos
  de 1 px entre pernas e entre queixo e perna, já explicados acima.
- Todas as trocas de cabeça andam 1 px. Usei só cores da paleta, as patas ficam na linha 31 e as bordas embaixo
  são em X.

## Dúvidas pro dono
1. Farejar: tudo bem o focinho "dobrar" pra baixo com as orelhas em pé, ou prefere as orelhas acompanhando (mais
   deitadas pra trás)?
2. Farejar andando: a cabeça na altura da descida (nariz na altura do joelho) está boa, ou quer mais baixa?
3. Coçar: em pé fica estranho? Quando a sentada for aprovada dá pra refazer sentada, que é a pose natural de coçar.
   A cunha branca do peito à direita vem do tronco do olhar pra trás aprovado. Dá pra diminuir, se incomodar.
