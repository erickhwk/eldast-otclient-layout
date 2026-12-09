# 2. Linguagem visual do Eldast (a especificação aprovada)

Tudo aqui foi aprovado pelo usuário, primeiro na maquete e depois no cliente. Os valores em px valem para
1920×1080 com a UI em 1×. Quando um valor do cliente difere da maquete, vale o do cliente (está indicado).

## 2.1 De onde partimos

| OTClient original (07/12) | Depois da "pedra do dragão" (07/12, `7f604e9`) |
|---|---|
| ![](imagens/antes/01-otclient-original.jpg) | ![](imagens/antes/02-pedra-do-dragao.jpg) |

O original é a pedra cinza do OTClient. O primeiro passo foi **tingir** as 516 texturas de pedra para o tom
do dragão da logo (azul-ardósia escuro), preservando o grão. Depois vieram a HUD nova, as janelas e o kit
(ver [04-elementos.md](04-elementos.md)).

## 2.2 Dois visuais que não se misturam

1. **Fora do jogo** (login, escolha de personagem, barra de cima, painel de baixo): a linguagem do **site**
   traduzida para imagem. Moldura dourada chanfrada, pedra escura em degradê, botões de ouro, Cinzel e
   Alegreya Sans em TTF grande. Gerado por `tools/eldast/gerar-login.py`.
2. **Dentro do jogo**: a pedra do próprio cliente, tingida e escurecida, com **camadas e sombra**; ouro só
   como acento (filete, losango, foco); texto pequeno em Verdana bitmap; Cinzel só em títulos.

Um protótipo que levou o visual de fora para dentro do jogo (degradês lisos, chanfro em tudo, Cinzel
pequena) foi rejeitado: "peças de plástico".

## 2.3 Princípios da HUD

- Otimizado para **16:9 (1920×1080)**; 21:9 só precisa se adaptar bem.
- O esqueleto do Tibia fica: mundo no centro, colunas de janelinhas dos lados, chat embaixo, slots escuros.
- **O que acontece no jogo fica na tela** (pelo menos como opção): cooldowns, party frame.
- Profundidade por **camada e sombra**, não por moldura dentro de moldura.
- **Nada** de moldura dourada no mapa, trama de círculos do site ou logo translúcida no fundo.

## 2.4 Camadas e cores

| Camada | Valor | Como é feito |
|---|---|---|
| Chassi (fundo atrás de tudo) | ~`#111518` (maquete `#0E1215`) | `ui/eldast/chassi.png` ladrilhado + `ui/eldast/luz.png` (degradês radiais claros no topo, `rgba(150,175,190,.08–.10)`, e vinheta 0,35) |
| Painel (janelinha) | `#192227` | miolo de `window.png` espelhado 2×2, brilho ×0,80, contraste ×1,12; borda 1 px `#040607`, fio de luz 1 px em cima/esquerda, sombra projetada, **6 px** entre painéis |
| Poço (slot, barra, chat) | `#07090b`–`#0b0f12` | 9-slice com sombra interna nas bordas, contorno preto |
| Mapa | só fio | 1 px cinza `#4b5a63` + contorno preto; sem chanfro, sem ouro |
| Janela grande | mesma pedra do painel | contorno 1 px preto + 1 px `rgba(75,90,99,.55)`; cabeçalho 27 px com véu claro e filete dourado |

## 2.5 Ouro (o mesmo do site)

| Nome | Hex | Uso |
|---|---|---|
| ouro luz | `#FFF1C8` | brilho máximo, hover de link |
| ouro claro | `#F0D28C` | hover de texto em botão de pedra, topo de aro |
| ouro | `#C59A4E` | aro em foco/hover, meio do filete, slider em hover |
| ouro escuro | `#7E5C24` | base de aro, fim do preenchimento do slider |
| filete | `#8F703A` | filete, rolagem, véu de janela travada (`#8F703A30`) |
| ouro texto | `#E2C383` | visto da caixa de marcar, títulos de seção, títulos grandes |

## 2.6 Texto

| Hex | Papel |
|---|---|
| `#C8BBA0` | creme da casa: títulos de janela e janelinha, texto de botão |
| `#F3E9D2` | aba ativa do chat, texto principal claro |
| `#A9B4BC` | aba inativa, rótulos secundários |
| `#9aa6ad` | tecla no slot de hotkey |
| `#FFFFFF` | item ativo da navegação das Opções (pedido do usuário) |
| `#dfdfdf`, `#c0c0c0` | texto original do cliente, mantido no conteúdo dos módulos |

## 2.7 Estados (aço azul, marrom e ouro)

- **Ativo/selecionado** = aço azul `#4E70A3 → #3E5E8F` + barra dourada à esquerda (navegação das Opções).
- **Hover de menu/lista** = marrom `#463D34 → #332D27`.
- **Foco** = aro `#C59A4E`.
- **Desabilitado** = 40% de opacidade.
- **Selecionado em lista** = `#2e3b42`; linhas alternadas `#121719` / `#1a2226`.

## 2.8 Fontes

| Fonte | Onde |
|---|---|
| `verdana-11px-antialised`, `verdana-11px-rounded`, `verdana-11px-monochrome` (bitmap) | todo texto pequeno |
| `Verdana Bold-11px` + contorno | números das barras do topo |
| `cipsoftFont` (bitmap) | `Button`, navegação das Opções |
| **Cinzel Bold** (TTF) | títulos: janelinha 11, `NewWindow` 12, janela grande 14; login 14-19 |
| **Alegreya Sans** (TTF) | só nas telas de fora do jogo |

TTF desenha só Latin-1 (texto com acento passa por `L1()`). Cinzel em botão pequeno corta o texto.
A troca global para Verdana TTF foi tentada e revertida (ver [05-licoes.md](05-licoes.md) §5.5).

## 2.9 Medidas da HUD

| Peça | Medida |
|---|---|
| Colunas laterais | no máximo 2 por lado, 176 px, 6 px entre elas |
| Barra do topo | HP e mana lado a lado, 16 px, 8 px entre elas; XP de 6 px por baixo, largura inteira; total 34 px |
| Cabeçalho da janelinha | 21 px (minimizada 26) |
| Barras de hotkey | 36 px cada; até 3 por lado e 3 embaixo |
| Rolagem da janelinha | 6 px, só quando transborda |
| Mapa | 11 sqm de altura, até 31 de largura ("Wide game view") |

## 2.10 Variações que foram descartadas (e por quê)

| Barra "clássica refinada" (escolhida) | Embutida no topo | Sobre o mapa | Com arcos |
|---|---|---|---|
| ![](imagens/prototipo/barra-classica-refinada.jpg) | ![](imagens/prototipo/barra-embutida.jpg) | ![](imagens/prototipo/barra-sobre-o-mapa.jpg) | ![](imagens/prototipo/barra-com-arcos.jpg) |

- Os arcos ficaram como **opção** que repete HP/mana; não substituem a barra.
- Abas do chat: três variações (refinada, contínua, mínima); a **contínua** venceu (a aba ativa é o próprio
  poço do chat).

![Variações das abas do chat](imagens/prototipo/abas-do-chat-variacoes.png)

- Party frame: três variações (janelinha lateral, placas no mapa, grade compacta); venceu **placas no mapa**.

![Variações do party frame](imagens/prototipo/party-variacoes.jpg)
