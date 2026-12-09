"""Barras de hotkey e botões do chat no padrão da HUD do Eldast.

Os sprites originais (setas das barras de hotkey, botões do chat) são ícones claros sobre um quadrado de
pedra antiga. Este script recorta o ícone (pixels claros) de cada quadro e o recompõe sobre o botão de
pedra escura da casa (o mesmo dos botões de coluna): degradê #2a353c -> #182025, contorno preto, fio de
luz em cima. Mantém o layout de cada sprite, então o .otui só troca o image-source.

Gera em data/images/ui/eldast/ (pasta que o pedra-dragao.py não tinge):
  hk-<nome>.png       setas das barras (17x51: normal / pressionado / desabilitado)
  console-botoes.png  botões do chat (48x111, mesmo layout de ui/console_buttons.png)
  barra-fundo.png     48x48 poço translúcido das fileiras de hotkey (9-slice, border 3)
  hk-slot.png         34x34 slot de hotkey: o actionbarslot original (moldura e pontinhos) com metade do brilho
  hk-slot-item.png    34x68 slot com item: o mesmo, sem os pontinhos; normal (0) e pressionado (34, mais fundo)
  botao-pedra.png     12x36 botão de pedra genérico, 9-slice border 3: normal 0 / hover 12 / pressionado 24

Uso: python -I tools/eldast/gerar-hotkeys.py   (na raiz do repo)
"""
import os
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IMG = os.path.join(RAIZ, 'data', 'images')
OUT = os.path.join(IMG, 'ui', 'eldast')

TOPO, BASE = (42, 53, 60), (24, 32, 37)
TOPO_PRESS, BASE_PRESS = (22, 28, 32), (36, 46, 52)
ICONE = (174, 184, 190)


def fundo(w, h, pressionado=False):
    topo, base = (TOPO_PRESS, BASE_PRESS) if pressionado else (TOPO, BASE)
    img = Image.new('RGBA', (w, h))
    for y in range(h):
        t = y / max(1, h - 1)
        c = tuple(round(topo[i] + (base[i] - topo[i]) * t) for i in range(3))
        for x in range(w):
            if x in (0, w - 1) or y in (0, h - 1):
                px = (0, 0, 0, 255)
            elif y == 1 and not pressionado:
                px = tuple(min(255, v + 18) for v in c) + (255,)
            else:
                px = c + (255,)
            img.putpixel((x, y), px)
    return img


