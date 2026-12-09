"""Galeria de antes/depois das imagens da interface, para a documentação do layout.

Compara cada imagem alterada entre o OTClient original (primeiro commit do repositório) e o HEAD e monta
folhas por pasta em docs/eldast/layout/imagens/galeria/. Imagem nova (sem original) aparece só no "depois".

    python -I docs/eldast/layout/gerar-galeria.py            (na raiz do repo)
    python -I docs/eldast/layout/gerar-galeria.py <base>     (compara com outro commit, ex.: o início de um layout novo)

Rodar de novo apaga e refaz as folhas. Sai também imagens/galeria/indice.md com a lista das folhas.
"""
import io
import os
import shutil
import subprocess
import sys
from collections import defaultdict

from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'imagens', 'galeria')
EXT = ('.png', '.jpg', '.jpeg')

LARG = 1600          # largura da folha
CEL_MAX = 300        # lado máximo de cada imagem na célula
CEL_MIN = 96         # imagem menor que isto é ampliada (vizinho mais próximo) até caber
POR_FOLHA = 40
FUNDO = (24, 26, 28)
TEXTO = (220, 214, 200)
TEXTO2 = (150, 160, 166)


def git(*args, binario=False):
    r = subprocess.run(['git', '-C', RAIZ, *args], capture_output=True, check=True)
    return r.stdout if binario else r.stdout.decode('utf-8', 'replace')


def abrir(commit, caminho):
    try:
        return Image.open(io.BytesIO(git('show', f'{commit}:{caminho}', binario=True))).convert('RGBA')
    except Exception:
        return None


def xadrez(w, h, lado=8):
    im = Image.new('RGBA', (w, h), (40, 43, 46, 255))
    d = ImageDraw.Draw(im)
    for y in range(0, h, lado):
        for x in range(0, w, lado):
            if (x // lado + y // lado) % 2:
                d.rectangle([x, y, x + lado - 1, y + lado - 1], fill=(52, 56, 60, 255))
    return im


def caber(im):
    w, h = im.size
    if max(w, h) > CEL_MAX:
        f = CEL_MAX / max(w, h)
        return im.resize((max(1, round(w * f)), max(1, round(h * f))), Image.LANCZOS), f
    if max(w, h) < CEL_MIN:
        f = max(1, CEL_MIN // max(w, h))
        return im.resize((w * f, h * f), Image.NEAREST), f
    return im, 1


def fonte(tam):
    for nome in ('C:/Windows/Fonts/verdana.ttf', 'C:/Windows/Fonts/arial.ttf', 'DejaVuSans.ttf'):
        try:
            return ImageFont.truetype(nome, tam)
        except OSError:
            pass
    return ImageFont.load_default()


F1, F2 = fonte(13), fonte(11)


def celula(nome, antes, depois):
    """Uma entrada: nome em cima, antes -> depois embaixo, com escala anotada."""
    pecas = []
    for rot, im in (('antes', antes), ('depois', depois)):
        if im is None:
            continue
        c, f = caber(im)
        fundo = xadrez(c.width, c.height)
        fundo.alpha_composite(c)
        info = f'{rot} {im.width}x{im.height}' + ('' if f == 1 else f'  ({f:g}x)' if f >= 1 else f'  ({f:.2f}x)')
        pecas.append((info, fundo))
    w = sum(p[1].width for p in pecas) + 24 * (len(pecas) - 1) + 16
    w = max(w, int(F1.getlength(nome)) + 16)
    h = max(p[1].height for p in pecas) + 44
    cel = Image.new('RGBA', (w, h), FUNDO + (255,))
    d = ImageDraw.Draw(cel)
    d.text((8, 4), nome, font=F1, fill=TEXTO)
    x = 8
    for i, (info, im) in enumerate(pecas):
        d.text((x, 22), info, font=F2, fill=TEXTO2)
        cel.paste(im, (x, 38))
        x += im.width + 24
        if i == 0 and len(pecas) == 2:
            d.text((x - 18, 38 + im.height // 2 - 7), '>', font=F1, fill=(197, 154, 78))
    return cel


def montar(titulo, celulas):
    """Empacota células em linhas de largura LARG."""
    linhas, linha, lw = [], [], 0
    for c in celulas:
        if linha and lw + c.width > LARG:
            linhas.append(linha)
            linha, lw = [], 0
        linha.append(c)
        lw += c.width + 6
    if linha:
        linhas.append(linha)
    alt = 40 + sum(max(c.height for c in l) + 6 for l in linhas)
    folha = Image.new('RGB', (LARG, alt), (14, 16, 18))
    d = ImageDraw.Draw(folha)
    d.text((10, 10), titulo, font=fonte(18), fill=(226, 195, 131))
    y = 40
    for l in linhas:
        x = 0
        for c in l:
            folha.paste(c, (x, y), c)
            x += c.width + 6
        y += max(c.height for c in l) + 6
    return folha


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else git('rev-list', '--max-parents=0', 'HEAD').split()[0]
    mudancas = []
    for linha in git('diff', '--name-status', '--no-renames', base, 'HEAD').splitlines():
        st, caminho = linha.split('\t', 1)
        if st in ('A', 'M') and caminho.lower().endswith(EXT) and not caminho.startswith('docs/'):
            mudancas.append((st, caminho))
    grupos = defaultdict(list)
    for st, c in sorted(mudancas, key=lambda m: m[1]):
        grupos[os.path.dirname(c)].append((st, c))

    shutil.rmtree(SAIDA, ignore_errors=True)
    os.makedirs(SAIDA)
    indice = ['# Galeria de imagens alteradas', '',
              f'Comparação `{base[:7]}` (antes) → HEAD (depois). Gerada por `docs/eldast/layout/gerar-galeria.py`.', '',
              '| Pasta | Alteradas | Novas | Folha |', '|---|---|---|---|']
    for pasta, itens in grupos.items():
        cels = []
        for st, c in itens:
            depois = abrir('HEAD', c)
            antes = abrir(base, c) if st == 'M' else None
            if depois is None:
                continue
            cels.append(celula(os.path.basename(c) + ('' if st == 'M' else '  (nova)'), antes, depois))
        nome_base = pasta.replace('/', '__')
        for i in range(0, len(cels), POR_FOLHA):
            parte = '' if len(cels) <= POR_FOLHA else f'-{i // POR_FOLHA + 1}'
            arq = f'{nome_base}{parte}.jpg'
            montar(f'{pasta}{parte}', cels[i:i + POR_FOLHA]).save(os.path.join(SAIDA, arq), quality=82, optimize=True)
            nm = sum(1 for s, _ in itens[i:i + POR_FOLHA] if s == 'M')
            na = sum(1 for s, _ in itens[i:i + POR_FOLHA] if s == 'A')
            indice.append(f'| `{pasta}`{parte} | {nm} | {na} | [{arq}]({arq}) |')
    with open(os.path.join(SAIDA, 'indice.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(indice) + '\n')
    print(f'{len(mudancas)} imagens em {len(grupos)} pastas -> {SAIDA}')


if __name__ == '__main__':
    main()
