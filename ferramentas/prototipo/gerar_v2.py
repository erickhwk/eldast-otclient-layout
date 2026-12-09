"""Gera artboards da HUD com colunas e barras de hotkey configuráveis (variação B escura)."""
import re, sys, json, os
S = sys.argv[1]
B = '/_blob/'
base = open(os.path.join(S, 'canvas/project/B.dc.html'), encoding='utf-8').read()
CSS = re.search(r'<style>\n(.*?)\n</style>', base, re.S).group(1)
IT = {'o34':'ba0833e240b8aa1832c9d4c71dbf8104','o128':'f22ad5a337b320601c9998f051fc4d93','238':'e3370bc30d69d56eece60966b4ca919b',
 '239':'00d2ab55d823f8699f7af7edb5c8da46','2854':'3ed2c71a08bb4145bfd1bb39f9d0d337','3003':'51dca04b5fc94a7fd786213ebea68685',
 '3031':'1e439aca6e1915a1d460e253188f3f04','3035':'86a6182b2ea3f2b21fe3e5623bca1111','3043':'23259ddb06d7cb8f761e975ec8b0cb55',
 '3079':'8f56d5a896a548c7c695c50515fe2551','3081':'2b50c625baae84d86c9b8445d3021aa6','3098':'371614efc6be8402b106eb5946232358',
 '3155':'1183cb5ffaf5150286d5a951d890a4b8','3161':'e891930d828b538b62e8bbd1791b1935','3288':'a0b83ea3ba91560c9672ee7a53b60e4b',
 '3364':'117e97dc3a5367d4b6ac6eec732b6aa3','3366':'f96dca48ef9619a6d1f3bc53f3a5978b','3387':'3b3f2c0958ab48a3b6ddf1931aee945c',
 '3414':'d61e62a0a4029ed4f1a56a11dd68548e','3457':'ee7cc0ccfe31ab8a1c2f5bc79a48700a','3725':'280b74dd0a47cefdebb9edfe546c4b1b',
 '7643':'4b59007406938c76be28aa00e0a9bea9','9602':'ad8fdfca975f545f1919779437b5ad2b','o39':'10b637c51d7221ef9c42ec6bb7546539'}
PEDRA_E = '0c19d6931eceb69f4c30e6ef2189ca10'; CHASSI_E = '8a94e65211e0aed2eb823b2334dfe45b'
LOGO = '019cf14104484605ad8aedd77507d3e6'; HIP = '7f21bbdd79e214a52fee155612af6ac7'
def it(i): return B + IT[str(i)]

