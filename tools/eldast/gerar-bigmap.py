# Gera os assets do Map View do Eldast: botões 20x20 (normal | pressionado) e a rosa recortada.
# uso: python gerar-bigmap.py <pasta do eldast-otclient> [previa.png]
import sys
from PIL import Image
OTC = sys.argv[1]
OUT = OTC + '/data/images/game/bigmap/'
S = 20

def button(icon, pressed):
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    px = im.load()
    for x in range(S):
        for y in range(S):
            if x in (0, S - 1) or y in (0, S - 1):
                c = (16, 16, 16, 255)
            else:
                t = y / S
                base = 46 - int(10 * t) if not pressed else 30 - int(4 * t)
                c = (base, base, base + 2, 255)
            px[x, y] = c
    # cantos arredondados
    for (x, y) in ((0, 0), (S - 1, 0), (0, S - 1), (S - 1, S - 1)):
        px[x, y] = (0, 0, 0, 0)
    # bisel
    hi, lo = ((88, 88, 90, 255), (22, 22, 22, 255)) if not pressed else ((20, 20, 20, 255), (58, 58, 60, 255))
    for i in range(1, S - 1):
        px[i, 1] = hi; px[1, i] = hi
        px[i, S - 2] = lo; px[S - 2, i] = lo
    off = 1 if pressed else 0
    col = (214, 214, 214, 255) if not pressed else (180, 180, 180, 255)
    sh = (8, 8, 8, 255)
    pts = icon()
    for (x, y) in pts:  # sombra
        if 0 <= x + 1 + off < S and 0 <= y + 1 + off < S and (x + 1, y + 1) not in pts:
            px[x + 1 + off, y + 1 + off] = sh
    for (x, y) in pts:
        px[x + off, y + off] = col
    return im

def arrow_up():
    p = set()
    for r in range(5):  # ponta
        for x in range(10 - r, 10 + r):
            p.add((x, 5 + r))
    for y in range(10, 15):
        for x in range(8, 12):
            p.add((x, y))
    return p

def arrow_down():
    return {(x, 19 - y) for (x, y) in arrow_up()}

def plus():
    p = set()
    for i in range(5, 15):
        for w in (9, 10):
            p.add((i, w)); p.add((w, i))
    return p

def minus():
    return {(i, w) for i in range(5, 15) for w in (9, 10)}

def center():
    p = set()
    import math
    for a in range(0, 360, 4):
        x = 10 + 4.5 * math.cos(math.radians(a)) - 0.5
        y = 10 + 4.5 * math.sin(math.radians(a)) - 0.5
        p.add((int(round(x)), int(round(y))))
    for i in list(range(3, 6)) + list(range(14, 17)):
        p.add((i, 9)); p.add((i, 10)); p.add((9, i)); p.add((10, i))
    p.add((9, 9)); p.add((10, 9)); p.add((9, 10)); p.add((10, 10))
    return p

def expand():  # setas para os lados: abrir nas duas colunas
    p = set()
    for x in range(5, 15):
        p.add((x, 9)); p.add((x, 10))
    for r in range(4):
        for y in range(9 - r, 11 + r):
            p.add((3 + r, y)); p.add((16 - r, y))
    return p

def collapse():  # setas para dentro: voltar para uma coluna
    p = set()
    for x in list(range(3, 8)) + list(range(12, 17)):
        p.add((x, 9)); p.add((x, 10))
    for r in range(4):
        for y in range(9 - r, 11 + r):
            p.add((8 - r, y)); p.add((11 + r, y))
    for y in range(5, 15):
        p.add((9, y)) if False else None
    return p

icons = [arrow_up, arrow_down, plus, minus, center, expand, collapse]
sheet = Image.new('RGBA', (S * 2, S * len(icons)), (0, 0, 0, 0))
for row, icon in enumerate(icons):
    for col, pressed in enumerate((False, True)):
        sheet.paste(button(icon, pressed), (col * S, row * S))
sheet.save(OUT + 'buttons.png')

# Rosa: o asset original tem fundo cinza opaco nos cantos; recorta em círculo.
rose = Image.open(OTC + '/data/images/automap/automap_rose.png').convert('RGBA')
px = rose.load()
R = 21.6
for x in range(rose.width):
    for y in range(rose.height):
        fx = x % 43
        dx, dy = fx - 21, y - 21
        if (dx * dx + dy * dy) ** 0.5 > R:
            px[x, y] = (0, 0, 0, 0)
# Fecha 1 px da borda de dentro do furo: o céu (31 px) passa a sobrar embaixo do anel
# em todos os lados, sem deixar fresta do mapa aparecendo.
RIM = (36, 36, 36, 255)
for x in range(rose.width):
    for y in range(rose.height):
        fx = x % 43
        dx, dy = fx - 21, y - 21
        d = (dx * dx + dy * dy) ** 0.5
        if px[x, y][3] == 0 and 14.2 < d <= R:
            px[x, y] = RIM
rose.save(OUT + 'rose.png')

if len(sys.argv) < 3:
    sys.exit(0)
prev = Image.new('RGBA', (sheet.width * 6 + 43 * 6 + 20, max(sheet.height * 6, 43 * 6)), (60, 140, 60, 255))
prev.paste(sheet.resize((sheet.width * 6, sheet.height * 6), Image.NEAREST), (0, 0), sheet.resize((sheet.width * 6, sheet.height * 6), Image.NEAREST))
r0 = rose.crop((0, 0, 43, 43)).resize((43 * 6, 43 * 6), Image.NEAREST)
prev.paste(r0, (sheet.width * 6 + 20, 0), r0)
prev.save(sys.argv[2])
