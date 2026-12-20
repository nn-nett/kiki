# Kiara Pixel Pal 🐕

**Leia primeiro `AGENTS.md` (regras) e `STATUS.md` (tudo por status, desde 20/12/2026).** O painel antigo foi pra `docs/historico/STATUS-2026-12-19.md`.

Mascote virtual em pixel art da Kiara — Pinscher fêmea, 12 anos, pelagem preta
com marcações castanhas (tan), orelhas em pé, porte pequeno. **Detalhe essencial:
pelos grisalhos/brancos no focinho, ao redor dos olhos e espalhados pelo rosto**
(ela é idosa). Vive na taskbar do Windows 11 e num overlay no Android.

**Como trabalhamos (regras, papéis Opus/Sonnet/Haiku, ciclo sprite → app, GitHub): leia `PROCESSO.md`.**

## Começando uma sessão nova (leia primeiro)

- **`STATUS.md`**: painel do que está ✅ validado (em `sprites/final/`, com `"status": "VALIDADO"` em
  `aprovadas.json`), do que ⏳ falta o dono validar (com link, arquivos e sugestão) e do que 🔲 não começou.
- **`CONTINUAR.md`**: método de trabalho (multi-agentes), regras do dono, páginas publicadas e como republicar,
  comandos e lições técnicas.
- Skills do projeto: **`rodada-animacao`** (rodada de animação nova/refeita, com o briefing do desenhista) e
  **`ajuste-sprite`** (ajuste fino de pixels).
- Prompt pronto pra abrir a próxima sessão: `prompts/proxima_sessao_sprites.md`.

## Sprites prontos pra implementação (leia primeiro se for mexer no app)

O dono vai implementar o app (Fase 1) em outra sessão com o que já está aprovado; a Fase 0
(sprites) continua em paralelo e os novos aprovados entram no mesmo lugar, no mesmo formato.

- **Tudo pronto fica em `sprites/final/`** — guia completo em **`sprites/final/README.md`**
  (formato do JSON, `step_px`, variantes, regras de desenho na tela).
  - `kiara-sprites.png` (folha 32x32 por célula) + `kiara-sprites.json` (frames, durações, loop, passo).
  - `frames/<anim>/` com os PNGs soltos.
- **Aprovadas hoje:** `parada`, `andando` (trote, 1 px/frame), `latindo` (com tranco), `piscando` e
  `ofegante` (parada; em revisão). Cada uma em 4 versões: normal, `_esquerda`, `_contorno` (taskbar escura)
  e `_contorno_esquerda`. **Expressões soltas** em `final/expressoes/` pra tocar por cima de qualquer corpo,
  cada uma no seu relógio: piscar (`olho` por frame) e boca ofegante (`boca` por frame).
  **`andando_ofegante` é uma composição** (`andando` + boca ofegante em relógios separados, aprovada em 15/10:
  "andando tá ok, perfeito"); não tem mais frames próprios — ver o README.
- **Ver tudo animado:** Galeria https://claude.ai/artifact/Cg5sdrUGvrXio7Wn9rx6oe (com spritemap: todos os
  frames numerados, grade e régua de coordenadas, toque pra ampliar; e o "Montador por camadas")
- **Componentizado (15/10, pedido do dono):** `final/camadas/` + `camadas` no JSON: corpo sem cabeça por frame
  (com `pescoco`), cabeças soltas (normal, latido 1/2, ofegante 1/2, com `ancora` e `olho`) e expressões de cabeça
  (latir, ofegante) pra pôr em qualquer corpo; o olho do piscar cai em qualquer cabeça. Três relógios
  independentes (corpo, cabeça, piscar). `tools/export_camadas.py` gera e confere contra os 80 frames finais.
- **Taskbar do dono fica EM CIMA da tela**: ela pisa na fronteira entre a taskbar e as janelas (patas na borda de
  baixo da taskbar, corpo dentro dela). A 2x ela (64 px) é mais alta que a taskbar de 48 px (escala 100%): decidir
  o tamanho na Fase 1. Simulação já tem "Taskbar em cima" (padrão).
- **Comportamento de referência:** simulação https://claude.ai/artifact/GmRRzGRh512wQHAbToic6Y
  (`sprites/tools/sim_template.html`, objeto `BRAIN`).
