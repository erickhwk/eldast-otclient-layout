# 3. Técnicas do motor (como cada efeito foi feito)

O OTClient não tem CSS de verdade: não tem degradê, sombra, `clip-path` nem transição. Tudo isso vira
**imagem** ou **Lua**. Esta página junta o que funcionou e como, para não redescobrir no próximo layout.

## 3.1 O que dá e o que não dá em OTUI

| Efeito do site / da maquete | Em OTUI | Como fazer |
|---|---|---|
| Cor sólida, borda reta de 1 px | dá | `background-color`, `border: 1 #rrggbb` (largura **e** cor) |
| Degradê (`linear-gradient`) | não | PNG pré-renderizado. No 9-slice, degradê só nas bordas (o miolo repete) |
| Chanfro (`clip-path`) | não | PNG com alfa, desenhado em 4× e reduzido (LANCZOS). Só em peça grande |
| Sombra projetada (`box-shadow`) | não | Filho com margem negativa, 9-slice com miolo transparente, primeiro filho, `phantom: true` |
| Sombra interna (poço) | não | PNG 9-slice com a sombra desenhada na borda de cima |
| Hover, pressionado, marcado, foco, desabilitado | dá | `$hover`, `$pressed`, `$checked`, `$on`, `$focus`, `$disabled`, combinações (`$hover !focus`) |
| Transição/animação | não | `scheduleEvent`/`cycleEvent` no Lua (reflexo do cartão de personagem), ou shader com o tempo vindo do Lua |
| Opacidade | dá | `opacity`, alfa no hex (`#RRGGBBAA`), `image-color` com alfa |
| Tingir uma imagem clara | dá | `image-color` (barra da party: PNG branco tingido pela cor da vida) |
| Fonte web | dá, via TTF | `ttf-font: Cinzel-Bold` + `ttf-font-size: 14`; só Latin-1 |
| Blend, máscara | não | Pré-compor no PNG |

**Propriedade mudada dentro de `$hover`/`$on` não volta sozinha:** declare o valor normal também no corpo
do estilo. A ordem dos blocos `$` decide quem vence.

## 3.2 9-slice (`image-border`) repete, não estica

O motor desenha bordas e miolo de uma imagem 9-slice **repetindo** cada pedaço no tamanho original. Dois
efeitos disso:

1. **Degradê no miolo vira faixas.** Degradê e sombra ficam só nas bordas; o miolo é liso (ou uma textura
   que ladrilha sem emenda, como a pedra espelhada 2×2 do `janela-corpo.png`).
2. **Miolo pequeno em widget grande = vazamento de memória.** Um miolo de 2 px num painel de 1500×800
   viram ~400 mil quadrados por quadro. Foi o crash de `3f3f6dd` (cliente a 10 GB). Regra: miolo de pelo
   menos ~64 px em qualquer imagem que cubra área grande. A função `ampliar_9slice(img, borda, lado)` de
   `tools/eldast/gerar-chassi.py` amplia a imagem repetindo miolo e bordas **dentro do PNG**: o desenho na
   tela fica idêntico e o motor gera poucas dezenas de quadrados.

Como medir: abra o cliente, deixe-o parado no jogo e acompanhe a memória no Gerenciador de Tarefas por
alguns minutos de caça. Subindo sem parar = algum 9-slice com miolo pequeno.

## 3.3 Sprites e atlas (`image-clip`)

Botões com estados ficam num sprite só; cada estado é um `image-clip`. Exemplos:

- `data/images/ui/miniwindow_buttons.png` (140×42): 10 colunas de 14 px (minimizar 0, maximizar 14, fechar 28,
  voltar 42, filtro 56, alternar 70, travar 84, destravar 98, menu 112, nova janela 126); linhas normal 0 /
  hover 14 / pressionado 28.
- `ui/eldast/caixa-marcar.png` 14×84: 6 linhas de 14 (normal, hover, marcada, marcada+hover, desabilitada,
  desabilitada+marcada).
