"""Peças do frame de party em placas (variação B aprovada no canvas, 2026-12-08).

  - placa-fill.png: degradê vertical claro -> escuro (21 px de altura) que o Lua tinge com a cor da faixa
    de vida (image-color). A placa estica a imagem na largura; a altura é a mesma da área de vida.
  - losango.png: losango 7x7 dourado com contorno escuro (fixado no topo e marca do cabeçalho; o
    cabeçalho tinge para o ouro escuro).

Uso: python -I tools/eldast/gerar-party.py   (na raiz do repo)
"""
import os
from PIL import Image, ImageDraw

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAIDA = os.path.join(RAIZ, 'modules', 'game_partyhud', 'images')
os.makedirs(SAIDA, exist_ok=True)

# degradê: em cima 100%, embaixo ~45% (#55c95c -> #22802b no verde), com 1 px de luz no topo
H = 21
fill = Image.new('RGBA', (4, H))
for y in range(H):
    t = y / (H - 1)
    v = round(255 * (1.0 - 0.55 * t))
    if y == 0:
        v = 255
    for x in range(4):
        fill.putpixel((x, y), (v, v, v, 255))
fill.save(os.path.join(SAIDA, 'placa-fill.png'))

# losango 7x7, desenhado a 4x e reduzido
S = 4
big = Image.new('RGBA', (7 * S, 7 * S), (0, 0, 0, 0))
d = ImageDraw.Draw(big)
c = 7 * S / 2 - 0.5
r = 3.5 * S
d.polygon([(c, c - r), (c + r, c), (c, c + r), (c - r, c)], fill=(20, 14, 6, 230))
r2 = r - 1.3 * S
d.polygon([(c, c - r2), (c + r2, c), (c, c + r2), (c - r2, c)], fill=(226, 195, 131, 255))
big.resize((7, 7), Image.LANCZOS).save(os.path.join(SAIDA, 'losango.png'))
print('ok', SAIDA)