- **Ainda não aprovados** (não usar como final): olhar pro outro lado (rodada 5), correndo, dormindo (+ travesseiro),
  transições; o `ofegante` parado está sendo refeito (o dono escolhe entre A2, meio-termo e A3). Ver `STATUS.md`.
- Pra regenerar os finais: `python3 sprites/tools/export_final.py` (lê `sprites/final/aprovadas.json`).

## Estado do projeto

- **Fase atual: Fase 0 — Sprites** (em andamento, nova tentativa — ver `sprites/PLANO.md`)
  **e Fase 1 — Desktop em paralelo** (liberada pelo dono em 14/10/2026). App Electron em `desktop/`
  (ver `desktop/README.md`), branch `main` (junta app + sprites desde 16/12/2026).
  **15/10 (prompt `prompts/app_animacoes_compostas.md`):** desenho **por camadas** (`renderer/compose.js`:
  corpo → cabeça → olho → contorno → espelho; teste `npm test` confere os 80 quadros com a folha, 100%
  iguais) e cérebro de **dois níveis + piscar** (`BRAIN` em `renderer/kiara.js`): corpo parada/andando/
  latindo/ofegante, cabeça por cima (latir 1-2x, ofegante enquanto cansada), piscar sempre. Combinações:
  latir andando, ofegante andando, piscar latindo etc. **Cansaço** no lugar da corrida (20 s de caminhada
  somados → ofegante 3-6 s). **Barra em cima** (como o dono usa): patas na borda de baixo da barra,
  tamanho automático que cabe na barra (`layout.js`, testado). Demo no navegador `desktop/demo/`.
  Corrida e dormir NÃO entram até serem aprovados. **Falta o dono testar no Windows** e aprovar o ritmo;
  depois disso a simulação (`sim_template.html`) precisa ganhar o mesmo cérebro.
- Fotos reais em `./reference/` (16 fotos, incluindo perfil com o potinho, incluindo câmera noturna, peitoral teal,
  suéter listrado, dormindo enrolada, deitada lambendo e de cima com bandana vermelha)
- Paleta v2 em `sprites/palette.json` — cores extraídas das fotos por amostragem.
- **Rabo confirmado: toquinho curto, preto, reto ou pra cima** (foto da bandana).
  Abanar = toquinho mexe 1px + bumbum balança.
- **Tamanho único: 32x32** (~11 cores da cachorra: X K k D T t G W E B N; objetos têm cores próprias).
  Poses com objeto (travesseiro) usam quadro mais largo (44x32). O dono descartou o 64
  e achou o 16 e o 8 fracos ("só 32"). Ampliado 2x quando precisar de mais tamanho.
- **Contorno grisalho (G)**: aprovado, mas o dono pediu pra trabalhar **sem contorno por
  enquanto** (previews e revisões sem borda). Continua disponível por filtro
  (`filters.py outline color=G`) pra saída final.
- **Pose base: em pé, de lado** (substitui a sentada).
- **Pose base APROVADA: `sprites/base/kiara_32.txt`** (e `_contorno.png`). Caminho:
  rascunho C2 (Canva) → retoque mínimo → olho castanho → testa preta → sobrancelha
  cinza na ponta (opção 3) → buracos fechados. Histórico em `sprites/candidates/base/`.
- No app, a janela deve andar ~1px do sprite por frame (as patas plantadas recuam
  1px/frame) pra não patinar; esquerda por espelho.
- Potinho (da foto `reference/kiki_perfil_potinho.jpg`): ração num pote baixo de cerâmica
  bege-claro (pedra) e água numa vasilha escura (berinjela) — a paleta ainda está
  terracota e precisa ser ajustada na etapa "comendo".
- **Proporção P1 aprovada** (pernas +1 px, corpo +2 px; `tools/proportion.py`): já
  aplicada em `sprites/base/kiara_32.txt` e nas peças `sprites/parts/32/`.
- Andar refeito com a perna inteira articulada (dianteira: ombro, cotovelo, pata;
  traseira: glúteo, joelho/jarrete, pata), sobre a P1: trote A (4 frames, `walk_a.json`)
  e trote B (6 frames de 100 ms, `walk_b.json`, preferido pelo juiz Haiku). **O dono
  gostou do trote B** ("o trote b tá ótimo"). O `walk.json` antigo (só patinhas) foi reprovado.