- `ui/eldast/coluna-botoes.png` 36×32: colunas normal/hover/pressionado/desabilitado, linhas ▶ e ◀.

**Redesenhar no mesmo atlas** é a técnica preferida para peça com muitos herdeiros: `botao-kit.png` tem as
mesmas coordenadas do `buttons.png` original (0 0 normal, 0 20 pressionado), e o `scrollbar.png` novo foi
desenhado sobre o mesmo layout do antigo. Nenhum `.otui` de módulo precisou mudar.

## 3.4 Sombra projetada e véus

- **Sombra:** filho `eldastSombra`, **primeiro** filho (desenha antes), `anchors.fill: parent`, margens
  `-3 -4 -6 -4`, `image-source: /images/ui/eldast/sombra`, `image-border: 10`, miolo transparente,
  `phantom: true`. No login a mesma ideia com `sombra.png` 160×160 e borda 48.
- **Véu de cabeçalho:** `janela-cabecalho.png`, branco 4% → 0, 9-slice por cima do corpo.
- **Janela travada:** `setBackgroundColor('#8F703A30')` no cabeçalho (véu dourado), em vez da borda vermelha.
- **Iluminação do fundo:** `luz.png` 480×270 esticada sobre a tela inteira com `image-smooth: true`
  (filho `eldastLuz` do `gameRootPanel`, primeiro, phantom).

## 3.5 Lua que acompanha o estilo

O `.otui` não reage a coisas como "mouse em cima do cabeçalho". Os ganchos que a casa pôs no `corelib`:

| Gancho | Onde | O que faz |
|---|---|---|
| `UIMiniWindow:eldastUpdateHeaderButtons()` | `corelib/ui/uiminiwindow.lua` | minimizar/fechar a 35% fora do hover; filtro, menu, nova janela e cadeado só com o mouse no cabeçalho; travada = cadeado fixo |
| `&eldastThin` | `corelib/ui/uiscrollbar.lua` | rolagem fina: esconde o slider quando não há o que rolar |
| `&eldastKnob` / filho `eldastFill` | `corelib/ui/uiscrollbar.lua` | slider das Opções: pegador de tamanho fixo e parte preenchida até o meio do pegador |
| `gapsFor()` | `corelib/ui/uiminiwindowcontainer.lua` | soma o espaço de 6 px entre janelinhas nas contas de `fitAll`/`fits` |

Variável de estilo começa com `&` (`&gap: 6`) e é lida no Lua como campo do widget.

## 3.6 Arte por script (o mais importante para o próximo layout)

Toda imagem da casa sai de um script Python/Pillow em `tools/eldast/`. Rodar de novo dá sempre o mesmo
resultado, porque os scripts leem as texturas de **um commit fixo** (via `git show`), nunca o PNG em disco.

| Script | Gera | Lê de |
|---|---|---|
| `tingir-pedra.py` | o filtro "pedra do dragão" (`tingir_px`, `tingir(img, caixa, pular)`) | — |
| `pedra-dragao.py` | 516 texturas tingidas + cores sólidas cinza em `.otui/.lua/.html/.css` + `filete-ouro.png` | commit `72ec741` |
| `gerar-login.py` | tudo de `client_entergame/images/eldast/` (moldura, botões, campos, cartões, ícones) | do zero (4× + LANCZOS) |
| `gerar-chassi.py` | `chassi`, `luz`, `mapa-borda`, `coluna-botoes`, `poco`, `aba-chat` + `ampliar_9slice` | `background_dark.png` tingido |
| `gerar-barras.py` | barras do topo (HP/mana/manashield/XP) e `barra-trilho` | do zero |
| `gerar-janelas.py` | janelinha: `janela-corpo`, `janela-cabecalho`, `rolagem`, `sombra`, `alca` | `window.png` tingido |
| `gerar-hotkeys.py` | setas `hk-*`, `console-botoes`, `barra-fundo`, `hk-slot`, `hk-slot-item`, `botao-pedra` | sprites originais (recorta o ícone e recompõe) |
| `gerar-kit.py` | kit: caixa de marcar, slider, navegação, combo, botão Qt e do kit, campo, janela, linha de painel, `scrollbar.png` | do zero + `window.png` |
| `gerar-quadros.py` | 9 quadros chanfrados + `window_new.png` refeitos nas próprias imagens | commit `a776702` |
| `gerar-bigmap.py` | botões e rosa do Map View | do zero + `automap_rose.png` |
| `gerar-party.py` | peças do frame de party (degradê, losango) | do zero |

