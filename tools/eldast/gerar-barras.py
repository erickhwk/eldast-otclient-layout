"""Barras da HUD do Eldast (barra "clássica refinada" do topo).

Gera, a partir do zero (sem tingir nada):
  data/images/bars/horizontal_health_progressbar_eldast_{100,95,60,30,10,4}.png  1x14  (HP sempre vermelho)
  data/images/bars/horizontal_mana_progressbar_eldast.png                         1x14
  data/images/bars/horizontal_manashield_progressbar_eldast.png                   1x5   (faixa sobreposta)
  data/images/bars/horizontal_experience_progressbar_eldast.png                   1x4
  data/images/ui/eldast/barra-trilho.png                                          12x12 (9-slice, border 2)

O UIStatsBar escolhe a imagem por '/images/bars/horizontal_<tipo>_progressbar_<tamanho>[_<pct>]',
então o tamanho 'eldast' (statsbar-size) basta para trocar todas.

Uso: python -I tools/eldast/gerar-barras.py   (na raiz do repo)
"""
import os
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BARS = os.path.join(RAIZ, 'data', 'images', 'bars')
UI = os.path.join(RAIZ, 'data', 'images', 'ui', 'eldast')


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def degrade(h, paradas):
    """paradas: [(posição 0..1, (r,g,b))] -> lista de h cores, de cima para baixo."""
    out = []
    for y in range(h):
        t = y / max(1, h - 1)
        for (p0, c0), (p1, c1) in zip(paradas, paradas[1:]):
            if p0 <= t <= p1:
                out.append(lerp(c0, c1, (t - p0) / max(1e-6, p1 - p0)))
                break
    return out


def misturar(c, branco, a):
    return lerp(c, branco, a)


def barra(h, paradas, brilho=0.35, topo_escuro=False):
    cores = degrade(h, paradas)
    img = Image.new('RGBA', (1, h))
    for y, c in enumerate(cores):
        if y == 0 and brilho:
            c = misturar(c, (255, 255, 255), brilho)
        img.putpixel((0, y), c + (255,))
    if topo_escuro:
        img.putpixel((0, 0), (0, 0, 0, 160))
    return img


VERMELHO = [(0, (255, 106, 85)), (0.4, (209, 39, 27)), (1, (143, 20, 16))]
AZUL = [(0, (143, 166, 255)), (0.4, (57, 84, 230)), (1, (27, 42, 143))]
ROXO = [(0, (197, 140, 242)), (0.5, (163, 62, 224)), (1, (106, 35, 152))]
AMARELO = [(0, (246, 226, 122)), (0.5, (216, 181, 36)), (1, (143, 118, 12))]


def trilho():
    """Poço 12x12, border 2: anel cinza (75,90,99,180) por fora, preto por dentro. O preenchimento usa
    margin 1 (o UIStatsBar calcula a largura assim), então cobre o preto e o anel cinza fica à vista."""
    img = Image.new('RGBA', (12, 12), (7, 9, 11, 255))
    for x in range(12):
        for y in range(12):
            if x in (0, 11) or y in (0, 11):
                img.putpixel((x, y), (75, 90, 99, 180))
            elif x in (1, 10) or y in (1, 10):
                img.putpixel((x, y), (0, 0, 0, 255))
            elif y == 2:
                img.putpixel((x, y), (2, 3, 4, 255))
    return img


def main():
    os.makedirs(UI, exist_ok=True)
    hp = barra(14, VERMELHO)
    for pct in (100, 95, 60, 30, 10, 4):
        hp.save(os.path.join(BARS, 'horizontal_health_progressbar_eldast_%d.png' % pct))
    barra(14, AZUL).save(os.path.join(BARS, 'horizontal_mana_progressbar_eldast.png'))
    # linha de cima escura (separa a faixa da mana), resto roxo
    roxo = Image.new('RGBA', (1, 5))
    cores = degrade(4, ROXO)
    roxo.putpixel((0, 0), (0, 0, 0, 150))
    for y, c in enumerate(cores):
        roxo.putpixel((0, y + 1), c + (255,))
    roxo.save(os.path.join(BARS, 'horizontal_manashield_progressbar_eldast.png'))
    barra(4, AMARELO, brilho=0.4).save(os.path.join(BARS, 'horizontal_experience_progressbar_eldast.png'))
    trilho().save(os.path.join(UI, 'barra-trilho.png'))
    print('ok')


if __name__ == '__main__':
    main()
