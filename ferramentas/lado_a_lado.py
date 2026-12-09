#!/usr/bin/env python3
"""Põe screenshots lado a lado com zoom nearest para conferir acabamento de UI.

Use para comparar o resultado com a referência (cliente oficial, Forge, versão anterior)
antes de entregar. Corta a mesma região (ou regiões diferentes) de cada imagem, amplia
sem suavizar e junta numa folha com rótulo.

Exemplos:
  python lado_a_lado.py ref.png novo.png --out cmp.png --zoom 3
  python lado_a_lado.py ref.png novo.png --crop 100,200,300,260 --zoom 4 --out cmp.png
  python lado_a_lado.py ref.png novo.png --crop 10,10,200,80 --crop2 40,30,230,100 --out cmp.png
  python lado_a_lado.py a.png b.png c.png --labels "oficial,antes,depois" --out cmp.png

--crop é x1,y1,x2,y2 em pixels da imagem original. Requer Pillow.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def box(text: str) -> tuple[int, int, int, int]:
    x1, y1, x2, y2 = (int(v) for v in text.split(","))
    return x1, y1, x2, y2


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("images", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--crop", type=box, help="x1,y1,x2,y2 aplicado a todas (ou só à 1ª se houver --crop2)")
    ap.add_argument("--crop2", type=box, help="recorte próprio das imagens seguintes")
    ap.add_argument("--zoom", type=int, default=3)
    ap.add_argument("--labels", help="rótulos separados por vírgula")
    ap.add_argument("--vertical", action="store_true", help="empilha em vez de lado a lado")
    ap.add_argument("--bg", default="#202124")
    args = ap.parse_args()

    labels = args.labels.split(",") if args.labels else [p.stem for p in args.images]
    tiles = []
    for i, p in enumerate(args.images):
        im = Image.open(p).convert("RGBA")
        c = args.crop2 if (i > 0 and args.crop2) else args.crop
        if c:
            im = im.crop(c)
        im = im.resize((im.width * args.zoom, im.height * args.zoom), Image.Resampling.NEAREST)
        tiles.append(im)

    pad, lab = 10, 18
    font = ImageFont.load_default()
    if args.vertical:
        w = max(t.width for t in tiles) + pad * 2
        h = sum(t.height + lab + pad for t in tiles) + pad
    else:
        w = sum(t.width + pad for t in tiles) + pad
        h = max(t.height for t in tiles) + lab + pad * 2
    sheet = Image.new("RGBA", (w, h), args.bg)
    d = ImageDraw.Draw(sheet)
    x = y = pad
    for t, name in zip(tiles, labels):
        d.text((x, y), name.strip(), fill="#ffffff", font=font)
        sheet.alpha_composite(t, (x, y + lab))
        if args.vertical:
            y += t.height + lab + pad
        else:
            x += t.width + pad
    args.out.parent.mkdir(parents=True, exist_ok=True)
    sheet.convert("RGB").save(args.out)
    print(f"gravado {args.out} ({w}x{h}, zoom {args.zoom}x)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
