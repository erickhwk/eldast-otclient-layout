"""Pranchas da base das janelas: janelinha lateral (estados) e janela grande (Options)."""
import re, sys, json, os
S = sys.argv[1]
B = '/_blob/'
base = open(os.path.join(S, 'canvas/project/Atual_T169.dc.html'), encoding='utf-8').read()
CSS = re.search(r'<style>\n(.*?)\n</style>', base, re.S).group(1)
src = open(os.path.join(S, 'gerar_v2.py'), encoding='utf-8').read()
IT = eval(re.search(r'IT = (\{.*?\})\n', src, re.S).group(1))
SPR = '4f3e05d28b1a79d77ed0e4fdfddeade2'
WORLD = '0b1799cf5d17a6198252a789b8da915d'
def it(i): return B + IT[str(i)]

CSS += '''
.mb{display:block;width:14px;height:14px;background-image:url(%s);background-repeat:no-repeat;flex:none}
.bt2{margin-left:auto;display:flex;gap:1px;align-items:center}
.bt2 .mb.dim{opacity:.35}
.pn .b.sc{position:relative;overflow:hidden;padding-right:14px}
.sbar{position:absolute;right:4px;top:6px;bottom:6px;width:6px;background:rgba(0,0,0,.6);box-shadow:inset 0 1px 1px #000}
.sbar i{position:absolute;left:0;right:0;background:#8F703A;box-shadow:inset 0 1px 0 rgba(255,255,255,.2)}
.sbar.hov i{background:#C59A4E}
.rsz{position:absolute;left:0;right:0;bottom:-1px;height:6px;display:flex;justify-content:center;align-items:center;gap:3px}
.rsz i{display:block;width:3px;height:3px;background:#C59A4E;box-shadow:0 0 4px rgba(197,154,78,.8)}
.rsz.hov{background:linear-gradient(transparent,rgba(197,154,78,.18))}
.pn.drag{opacity:.92;box-shadow:inset 0 1px 0 rgba(255,255,255,.08),0 0 0 1px rgba(197,154,78,.5),0 18px 32px rgba(0,0,0,.85)}
.dropline{height:2px;margin:-2px 0 4px;background:#C59A4E;box-shadow:0 0 6px rgba(197,154,78,.9)}
.ghost{height:40px;margin-bottom:6px;border:1px dashed rgba(197,154,78,.55);background:rgba(197,154,78,.05)}
.pn.trav>.h{background:linear-gradient(rgba(143,112,58,.12),transparent)}
.cell{position:absolute;width:410px}
.cell .pnwrap{width:176px;position:relative;zoom:1.6}
.tt{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0;flex:0 1 auto}
.cap2{margin-top:12px;width:280px !important;font:11px Verdana;color:#A9B4BC;line-height:16px;width:220px}
.cap2 b{display:block;color:#E2C383;font:bold 11px Verdana;margin-bottom:2px}
.tit{position:absolute;left:40px;top:28px;font:22px Cinzel;color:#E2C383}
.sub{position:absolute;left:40px;top:62px;font:12px Verdana;color:#A9B4BC}
/* janela grande */
.fundo{position:absolute;inset:0;background:#000 url(%s) center/cover;image-rendering:pixelated}
.fundo::after{content:"";position:absolute;inset:0;background:rgba(4,6,8,.62)}
.jw{position:absolute;background:#192227 url(%s);border:1px solid #000;box-shadow:inset 0 1px 0 rgba(255,255,255,.08),0 0 0 1px rgba(75,90,99,.55),0 24px 60px rgba(0,0,0,.85)}
.jw>.jt{height:34px;position:relative;display:flex;align-items:center;justify-content:center;font:14px Cinzel;color:#C8BBA0;text-shadow:0 1px 0 #000;background:linear-gradient(rgba(255,255,255,.04),transparent)}
.jw>.jt::after{content:"";position:absolute;left:6%%;right:6%%;bottom:0;height:1px;background:linear-gradient(90deg,transparent,#8F703A 15%%,#C59A4E 50%%,#8F703A 85%%,transparent)}
.jw>.jt .mb{position:absolute;right:10px;top:10px}
.jnav{position:absolute;left:12px;top:46px;bottom:56px;width:170px;padding:4px;background:rgba(0,0,0,.35);box-shadow:inset 0 1px 2px #000}
.jnav div{height:28px;display:flex;align-items:center;gap:8px;padding:0 10px;font:11px Verdana;color:#C8BBA0}
.jnav div.on{background:linear-gradient(90deg,#4E70A3,#3E5E8F);color:#F3E9D2;box-shadow:inset 2px 0 0 #E2C383}
.jnav div.hv{background:linear-gradient(#463D34,#332D27)}
.jbody{position:absolute;left:198px;right:16px;top:46px;bottom:56px}
.sec{font:bold 11px Verdana;color:#E2C383;letter-spacing:.3px;display:flex;align-items:center;gap:8px;margin:2px 0 10px}
.sec::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,#3a474f,transparent)}
.frow{display:flex;align-items:center;gap:10px;height:26px;font:11px Verdana;color:#c0c0c0}
.ck{width:14px;height:14px;flex:none;background:#07090b;box-shadow:inset 0 1px 2px #000,0 0 0 1px #000,0 0 0 2px rgba(75,90,99,.6);position:relative}
.ck.on::after{content:"";position:absolute;left:4px;top:1px;width:4px;height:8px;border:solid #E2C383;border-width:0 2px 2px 0;transform:rotate(45deg)}
.ck.hv{box-shadow:inset 0 1px 2px #000,0 0 0 1px #000,0 0 0 2px #C59A4E}
.ck.off{opacity:.4}
.sl{position:relative;width:220px;height:6px;background:#07090b;box-shadow:inset 0 1px 2px #000,0 0 0 1px #000}
.sl i{position:absolute;left:0;top:0;bottom:0;background:linear-gradient(#a8844a,#7E5C24)}
.sl b{position:absolute;top:-5px;width:10px;height:16px;margin-left:-5px;background:linear-gradient(#3a454c,#232b30);box-shadow:0 0 0 1px #000,inset 0 1px 0 rgba(255,255,255,.12),0 0 0 2px rgba(143,112,58,.8)}
.val{width:40px;color:#E6E2D8;text-align:right}
.cb{width:220px;height:24px;display:flex;align-items:center;justify-content:space-between;padding:0 4px 0 9px;font:11px Verdana;color:#E6E2D8;background:#07090b;box-shadow:inset 0 1px 2px #000,0 0 0 1px #000,0 0 0 2px rgba(75,90,99,.6)}
.tx{width:220px;height:24px;display:flex;align-items:center;padding:0 9px;font:11px Verdana;color:#6E7880;background:#07090b;box-shadow:inset 0 1px 2px #000,0 0 0 1px #000,0 0 0 2px rgba(75,90,99,.6)}
.tx.fo{color:#E6E2D8;box-shadow:inset 0 1px 2px #000,0 0 0 1px #000,0 0 0 2px #C59A4E}
.lbl{width:190px}
.jfoot{position:absolute;left:12px;right:12px;bottom:12px;height:32px;display:flex;justify-content:flex-end;gap:8px;align-items:center}
.jfoot::before{content:"";position:absolute;left:0;right:0;top:-10px;height:1px;background:linear-gradient(90deg,transparent,#3a474f 20%%,#3a474f 80%%,transparent)}
.btn{height:26px;min-width:86px;padding:0 14px;display:flex;align-items:center;justify-content:center;font:11px Verdana;color:#C8BBA0;background:linear-gradient(#3a454c,#232b30);box-shadow:0 0 0 1px #000,inset 0 1px 0 rgba(255,255,255,.12),inset 0 -1px 0 rgba(0,0,0,.4)}
.btn.pri{color:#F0D28C;box-shadow:0 0 0 1px #000,0 0 0 2px rgba(143,112,58,.85),inset 0 1px 0 rgba(255,255,255,.12)}
.btn.hv{background:linear-gradient(#46525a,#2b353b);color:#F0D28C}
.btn.pr{background:linear-gradient(#1d2428,#2a3338);box-shadow:0 0 0 1px #000,inset 0 1px 2px rgba(0,0,0,.7);color:#C8BBA0;padding-top:2px}
.btn.ds{opacity:.4}
.tabs2{display:flex;gap:3px}
.legend{position:absolute;left:0;right:0;bottom:0;height:150px;background:rgba(8,10,12,.92);box-shadow:0 -1px 0 rgba(75,90,99,.5)}
.legend .grp{position:absolute;top:22px}
.legend .gt{font:bold 11px Verdana;color:#E2C383;margin-bottom:12px}
.legend .row2{display:flex;gap:14px;align-items:flex-start}
.legend .st{display:flex;flex-direction:column;align-items:center;gap:8px;font:10px Verdana;color:#7D8891}
''' % (B + SPR, B + WORLD, B + '0c19d6931eceb69f4c30e6ef2189ca10')

