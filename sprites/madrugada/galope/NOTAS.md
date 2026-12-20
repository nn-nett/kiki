# Galope m20 (madrugada de 20/12): refeito do zero

Pedido do STATUS: refazer o galope começando pelas duas poses-chave. A v4 encolhia demais ("dwarfismo") e a v5
esticava demais e ficava rígida. Nada aprovado: é pra o dono escolher.

## O que tem aqui

- `poses_chave.png`: as duas poses-chave (recolhida e esticada) das duas variações, com a parada embaixo pra comparar
  o tamanho. Ampliado em cima, tamanho real 2x/3x embaixo.
- `bancada_completa.png`: os 6 quadros das duas variações, ampliado + tamanho real em fundo claro e escuro.
- `spritemap_galope_m20.png`: frames numerados com grade e régua (regra do dono).
- `galope_amplo_m20.gif`, `galope_suave_m20.gif`: prévia animada.
- `rig/`: saída do rig (normal, `_contorno`, `_esquerda`, cada pasta com `manifest.json`).
- `keys/`: o desenho de cada quadro (corpo sem a cabeça + `# head x,y`), que é a fonte editável.
- `src/`: gerador. `sh build.sh` (de dentro de `src/`) refaz as chaves, as peças e as receitas e confere
  rig == desenho.

Receitas: `sprites/anims/galope_amplo_m20.json` e `galope_suave_m20.json`. Peças: `sprites/parts/32/m20gal_{b,a}_tronco0-5`
e `m20gal_{b,a}_pernas0-5` (b = amplo, a = suave). Cabeça: a `head_run` aprovada, sem mudar nenhum pixel.

## Como foi feito

1. **Mesma cachorra.** O tronco vem coluna a coluna do tronco da pose parada (mesmo peito com a mancha clara, mesmo
   bumbum, mesmo toquinho, mesma altura de 10 linhas). O comprimento muda só tirando ou repetindo colunas lisas do
   meio. Pernas com o comprimento da parada (7-8 linhas abaixo da barriga), não curtas.
2. **Poses-chave primeiro.**
   - Recolhida (f2): costas em arco (o lombo sobe 2 px no amplo, 1 no suave), garupa desce, toquinho pra trás
     seguindo a coluna; traseiras vêm pra frente por baixo da barriga e as patas ficam a 2 col. das da frente,
     que dobram pra trás. As quatro no ar.
   - Esticada (f5): costas retas, peito 1 px acima; dianteiras esticadas pra frente, traseiras pra trás; no ar.
3. **Frames do meio, na ordem do galope de cão:** f0 dianteira de longe pousa, f1 dianteira de perto pousa (a de longe
   na ponta), f2 recolhida, f3 traseira de longe pousa, f4 traseira de perto pousa (a de longe na ponta), f5 esticada.
4. **Medidas.**

| | f0 | f1 | f2 | f3 | f4 | f5 | parada |
|---|---|---|---|---|---|---|---|
| tronco amplo (col.) | 24 | 22 | 21 | 22 | 24 | 25 | 23 |
| tronco suave (col.) | 23 | 23 | 22 | 22 | 24 | 24 | 23 |
| cabeça (px abaixo da parada) | 3 | 4 | 4 | 3 | 2 | 2 | 0 |

   - A cabeça anda no máximo 1 px por troca, em x e em y. Pescoço: cunha preta das costas até embaixo da orelha.
   - 6 quadros de 75 ms, `step_px` 2, `airborne` em f2 e f5. Quadro 36x32 (a v5 tinha 40).
   - Anti-patinação: a dianteira de longe pisa em f0 e recua 2 px em f1; a traseira de longe pisa em f3 e recua 2 px
     em f4. As de perto ficam 1 quadro no chão.

## Conferência

- Rig == desenho nos 6 quadros das duas receitas.
- `lint.py --size 36 32`: `_contorno` sem nenhum problema nas duas. Normal e `_esquerda` só com "silhueta some na
  taskbar escura" (o esperado sem contorno).
- Bancada: 0 buracos e 0 pixels soltos. Entalhes (vãos de 1 px) só entre as pernas, onde a dianteira sai do peito, na junção do toquinho e na nuca (a mesma da
  `head_run`).
- Perna de longe com a 1ª linha visível em K em todos os quadros (conferido por script). Bordas de baixo em X. Só
  cores da paleta.
- Pixels que mudam por troca: 190 a 290 (o andar muda 107 a 233). É mais que o andar, mas é galope a 75 ms.

## Dúvidas pro dono

1. Amplo ou suave? O amplo lê mais como galope (arco e esticada mais marcados). O suave é mais perto do "1-2 px" de
   variação no corpo.
2. A recolhida está boa, ou ainda parece compacta demais em tamanho real?
3. Velocidade: 75 ms por quadro. Dá pra testar 70 ou 80.
4. Na nuca aparecem 1-2 pixels X dentro do preto. São da `head_run` aprovada (o mesmo da parada e da v5). Deixo
   assim ou viram K só no galope?
5. A simulação ainda não toca quadros mais largos que 32 (`sim_page.py`). Precisa usar o `canvas` da receita pra
   testar na taskbar.