- Barriga (pedidos do dono): **2 px mais funda**, toda preta, reta, com borda X embaixo
  (como as pernas), nas faixas de pernas (`legs_base`, `legs_trotB0-5`) e na pose base.
  A pele mais clara no ventre (cor `p`) foi reprovada e saiu da paleta; a curva junto da
  coxa deixava um buraco e foi fechada. Histórico em `sprites/candidates/barriga/`.
- Ajustes finos (`sprites/candidates/ajustes/`): peito 1 px mais fundo e com a frente
  maior (a barriga tinha ficado maior que o peito); orelha direita sem o pixel solto na
  ponta e com borda dos dois lados (opção B; a A, mais fina, ficou no quadro); castanho
  do alto da pata de trás de longe virou preto (fica atrás da barriga).
- **Toquinho APROVADO: 1 px mais alto** (opção r1, 3 px de altura; "agora sim o rabinho
  tá perfeito"), já em `parts/32/upper.txt` e na pose base. Outras opções em
  `sprites/candidates/rabo/`.
- **Andando APROVADO** ("já temos frames pra Kiki andando"): trote B (`anims/walk_b.json`)
  com P1, barriga +2 px, peito mais fundo, rabinho +1 px. Previews em `sprites/previews/andando/`.
- **Arquivos finais aprovados em `sprites/final/`**: a lista `aprovadas.json` diz quais
  receitas estão aprovadas; `python3 sprites/tools/export_final.py` gera `final/frames/<anim>/`
  (normal, esquerda, contorno, contorno_esquerda) e `final/kiara-sprites.png/.json` (células
  32x32, durações, loop, `step_px` = px do sprite que a janela anda por frame, frames no ar).
  Hoje: parada, andando, latindo, piscando, ofegante, andando_ofegante (+ remendos do piscar em
  `final/expressoes/`). Aprovou uma animação nova → adicionar em `aprovadas.json` e rodar.
- **Cabeça separada** (pro latido e futuras expressões): `head.txt` (linhas 0-14, cols 16-31,
  `@anchor 4,14`) + `torso.txt` (`@socket.pescoco 20,14`, com toco do pescoço escondido). `stand_head`
  = `stand` pixel a pixel. Pra migrar uma receita: `upper` → `torso` e `head` com
  `attach: "torso.pescoco"`. A cabeça tem `@role cabeca` (o suéter não pega nela).
- **Galeria da Kiara (tudo o que já foi aprovado): https://claude.ai/artifact/Cg5sdrUGvrXio7Wn9rx6oe**
  — pedido do dono: mostrar sempre, "pra garantirmos que não estamos perdendo as coisas". Lê só os
  arquivos finais (`final/kiara-sprites.png/.json` + `aprovadas.json`) e o checklist deste arquivo.
  `export_final.py` refaz `sprites/final/galeria.html` (`tools/gallery.py`); depois de cada aprovação,
  republicar o artifact com esse mesmo arquivo e mandar o link pro dono.
- Página animada de comparação: https://claude.ai/artifact/8mDaYnhGo8hGKTrh5hvmm1 (hoje: correndo, com as 3
  opções de pescoço; cópia em `sprites/previews/correndo/kiara_correndo.html`).
- **Regra do dono: tudo o que for mostrado vai com o spritemap junto** ("pra eu clicar, expandir e dar
  print, talvez até no frame que tenho que atualizar"): `tools/spritemap.py` (frames numerados f0, f1…,
  duração, grade de pixel, régua de 4 em 4 com as coordenadas do quadro). O `page.py` e a galeria já
  embutem com "toque pra ampliar"; `page.py --mapa arquivo.png` grava o PNG pra mandar junto.