EXTRA = '''.v-e #chassi{background:#0d1113 url(%s)}
.v-e #chassi::before{opacity:1;-webkit-mask:none;mask:none;background-image:radial-gradient(ellipse 55%% 50%% at 50%% 28%%,rgba(150,175,190,.10),transparent 72%%),radial-gradient(ellipse 28%% 65%% at 0%% 18%%,rgba(150,175,190,.08),transparent 70%%),radial-gradient(ellipse 28%% 65%% at 100%% 18%%,rgba(150,175,190,.08),transparent 70%%),linear-gradient(rgba(255,255,255,.025),transparent 35%%)}
.v-e .pn{background:#192227 url(%s)}
.sb{position:absolute;z-index:5}
.sb .bar{position:relative;height:14px;flex:1;background:#07090b;box-shadow:inset 0 1px 2px #000,0 0 0 1px #000,0 0 0 2px rgba(75,90,99,.7)}
.sb .bar>i{position:absolute;left:0;top:0;bottom:0;box-shadow:inset 0 1px 0 rgba(255,255,255,.35)}
.sb .bar.hp>i{background:linear-gradient(#ff6a55,#d1271b 40%%,#8f1410)}
.sb .bar.mp>i{background:linear-gradient(#8fa6ff,#3954e6 40%%,#1b2a8f)}
.sb .bar>b{position:absolute;inset:0;z-index:1;display:flex;align-items:center;justify-content:center;font:bold 10px Verdana;color:#fff;text-shadow:1px 0 #000,-1px 0 #000,0 1px #000,0 -1px #000}
.sb.cla{display:grid;grid-template-columns:1fr 1fr;column-gap:8px;row-gap:3px}
.sb.cla .bar{height:16px}
.sb.cla .bar>b{font-size:11px}
.sb.cla .xp{grid-column:1 / span 2;height:6px}
.sb .bar>s{position:absolute;left:0;bottom:0;height:33%%;background:linear-gradient(#c58cf2,#a33ee0 50%%,#6a2398);box-shadow:0 -1px 0 rgba(0,0,0,.6)}
.sb.emb{display:flex;gap:10px;align-items:center;padding:5px 10px;background:rgba(4,6,8,.6);box-shadow:0 0 0 1px rgba(0,0,0,.6),0 4px 10px rgba(0,0,0,.5)}
.sb.emb{display:grid;grid-template-columns:auto 1fr 1fr;column-gap:10px;row-gap:3px;align-items:center}
.sb.emb .lv{grid-row:1 / span 3}
.sb.emb .bar{height:16px}
.sb.emb .bar>b{font-size:11px}
.sb.emb .bar.hp>i{background:linear-gradient(#6ee66e,#22b522 45%%,#117a11)}
.sb.emb .sh{grid-column:3;height:4px}
.sb.emb .xp{grid-column:2 / span 2;height:6px}
.sb .bar.xp>i{background:linear-gradient(#f6e27a,#d8b524 50%%,#8f760c);box-shadow:inset 0 1px 0 rgba(255,255,255,.4)}
.sb .mpcol{flex:1;display:flex;flex-direction:column;gap:2px}
.sb .mpcol .bar{flex:none}
.sb .bar.sh{height:4px}
.sb .bar.sh>i{background:linear-gradient(#c58cf2,#a33ee0 50%%,#6a2398);box-shadow:none}
.arcos{position:absolute;z-index:4;pointer-events:none}
.sb .lv{font:12px Cinzel;color:#E2C383;text-shadow:0 1px 0 #000;white-space:nowrap}
.sb .lv small{font:8px Verdana;color:#A9B4BC;margin-right:3px}
.sb.base{display:flex;gap:8px;align-items:center;padding:6px 10px 6px 6px;background:rgba(4,6,8,.62);box-shadow:0 0 0 1px rgba(0,0,0,.6),0 4px 10px rgba(0,0,0,.5)}
.sb.base .col2{flex:1;display:flex;flex-direction:column;gap:5px}
.sb.base .bar{flex:none}
.sb.base .bar.hp{height:16px}
.sb.base .bar.mp{height:11px}
.sb.base .bar.mp>b{font-size:9px}
.sb .med{width:34px;height:34px;border-radius:50%%;flex:none;display:flex;align-items:center;justify-content:center;font:12px Cinzel;color:#E2C383;background:radial-gradient(circle at 50%% 38%%,#2A333F,#10151C 70%%);box-shadow:0 0 0 1px #000,0 0 0 2px #4b5a63,0 0 0 3px #000}
.eqhm{display:flex;flex-direction:column;gap:4px;margin:1px 0 7px}
.eqhm>div{display:flex;align-items:center;height:11px}
.eqhm .ic{width:12px;height:11px;flex:none;background-repeat:no-repeat}
.eqhm .ic.h{background-image:url(/_blob/ee95e7ec347304d7d249af6d334c9d6b)}.eqhm .ic.m{background-image:url(/_blob/716d9acc931d1c3429bd58910fb9c554)}
.eqhm .tr{flex:1;height:11px;margin:0 8px 0 4px;position:relative;box-sizing:border-box;border-style:solid;border-width:0 6px;border-image:url(/_blob/1bf8d0f900573cd7ed0ddcc1ee57d07a) 0 6 fill / 0 6px repeat}
.eqhm .fl{position:absolute;left:-6px;top:0;height:11px;box-sizing:border-box;border-style:solid;border-width:0 7px 0 5px}
.eqhm .fl.h{border-image:url(/_blob/d58d200a252d92f87bbed6b7210dfd5f) 0 7 0 5 fill / 0 7px 0 5px repeat}.eqhm .fl.m{border-image:url(/_blob/4689316b1c0a617dd7fa58abc5abb4f7) 0 7 0 5 fill / 0 7px 0 5px repeat}
.eqhm span{width:38px;flex:none;color:#c0c0c0}
.col,.mvw,.vbar,.hrow,.lock{position:absolute}
.col{width:176px}
.pn>.h{white-space:nowrap;letter-spacing:0;gap:5px}
.cap{margin-left:6px}
.mini-box{width:44px}
.vbar{display:flex;flex-direction:column;gap:3px;padding:3px;background:rgba(0,0,0,.4);box-shadow:inset 0 1px 2px #000,0 1px 0 rgba(255,255,255,.05)}
.hrow{display:flex;gap:3px;padding:3px;justify-content:center;background:rgba(0,0,0,.4);box-shadow:inset 0 1px 2px #000,0 1px 0 rgba(255,255,255,.05)}
.lock{height:14px;background:rgba(0,0,0,.4);display:flex;align-items:center;justify-content:center}
.lock i{width:7px;height:6px;border:1px solid #6b7780;border-radius:1px;position:relative;margin-top:3px}
.lock i::before{content:"";position:absolute;left:0;top:-5px;width:3px;height:4px;border:1px solid #6b7780;border-bottom:0;border-radius:3px 3px 0 0}
.mvw .mini{height:208px}
.console .msgs{padding:4px 10px}
.status{top:4px;height:30px}
.status .barra{height:18px}
.status .medalhao{width:40px;height:40px;font-size:12px;line-height:12px;margin-top:6px}
.status .medalhao small{font-size:7px}
.vbar{padding:2px}
.hrow{justify-content:flex-start;padding:2px}
.cds{position:absolute;display:flex;flex-direction:column;gap:2px;padding:3px;background:rgba(0,0,0,.35);box-shadow:0 0 0 1px rgba(0,0,0,.5)}
.colbt{position:absolute;display:flex;flex-direction:column;gap:2px}
.colbt i{display:block;width:12px;height:16px;background:linear-gradient(#2a353c,#182025);box-shadow:inset 0 0 0 1px #000,inset 0 1px 0 rgba(255,255,255,.08);position:relative}
.colbt i::after{content:"";position:absolute;left:3px;top:4px;border:4px solid transparent;border-left:5px solid #aeb8be;border-right:0}
.colbt i.l::after{left:3px;border-left:0;border-right:5px solid #aeb8be;border-left-width:0}
.colbt i.off{opacity:.35}
.cds i{display:block;width:20px;height:20px;background-image:url(%s);box-shadow:0 0 0 1px #000;position:relative}
.cds i.cd::after{content:"";position:absolute;inset:0;background:rgba(0,0,0,.6);clip-path:polygon(50%% 50%%,50%% 0,100%% 0,100%% 100%%,0 100%%,0 60%%)}
.mapa .mundo{background-size:cover}
.mapa.cinza .ouro{background:#000;filter:drop-shadow(0 8px 18px rgba(0,0,0,.75));clip-path:none}
.mapa.cinza .vao,.mapa.cinza .lc{display:none}
.mapa.cinza .fil{inset:1px;background:#4b5a63;clip-path:none}
.mapa.cinza .mundo{inset:2px;clip-path:none}
.medalhao.cinza{box-shadow:0 0 0 1px #000,0 0 0 2px #4b5a63,0 0 0 3px #000,0 4px 10px #000}
.barra.cinza .aro{background:#4b5a63}
''' % (B + CHASSI_E, B + PEDRA_E, B + 'd64a003c67b11dfb181213bfe791f62f')
CSS = CSS + '\n' + EXTRA

