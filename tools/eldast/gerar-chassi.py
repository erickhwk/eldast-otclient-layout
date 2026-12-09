"""Fundo da HUD do Eldast (aprovado no canvas "Eldast — Modernização da HUD").

Gera em data/images/ui/eldast/ (pasta que o pedra-dragao.py não tinge):
  chassi.png        176x176  pedra do fundo (~#101418), ladrilhável sem emenda
  luz.png           480x270  iluminação + vinheta, esticada sobre a tela inteira (image-smooth)
  mapa-borda.png    128x128  moldura do mapa: 1 px preto por fora, 1 px cinza #4b5a63 por dentro (border 2)
  coluna-botoes.png 36x32    botões de abrir/fechar coluna, 9x16: linha 0 seta ▶, linha 1 seta ◀;
                             colunas normal 0 / hover 9 / pressionado 18 / desabilitado 27
  poco.png          64x64    poço escuro 9-slice (border 3): fundo #07090b, sombra interna em cima,
                             contorno preto e 1 px de luz embaixo (área do texto do chat)
  aba-chat.png      96x54    abas do chat "contínuas", 96x18: linha 0 ativa (poço do chat + filete
                             dourado, emenda no chat), linha 1 inativa (pedra escura), linha 2 hover

chassi.png parte de data/images/ui/background_dark.png (já em pedra do dragão): recorta o miolo
(4..92, sem as bordas do ladrilho), espelha 2x2 para ladrilhar sem emenda e escurece (x0,75).
Não tinge de novo.

Uso: python -I tools/eldast/gerar-chassi.py   (na raiz do repo)
"""
import math
import os
from PIL import Image, ImageEnhance, ImageOps

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UI = os.path.join(RAIZ, 'data', 'images', 'ui')
OUT = os.path.join(UI, 'eldast')


def chassi():
    base = Image.open(os.path.join(UI, 'background_dark.png')).convert('RGB').crop((4, 4, 92, 92))
    w, h = base.size
    t = Image.new('RGB', (w * 2, h * 2))
    t.paste(base, (0, 0))
    t.paste(ImageOps.mirror(base), (w, 0))
    t.paste(ImageOps.flip(base), (0, h))
    t.paste(ImageOps.flip(ImageOps.mirror(base)), (w, h))
    return ImageEnhance.Brightness(t).enhance(0.75)


def luz(W=480, H=270):
    """Luz fria suave vinda do alto (mais forte no topo das laterais) e vinheta nas bordas."""
    img = Image.new('RGBA', (W, H))
    px = img.load()
    cor = (150, 175, 190)

    def elipse(x, y, cx, cy, rx, ry):
        d = math.sqrt(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2)
        return max(0.0, 1.0 - d)

    for y in range(H):
        for x in range(W):
            u, v = x / W, y / H
            a = 0.10 * min(1, elipse(u, v, 0.5, 0.28, 0.55, 0.50) / 0.72)
            a = max(a, 0.08 * min(1, elipse(u, v, 0.0, 0.18, 0.28, 0.65) / 0.70))
            a = max(a, 0.08 * min(1, elipse(u, v, 1.0, 0.18, 0.28, 0.65) / 0.70))
            a = max(a, 0.025 * max(0.0, 1 - v / 0.35))
            # vinheta: escurece fora de uma elipse central
            d = math.sqrt(((u - 0.5) / 0.5) ** 2 + ((v - 0.4) / 0.6) ** 2)
            vin = 0.0 if d < 0.55 else min(0.35, (d - 0.55) / 0.45 * 0.35)
            # compõe luz (cor, a) por baixo e preto (vin) por cima
            ar = vin + a * (1 - vin)
            if ar <= 0:
                px[x, y] = (0, 0, 0, 0)
                continue
            r = tuple(int(c * a * (1 - vin) / ar) for c in cor)
            px[x, y] = r + (int(ar * 255),)
    return img


def mapa_borda():
    img = Image.new('RGBA', (6, 6), (0, 0, 0, 0))
    for x in range(6):
        for y in range(6):
            if x in (0, 5) or y in (0, 5):
                img.putpixel((x, y), (0, 0, 0, 255))
            elif x in (1, 4) or y in (1, 4):
                img.putpixel((x, y), (75, 90, 99, 255))
    return img


