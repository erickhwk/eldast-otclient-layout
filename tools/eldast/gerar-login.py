"""Gera as imagens da tela de login do Eldast (modules/client_entergame/images/eldast).

As medidas e cores saem do protótipo aprovado (janela de 430 px, conteúdo de 372 px):
molduras douradas com cantos chanfrados, botões, campos, linhas de perfil e ícones.
Desenha em 4x e reduz, para os chanfros e os ícones saírem suaves.

    python tools/eldast/gerar-login.py
"""
import os
from PIL import Image, ImageDraw, ImageFilter

SAIDA = os.path.join(os.path.dirname(__file__), '..', '..', 'modules', 'client_entergame', 'images', 'eldast')
S = 4  # supersampling

OURO_LUZ = (255, 241, 200)
OURO_CLARO = (240, 210, 140)
OURO = (197, 154, 78)
OURO_ESCURO = (126, 92, 36)
OURO_FILETE = (143, 112, 58)
PEDRA = [(44, 50, 56), (34, 39, 45), (22, 25, 29)]  # topo, 40%, base


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def gradiente(h, paradas):
    """Lista de cores (RGBA) para cada linha, a partir de [(posição 0..1, cor)]."""
    linhas = []
    for y in range(h):
        t = y / max(h - 1, 1)
        for (p0, c0), (p1, c1) in zip(paradas, paradas[1:]):
            if p0 <= t <= p1:
                c = lerp(c0, c1, (t - p0) / max(p1 - p0, 1e-9))
                break
        else:
            c = paradas[-1][1]
        linhas.append(c if len(c) == 4 else c + (255,))
    return linhas


def octogono(w, h, k, inset=0):
    i = inset
    return [(i + k, i), (w - i - k, i), (w - i, i + k), (w - i, h - i - k),
            (w - i - k, h - i), (i + k, h - i), (i, h - i - k), (i, i + k)]


def camada_gradiente(w, h, paradas):
    img = Image.new('RGBA', (w, h))
    d = ImageDraw.Draw(img)
    for y, c in enumerate(gradiente(h, paradas)):
        d.line([(0, y), (w, y)], fill=c)
    return img


def mascara(w, h, k, inset=0):
    m = Image.new('L', (w, h), 0)
    ImageDraw.Draw(m).polygon(octogono(w - 1, h - 1, k, inset), fill=255)
    return m


def chanfrado(w, h, camadas):
    """camadas: [(inset px, k px, paradas do gradiente)] de fora para dentro, tudo em 1x."""
    W, H = w * S, h * S
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for inset, k, paradas in camadas:
        cor = camada_gradiente(W, H, paradas)
        img.paste(cor, (0, 0), mascara(W, H, k * S, inset * S))
    return img.resize((w, h), Image.LANCZOS)


def salvar(img, nome):
    img.save(os.path.join(SAIDA, nome), optimize=True)


