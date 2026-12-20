# Status da Kiara

Painel único do que existe, por status. Atualizado em 20/12/2026.

- Cada item tem uma pasta em `sprites/status/<status>/<item>/` com `previa.gif`, `tira.png`, `quadros/` e, quando vem de receita, `pecas/cabeca`, `pecas/corpo`, `pecas/rabo` (e `pecas/objeto`) quadro a quadro. O `info.json` da pasta diz a receita, os tempos, as peças e o motivo do status.
- `sprites/status/` é só saída. As fontes continuam em `sprites/parts/32/` e `sprites/anims/`, e o app lê `sprites/final/`.
- Página com tudo: `docs/paginas/kiara-tudo-dos-sprites.html` (arquivo único) e https://claude.ai/artifact/R7xMeGBwRmG56t8aYw9BVp
- Como mudar um status: ver `AGENTS.md`, seção "Status".

| Status | Itens |
|---|---|
| ✅ Validado | 12 |
| 🟠 Em andamento | 4 |
| 🔴 Falta fazer | 21 |
| ⚫ Descartado | 26 |
| 🔵 Sem avaliação | 43 |

## ✅ Validado

Aprovado pelo dono, vendo. Os que já estão no app ficam em `sprites/final/`; os aprovados em 20/12 ainda não entraram lá.

| Item | Motivo | Pasta |
|---|---|---|
| Parada (pose base) | Pose base aprovada, já no app. | `validado/parada-pose-base` |
| Andando, trote B | Aprovado em 15/10 ("o trote b tá ótimo"). É o andar que o app usa hoje. | `validado/andando-trote-b` |
| Andando (andar oficial de 20/12) | Você aprovou em 20/12 como andar oficial. Foi feito no chat e ainda não está no repositório nem no app. | `validado/andando-andar-oficial-de-20-12` |
| Latindo com tranco | Aprovado ("o latido com tranco tá perfeito"), já no app. | `validado/latindo-com-tranco` |
| Piscando | Aprovado em 15/10. O olho fechado é um remendo que cai por cima de qualquer cabeça. | `validado/piscando` |
| Ofegante parada | Validado em 15/10 e no app. Você pediu outra respiração; as opções estão em "Sem avaliação". | `validado/ofegante-parada` |
| Andando ofegante | Aprovado em 15/10 ("andando tá ok, perfeito"). No app é o andar com a boca ofegante por cima, cada um no seu ritmo; aqui, a prévia da receita. | `validado/andando-ofegante` |
| Olhar pra trás com a patinha | Aprovado em 19/12 ("tá perfeito"), já em sprites/final. | `validado/olhar-pra-tras-com-a-patinha` |
| Levantar (de deitada até parada) | Você aprovou em 20/12. Ainda não entrou em sprites/final. | `validado/levantar-de-deitada-ate-parada` |
| Piscar com sono | Você aprovou em 20/12. Ainda não entrou em sprites/final. | `validado/piscar-com-sono` |
| Rabinho encolhido | Você aprovou em 20/12: o toquinho segue a linha das costas, sem subir. | `validado/rabinho-encolhido` |
| Deitada encolhida, olhando pra frente | Você aprovou com o ajuste: respira subindo 1 pixel inteiro, sem cinza. Feita no chat, não está no repositório. | `validado/deitada-encolhida-olhando-pra-frente` |

## 🟠 Em andamento

Aprovado com ajuste pedido, esperando confirmação ou na fila.

| Item | Motivo | Pasta |
|---|---|---|
| Espreguiçar | Aprovado, menos o último quadro: o fim tem que ser a posição mais espreguiçada (frente esticada, peito baixo, bumbum alto). | `em-andamento/espreguicar` |
| Andando com rabinho em pé | Falta você confirmar se é o "rabo em pé pra trás" que você gostou. | `em-andamento/andando-com-rabinho-em-pe` |
| Respiração ofegante em resolução dobrada | Aprovada em 19/12, mas é 64x64 e o projeto é "só 32": falta decidir como entra no app. | `em-andamento/respiracao-ofegante-em-resolucao-dobrada` |
| Vídeo da deitada no Kling | Aprovado por 20 créditos, esperando sair da fila. Saldo: cerca de 30 créditos. | `em-andamento/video-da-deitada-no-kling` |

