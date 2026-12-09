"""Pranchas do frame de party: variações (lateral, placas no mapa, grade compacta) + estados,
e a party encaixada na HUD atual (coluna lateral / flutuando no mapa)."""
import re, sys, os
S = sys.argv[1]
B = '/_blob/'
P = os.path.join(S, 'canvas/project')
base = open(os.path.join(P, 'Atual_T169.dc.html'), encoding='utf-8').read()
CSS0 = re.search(r'<style>\n(.*?)\n</style>', base, re.S).group(1)
VOC = B + 'ea55a9cd756c64f00d0ce4d9329a6b77'
SH_LS = B + '964c861ca26f25b7ce3f4e39b373be6b'   # líder, xp compartilhada ativa
SH_MS = B + '77713c428382e23f901c6ded6a51bbe9'   # membro, xp compartilhada ativa
SH_LN = B + 'b193310a17eb92941b277c5d3140a70b'   # líder, xp compartilhada desligada
SPR = B + '4f3e05d28b1a79d77ed0e4fdfddeade2'
WORLD = B + '0b1799cf5d17a6198252a789b8da915d'

CSS = '''
.voc{display:block;width:9px;height:9px;background-image:url(VOC);background-repeat:no-repeat;flex:none}
.shl{display:block;width:11px;height:11px;background-repeat:no-repeat;flex:none}
.shl.ls{background-image:url(SH_LS)}.shl.ms{background-image:url(SH_MS)}.shl.ln{background-image:url(SH_LN)}
.mb{display:block;width:14px;height:14px;background-image:url(SPR);background-repeat:no-repeat;flex:none}
.bt2{margin-left:auto;display:flex;gap:1px;align-items:center}
.bt2 .mb.dim{opacity:.35}
.pq-cnt{font:10px Verdana;color:#7D8891;margin-left:2px}
/* cores da vida: mesmas faixas da barra em cima da cabeça, em degradê */
.hv1{background:linear-gradient(#55c95c,#22802b)}
.hv2{background:linear-gradient(#86b25a,#4b7030)}
.hv3{background:linear-gradient(#d2bd45,#86721a)}
.hv4{background:linear-gradient(#d4503f,#7c1c13)}
.mpf{background:linear-gradient(#7d95ff,#3b55c4)}
.pfx{display:block;width:6px;height:6px;transform:rotate(45deg);background:#E2C383;box-shadow:0 0 0 1px rgba(0,0,0,.6),0 0 4px rgba(226,195,131,.6);flex:none;margin:0 1px}

/* A · janelinha lateral */
.pa{position:relative;padding:4px 7px 5px;margin:0 -7px}
.pa+.pa{box-shadow:inset 0 1px 0 rgba(0,0,0,.35),inset 0 2px 0 rgba(255,255,255,.025)}
.pa .tp{display:flex;align-items:center;gap:5px;height:13px}
.pa .nm{flex:1 1 auto;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#d6d2c8}
.pa .pc{font:10px Verdana;color:#A9B4BC;text-align:right;flex:none}
.pa .hp{position:relative;height:6px;margin-top:3px;background:#07090b;box-shadow:inset 0 1px 1px #000,0 0 0 1px #000}
.pa .hp i{display:block;height:100%;box-shadow:inset 0 1px 0 rgba(255,255,255,.22)}
.pa .mp{height:2px;margin-top:2px;background:#07090b;box-shadow:0 0 0 1px #000}
.pa .mp i{display:block;height:100%}
.pa.sel{background:linear-gradient(90deg,#4E70A3cc,#3E5E8F55 70%,transparent);box-shadow:inset 2px 0 0 #E2C383}
.pa.sel .nm{color:#f3e9d2}
.pa.hov{background:linear-gradient(90deg,rgba(70,61,52,.75),rgba(51,45,39,.3) 75%,transparent)}
.pa.alr{background:linear-gradient(90deg,rgba(150,30,20,.38),rgba(120,25,15,.10) 75%,transparent);box-shadow:inset 2px 0 0 #d9604c}
.pa.alr .nm{color:#F2B3A6}
.pa.alr .pc{color:#ff8a78;font-weight:bold}
.pa.alr .hp{box-shadow:inset 0 1px 1px #000,0 0 0 1px #000,0 0 6px rgba(217,96,76,.75)}
.pa.lng{opacity:.45}
.pa.lng .hp i,.pa.lng .mp i{filter:grayscale(.8)}

/* A compacta · grade de 2 colunas (party grande) */
.pg{display:grid;grid-template-columns:1fr 1fr;gap:3px;padding:1px 0}
.pg .tl{position:relative;height:22px;background:#07090b;box-shadow:inset 0 1px 1px #000,0 0 0 1px #000;overflow:hidden}
.pg .tl>i{position:absolute;left:0;top:0;bottom:2px;opacity:.62}
.pg .tl>s{position:absolute;left:0;bottom:0;height:2px}
.pg .tl .t{position:absolute;inset:0 4px 2px 4px;display:flex;align-items:center;gap:4px;font:10px Verdana;color:#ECE7DC;text-shadow:1px 1px 0 #000,-1px 0 0 #000,0 -1px 0 #000;white-space:nowrap;overflow:hidden}
.pg .tl .t span{overflow:hidden;text-overflow:ellipsis}
.pg .tl.alr{box-shadow:inset 0 0 0 1px #d9604c,0 0 6px rgba(217,96,76,.7)}
.pg .tl.lng{opacity:.45}
.pg .tl.sel{box-shadow:inset 0 0 0 1px #E2C383,0 0 0 1px #000}

/* B · placas flutuando no mapa */
.pbw{position:relative;width:172px}
.pbh{display:flex;align-items:center;gap:5px;height:17px;padding:0 4px 0 5px;margin-bottom:3px;font:bold 10px Verdana;color:#C8BBA0;text-shadow:1px 1px 0 #000;background:rgba(6,8,10,.78);box-shadow:0 0 0 1px rgba(0,0,0,.85),inset 0 1px 0 rgba(255,255,255,.06)}
.pbh .los{width:5px;height:5px}
.pbw.fant .pbh{opacity:0}
.pb{position:relative;height:24px;margin-bottom:3px;background:rgba(5,7,9,.70);box-shadow:0 0 0 1px rgba(0,0,0,.9),inset 0 1px 0 rgba(255,255,255,.05),0 3px 8px rgba(0,0,0,.45)}
.pb>i{position:absolute;left:0;top:0;bottom:3px;opacity:.6}
.pb>s{position:absolute;left:0;bottom:0;height:2px}
.pb .t{position:absolute;inset:0 6px 3px 5px;display:flex;align-items:center;gap:5px;color:#F1ECE2;text-shadow:1px 1px 0 #000,-1px 0 0 #000,0 -1px 0 #000,1px 0 0 #000}
.pb .t .nm{flex:1 1 auto;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.pb .t .pc{font:10px Verdana;color:#D7DEE3;flex:none}
.pb.alr{box-shadow:0 0 0 1px #000,0 0 0 2px #d9604c,0 0 10px rgba(217,96,76,.75)}
.pb.alr .pc{color:#ffb3a6;font-weight:bold}
.pb.hov{box-shadow:0 0 0 1px #000,0 0 0 2px rgba(197,154,78,.85),0 3px 8px rgba(0,0,0,.45)}
.pb.lng{opacity:.5}
.pb.lng>i{filter:grayscale(.85)}

/* pranchas */
.tit{position:absolute;left:40px;top:28px;font:22px Cinzel;color:#E2C383}
.sub{position:absolute;left:40px;top:62px;font:12px Verdana;color:#A9B4BC;width:1800px}
.cell{position:absolute}
.cell .z{zoom:1.6;position:relative}
.cap2{margin-top:12px;width:300px;font:11px Verdana;color:#A9B4BC;line-height:16px}
.cap2 b{display:block;color:#E2C383;font:bold 11px Verdana;margin-bottom:2px}
.chao{position:relative;padding:10px;background:#000 url(WORLD) -260px -120px;box-shadow:0 0 0 1px #4b5a63,0 0 0 2px #000}
.chao.esc{background-position:-900px -520px}
.legend{position:absolute;left:0;right:0;top:640px;bottom:0;background:rgba(8,10,12,.92);box-shadow:0 -1px 0 rgba(75,90,99,.5)}
.legend .gt{position:absolute;font:bold 11px Verdana;color:#E2C383}
.st{position:absolute;width:230px}
.st .lb{margin-top:10px;font:10px Verdana;color:#7D8891;line-height:14px}
.st .lb b{color:#C8BBA0;font-weight:bold}
'''.replace('VOC', VOC).replace('SH_LS', SH_LS).replace('SH_MS', SH_MS).replace('SH_LN', SH_LN).replace('SPR', SPR).replace('WORLD', WORLD)
CSS = CSS0 + CSS