def slot(i=0, n=None, k=None, sil=None):
    s = '<div class="slot">'
    if i: s += '<img src="%s" alt="">' % it(i)
    if sil: s += '<img class="sil" src="%s" alt="">' % sil
    if k: s += '<span class="k">%s</span>' % k
    if n: s += '<b>%s</b>' % n
    return s + '</div>'
def hdr(t, ic=None, foco=False):
    icon = '<img class="ic" src="%s" alt="" style="width:14px;height:14px">' % it(ic) if ic else '<span class="los"></span>'
    return '<div class="pn%s"><div class="h">%s%s<span class="bt"><i class="m"></i><i class="x"></i></span></div><div class="b">' % (' foco' if foco else '', icon, t)
def rows(pares): return ''.join('<div class="row"><span>%s</span><span%s>%s</span></div>' % (a, ' style="color:%s"' % c if c else '', b) for a, b, c in pares)
def grid(items): return '<div class="grid" style="grid-template-columns:repeat(4,34px);gap:4px">%s</div>' % ''.join(slot(*x) for x in items)
END = '</div></div>'

P = {}
P['skills'] = hdr('Skills', foco=True) + rows([('Level','220',None)]) + '<div class="prog"><i style="width:62%"></i></div>' + rows([('Experience','174,823,762',None),('XP Gain Rate','5100%','#6CCB72')]) + '<div class="sep"></div>' + rows([('Hit Points','1,230',None),('Mana','1,521',None),('Soul Points','200',None),('Capacity','1,413',None),('Speed','329',None),('Food','00:00:00',None),('Stamina','42:00',None)]) + '<div class="prog au"><i style="width:100%"></i></div>' + '<div class="sep"></div>' + ''.join(rows([(a,b,None)]) + '<div class="prog%s"><i style="width:%d%%"></i></div>' % (c, w) for a,b,c,w in [('Magic Level','83',' ac',40),('Fist Fighting','10','',8),('Club Fighting','10','',3),('Sword Fighting','10','',12),('Axe Fighting','10','',5),('Distance Fighting','10','',2),('Shielding','29','',55),('Fishing','10','',0)]) + END
P['hunting'] = hdr('Hunting Analyser') + rows([('Session','00:42h',None),('XP Gain','1,726k',None),('XP / h','2,465k',None)]) + '<div class="sep"></div>' + rows([('Loot','184,300','#E2C383'),('Supplies','-62,110','#d9604c'),('Balance','+122,190','#6CCB72')]) + END
P['loot'] = hdr('Loot Analyser') + grid([(3035,'100'),(3043,'4'),(3366,),(3387,),(3031,'84'),(3725,'6'),(0,),(0,)]) + '<div class="row" style="margin-top:6px"><span>Per Hour</span><span style="color:#E2C383">263k</span></div>' + END
P['supply'] = hdr('Supply Analyser') + grid([(238,'412'),(7643,'38'),(3155,'205'),(3161,'40')]) + '<div class="row" style="margin-top:6px"><span>Per Hour</span><span style="color:#d9604c">88k</span></div>' + END
P['xp'] = hdr('XP Analyser') + rows([('Raw XP Gain','172,698,849',None),('XP Gain','172,698,849',None),('XP / h','56,519,623',None),('Next Level','1 minute','#E2C383')]) + END
def blist(t, lst):
    h = hdr(t)
    for n,p,c,s,o in lst:
        h += '<div class="bl%s"><span class="slot" style="width:22px;height:22px;flex:none"><img src="%s" alt="" style="width:20px;height:20px;left:1px;top:1px;object-fit:cover;object-position:100%% 100%%"></span><div class="n">%s<div class="hp"><i style="width:%d%%;background:%s"></i></div></div></div>' % (' sel' if s else '', it(o), n, p, c)
    return h + END