- **Simulação "Kiara na taskbar"** (pedido do dono: andando e latindo ao acaso):
  https://claude.ai/artifact/GmRRzGRh512wQHAbToic6Y — `tools/sim_page.py` + `sim_template.html`
  (cópia em `sprites/previews/simulacao/`). Monta os frames por camadas (pernas, tronco,
  cabeça; conferido pixel a pixel contra o rig), então ela late andando sem frames novos.
  O "cérebro" (estados, chances e tempos) é um rascunho pra Fase 1. Usa as animações aprovadas e,
  com caixa pra desligar: a corrida (ainda em teste, `sim_page.py --run run`), o ofegante (depois de
  correr: parada ofegante ou andando ofegante) e o piscar (sozinho a cada 2,5-7 s, por cima de qualquer
  estado; o remendo cai em `eyePos[cabeça][olho]`). Tudo conferido pixel a pixel.

### Observações de anatomia (das fotos)

- Orelhas MUITO grandes, pontudas e abertas (quase de morcego) — marca registrada.
- Focinho fino; grisalho denso no focinho, queixo, sobrancelhas e ao redor dos
  olhos; pelos brancos salpicados pela cabeça.
- Tan: bochechas, sobrancelhas (pontinhos), garganta, peito (com mancha clara
  cremosa no centro), pernas e patas.
- Peito de frente (fotos `kiki_frente_*`): garganta castanha, babador grisalho embaixo, duas marcas castanhas
  descendo dos ombros em V e a mancha clara no esterno, no bico do V.
- Olhos castanhos (o dono corrigiu: nada de catarata/névoa azulada; o azulado das
  fotos é reflexo). Cor E #4a2c1e com 1 pixel de brilho B.
- Corpo compacto e robusto, pernas finas.
- Usa às vezes bandana/coleira vermelha (fotos), peitoral teal no passeio.

## Próximos passos (to-dos do dono)

- **Análise das animações aprovadas** em `sprites/ANALISE.md` (pedido do dono, 15/10): o que têm em comum (tudo
  em 1 px, só mexe o que tem motivo, mesma cachorra sempre, preparação → pico → volta, relógios separados) e as
  receitas replicáveis (remendo + âncora, troca de cabeça, ciclo de pernas, respiração de 1 px, rabo como peça).
  Ler antes de começar uma animação nova.
  **Reanálise geral (11/11)** no fim do mesmo arquivo: aprovadas continuam de pé; galope precisa ser refeito a partir de
  duas poses-chave (v4 encolhe demais, v5 estica demais e fica rígida); as três opções do ofegante parado são iguais em
  tamanho real; e cinco regras de trabalho novas (decidir em tamanho real, vista intermediária = híbrido das pontas
  aprovadas, posição por medida, mesma marca em todas as vistas, poses-chave primeiro).