VX = dict(K=0, P=9, S=18, D=27, M=36)
POS = dict(min=0, max=14, x=28, up=42, flt=56, tg=70, lk=84, ul=98, mn=112, nw=126)
def mb(k, row=0, dim=False):
    return '<i class="mb%s" style="background-position:-%dpx -%dpx"></i>' % (' dim' if dim else '', POS[k], row * 14)
def voc(v): return '<i class="voc" style="background-position:-%dpx 0"></i>' % VX[v]
def hvc(p): return 'hv1' if p > 92 else 'hv2' if p > 60 else 'hv3' if p > 30 else 'hv4'

# nome, vocação, vida, mana, estado (sel/hov/alr/lng), escudo (ls/ms/ln), fixado
PARTY = [
    ('Menino Ney', 'K', 88, 41, '', 'ls', False),
    ('Iolanda', 'D', 100, 76, '', 'ms', True),
    ('Rabe', 'P', 27, 58, 'alr', 'ms', False),
    ('Kotoko', 'S', 64, 22, '', 'ms', False),
    ('Teniogo', 'M', 100, 90, 'lng', 'ms', False),
]

def row_a(m, st=None, mana=True):
    n, v, hp, mp, e, sh, fx = m
    e = st if st is not None else e
    pc = '&mdash;' if e == 'lng' else '%d%%' % hp
    s = '<div class="pa %s"><div class="tp">%s%s<span class="nm">%s</span>%s<span class="pc">%s</span></div>' % (
        e, voc(v), '<i class="pfx"></i>' if fx else '', n, '<i class="shl %s"></i>' % sh if sh in ('ls', 'ln') else '', pc)
    s += '<div class="hp"><i class="%s" style="width:%d%%"></i></div>' % (hvc(hp), hp)
    if mana: s += '<div class="mp"><i class="mpf" style="width:%d%%"></i></div>' % mp
    return s + '</div>'