POS = dict(min=0, max=14, x=28, up=42, flt=56, tg=70, lk=84, ul=98, mn=112, nw=126)
def mb(k, row=0, dim=False):
    return '<i class="mb%s" style="background-position:-%dpx -%dpx"></i>' % (' dim' if dim else '', POS[k], row * 14)
def head(title, botoes, icon=None, foco=False, extra=''):
    ic = '<img class="ic" src="%s" alt="" style="width:14px;height:14px">' % it(icon) if icon else '<span class="los"></span>'
    return '<div class="pn%s%s"><div class="h">%s<span class="tt">%s</span><span class="bt2">%s</span></div>' % (' foco' if foco else '', extra, ic, title, ''.join(botoes))
def bl_rows(lst):
    return ''.join('<div class="bl%s"><span class="slot" style="width:22px;height:22px;flex:none"><img src="%s" alt="" style="width:20px;height:20px;left:1px;top:1px;object-fit:cover;object-position:100%% 100%%"></span><div class="n">%s<div class="hp"><i style="width:%d%%;background:%s"></i></div></div></div>' % (' sel' if s else '', it(o), n, p, c) for n, p, c, s, o in lst)
BATTLE = [('Dragon Lord', 82, '#00BC00', 1, 'o39'), ('Dragon', 46, '#A1A100', 0, 'o34'), ('Dragon', 100, '#00BC00', 0, 'o34')]
def slot(i=0, n=None):
    return '<div class="slot">%s%s</div>' % ('<img src="%s" alt="">' % it(i) if i else '', '<b>%s</b>' % n if n else '')
