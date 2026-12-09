"""Janelinha lateral do Eldast (aprovada no canvas "Eldast — Modernização da HUD", página Janelas).

Gera em data/images/ui/eldast/ (pasta que o pedra-dragao.py não tinge):
  janela-corpo.png      392x392  corpo da MiniWindow (~#192227), 9-slice border 2: contorno preto,
                                 fio de luz em cima, miolo ladrilhável sem emenda
  janela-cabecalho.png  16x15    véu de luz do cabeçalho (branco 4% -> 0), 9-slice border 2
  rolagem.png           18x18    rolagem fina: trilho 6x18 (0..5), slider 6x18 normal (6..11) e hover (12..17),
                                 border 2 vertical
  sombra.png            32x32    sombra projetada (9-slice border 10, miolo transparente): fica atrás da janela,
                                 4 px para os lados, 3 para cima e 6 para baixo (margens -4/-3/-6 no estilo)
  alca.png              13x3     alça de redimensionar: três pontos dourados 3x3 (aparece no hover)

O corpo parte de data/images/ui/window.png (já em pedra do dragão): miolo 30..226 espelhado 2x2,
brilho x0,80 e contraste x1,12. Não tinge de novo.

Uso: python -I tools/eldast/gerar-janelas.py   (na raiz do repo)
"""
import os
from PIL import Image, ImageEnhance, ImageOps

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UI = os.path.join(RAIZ, 'data', 'images', 'ui')
OUT = os.path.join(UI, 'eldast')


def corpo():
    base = Image.open(os.path.join(UI, 'window.png')).convert('RGB').crop((30, 50, 226, 246))
    w, h = base.size
    t = Image.new('RGB', (w * 2, h * 2))
    t.paste(base, (0, 0))
    t.paste(ImageOps.mirror(base), (w, 0))
    t.paste(ImageOps.flip(base), (0, h))
    t.paste(ImageOps.flip(ImageOps.mirror(base)), (w, h))
    t = ImageEnhance.Contrast(ImageEnhance.Brightness(t).enhance(0.80)).enhance(1.12).convert('RGBA')
    W, H = t.size
    px = t.load()
    for x in range(W):
        for y in range(H):
            if x in (0, W - 1) or y in (0, H - 1):
                px[x, y] = (4, 6, 7, 255)
            elif y == 1 or x == 1:
                # linha de luz por dentro do contorno, em cima e à esquerda (como a maquete)
                r, g, b, a = px[x, y]
                px[x, y] = (min(255, r + 20), min(255, g + 20), min(255, b + 20), 255)
            elif y == H - 2:
                r, g, b, a = px[x, y]
                px[x, y] = (r // 2, g // 2, b // 2, 255)
    return t


def cabecalho():
    img = Image.new('RGBA', (16, 15), (0, 0, 0, 0))
    for y in range(15):
        a = round(255 * 0.045 * (1 - y / 14))
        for x in range(16):
            img.putpixel((x, y), (255, 255, 255, a))
    return img


def rolagem():
    img = Image.new('RGBA', (18, 18), (0, 0, 0, 0))
    for y in range(18):
        for x in range(6):
            img.putpixel((x, y), (0, 0, 0, 160))  # trilho
            for ox, cor in ((6, (143, 112, 58)), (12, (197, 154, 78))):
                c = cor
                if y in (0, 17):
                    c = tuple(v * 3 // 4 for v in cor)
                elif x == 0:
                    c = tuple(min(255, v + 25) for v in cor)
                img.putpixel((ox + x, y), c + (255,))
    return img


def alca():
    img = Image.new('RGBA', (13, 3), (0, 0, 0, 0))
    for i in range(3):
        for x in range(3):
            for y in range(3):
                img.putpixel((i * 5 + x, y), (197, 154, 78, 255))
    return img


def sombra():
    import math
    W = H = 32
    x0, y0, x1, y1 = 4, 3, 28, 26  # retângulo da janela dentro da imagem
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for y in range(H):
        for x in range(W):
            if x0 <= x < x1 and y0 <= y < y1:
                continue
            dx = max(x0 - x, 0, x - (x1 - 1))
            dy = max(y0 - y, 0, y - (y1 - 1))
            d = math.hypot(dx, dy)
            alcance = 6.0 if y >= y1 else 4.0
            a = max(0.0, 1 - d / alcance) ** 1.6 * 0.7
            img.putpixel((x, y), (0, 0, 0, int(255 * a)))
    return img


def main():
    os.makedirs(OUT, exist_ok=True)
    corpo().save(os.path.join(OUT, 'janela-corpo.png'))
    cabecalho().save(os.path.join(OUT, 'janela-cabecalho.png'))
    rolagem().save(os.path.join(OUT, 'rolagem.png'))
    alca().save(os.path.join(OUT, 'alca.png'))
    sombra().save(os.path.join(OUT, 'sombra.png'))
    print('ok')


if __name__ == '__main__':
    main()
