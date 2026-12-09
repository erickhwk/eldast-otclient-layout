# 4. Elemento por elemento

Para cada peça: como ficou, onde mora no código, de onde vem a arte, os commits e as armadilhas que
apareceram. As capturas são do cliente de teste em 21:9 (3440×1440), 08/12/2026. As capturas das janelas
grandes são de logo depois do commit do kit padrão (`a776702`); os quadros internos e as listas mudaram
um pouco depois (`d1a560f`, `29ff243`).

Para ver **cada imagem alterada, antes e depois**, use a galeria: [imagens/galeria/indice.md](imagens/galeria/indice.md).

![HUD completa hoje](imagens/hud/hud-completa.jpg)

Sumário:

- [4.1 Telas de fora do jogo](#41-telas-de-fora-do-jogo-login-personagens-barra-de-cima-painel-de-baixo)
- [4.2 Pedra do dragão](#42-pedra-do-dragão-tingimento-de-toda-a-interface)
- [4.3 Fundo da HUD (chassi)](#43-fundo-da-hud-chassi-e-luz)
- [4.4 Mapa e Wide game view](#44-mapa-e-wide-game-view)
- [4.5 Barra do topo](#45-barra-do-topo-vida-mana-manashield-experiência)
- [4.6 Cooldowns no mapa](#46-cooldowns-de-grupo-no-mapa)
- [4.7 Colunas laterais e respiro](#47-colunas-laterais-e-respiro-entre-janelas)
- [4.8 Janelinha lateral](#48-janelinha-lateral-miniwindow)
- [4.9 Barras de hotkey](#49-barras-de-hotkey)
- [4.10 Chat](#410-chat-poço-botões-e-abas)
- [4.11 Map View](#411-map-view-minimapa-expandido)
- [4.12 Kit das Opções](#412-kit-das-opções)
- [4.13 Kit padrão](#413-kit-padrão-window-button-combobox-textedit)
- [4.14 Quadros internos e janela nova](#414-quadros-internos-e-janela-nova)
- [4.15 Listas e rolagem](#415-listas-barras-de-rolagem-e-janela-fina)
- [4.16 Party frame](#416-party-frame-placas-no-mapa)
- [4.17 Diálogo de NPC](#417-diálogo-de-npc)
- [4.18 Arcos e vinheta](#418-arcos-de-vidamana-e-vinheta)
- [4.19 Escala, DPI e fonte](#419-escala-dpi-e-fonte)
- [4.20 Onde cada peça mora (tabela)](#420-onde-cada-peça-mora)
- [4.21 O que ficou pendente](#421-o-que-ficou-pendente)

---

## 4.1 Telas de fora do jogo (login, personagens, barra de cima, painel de baixo)

| Login com perfis salvos | Senha | Escolha de personagem |
|---|---|---|
| ![](imagens/fora-do-jogo/login-perfis.jpg) | ![](imagens/fora-do-jogo/login-senha.jpg) | ![](imagens/fora-do-jogo/escolha-de-personagem.jpg) |

**O que é:** a linguagem do site em imagem. Janela de 430 px sobre a arte dos dragões
(`data/images/background-eldast.png`), moldura dourada chanfrada, logo, Cinzel e Alegreya Sans. Perfis
salvos (nome, e-mail, senha opcional criptografada com `g_crypt`). Na escolha de personagem, cartões com
outfit, nome, vocação e level; o selecionado tem um reflexo de luz animado. Barra de cima de pedra com filete;
painel de baixo com três cartões (Hoje em Eldast, Eventos, Dica) alimentados pelo `login.php`.

**Arquivos:** `modules/client_entergame/entergame.otui`, `eldast_login.lua`, `characterlist.otui`,
`eldast_personagens.lua`; `client_topmenu/topmenu.*`; `client_bottommenu/bottommenu.*`;
`client_background/*`. Fontes em `data/fonts/ttf/` (OFL).

**Arte:** `tools/eldast/gerar-login.py` → `modules/client_entergame/images/eldast/` (44 imagens). Logo é arte
externa (`logo.png` 900×520, mostrado em 300×174 com `image-smooth`).

**Commits:** `636ab7d`, `1115d9a`, `31dcb77`, `3bad7f9`, `9d485c7`.

**Armadilhas:**
- Sombra da janela = irmão `sombra` antes da `moldura`, margem negativa, 9-slice 48 (o `UIWindow` não tem imagem).
- A moldura tem 720 px de altura porque o miolo do 9-slice repete: o degradê acaba nos 300 px de cima.
- Placeholder nativo sai desalinhado com TTF: label `dica` própria dentro do campo.
- Acentos via `L1()`.
- Estilo `EldastBotaoPedra` foi sobrescrito pelo `game_interface` (mesmo nome); o dos cadeados virou
  `EldastCadeadoPedra` em `9d485c7`.
- A lógica de conexão continua em `EnterGame.doLogin()`; os campos antigos ficam escondidos e o
  `eldast_login.lua` só os preenche.

---

## 4.2 Pedra do dragão (tingimento de toda a interface)

| Antes | Depois |
|---|---|
| ![](imagens/antes/01-otclient-original.jpg) | ![](imagens/antes/02-pedra-do-dragao.jpg) |

**O que é:** 516 texturas de pedra cinza e os fundos cinza sólidos dos estilos (`.otui`, `.lua`, `.html`,
`.css`) passam para o tom do dragão da logo: mais escuro, azul-ardósia, grão preservado. Ícones, ouro e texto
claro ficam. Junto vieram o filete dourado embaixo dos títulos das janelinhas, títulos em Cinzel Bold 11/12 e
o creme `#C8BBA0` em títulos e botões.

**Arte:** `tools/eldast/pedra-dragao.py` (usa `tingir-pedra.py`), lendo as originais do commit `72ec741`.
Galeria: praticamente todas as folhas de `imagens/galeria/` com "Alteradas" > 0.

**Commit:** `7f604e9` (605 arquivos).

**Armadilhas:** ver [03-tecnicas-do-motor.md](03-tecnicas-do-motor.md) §3.7 (só cinza muda; imagem nova em
pasta tingida pode ser tingida duas vezes; pula nome com espaço/parênteses).

---

## 4.3 Fundo da HUD (chassi e luz)

**O que é:** o `gameRootPanel` ganhou pedra escura ladrilhada (~`#111518`) e uma camada de luz (degradês
radiais claros no topo e vinheta 0,35). Colunas laterais e painel de baixo ficaram **transparentes** (sem
imagem), então o fundo é um só atrás de tudo.

**Arquivos:** `modules/game_interface/gameinterface.otui` (filho `eldastLuz`, primeiro, phantom;
`GameSidePanel` e `GameBottomPanel` sem imagem); `game_console/console.lua` zera a imagem do painel de baixo.

**Arte:** `tools/eldast/gerar-chassi.py` → `ui/eldast/chassi.png` (176×176) e `luz.png` (480×270, esticada
com `image-smooth`).

**Commits:** `f73040c`, `1d69cf0` (um tom mais claro e vinheta mais suave).

**Armadilhas:**
- Trama de círculos e logo translúcida foram recusadas; profundidade só com luz.
- O tom "perfeito" da maquete ficou escuro demais no cliente: ajustar no cliente, medindo.

---

## 4.4 Mapa e Wide game view

**O que é:** moldura do mapa reduzida a 1 px preto + 1 px cinza `#4b5a63` (`ui/eldast/mapa-borda`,
border 2, padding 2), sem chanfro nem ouro. Com "Wide game view" (Opções > Graphics, ligada por padrão) o
mapa mantém 11 sqm de altura e ganha até 31 sqm de largura; o cliente pede a área ao servidor (0x33,
`GameChangeMapAwareRange`).

**Arquivos:** `gameinterface.otui` (`GameMapPanel`), `gameinterface.lua` (pedido de largura ao redimensionar
janela/chat), `client_options/data_options.lua` + `styles/graphics/graphics.otui`.

**Commits:** `a49c613`, `f73040c`, `3f3f6dd`.

**Armadilha grave:** `mapa-borda.png` era 6×6 com miolo de 2 px. O motor repetia o miolo e o painel do mapa
virava ~400 mil quadrados por quadro: **10 GB de RAM e crash** em minutos. Hoje é 128×128 (pré-ladrilhado
com `ampliar_9slice`). Ver [03-tecnicas-do-motor.md](03-tecnicas-do-motor.md) §3.2.

---

## 4.5 Barra do topo (vida, mana, manashield, experiência)

![Barra do topo](imagens/hud/barra-topo.png)

| Lado esquerdo (2×) | Meio com ícones de estado (3×) |
|---|---|
| ![](imagens/hud/barra-topo-esquerda-zoom.png) | ![](imagens/hud/barra-topo-meio-zoom.png) |

**O que é:** a barra "clássica refinada" (escolhida entre 4 variações): HP **vermelho** à esquerda e mana
azul à direita, lado a lado, 16 px, 8 px entre elas, número centralizado em Verdana Bold 11 com contorno.
Manashield = faixa roxa (`#c58cf2 → #a33ee0 → #6a2398`) sobre o terço de baixo da mana. Experiência amarela
(`#f6e27a → #d8b524 → #8f760c`) de 6 px na largura inteira, por baixo. Ícones de estado no meio. Sem
divisões de 10%. Total 34 px. No menu da barra ela aparece como **Default** e a antiga como **Classic**.

**Arquivos:**
- Estilo: `data/styles/30-statsbar.otui`, variante `TopStatsBarCompactOnTop` (a padrão) com os estilos
  `EldastStatsBar` (trilho `ui/eldast/barra-trilho` border 2, preenchimento margin 1) e `EldastShieldStrip`
  (manashield **filho da mana**, para o número da mana ficar por cima: `bar.mana.text:raise()`).
- Lua: `modules/game_interface/widgets/statsbar.lua` (`ELDAST_TOP_HEIGHT = 34`, ramo próprio `CompactOnTop`
  no `reloadCurrentStatsBarQuickInfo`, manashield via `recursiveGetChildById`, XP via `getLevelPercent()`).
- Nomes Default/Classic: `statsbar.lua` e `game_healthcircle/game_healthcircle.lua` (as chaves salvas
  `compact`/`default` não mudaram).

**Arte:** `tools/eldast/gerar-barras.py` → `data/images/bars/horizontal_<tipo>_progressbar_eldast*.png` +
`ui/eldast/barra-trilho.png`. O `UIStatsBar` escolhe a imagem pelo nome, então `statsbar-size: eldast` troca
todas. Galeria: `data__images__bars.jpg`.

**Commits:** `f73040c`, `2b46d19`.

**Armadilhas:**
- A barrinha de HP/mana em cima do Equipment **não** é do inventário: é `game_healthinfo/healthinfo.otui`.
- HP vermelho é exceção pedida pelo usuário; em qualquer outra barra de HP a convenção do Tibia é verde.

---

## 4.6 Cooldowns de grupo no mapa

![Cooldowns (2×)](imagens/hud/cooldowns.png)

**O que é:** a faixa de 11 ícones de grupo saiu da linha de baixo e ficou **vertical no canto inferior
direito, dentro do mapa**, sobre um quadro escuro; ataque e cura no topo. O cooldown de cada magia aparece no
próprio slot da hotkey.

**Arquivos:** `modules/game_cooldown/cooldown.otui` e `cooldown.lua` (carrega em `getMapPanel()`, ancora à
direita/embaixo, `updateCooldownWindowHeight()`, grupo escondido zera a altura; o chat deixou de ficar preso
ao painel de cooldown).

**Commit:** `f73040c`.

---

## 4.7 Colunas laterais e respiro entre janelas

| Coluna esquerda | Coluna direita | Junção entre colunas e mapa (4×) |
|---|---|---|
| ![](imagens/hud/coluna-esquerda.png) | ![](imagens/hud/coluna-direita.png) | ![](imagens/hud/colunas-juncao-zoom.png) |

**O que é:** no máximo 2 colunas por lado (176 px), 6 px entre colunas e entre janelinhas. Botões de
abrir/fechar coluna (◀ ▶, 9×16) redesenhados.

**Arquivos:** `gameinterface.otui` (`GameSidePanel` com `&gap: 6` e layout `spacing: 6`; `gameLeftPanel`,
`gameLeftExtraPanel`, `gameMainRightPanel`, `gameRightPanel`, `gameRightExtraPanel`); `gameinterface.lua`
(`gameRightPanel` margin-top 6 ao voltar da vista normal); `corelib/ui/uiminiwindowcontainer.lua`
(`gapsFor()` em `fitAll`/`fits`); `game_mainpanel/mainpanel.lua` (soma espaços na altura do painel de cima);
`game_healthinfo` com margin-bottom -6 (encosta no Equipment).

**Arte:** `gerar-chassi.py` → `ui/eldast/coluna-botoes.png`.

**Commits:** `f73040c`, `29ba947`.

**Armadilhas:** o `spacing` do layout não entra nas contas de altura do contêiner; tem de somar à mão
(`gapsFor`). Bug antigo corrigido junto: o Map View não recalculava o painel de cima ao esconder o minimapa.

---

## 4.8 Janelinha lateral (MiniWindow)

| Hunting Analyser (3×) | Equipment (3×) |
|---|---|
| ![](imagens/hud/janelinha-analyser-zoom.png) | ![](imagens/hud/janelinha-equipment-zoom.png) |

Maquete aprovada: ![](imagens/prototipo/janelinha-lateral.jpg)

**O que é:**
- Corpo de pedra escura `#192227` (`janela-corpo`, border 2) com contorno preto e fio de luz em cima e à
  esquerda; sombra projetada (filho `eldastSombra`).
- Cabeçalho de **21 px** (era 15) com véu de luz; título Cinzel 11 creme e ícone; filete dourado embaixo.
- Botões do sprite `miniwindow_buttons.png`: minimizar e fechar a 35% fora do hover; filtro, menu, nova
  janela e cadeado só com o mouse no cabeçalho. Travada: cadeado fixo junto ao minimizar e véu dourado.
- Rolagem fina de 6 px (`EldastMiniScrollBar`), só quando há o que rolar.
- Alça de redimensionar com três pontos dourados (aparece no hover).

**Arquivos:** `data/styles/30-miniwindow.otui`; `corelib/ui/uiminiwindow.lua`
(`eldastUpdateHeaderButtons`, travar); `corelib/ui/uiscrollbar.lua` (`&eldastThin`); títulos e ícones dos
**21 módulos** com `margin-top: 4`; analisadores 225 → 233 px de altura (`analyser.lua` converte a altura
salva), kill tracker 16 → 24, filtro da Battle List 20 → 26.

**Arte:** `tools/eldast/gerar-janelas.py` → `janela-corpo`, `janela-cabecalho`, `rolagem`, `sombra`, `alca`.

**Commit:** `29ba947`.

**Armadilhas:**
- O cabeçalho é transparente agora: o texto da própria janela vazava; `color: #00000000` no cabeçalho
  (o título visível é a Label `miniwindowTitle` de cada módulo).
- Mudar altura do cabeçalho = varrer os 21 módulos (`grep -rn "id: miniwindowTitle"`) e os que têm conteúdo
  com margem fixa.
- Título longo ainda corta sem reticências ("Hunting Analyse").

---

## 4.9 Barras de hotkey

| Fileira de baixo (3×) | Barra lateral (4×) |
|---|---|
| ![](imagens/hud/hotkeys-baixo-zoom.png) | ![](imagens/hud/hotkeys-lateral-zoom.png) |

**O que é:** fileiras de baixo e barras laterais com fundo de poço translúcido (`barra-fundo`, border 3);
setas recompostas sobre botão de pedra escura; cadeados com o estilo `EldastCadeadoPedra`. Slot vazio =
o `actionbarslot` original com metade do brilho (o usuário quis manter a moldura e os pontinhos); com item,
o mesmo poço sem os pontinhos, afundando ao acionar. Tecla no canto de cima à esquerda, `#9aa6ad`.

**Arquivos:** `modules/game_actionbar/otui/actionbar.otui`, `sideactionbar.otui`; `gameinterface.otui`
(painéis e cadeados).

**Arte:** `tools/eldast/gerar-hotkeys.py` → `hk-*` (setas), `barra-fundo`, `hk-slot`, `hk-slot-item`,
`botao-pedra`, `console-botoes`.

**Commits:** `9705ffd`, `3f3f6dd` (`barra-fundo` pré-ladrilhada para 48×48), `9d485c7` (nome do estilo).

---

## 4.10 Chat (poço, botões e abas)

![Hotkeys e chat](imagens/hud/hotkeys-e-chat.png)

![Abas do chat (3×)](imagens/hud/chat-abas-zoom.png)

**O que é:** chat num poço escuro (`ui/eldast/poco`, border 3), sem a moldura clara. Abas "contínuas": a
ativa é o próprio poço do chat com filete dourado, emendada nele (barra de abas `margin-bottom: -12`);
inativas em pedra escura, um degrau abaixo; hover com texto dourado; não lida segue vermelha. Texto da aba
ativa `#F3E9D2`, inativa `#A9B4BC`.

**Arquivos:** `modules/game_console/console.otui`, `console.lua`.

**Arte:** `gerar-chassi.py` → `poco`, `aba-chat`; `gerar-hotkeys.py` → `console-botoes`.

**Commits:** `f73040c`, `9705ffd`, `3f3f6dd` (`poco` pré-ladrilhado 64×64).

---

## 4.11 Map View (minimapa expandido)

![Map View (2×)](imagens/hud/map-view.png)

**O que é:** um botão no minimapa leva-o para o topo da barra da direita, atravessando as duas colunas; as
janelas descem, a altura ajusta pela borda de baixo, zoom/altura/estado ficam salvos. É o mesmo widget do
minimapa trocado de lugar. Botões novos (andar, zoom, centralizar, expandir) e rosa dos ventos recortada.
Opção "Show full map" mostra o mundo todo (`data/minimap/full.otmm`).

**Arquivos:** `modules/game_bigmap/*`; `game_minimap`.

**Arte:** `tools/eldast/gerar-bigmap.py`, `gerar-mapa-completo.py`.

**Commits:** `f22ce92`, `013021c`, `424bb88`, `29ba947`.

---

## 4.12 Kit das Opções

![Opções](imagens/kit/opcoes.jpg)

Maquete aprovada: ![](imagens/prototipo/janela-grande.jpg)

**O que é** (alturas originais mantidas, só a pele):
- `QtCheckBox` 14 e `CheckBox` 12: poço, visto `#E2C383`, hover com aro `#C59A4E`, desabilitada 40%
  (6 linhas no sprite).
- Slider (`HorizontalQtScrollBar`, só nas Opções): trilho em poço de 6 px, parte dourada (`eldastFill`) até o
  pegador de pedra 12×16 (`&eldastKnob`), sem setas.
- Navegação lateral: poço translúcido; ativo aço azul + barra dourada + **texto branco, sem losango**;
  hover marrom. Fonte `cipsoftFont` (Verdana 11 não cabe em 115 px).
- `QtComboBox`: poço 20 px, texto à esquerda creme; aberto = aro e seta dourados; lista com hover marrom.
- `SmallReversedQtPanel`: sem moldura, fio `#3a474f` embaixo que some para a direita.
- `QtButton` de pedra (degradê só nas bordas) e `QtButtonPrincipal` com aro dourado (Ok).
- Sai o botão do Hotkeys Manager legado.

**Arquivos:** `data/styles/10-scrollbars.otui`, `10-checkboxes.otui`, `10-comboboxes.otui`,
`10-buttons.otui`, `10-panels.otui`, `30-minimap.otui`; `modules/client_options/options.otui` e
`styles/*`; `corelib/ui/uiscrollbar.lua`. Ajustes nos herdeiros com imagem própria: VIP (`editvip.otui`),
minimapa, Wheel, Loot Splitter, Charms.

**Arte:** `tools/eldast/gerar-kit.py` → `caixa-marcar`, `caixa-marcar-12`, `slider-*`, `nav-*`, `combo`,
`botao`, `linha-painel`.

**Commit:** `e19abad` (+ `29ff243` para o botão removido).

**Armadilha:** estados novos no `CheckBox` vazaram o `image-clip` para os derivados com imagem própria (ícones
do VIP, marcas do minimapa). Cada derivado ganhou os mesmos estados.

---

## 4.13 Kit padrão (Window, Button, ComboBox, TextEdit)

| Wheel of Destiny | Gem Atelier | Weapon Proficiency |
|---|---|---|
| ![](imagens/kit/wheel-of-destiny.jpg) | ![](imagens/kit/wheel-gem-atelier.jpg) | ![](imagens/kit/weapon-proficiency.jpg) |

| Preys | Compendium | Reward Wall |
|---|---|---|
| ![](imagens/kit/preys.jpg) | ![](imagens/kit/compendium.jpg) | ![](imagens/kit/reward-wall.jpg) |

**O que é:**
- `Window`/`MainWindow`: moldura `eldast/janela.png` (404×425, border 6/top 27; período da pedra = 392 =
  miolo, sem emenda), cabeçalho com véu e filete dourado, título Cinzel 14. As Opções usam a moldura do kit.
- `Button`: `eldast/botao-kit.png` **nas mesmas coordenadas do `buttons.png`** (0 0 normal, 0 20
  pressionado), porque ~80 botões herdam com imagem própria; hover só deixa o texto dourado.
- `ComboBox`: mesma arte do Qt (`combo.png`); `ComboBoxRounded` ganhou clips próprios.
- `TextEdit`: `campo.png` em poço com aro cinza, dourado em foco (`AccTextEdit` usa o mesmo).

**Arquivos:** `data/styles/10-windows.otui`, `10-buttons.otui`, `10-comboboxes.otui`, `10-textedits.otui`.

**Arte:** `gerar-kit.py` → `janela`, `botao-kit`, `campo`, `combo`.

**Commit:** `a776702` (conferido em 12 telas).

**Armadilhas:**
- Botão de 26 px da maquete teria estourado layouts fixos: manteve 20 px.
- Sombra grande e véu escuro atrás das janelas ficaram de fora: exigem um filho em toda janela e quebram
  layouts box.
- O Compendium é janela **HTML**: título e fonte vêm do CSS (`game_compendium.css`), não do kit.

---

## 4.14 Quadros internos e janela nova

| Cyclopedia (Bestiary) | Quest Log |
|---|---|
| ![](imagens/kit/cyclopedia-bestiary.jpg) | ![](imagens/kit/quest-log.jpg) |

**O que é:** os quadros chanfrados do cliente (groupbox, molduras de 2 e 3 px, `widget-borderimage`,
`popupwindow`) são desenhados direto por `image-source` em dezenas de módulos, então a troca foi feita **nas
próprias imagens**, mantendo tamanho e geometria: filete azulado → contorno preto `#040607`, fio de luz
`#38444C` em cima/esquerda, sombra `#1E2529` embaixo/direita. `NewWindow`/`NewMainWindow`: filete dourado
no cabeçalho de 17 px, título Cinzel 12 creme.

**Arquivos:** só imagens + `data/styles/10-windows.otui` (NewWindow). Nenhum `.otui` de módulo mudou.

**Arte:** `tools/eldast/gerar-quadros.py` (lê do commit `a776702`, idempotente).

**Commit:** `d1a560f`.

---

## 4.15 Listas, barras de rolagem e janela fina

**O que é:**
- `TextList`/`HorizontalList`/`VerticalList`: fundo `#0b0f12`, contorno preto. Linhas alternadas pintadas
  no Lua usam `#121719`/`#1a2226`, selecionada `#2e3b42` (ex.: `statusiconbar.lua`).
- `scrollbar.png` redesenhado **no mesmo atlas**: trilho em poço, pegador de pedra, setas com chevron cinza
  (pressionada dourada).
- `window_new.png` (FloatingInputWindow, Highscore, Bosstiary, caixas da Store) tratado como os quadros +
  filete dourado. Títulos dos diálogos do VIP em Cinzel.

**Arquivos:** `data/styles/10-listboxes.otui`; `game_healthcircle/statusiconbar.lua`;
`game_viplist/addgroup.otui`, `addvip.otui`.

**Arte:** `gerar-kit.py` (scrollbar), `gerar-quadros.py` (window_new).

**Commit:** `29ff243`.

---

## 4.16 Party frame (placas no mapa)

Maquete aprovada (variação B): ![](imagens/prototipo/party-placas-no-mapa.jpg)

**O que é:** uma placa escura translúcida por membro sobre o mapa; a vida pinta o fundo (degradê tingido
pelas faixas de cor da barra da cabeça); mana no filete de baixo; escudo do líder; losango no fixado;
contorno vermelho pulsando no alerta e dourado no hover. O cabeçalho (Party, contagem, escudo, cadeado, menu)
só aparece com o mouse em cima. Só mostra: não cura nem escolhe alvo. `modules.game_partyhud.demo()` mostra
membros falsos para ajustar o visual.

**Arquivos:** `modules/game_partyhud/*`. C++: subtipo 11 do 0x8B (mana da party) caía em `setVocation`;
corrigido em `protocolgameparse.cpp`.

**Arte:** `tools/eldast/gerar-party.py` → `placa-fill.png`, losango.

**Commits:** `8092b25`, `3b1e922`, `891594f`, `df0a757`.

**Armadilhas:** foi implementado antes de aprovar (lição de processo). Casar a cor com os arcos foi recusado:
o usuário prefere o degradê.

---

## 4.17 Diálogo de NPC

**O que é:** clicar no NPC manda o greet 0xEE com o id dele (como o oficial), e só ele responde; a janela
abre no canto inferior esquerdo do mapa visível e volta onde o jogador a arrastou. Ao se afastar (ou "bye"),
o servidor manda o 0x1C com a lista vazia e a janela fecha.

**Arquivos:** `modules/game_npctrade/controllers/npc_dialog.lua`, `templates/game_npctrader.html`;
`src/client/game.cpp`, `protocolgamesend.cpp`, `protocolgameparse.cpp`, `uimap.h` (`getMapRect`).

**Commits:** `72ec741`, `09b1116`.

---

## 4.18 Arcos de vida/mana e vinheta

**O que é:** arcos ao redor do personagem desenhados por shader (`game_healthcircle/arc.frag`), como
**opção** que repete a barra. Vinheta vermelha de vida baixa (`vignette.frag`). Geometria aprovada: altura
3,8 sqm, largura 0,3×altura, borda de dentro a 1,65 sqm do personagem, espessura 0,058×altura.

**Commits:** `4480aa2`, `e377449`, `6195865`, `a93d785`, `e2ec03c`, `9c7b595`.

**Armadilha:** refeitos 4 vezes até bater com o oficial (contorno escuro por fora, cheio translúcido, gasto
como sombra). Manashield concêntrico ainda pendente (`arcShieldGap` desenha um círculo deslocado).

---

## 4.19 Escala, DPI e fonte

**O que é:** o exe é DPI-aware por monitor; HUD Scale 0 = Auto (segue o Windows), 1..9 = 1,0× a 3,0× em
passos de 0,25. Tamanho, posição e mínimo da janela em pixels físicos no Windows, com conversão única dos
valores salvos.

**Arquivos:** `src/framework/platform/win32window.cpp`, `platformwindow.h`, `luafunctions.cpp`;
`modules/startup/startup.lua`; `client_options/data_options.lua`, `options.lua`, `styles/interface/HUD.otui`.

**Commits:** `ef0f478` (fica). Revertidos em `40765e8`: `4de47a0` (opção Interface Font
Classic/Sharp/Sharp Large por apelido de fonte no motor), `450521c` (UI em resolução física + TTF no tamanho
final), `683f600` (descendente TTF passa 4 px da caixa).

---

## 4.20 Onde cada peça mora

| Peça | Onde |
|---|---|
| Barras do topo | `game_interface/gameinterface.otui` `TopStatsBar id: gameTopPanel`; estilo `data/styles/30-statsbar.otui` (`TopStatsBar` com 8 variantes); Lua `game_interface/widgets/statsbar.lua`; imagens `/images/bars/<orient>_<tipo>_progressbar_<tam>_<pct>` (`corelib/ui/uistatsbar.lua`) |
| Barrinha HP/mana do Equipment | `game_healthinfo/healthinfo.otui` (`mainhealthmanapanel`), em `gameMainRightPanel` índice 2 |
| Colunas laterais | `GameSidePanel` e `game*Panel` em `gameinterface.otui`; botões `left/rightIncrease/DecreaseSidePanels`; Lua `onIncrease/DecreaseLeft/RightPanels`, `updateSidePanelButtons`, `setSidePanelVisible`; opções `showLeftPanel`/`showLeftExtraPanel`/`showRightExtraPanel` |
| Cooldowns | `game_cooldown/cooldown.otui` e `.lua` |
| Janelinha | `data/styles/30-miniwindow.otui`; `corelib/ui/uiminiwindow.lua`, `uiminiwindowcontainer.lua`, `uiscrollbar.lua` |
| Fundo | `gameRootPanel` em `gameinterface.otui`; `GameMapPanel`; `GameBottomPanel` (também `console.lua`) |
| Hotkeys | `game_actionbar/otui/actionbar.otui`, `sideactionbar.otui` |
| Chat | `game_console/console.otui`, `console.lua` |
| Kit | `data/styles/10-*.otui` (windows, buttons, checkboxes, comboboxes, textedits, scrollbars, listboxes, panels), `20-tabbars.otui`, `30-messageboxes.otui` |
| Opções | `modules/client_options/options.otui`, `styles/*/*.otui`, `data_options.lua` |
| Arcos | `game_healthcircle/game_healthcircle.lua`, `arc.frag` |
| Login e personagens | `client_entergame/*`, `client_topmenu/*`, `client_bottommenu/*`, `client_background/*` |

Contagem de uso do kit (08/12/2026), para medir o impacto de mexer: `Button` 293, `QtButton` 30, `CheckBox`
70, `QtCheckBox` 22, `OptionCheckBox` 59, `ComboBox` 36, `QtComboBox` 16, `TextEdit` 69, `MainWindow` 41,
`NewMainWindow` 12, `HorizontalScrollBar` 12, `OptionScaleScroll` 28, `SmallReversedQtPanel` (painéis das
Opções).

---

## 4.21 O que ficou pendente

- Janelas em **HTML** (15, ex.: Quest Log novo, Compendium): título e fonte vêm do CSS.
- Peças com desenho próprio: abas e botões da Wheel, NPC trade, setas de reordenar da lista de condições.
- Sombra grande e véu escuro atrás das janelas grandes.
- Interior antigo: Equipment/Store, barras dos analisadores e da Skills, cabeçalho do Map View, "Chat Off".
- Ícones dos modos de combate; visual de arrastar janela (contorno tracejado + linha de destino);
  reticências em título longo; manashield concêntrico no `arc.frag`.
- Login alinhado com a HUD (em suspenso).