def win_a(members, foco=False, mana=True, titulo='Party'):
    return ('<div class="pn%s" style="width:176px"><div class="h"><span class="los"></span>%s<span class="pq-cnt">%d</span><span class="bt2"><i class="shl ls" style="margin-right:3px"></i>%s%s</span></div><div class="b" style="padding:3px 7px 4px">%s</div></div>'
            % (' foco' if foco else '', titulo, len(members) + 1,
               ''.join([mb('ul', 1), mb('flt', 1)]) if foco else '',
               mb('min', dim=not foco) + mb('x', dim=not foco),
               ''.join(row_a(m, mana=mana) for m in members)))

def tile(m, st=None):
    n, v, hp, mp, e, sh, fx = m
    e = st if st is not None else e
    return '<div class="tl %s"><i class="%s" style="width:%d%%"></i><s class="mpf" style="width:%d%%"></s><div class="t">%s<span>%s</span></div></div>' % (e, hvc(hp), hp, mp, voc(v), n)

BIG = PARTY + [('Hanna', 'D', 95, 60, '', 'ms', False), ('Vexon', 'K', 71, 35, 'sel', 'ms', False), ('Lyra', 'S', 49, 81, '', 'ms', False),
               ('Old Tom', 'P', 100, 44, '', 'ms', False)]

def win_c(members):
    return ('<div class="pn" style="width:176px"><div class="h"><span class="los"></span>Party<span class="pq-cnt">%d</span><span class="bt2"><i class="shl ls" style="margin-right:3px"></i>%s%s</span></div><div class="b" style="padding:5px 6px 6px"><div class="pg">%s</div></div></div>'
            % (len(members) + 1, mb('min', dim=True), mb('x', dim=True), ''.join(tile(m) for m in members)))

