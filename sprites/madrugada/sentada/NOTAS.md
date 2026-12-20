# Sentada (madrugada 20/12) — para o dono validar

Nada aqui está aprovado. Peças novas em `sprites/parts/32/m20sent_*.txt`, receitas em `sprites/anims/*_m20.json`,
frames do rig em `rig/` (normal, `_contorno`, `_esquerda`, cada pasta com `manifest.json`).
Conferência: `quadro_bancada_sentada_m20.png` (ampliado + tamanho real) e `spritemap_sentada_m20.png`.

## Receitas

| Receita | O que é | Quadros |
|---|---|---|
| `sentada_m20` | sentada de lado, respirando devagar (só a quina do peito 1 px) | 2 × 600 ms, loop |
| `sentada_cabeca_m20` | a mesma respiração; no meio a cabeça desce 1 px por 2 respirações e volta | 4 quadros, sequência 0,1,0,1,2,3,2,3 |
| `sentar_m20` | da parada pra sentada: a traseira desce em 3 passos | 250 / 90 / 90 / 110 / 300 ms, sem loop |
| `sentada_levantar_m20` | o contrário (sentada → parada), um pouco mais rápido | 250 / 90 / 90 / 90 / 300 ms, sem loop |
| `sentada_patinha_m20` | sentada "dando a patinha": a pata da frente de perto sobe e estica pra frente, a cabeça desce 1 px enquanto a pata fica no alto | 600 / 110 / 900 / 110 / 600 ms |

## Como foi feito

- Peito, patas da frente, pescoço e cabeça são **os mesmos da parada** (cabeça `head` no socket `pescoco` 20,14,
  mesma altura: subir 1-2 px cortaria a ponta da orelha no quadro de 32). Só a traseira muda.
- Costas em diagonal até o bumbum no chão; coxa marcada por um arco em `k` (o brilho da paleta, que já existe);
  pata de trás deitada no chão em `t` com borda `X`, patas na linha 31.
- Toquinho deitado no chão atrás do bumbum, mesmo desenho de `m20rabo_sentada` (do rabinho). As peças sentadas
  têm `@socket.rabo 5,30` pra o rabo virar peça solta depois. Na descida o toquinho acompanha a coluna
  (em pé → baixa → reto pra trás → no chão).
- Conferido: `sentar_m20` começa pixel a pixel igual à `stand` e termina igual a `sentada_m20` f0; `sentada_levantar_m20`
  faz o contrário; a patinha começa e termina na sentada. Sem buraco nem pixel solto. Cabeça só mexe 1 px por troca.
  Lint dos 5 `_contorno`: 0 erros, 0 avisos.
- O piscar (`olho_meio`/`olho_fechado`) cai na cabeça sentada sem mudança (é a mesma `head`, socket `olho`).
- Rascunhos (geram as peças) em `fonte/`; usam caminhos de `/tmp`, são só registro.

## Dúvidas pro dono

1. A respiração muda só 2 px (bem sutil, como pedido). Em tamanho real quase não se vê: quer um pouco mais (peito em 2 linhas)?
2. O arco cinza-azulado (`k`) que marca a coxa: fica, ou prefere a coxa toda preta como o resto do corpo?
3. A cabeça desce 1 px ("inclinar") em `sentada_cabeca_m20` e na patinha: era isso, ou quer a cabeça mais pra cima/pra trás?
4. Entalhe aceito: o vãozinho de 1 px na nuca quando a cabeça desce (18,10) é o mesmo do latido aprovado.
