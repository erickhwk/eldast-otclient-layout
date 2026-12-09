# 6. Receita para o próximo layout

O objetivo é que o próximo layout custe uma fração deste. A maior parte do trabalho deste não foi desenhar:
foi **descobrir onde as coisas moram**, **descobrir pegadinhas do motor** e **refazer por falta de
aprovação**. As três coisas já estão escritas nos capítulos anteriores. Esta página é o roteiro.

## 6.1 Antes de começar (meio dia)

1. Ler [05-licoes.md](05-licoes.md) inteiro.
2. Abrir a galeria ([imagens/galeria/indice.md](imagens/galeria/indice.md)) e a tabela "Onde cada peça
   mora" ([04-elementos.md](04-elementos.md) §4.20): é o mapa do que existe.
3. Decidir o **escopo** com o usuário, por camada (nem tudo precisa mudar):
   - [ ] paleta global (tingimento das texturas)
   - [ ] fundo da HUD, mapa, colunas
   - [ ] barra do topo
   - [ ] janelinha lateral
   - [ ] hotkeys e chat
   - [ ] kit (`data/styles`): janela, botão, caixa, combo, campo, slider, abas, listas, rolagem, quadros
   - [ ] telas de fora do jogo
   - [ ] módulos com desenho próprio (Wheel, NPC trade, Store, janelas HTML)
4. Fazer um commit-marco antes de mexer (é a base para a galeria do novo layout:
   `python -I docs/eldast/layout/gerar-galeria.py <commit-marco>`).

## 6.2 Maquete (1 a 2 rodadas)

- Usar a oficina de [`ferramentas/prototipo/`](ferramentas/prototipo/) no canvas de design. `gerar_v2.py`
  já monta a HUD inteira a partir de um dicionário de configuração; trocar cores/texturas lá é mais barato
  que no cliente.
- Duas ou três variações por pergunta, sempre com as texturas reais do cliente.
- Aprovar **por escrito** o resultado: copiar [02-linguagem-visual.md](02-linguagem-visual.md) para um arquivo
  novo e trocar os valores. Esse arquivo é a especificação.

## 6.3 Trocar a paleta (a parte barata)

Quase toda a arte sai de scripts. Para uma paleta nova, mude as constantes e rode de novo:

| Script | O que mudar |
|---|---|
| `tools/eldast/tingir-pedra.py` | `TOM` (proporção R:G:B da pedra), `ESCURECER`, `CONTRASTE` |
| `tools/eldast/pedra-dragao.py` | `BASE` (commit com as texturas originais), pastas incluídas/fora; rodar sobre as **originais** |
| `tools/eldast/gerar-kit.py` | `POCO`, `ARO`, `ARO_HOVER`, `OURO` e os degradês de botão/slider/navegação no corpo das funções |
| `tools/eldast/gerar-quadros.py` | `PRETO`, `LUZ`, `SOMBRA`, `OURO`; `BASE` (commit de leitura) |
| `tools/eldast/gerar-barras.py` | `VERMELHO`, `AZUL`, `ROXO`, `AMARELO` (paradas do degradê) |
| `tools/eldast/gerar-chassi.py` | fatores de brilho do chassi, intensidade da luz e da vinheta, cor da borda do mapa |
| `tools/eldast/gerar-janelas.py` | brilho/contraste do corpo, véu do cabeçalho, sombra |
| `tools/eldast/gerar-hotkeys.py` | `TOPO`, `BASE`, `TOPO_PRESS`, `BASE_PRESS`, `ICONE` |
| `tools/eldast/gerar-login.py` | `OURO_*`, `PEDRA` |
| `tools/eldast/gerar-party.py` | degradê da placa |

E as cores escritas direto em `.otui`/`.lua` (texto, hover, linhas de lista). Para achar:

```powershell
git grep -n -E "#(C8BBA0|E2C383|C59A4E|8F703A|F3E9D2|A9B4BC|9aa6ad|0b0f12|121719|1a2226|2e3b42|3a474f)" -- data modules
```

> Sugestão para facilitar ainda mais: juntar todas essas constantes num `tools/eldast/paleta.py` importado
> por todos os geradores. Hoje cada script tem as suas.

## 6.4 Ordem de implementação recomendada

A ordem que teria evitado retrabalho (cada item = um lote = um commit):

1. **Paleta global** (tingimento). Muda tudo de uma vez e revela cedo o que destoa.
2. **Fundo, mapa e colunas** (chassi, luz, moldura do mapa, respiro). Define o contraste de tudo o resto.
3. **Janelinha lateral** (corpo, cabeçalho, botões, rolagem). Cuidado com a altura do cabeçalho (§6.5).
4. **Barra do topo, cooldowns, hotkeys e chat.**
5. **Kit em `data/styles`**, das peças mais usadas para as menos: botão, caixa, combo, campo, janela, slider,
   listas, rolagem, quadros. Sempre "só a pele", mesmas medidas.
