"""Três direções para as abas do chat, desenhadas com Pillow (fonte Verdana do Windows), ampliadas 2x."""
import sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
F = ImageFont.truetype('C:/Windows/Fonts/verdana.ttf', 11)
FB = ImageFont.truetype('C:/Windows/Fonts/verdanab.ttf', 11)
CHASSI = (14, 18, 21)
POCO = (7, 9, 11)
ABAS = [('Local Chat', 'on'), ('Server Log', 'unread'), ('NPCs', ''), ('Guild', 'hover')]
W, H = 96, 18


def grad(d, x0, y0, x1, y1, c0, c1):
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0 - 1)
        c = tuple(round(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))
        d.line([(x0, y), (x1 - 1, y)], fill=c)


def texto(d, x, y, w, h, s, cor, negrito=False):
    f = FB if negrito else F
    tw = d.textlength(s, font=f)
    d.text((x + (w - tw) / 2, y + (h - 13) / 2), s, font=f, fill=cor)


def losango(d, cx, cy, cor):
    d.polygon([(cx, cy - 3), (cx + 3, cy), (cx, cy + 3), (cx - 3, cy)], fill=cor)


def cena(variante):
    img = Image.new('RGB', (440, 62), CHASSI)
    d = ImageDraw.Draw(img)
    # poço do chat
    d.rectangle([4, 24, 435, 60], fill=POCO)
    d.line([(4, 24), (435, 24)], fill=(0, 0, 0))
    d.text((12, 30), '14:29 Druid Teste [200]: exura infir', font=F, fill=(255, 255, 0))
    d.text((12, 44), '14:30 You see a mailbox.', font=F, fill=(125, 136, 145))
    x = 10
    for nome, st in ABAS:
        y0 = 6
        if variante == 'A':
            if st == 'on':
                grad(d, x, y0, x + W, y0 + H, (78, 112, 163), (62, 94, 143))
                d.rectangle([x, y0, x + W - 1, y0 + H - 1], outline=(30, 44, 66))
                d.line([(x + 1, y0 + 1), (x + W - 2, y0 + 1)], fill=(120, 150, 196))
                losango(d, x + 10, y0 + 9, (226, 195, 131))
                texto(d, x + 6, y0, W - 6, H, nome, (243, 233, 210))
            else:
                topo, base = ((84, 76, 66), (58, 51, 44)) if st == 'hover' else ((70, 63, 54), (48, 42, 36))
                grad(d, x, y0, x + W, y0 + H, topo, base)
                d.rectangle([x, y0, x + W - 1, y0 + H - 1], outline=(20, 16, 12))
                d.line([(x + 1, y0 + 1), (x + W - 2, y0 + 1)], fill=(110, 98, 80))
                cor = (225, 80, 70) if st == 'unread' else ((240, 210, 140) if st == 'hover' else (200, 187, 160))
                texto(d, x, y0, W, H, nome, cor)
        elif variante == 'B':
            if st == 'on':
                d.rectangle([x, y0, x + W - 1, 24], fill=POCO)
                d.line([(x, y0), (x + W - 1, y0)], fill=(197, 154, 78))
                d.line([(x, y0), (x, 24)], fill=(0, 0, 0))
                d.line([(x + W - 1, y0), (x + W - 1, 24)], fill=(0, 0, 0))
                d.line([(x + 1, 24), (x + W - 2, 24)], fill=POCO)  # aba se une ao poço
                texto(d, x, y0 + 1, W, H, nome, (243, 233, 210))
            else:
                topo, base = ((44, 55, 62), (30, 39, 45)) if st == 'hover' else ((34, 43, 49), (24, 31, 36))
                grad(d, x, y0 + 2, x + W, y0 + H, topo, base)
                d.rectangle([x, y0 + 2, x + W - 1, y0 + H - 1], outline=(0, 0, 0))
                d.line([(x + 1, y0 + 3), (x + W - 2, y0 + 3)], fill=(62, 76, 84))
                cor = (225, 80, 70) if st == 'unread' else ((240, 210, 140) if st == 'hover' else (169, 180, 188))
                texto(d, x, y0 + 2, W, H - 2, nome, cor)
        else:  # C
            if st == 'on':
                texto(d, x, y0, W, H, nome, (243, 233, 210), negrito=True)
                d.rectangle([x + 10, y0 + H - 1, x + W - 11, y0 + H], fill=(197, 154, 78))
            else:
                if st == 'hover':
                    d.rectangle([x + 10, y0 + H, x + W - 11, y0 + H], fill=(110, 98, 80))
                cor = (225, 80, 70) if st == 'unread' else ((240, 210, 140) if st == 'hover' else (125, 136, 145))
                texto(d, x, y0, W, H, nome, cor)
        x += W + (2 if variante != 'C' else 0)
    return img


def main():
    linhas = []
    for v, titulo in (('A', 'A — refinada (marrom e aço, contorno fino, losango)'),
                      ('B', 'B — contínua (a aba ativa é o próprio poço do chat, filete dourado)'),
                      ('C', 'C — mínima (só texto; ativa sublinhada em ouro)')):
        cab = Image.new('RGB', (440, 18), (30, 30, 34))
        ImageDraw.Draw(cab).text((6, 2), titulo, font=F, fill=(226, 195, 131))
        linhas += [cab, cena(v)]
    H_ = sum(i.height for i in linhas) + 6 * len(linhas)
    out = Image.new('RGB', (440, H_), (30, 30, 34))
    y = 0
    for i in linhas:
        out.paste(i, (0, y))
        y += i.height + 6
    out = out.resize((out.width * 2, out.height * 2), Image.NEAREST)
    out.save(OUT)


if __name__ == '__main__':
    main()