- **Desafio "olhar pro outro lado"** (pedido do dono, 15/10: "ela vai girar a cabeça, o pescoço faz o movimento com
  um pouco do peito, a pata do lado oposto sobe"): rascunho pra escolha em https://claude.ai/artifact/3UZmRxjPuafFXo6uhw1674
  (cópia em `sprites/previews/virar/`). A) olhar pra trás (`anims/virar_A.json`, 6 frames, pico 0,7 s) e B) meia-volta
  passando de frente (`anims/virar_B.json`, 7 frames, começa em `parada` e termina em `parada_esquerda`). Peças
  `parts/32/*virar*` (cabeça de frente nova = identidade), raciocínio em `parts/32/virar_log.md` (a pata que sobe é a
  da frente de fora da curva, a "de longe"). O piscar não tem remendo pras cabeças novas (olho = null no virar).
  Rodada 2 (15/10, dono: "a pata que levanta é a outra da frente, na parada"; "quando ela girar o corpo todo, as
  patas todas colaboram, não só uma"): `anims/virar_A2.json` (sobe a pata da frente de perto) e `virar_B2.json`
  (8 frames, as quatro patas dão passinhos de 1 px durante a meia-volta); peças `legs_virar2*`. Na mesma prévia.
  Rodada 3 (15/10, com as fotos de frente `reference/kiki_frente_*.jpg` que o dono mandou): cara de frente refeita
  (`head_virar_frente2`, `head_virar34_2`/`_esq2`, `torso_virar_frente2`): orelhas escuras por dentro (D, ponta K,
  base t), ponto grisalho na testa, peito de frente com faixa tan sob o queixo, centro grisalho e laterais tan.
  Receitas `virar_A3`/`virar_B3` (= A2/B2 com as peças novas). Antes/depois em `sprites/previews/virar/quadro_rodada3.png`.
  A cabeça de frente tem dois olhos (`@socket.olho` 4,9 e `olho2` 9,9): o export do piscar ainda só põe um olho por
  cabeça. Dúvida pro dono: escurecer também o dentro da orelha de perfil (hoje castanho, aprovado)?
  Rodada 4 (16/10, dono: "B3 f1 e f4 estão esquisitos, A3 f1 e f5 também" = todos os frames da cabeça 3/4; gostou do
  A3 f4 = corpo de perfil + cabeça de frente; "no de frente só precisa deixar o peito mais fiel e melhorar a pata"):
  3/4 nova derivada da `head_virar_frente2` (`head_virar34_3a` focinho +1 px, `_3b` +2 px, com `_esq`), peito de frente
  pelas fotos (`torso_virar_frente3`, `torso_virar34_3`/`_esq3`: babador G, dois triângulos t, 1 px W no esterno),
  patas de frente retas com pezinho redondo (`legs_virar_frente3*`). Receitas `virar_A4a/b`, `virar_B4a/b` e a nova
  **`olhar_voce`** (cabeça vira pra frente, segura 1,5 s, pisca nos dois olhos com remendos em `olho` e `olho2`, volta;
  ideia pra reação ao mouse/clique). Quadros em `sprites/previews/virar/quadro_rodada4_*.png`; log seção 9.
  **Rodada 5 (11/11, dono: "dá uma reanalisada em tudo e faz essa última animação" com o modelo novo): redesenhada na
  sessão principal, pra aprovação.** Receitas `virar_B5` (meia-volta), `virar_A5` (olhar pra trás, pico = 3/4 do outro
  lado por cima do ombro, não mais o perfil espelhado) e `olhar_voce5` (piscada de frente com um remendo só pros dois
  olhos: `olho_frente_meio`/`olho_frente_fechado`). Peças com sufixo `5`: cabeça 3/4 híbrida (`head_virar34_5`: metade
  de frente, metade perfil), corpo de frente em escudo com o peito em V + mancha W (`torso_virar_frente5`,
  `legs_virar_frente5*`), corpo 3/4 (`torso_virar34_5`, `legs_virar34_5*`), tronco do pico (`torso_virarA5`), e os
  espelhos `_esq5`. Antes/depois em `sprites/previews/virar/quadro_rodada5.png`; log seção 10. As rodadas 1-4 ficam
  como histórico.
- **Frames de transição entre estados** (pedido pra "amanhã", 14/10): parado → andando,
  andando → correndo, correndo → andando, andando → parado, parado → latindo etc. Ideia: 1-3 frames
  curtos por transição (ex.: pata levantando antes do primeiro passo, corpo inclinando antes do
  galope, freada com o corpo pra trás), montados no rig com as peças que já existem quando der, e
  a simulação passa a tocar a transição entre um estado e outro.
- Galope: o dono está "entre a v3 e a v4" e pediu a **cabeça de corrida** (orelhas deitadas pra trás,
  cabeça mais alinhada com o corpo). Corrigida a pedido dele ("mudou o tamanho do focinho", "cadê o
  pescoço"): rosto idêntico à `head.txt` (só as orelhas mudam), pescoço visível, cabeça só 3 px abaixo
  da pose parada (`parts/32/head_run.txt`). Duas opções: v4 + cabeça (`anims/run.json`) e v3 + cabeça
  (`anims/run_v3c.json`, peças em `sprites/candidates/correndo_v3c/parts/`, ver README lá).
  O dono escolheu a **v4 com essa orelha** e pediu cabeça mais baixa e pescoço mais longo: opções
  "agora" (desce 3), **A** (desce 4, `anims/run_pescoco_A.json`) e **B** (desce 5, `run_pescoco_B.json`),
  com troncos `torso_run_*_A/_B.txt`; esperando a escolha (ver `run_log.md`).
  Depois (15/10) pediu **corpo 3-4 px mais comprido**: `anims/run_c3.json` (35x32) e `run_c4.json` (36x32), feitos
  com `tools/alongar.py` (estica o tronco numa coluna só de pelo preto; no frame recolhido as patas da frente e de
  trás foram separadas à mão). Comparação com a atual e a v3 em https://claude.ai/artifact/8mDaYnhGo8hGKTrh5hvmm1;
  esperando a escolha (+3 ou +4) e quais "elementos bons" da página offline antiga ele quer de volta.
  **Galope v5** (15/10, depois de "parece que ela tem dwarfismo", "o corpo tá muito compacto", "deixa o corpo mais
  longo"): redesenhado do zero com as medidas da pose parada: tronco de 27-30 colunas em todos os frames (parada
  23), pernas do comprimento da parada que esticam no galope, `head_run` igual, quadro 40x32, 6×70 ms, 2 px/frame
  (`anims/galope_v5.json`, peças `legs_galope0-5` + `torso_galope_*`, seção v5 no `run_log.md`, fonte editável no
  scratch do desenhista). Comparação com a v4 em https://claude.ai/artifact/8mDaYnhGo8hGKTrh5hvmm1. A simulação
  ainda não roda quadros mais largos que 32 (`sim_page.py` precisa usar o `canvas` da receita).
  Depois: "aumenta o pescoço nos dois galopes pra nós ver" → pescoço +2 e +4 px na v5 e na v4 (`head_run` igual, só
  mais pra frente; peito/barriga/pernas/rabo iguais): `anims/galope_v5_pescoco2/4.json` (42/44 px) e
  `anims/run_v4_pescoco2/4.json` (34/36 px), peças com sufixo `_p2`/`_p4`. Os seis na página da corrida.
- Kiki dormindo — **4 opções de frame pra validar**: A (de barriga) e B (enrolada), 32x32, e com o
  **travesseiro** que o dono sugeriu ("ela precisa de um travesseiro pra subir e dormir"): C (corpo no
  chão, peito/cabeça/pata apoiados no travesseiro) e D (inteira em cima, cabeça na beirada), quadro 44x32.
  Peças `parts/32/dormir_A-D.txt` + `travesseiro.txt` (24x8, `@role objeto`, cores novas Q/q/Z no grupo
  `travesseiro` da paleta, tiradas das fotos); receitas `anims/dormir_A-D.json`; log `dormir_log.md`;
  fotos novas `reference/kiki_dormindo_*.jpg`. Depois da escolha: respiração (2-3 frames) e a
  transição "subir no travesseiro" (plano no log).

- **Expressões desacopladas** (ideia do dono) — **piscar e ofegante APROVADOS** (15/10, "ofegante e
  piscada validados"; ofegante com a língua A):
  prévia https://claude.ai/artifact/NwRJaKgDuVaZGukfRDMjxw (cópia e spritemap em `sprites/previews/expressoes/`).
  - Piscar: remendos `olho_meio`/`olho_fechado` (`@anchor 1,0`, vindos do olho fechado do dormir) que
    encaixam em `@socket.olho` de qualquer cabeça (7,9 em head/head_bark1/2/head_ofegante; 12,7 em
    head_run). Receita `anims/piscar.json` (aberto 1,5 s, meio 60, fechado 110, meio 60). Ajuste do dono
    (15/10): o olho fechado perdeu o pixel preto da esquerda, que passava do olho.
  - Ofegante: `head_ofegante1/2`, língua rosa P pendurada; o peito desce 1 px na expiração.
    `anims/ofegante.json` (2×130 ms) e `anims/andar_ofegante.json` (trote B + cabeça ofegante). Log em
    `parts/32/expressoes_log.md`. Ajuste do dono (15/10, "senti falta do queixo dela descer", "língua
    pontuda parecendo de cobra"): o queixo desce 1 px na inspiração e 2 px na expiração, e a língua ficou
    com a ponta reta de 2 px (opção A, aplicada); B (ponta de 3 px) e C (língua curta) em
    `sprites/candidates/ofegante/`.
  - Export: piscar solto (remendos + `olho` por frame, conferido contra o rig em todas as animações);
    ofegante pronto parado e andando. Falta: export em camadas (corpo sem cabeça + âncora da cabeça por
    frame + cabeças por expressão) pra ofegante/latido por cima de qualquer corpo (ex.: correndo ofegante).
  - **Andando ofegante APROVADO** (15/10, "andando tá ok, perfeito"): corpo do andar (100 ms) + boca ofegante
    (130 ms) em relógios separados. Export: remendos `final/expressoes/boca_ofegante1/2` (+ `_contorno` com 1 px
    de folga) e `boca` por frame no JSON; `aprovadas.json` tem `andando_ofegante` como `composicao`. A galeria e
    a simulação montam assim (na simulação o estado "andando ofegante" usa a cabeça do `--pant` no relógio dela).
  - **Ofegante parado em revisão**: o dono pediu um meio-termo entre A2 (barriga toda estufa) e A3 (só o peito):
    `anims/ofegante_M.json` (peito + metade da frente da barriga, colunas 14-16). Os três na prévia acima; quando
    escolher, trocar `ofegante` em `aprovadas.json` e a simulação (`sim_page.py --pant`). Histórico em
    `expressoes_log.md`.
  - Ideias em aberto: ritmo mais calmo do ofegante (180-200 ms) pra quando não correu;
    "cara relaxada" = ofegante + olho meio fechado.

## Fases

1. **Fase 0 — Sprites**: spritesheet 32x32 gerado programaticamente (Python +
   Pillow), fluxo iterativo: cada sprite só avança com aprovação visual do dono.
2. **Fase 1 — Desktop**: Electron, janela transparente sobre a taskbar do
   Windows 11, 2 monitores, máquina de estados autônoma, potinho, modo passeio,
   tray.
3. **Fase 2 — Android**: Kotlin, foreground service + overlay no topo da tela.

**Regra de ouro: trabalhar uma fase por vez; nunca avançar sem aprovação
explícita do dono. Na Fase 0, NUNCA avançar um sprite sem aprovação visual.**

## Fase 0 — checklist de sprites

Cada item: gerar em 32x32, fundo transparente → folha de revisão → mostrar → iterar →
só marcar como ✅ com aprovação explícita.

- [x] ✅ Pose base (em pé, vista lateral, 32x32) — `sprites/base/kiara_32.txt`
- [x] ✅ Andando — trote B, 6 frames de 100 ms, esquerda por espelho (`anims/walk_b.json`)
- [ ] Correndo — v1 reprovada ("faltou o tronco inclinar"); v2 inclinou o tronco; v3 acertou pernas e
  toquinho na coluna (+ bumbum arredondado no último frame); **v4 pra aprovação**, guiada pela referência
  de pixel art do dono: corpo de 19 (bola, costas arqueadas) a 24 colunas (esticado), pernas curtas embaixo
  do corpo, cabeça baixa no compacto/alta no esticado, bumbum arredondado em todos os frames; tronco por pose
  `torso_run_*`, 6×70 ms, 2 px/frame (`anims/run.json`, `legs_run0-5`, `run_log.md`). Na simulação como teste.
- [x] ✅ Latindo — `anims/latir_tranco.json` (o dono escolheu "com tranco"; queixo do AU! afinado a pedido
  dele; confirmado: "o latido com tranco tá perfeito")
- [x] ✅ Piscar — remendo do olho por cima de qualquer animação (`olho_meio`/`olho_fechado`, `anims/piscar.json`)
- [x] ✅ Ofegante — língua pra fora, parada e andando (`anims/ofegante.json`, `anims/andar_ofegante.json`)
- [ ] Sentada/idle (2–3 frames, respiração + piscar)
- [ ] Dormindo (2–3 frames, "zZz" opcional)
- [ ] Comendo (3–4 frames, no potinho)
- [ ] Saltando (3–4 frames, esquerda/direita)
- [ ] Reação ao toque (3–4 frames, pulinho + rabo abanando)
- [ ] Modo câmera noturna 👁️👁️ (2–3 frames, silhueta + olhos brancos com glow)
- [ ] Passeando de coleira (4–6 frames, peitoral teal + guia preta/amarela diagonal)
- [ ] Fazendo cocô (3–4 frames)
- [ ] Objeto: potinho de ração (~24x16, cheio/vazio)
- [ ] Objeto: cocô (~8x8, com brilho de "fresquinho")
- [ ] Skin: suéter preto com listras brancas (variante/overlay de todos os corpos)
- [ ] Saída final: `kiara-sprites.png` + JSON de metadados (frames, durações, loops) —
  já sai parcial em `sprites/final/` a cada aprovação (`tools/export_final.py`)

## Decisões técnicas

- **Estratégia de produção (sessão 2, plano completo em `sprites/PLANO.md`)**:
  "boneco articulado" — peças desenhadas uma vez (cabeça, tronco, pernas, rabo) e
  montadas por receita (`tools/rig.py`), sem rotação; noturna, suéter, espelho e
  passeio saem por filtro (`tools/filters.py`). Ponto de partida escolhido num
  bake-off de rotas (A Claude desenha, B foto→pixels, C Canva, D Figma AI, E pixel a
  pixel com juiz). A estratégia antiga de adaptar o sheet de husky foi abandonada
  (opengameart segue bloqueado na rede do sandbox).
- **Papéis dos modelos** (detalhes em `CONTINUAR.md` e na skill `rodada-animacao`): sessão principal = diretor
  de arte, código central, decisões, conversa com o dono e as peças de identidade (cabeça, rosto, vistas novas);
  subagentes `general-purpose` em background, em paralelo = desenhistas (variações, frames do meio, espelhos) e
  scripts de rotina; Haiku = juiz rápido A/B e conferências frame a frame.
- Ferramentas em `sprites/tools/` (base comum em `common.py`): `rig.py`, `filters.py`,
  `lint.py` (paleta, pés no chão, contraste com a taskbar), `review.py` (folha com
  grade e foto), `compare.py` (A/B pro juiz), `similarity.py` (nota 0–100 vs. foto),
  `normalize.py` (imagem de IA → sprite, via `unfake`), `photo2sprite.py` (rota B em
  qualquer tamanho), `tiers_board.py` (quadro 8/16/32), `animate.py`, `pack.py`,
  `spritegen.py`, `recolor.py`, `sheet_extract.py`, `tweak.py` (ajuste fino de pixels com
  variantes, checagem de buracos/entalhes e aplicação), `preview_html.py` (HTML offline),
  `page.py` + `page_template.html` (página animada do artifact), `export_final.py`, `spritemap.py`
  (folha de revisão com frames numerados, grade e régua; vai junto de toda prévia; o `preview_html.py`
  offline também embute, com toque pra ampliar só em CSS), `alongar.py` (corpo N px mais comprido sem redesenhar),
  `dois_relogios.py` (prévia de corpo e cabeça em ritmos separados, ex.: andando ofegante).
  `bancada.py` (bancada de desenho: folha com o ampliado + tamanho real 2x/3x em fundo claro e escuro, e a checagem
  de buracos/soltos; usar antes de mostrar qualquer coisa ao dono).
  Dependências: `sprites/requirements.txt`.
- **Skill do projeto `ajuste-sprite`** (`.claude/skills/ajuste-sprite/SKILL.md`): o ciclo
  localizar → variantes → mostrar → aplicar → salvar, com as lições do dono (bordas X,
  perna de longe atrás da barriga, sem pixel solto). Usar sempre que ele apontar um detalhe.
- Rede do sandbox: Figma e Canva geram, mas o download em resolução cheia e o upload
  de fotos são bloqueados; as miniaturas (200–256 px) bastam para 64x64.
- Pipeline validado de ponta a ponta com sprites do FF1 (Black Mage) enviados
  pelo dono — material Square Enix, só teste local, fora do git (.gitignore).
- Sprites sem anti-aliasing; matrizes de caracteres (`.txt`) continuam sendo o
  formato editável de tudo.
- Skin do suéter: overlay automático por filtro sobre a peça do tronco.
- Contorno pra taskbar escura: G (contraste 5,4) — aprovado pelo dono.

## Estrutura

```
reference/   # fotos reais da Kiara (o dono coloca)
sprites/     # paleta, matrizes dos sprites, scripts de geração, previews
desktop/     # Fase 1 (Electron) — em andamento: npm install && npm start
android/     # Fase 2 (Kotlin) — ainda não iniciada
```

## Regras de trabalho

- Commits pequenos e frequentes, mensagens claras.
- O dono é iniciante em desenvolvimento: explicar decisões técnicas de forma
  simples.
- Atualizar este arquivo a cada sessão (estado, fase, decisões).