P['battle'] = blist('Battle List', [('Dragon Lord',82,'#00BC00',1,'o39'),('Dragon',46,'#A1A100',0,'o34'),('Dragon',100,'#00BC00',0,'o34'),('Benjamin',100,'#00BC00',0,'o128')])
P['party'] = blist('Party', [('Menino Ney',91,'#00BC00',0,'o128'),('Iolanda',38,'#A1A100',0,'o128'),('Rabe',100,'#00BC00',0,'o128')])
P['obp'] = hdr('Orange Backpack', 9602, foco=True) + grid([(2854,),(9602,),(3155,'100'),(3155,'100'),(3161,'95'),(7643,'100'),(238,'100'),(238,'97'),(3043,'12'),(3035,'64'),(0,),(0,)]) + END
P['bp'] = hdr('Backpack', 2854) + grid([(3288,),(3725,'27'),(0,),(0,)]) + END
P['bestiary'] = hdr('Bestiary Tracker') + rows([('Dragon','1,284 / 2,000',None)]) + '<div class="prog au"><i style="width:64%"></i></div>' + rows([('Dragon Lord','211 / 2,500',None)]) + '<div class="prog au"><i style="width:8%"></i></div>' + END
inv = ''.join('<div></div>' if x is None else slot(sil=B+HIP) if x == 'hip' else slot(x) for x in [3081,3387,9602,3288,3366,3414,3098,3364,'hip',None,3079,None])
modos = ''.join('<i class="%s"></i>' % c for c in ['m-of on','m-ch','m-ba','m-sa on','m-de','m-mo'])
EQHM = '<div class="eqhm"><div><i class="ic h"></i><div class="tr"><div class="fl h" style="width:calc(96% + 12px)"></div></div><span>1230</span></div><div><i class="ic m"></i><div class="tr"><div class="fl m" style="width:calc(22% + 12px)"></div></div><span>1521</span></div></div>'
P['equip'] = hdr('Equipment') + EQHM + '<div style="display:flex"><div class="inv">%s</div><div class="cap"><div class="mini-box poco">Soul<b>200</b></div><div class="mini-box poco">Cap<b>1413</b></div><div class="modos">%s</div></div></div>' % (inv, modos) + END
P['vip'] = hdr('VIP') .replace('<div class="b">', '<div class="b vip">') + ''.join('<div class="%s">%s</div>' % (c, n) for n, c in [('Menino Ney','on'),('Iolanda','on'),('Teniogo','off'),('Rabe','on'),('Kotoko','off'),('Cutter Slade','off')]) + END
MAPVIEW = hdr('Map View') + '<div class="mini"><div class="rosa">N</div></div><div class="coord"><span>Thais</span><span>32369, 32241, 7</span></div>' + END

