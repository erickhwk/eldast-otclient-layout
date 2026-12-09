# 5. Lições aprendidas

Cada item aqui custou pelo menos uma rodada de "abre o cliente, olha, não ficou bom". Estão agrupados por
assunto. O formato é sempre **o que aconteceu → a regra**.

> Se for fazer um layout novo, leia este arquivo inteiro antes de começar. A maioria dos itens é do motor do
> OTClient, e o motor não muda de um layout para outro.

---

## 5.1 O motor engole erros em silêncio

| O que aconteceu | A regra |
|---|---|
| Um valor inválido numa propriedade `.otui` (ex.: `.5` em vez de `0.5`, `10px`, `border: 1` sem cor) fez o resto do estilo daquele widget sumir; o log só tinha uma linha `failed to apply style`. | Depois de qualquer mudança em `.otui`, ler o `otclient.log` antes de pedir teste. Rodar o lint (`otui_lint.py`). |
| Tooltip com `\n` escrito por um script Python virou quebra de linha real no `.otui`. O parser recusou o arquivo inteiro ("invalid indentation depth"), o painel de Opções abriu vazio e o Lua quebrou em cascata (`panels.interface` nil). | Em `.otui`, `\n` são os **dois caracteres** `\` e `n`. Gerar texto com escape a partir de arquivo `.py`, não por heredoc. O lint agora acusa linha sem indentação que não é declaração de estilo. |
| Âncora apontando para id inexistente foi ignorada sem log. | Âncora só enxerga `parent`, `prev`, `next` e irmãos por id. Conferir no Inspect (`Ctrl+Alt+I`). |
| No Release, `g_logger.info` do Lua não aparece no log depois da partida (só `warning` para cima). | Para diagnóstico em Release, use `g_logger.warning`. |

## 5.2 Estilo `.otui` é global

| O que aconteceu | A regra |
|---|---|
| O estilo dos cadeados das barras de hotkey se chamava `EldastBotaoPedra`, o mesmo nome do botão de pedra do login. O `game_interface` carrega depois e sobrescreveu o do login: o "Trocar de conta" virou um quadriculado (commit `9d485c7`). | Antes de criar estilo: `grep -rn "^Nome <" modules data`. Prefixe pelo uso (`EldastCadeado…`, `EldastLogin…`, `PartyHud…`). Nunca redefina `Button`, `Label`, `Item` num módulo. |
| Estado novo (`$hover checked`, `$disabled checked`) posto no `CheckBox` do kit vazou para os derivados com imagem própria (ícones do VIP, marcas do minimapa): o bloco do pai aplicou o `image-clip` dele na imagem do filho. | Antes de pôr estado novo num estilo do kit: `grep -rn "< Estilo$"` e procurar instâncias com `image-source` próprio; dar a cada derivado os mesmos estados. |
| `Button` do kit tem ~80 herdeiros com imagem própria. Mudar o recorte (`image-clip`) do botão desalinharia todos. | Peça com muitos herdeiros: redesenhar **no mesmo atlas, nas mesmas coordenadas** do PNG original (foi assim com `botao-kit.png` e `scrollbar.png`). O hover do `Button` só muda a cor do texto, porque um clip novo vazaria nos herdeiros. |
| Mexer em `data/styles` muda o cliente inteiro. | Depois de mexer no kit, varrer as telas grandes (NPC trade, Market, Store, Forge, Bestiary, Cyclopedia, Opções, VIP, Hotkeys) antes de commitar. |

## 5.3 Imagens, 9-slice e memória

| O que aconteceu | A regra |
|---|---|
| **Vazamento de RAM**: a moldura do mapa (`mapa-borda.png`, 6×6 com borda 2, miolo de **2 px**) virava ~400 mil quadrados por quadro. O DrawPool guardava buffers de 20-40 MB e o cliente passou de 10 GB e caiu em minutos de caça (commit `3f3f6dd`). | O motor **repete** miolo e bordas no tamanho original (não estica). Imagem com `image-border`/`image-repeated` em widget grande precisa de miolo de **pelo menos ~64 px**. Pré-ladrilhar no PNG com `ampliar_9slice` (`tools/eldast/gerar-chassi.py`); o desenho fica idêntico. Medir com o tamanho real do widget antes de entregar. |
| Degradê vertical num botão de altura variável repetiu e fez faixas; sombra interna no topo de um fundo de lista virou listra a cada linha. | Degradê e sombra só nas **bordas** do 9-slice; o miolo é liso. |
| Rodar `pedra-dragao.py` de novo tingiria duas vezes as imagens novas. | Peça nova parte da textura **original** (`git show 72ec741:<caminho>`) + `tingir()`, nunca do PNG já tingido. Os geradores leem de um commit fixo, então rodá-los de novo sempre dá o mesmo resultado. |
| O updater travou em `left-hand (2).png` ("Cannot read http body"): ele não codifica a URL. | **Nunca** criar nem alterar asset com espaço ou parênteses no nome. Antes de publicar: `git diff --name-only <último publicado> HEAD \| grep -E '[ ()]'`. |
| Sombra projetada atrás da janela: o OTUI não tem `box-shadow`. | Sombra = filho com margem negativa (`-3 -4 -6 -4`), 9-slice com **miolo transparente**, primeiro filho e `phantom: true` (`eldastSombra` da janelinha). |

## 5.4 Medidas que mudam em cascata

| O que aconteceu | A regra |
|---|---|
| Cabeçalho da janelinha passou de 15 para 21 px e o título/ícone dos módulos não acompanhou: cada um dos 21 módulos tem `miniwindowTitle`/`miniwindowIcon` com `margin-top` fixa, e os analisadores/kill tracker põem o conteúdo a 16 px do topo. Um texto da própria janela, antes escondido pelo cabeçalho opaco, vazou. | Mexer em medida do `30-miniwindow.otui` = varrer os módulos (`grep -rn "id: miniwindowTitle"`, margens fixas em filhos diretos) e conferir no jogo com várias janelas abertas, inclusive analisadores. Analisadores ganharam 8 px (225 → 233) e o Lua converte a altura salva antiga. |
| Espaço entre janelas via `spacing` do layout quebrou as contas de altura: `UIMiniWindowContainer:fitAll/fits` e `reloadMainPanelSizes` somam só alturas. | Qualquer espaço/margem no contêiner tem de entrar nessas contas (`gapsFor()`). |
| Na maquete, a largura da coluna mudou só no posicionamento (176) e o CSS continuou desenhando 184: cada coluna invadia a vizinha. | Medida que muda tem de mudar em todos os lugares. Conferir com zoom a junção entre colunas e se o conteúdo mais largo (Equipment, títulos longos) ainda cabe. |
| Filho de pai com `layout: verticalBox` com âncoras lançou exceção e apagou o resto do estilo. | Sob layout box/grid, sem âncoras. Vertical estica a largura; horizontal estica a altura (`fixed-size: true` para impedir). |

## 5.5 Fontes

| O que aconteceu | A regra |
|---|---|
| Cinzel cortava o texto dos botões. | Cinzel (TTF) só em título de 11-12 px para cima. Texto pequeno e botões em fonte bitmap Verdana. Medir o texto no tamanho real. |
| Trocar a fonte "global" pelo `config.ini` (`[font] widget`) não mudou nada: só vale para widget sem `font:`, e quase tudo declara fonte. | Para trocar de verdade, apelido no motor (`g_fonts.setFontAlias`). Isso foi feito e depois **revertido** (ver abaixo). |
| A TTF Verdana tem altura de linha menor que a bitmap (14 vs 15-16): listas apertaram e texto empilhado em caixa fixa se sobrepôs (Soul/Cap do Equipment). | Ao trocar fonte, conferir caixas de altura fixa e texto de duas linhas. |
| A opção "Interface Font" (Classic/Sharp/Sharp Large) e a UI desenhada em resolução física funcionaram, mas foram **revertidas** em `40765e8`: a interface voltou à fonte bitmap; ficaram o DPI-aware e o HUD Scale automático. | Mudança de fonte global é cara (cortes em layouts de altura fixa, contorno sem versão hi-res, letras desencontradas no hinting). Se tentar de novo, o código está em `4de47a0`, `450521c` e `683f600`. |
| Textos com acento saíam errados nas TTF. | As fontes desenham **Latin-1**: texto com acento passa por `L1()` (`client_entergame/eldast_login.lua`) ou fica em inglês + tradução em `data/locales/pt.lua`. |

## 5.6 Escala e nitidez

| O que aconteceu | A regra |
|---|---|
| Cliente "embaçado" com o Windows em 125%: o exe não era DPI-aware e o Windows esticava a janela inteira. | O exe declara DPI por monitor (`ef0f478`). Teste rápido em exe antigo: Propriedades > Compatibilidade > DPI alto > "Aplicativo". |
| O HUD Scale do cliente desenha a UI pequena e estica: em escala fracionada (1,25×) tudo borra. | Para escala fracionada nítida é preciso desenhar a UI em resolução física (tentado em `450521c`, revertido). Hoje a recomendação é jogar em 1× ou 2×. |

## 5.7 Direção visual (o que o usuário aprovou e recusou)

| O que aconteceu | A regra |
|---|---|
| Protótipo da tela do jogo rejeitado: "sem profundidade, sem camadas", "peças de plástico", linhas grossas, chanfro repetido, vazios sem detalhe. | Dentro do jogo: camadas e sombra, poço escuro com sombra interna nos slots, chanfro só em peça grande, preencher vazios, Verdana no texto pequeno e Cinzel só grande. O visual "de fora do jogo" (login) **não** vai para dentro do jogo. |
| Janelas lisas quase pretas (`#0F1417`, fio de luz de 1 px, filete dourado, sombra projetada) agradaram mais que a pedra com grão. | A "textura" pedida não é obrigatoriamente grão: superfície lisa escura com camadas de sombra também serve. O rejeitado é degradê de plástico. |
| Trama de círculos do site e logo translúcida no fundo da HUD foram recusadas. | Fundo de jogo ganha profundidade só com **iluminação** (degradê claro suave). Ornamento só se vier entalhado na pedra, feito em editor de imagem. |
| Contraste "pior que a maquete": miolo e fundo eram iguais; faltavam a sombra e a linha de luz. | Medir pixel a pixel (miolo, fundo, borda) antes de mexer em tom. |
| Fundo `#0E1215` foi "perfeito" na maquete; no cliente, o salto painel/fundo pedia um tom mais claro. | Maquete e cliente divergem: conferir no cliente e ajustar (o fundo foi para ~`#111518`, vinheta de 0,55 para 0,35). |
| Arcos de vida/mana cobrados 3 vezes (sobra de imagem atrás, cor, serrilhado, legibilidade). | Antes de mostrar, comparar lado a lado com a referência, com zoom em cada estado (cheio, parcial, vazio, chão claro e escuro). No oficial a leitura vem do contorno escuro por fora. |
| Party frame: tentei casar a cor com os arcos (cor chapada) e foi recusado. | O usuário prefere degradê na vida; peças diferentes não precisam combinar entre si. |
| Layout do Refiller sem a estrutura de painéis da Forge. | Reaproveitar molduras e estilos do próprio cliente (Forge, MiniWindow) antes de inventar. |
| Navegação das Opções: o losango no item ativo saiu, texto ativo branco. | Pedido explícito; registrar ajustes finos assim na especificação. |