def grid(items): return '<div class="grid" style="grid-template-columns:repeat(4,34px);gap:4px">%s</div>' % ''.join(slot(*x) for x in items)

cells = []
def cell(x, y, painel, titulo, texto):
    cells.append('<div class="cell" style="left:%dpx;top:%dpx"><div class="pnwrap">%s</div><div class="cap2"><b>%s</b>%s</div></div>' % (x, y, painel, titulo, texto))

X = [40, 510, 980, 1450]; Y = [110, 560]
cell(X[0], Y[0], head('Battle List', [mb('min', dim=True), mb('x', dim=True)]) + '<div class="b">' + bl_rows(BATTLE) + '</div></div>',
     'Fora de foco', 'Só minimizar e fechar, apagados. Filete em ouro escuro.')
cell(X[1], Y[0], head('Battle List', [mb('flt', 1), mb('mn'), mb('ul'), mb('min'), mb('x')], foco=True) + '<div class="b">' + bl_rows(BATTLE) + '</div></div>',
     'Mouse no cabeçalho', 'Os botões extras da janela (filtro, menu, travar) aparecem; o botão sob o mouse acende. Filete com brilho no meio.')
vip = ''.join('<div class="%s">%s</div>' % (c, n) for n, c in [('Menino Ney', 'on'), ('Iolanda', 'on'), ('Rabe', 'on'), ('Teniogo', 'off'), ('Kotoko', 'off'), ('Cutter Slade', 'off'), ('Hanna', 'off'), ('Vexon', 'off'), ('Lyra', 'off'), ('Old Tom', 'off')])
cell(X[2], Y[0], head('VIP', [mb('min', dim=True), mb('x', dim=True)]) + '<div class="b vip sc" style="height:118px">' + vip + '<div class="sbar hov"><i style="top:8%;height:46%"></i></div></div></div>',
     'Com rolagem', 'Rolagem fina de 6 px dentro da borda, só quando o conteúdo passa da altura. Ouro escuro; acende no hover.')