ACOES = [(3155,'312'),(3161,'87'),(7643,'95'),(238,'240'),(239,'40'),(3098,None),(3081,'5'),(3003,None),(3457,None)]
TECLAS = ['1','2','3','4','5','6','7','8','9','0','F1','F2','F3','F4','F5','F6','F7','F8','F9','F10','Q','E','R','T','G','Z','X','C','V','B']

CONSOLE = '''<div class="tabs"><div class="tab on"><span class="los"></span>Local Chat</div><div class="tab">Server Log</div><div class="tab novo">NPCs</div><div class="tab">Guild</div><div class="tab">Party</div></div>
<div class="duo"><div class="msgs poco">
<p class="w">12:30 Your last visit in Eldast: 07. Dec 2026 22:14:51.</p>
<p class="g">12:31 Loot of a dragon: 112 gold coins, a dragon ham, 3 burst arrows, a strong health potion.</p>
<p class="w">12:33 You advanced from Level 219 to Level 220.</p>
<p class="lb">12:34 Menino Ney: bora hunt amanhã cedo?</p>
<p class="o">12:35 Benjamin [140]: Hello, Hawke! Welcome to the post office!</p>
<p class="y">12:36 Benjamin: Hey, send a letter to your friend now and then. Keep in touch, you know.</p>
<p class="y">12:36 Hawke [220]: hi</p>
</div>%s</div>
<div class="entrada"><div class="modo">Say</div><div class="campo poco">Digite sua mensagem…</div></div>'''
LADO = '''<div class="lado"><div class="tabs"><div class="tab on"><span class="los"></span>Loot</div><div class="tab">Server Log</div></div><div class="msgs poco">
<p class="g">12:31 a dragon: 112 gold coins, a dragon ham</p>
<p class="g">12:32 a dragon: 98 gold coins, 2 burst arrows</p>
<p class="g"><span style="color:#E2C383">12:33 a dragon lord: a royal helmet</span></p>
<p class="g">12:34 a dragon: 104 gold coins</p>
<p class="w">12:35 You lose 212 hitpoints due to an attack by a dragon.</p>
</div></div>'''


import math
def arcos_svg(x, y, w, h):
    """Arcos de vida / mana / manashield com a geometria de game_healthcircle + arc.frag."""
    tile = h / 11.0
    k = max(w / 1262.0, h / 662.0)
    pcx = x + w / 2 + (612 - 631) * k
    pcy = y + h / 2 + (334 - 331) * k
    H = 3.8 * tile
    AW = 0.30 * H
    dist = 1.65 * tile
    gap = 0.075 * H
    def geo(thick):
        tEnd = thick * 0.85
        hc = 0.5 - tEnd; xMid = thick * 0.5; xEnd = 0.30 - tEnd; sag = xEnd - xMid
        rad = (hc * hc + sag * sag) / (2 * sag)
        return xMid + rad, rad, math.asin(hc / rad)
    def pts(bx, by, thick, mirror, t0, t1, drad=0.0):
        cxu, rad, ha = geo(0.058)
        rad -= drad
        out = []
        for i in range(41):
            t = (t0 + (t1 - t0) * i / 40) * ha
            ux = cxu - rad * math.cos(t); uy = 0.5 + rad * math.sin(t)
            if mirror: ux = 0.30 - ux
            out.append('%.1f,%.1f' % (bx + ux * H, by + uy * H))
        return 'M' + ' L'.join(out)
    def arco(bx, by, thick, mirror, frac, cor, drad=0.0):
        sw = thick * H
        full = pts(bx, by, thick, mirror, -1, 1, drad)
        cheio = pts(bx, by, thick, mirror, 1 - 2 * frac, 1, drad)
        return ('<path d="%s" stroke="#000" stroke-opacity=".88" stroke-width="%.1f" fill="none"/>' % (full, sw + 3.2) +
                '<path d="%s" stroke="#000" stroke-opacity=".35" stroke-width="%.1f" fill="none"/>' % (full, sw) +
                '<path d="%s" stroke="%s" stroke-opacity=".88" stroke-width="%.1f" fill="none"/>' % (cheio, cor, sw))
    ox, oy = x, y
    by = pcy - H / 2
    lx = pcx - dist - AW
    rx = pcx + dist
    body = (arco(lx - ox, by - oy, 0.058, False, 0.96, 'rgb(33,191,33)') +
            arco(rx - ox, by - oy, 0.058, True, 0.22, 'rgb(26,36,245)') +
            arco(rx - ox, by - oy, 0.030, True, 0.68, 'rgb(163,61,224)', 0.058 / 2 + 0.030 / 2 + 0.028))
    return '<svg class="arcos" aria-hidden="true" style="left:%dpx;top:%dpx" width="%d" height="%d" viewBox="0 0 %d %d">%s</svg>' % (x, y, w, h, w, h, body)