def plate(m, st=None):
    n, v, hp, mp, e, sh, fx = m
    e = st if st is not None else e
    pc = '&mdash;' if e == 'lng' else '%d%%' % hp
    return '<div class="pb %s"><i class="%s" style="width:%d%%"></i><s class="mpf" style="width:%d%%"></s><div class="t">%s%s<span class="nm">%s</span>%s<span class="pc">%s</span></div></div>' % (
        e, hvc(hp), hp, mp, voc(v), '<i class="pfx"></i>' if fx else '', n, '<i class="shl %s"></i>' % sh if sh in ('ls', 'ln') else '', pc)

def win_b(members, cab=True):
    h = '<div class="pbh"><span class="los"></span>Party<span class="pq-cnt">%d</span><span class="bt2">%s%s</span></div>' % (len(members) + 1, mb('ul', 1), mb('flt', 1))
    return '<div class="pbw%s">%s%s</div>' % ('' if cab else ' fant', h, ''.join(plate(m) for m in members))

# ---------------- prancha 1: variações ----------------
cells = []
def cell(x, y, html, t, txt, w=300):
    cells.append('<div class="cell" style="left:%dpx;top:%dpx"><div class="z">%s</div><div class="cap2" style="width:%dpx"><b>%s</b>%s</div></div>' % (x, y, html, w, t, txt))

cell(40, 110, win_a(PARTY, foco=True), 'A · Janelinha lateral',
     'Mesma moldura das outras janelinhas: entra na coluna, minimiza, trava, salva a posição. Uma linha por membro: vocação, nome, % de vida; barra de vida de 6 px em poço e a mana em 2 px por baixo. O escudo do líder diz se a XP compartilhada está ligada.')
cell(560, 110, '<div class="chao">' + win_b(PARTY) + '</div>', 'B · Placas no mapa',
     'Sem janela: placas escuras translúcidas no canto do mapa, a barra é a própria placa (vida no fundo, mana no filete de baixo). O cabeçalho “Party” só aparece com o mouse em cima, para arrastar e travar. Segue o princípio “o que acontece no jogo fica na tela”.')
cell(1080, 110, win_c(BIG), 'C · Grade compacta (party grande)',
     'Modo compacto da A para parties de 6 a 10+: duas colunas de ladrilhos, a vida pinta o fundo, mana no filete. Some o %; o alerta vira contorno vermelho. Liga pelo botão de filtro ou sozinho a partir de 6 membros.')
cell(1600, 110, '<div class="chao esc">' + win_b(PARTY[:3], cab=False) + '</div>', 'B sobre chão escuro, sem mouse',
     'Conferência de legibilidade: com o cabeçalho escondido sobram só as placas. Texto creme com contorno preto, como o nome em cima do personagem.', w=260)

def st(x, y, html, t, txt):
    return '<div class="st" style="left:%dpx;top:%dpx"><div class="z" style="zoom:1.4">%s</div><div class="lb"><b>%s</b><br>%s</div></div>' % (x, y, html, t, txt)