## 🔴 Falta fazer

O app e a lista de sprites pedem e ainda não há desenho bom. As tentativas de correndo feitas à mão ficam aqui como referência.

| Item | Motivo | Pasta |
|---|---|---|
| Correndo ou trotando | O correndo feito à mão ficou ruim e a folha do Kling foi descartada. Precisa de um novo, no estilo do andar aprovado. | `falta-fazer/correndo-ou-trotando` |
| Comendo, com o potinho | Sem arte. O potinho é bege-pedra (ração) com uma vasilha escura de água, como na foto do perfil. | `falta-fazer/comendo-com-o-potinho` |
| Câmera noturna | Sem arte. Silhueta escura com os olhos brancos brilhando, como nas fotos da câmera. | `falta-fazer/camera-noturna` |
| Passeio de coleira | Sem arte. Peitoral teal e guia preta e amarela na diagonal. | `falta-fazer/passeio-de-coleira` |
| Fazendo cocô, e o cocô | Sem arte. O cocô é um objeto de uns 8x8 com brilho de "fresquinho". | `falta-fazer/fazendo-coco-e-o-coco` |
| Suéter listrado | Sem arte. Suéter preto com listras brancas por cima do corpo, sem pegar na cabeça. | `falta-fazer/sueter-listrado` |
| Transições entre estados | Sem arte. Pedidas em 14/10: parada → andando, andando → parada, parada → latindo, 1 a 3 quadros cada. | `falta-fazer/transicoes-entre-estados` |
| Meia-volta no app | O app hoje só espelha a Kiara quando ela muda de lado. A meia-volta desenhada (em "Sem avaliação") ainda não foi avaliada. | `falta-fazer/meia-volta-no-app` |
| Correndo, tentativa: Galope amplo (20/12) | Feito à mão; o correndo feito à mão ficou ruim (você, 20/12). Serve de referência pro novo. | `falta-fazer/correndo-tentativa-galope-amplo-20-12` |
| Correndo, tentativa: Galope suave (20/12) | Feito à mão; o correndo feito à mão ficou ruim (você, 20/12). Serve de referência pro novo. | `falta-fazer/correndo-tentativa-galope-suave-20-12` |
| Correndo, tentativa: Galope v5 | Feito à mão; o correndo feito à mão ficou ruim (você, 20/12). Serve de referência pro novo. | `falta-fazer/correndo-tentativa-galope-v5` |
| Correndo, tentativa: Galope v5, pescoço +2 | Feito à mão; o correndo feito à mão ficou ruim (você, 20/12). Serve de referência pro novo. | `falta-fazer/correndo-tentativa-galope-v5-pescoco-2` |
| Correndo, tentativa: Galope v5, pescoço +4 | Feito à mão; o correndo feito à mão ficou ruim (você, 20/12). Serve de referência pro novo. | `falta-fazer/correndo-tentativa-galope-v5-pescoco-4` |
| Correndo, tentativa: Corrida v4 | Feito à mão; o correndo feito à mão ficou ruim (você, 20/12). Serve de referência pro novo. | `falta-fazer/correndo-tentativa-corrida-v4` |
| Correndo, tentativa: Corrida v4, pescoço +2 | Feito à mão; o correndo feito à mão ficou ruim (você, 20/12). Serve de referência pro novo. | `falta-fazer/correndo-tentativa-corrida-v4-pescoco-2` |
| Correndo, tentativa: Corrida v4, pescoço +4 | Feito à mão; o correndo feito à mão ficou ruim (você, 20/12). Serve de referência pro novo. | `falta-fazer/correndo-tentativa-corrida-v4-pescoco-4` |
| Correndo, tentativa: Corrida v4, corpo +3 | Feito à mão; o correndo feito à mão ficou ruim (você, 20/12). Serve de referência pro novo. | `falta-fazer/correndo-tentativa-corrida-v4-corpo-3` |
| Correndo, tentativa: Corrida v4, corpo +4 | Feito à mão; o correndo feito à mão ficou ruim (você, 20/12). Serve de referência pro novo. | `falta-fazer/correndo-tentativa-corrida-v4-corpo-4` |
| Correndo, tentativa: Corrida v4, cabeça mais baixa A | Feito à mão; o correndo feito à mão ficou ruim (você, 20/12). Serve de referência pro novo. | `falta-fazer/correndo-tentativa-corrida-v4-cabeca-mais-baixa-a` |
| Correndo, tentativa: Corrida v4, cabeça mais baixa B | Feito à mão; o correndo feito à mão ficou ruim (você, 20/12). Serve de referência pro novo. | `falta-fazer/correndo-tentativa-corrida-v4-cabeca-mais-baixa-b` |
| Correndo, tentativa: Corrida v3 com a cabeça de corrida | Feito à mão; o correndo feito à mão ficou ruim (você, 20/12). Serve de referência pro novo. | `falta-fazer/correndo-tentativa-corrida-v3-com-a-cabeca-de-corrida` |

