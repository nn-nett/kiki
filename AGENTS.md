# AGENTS.md — Kiara Pixel Pal

Instruções pra qualquer agente que trabalhe neste repositório. Uma regra por linha.

## O projeto

- A Kiara é a pinscher do dono: fêmea, idosa, preta e castanha, orelhas grandes em pé, focinho grisalho, rabo de toquinho.
- O app é um pet virtual em pixel art que anda na barra de tarefas do Windows 11 (Fase 1) e depois num overlay no Android (Fase 2).
- Fase atual: Fase 0 (sprites) e Fase 1 (app desktop) em paralelo.
- Este repositório é o lugar único de tudo da Kiara: sprites, app, referências, páginas de revisão e status.

## Onde fica cada coisa

- `STATUS.md`: inventário de tudo por status, com o motivo de cada item. Ler primeiro.
- `sprites/status/<status>/<item>/`: a arte organizada por status (prévia, tira, quadros, peças separadas, `info.json`). É saída, não fonte.
- `sprites/parts/32/`: as peças fonte (matrizes `.txt`), cada uma com `@anchor`, `@socket` e `@role`.
- `sprites/anims/`: as receitas das animações (quais peças, onde, por quanto tempo).
- `sprites/tools/`: ferramentas (`rig.py` monta, `export_final.py` exporta o validado, `lint.py` confere).
- `sprites/final/`: o que o app usa. Só entra o que está validado e listado em `sprites/final/aprovadas.json`.
- `sprites/madrugada/`: animações feitas na madrugada de 20/12, com `NOTAS.md` por pasta.
- `desktop/`: o app Electron. Lê `sprites/final/`.
- `reference/`: fotos reais da Kiara. `reference/kling/`: as referências mandadas pro Kling, uma por pose.
- `docs/paginas/`: páginas de revisão salvas como HTML de arquivo único.
- `docs/historico/`: painéis e notas antigas.
- `CLAUDE.md`, `PROCESSO.md`, `CONTINUAR.md`: contexto longo e histórico de decisões.

## Regras de sprite

- Cabeça, corpo e rabo são peças separadas e independentes, sempre.
- A cabeça encaixa no socket `pescoco` do tronco (ponto 20,14 do quadro).
- O rabo encaixa atrás, no ponto 3,14, sobre o tronco sem rabo (`torso_semrabo`).
- Pernas ficam numa faixa própria, embaixo do tronco.
- Expressões (olho do piscar, boca ofegante) são remendos que caem por cima da cabeça.
- Toda sprite nova entrega as peças separadas e o quadro montado.
- Quadro de 32x32. Mais largo só se precisar (corrida até 36x32, travesseiro 44x32), com a Kiara na mesma altura.
- Fundo transparente.
- Sem anti-aliasing, sem meio-tom, sem rotação de pixels.
- Ela de lado, olhando pra direita. A esquerda sai por espelho.
- Patas no chão ficam na linha 31.
- Só as cores de `sprites/palette.json` usadas nos validados: K #17171b, X #0a0a0c, k #2e3039, T #8a4f2c, t #b3753f, D #5e3018, G #a09287, W #ddd5c9, E #4a2c1e, e #1b1820, B #ffffff, N #121214, P #d98d8d.
- Olho castanho com 1 pixel de brilho. Nada de olho azulado.
- Movimento de 1 pixel por troca de quadro.
- Só mexe o que tem motivo pra mexer.
- Rodar `python3 sprites/tools/lint.py` na versão `_contorno` antes de mostrar.

## Status

- Todo item da Kiara tem um status: validado, em andamento, falta fazer, descartado ou sem avaliação.
- Cada item aparece uma vez só, com o motivo do status em uma linha.
- Só o dono valida, vendo a sprite. Nunca marcar como validado sem a palavra dele.
- Sprite nova entra como sem avaliação.
- Pedido de ajuste do dono move o item pra em andamento.
- Nada é apagado. O que o dono descartar vai pra `sprites/status/descartado/`.
- Ao mudar um status: mover a pasta em `sprites/status/`, atualizar o `info.json` dela e a linha do item no `STATUS.md`.

## Como validar uma sprite nova

1. Criar as peças em `sprites/parts/32/` e a receita em `sprites/anims/`.
2. Montar com `python3 sprites/tools/rig.py sprites/anims/<nome>.json --parts sprites/parts/32 --out <pasta>`.
3. Rodar o lint na versão `_contorno`.
4. Mostrar ao dono ampliado, em tamanho real e com o spritemap (quadros numerados).
5. Pôr a pasta em `sprites/status/sem-avaliacao/` e a linha no `STATUS.md`.
6. Com o ok dele: mover pra `validado`, pôr em `sprites/final/aprovadas.json` e rodar `python3 sprites/tools/export_final.py`.

## Kling

- Uma imagem de referência por pose, nunca várias juntas.
- Gastar crédito do Kling só com o ok do dono, pedido a cada vez.
- Referências ficam em `reference/kling/`.

## Git

- Nada entra na `main` sem o ok do dono.
- Trabalhar numa branch e abrir pull request pra ele revisar.
- Não fazer merge do próprio pull request.
- Commits pequenos, com mensagem clara em português.

## Como falar com o dono

- Ele é iniciante em programação: explicar em palavras simples.
- Mostrar sempre a sprite, não só descrever.
- Uma pergunta por vez.
