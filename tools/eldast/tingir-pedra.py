"""Filtro "pedra do dragão": escurece e puxa para o azul-ardósia do dragão da logo
os tons cinza das texturas da interface. Pixels coloridos (ícones, ouro, vermelho) ficam como estão.

    python tools/eldast/tingir-pedra.py ENTRADA.png SAIDA.png   (um arquivo)
"""
import sys
from PIL import Image

# Tom do corpo do dragão (logo-dragao.png: #19252C, #34464E, #79939A): proporção R:G:B em relação ao G.
TOM = (.78, 1.0, 1.13)
ESCURECER = .64   # o cinza médio da pedra (~78) vira ~#26313A
CONTRASTE = 1.45  # reforça o grão em volta do cinza médio, que senão some ao escurecer
MEIO = 80


def mapa(l):
    l = MEIO + (l - MEIO) * CONTRASTE
    return tuple(max(0, min(255, round(l * ESCURECER * k))) for k in TOM)


LUT = [mapa(l) for l in range(256)]


def tingir_px(r, g, b):
    mx, mn = max(r, g, b), min(r, g, b)
    sat = (mx - mn) / mx if mx else 0
    w = max(0.0, min(1.0, 1 - (sat - .08) / .17))  # cinza = 1, colorido (sat > .25) = 0
    if w == 0:
        return r, g, b
    l = round(.299 * r + .587 * g + .114 * b)
    tr, tg, tb = LUT[l]
    return (round(r + (tr - r) * w), round(g + (tg - g) * w), round(b + (tb - b) * w))


def tingir(img, caixa=None, pular=()):
    img = img.convert('RGBA')
    px = img.load()
    x0, y0, x1, y1 = caixa or (0, 0, img.width, img.height)
    for y in range(y0, y1):
        for x in range(x0, x1):
            if any(a <= x < c and b <= y < d for a, b, c, d in pular):
                continue
            r, g, b, a = px[x, y]
            if a:
                px[x, y] = tingir_px(r, g, b) + (a,)
    return img


if __name__ == '__main__':
    tingir(Image.open(sys.argv[1])).save(sys.argv[2])
