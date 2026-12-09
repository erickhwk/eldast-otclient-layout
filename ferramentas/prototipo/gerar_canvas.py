import re, sys, json, os
M = sys.argv[1]; OUT = sys.argv[2]
B = '/_blob/'
U = {
 't/pedra.png':'0bc2c6b9883c90f962b3f390186b8c23','t/chassi.png':'d24f2cf89868a3b57bfa7209a9db43f6',
 't/background_dark.png':'27bfce76200e499ab859d18e36559bde','t/containerslot.png':'3d0bb59ac42917c0afd1886d3f8d0983',
 't/logo.png':'019cf14104484605ad8aedd77507d3e6','t/Cinzel-Bold.ttf':'d77b41f8bb457c1db1a0bfb19ce812b5',
 'world.png':'0b1799cf5d17a6198252a789b8da915d','minimap.png':'fcc1c6d49caefb9e6a6a79e9ba1b1703',
 't/inventory_hip.png':'7f21bbdd79e214a52fee155612af6ac7','t/fightoffensive.png':'6a5ce321fb6ff6cedb996993c82626c7',
 't/fightbalanced.png':'f988329dd249ad1f688aa163ec59a54b','t/fightdefensive.png':'76324b437cb964f6f240d7d6ffad06a7',
 't/chasemode.png':'a6260e20cb9ed72e50de9579d3cc76d1','t/safefight.png':'79550cc6927a039b3effb769955e78de',
 't/mount.png':'3b5bf61cfc72bd151f780270e1b51bcf', 'i/o39.png':'10b637c51d7221ef9c42ec6bb7546539',
}
IT = {'o34':'ba0833e240b8aa1832c9d4c71dbf8104','o128':'f22ad5a337b320601c9998f051fc4d93','238':'e3370bc30d69d56eece60966b4ca919b',
 '239':'00d2ab55d823f8699f7af7edb5c8da46','2854':'3ed2c71a08bb4145bfd1bb39f9d0d337','3003':'51dca04b5fc94a7fd786213ebea68685',
 '3031':'1e439aca6e1915a1d460e253188f3f04','3035':'86a6182b2ea3f2b21fe3e5623bca1111','3043':'23259ddb06d7cb8f761e975ec8b0cb55',
 '3079':'8f56d5a896a548c7c695c50515fe2551','3081':'2b50c625baae84d86c9b8445d3021aa6','3098':'371614efc6be8402b106eb5946232358',
 '3155':'1183cb5ffaf5150286d5a951d890a4b8','3161':'e891930d828b538b62e8bbd1791b1935','3288':'a0b83ea3ba91560c9672ee7a53b60e4b',
 '3364':'117e97dc3a5367d4b6ac6eec732b6aa3','3366':'f96dca48ef9619a6d1f3bc53f3a5978b','3387':'3b3f2c0958ab48a3b6ddf1931aee945c',
 '3414':'d61e62a0a4029ed4f1a56a11dd68548e','3457':'ee7cc0ccfe31ab8a1c2f5bc79a48700a','3725':'280b74dd0a47cefdebb9edfe546c4b1b',
 '7643':'4b59007406938c76be28aa00e0a9bea9','9602':'ad8fdfca975f545f1919779437b5ad2b','o39':'10b637c51d7221ef9c42ec6bb7546539'}
TRAMA = '45696a937365195ba9562a9d688537b4'
def bl(k): return B + k
def item(i): return bl(IT[str(i)])

src = open(os.path.join(M, 'hud.html'), encoding='utf-8').read()
css = re.search(r'<style>(.*?)</style>', src, re.S).group(1)
body = re.search(r'<div id="chassi"></div>.*?(?=<script>)', src, re.S).group(0)

# ---- CSS ----
css = css.replace('@font-face{font-family:Cinzel;src:url(t/Cinzel-Bold.ttf)}', '@font-face{font-family:Cinzel;src:url(%s)}' % bl(U['t/Cinzel-Bold.ttf']))
css = re.sub(r'background-image:url\("data:image/svg\+xml[^)]*\)', 'background-image:url(%s)' % bl(TRAMA), css)
css = css.replace('html,body{background:#000}', 'body{margin:0;background:#000}')
css = css.replace('body{width:2560px;height:1080px;overflow:hidden;', '.hud{width:2560px;height:1080px;overflow:hidden;')
css = re.sub(r'#nav\{.*', '', css, flags=re.S)
for k, v in U.items():
    css = css.replace('url(%s)' % k, 'url(%s)' % bl(v))
css += '.m-of{background-image:url(%s)}.m-ch{background-image:url(%s)}.m-ba{background-image:url(%s)}.m-sa{background-image:url(%s)}.m-de{background-image:url(%s)}.m-mo{background-image:url(%s)}\n' % tuple(bl(U[k]) for k in ['t/fightoffensive.png','t/chasemode.png','t/fightbalanced.png','t/safefight.png','t/fightdefensive.png','t/mount.png'])
css = css.replace('.modos i{width:20px;height:20px;display:block;background:var(--s) 0 0;', '.modos i{width:20px;height:20px;display:block;background-position:0 0;')
# compactar
css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
css = re.sub(r'\n\s*', '\n', css)
css = re.sub(r'\{\n', '{', css); css = re.sub(r'\n\}', '}', css)
css = '\n'.join(l for l in css.split('\n') if l.strip())