M = PARTY[0]
leg = ('<div class="legend">'
       + '<div class="gt" style="left:40px;top:18px">Estados · A (lateral)</div>'
       + st(40, 46, '<div class="pn" style="width:176px;margin:0"><div class="b" style="padding:3px 7px">' + row_a(M, '') + '</div></div>', 'normal', 'linha sem fundo; separador de 1 px')
       + st(340, 46, '<div class="pn" style="width:176px;margin:0"><div class="b" style="padding:3px 7px">' + row_a(M, 'hov') + '</div></div>', 'mouse em cima', 'fundo marrom das abas (hover)')
       + st(640, 46, '<div class="pn" style="width:176px;margin:0"><div class="b" style="padding:3px 7px">' + row_a(PARTY[2], 'alr') + '</div></div>', 'abaixo do alerta (50%)', 'faixa vermelha à esquerda, brilho na barra; pulsa a cada 350 ms')
       + st(940, 46, '<div class="pn" style="width:176px;margin:0"><div class="b" style="padding:3px 7px">' + row_a(PARTY[4], 'lng') + '</div></div>', 'fora de alcance', 'apagado e sem %; a última vida conhecida fica cinza')
       + st(1240, 46, '<div class="pn" style="width:176px;margin:0"><div class="b" style="padding:3px 7px">' + row_a(PARTY[1], '') + '</div></div>', 'fixado no topo', 'losango dourado antes do nome (menu do botão direito)')
       + st(1540, 46, '<div class="pn" style="width:176px;margin:0"><div class="b" style="padding:3px 7px">' + row_a(('Vexon', 'K', 71, 35, '', 'ms', False), 'sel', mana=False) + '</div></div>', 'alvo / sem mana', 'aço azul como na Battle List; mana pode ser desligada')
       + '<div class="gt" style="left:40px;top:214px">Estados · B (placas)</div>'
       + st(40, 242, '<div class="chao" style="padding:6px;width:max-content"><div class="pbw">' + plate(M, '') + '</div></div>', 'normal', 'placa 70% opaca')
       + st(340, 242, '<div class="chao" style="padding:6px;width:max-content"><div class="pbw">' + plate(M, 'hov') + '</div></div>', 'mouse em cima', 'contorno dourado de foco')
       + st(640, 242, '<div class="chao" style="padding:6px;width:max-content"><div class="pbw">' + plate(PARTY[2], 'alr') + '</div></div>', 'abaixo do alerta', 'contorno vermelho com brilho, pulsando')
       + st(940, 242, '<div class="chao" style="padding:6px;width:max-content"><div class="pbw">' + plate(PARTY[4], 'lng') + '</div></div>', 'fora de alcance', 'meia opacidade, barra cinza')
       + st(1240, 242, '<div class="chao esc" style="padding:6px;width:max-content"><div class="pbw">' + plate(('Menino Ney', 'K', 100, 100, '', 'ln', False)) + '</div></div>', 'líder, XP compartilhada desligada', 'escudo do líder com o X vermelho')
       + '</div>')

V1 = ('<div class="tit">Frame de party</div><div class="sub">Três caminhos para a mesma informação (vida, mana, vocação, líder e XP compartilhada, alcance). Tudo vem do que o cliente já recebe: nada novo no servidor. Ampliado 1,6×.</div>'
      + ''.join(cells) + leg)

def doc(nome, body, hud_cls='hud v-b v-e'):
    return '''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>%s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
%s
</style>
</helmet>
<div class="%s" style="position: relative; width: 1920px; height: 1080px">
<div id="chassi"></div>
%s
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview": {"width": 1920, "height": 1080}}'>
class Component extends DCLogic {
renderVals() {
return {};
}
}
</script>
</body>
</html>
''' % (nome, CSS, hud_cls, body)

open(os.path.join(P, 'Party_Variacoes.dc.html'), 'w', encoding='utf-8').write(doc('Frame de party · variações e estados', V1))

# ---------------- pranchas 2 e 3: na HUD ----------------
hud = base.replace(CSS0, CSS)
# A: na coluna esquerda, embaixo do Hunting Analyser
lin = [l for l in hud.split('\n') if l.startswith('<div class="col" style="left:8px;top:8px">')][0]
assert lin.endswith('</div>')
painel = win_a(PARTY).replace('style="width:176px"', '')
hudA = hud.replace(lin, lin[:-6] + painel + '</div>')
hudA = hudA.replace('<title>', '<title>Party lateral · ').replace('{{moldura}}', 'cinza')
open(os.path.join(P, 'Party_HUD_Lateral.dc.html'), 'w', encoding='utf-8').write(hudA)
# B: flutuando no canto do mapa
placas = '<div style="position:absolute;left:262px;top:48px;z-index:5">' + win_b(PARTY, cab=False) + '</div>'
hudB = hud.replace('<div class="sb cla"', placas + '\n<div class="sb cla"', 1)
hudB = hudB.replace('<title>', '<title>Party no mapa · ').replace('{{moldura}}', 'cinza')
open(os.path.join(P, 'Party_HUD_Mapa.dc.html'), 'w', encoding='utf-8').write(hudB)
print('ok')
