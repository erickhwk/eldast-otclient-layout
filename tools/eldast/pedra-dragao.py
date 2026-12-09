"""Pedra do dragão: aplica o tom do dragão da logo nas texturas de pedra da interface
os fundos de cor sólida cinza dos estilos, e gera o filete dourado do site do título das janelas.

    python tools/eldast/pedra-dragao.py

Lê as imagens ORIGINAIS do git (HEAD do commit base abaixo), então rodar de novo não tinge duas vezes.
Só os pixels cinza mudam: ícones, ouro, vermelho e textos claros ficam como estão.
"""
import io
import re
import os
import subprocess
import importlib.util
from PIL import Image, ImageDraw

RAIZ = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
BASE = '72ec741'  # commit com as texturas originais (antes da pedra do dragão)

spec = importlib.util.spec_from_file_location('tingir', os.path.join(os.path.dirname(__file__), 'tingir-pedra.py'))
tingir = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tingir)

# Pastas com a "pedra" da interface. Ficam de fora as de arte (magias, criaturas, efeitos, vocações...),
# a tela de login (que já tem o visual novo) e as imagens geradas por este script.
PASTAS = ['data/images/ui', 'data/images/inventory', 'data/images/options', 'data/images/optionstab', 'data/images/topbuttons',
          'data/images/bars', 'data/images/skin', 'data/images/healthmana']
PASTAS += [f'data/images/game/{p}' for p in ('actionbar', 'analyzer', 'battle', 'bigmap', 'combatmodes', 'console', 'cyclopedia',
                                              'imbuing', 'minimap', 'prey', 'slots', 'viplist')]
FORA_MODULOS = {'client_entergame', 'client_background', 'game_shaders', 'game_healthcircle'}
FORA = {'data/images/ui/eldast'}

OURO_LUZ, OURO_CLARO, OURO, OURO_ESCURO, FILETE, VAO = (255, 241, 200), (240, 210, 140), (197, 154, 78), (126, 92, 36), (143, 112, 58), (8, 10, 13)


def original(rel):
    """Bytes do arquivo no commit base (ou do disco, se for novo)."""
    try:
        return subprocess.run(['git', 'show', f'{BASE}:{rel}'], cwd=RAIZ, capture_output=True, check=True).stdout
    except subprocess.CalledProcessError:
        return open(os.path.join(RAIZ, rel), 'rb').read()


def px_tingido(r, g, b):
    l = .299 * r + .587 * g + .114 * b
    if l >= 170:  # brilho de texto/ícone claro: não mexe
        return r, g, b
    nr, ng, nb = tingir.tingir_px(r, g, b)
    w = min(1.0, (170 - l) / 35)  # some aos poucos entre 135 e 170
    return round(r + (nr - r) * w), round(g + (ng - g) * w), round(b + (nb - b) * w)


def eh_pedra(im):
    """Só textura de interface: a maior parte dos pixels visíveis é cinza de pedra.
    Ícones, arte e rótulos com texto (pouco cinza) ficam como estão."""
    p = im.copy()
    p.thumbnail((64, 64))
    vis = [q for q in p.getdata() if q[3] > 0]
    if not vis:
        return False
    cinza = sum(1 for r, g, b, a in vis if max(r, g, b) - min(r, g, b) < 20 and 25 < (r + g + b) / 3 < 150)
    return cinza / len(vis) >= .5


def tingir_arquivo(rel):
    dados = original(rel)
    try:
        im = Image.open(io.BytesIO(dados))
    except Exception:
        return False
    im = im.convert('RGBA')
    if not eh_pedra(im):
        return False
    px = im.load()
    mudou = False
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a:
                n = px_tingido(r, g, b)
                if n != (r, g, b):
                    px[x, y] = n + (a,)
                    mudou = True
    if mudou:
        im.save(os.path.join(RAIZ, rel), optimize=True)
    return mudou


