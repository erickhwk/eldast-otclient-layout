"""Kit de componentes do Eldast (etapa 3; linguagem da "janela grande" aprovada no canvas
"Eldast — Modernização da HUD", página Janelas).

Gera em data/images/ui/eldast/ (pasta que o pedra-dragao.py não tinge):
  caixa-marcar.png  14x84  caixa de marcar em poço, 6 linhas de 14x14 (passo 14):
                           0 vazia / 1 vazia hover / 2 marcada / 3 marcada hover /
                           4 desabilitada / 5 desabilitada marcada
                           De fora para dentro: aro 1 px cinza rgba(75,90,99,.6) (hover dourado #C59A4E),
                           1 px preto, poço #07090b 10x10 com sombra interna em cima, visto #E2C383.
                           Desabilitada = 40% de opacidade.
  caixa-marcar-12.png 12x72 a mesma caixa em 12 px (CheckBox do kit padrão), mesmas 6 linhas (passo 12)
  botao.png         22x100 botão Qt de pedra, 5 linhas de 20 (9-slice border 4; miolo liso para ladrilhar em
                           qualquer altura, o degradê fica nas bordas): 0 normal (#3a454c -> #232b30) /
                           1 hover (clareia) / 2 pressionado (afunda, sombra interna) / 3 principal (aro
                           dourado rgba(143,112,58,.85)) / 4 principal hover
  botao-kit.png     43x40  Button do kit padrão: mesmas coordenadas do buttons.png original (0 0 normal,
                           0 20 pressionado), para não desalinhar quem herda o estilo com imagem própria
  campo.png         12x24  TextEdit em poço: 0 normal (aro cinza), 12 em foco (aro #C59A4E);
                           9-slice border 2 com border-top 3 (a sombra interna fica na borda, não no miolo)
  janela.png        404x425 moldura de Window/MainWindow: aro cinza + preto, fio de luz, cabeçalho de 27 px com
                           véu claro e filete dourado embaixo, corpo de pedra (window.png x0,80, contraste x1,12,
                           espelhado 2x2: período de 392 px, igual ao miolo, para ladrilhar sem emenda).
                           9-slice border 6, border-top 27
  ../scrollbar.png  36x74  barras de rolagem do kit (VerticalScrollBar/HorizontalScrollBar), redesenhadas NO MESMO
                           atlas do original (nenhum clip muda): setas 12x12 em poço com chevron cinza (pressionada
                           dourada) em 0,0/12,0/0,12/12,12 e 0,50/12,50/0,62/12,62; pegador de pedra vertical 0,24
                           12x14 e horizontal 12,26 12x12; trilhos em poço de 6 px: vertical 24,0 12x74 e
                           horizontal 0,38 24x12
  slider-trilho.png 8x10   trilho do slider horizontal: poço de 6 px (linhas 2..7) com 1 px preto em volta,
                           linhas 0 e 9 transparentes; 9-slice só nas laterais (border-left/right 2)
  slider-cheio.png  1x6    parte preenchida (degradê #a8844a -> #7E5C24), esticada na largura
  slider-pegador.png 36x16 pegador de pedra 12x16 (degradê #3a454c -> #232b30, fio de luz em cima),
                           aro 1 px dourado rgba(143,112,58,.8) e 1 px preto; colunas: normal 0 /
                           hover 12 (aro #C59A4E) / pressionado 24 (pedra mais escura)
  nav-item.png      115x60 item da navegação lateral das Opções, 3 linhas de 20: 0 normal (transparente),
                           1 hover (marrom #463D34 -> #332D27, fio de luz), 2 ativo (aço azul #4E70A3 -> #3E5E8F
                           da esquerda para a direita, barra dourada #E2C383 de 2 px à esquerda)
  combo.png         91x100 combobox Qt em poço, 5 linhas de 20 (9-slice border 2, direita 22):
                           0 normal (aro cinza, seta cinza) / 1 hover (aro #C59A4E) / 2 aberto ou pressionado
                           (aro e seta dourados) / 3 desabilitado (40%) / 4 fundo da lista aberta (sem seta e sem sombra
                           interna, porque o miolo é ladrilhado na altura da lista)
  linha-painel.png  100x100 moldura do SmallReversedQtPanel (linhas das Opções), mesmo recorte do original
                           2pixel_up_frame_borderimage_dark_reversed: tudo transparente menos a borda de baixo
                           (recorte 2,98 96x2), um fio #3a474f que some para a direita, esticado na largura
  nav-poco.png      12x12  fundo da navegação: poço translúcido (preto 35%), 1 px preto, sombra interna
                           em cima e 1 px de luz embaixo (9-slice border 3)

Peças planas (poço, aro, visto) são desenhadas do zero; peça de pedra parte da textura original
(git show 72ec741:<caminho>) + tingir() de tools/eldast/tingir-pedra.py, nunca de PNG já tingido.

Uso: python -I tools/eldast/gerar-kit.py   (na raiz do repo)
"""
import os
from PIL import Image, ImageDraw, ImageEnhance, ImageOps

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(RAIZ, 'data', 'images', 'ui', 'eldast')