def icone(celula, limiar=120):
    """Máscara (0..255) dos pixels claros do quadro original."""
    w, h = celula.size
    m = Image.new('L', (w, h), 0)
    for y in range(h):
        for x in range(w):
            r, g, b, a = celula.getpixel((x, y))
            lum = (r * 299 + g * 587 + b * 114) // 1000
            if a > 0 and lum >= limiar:
                m.putpixel((x, y), min(255, (lum - limiar) * 255 // max(1, 200 - limiar)))
    return m


def recompor(celula, estado, mascara=None, deslocar=True):
    """estado: 'normal' | 'press' | 'off'. mascara: ícone a usar (para 'off', o do quadro normal)."""
    w, h = celula.size
    img = fundo(w, h, estado == 'press')
    m = mascara if mascara is not None else icone(celula)
    alfa = 0.35 if estado == 'off' else 1.0
    cor = Image.new('RGBA', (w, h), ICONE + (255,))
    m2 = m.point(lambda v: int(v * alfa))
    dx = 1 if (estado == 'press' and deslocar) else 0
    if dx:  # pressionado: o ícone desce 1 px
        m3 = Image.new('L', (w, h), 0)
        m3.paste(m2.crop((0, 0, w - dx, h - dx)), (dx, dx))
        m2 = m3
    img.paste(cor, (0, 0), m2)
    return img


def seta(nome):
    """17x51: linhas normal (0) / pressionado (17) / desabilitado (34)."""
    src = Image.open(os.path.join(IMG, 'game', 'actionbar', nome + '.png')).convert('RGBA')
    normal = src.crop((0, 0, 17, 17))
    m = icone(normal)
    out = Image.new('RGBA', (17, 51))
    out.paste(recompor(normal, 'normal', m), (0, 0))
    out.paste(recompor(normal, 'press', m), (0, 17))
    out.paste(recompor(normal, 'off', m), (0, 34))
    out.save(os.path.join(OUT, 'hk-' + nome + '.png'))


def console_botoes():
    """Mesmo layout de ui/console_buttons.png: quadros 16x16, coluna 0 normal, 16 pressionado (32 = off)."""
    src = Image.open(os.path.join(IMG, 'ui', 'console_buttons.png')).convert('RGBA')
    W, H = src.size
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for y in range(0, H, 16):
        hq = min(16, H - y)
        normal = src.crop((0, y, 16, y + hq))
        m = icone(normal)
        if not m.getbbox():
            continue
        for x in range(0, W - 15, 16):
            quadro = src.crop((x, y, x + 16, y + hq))
            if not quadro.getbbox() or quadro.getpixel((8, 8))[3] == 0 and not icone(quadro).getbbox():
                continue
            estado = 'normal' if x == 0 else ('press' if x == 16 else 'off')
            # cada quadro tem o próprio ícone, já deslocado no pressionado (ex.: cadeado aberto x fechado);
            # o 'off' usa o do normal
            mm = icone(quadro) if estado != 'off' else m
            out.paste(recompor(quadro, estado, mm, deslocar=False), (x, y))
    out.save(os.path.join(OUT, 'console-botoes.png'))


def barra_fundo():
    img = Image.new('RGBA', (12, 12), (0, 0, 0, 102))
    for x in range(12):
        for y in range(12):
            if y == 0 or x in (0, 11):
                img.putpixel((x, y), (0, 0, 0, 200))
            elif y == 1:
                img.putpixel((x, y), (0, 0, 0, 150))
            elif y == 11:
                img.putpixel((x, y), (75, 90, 99, 70))
    return img


def botao_pedra():
    out = Image.new('RGBA', (12, 36))
    out.paste(fundo(12, 12), (0, 0))
    hover = fundo(12, 12)
    px = hover.load()
    for x in range(1, 11):
        for y in range(1, 11):
            r, g, b, a = px[x, y]
            px[x, y] = (min(255, r + 10), min(255, g + 11), min(255, b + 12), a)
    out.paste(hover, (0, 12))
    out.paste(fundo(12, 12, True), (0, 24))
    return out


def hk_slot():
    """O slot original do cliente (com a moldura e os pontinhos, que o usuário prefere), bem mais escuro."""
    from PIL import ImageEnhance
    base = Image.open(os.path.join(IMG, 'game', 'actionbar', 'actionbarslot.png')).convert('RGBA')
    rgb = ImageEnhance.Brightness(base.convert('RGB')).enhance(0.5)
    rgb.putalpha(base.getchannel('A'))
    return rgb


def hk_slot_item():
    vazio = hk_slot()
    px = vazio.load()
    # apaga os pontinhos: a faixa do meio recebe a textura de 6 linhas acima
    for y in range(13, 21):
        for x in range(4, 30):
            px[x, y] = px[x, y - 8]
    out = Image.new('RGBA', (34, 68))
    out.paste(vazio, (0, 0))
    from PIL import ImageEnhance
    fundo_ = ImageEnhance.Brightness(vazio.convert('RGB')).enhance(0.7)
    fundo_.putalpha(vazio.getchannel('A'))
    out.paste(fundo_, (0, 34))
    return out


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
    for nome in ('arrow-left', 'double-arrow-left', 'arrow-right', 'double-arrow-right',
                 'arrow-up', 'double-arrow-up', 'arrow-down', 'double-arrow-down'):
        seta(nome)
    console_botoes()
    ampliar_9slice(barra_fundo(), 3, 48).save(os.path.join(OUT, 'barra-fundo.png'))
    botao_pedra().save(os.path.join(OUT, 'botao-pedra.png'))
    hk_slot().save(os.path.join(OUT, 'hk-slot.png'))
    hk_slot_item().save(os.path.join(OUT, 'hk-slot-item.png'))
    print('ok')


if __name__ == '__main__':
    main()