## ⚫ Descartado

O dono decidiu não usar, ou foi trocado por outra versão.

| Item | Motivo | Pasta |
|---|---|---|
| Dormindo enrolada de frente | Você decidiu não usar. | `descartado/dormindo-enrolada-de-frente` |
| Folha trotando e galopando do Kling | Descartada por você. | `descartado/folha-trotando-e-galopando-do-kling` |
| Andar só com as patinhas | Substituído: reprovado. | `descartado/andar-so-com-as-patinhas` |
| Trote A | Substituído: ficou o trote B. | `descartado/trote-a` |
| Latido sem tranco | Substituído: ficou o com tranco. | `descartado/latido-sem-tranco` |
| Latido com "AU!" escrito | Substituído: ficou o com tranco. | `descartado/latido-com-au-escrito` |
| Ofegante, língua A (antiga) | Substituído: virou o ofegante validado. | `descartado/ofegante-lingua-a-antiga` |
| Ofegante, língua B | Substituído: ficou a língua A. | `descartado/ofegante-lingua-b` |
| Andando ofegante W1 | Substituído: ficou a composição. | `descartado/andando-ofegante-w1` |
| Andando ofegante W2 | Substituído: ficou a composição. | `descartado/andando-ofegante-w2` |
| Andando ofegante W3 | Substituído: ficou a composição. | `descartado/andando-ofegante-w3` |
| Parada com cabeça solta | Substituído: é a parada, só montada em peças. | `descartado/parada-com-cabeca-solta` |
| Abanar (rascunho de 19/12) | Substituído: refeito na madrugada. | `descartado/abanar-rascunho-de-19-12` |
| Olhar pra trás com rabo (rascunho de 19/12) | Substituído: refeito na madrugada. | `descartado/olhar-pra-tras-com-rabo-rascunho-de-19-12` |
| Olhar pra trás, rodada 5 | Substituído: trocado pelo olhar pra trás com a patinha (19/12). | `descartado/olhar-pra-tras-rodada-5` |
| Olhar pra trás, rodada 1 | Substituído: rodada antiga. | `descartado/olhar-pra-tras-rodada-1` |
| Olhar pra trás, rodada 2 | Substituído: rodada antiga. | `descartado/olhar-pra-tras-rodada-2` |
| Olhar pra trás, rodada 3 | Substituído: rodada antiga. | `descartado/olhar-pra-tras-rodada-3` |
| Olhar pra trás, rodada 4a | Substituído: rodada antiga. | `descartado/olhar-pra-tras-rodada-4a` |
| Olhar pra trás, rodada 4b | Substituído: rodada antiga. | `descartado/olhar-pra-tras-rodada-4b` |
| Meia-volta, rodada 1 | Substituído: rodada antiga. | `descartado/meia-volta-rodada-1` |
| Meia-volta, rodada 2 | Substituído: rodada antiga. | `descartado/meia-volta-rodada-2` |
| Meia-volta, rodada 3 | Substituído: rodada antiga. | `descartado/meia-volta-rodada-3` |
| Meia-volta, rodada 4a | Substituído: rodada antiga. | `descartado/meia-volta-rodada-4a` |
| Meia-volta, rodada 4b | Substituído: rodada antiga. | `descartado/meia-volta-rodada-4b` |
| Olhar pra você, rodada 4 | Substituído: rodada antiga. | `descartado/olhar-pra-voce-rodada-4` |

