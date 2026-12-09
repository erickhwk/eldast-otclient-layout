#!/usr/bin/env python3
"""Lint de arquivos .otui do OTClient: pega os erros que o motor engole em silêncio.

O OTClient aborta o resto do estilo de um widget no primeiro valor inválido e só deixa
uma linha no otclient.log ("failed to apply style"). Este lint acha, antes de abrir o
cliente, os casos que já vimos no código-fonte (src/framework/otml, src/framework/ui).

Uso:
  python otui_lint.py arquivo.otui [outro.otui ...]
  python otui_lint.py --repo D:/Forsaken/eldast-otclient modules/game_x   # + colisão de estilos
  python otui_lint.py --repo D:/Forsaken/eldast-otclient --all            # varre o repo inteiro

Saída: ERRO (quebra ou trunca o estilo), AVISO (provável bug), INFO (vale conferir).
Sai com código 1 se houver ERRO.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

# ids de filho que viram campo Lua e escondem o método de mesmo nome (widget.hide -> filho)
# (luainterface.cpp: luaObjectGetEvent consulta o campo antes dos métodos; uiwidget.cpp:228 cria o campo)
METHOD_IDS = {
    "hide", "show", "close", "open", "destroy", "focus", "raise", "lower", "lock", "unlock",
    "minimize", "maximize", "enable", "disable", "resize", "move", "clear", "setText", "getText",
}
NUMERIC_PROPS = {
    "x", "y", "pos", "width", "height", "size", "min-width", "min-height", "max-width",
    "max-height", "min-size", "max-size", "fixed-size", "margin", "margin-top", "margin-left",
    "margin-right", "margin-bottom", "padding", "padding-top", "padding-left", "padding-right",
    "padding-bottom", "image-border", "image-border-top", "image-border-left",
    "image-border-right", "image-border-bottom", "image-clip", "image-rect", "image-size",
    "image-offset", "image-offset-x", "image-offset-y", "icon-size", "icon-offset", "icon-clip",
    "icon-rect", "text-offset", "border-width", "border-width-top", "border-width-left",
    "border-width-right", "border-width-bottom", "spacing", "cell-size", "cell-spacing",
    "num-columns", "num-lines", "opacity", "rotation", "font-size", "background-offset",
    "background-size", "background-rect", "line-height",
}
STATE_RE = re.compile(r"^\$!?[a-z]+(\s+!?[a-z]+)*\s*:\s*$")
# lista de Fw::translateState (src/framework/ui/uitranslator.cpp)
STATES = {
    "hover", "pressed", "focus", "disabled", "checked", "on", "first", "middle", "last",
    "alternate", "dragging", "hidden", "mobile", "active",
}
NODE_RE = re.compile(r"^([^:\s][^:]*?)\s*:\s?(.*)$")
STYLE_DEF_RE = re.compile(r"^([A-Za-z_][\w]*)\s*<\s*([A-Za-z_][\w]*)\s*$")


class Finding:
    def __init__(self, level, path, line, msg):
        self.level, self.path, self.line, self.msg = level, path, line, msg

    def __str__(self):
        return f"{self.level:5} {self.path}:{self.line}: {self.msg}"


def lint_file(path: Path, rel: str) -> tuple[list[Finding], list[tuple[str, int]]]:
    out: list[Finding] = []
    styles: list[tuple[str, int]] = []
    try:
        raw = path.read_bytes()
    except OSError as exc:
        return [Finding("ERRO", rel, 0, f"não consegui ler: {exc}")], styles
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        text = raw.decode("latin-1")
    lines = text.splitlines()

    # pilha de (profundidade, tag, tem_layout_box, tipo: w=widget s=estado p=bloco de propriedade)
    stack: list[tuple[int, str, bool]] = []
    multiline_depth = None
    for n, line in enumerate(lines, 1):
        if not line.strip():
            continue
        spaces = len(line) - len(line.lstrip(" "))
        if multiline_depth is not None:
            if spaces // 2 > multiline_depth:
                continue
            multiline_depth = None
        if line[spaces:spaces + 1] == "\t":
            out.append(Finding("ERRO", rel, n, "tab na indentação (o parser lança exceção)"))
            continue
        if spaces % 2:
            out.append(Finding("ERRO", rel, n, "indentação ímpar; tem de ser múltipla de 2 espaços "
                                               "(vale também para linhas de comentário)"))
            continue
        depth = spaces // 2
        s = line.strip()
        if s.startswith("//"):
            continue
        if s.startswith("#"):
            if re.match(r"^#\w+\s*<", s):
                out.append(Finding("ERRO", rel, n, "'#Estilo < Base' é lido como comentário"))
            continue
        if s.startswith("--"):
            out.append(Finding("ERRO", rel, n, "'--' não é comentário em OTUI (use '//' no início da linha)"))
            continue

        if depth == 0 and not re.match(r"^([\w.\-]+(\s*<\s*[\w.\-]+)?|&[\w.\-]+\s*:.*)\s*$", s):
            out.append(Finding("ERRO", rel, n, "linha sem indentação que não é declaração de estilo "
                                               "(quebra de linha real dentro de string? use \\n)"))
            continue

        while stack and stack[-1][0] >= depth:
            stack.pop()
        # dono da propriedade = widget mais próximo na pilha; o pai dele = o widget seguinte acima
        widgets = [e for e in stack if e[3] == "w"]
        parent_has_layout = len(widgets) >= 2 and widgets[-2][2]

        # definição de estilo na raiz
        m = STYLE_DEF_RE.match(s)
        if m and depth == 0:
            styles.append((m.group(1), n))
            stack.append((depth, m.group(1), False, "w"))
            continue

        # bloco de estado
        if s.startswith("$"):
            if not s.rstrip().endswith(":"):
                out.append(Finding("ERRO", rel, n, f"bloco de estado sem ':' ({s}) vira tentativa de criar widget"))
            else:
                for tok in re.findall(r"!?([a-z]+)", s[1:-1]):
                    if tok not in STATES:
                        out.append(Finding("AVISO", rel, n, f"estado desconhecido '{tok}'"))
            stack.append((depth, s, False, "s"))
            continue

        nm = NODE_RE.match(s)
        if not nm:
            # nó sem valor: widget filho (ex.: "Button") ou linha "Estilo < Base" aninhada
            tag = s
            stack.append((depth, tag, False, "w"))
            if re.search(r"\s//|\s--\s", s):
                out.append(Finding("ERRO", rel, n, "comentário no fim da linha não existe em OTUI"))
            continue

        tag, value = nm.group(1).strip(), nm.group(2)
        is_block = value.strip() == ""
        if value.strip() in ("|", "|-", "|+"):
            multiline_depth = depth
            continue

        # layout em bloco ou inline marca o pai
        if tag == "layout":
            box = (not is_block) and value.strip() in ("verticalBox", "horizontalBox", "grid")
            for i in range(len(stack) - 1, -1, -1):
                if stack[i][3] == "w":
                    d, t, _, k = stack[i]
                    stack[i] = (d, t, box, k)
                    break
            stack.append((depth, tag, False, "p"))
            continue
        # "layout:" em bloco: o tipo vem no filho "type:"
        if tag == "type" and stack and stack[-1][1] == "layout" and stack[-1][3] == "p":
            box = value.strip() in ("verticalBox", "horizontalBox", "grid")
            for i in range(len(stack) - 2, -1, -1):
                if stack[i][3] == "w":
                    d, t, _, k = stack[i]
                    stack[i] = (d, t, box, k)
                    break
            continue
        if is_block:
            stack.append((depth, tag, False, "p"))

        # comentário inline (ignora URLs)
        if re.search(r"(?<!:)\s//", value) or re.search(r"\s--(\s|$)", value):
            out.append(Finding("ERRO", rel, n, "comentário no fim da linha vira parte do valor e quebra o cast"))

        base = tag.lstrip("!&@")
        v = value.strip().strip("'\"")

        if tag.startswith(("!", "@", "&")):
            # expressões Lua e campos
            if tag.startswith("@") and re.match(r"^[a-z_]\w*\s*\(", v) and not v.startswith(("self", "modules.")):
                out.append(Finding("INFO", rel, n, f"{tag} chama função global '{v.split('(')[0]}': só funciona se a UI "
                                                    "for carregada durante o load do módulo; prefira modules.<mod>.<fn>()"))
            if tag.startswith("&") and v.startswith("$") and depth > 0:
                out.append(Finding("AVISO", rel, n, "&campo com $alias aninhado chega ao Lua como texto literal"))
            if tag in ("!text", "!tooltip") and re.search(r"[^\x00-\x7f]", v) and "L1(" not in v:
                out.append(Finding("AVISO", rel, n, "texto com acento sem L1(): a fonte desenha Latin-1 e o UTF-8 sai como lixo"))
            continue

        if tag in ("text", "tooltip") and re.search(r"[^\x00-\x7f]", v):
            out.append(Finding("AVISO", rel, n, "texto com acento direto no .otui: use !text: L1(tr('...')) "
                                                "ou mande pelo Lua com L1()"))

        if base in NUMERIC_PROPS and v:
            if re.search(r"\d(px|em|%)\b", v) or v.endswith("%") or "px" in v:
                out.append(Finding("ERRO", rel, n, f"'{tag}: {v}': unidades (px/%) não existem fora do HTML; o cast falha"))
            elif re.search(r"(^|\s)-?\.\d", v):
                out.append(Finding("ERRO", rel, n, f"'{tag}: {v}': número começando com ponto; escreva 0.5"))
            elif v in ("auto",):
                out.append(Finding("ERRO", rel, n, f"'{tag}: auto' não existe fora do HTML"))
        if base == "spacing":
            try:
                sp = int(v)
                if not -128 <= sp <= 127:
                    out.append(Finding("ERRO", rel, n, f"spacing {sp} estoura int8 (vai de -128 a 127)"))
            except ValueError:
                pass
        if base in ("checked", "visible", "enabled", "focusable", "phantom", "draggable", "clipping",
                    "fixed-size", "fit-children", "image-smooth", "image-repeated", "text-wrap",
                    "text-auto-resize", "image-auto-resize") and v and v not in ("true", "false"):
            out.append(Finding("ERRO", rel, n, f"'{tag}: {v}': booleano só aceita true/false"))
        if base == "border" and v and len(v.split()) < 2:
            out.append(Finding("ERRO", rel, n, "border precisa de largura e cor ('border: 1 #000000')"))
        if base == "id" and v in METHOD_IDS:
            out.append(Finding("AVISO", rel, n, f"id '{v}' vira campo Lua no pai e esconde o método {v}()"))
        if base.startswith("anchors.") and parent_has_layout:
            out.append(Finding("ERRO", rel, n, "anchors em filho de pai com layout box/grid lança exceção e aborta o "
                                               "resto do estilo (uiwidgetbasestyle.cpp:821)"))
        if base == "background-offset-y":
            out.append(Finding("INFO", rel, n, "background-offset-y tem bug no C++ (grava no X)"))
        if base == "icon-size":
            out.append(Finding("INFO", rel, n, "icon-size sozinho prende o ícone no canto e ignora icon-align"))
    return out, styles


def core_style_names(repo: Path) -> dict[str, str]:
    names = {}
    for f in sorted((repo / "data" / "styles").glob("*.otui")):
        for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
            m = STYLE_DEF_RE.match(line)
            if m:
                names[m.group(1).lower()] = f.name
    return names


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*", help=".otui ou pastas")
    ap.add_argument("--repo", type=Path, help="raiz do OTClient (habilita checagem de estilos globais)")
    ap.add_argument("--all", action="store_true", help="varre data/, modules/ e mods/ do --repo")
    ap.add_argument("--quiet-info", action="store_true", help="esconde INFO")
    args = ap.parse_args()

    targets: list[Path] = []
    roots = [Path(p) for p in args.paths]
    if args.all and args.repo:
        roots += [args.repo / "data", args.repo / "modules", args.repo / "mods"]
    for r in roots:
        if r.is_dir():
            targets += sorted(r.rglob("*.otui"))
        elif r.is_file():
            targets.append(r)
    if not targets:
        ap.error("nenhum .otui encontrado")

    findings: list[Finding] = []
    defs: dict[str, list[tuple[str, int, str]]] = defaultdict(list)
    for t in targets:
        rel = str(t.resolve().relative_to(args.repo.resolve())) if args.repo and t.resolve().is_relative_to(args.repo.resolve()) else str(t)
        f, styles = lint_file(t, rel)
        findings += f
        for name, ln in styles:
            defs[name.lower()].append((rel, ln, name))

    if args.repo:
        core = core_style_names(args.repo)
        for key, where in defs.items():
            outside = [w for w in where if not w[0].replace("\\", "/").startswith("data/styles")]
            if key in core and outside:
                for rel, ln, name in outside:
                    findings.append(Finding("AVISO", rel, ln, f"estilo '{name}' redefine o '{core[key]}' do kit global "
                                                               "(estilos são globais: muda o cliente inteiro)"))
        # colisões entre os arquivos analisados
        for key, where in defs.items():
            files = {w[0] for w in where}
            if len(files) > 1 and key not in core:
                rel, ln, name = where[-1]
                others = ", ".join(sorted(files - {rel}))
                findings.append(Finding("AVISO", rel, ln, f"estilo '{name}' também definido em {others}; "
                                                           "o último importado vence (nomes ignoram maiúsculas)"))

    order = {"ERRO": 0, "AVISO": 1, "INFO": 2}
    findings.sort(key=lambda f: (order[f.level], f.path, f.line))
    shown = [f for f in findings if not (args.quiet_info and f.level == "INFO")]
    for f in shown:
        print(f)
    counts = {k: sum(1 for f in findings if f.level == k) for k in order}
    print(f"\n{len(targets)} arquivo(s): {counts['ERRO']} erro(s), {counts['AVISO']} aviso(s), {counts['INFO']} info")
    return 1 if counts["ERRO"] else 0


if __name__ == "__main__":
    sys.exit(main())
