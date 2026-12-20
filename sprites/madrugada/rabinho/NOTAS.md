# Rabinho — madrugada 20/12 (rascunho, nada aprovado)

Pedido do dono (19/12): primeiro as posições-base do toquinho por pose, depois o abanar. O que ele mais gostou:
rabinho em pé, curto e rápido, contínuo; olhar pra trás + rabinho abanando. Diagonal e encolhido subindo: não.

## Peças novas (`sprites/parts/32/m20rabo_*.txt`, todas por cima do tronco `torso_semrabo`)

| Peça | Pose | Onde encaixa |
|---|---|---|
| `m20rabo_pe` | parada, olhar pra trás, andando (= `rabo_cima` aprovado) | `at [3,14]` |
| `m20rabo_pe_tras` / `_pe_frente` | abanar: só a ponta anda 1 px, a base fica | `at [3,14]` |
| `m20rabo_pe_borrado` | quadro do meio do abanar com a ponta em `k` (preto mais claro) | `at [3,14]` |
| `m20rabo_coluna` | encolhido/medo A: continua a linha das costas pra trás, sem subir | `at [3,15]` |
| `m20rabo_encolhido` | encolhido/medo B: segue a coluna e cai pra trás e pra baixo | `at [3,15]` |
| `m20rabo_sentada` | sentada: deitado no chão atrás do bumbum | ainda não há corpo sentado pra testar |

Testei um borrão com as duas pontas em `k` (formato de "T"): em tamanho real e no fundo escuro virava um chapeuzinho,
não ficou limpo e saiu. Ficou só o borrão leve (a ponta clareia), que não muda a silhueta.

## Receitas (`sprites/anims/*_m20.json`) e pastas do rig (`rig/<nome>`, com `_contorno` e `_esquerda`)

- Posições-base: `rabo_parada_m20`, `rabo_olhar_m20`, `rabo_encolhido_coluna_m20`, `rabo_encolhido_caido_m20`
  (os dois encolhidos usam o corpo em pé com a cabeça 1 px mais baixa; ainda não há corpo de medo).
- Andando: `andando_m20` (trote B; quando o corpo desce, a ponta fica 1 px pra trás) e `andando_rabo_fixo_m20`.
- Abanar em pé, contínuo, 32 px: `abanar_pe_seco_m20` (2 quadros × 50 ms), `abanar_pe_meio_m20` (lado, meio, outro
  lado, meio; 40-45 ms), `abanar_pe_borrado_m20` (o meio com o borrão leve).
- Olhar pra trás: `olhar_abanar_seco_m20` / `olhar_abanar_borrado_m20` (só a pose olhando, abanando sem parar) e
  `olhar_tras_abanar_m20` (vira, abana ~0,9 s, volta; mesma ida e volta do `olhar_tras` aprovado).
- Reação ao toque: `toque_m20` — agacha 1 px, pulinho de 1 px (patas fora do chão), pousa amortecendo, abana e para.
  O pulinho é só de 1 px porque as orelhas já encostam no topo do quadro 32: pra pular 2 px precisaria de um quadro
  mais alto (32x34) ou a janela do app subir. No ar a cabeça fica na mesma altura e abre 1 px de entalhe na nuca
  (60 ms × 2).
- `m20_receitas.py` gera tudo isso. `receitas_semrabo/` tem as duas receitas sem a peça do rabo que o `rabo2x.py` lê
  (`rig/abanar_semrabo` e `rig/virar_A6p_semrabo`).

## Resolução dobrada (`2x/<nome>/`, PNG 64x64 + manifest.json) — `m20_2x.py`

A rotação por amostragem do `rabo2x.py` deixava a ponta serrilhada em ±18-20° (o "áspero" da diagonal). No `m20_2x.py`
o giro é em escadinha: a ponta anda 2 px da grade dobrada, o meio 1 px, a base fica (~18°). O `rabo2x.py` não mudou.

- `parada_abanar_seco_2x` (±18°, 2 × 45 ms), `parada_abanar_meio_2x` (com o meio, 35-38 ms),
  `parada_abanar_borrado_2x` (o meio é o toquinho em pé com o fantasma das duas pontas em `k`).
- `olhar_abanar_seco_2x`, `olhar_abanar_borrado_2x` (pose olhando, contínuo) e `olhar_tras_abanar_2x` (vira, abana
  ~0,9 s, volta).

## Quadros pra olhar

`quadro_posicoes_m20.png`, `quadro_abanar_toque_m20.png` (ampliado + tamanho real 2x/3x, claro e escuro) e
`quadro_2x.png`.

Minha sugestão: em pé = `abanar_pe_seco` (32) ou `parada_abanar_seco_2x`; encolhido = opção A (`coluna`), que é
literalmente "seguir a coluna"; o borrão só se ele achar que dá mais velocidade.