W, H = 2560, 1080
CW, CG, M = 176, 6, 8          # coluna, espaço entre colunas, margem
BW, BG = 38, 3                 # barra lateral (slot 34 + 3+3), espaço
RH = 38                        # fileira de baixo
CONS_H = 110
CD_H = 0

def layout(cfg):
    global W
    W = cfg.get('w', 2560)
    L, R = cfg['left'], cfg['right']   # listas de colunas (cada uma: lista de painéis); R[0] é a mais interna
    bl, br, bb = cfg['bars_left'], cfg['bars_right'], cfg['bars_bottom']
    out = []
    wl = len(L) * CW + max(len(L) - 1, 0) * CG
    wr = len(R) * CW + max(len(R) - 1, 0) * CG
    x0 = M + wl + (M + 12 if L else 12)                 # início das barras da esquerda
    mx0 = x0 + (bl * BW + (bl - 1) * BG + M if bl else 0)
    xr1 = W - M - wr - (M + 12 if R else 12)            # fim das barras da direita
    mx1 = xr1 - (br * BW + (br - 1) * BG + M if br else 0)
    st = cfg.get('status', 'placa')
    top = {'placa': 40, 'classica': 36, 'embutida': 8, 'base': 8, 'arcos': 8}[st]
    CH = cfg.get('chat', CONS_H)
    cons_top = H - M - CH
    rows_h = bb * RH + max(bb - 1, 0) * 3
    map_bot = cons_top - 6 - (rows_h + 6 if bb else 0)
    lock = 18
    # mapa
    out.append('<div class="mapa %s" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"><div class="ouro"></div><div class="vao"></div><div class="fil"></div><div class="mundo"></div></div>' % ('{{moldura}}', mx0, top, mx1 - mx0, map_bot - top))
    cx = (mx0 + mx1) // 2
    HP = '<div class="bar hp"><i style="width:96%"></i><b>1230 / 1281</b></div>'
    MP = '<div class="bar mp"><i style="width:22%"></i><b>1521 / 6750</b></div>'
    mw = mx1 - mx0
    if st == 'placa':
        out.append('<div class="status" style="left:%dpx;width:%dpx"><div class="barra vida {{moldura}}"><div class="aro"></div><div class="po"></div><div class="fi"></div><div class="tx">1230 / 1281</div></div><div class="medalhao {{moldura}}">220<small>LEVEL</small></div><div class="barra mana dir {{moldura}}"><div class="aro"></div><div class="po"></div><div class="fi"></div><div class="tx">1521 / 6750</div></div></div>' % (cx, min(900, mw - 40)))
    elif st == 'classica':
        MPS = '<div class="bar mp"><i style="width:22%"></i><s style="width:68%"></s><b>1521 / 6750</b></div>'
        XPB = '<div class="bar xp"><i style="width:62%"></i></div>'
        out.append('<div class="sb cla" style="left:%dpx;top:6px;width:%dpx">%s%s%s</div>' % (mx0 + 2, mw - 4, HP, MPS, XPB))
    elif st == 'embutida':
        w = min(900, int(mw * 0.6))
        SH = '<div class="bar sh"><i style="width:68%"></i></div>'
        XP = '<div class="bar xp"><i style="width:62%"></i></div>'
        out.append('<div class="sb emb" style="left:%dpx;top:%dpx;width:%dpx"><span class="lv"><small>LV</small>220</span>%s%s%s%s</div>' % (cx - w // 2, top + 10, w, HP, MP, SH, XP))
    elif st == 'arcos':
        pass
    elif st == 'base':
        w = 460
        out.append('<div class="sb base" style="left:%dpx;top:%dpx;width:%dpx"><div class="med">220</div><div class="col2">%s%s</div></div>' % (cx - w // 2, map_bot - 2 - 14 - 46, w, HP, MP))
    if st == 'arcos' or cfg.get('arcos'):
        out.append(arcos_svg(mx0, top, mx1 - mx0, map_bot - top))
    # barras laterais
    bh = map_bot - top - lock
    n = (bh - 4 + 3) // 37
    ti = 0
    def vbar(x, k):
        nonlocal ti
        s = ''.join(slot(*ACOES[(j + k * 3) % len(ACOES)], k=TECLAS[(ti + j) % len(TECLAS)]) if j < 5 - k else slot() for j in range(n))
        ti += n
        return '<div class="vbar" style="left:%dpx;top:%dpx;height:%dpx">%s</div>' % (x, top, bh, s)
    for k in range(bl):
        x = x0 + k * (BW + BG); out.append(vbar(x, k))
    if bl: out.append('<div class="lock" style="left:%dpx;top:%dpx;width:%dpx"><i></i></div>' % (x0, map_bot - 14, bl * BW + (bl - 1) * BG))
    for k in range(br):
        x = mx1 + M + k * (BW + BG); out.append(vbar(x, k + 1))
    if br: out.append('<div class="lock" style="left:%dpx;top:%dpx;width:%dpx"><i></i></div>' % (mx1 + M, map_bot - 14, br * BW + (br - 1) * BG))
    # fileiras de baixo
    nw = (mx1 - mx0 - 4 + 3) // 37
    for k in range(bb):
        y = map_bot + 6 + k * (RH + 3)
        s = ''.join(slot(*ACOES[(j + k * 2) % len(ACOES)], k=TECLAS[j % len(TECLAS)]) if j < [9, 4, 6][k] else slot() for j in range(nw))
        out.append('<div class="hrow" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx">%s</div>' % (mx0, y, mx1 - mx0, RH, s))
    # console: das barras da esquerda até as da direita
    c0 = x0 if bl else mx0
    c1 = (xr1 if br else mx1)
    lado = LADO if c1 - c0 > 1300 else ''
    ncd = 9
    out.append('<div class="cds" style="left:%dpx;top:%dpx">%s</div>' % (mx1 - 2 - 6 - 26, map_bot - 2 - 6 - (ncd * 22 + 4), ''.join('<i class="%s" style="background-position:-%dpx 0"></i>' % ('cd' if i in (0, 3) else '', i * 20) for i in range(ncd))))
    # botões de abrir/fechar coluna (máx. 2 por lado), na borda interna das colunas
    def colbt(x, lado, n):
        a, f = ('', 'l') if lado == 'e' else ('l', '')
        return '<div class="colbt" style="left:%dpx;top:%dpx"><i class="%s%s"></i><i class="%s%s"></i></div>' % (x, M, a, ' off' if n >= 2 else '', f, ' off' if n == 0 else '')
    out.append(colbt(M + wl + (2 if L else -6), 'e', len(L)))
    out.append(colbt(xr1 + (M - 2 if R else 4), 'd', len(R)))
    out.append('<div class="console" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx">%s</div>' % (c0, cons_top, c1 - c0, CH, (CONSOLE % lado).replace('<div class="msgs poco">', '<div class="msgs poco" style="height:%dpx">' % (CH - 52))))
    # colunas da esquerda (L[0] é a mais externa)
    for i, col in enumerate(L):
        out.append('<div class="col" style="left:%dpx;top:%dpx">%s</div>' % (M + i * (CW + CG), M, ''.join(P[p] for p in col)))
    # direita: R[0] mais interna; Map View ocupa as duas mais externas
    xs = [xr1 + M + 12 + i * (CW + CG) for i in range(len(R))]
    mv_top = M
    if cfg.get('mapview', True) and len(R) >= 2:
        a, b = xs[-2], xs[-1] + CW
        out.append('<div class="mvw" style="left:%dpx;top:%dpx;width:%dpx">%s</div>' % (a, M, b - a, MAPVIEW))
        mv_h = 21 + 5 + 208 + 5 + 14 + 7 + 2 + 6
    for i, col in enumerate(R):
        t = M + (mv_h if (len(R) >= 2 and i >= len(R) - 2) else 0)
        out.append('<div class="col" style="left:%dpx;top:%dpx">%s</div>' % (xs[i], t, ''.join(P[p] for p in col)))
    return '\n'.join(out)

CFG = {
 'Atual_T169.dc.html': dict(w=1920, status='classica', nome='16:9 · típica', left=[['skills', 'hunting']], right=[['battle', 'obp', 'bp'], ['equip', 'vip', 'xp']], bars_left=1, bars_right=1, bars_bottom=2, chat=150),
 'Atual_C169.dc.html': dict(w=1920, status='classica', nome='16:9 · cheia', left=[['skills'], ['hunting', 'loot', 'supply']], right=[['battle', 'obp', 'bp'], ['equip', 'vip', 'party']], bars_left=2, bars_right=2, bars_bottom=3, chat=110),
 'Atual_E169.dc.html': dict(w=1920, status='classica', nome='16:9 · sem nada à esquerda', left=[], right=[['battle', 'obp', 'bp'], ['equip', 'vip', 'xp']], bars_left=2, bars_right=3, bars_bottom=3, chat=96),
 'Atual_Arcos.dc.html': dict(w=1920, status='classica', arcos=True, nome='16:9 · típica com os arcos ligados', left=[['skills', 'hunting']], right=[['battle', 'obp', 'bp'], ['equip', 'vip', 'xp']], bars_left=1, bars_right=1, bars_bottom=2, chat=150),
 'Atual_219.dc.html': dict(status='classica', nome='21:9 · típica', left=[['skills'], ['hunting', 'loot', 'supply']], right=[['battle', 'obp', 'bp'], ['equip', 'vip', 'xp']], bars_left=2, bars_right=3, bars_bottom=3, chat=120),
 'T169.dc.html': dict(w=1920, nome='16:9 · típica: 1 + 2 colunas · barras 1/1 · 2 fileiras', left=[['skills', 'hunting']], right=[['battle', 'obp', 'bp'], ['equip', 'vip', 'xp']], bars_left=1, bars_right=1, bars_bottom=2, chat=150),
 'VM_arcos.dc.html': dict(w=1920, status='arcos', nome='Vida e mana · arcos em volta do personagem', left=[['skills', 'hunting']], right=[['battle', 'obp', 'bp'], ['equip', 'vip', 'xp']], bars_left=1, bars_right=1, bars_bottom=2, chat=150),
 'VM_classica.dc.html': dict(w=1920, status='classica', nome='Vida e mana · clássica refinada', left=[['skills', 'hunting']], right=[['battle', 'obp', 'bp'], ['equip', 'vip', 'xp']], bars_left=1, bars_right=1, bars_bottom=2, chat=150),
 'VM_embutida.dc.html': dict(w=1920, status='embutida', nome='Vida e mana · embutida no topo do mapa', left=[['skills', 'hunting']], right=[['battle', 'obp', 'bp'], ['equip', 'vip', 'xp']], bars_left=1, bars_right=1, bars_bottom=2, chat=150),
 'VM_base.dc.html': dict(w=1920, status='base', nome='Vida e mana · na base do mapa', left=[['skills', 'hunting']], right=[['battle', 'obp', 'bp'], ['equip', 'vip', 'xp']], bars_left=1, bars_right=1, bars_bottom=2, chat=150),
 'C169.dc.html': dict(w=1920, nome='16:9 · cheia: 2 + 2 colunas · barras 2/2 · 3 fileiras', left=[['skills'], ['hunting', 'loot', 'supply']], right=[['battle', 'obp', 'bp'], ['equip', 'vip', 'party']], bars_left=2, bars_right=2, bars_bottom=3),
 'E169.dc.html': dict(w=1920, nome='16:9 · sem nada à esquerda: barras 2/3 · 3 fileiras', left=[], right=[['battle', 'obp', 'bp'], ['equip', 'vip', 'xp']], bars_left=2, bars_right=3, bars_bottom=3, chat=96),
 'Tipica.dc.html': dict(nome='21:9 · típica: 2 + 2 colunas · barras 2/3 · 3 fileiras', left=[['skills'], ['hunting', 'loot', 'supply']], right=[['battle', 'obp', 'bp'], ['equip', 'vip', 'xp']], bars_left=2, bars_right=3, bars_bottom=3, chat=120),
 'Cheia.dc.html': dict(nome='21:9 · cheia: 2 + 2 colunas · barras 3/3 · 3 fileiras', left=[['skills'], ['hunting', 'loot', 'supply', 'party']], right=[['battle', 'obp', 'bp'], ['equip', 'vip', 'bestiary']], bars_left=3, bars_right=3, bars_bottom=3, chat=110),
 'Minima.dc.html': dict(nome='21:9 · enxuta: 1 + 2 colunas · 1 fileira', left=[['skills']], right=[['battle', 'obp', 'bp'], ['equip', 'vip']], bars_left=0, bars_right=0, bars_bottom=1, chat=170),
}

def doc(cfg):
    body = layout(cfg)
    props = {"$preview": {"width": W, "height": H}, "moldura": {"editor": "enum", "options": ["Fio cinza", "Dourada"], "default": "Fio cinza", "section": "Mapa"}}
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
<div class="hud v-b v-e" style="position: relative; width: %dpx; height: 1080px">
<div id="chassi"></div>
%s
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='%s'>
class Component extends DCLogic {
renderVals() {
return { moldura: (this.props.moldura ?? 'Fio cinza') === 'Dourada' ? '' : 'cinza' };
}
}
</script>
</body>
</html>
''' % (cfg['nome'], CSS, W, body, json.dumps(props, ensure_ascii=False))

for f, cfg in CFG.items():
    d = doc(cfg)
    open(os.path.join(S, 'canvas/project', f), 'w', encoding='utf-8').write(d)
    # prévia local: blobs -> arquivos locais, holes resolvidos
    print(f, len(d))