def coluna_botoes():
    W, H = 9, 16
    img = Image.new('RGBA', (W * 4, H * 2), (0, 0, 0, 0))
    estados = [  # (topo, base, seta, alfa)
        ((42, 53, 60), (24, 32, 37), (174, 184, 190), 255),
        ((52, 64, 72), (30, 39, 45), (240, 210, 140), 255),
        ((22, 28, 32), (36, 46, 52), (174, 184, 190), 255),
        ((42, 53, 60), (24, 32, 37), (174, 184, 190), 90),
    ]
    for linha, direita in ((0, True), (1, False)):
        for col, (topo, base, seta, alfa) in enumerate(estados):
            ox, oy = col * W, linha * H
            for y in range(H):
                t = y / (H - 1)
                c = tuple(round(topo[i] + (base[i] - topo[i]) * t) for i in range(3))
                for x in range(W):
                    if x in (0, W - 1) or y in (0, H - 1):
                        px = (0, 0, 0, alfa)
                    elif y == 1:
                        px = tuple(min(255, v + 18) for v in c) + (alfa,)
                    else:
                        px = c + (alfa,)
                    img.putpixel((ox + x, oy + y), px)
            # seta: triângulo de 4 de largura e 7 de altura, centrado
            for k in range(4):
                xx = (2 + k) if direita else (6 - k)
                for yy in range(4 + k, 12 - k):
                    img.putpixel((ox + xx, oy + yy), seta + (alfa,))
    return img


def aba_chat():
    """Abas "contínuas": a ativa é o próprio poço do chat (#07090b) com filete dourado em cima e sem
    borda embaixo, para emendar no chat; as inativas são pedra escura discreta, 2 px mais baixas."""
    W, H = 96, 18
    img = Image.new('RGBA', (W, H * 3), (0, 0, 0, 0))
    # linha 0: ativa
    for y in range(H):
        for x in range(W):
            if y == 0:
                px = (197, 154, 78, 255)
            elif x in (0, W - 1):
                px = (0, 0, 0, 255)
            else:
                px = (7, 9, 11, 255)
            img.putpixel((x, y), px)
    # linhas 1 e 2: inativa e hover (começam 2 px abaixo)
    for linha, (topo, base) in ((1, ((34, 43, 49), (24, 31, 36))), (2, ((44, 55, 62), (30, 39, 45)))):
        oy = linha * H
        for y in range(2, H):
            t = (y - 2) / (H - 3)
            c = tuple(round(topo[i] + (base[i] - topo[i]) * t) for i in range(3))
            for x in range(W):
                if x in (0, W - 1) or y in (2, H - 1):
                    px = (0, 0, 0, 255)
                elif y == 3:
                    px = (62, 76, 84, 255)
                else:
                    px = c + (255,)
                img.putpixel((x, oy + y), px)
    return img


def poco():
    img = Image.new('RGBA', (12, 12), (7, 9, 11, 235))
    for x in range(12):
        for y in range(12):
            if x in (0, 11) or y == 0:
                img.putpixel((x, y), (0, 0, 0, 255))
            elif y == 11:
                img.putpixel((x, y), (75, 90, 99, 90))
            elif y == 1:
                img.putpixel((x, y), (2, 3, 4, 245))
    return img


def ampliar_9slice(img, borda, lado):
    """Amplia uma imagem 9-slice repetindo o miolo e as bordas dentro do próprio PNG.

    O motor desenha o miolo e as bordas de imagens com image-border repetindo o pedaço original;
    com miolo de poucos px, um widget grande vira centenas de milhares de quadrados por quadro
    (o painel do mapa com miolo de 2 px fazia o cliente vazar gigas de RAM). Ampliando aqui, o
    desenho na tela é o mesmo e o motor gera poucas dezenas de quadrados.
    """
    w, h = img.size
    cw, ch = w - 2 * borda, h - 2 * borda
    out = Image.new(img.mode, (lado, lado))
    for oy in range(lado):
        sy = oy if oy < borda else (h - (lado - oy) if oy >= lado - borda else borda + (oy - borda) % ch)
        for ox in range(lado):
            sx = ox if ox < borda else (w - (lado - ox) if ox >= lado - borda else borda + (ox - borda) % cw)
            out.putpixel((ox, oy), img.getpixel((sx, sy)))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    chassi().save(os.path.join(OUT, 'chassi.png'))
    luz().save(os.path.join(OUT, 'luz.png'))
    ampliar_9slice(mapa_borda(), 2, 128).save(os.path.join(OUT, 'mapa-borda.png'))
    coluna_botoes().save(os.path.join(OUT, 'coluna-botoes.png'))
    aba_chat().save(os.path.join(OUT, 'aba-chat.png'))
    ampliar_9slice(poco(), 3, 64).save(os.path.join(OUT, 'poco.png'))
    print('ok')


if __name__ == '__main__':
    main()