def moldura():
    # janela: 2 px de ouro, 1 px de filete, pedra por dentro (cantos de 12/10.5/10 px)
    # O cliente REPETE o miolo de uma imagem 9-slice (não estica). Por isso a imagem tem
    # 720 px (mais que a janela mais alta) e o degradê da pedra acaba nos 300 px de cima;
    # dali para baixo é liso, e a base (16 px) tem a mesma cor do miolo.
    w, h = 128, 720
    fim = 300 / h
    img = chanfrado(w, h, [
        (0, 12, [(0, OURO_CLARO), (.08, OURO), (.92, OURO), (1, OURO_ESCURO)]),
        (2, 10.5, [(0, OURO_FILETE), (1, OURO_FILETE)]),
        (3, 10, [(0, PEDRA[0]), (fim * .45, PEDRA[1]), (fim, (26, 30, 34)), (1, (26, 30, 34))]),
    ])
    salvar(img, 'moldura.png')

    # cartão do painel de baixo (330x128 exato, sem 9-slice): degradê até a base
    img = chanfrado(330, 128, [
        (0, 12, [(0, OURO_CLARO), (.08, OURO), (.92, OURO), (1, OURO_ESCURO)]),
        (2, 10.5, [(0, OURO_FILETE), (1, OURO_FILETE)]),
        (3, 10, [(0, PEDRA[0]), (.5, PEDRA[1]), (1, (26, 30, 34))]),
    ])
    salvar(img, 'moldura-cartao.png')

    # sombra suave atrás da janela (9-slice com borda de 48)
    sw = 160
    sombra = Image.new('RGBA', (sw, sw), (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rectangle([40, 52, sw - 40, sw - 30], fill=(0, 0, 0, 175))
    salvar(sombra.filter(ImageFilter.GaussianBlur(16)), 'sombra.png')


def linha(w, h, prefixo):
    """Linha selecionável (perfil, personagem): anel de 1 px na cor da borda e miolo translúcido."""
    W, H = w * S, h * S
    estados = {
        f'{prefixo}.png': ((255, 255, 255, 12), (255, 255, 255, 4), OURO_FILETE + (115,)),
        f'{prefixo}-hover.png': ((226, 195, 131, 31), (226, 195, 131, 10), OURO + (255,)),
        f'{prefixo}-sel.png': ((226, 195, 131, 41), (226, 195, 131, 15), OURO_CLARO + (255,)),
    }
    fora = mascara(W, H, 7 * S)
    dentro = mascara(W, H, 6.5 * S, 1 * S)
    anel = Image.composite(fora, Image.new('L', (W, H), 0), Image.eval(dentro, lambda a: 255 - a))
    for nome, (topo, base, borda) in estados.items():
        img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        img.paste(camada_gradiente(W, H, [(0, topo), (1, base)]), (0, 0), dentro)
        img.paste(Image.new('RGBA', (W, H), borda), (0, 0), anel)
        salvar(img.resize((w, h), Image.LANCZOS), nome)


def perfil():
    linha(372, 60, 'perfil')


def personagem():
    linha(442, 68, 'personagem')
    # reflexo: faixa diagonal de luz (passa por cima do cartão selecionado)
    w, h = 140, 68
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    px = img.load()
    for y in range(h):
        for x in range(w):
            # distância à diagonal que sobe para a direita (105 graus)
            d = abs((x - w / 2) + (y - h / 2) * 0.27)
            a = max(0.0, 1 - d / 34) ** 2
            px[x, y] = (255, 241, 200, round(66 * a))
    salvar(img, 'reflexo.png')


def medalhao():
    # 40 px + anéis: 2 px ouro, 2 px escuro, 1 px ouro escuro (50x50)
    n = 50
    W = n * S
    img = Image.new('RGBA', (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c = W / 2

    def disco(r, cor):
        d.ellipse([c - r, c - r, c + r, c + r], fill=cor)
    disco(25 * S, OURO_ESCURO + (255,))
    disco(24 * S, (16, 21, 28, 255))
    disco(22 * S, OURO + (255,))
    disco(20 * S, (16, 21, 28, 255))
    # miolo radial #2A333F -> #10151C
    for r in range(20 * S, 0, -1):
        t = r / (20 * S)
        disco(r, lerp((42, 51, 63), (16, 21, 28), t) + (255,))
    salvar(img.resize((n, n), Image.LANCZOS), 'medalhao.png')


def adicionar():
    w, h = 372, 42
    for nome, borda, fundo in (('adicionar.png', OURO_FILETE + (180,), (0, 0, 0, 0)),
                               ('adicionar-hover.png', OURO + (255,), (226, 195, 131, 15))):
        img = Image.new('RGBA', (w, h), fundo)
        d = ImageDraw.Draw(img)
        traco, vao = 4, 3
        for x in range(0, w, traco + vao):
            d.line([(x, 0), (min(x + traco - 1, w - 1), 0)], fill=borda)
            d.line([(x, h - 1), (min(x + traco - 1, w - 1), h - 1)], fill=borda)
        for y in range(0, h, traco + vao):
            d.line([(0, y), (0, min(y + traco - 1, h - 1))], fill=borda)
            d.line([(w - 1, y), (w - 1, min(y + traco - 1, h - 1))], fill=borda)
        salvar(img, nome)


def botoes():
    ouro_aro = [(0, OURO_CLARO), (1, OURO_ESCURO)]
    ouro = [(0, (242, 213, 142)), (.45, (212, 169, 85)), (1, (169, 127, 58))]
    ouro_hover = [(0, (221, 181, 102)), (1, (221, 181, 102))]
    pedra_aro = [(0, (109, 106, 98)), (1, (46, 44, 40))]
    pedra = [(0, (58, 66, 75)), (1, (38, 44, 51))]

    def botao(w, aro, miolo, brilho, sombra_base):
        h = 50
        img = chanfrado(w, h, [(0, 9, aro), (2, 7, miolo)])
        d = ImageDraw.Draw(img)
        # brilho de 1 px no topo e base escura de 2 px por dentro do aro
        d.line([(2 + 7, 2), (w - 3 - 7, 2)], fill=brilho)
        if sombra_base:
            d.line([(2 + 7, h - 3), (w - 3 - 7, h - 3)], fill=sombra_base)
            d.line([(2 + 7, h - 4), (w - 3 - 7, h - 4)], fill=sombra_base)
        return img

    for w in (372, 259, 262):
        salvar(botao(w, ouro_aro, ouro, (255, 255, 255, 153), OURO_ESCURO + (255,)), f'botao-ouro-{w}.png')
        salvar(botao(w, ouro_aro, ouro_hover, (255, 255, 255, 120), OURO_ESCURO + (255,)), f'botao-ouro-{w}-hover.png')
    for w in (103, 170):
        salvar(botao(w, pedra_aro, pedra, (255, 255, 255, 31), None), f'botao-pedra-{w}.png')


def campos():
    w, h = 372, 40
    for nome, borda, base in (('campo.png', OURO_FILETE + (140,), OURO_ESCURO + (255,)),
                              ('campo-foco.png', OURO + (255,), OURO + (255,))):
        img = Image.new('RGBA', (w, h), (5, 9, 15, 140))
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, w - 1, h - 1], outline=borda)
        d.line([(0, h - 1), (w - 1, h - 1)], fill=base)
        salvar(img, nome)


def caixa_marcar():
    n = 16
    for nome, marcado in (('marcar.png', False), ('marcar-sim.png', True)):
        img = Image.new('RGBA', (n, n), (5, 9, 15, 155))
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, n - 1, n - 1], outline=OURO_FILETE + (255,))
        if marcado:
            q = camada_gradiente(8, 8, [(0, OURO_CLARO), (1, OURO)])
            img.paste(q, (4, 4))
        salvar(img, nome)