cell(X[3], Y[0], head('Skills', [mb('max', dim=True), mb('x', dim=True)]) + '</div>',
     'Minimizada', 'Só o cabeçalho, 21 px. O menos vira mais.')
cell(X[0], Y[1], head('Skills', [mb('lk'), mb('min', dim=True), mb('x', dim=True)], extra=' trav') + '<div class="b"><div class="row"><span>Level</span><span>220</span></div><div class="prog"><i style="width:62%"></i></div><div class="row"><span>Magic Level</span><span>83</span></div><div class="prog ac"><i style="width:40%"></i></div></div></div>',
     'Travada', 'O cadeado fica sempre visível e o cabeçalho ganha um véu dourado leve. Não arrasta nem redimensiona.')
drag = ('<div class="ghost"></div>' + head('Backpack', [mb('min', dim=True), mb('x', dim=True)], icon=2854, extra=' drag') + '<div class="b">' + grid([(3288,), (3725, '27'), (0,), (0,)]) + '</div></div>'
        + '<div class="dropline"></div>' + head('VIP', [mb('min', dim=True), mb('x', dim=True)]) + '<div class="b vip"><div class="on">Menino Ney</div></div></div>')
cell(X[1], Y[1], drag, 'Arrastando', 'A janela sobe (sombra maior, borda dourada fraca) e deixa um contorno tracejado no lugar. Uma linha dourada mostra onde ela vai cair.')
cell(X[2], Y[1], head('Orange Backpack', [mb('up'), mb('nw', dim=True), mb('min', dim=True), mb('x', dim=True)], icon=9602) + '<div class="b">' + grid([(2854,), (3155, '100'), (3161, '95'), (7643, '100'), (238, '97'), (3043, '12'), (0,), (0,)]) + '</div></div>',
     'Container', 'Voltar para o container de cima fica sempre aceso; abrir em janela nova fica junto dos outros.')
cell(X[3], Y[1], head('Battle List', [mb('min', dim=True), mb('x', dim=True)]) + '<div class="b">' + bl_rows(BATTLE[:2]) + '</div><div class="rsz hov"><i></i><i></i><i></i></div></div>',
     'Redimensionar', 'A borda de baixo é a alça. No hover aparecem três pontos dourados e um brilho fraco na borda.')

MINI = ('<div class="tit">Janelinha lateral</div><div class="sub">Anatomia e estados. Botões do cabeçalho: sprite do próprio cliente (miniwindow_buttons). Largura 176 px, cabeçalho 21 px.</div>'
        + ''.join(cells))

# ---------- janela grande ----------
WX, WY, WW, WH = 520, 200, 880, 450
nav = ''.join('<div class="%s">%s%s</div>' % (c, '<span class="los"></span>' if c == 'on' else '', t) for t, c in [('General', ''), ('Controls', ''), ('Interface', 'on'), ('Graphics', 'hv'), ('Sound', ''), ('Console', ''), ('Misc', '')])
def ck(t, on=True, extra=''): return '<div class="frow"><span class="ck%s%s"></span>%s</div>' % (' on' if on else '', extra, t)
def sl(t, v):
    return '<div class="frow"><span class="lbl">%s</span><span class="sl"><i style="width:%d%%"></i><b style="left:%d%%"></b></span><span class="val">%d%%</span></div>' % (t, v, v, v)