## 5.8 Processo

| O que aconteceu | A regra |
|---|---|
| Pedido de "protótipo" virou módulo inteiro implementado e commitado (Party HP). | Protótipo = **maquete** para aprovar (canvas de design). Só implementar depois do ok. |
| Protótipo em HTML solto no navegador não carregou imagens relativas e o usuário não conseguiu interagir. | Protótipo vai para o canvas de design (artifact do tipo Design), um artboard por variação, assets enviados. |
| Um commit por elemento e uma rodada de "reabre o cliente" por peça cansou. | Trabalhar em **lotes**: vários componentes, conferência sozinho com captura e zoom, uma rodada com o usuário, um commit por lote. |
| Terminal aberto junto do cliente. | Build para jogadores é sempre **Release** (`tools/eldast/build-windows.bat`). Nunca publicar RelWithDebInfo. |
| Link falhou com `LNK1104` (otclient.exe aberto). | Fechar o cliente antes de linkar (ou renomear o exe em uso). |
| Chave escrita à mão no `config.otml` "não era lida" e o cliente "não salvava". | O Claude roda como app MSIX: o `%APPDATA%` que ele edita é uma cópia virtualizada. Configurar o cliente pela opção do jogo, nunca editando `%APPDATA%` por fora. |
| Captura com `PrintWindow` às vezes sai em branco (~30 KB). | Capturar em laço e descartar arquivos pequenos. |
| Bug achado no caminho de outra tarefa. | Avisar e perguntar; não embutir no lote. |