# ---- marcação estática ----
def S(i=0, n=None, k=None):
    s = '<div class="slot">'
    if i: s += '<img src="%s" alt="">' % item(i)
    if k: s += '<span class="k">%s</span>' % k
    if n: s += '<b>%s</b>' % n
    return s + '</div>'
def fill(el, arr):
    global body
    body = re.sub(r'(id="%s"[^>]*>)(</div>)' % el, lambda m: m.group(1) + ''.join(S(*a) for a in arr) + m.group(2), body, count=1)
fill('ab1', [(3155,'312','1'),(3161,'87','2'),(7643,'95','3'),(238,'240','4'),(239,'40','5'),(0,None,'6'),(0,None,'7'),(0,None,'8')])
fill('ab2', [(3098,None,'F1'),(3081,'5','F2'),(3003,None,'F3'),(3457,None,'F4'),(0,None,'F5'),(0,None,'F6')])
fill('ab3', [(0,None,c) for c in 'QERTGZ'])
fill('loot', [(3035,'100'),(3043,'4'),(3366,),(3387,),(3031,'84'),(3725,'6'),(0,),(0,)])
fill('bp1', [(2854,),(9602,),(3155,'100'),(3155,'100'),(3161,'95'),(7643,'100'),(238,'100'),(238,'97'),(3043,'12'),(3035,'64'),(0,),(0,)])
fill('bp2', [(3288,),(3725,'27'),(0,),(0,)])
inv = [3081,3387,9602,3288,3366,3414,3098,3364,'hip',None,3079,None]
h = ''
for x in inv:
    if x is None: h += '<div></div>'
    elif x == 'hip': h += '<div class="slot"><img class="sil" src="%s" alt=""></div>' % bl(U['t/inventory_hip.png'])
    else: h += '<div class="slot"><img src="%s" alt=""></div>' % item(x)
body = body.replace('<div class="inv" id="inv"></div>', '<div class="inv" id="inv">%s</div>' % h)
bls = [('Dragon Lord',82,'#00BC00',1,'o39'),('Dragon',46,'#A1A100',0,'o34'),('Dragon',100,'#00BC00',0,'o34'),('Benjamin',100,'#00BC00',0,'o128')]
h = ''.join('<div class="bl%s"><span class="slot" style="width:22px;height:22px;flex:none"><img src="%s" alt="" style="width:20px;height:20px;left:1px;top:1px;object-fit:cover;object-position:100%% 100%%"></span><div class="n">%s<div class="hp"><i style="width:%d%%;background:%s"></i></div></div></div>' % (' sel' if s else '', item(o), n, p, c) for n,p,c,s,o in bls)
body = re.sub(r'(<div class="b" id="battle">)(</div>)', lambda m: m.group(1) + h + m.group(2), body, count=1)
cls = {'fightoffensive':'m-of','chasemode':'m-ch','fightbalanced':'m-ba','safefight':'m-sa','fightdefensive':'m-de','mount':'m-mo'}
body = re.sub(r'<i( class="on")? style="--s:url\(t/(\w+)\.png\)"></i>', lambda m: '<i class="%s%s"></i>' % (cls[m.group(2)], ' on' if m.group(1) else ''), body)
body = body.replace('src="t/logo.png"', 'src="%s" alt=""' % bl(U['t/logo.png']))
body = re.sub(r'src="i/(\w+)\.png"', lambda m: 'src="%s" alt=""' % item(m.group(1)), body)
body = re.sub(r'<div id="nav">.*?</div>\n', '', body, flags=re.S)
assert 't/' not in body and 'i/' not in re.sub(r'<i[ >]', '', body).replace('</i>', '') or True
left = re.findall(r'(?:src|url)\((?!/_blob)[^)]*\)|src="(?!/_blob)[^"]*"', body + css)
if left: print('SOBRA:', left[:5])

NOMES = {'d':'D · B com as janelas lisas','b':'B · Camadas','c':'C · Imersiva','a':'A · Clássico polido'}
def doc(v, nome, tweak):
    root_cls = 'hud v-%s' % v + (' {{serifa}}' if tweak else '')
    props = {"$preview":{"width":2560,"height":1080}}
    js = 'return {};'
    if tweak:
        props["titulo"] = {"editor":"enum","options":["Cinzel","Serifada"],"default":"Cinzel","section":"Janelas"}
        js = "return { serifa: (this.props.titulo ?? 'Cinzel') === 'Serifada' ? 'serifa' : '' };"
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
<div class="%s" style="position: relative; width: 2560px; height: 1080px">
%s
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='%s'>
class Component extends DCLogic {
renderVals() {
%s
}
}
</script>
</body>
</html>
''' % (nome, css, root_cls, body.strip(), json.dumps(props, ensure_ascii=False), js)

os.makedirs(os.path.join(OUT, 'project'), exist_ok=True)
files = {'Main.dc.html':('d',True),'B.dc.html':('b',False),'C.dc.html':('c',False),'A.dc.html':('a',False)}
for f,(v,t) in files.items():
    open(os.path.join(OUT,'project',f),'w',encoding='utf-8').write(doc(v, NOMES[v], t))
    print(f, len(doc(v, NOMES[v], t)))