def lista():
    arqs = []
    for p in PASTAS:
        for dp, _, fs in os.walk(os.path.join(RAIZ, p)):
            for f in fs:
                rel = os.path.relpath(os.path.join(dp, f), RAIZ).replace('\\', '/')
                # nome com espaço ou parênteses: o updater do cliente não codifica a URL e não baixa
                if f.lower().endswith('.png') and re.fullmatch(r'[A-Za-z0-9._/-]+', rel) and not any(rel.startswith(x) for x in FORA):
                    arqs.append(rel)
    for m in sorted(os.listdir(os.path.join(RAIZ, 'modules'))):
        if m in FORA_MODULOS:
            continue
        for dp, _, fs in os.walk(os.path.join(RAIZ, 'modules', m)):
            for f in fs:
                rel = os.path.relpath(os.path.join(dp, f), RAIZ).replace('\\', '/')
                if f.lower().endswith('.png') and re.fullmatch(r'[A-Za-z0-9._/-]+', rel):
                    arqs.append(rel)
    return arqs


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def ouro_v(t):
    return lerp(OURO_CLARO, OURO, t / .5) if t < .5 else lerp(OURO, OURO_ESCURO, (t - .5) / .5)


def filete():
    """Linha do título das janelas: some nas pontas, acende no meio (o .filete do site). Esticada na largura."""
    w = 200
    im = Image.new('RGBA', (w, 1))
    for x in range(w):
        t = x / (w - 1)
        a = min(t / .12, 1, (1 - t) / .12)
        im.putpixel((x, 0), lerp(FILETE, OURO, 1 - abs(t - .5) * 2) + (round(255 * a),))
    return im


COR = re.compile(r'''(background-color\s*[:=]\s*["']?|setBackgroundColor\(\s*["']|background\s*:\s*)#([0-9a-fA-F]{6})([0-9a-fA-F]{2})?''')

COR_LUA = re.compile(r'''(["'])#([0-9a-fA-F]{6})([0-9a-fA-F]{2})?(?=["'])''')
LUA_TEXTO = re.compile(r'setColor\(|setStringColor|setBorderColor|COVERED_COLOR')  # linhas de cor de texto/borda


def tingir_cores():
    """Fundos de cor sólida cinza dos estilos (.otui, .lua, .html, .css): mesmo tom da pedra.
    Só cinza puro (diferença entre canais <= 4), então rodar de novo não tinge duas vezes."""
    n = 0
    for base in ('modules', 'data/styles'):
        for dp, _, fs in os.walk(os.path.join(RAIZ, base)):
            for f in fs:
                if not f.endswith(('.otui', '.lua', '.html', '.css')):
                    continue
                p = os.path.join(dp, f)
                if any(m in p for m in FORA_MODULOS):
                    continue
                s = open(p, encoding='utf-8', errors='surrogateescape', newline='').read()

                def troca(m):
                    nonlocal n
                    h = m.group(2)
                    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
                    if max(r, g, b) - min(r, g, b) > 4 or not 24 <= (r + g + b) / 3 < 150:
                        return m.group(0)
                    n += 1
                    nr, ng, nb = px_tingido(r, g, b)
                    return f'{m.group(1)}#{nr:02x}{ng:02x}{nb:02x}{m.group(3) or ""}'

                def troca_lua(m):
                    # cor solta numa string Lua (ex.: linhas alternadas "#484848"/"#414141"):
                    # só cinza escuro, que é fundo; cinza claro costuma ser texto
                    h = m.group(2)
                    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
                    if (r + g + b) / 3 > 100:
                        return m.group(0)
                    return troca(m)
                novo = COR.sub(troca, s)
                if f.endswith('.lua') and not p.replace('\\', '/').endswith('corelib/ui/tooltip.lua'):
                    novo = '\n'.join(LUA_TEXTO.search(l) and l or COR_LUA.sub(troca_lua, l) for l in novo.split('\n'))
                if novo != s:
                    open(p, 'w', encoding='utf-8', errors='surrogateescape', newline='').write(novo)
    return n


def main():
    arqs = lista()
    n = sum(tingir_arquivo(a) for a in arqs)
    print(f'{n} de {len(arqs)} imagens tingidas')
    destino = os.path.join(RAIZ, 'data', 'images', 'ui', 'eldast')
    os.makedirs(destino, exist_ok=True)
    filete().save(os.path.join(destino, 'filete-ouro.png'))
    print(tingir_cores(), 'fundos de cor sólida tingidos')
    print('detalhes dourados em', destino)


if __name__ == '__main__':
    main()