def filete():
    w = 372
    img = Image.new('RGBA', (w, 1))
    for x in range(w):
        t = x / (w - 1)
        a = min(t / .15, 1, (1 - t) / .15)
        img.putpixel((x, 0), OURO_FILETE + (round(255 * a),))
    salvar(img, 'filete.png')


def icones():
    """Ícones de 14 px em traço claro; o botão de 28 px fica por trás."""
    n = 14
    W = n * S
    cor = (233, 226, 210, 255)

    def novo():
        return Image.new('RGBA', (W, W), (0, 0, 0, 0))

    def fim(img, nome):
        salvar(img.resize((n, n), Image.LANCZOS), nome)

    # olho
    img = novo(); d = ImageDraw.Draw(img)
    d.ellipse([1 * S, 3.5 * S, 13 * S, 10.5 * S], outline=cor, width=int(1.4 * S))
    d.ellipse([5 * S, 5 * S, 9 * S, 9 * S], fill=cor)
    fim(img, 'icone-olho.png')
    # lápis
    img = novo(); d = ImageDraw.Draw(img)
    d.line([(3 * S, 11 * S), (11 * S, 3 * S)], fill=cor, width=int(2.2 * S))
    d.polygon([(1.5 * S, 12.5 * S), (2.5 * S, 9.5 * S), (4.5 * S, 11.5 * S)], fill=cor)
    fim(img, 'icone-lapis.png')
    # x
    img = novo(); d = ImageDraw.Draw(img)
    d.line([(3 * S, 3 * S), (11 * S, 11 * S)], fill=cor, width=int(1.8 * S))
    d.line([(11 * S, 3 * S), (3 * S, 11 * S)], fill=cor, width=int(1.8 * S))
    fim(img, 'icone-x.png')
    # cadeado (dourado)
    img = novo(); d = ImageDraw.Draw(img)
    dour = (226, 195, 131, 255)
    d.rounded_rectangle([2.5 * S, 6 * S, 11.5 * S, 13 * S], radius=1.2 * S, fill=dour)
    d.arc([4 * S, 1.5 * S, 10 * S, 9 * S], 180, 360, fill=dour, width=int(1.5 * S))
    d.line([(4.7 * S, 5.2 * S), (4.7 * S, 6.5 * S)], fill=dour, width=int(1.5 * S))
    d.line([(9.3 * S, 5.2 * S), (9.3 * S, 6.5 * S)], fill=dour, width=int(1.5 * S))
    fim(img, 'icone-cadeado.png')

    # fundo do botão de ícone (28 px, cantos de 4 px)
    m = 28
    for nome, borda in (('icone-btn.png', OURO_FILETE + (128,)), ('icone-btn-hover.png', OURO + (255,)),
                        ('icone-btn-perigo.png', (217, 96, 76, 255))):
        img = Image.new('RGBA', (m * S, m * S), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, m * S - 1, m * S - 1], radius=4 * S, fill=(0, 0, 0, 90), outline=borda, width=S)
        salvar(img.resize((m, m), Image.LANCZOS), nome)