6. **Telas de fora do jogo.**
7. **Módulos com desenho próprio** e **janelas HTML** (CSS próprio).

## 6.5 Checklist por lote

Antes de mexer:
- [ ] Achei onde mora (Inspect `Ctrl+Alt+I`, tabela §4.20) e quantos herdeiros tem (`git grep "< Estilo$"`).
- [ ] Estilo novo tem nome único e prefixado (`git grep "^Nome <"`).
- [ ] Vou manter as medidas? Se não, listei quem depende delas (margens fixas, contas de altura no Lua).

Arte:
- [ ] Gerada por script em `tools/eldast/`, lendo de commit fixo.
- [ ] Peça com muitos herdeiros: mesmo atlas, mesmas coordenadas.
- [ ] 9-slice: degradê só nas bordas, miolo liso; **miolo ≥ ~64 px** se cobre área grande (`ampliar_9slice`).
- [ ] Nome de arquivo sem espaço, parênteses ou acento.

Código:
- [ ] Lint sem ERRO (`ferramentas/otui_lint.py`).
- [ ] Estado novo num estilo do kit: dei os mesmos estados aos derivados com `image-source` próprio.
- [ ] Valor normal declarado no corpo quando o `$estado` muda uma propriedade.
- [ ] Sem âncora sob layout box; `\n` em `.otui` como dois caracteres.

Conferência:
- [ ] Reiniciei o cliente (mudou `data/styles`/`corelib`/`.otmod`).
- [ ] `otclient.log` limpo.
- [ ] Captura + `lado_a_lado.py` com zoom, cada estado, chão claro e escuro.
- [ ] Varri as telas que herdam (Market, Store, Forge, Cyclopedia, NPC trade, Opções, VIP, Hotkeys,
      analisadores com várias janelas abertas).
- [ ] Memória estável no Gerenciador de Tarefas depois de alguns minutos no jogo.

Fechamento:
- [ ] Uma rodada com o usuário, com imagens.
- [ ] Um commit `eldast: ...` com o gerador junto.
- [ ] Especificação atualizada com os ajustes finos que ele pediu.
- [ ] Lição nova em [05-licoes.md](05-licoes.md) se algo deu errado.

## 6.6 Arquivos que este layout tocou (o inventário)

Estilos globais (`data/styles`): `10-buttons`, `10-checkboxes`, `10-comboboxes`, `10-listboxes`,
`10-panels`, `10-scrollbars`, `10-textedits`, `10-windows`, `30-calendar`, `30-minimap`, `30-miniwindow`,
`30-statsbar`, `40-outfitwindow`.

Corelib: `ui/uiminiwindow.lua`, `ui/uiminiwindowcontainer.lua`, `ui/uiscrollbar.lua`, `const.lua`.

Módulos centrais da HUD: `game_interface` (`gameinterface.otui/.lua`, `widgets/statsbar.lua`),
`game_console`, `game_cooldown`, `game_actionbar`, `game_healthinfo`, `game_mainpanel`, `game_bigmap`,
`game_minimap`, `game_partyhud`, `game_healthcircle`, `client_options`, `startup`.

Janelinhas ajustadas pela altura do cabeçalho (21 módulos): procure `id: miniwindowTitle`.

Telas de fora do jogo: `client_entergame`, `client_topmenu`, `client_bottommenu`, `client_background`.

C++: `src/framework/platform/win32window.cpp` (DPI), `src/client/protocolgameparse.cpp` (party, NPC),
`src/client/game.cpp`/`protocolgamesend.cpp` (greet do NPC), `src/client/uimap.h`.

Para a lista completa de `.otui`, `.css` e `.html` alterados desde o original:

```powershell
git diff --name-only 37377a9 HEAD -- '*.otui' '*.css' '*.html' '*.lua'
```

## 6.7 Ferramentas (todas em `docs/eldast/layout/`)

| Ferramenta | Para quê |
|---|---|
| `gerar-galeria.py` | folhas de antes/depois de todas as imagens alteradas desde um commit |
| `ferramentas/captura.ps1` | captura a janela do cliente de teste (PrintWindow) |
| `ferramentas/ronda.ps1` | captura a cada 1,5 s enquanto alguém navega; descarta as em branco |
| `ferramentas/lado_a_lado.py` | referência e cliente lado a lado, com recorte e zoom |
| `ferramentas/otui_lint.py` | lint de `.otui` (indentação, casts inválidos, estados, âncoras sob layout, colisão de estilo...) |
| `ferramentas/prototipo/` | oficina da maquete no canvas (geradores, texturas, artboards publicados) |