## 🔵 Sem avaliação

Está no repositório, mas o dono ainda não avaliou.

| Item | Motivo | Pasta |
|---|---|---|
| Deitar | Parada até deitada dormindo, 8 quadros. | `sem-avaliacao/deitar` |
| Piscar com sono, deitada | O piscar com sono com ela deitada de cabeça erguida. | `sem-avaliacao/piscar-com-sono-deitada` |
| Dormindo de barriga, respirando (2 quadros) | Só as costas sobem 1 px. | `sem-avaliacao/dormindo-de-barriga-respirando-2-quadros` |
| Dormindo de barriga, respirando (3 quadros) | Inspira num passo e solta em dois. | `sem-avaliacao/dormindo-de-barriga-respirando-3-quadros` |
| Dormindo no travesseiro, respirando (2 quadros) | Quadro 44x32. | `sem-avaliacao/dormindo-no-travesseiro-respirando-2-quadros` |
| Dormindo no travesseiro, respirando (3 quadros) | Quadro 44x32. | `sem-avaliacao/dormindo-no-travesseiro-respirando-3-quadros` |
| Bocejar | Só troca a cabeça; cai por cima de qualquer corpo. | `sem-avaliacao/bocejar` |
| Sentar | Parada até sentada, a traseira desce em 3 passos. | `sem-avaliacao/sentar` |
| Sentada respirando | Respiração bem sutil, só a quina do peito. | `sem-avaliacao/sentada-respirando` |
| Sentada, inclinando a cabeça | A cabeça desce 1 px por duas respirações. | `sem-avaliacao/sentada-inclinando-a-cabeca` |
| Sentada dando a patinha | A pata da frente sobe e estica. | `sem-avaliacao/sentada-dando-a-patinha` |
| Levantar da sentada | O sentar ao contrário. | `sem-avaliacao/levantar-da-sentada` |
| Farejar o chão, parada | A cabeça desce até o chão, fareja 4 vezes e volta. | `sem-avaliacao/farejar-o-chao-parada` |
| Farejar andando | O trote B com a cabeça baixa. | `sem-avaliacao/farejar-andando` |
| Coçar a orelha (em pé) | Em 3 patas, porque não havia sentada aprovada. | `sem-avaliacao/cocar-a-orelha-em-pe` |
| Sacudir | Cabeça balança, orelhas trocam de lado, corpo vai e volta 1 px. | `sem-avaliacao/sacudir` |
| Pulinho | Quadro 40x32, anda 8 px no pulo. | `sem-avaliacao/pulinho` |
| Rabinho em pé, parada | Posição-base do toquinho na parada. | `sem-avaliacao/rabinho-em-pe-parada` |
| Rabinho em pé, olhando pra trás | Posição-base do toquinho olhando pra trás. | `sem-avaliacao/rabinho-em-pe-olhando-pra-tras` |
| Rabinho encolhido caído | Segue a coluna e cai pra trás. A opção que segue a coluna sem cair foi a aprovada. | `sem-avaliacao/rabinho-encolhido-caido` |
| Abanando em pé, seco | 2 quadros de 50 ms. Foi a sugestão da madrugada. | `sem-avaliacao/abanando-em-pe-seco` |
| Abanando em pé, com o meio | Lado, meio, outro lado, meio. | `sem-avaliacao/abanando-em-pe-com-o-meio` |
| Abanando em pé, borrado | O quadro do meio com a ponta mais clara. | `sem-avaliacao/abanando-em-pe-borrado` |
| Olhando pra trás e abanando, seco | Só a pose olhando, abanando sem parar. | `sem-avaliacao/olhando-pra-tras-e-abanando-seco` |
| Olhando pra trás e abanando, borrado | Igual, com o borrão leve. | `sem-avaliacao/olhando-pra-tras-e-abanando-borrado` |
| Olha pra trás, abana e volta | Mesma ida e volta do olhar pra trás aprovado. | `sem-avaliacao/olha-pra-tras-abana-e-volta` |
| Andando com o rabinho parado | O toquinho não acompanha o balanço do corpo. | `sem-avaliacao/andando-com-o-rabinho-parado` |
| Reação ao toque | Agacha, pulinho de 1 px, pousa e abana. | `sem-avaliacao/reacao-ao-toque` |
| Abanando em pé, seco (resolução dobrada) | Toquinho girando na base, em 64x64. | `sem-avaliacao/abanando-em-pe-seco-resolucao-dobrada` |
| Abanando em pé, com o meio (resolução dobrada) | Toquinho girando na base, em 64x64. | `sem-avaliacao/abanando-em-pe-com-o-meio-resolucao-dobrada` |
| Abanando em pé, borrado (resolução dobrada) | Toquinho girando na base, em 64x64. | `sem-avaliacao/abanando-em-pe-borrado-resolucao-dobrada` |
| Olhando pra trás e abanando, seco (resolução dobrada) | Toquinho girando na base, em 64x64. | `sem-avaliacao/olhando-pra-tras-e-abanando-seco-resolucao-dobrada` |
| Olhando pra trás e abanando, borrado (resolução dobrada) | Toquinho girando na base, em 64x64. | `sem-avaliacao/olhando-pra-tras-e-abanando-borrado-resolucao-dobrada` |
| Olha pra trás, abana e volta (resolução dobrada) | Toquinho girando na base, em 64x64. | `sem-avaliacao/olha-pra-tras-abana-e-volta-resolucao-dobrada` |
| Meia-volta (rodada 5) | Começa na parada e termina virada pro outro lado. Esperando sua avaliação desde 11/11. | `sem-avaliacao/meia-volta-rodada-5` |
| Olhar pra você (rodada 5) | Vira a cabeça de frente, pisca com os dois olhos e volta. Ideia pra reação ao mouse. | `sem-avaliacao/olhar-pra-voce-rodada-5` |
| Ofegante parada, opção A2 | A barriga toda estufa. | `sem-avaliacao/ofegante-parada-opcao-a2` |
| Ofegante parada, opção meio-termo | Peito e metade da barriga. Era a sugestão. | `sem-avaliacao/ofegante-parada-opcao-meio-termo` |
| Ofegante parada, opção A3 | Só o peito. | `sem-avaliacao/ofegante-parada-opcao-a3` |
| Dormindo de barriga (A) | Opção de pose dormindo, quadro parado. | `sem-avaliacao/dormindo-de-barriga-a` |
| Dormindo enrolada de lado (B) | Opção de pose dormindo, quadro parado. | `sem-avaliacao/dormindo-enrolada-de-lado-b` |
| Dormindo apoiada no travesseiro (C) | Quadro 44x32. | `sem-avaliacao/dormindo-apoiada-no-travesseiro-c` |
| Dormindo em cima do travesseiro (D) | Quadro 44x32. Era a sugestão. | `sem-avaliacao/dormindo-em-cima-do-travesseiro-d` |

## Histórico

- Painel anterior (até 19/12): `docs/historico/STATUS-2026-12-19.md`.
- Notas da madrugada de 20/12: `sprites/madrugada/*/NOTAS.md`.
