import sys, re, os
S = sys.argv[1]; M = S + '/mock'; ARGS = sys.argv[2:]
src = open(S + '/gerar_v2.py', encoding='utf-8').read()
IT = eval(re.search(r'IT = (\{.*?\})\n', src, re.S).group(1))
m = {v: '%s/i/%s.png' % (M, k) for k, v in IT.items()}
m.update({
 'd10ce1bb805adb1e2fb234cdea842e53': M + '/t/pedra-escura.png', '559b435ae3c033aaca8d749dfe2849ea': M + '/t/chassi-escuro.png',
 '0bc2c6b9883c90f962b3f390186b8c23': M + '/t/pedra.png', 'd24f2cf89868a3b57bfa7209a9db43f6': M + '/t/chassi.png',
 '27bfce76200e499ab859d18e36559bde': M + '/t/background_dark.png', '3d0bb59ac42917c0afd1886d3f8d0983': M + '/t/containerslot.png',
 '019cf14104484605ad8aedd77507d3e6': M + '/t/logo.png', 'd77b41f8bb457c1db1a0bfb19ce812b5': M + '/t/Cinzel-Bold.ttf',
 '0b1799cf5d17a6198252a789b8da915d': M + '/world.png', 'fcc1c6d49caefb9e6a6a79e9ba1b1703': M + '/minimap.png',
 '7f21bbdd79e214a52fee155612af6ac7': M + '/t/inventory_hip.png', '6a5ce321fb6ff6cedb996993c82626c7': M + '/t/fightoffensive.png',
 'f988329dd249ad1f688aa163ec59a54b': M + '/t/fightbalanced.png', '76324b437cb964f6f240d7d6ffad06a7': M + '/t/fightdefensive.png',
 'a6260e20cb9ed72e50de9579d3cc76d1': M + '/t/chasemode.png', '79550cc6927a039b3effb769955e78de': M + '/t/safefight.png',
 '3b5bf61cfc72bd151f780270e1b51bcf': M + '/t/mount.png', '45696a937365195ba9562a9d688537b4': M + '/t/trama.svg', 'd64a003c67b11dfb181213bfe791f62f': M + '/t/spellgroup.png', '0c19d6931eceb69f4c30e6ef2189ca10': M + '/t/pedra-media.png', '8a94e65211e0aed2eb823b2334dfe45b': M + '/t/chassi-medio.png', 'ee95e7ec347304d7d249af6d334c9d6b': M + '/t/hitpoints_symbol.png', 'd58d200a252d92f87bbed6b7210dfd5f': M + '/t/hitpoints_bar_filled.png', '1bf8d0f900573cd7ed0ddcc1ee57d07a': M + '/t/hitpoints_manapoints_bar_border.png', '716d9acc931d1c3429bd58910fb9c554': M + '/t/mana_symbol.png', '4f3e05d28b1a79d77ed0e4fdfddeade2': M + '/t/miniwindow_buttons.png', '4689316b1c0a617dd7fa58abc5abb4f7': M + '/t/mana_bar_filled.png', 'ea55a9cd756c64f00d0ce4d9329a6b77': M + '/t/icons-vocations.png', '964c861ca26f25b7ce3f4e39b373be6b': M + '/t/shield_yellow_shared.png', '77713c428382e23f901c6ded6a51bbe9': M + '/t/shield_blue_shared.png', 'b193310a17eb92941b277c5d3140a70b': M + '/t/shield_yellow_not_shared.png'})
os.makedirs(S + '/prev', exist_ok=True)
for f in ARGS or ['Tipica', 'Cheia', 'Minima']:
    s = open(S + '/canvas/project/%s.dc.html' % f, encoding='utf-8').read()
    falta = set()
    def r(x):
        p = m.get(x.group(1))
        if not p: falta.add(x.group(1))
        return 'file:///' + (p or 'X')
    s = re.sub(r'/_blob/([0-9a-f]{32})', r, s)
    s = s.replace('{{moldura}}', 'cinza')
    s = re.sub(r'</?x-dc>|</?helmet>', '', s); s = re.sub(r'<script.*?</script>', '', s, flags=re.S)
    open(S + '/prev/%s.html' % f, 'w', encoding='utf-8').write(s)
    print(f, 'faltando:', falta)