Rodar (na raiz do repo):

```powershell
python -I tools/eldast/gerar-kit.py
```

Padrões dentro dos scripts que valem copiar:

- `S = 4`: desenhar em 4× e reduzir com `Image.LANCZOS` (chanfro e ícone suaves).
- `degrade(h, paradas)` / `gradiente(h, [(pos, cor)])`: lista de cores por linha.
- `lerp(a, b, t)`.
- Recompor ícone: recortar os pixels claros do sprite original e colar sobre um botão novo (`gerar-hotkeys.py`).
- Constantes de cor no topo do arquivo: trocar a paleta = mudar essas constantes e rodar de novo.

## 3.7 Tingimento em massa

`pedra-dragao.py` muda **só pixel cinza** (saturação < ~0,25) e deixa ícone, ouro, vermelho e texto claro
(luminância ≥ 170) como estão. Também troca cores sólidas cinza em `background-color`,
`setBackgroundColor(`, `background:` e strings `"#xxxxxx"` do Lua. Pastas fora: `client_entergame`,
`client_background`, `game_shaders`, `game_healthcircle` e `data/images/ui/eldast`. Arquivo com espaço ou
parênteses no nome é pulado (o updater trava).

Cuidado: imagem que não existia no commit base é lida do disco; se ela estiver numa pasta tingida, rodar de
novo tinge duas vezes. Antes de rodar, confira o `git diff` dos PNG.

## 3.8 Estilos de herança e companheiros

- Estilo derivado de `ComboBox`, `TabBar` ou `PopupMenu` precisa dos companheiros (`<Nome>PopupMenu`,
  `<Nome>Button`, `<Nome>Panel`).
- `Label` é `phantom` (não recebe clique nem tooltip); use `phantom: false` se precisar.
- Filho com `id` vira campo do pai e **vence o método**: nunca `id: close/hide/show/destroy/move/clear`.
- `g_ui.createWidget('Estilo', pai)`: sempre com pai.
- Barras do topo: o `UIStatsBar` escolhe a imagem por `/images/bars/horizontal_<tipo>_progressbar_<tamanho>[_<pct>]`;
  um `statsbar-size: eldast` troca todas de uma vez.

## 3.9 Shader de UI

Os arcos de vida/mana (`game_healthcircle/arc.frag`) são um shader de fragmento sobre um canvas mínimo
(`arc_canvas.png` 4×4). Os dados entram **pela cor da imagem** (`image-color`: fração, tipo, tamanho do
pixel). Antialias com SDF no shader. O tempo (`u_Time`) não chega utilizável no shader de widget: pulso e
animação são calculados no Lua e passados pela cor.

## 3.10 Escala e DPI

- O exe declara DPI por monitor (`SetProcessDpiAwarenessContext(-4)` em `win32window.cpp`) antes de criar a
  janela; `WM_DPICHANGED` atualiza `g_window.getSystemDisplayDensity()`.
- HUD Scale: 0 = Auto (segue o Windows, arredondado em 0,25), 1..9 = 1,0× a 3,0× em passos de 0,25.
- A UI é desenhada pequena e esticada: em escala fracionada fica suave. A versão em resolução física foi
  revertida em `40765e8` (o código está em `450521c` se quiser retomar).
