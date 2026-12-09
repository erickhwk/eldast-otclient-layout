# 1. Como trabalhar num layout (o processo que funcionou)

O primeiro redesign levou 3 dias (07 e 08/12/2026), 86 commits e muitas rodadas de "abre o cliente".
Quase todo o retrabalho veio de três coisas: implementar antes de aprovar, mudar uma peça por vez, e
descobrir pegadinhas do motor no cliente em vez de antes. Este é o fluxo que acabou funcionando.

```
  1. Inventário        2. Maquete           3. Aprovação         4. Lote no cliente        5. Conferência
  (o que existe,  -->  (canvas de design, -> (o usuário escolhe, -> (geradores de arte +  --> (captura, zoom,
   onde mora)          2-3 variações)        ajusta à mão)          .otui/.lua, lint)         log limpo)
                                                                                                 |
  8. Publicação  <--  7. Commit do lote  <--  6. Uma rodada com o usuário  <--------------------+
```

---

## 1.1 Inventário antes de desenhar

Antes de qualquer maquete, saiba **onde cada peça mora no código** e **quantos herdeiros ela tem**. A
tabela "Onde cada peça mora" de [04-elementos.md](04-elementos.md) e a lista de arquivos de
[06-receita-novo-layout.md](06-receita-novo-layout.md) são o ponto de partida. Para cada estilo do kit:

```powershell
# quantas telas usam um estilo (troque Button pelo estilo)
git grep -c -E "^\s+Button$|< Button$|^Button$" -- modules data | Measure-Object -Sum -Property Count
# quem herda dele (e pode ter image-source próprio)
git grep -n -E "< Button$" -- modules data
```

No Inspect do cliente (`Ctrl+Alt+I`) o mouse sobre um widget mostra id, estilo, arquivo `.otui` e
referências Lua. É o jeito mais rápido de achar "de onde vem isso".

## 1.2 Maquete no canvas de design

- **Protótipo é maquete, não código.** Nada vai para o cliente antes do ok.
- A maquete vai para o **canvas de design** (artifact do tipo Design no claude.ai), um artboard por variação,
  2-3 variações por pergunta. HTML solto no navegador não serviu (imagens relativas não carregam e o usuário
  não interage).
- Canvas desta rodada: "Eldast — Modernização da HUD" (slug `ab9e3bb7-6c6d-49d0-bc43-d6450382f73f`), páginas
  HUD atual, Janelas, Party e Histórico. Rodadas superadas vão para Histórico.
- A oficina que gera os artboards está em [`ferramentas/prototipo/`](ferramentas/prototipo/):
  `gerar_v2.py` (HUD configurável por dicionário: largura, colunas, barras, chat, arcos), `gerar_janelas.py`
  (janelinha e janela grande), `gerar_party.py` (frame de party), `abas.py` (variações das abas do chat),
  `previa.py` (troca os blobs por arquivos locais para tirar print com o Chrome headless). Texturas em
  `ferramentas/prototipo/mock/`. A receita completa de geração e republicação está no topo de cada script.
- Use as **texturas reais do cliente** na maquete (recortes dos PNG do `data/images`). Maquete com CSS
  inventado vira "plástico" e não sobrevive à implementação.
- O usuário edita artboards à mão no canvas. Antes de republicar, compare com a última versão publicada para
  não apagar a edição dele.

Prévias aprovadas desta rodada (em `imagens/prototipo/`):

| HUD aprovada (16:9) | Janela grande | Janelinha lateral |
|---|---|---|
| ![](imagens/prototipo/hud-aprovada-16x9.jpg) | ![](imagens/prototipo/janela-grande.jpg) | ![](imagens/prototipo/janelinha-lateral.jpg) |

## 1.3 Aprovação e especificação