body = ('<div class="sec">HUD</div>'
        + ck('Show health and mana arcs around the character') + ck('Show hotkeys on action bars') + ck('Show group cooldowns on the map') + ck('Show experience bar', True, ' hv') + ck('Compact window headers', False)
        + '<div style="height:12px"></div><div class="sec">Appearance</div>'
        + sl('Arc opacity', 35) + sl('Window opacity', 100)
        + '<div class="frow"><span class="lbl">Health bar color</span><span class="cb">Classic (red)%s</span></div>' % mb('flt')
        + '<div class="frow"><span class="lbl">Chat font size</span><span class="cb">11 px%s</span></div>' % mb('flt')
        + '<div class="frow"><span class="lbl">Character name</span><span class="tx fo">Hawke|</span></div>')
JAN = ('<div class="fundo"></div>'
       + '<div class="tit" style="z-index:3">Janela grande</div><div class="sub" style="z-index:3">Moldura de todas as janelas grandes (Options, Outfit, Market...). O jogo fica escurecido por trás.</div>'
       + '<div class="jw" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"><div class="jt">Options%s</div><div class="jnav">%s</div><div class="jbody">%s</div><div class="jfoot"><div class="btn">Apply</div><div class="btn">Cancel</div><div class="btn pri">Ok</div></div></div>' % (WX, WY, WW, WH, mb('x'), nav, body))
# legenda de estados
def st(lbl, html): return '<div class="st">%s<span>%s</span></div>' % (html, lbl)
leg = ('<div class="legend">'
       + '<div class="grp" style="left:40px"><div class="gt">Botão</div><div class="row2">' + st('normal', '<div class="btn">Cancel</div>') + st('hover', '<div class="btn hv">Cancel</div>') + st('pressionado', '<div class="btn pr">Cancel</div>') + st('desabilitado', '<div class="btn ds">Cancel</div>') + st('principal', '<div class="btn pri">Ok</div>') + '</div></div>'
       + '<div class="grp" style="left:640px"><div class="gt">Item de navegação / aba</div><div class="row2" style="width:420px">' + st('normal', '<div class="jnav" style="position:static;width:120px;padding:0;background:none;box-shadow:none"><div>Sound</div></div>') + st('hover', '<div class="jnav" style="position:static;width:120px;padding:0;background:none;box-shadow:none"><div class="hv">Graphics</div></div>') + st('ativo', '<div class="jnav" style="position:static;width:120px;padding:0;background:none;box-shadow:none"><div class="on"><span class="los"></span>Interface</div></div>') + '</div></div>'
       + '<div class="grp" style="left:1120px"><div class="gt">Caixa de marcar e campo</div><div class="row2">' + st('marcada', '<span class="ck on"></span>') + st('vazia', '<span class="ck"></span>') + st('hover', '<span class="ck hv"></span>') + st('desabilitada', '<span class="ck on off"></span>') + st('campo vazio', '<span class="tx" style="width:120px">Search...</span>') + st('campo em foco', '<span class="tx fo" style="width:120px">Hawke|</span>') + '</div></div>'
       + '</div>')
JAN += leg

def doc(nome, body):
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
<div class="hud v-b v-e" style="position: relative; width: 1920px; height: 1080px">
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
''' % (nome, CSS, body)

for f, n, b in [('Jan_Mini.dc.html', 'Janelinha lateral · anatomia e estados', MINI), ('Jan_Grande.dc.html', 'Janela grande · Options', JAN)]:
    open(os.path.join(S, 'canvas/project', f), 'w', encoding='utf-8').write(doc(n, b))
    print(f)