POCO = (7, 9, 11, 255)
ARO = (75, 90, 99, 153)
ARO_HOVER = (197, 154, 78, 255)
OURO = (226, 195, 131, 255)
SS = 8  # supersampling do visto


def visto(n=14):
    """Visto dourado antialiasado, desenhado em SS x e reduzido."""
    g = Image.new('RGBA', (n * SS, n * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    k = (n - 4) / 10
    pts = [(3.7, 6.5), (6.0, 8.8), (10.3, 4.0)]
    pts = [((2 + (x - 2) * k) * SS, (2 + (y - 2) * k) * SS) for x, y in pts]
    d.line(pts, fill=OURO, width=int((1.9 if n >= 14 else 1.6) * SS), joint='curve')
    return g.resize((n, n), Image.BOX)


def caixa(aro, marcada, alfa=1.0, n=14):
    img = Image.new('RGBA', (n, n), (0, 0, 0, 0))
    px = img.load()
    for x in range(n):
        for y in range(n):
            if x in (0, n - 1) or y in (0, n - 1):
                px[x, y] = aro
            elif x in (1, n - 2) or y in (1, n - 2):
                px[x, y] = (0, 0, 0, 255)
            elif y == 2:
                px[x, y] = (2, 3, 4, 255)
            elif y == 3:
                px[x, y] = (4, 6, 7, 255)
            else:
                px[x, y] = POCO
    if marcada:
        img = Image.alpha_composite(img, visto(n))
    if alfa < 1.0:
        r, g, b, a = img.split()
        img = Image.merge('RGBA', (r, g, b, a.point(lambda v: int(v * alfa))))
    return img


def caixa_marcar(n=14):
    estados = [
        caixa(ARO, False, n=n), caixa(ARO_HOVER, False, n=n),
        caixa(ARO, True, n=n), caixa(ARO_HOVER, True, n=n),
        caixa(ARO, False, 0.4, n=n), caixa(ARO, True, 0.4, n=n),
    ]
    out = Image.new('RGBA', (n, n * len(estados)), (0, 0, 0, 0))
    for i, e in enumerate(estados):
        out.paste(e, (0, n * i))
    return out


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(len(a)))


def slider_trilho():
    img = Image.new('RGBA', (8, 10), (0, 0, 0, 0))
    px = img.load()
    for x in range(8):
        for y in range(1, 9):
            if y in (1, 8) or x in (0, 7):
                px[x, y] = (0, 0, 0, 255)
            elif y == 2:
                px[x, y] = (2, 3, 4, 255)
            else:
                px[x, y] = POCO
    return img


def slider_cheio():
    img = Image.new('RGBA', (1, 6))
    for y in range(6):
        img.putpixel((0, y), lerp((168, 132, 74, 255), (126, 92, 36, 255), y / 5))
    return img


def pegador(aro, topo, base):
    w, h = 12, 16
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    px = img.load()
    for x in range(w):
        for y in range(h):
            if x in (0, w - 1) or y in (0, h - 1):
                px[x, y] = aro
            elif x in (1, w - 2) or y in (1, h - 2):
                px[x, y] = (0, 0, 0, 255)
            else:
                c = lerp(topo, base, (y - 2) / (h - 5))
                if y == 2:
                    c = lerp(c, (255, 255, 255, 255), 0.12)
                px[x, y] = c
    # duas ranhuras verticais no meio, para ler como pegador
    for y in range(5, 11):
        for x, cor in ((5, (20, 25, 28, 255)), (6, (78, 92, 100, 255))):
            px[x, y] = cor
    return img


def slider_pegador():
    pedra = ((58, 69, 76, 255), (35, 43, 48, 255))
    funda = ((44, 53, 59, 255), (27, 33, 37, 255))
    estados = [pegador((143, 112, 58, 204), *pedra), pegador(ARO_HOVER, *pedra), pegador(ARO_HOVER, *funda)]
    out = Image.new('RGBA', (36, 16), (0, 0, 0, 0))
    for i, e in enumerate(estados):
        out.paste(e, (12 * i, 0))
    return out


def nav_item():
    w, h = 115, 20
    out = Image.new('RGBA', (w, h * 3), (0, 0, 0, 0))
    px = out.load()
    for y in range(h):
        hv = lerp((70, 61, 52, 255), (51, 45, 39, 255), y / (h - 1))
        if y == 0:
            hv = lerp(hv, (255, 255, 255, 255), 0.08)
        for x in range(w):
            px[x, h + y] = hv
            on = lerp((78, 112, 163, 255), (62, 94, 143, 255), x / (w - 1))
            if y == 0:
                on = lerp(on, (255, 255, 255, 255), 0.10)
            elif y == h - 1:
                on = lerp(on, (0, 0, 0, 255), 0.25)
            if x < 2:
                on = (226, 195, 131, 255)
            px[x, 2 * h + y] = on
    return out


def nav_poco():
    img = Image.new('RGBA', (12, 12), (0, 0, 0, 90))
    px = img.load()
    for x in range(12):
        for y in range(12):
            if x in (0, 11) or y == 0:
                px[x, y] = (0, 0, 0, 255)
            elif y == 11:
                px[x, y] = (75, 90, 99, 90)
            elif y == 1:
                px[x, y] = (0, 0, 0, 170)
            elif y == 2:
                px[x, y] = (0, 0, 0, 125)
    return img


def combo_linha(aro, seta, alfa=1.0, sombra=True):
    w, h = 91, 20
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    px = img.load()
    for x in range(w):
        for y in range(h):
            if x in (0, w - 1) or y in (0, h - 1):
                px[x, y] = aro
            elif x in (1, w - 2) or y in (1, h - 2):
                px[x, y] = (0, 0, 0, 255)
            elif y == 2 and sombra:
                px[x, y] = (2, 3, 4, 255)
            elif y == 3 and sombra:
                px[x, y] = (4, 6, 7, 255)
            else:
                px[x, y] = POCO
    if seta:
        g = Image.new('RGBA', (w * SS, h * SS), (0, 0, 0, 0))
        d = ImageDraw.Draw(g)
        cx, cy = 80.5 * SS, 10.5 * SS
        d.polygon([(cx - 3.5 * SS, cy - 2 * SS), (cx + 3.5 * SS, cy - 2 * SS), (cx, cy + 2 * SS)], fill=seta)
        img = Image.alpha_composite(img, g.resize((w, h), Image.BOX))
    if alfa < 1.0:
        r, g_, b, a = img.split()
        img = Image.merge('RGBA', (r, g_, b, a.point(lambda v: int(v * alfa))))
    return img


def combo():
    cinza = (143, 154, 162, 255)
    linhas = [combo_linha(ARO, cinza), combo_linha(ARO_HOVER, cinza), combo_linha(ARO_HOVER, OURO),
              combo_linha(ARO, cinza, 0.4), combo_linha(ARO, None, sombra=False)]
    out = Image.new('RGBA', (91, 100), (0, 0, 0, 0))
    for i, l in enumerate(linhas):
        out.paste(l, (0, 20 * i))
    return out


def linha_painel():
    img = Image.new('RGBA', (100, 100), (0, 0, 0, 0))
    for x in range(2, 98):
        t = (x - 2) / 95
        a = 230 if t < 0.15 else int(230 * max(0.0, 1 - (t - 0.15) / 0.85) ** 1.4)
        img.putpixel((x, 98), (58, 71, 79, a))
    return img


def botao_linha(topo, base, aro=None, afundado=False, w=22):
    h = 20
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    px = img.load()
    meio = lerp(topo, base, 0.5)
    for x in range(w):
        for y in range(h):
            borda = x in (0, w - 1) or y in (0, h - 1)
            if borda:
                px[x, y] = aro if aro else (0, 0, 0, 255)
                continue
            if aro and (x in (1, w - 2) or y in (1, h - 2)):
                px[x, y] = (0, 0, 0, 255)
                continue
            if y <= 3:
                c = lerp(topo, meio, (y - 1) / 3)
            elif y >= h - 4:
                c = lerp(meio, base, (y - (h - 4)) / 3)
            else:
                c = meio
            if afundado:
                if y == 1 or (aro and y == 2):
                    c = lerp(c, (0, 0, 0, 255), 0.6)
                elif y == 2 or (aro and y == 3):
                    c = lerp(c, (0, 0, 0, 255), 0.3)
            else:
                topo_luz = 2 if aro else 1
                if y == topo_luz:
                    c = lerp(c, (255, 255, 255, 255), 0.12)
                elif y == h - 1 - topo_luz:
                    c = lerp(c, (0, 0, 0, 255), 0.4)
            px[x, y] = c
    return img


def botao():
    pedra = ((58, 69, 76, 255), (35, 43, 48, 255))
    claro = ((70, 82, 90, 255), (43, 53, 59, 255))
    fundo = ((29, 36, 40, 255), (42, 51, 56, 255))
    dourado = (143, 112, 58, 217)
    linhas = [botao_linha(*pedra), botao_linha(*claro), botao_linha(*fundo, afundado=True),
              botao_linha(*pedra, aro=dourado), botao_linha(*claro, aro=dourado)]
    out = Image.new('RGBA', (22, 100), (0, 0, 0, 0))
    for i, l in enumerate(linhas):
        out.paste(l, (0, 20 * i))
    return out


def botao_kit():
    pedra = ((58, 69, 76, 255), (35, 43, 48, 255))
    fundo = ((29, 36, 40, 255), (42, 51, 56, 255))
    out = Image.new('RGBA', (43, 40), (0, 0, 0, 0))
    out.paste(botao_linha(*pedra, w=43), (0, 0))
    out.paste(botao_linha(*fundo, afundado=True, w=43), (0, 20))
    return out


def campo_linha(aro):
    img = Image.new('RGBA', (12, 12), (0, 0, 0, 0))
    px = img.load()
    for x in range(12):
        for y in range(12):
            if x in (0, 11) or y in (0, 11):
                px[x, y] = aro
            elif x in (1, 10) or y in (1, 10):
                px[x, y] = (0, 0, 0, 255)
            elif y == 2:
                px[x, y] = (3, 4, 5, 255)
            else:
                px[x, y] = POCO
    return img


def campo():
    out = Image.new('RGBA', (12, 24), (0, 0, 0, 0))
    out.paste(campo_linha(ARO), (0, 0))
    out.paste(campo_linha(ARO_HOVER), (0, 12))
    return out


def pedra_janela():
    base = Image.open(os.path.join(RAIZ, 'data', 'images', 'ui', 'window.png')).convert('RGB').crop((30, 50, 226, 246))
    w, h = base.size
    t = Image.new('RGB', (w * 2, h * 2))
    t.paste(base, (0, 0))
    t.paste(ImageOps.mirror(base), (w, 0))
    t.paste(ImageOps.flip(base), (0, h))
    t.paste(ImageOps.flip(ImageOps.mirror(base)), (w, h))
    return ImageEnhance.Contrast(ImageEnhance.Brightness(t).enhance(0.80)).enhance(1.12)


def janela():
    t = pedra_janela()
    P = t.size[0]
    B, TOP = 6, 27
    W, H = P + 2 * B, P + TOP + B
    tp = t.load()
    img = Image.new('RGBA', (W, H))
    px = img.load()
    for y in range(H):
        for x in range(W):
            r, g, b = tp[(x - B) % P, (y - TOP) % P]
            c = (r, g, b, 255)
            if 3 <= y <= 24:
                c = lerp(c, (255, 255, 255, 255), 0.045 * (1 - (y - 3) / 21))
            if x in (0, W - 1) or y in (0, H - 1):
                c = (75, 90, 99, 140)
            elif x in (1, W - 2) or y in (1, H - 2):
                c = (0, 0, 0, 255)
            elif y == 25:
                c = (143, 112, 58, 255)
            elif y == 26:
                c = lerp(c, (0, 0, 0, 255), 0.45)
            elif y == 2 or x == 2:
                c = lerp(c, (255, 255, 255, 255), 0.08)
            elif y == H - 3 or x == W - 3:
                c = lerp(c, (0, 0, 0, 255), 0.4)
            px[x, y] = c
    return img


def seta(direcao, cor):
    n = 12
    img = Image.new('RGBA', (n, n), (0, 0, 0, 0))
    px = img.load()
    for x in range(1, n - 1):
        for y in range(1, n - 1):
            px[x, y] = (0, 0, 0, 255) if x in (1, n - 2) or y in (1, n - 2) else POCO
    g = Image.new('RGBA', (n * SS, n * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    c = 6.0 * SS
    a, b = 2.6 * SS, 1.6 * SS
    tri = {'cima': [(c - a, c + b), (c + a, c + b), (c, c - b)],
           'baixo': [(c - a, c - b), (c + a, c - b), (c, c + b)],
           'esq': [(c + b, c - a), (c + b, c + a), (c - b, c)],
           'dir': [(c - b, c - a), (c - b, c + a), (c + b, c)]}[direcao]
    d.polygon(tri, fill=cor)
    return Image.alpha_composite(img, g.resize((n, n), Image.BOX))


def pegador_rolagem(w, h, vertical):
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    px = img.load()
    pedra = (46, 56, 62, 255)
    for x in range(w):
        for y in range(h):
            lado = (x if vertical else y)
            tam = w if vertical else h
            if lado < 2 or lado > tam - 3:
                continue
            borda = lado in (2, tam - 3) or (y in (0, h - 1) if vertical else x in (0, w - 1))
            if borda:
                px[x, y] = (0, 0, 0, 255)
            elif (y == 1 if vertical else x == 1) or lado == 3:
                px[x, y] = lerp(pedra, (255, 255, 255, 255), 0.12)
            elif (y == h - 2 if vertical else x == w - 2) or lado == tam - 4:
                px[x, y] = lerp(pedra, (0, 0, 0, 255), 0.35)
            else:
                px[x, y] = pedra
    return img


def trilho_rolagem(w, h, vertical):
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    px = img.load()
    for x in range(w):
        for y in range(h):
            lado = x if vertical else y
            if 3 <= lado <= 8:
                px[x, y] = (0, 0, 0, 255) if lado in (3, 8) else ((2, 3, 4, 255) if lado == 4 else POCO)
    return img


def scrollbar():
    cinza = (143, 154, 162, 255)
    out = Image.new('RGBA', (36, 74), (0, 0, 0, 0))
    for (x, y), dr, cor in [((0, 0), 'cima', cinza), ((12, 0), 'cima', OURO),
                            ((0, 12), 'baixo', cinza), ((12, 12), 'baixo', OURO),
                            ((0, 50), 'esq', cinza), ((12, 50), 'dir', cinza),
                            ((0, 62), 'esq', OURO), ((12, 62), 'dir', OURO)]:
        out.paste(seta(dr, cor), (x, y))
    out.paste(pegador_rolagem(12, 14, True), (0, 24))
    out.paste(pegador_rolagem(12, 12, False), (12, 26))
    out.paste(trilho_rolagem(24, 12, False), (0, 38))
    out.paste(trilho_rolagem(12, 74, True), (24, 0))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    caixa_marcar().save(os.path.join(OUT, 'caixa-marcar.png'))
    caixa_marcar(12).save(os.path.join(OUT, 'caixa-marcar-12.png'))
    botao().save(os.path.join(OUT, 'botao.png'))
    botao_kit().save(os.path.join(OUT, 'botao-kit.png'))
    campo().save(os.path.join(OUT, 'campo.png'))
    janela().save(os.path.join(OUT, 'janela.png'))
    scrollbar().save(os.path.join(RAIZ, 'data', 'images', 'ui', 'scrollbar.png'))
    slider_trilho().save(os.path.join(OUT, 'slider-trilho.png'))
    slider_cheio().save(os.path.join(OUT, 'slider-cheio.png'))
    slider_pegador().save(os.path.join(OUT, 'slider-pegador.png'))
    combo().save(os.path.join(OUT, 'combo.png'))
    linha_painel().save(os.path.join(OUT, 'linha-painel.png'))
    nav_item().save(os.path.join(OUT, 'nav-item.png'))
    nav_poco().save(os.path.join(OUT, 'nav-poco.png'))
    print('ok')


if __name__ == '__main__':
    main()