def barra_e_painel():
    # fundo da barra de cima (repetido na horizontal): pedra escura em degradê
    img = camada_gradiente(4, 36, [(0, (30, 35, 40, 245)), (1, (16, 19, 23, 245))])
    salvar(img, 'barra.png')
    # filete dourado embaixo da barra (esticado na largura da tela)
    w = 1200
    img = Image.new('RGBA', (w, 1))
    for x in range(w):
        t = x / (w - 1)
        a = min(t / .12, 1, (1 - t) / .12)
        c = lerp(OURO_FILETE, OURO, 1 - abs(t - .5) * 2)
        img.putpixel((x, 0), c + (round(255 * a),))
    salvar(img, 'filete-barra.png')
    # círculo das criaturas do painel (56 px + anel)
    n = 62
    W = n * S
    img = Image.new('RGBA', (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c = W / 2
    def disco(r, cor):
        d.ellipse([c - r, c - r, c + r, c + r], fill=cor)
    disco(31 * S, (16, 21, 28, 255))
    disco(29.5 * S, OURO + (255,))
    disco(28 * S, (16, 21, 28, 255))
    for r in range(28 * S, 0, -1):
        disco(r, lerp((42, 51, 63), (16, 21, 28), r / (28 * S)) + (255,))
    salvar(img.resize((n, n), Image.LANCZOS), 'circulo.png')
    # etiquetas "Agora" e "Em breve" (9-slice, cantos de 3 px)
    for nome, fundo, borda in (('etiqueta-agora.png', (108, 203, 114, 46), (108, 203, 114, 128)),
                               ('etiqueta-breve.png', (226, 195, 131, 31), OURO_FILETE + (180,))):
        img = chanfrado(24, 16, [(0, 3, [(0, borda), (1, borda)]), (1, 2.5, [(0, fundo), (1, fundo)])])
        salvar(img, nome)


def icones_barra():
    n = 16
    W = n * S
    cor = (233, 226, 210, 255)
    # som
    img = Image.new('RGBA', (W, W), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.polygon([(2 * S, 6 * S), (5 * S, 6 * S), (9 * S, 3 * S), (9 * S, 13 * S), (5 * S, 10 * S), (2 * S, 10 * S)], fill=cor)
    d.arc([8 * S, 4.5 * S, 13.5 * S, 11.5 * S], -60, 60, fill=cor, width=int(1.4 * S))
    salvar(img.resize((n, n), Image.LANCZOS), 'icone-som.png')
    # opções (engrenagem simples)
    img = Image.new('RGBA', (W, W), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    import math
    for k in range(8):
        ang = k * math.pi / 4
        x1, y1 = 8 * S + math.cos(ang) * 4.2 * S, 8 * S + math.sin(ang) * 4.2 * S
        x2, y2 = 8 * S + math.cos(ang) * 6.6 * S, 8 * S + math.sin(ang) * 6.6 * S
        d.line([(x1, y1), (x2, y2)], fill=cor, width=int(2 * S))
    d.ellipse([3.6 * S, 3.6 * S, 12.4 * S, 12.4 * S], outline=cor, width=int(1.6 * S))
    d.ellipse([6.3 * S, 6.3 * S, 9.7 * S, 9.7 * S], fill=cor)
    salvar(img.resize((n, n), Image.LANCZOS), 'icone-opcoes.png')
    # sair (botão de desligar)
    img = Image.new('RGBA', (W, W), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.arc([2.5 * S, 3 * S, 13.5 * S, 14 * S], -55, 235, fill=cor, width=int(1.6 * S))
    d.line([(8 * S, 1.5 * S), (8 * S, 8 * S)], fill=cor, width=int(1.7 * S))
    salvar(img.resize((n, n), Image.LANCZOS), 'icone-sair.png')
    # estrela do personagem principal (12 px, dourada)
    import math
    m = 12
    img = Image.new('RGBA', (m * S, m * S), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    pts = []
    for k in range(10):
        r = (5.8 if k % 2 == 0 else 2.5) * S
        ang = -math.pi / 2 + k * math.pi / 5
        pts.append((6 * S + math.cos(ang) * r, 6.3 * S + math.sin(ang) * r))
    d.polygon(pts, fill=OURO_CLARO + (255,))
    salvar(img.resize((m, m), Image.LANCZOS), 'icone-estrela.png')
    # ponto verde de "jogadores online" (14 px com brilho)
    m = 14
    img = Image.new('RGBA', (m * S, m * S), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for r in range(7 * S, 4 * S, -1):
        a = round(90 * (1 - (r - 4 * S) / (3 * S)))
        d.ellipse([7 * S - r, 7 * S - r, 7 * S + r, 7 * S + r], fill=(108, 203, 114, a))
    d.ellipse([3 * S, 3 * S, 11 * S, 11 * S], fill=(108, 203, 114, 255))
    salvar(img.resize((m, m), Image.LANCZOS), 'ponto-online.png')


if __name__ == '__main__':
    os.makedirs(SAIDA, exist_ok=True)
    moldura(); perfil(); personagem(); barra_e_painel(); icones_barra(); medalhao(); adicionar(); botoes(); campos(); caixa_marcar(); filete(); icones()
    print('imagens em', os.path.abspath(SAIDA))
    for f in sorted(os.listdir(SAIDA)):
        print(' ', f, Image.open(os.path.join(SAIDA, f)).size)