O que foi aprovado vira **especificação escrita** com valores (cor hex, px, estados) antes de implementar.
A desta rodada está em [02-linguagem-visual.md](02-linguagem-visual.md). Ajuste fino pedido depois ("tira o
losango, texto branco") entra na especificação na hora, senão volta na próxima rodada.

## 1.4 Implementar em lotes

Um **lote** = um conjunto de peças que se testa numa só abertura do cliente e vira um commit. Exemplos de
lotes desta rodada: "HUD nova" (barra do topo + cooldowns + fundo + mapa), "janelinha lateral", "barras de
hotkey e chat", "kit das Opções", "kit padrão", "quadros internos", "listas e rolagem".

Dentro do lote:

1. **Arte por script.** Toda imagem nova sai de um gerador Python/Pillow em `tools/eldast/` (ver
   [03-tecnicas-do-motor.md](03-tecnicas-do-motor.md) §3.6). Nada de PNG solto sem receita: o próximo layout
   troca a paleta no script e roda de novo.
2. **Só a pele primeiro.** Manter alturas e larguras originais sempre que der (o kit das Opções manteve as
   alturas; o botão de 26 px da maquete teria estourado dezenas de layouts fixos).
3. **Lint** em todo `.otui` mexido:
   ```powershell
   python ferramentas/otui_lint.py --repo D:/Forsaken/eldast-otclient --quiet-info <arquivos ou pasta>
   ```
   ERRO tem de ir a zero. (O caminho é relativo a `docs/eldast/layout`.)
4. **Mudou `data/styles`, `corelib` ou `.otmod` → reiniciar o cliente.** O resto recarrega com
   `g_modules.getModule('x'):reload()` no terminal (`Ctrl+T`). Nunca recarregue o `game_interface`.

## 1.5 Conferir sozinho antes de mostrar

1. Abrir o cliente do repositório (atalho "OTClient Eldast") contra o servidor de teste local
   (`docker/teste/compose.yml` no forsaken-server, com uma conta de teste).
2. Ler o `otclient.log` (raiz do repo, recriado a cada execução): `failed to apply style`, `ERROR`,
   `unable to`, `could not`. Log limpo não é opcional.
3. Capturar a janela: [`ferramentas/captura.ps1`](ferramentas/captura.ps1) `-Saida x.png` (PrintWindow; algumas
   saem em branco, ~30 KB, descarte). Para passar por várias telas de uma vez, [`ferramentas/ronda.ps1`](ferramentas/ronda.ps1)
   captura a cada 1,5 s enquanto a pessoa navega.
4. Comparar com a maquete com zoom:
   ```powershell
   python ferramentas/lado_a_lado.py maquete.png cliente.png --crop x1,y1,x2,y2 --zoom 4 --out cmp.png
   ```
   Item por item: cor, opacidade, contorno, alinhamento, espaçamento, cortes de texto, e **cada estado**
   (normal/hover/pressionado/desabilitado/marcado; cheio/parcial/vazio; chão claro e escuro).
5. Medir pixel a pixel quando o usuário disser "o contraste está pior": miolo, fundo e borda em hex.
6. Abrir o resto do cliente que herda o que mudou (Market, Store, Forge, Cyclopedia, NPC trade, Opções,
   VIP, Hotkeys) e olhar se algo quebrou.

## 1.6 Uma rodada com o usuário, um commit

Mostre o lote com imagens (não com descrição). Ajustes pedidos entram no mesmo lote. Quando ele aprovar,
**um commit** no `eldast-otclient`:

```
eldast: <o que mudou, do ponto de vista de quem joga>

- detalhe 1
- detalhe 2
Peças geradas por tools/eldast/<gerador>.py.
```

Correção usa `fix(<módulo>): ...`. Arte nova acompanha o script que a gera.

## 1.7 Publicar para jogadores (só quando pedirem)

1. `tools\eldast\build-windows.bat` (Release; o link falha com o cliente aberto: feche-o).
2. Conferir nomes de arquivo novos/alterados: nada com espaço ou parênteses.
3. `sh D:/Forsaken/eldast-instalador/publicar-otc.sh`: monta o pacote do **HEAD**, troca `init.lua` para
   produção, sobe os arquivos do updater e o instalador.
4. Conferir o updater (`POST /otc/updater.php` → o checksum do `otclient.exe` igual ao do pacote).
   Quem tem o cliente recebe a atualização ao abrir.

## 1.8 Ambiente: armadilhas da máquina

- O Claude roda como app MSIX: o `%APPDATA%` que ele lê e escreve é uma cópia virtualizada. Configuração do
  cliente se muda pela opção do jogo, não editando `config.otml` por fora.
- No Release o log só grava `warning` para cima depois da partida.
- Windows a 125% + cliente antigo sem DPI-aware = tudo borrado; o exe atual já é DPI-aware.
