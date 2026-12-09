"""Quadros internos e janela "nova" do Eldast na linguagem da janela grande (etapa 3).

Os quadros chanfrados do cliente (groupbox, painéis com cabeçalho, molduras de 2 e 3 px) são desenhados
direto por image-source em dezenas de módulos, então a troca é feita nas próprias imagens, mantendo
tamanho e geometria (nenhum image-border/clip muda):

  - o filete azulado claro do chanfro (tons ~#41545F..#4A5E6A, só nos 4 px de fora) vira:
      anel de fora  -> contorno preto #040607
      dentro, em cima/à esquerda -> fio de luz #38444C
      dentro, embaixo/à direita  -> sombra #1E2529
  - popupwindow.png (NewWindow/NewMainWindow) e window_new.png (FloatingInputWindow, caixas de mensagem da
    loja, Bosstiary, Highscore): além disso, a linha 15 do cabeçalho vira o filete dourado #8F703A.

Lê as imagens da versão fixa do repositório (commit a776702, pedra do dragão já aplicada), nunca do
arquivo em disco: rodar de novo dá sempre o mesmo resultado.

Uso: python -I tools/eldast/gerar-quadros.py   (na raiz do repo)
"""
import io
import os
import subprocess
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = 'a776702'
IMAGENS = [
    '2pixel_up_frame_borderimage', '2pixel_up_frame_borderimage_dark', '2pixel-up-frame-borderimage',
    't2pixel-up-frame-borderimage', 't2pixel-up-frame-borderimage_2', 'widget-borderimage',
    '3pixel-frame-borderimage', '3pixel_frame_borderimage', 'popupwindow', 'window_new',
]
# linha do cabeçalho que vira filete dourado
FILETE = {'popupwindow': 15, 'window_new': 15}
PRETO = (4, 6, 7, 255)
LUZ = (56, 68, 76, 255)
SOMBRA = (30, 37, 41, 255)
OURO = (143, 112, 58, 255)


def original(nome):
    caminho = 'data/images/ui/%s.png' % nome
    dados = subprocess.run(['git', 'show', '%s:%s' % (BASE, caminho)], cwd=RAIZ, capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(dados)).convert('RGBA')


def claro(p):
    r, g, b, a = p
    return 55 <= r <= 85 and 70 <= g <= 100 and 80 <= b <= 112 and b > r + 15 and a > 0


def remapear(img):
    w, h = img.size
    px = img.load()
    for y in range(h):
        for x in range(w):
            if not claro(px[x, y]):
                continue
            d = min(x, y, w - 1 - x, h - 1 - y)
            if d >= 4:
                continue
            if d == 0:
                px[x, y] = PRETO
            elif d in (x, y):
                px[x, y] = LUZ
            else:
                px[x, y] = SOMBRA
    return img


def main():
    for nome in IMAGENS:
        img = remapear(original(nome))
        if nome in FILETE:
            px = img.load()
            for x in range(4, img.width - 4):
                px[x, FILETE[nome]] = OURO
        img.save(os.path.join(RAIZ, 'data', 'images', 'ui', nome + '.png'))
    print('ok')


if __name__ == '__main__':
    main()
