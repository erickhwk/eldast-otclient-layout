# Layout do Eldast no OTClient — documentação completa

> Este repositório é uma cópia pública da documentação que vive em `docs/eldast/layout/` do cliente
> OTClient do Eldast (fork do [OTClient Redemption](https://github.com/opentibiabr/otclient)). Os caminhos
> citados (`data/styles`, `modules/...`, `tools/eldast/...`) são do repositório do cliente; os geradores de arte
> de `tools/eldast/` estão copiados aqui. Os e-mails das capturas de login foram borrados e os sprites de item
> extraídos do cliente (`ferramentas/prototipo/mock/i`) ficaram de fora.

Registro do redesign da interface feito em 07 e 08/12/2026: tudo o que mudou, como foi feito, o que deu
errado e como fazer o próximo layout com muito menos sofrimento.

| Antes (OTClient original) | Depois (08/12/2026) |
|---|---|
| ![](imagens/antes/01-otclient-original.jpg) | ![](imagens/hud/hud-completa.jpg) |

## Capítulos

| # | Arquivo | Leia quando |
|---|---|---|
| 1 | [01-processo.md](01-processo.md) | for começar qualquer trabalho de layout: o fluxo maquete → aprovação → lote → conferência → commit → publicação |
| 2 | [02-linguagem-visual.md](02-linguagem-visual.md) | precisar de uma cor, medida, fonte ou estado; ou quiser saber o que foi aprovado e recusado |
| 3 | [03-tecnicas-do-motor.md](03-tecnicas-do-motor.md) | for fazer um efeito (sombra, degradê, hover, atlas) ou mexer na arte gerada por script |
| 4 | [04-elementos.md](04-elementos.md) | for mexer numa peça específica: como ficou, onde mora, commits e armadilhas |
| 5 | [05-licoes.md](05-licoes.md) | **sempre**, antes de começar |
| 6 | [06-receita-novo-layout.md](06-receita-novo-layout.md) | for fazer outro layout: roteiro, ordem, checklist, onde trocar a paleta |
| — | [imagens/galeria/indice.md](imagens/galeria/indice.md) | quiser ver **cada imagem alterada, antes e depois** (614 imagens) |

## Resumo em 10 linhas

1. A interface inteira foi **tingida** para o tom do dragão da logo (`tools/eldast/pedra-dragao.py`).
2. A HUD ganhou **fundo único** com luz, mapa com fio de 1 px, **barra do topo** "clássica refinada" (HP
   vermelho, mana, manashield, XP), cooldowns na vertical dentro do mapa.
3. A **janelinha lateral** ganhou corpo escuro com sombra, cabeçalho de 21 px, botões que aparecem no hover,
   rolagem fina e 6 px de respiro.
4. **Hotkeys e chat** em poço escuro; abas "contínuas".
5. O **kit** (`data/styles`) foi trocado "só na pele": janela, botão, caixa, combo, campo, slider, listas,
   rolagem e quadros.
6. **Party frame** em placas sobre o mapa; **Map View** que ocupa as duas colunas da direita.
7. Telas de **fora do jogo** (login, personagens) na linguagem do site.
8. Cliente **DPI-aware** e HUD Scale automático. A troca global de fonte foi tentada e revertida.
9. Toda arte nova sai de **scripts** em `tools/eldast/`: trocar a paleta = mudar constantes e rodar de novo.
10. O erro mais caro: um 9-slice com miolo de 2 px que vazava **gigas de RAM** (ver lições).

## Como manter esta documentação

- Imagem nova ou alterada: rode `python -I docs/eldast/layout/gerar-galeria.py` (na raiz do repo) para
  refazer a galeria.
- Lição nova: uma linha em [05-licoes.md](05-licoes.md), no formato "o que aconteceu → a regra".
- Peça nova: uma seção em [04-elementos.md](04-elementos.md) e uma linha na tabela §4.20.
- `docs/` não entra no pacote dos jogadores (`build-otc.sh` só empacota `init.lua`, `data`, `modules`, `mods`...).
