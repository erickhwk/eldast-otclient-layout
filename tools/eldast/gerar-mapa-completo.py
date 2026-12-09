# Converte o minimapa completo do Tibia (pasta com Minimap_Color_X_Y_Z.png e
# Minimap_WaypointCost_X_Y_Z.png, blocos de 256x256 sqm, como o pacote do TibiaBR /
# tibiamaps) num arquivo .otmm do OTClient, que é o mesmo formato do minimapa explorado.
#
# uso: python -I gerar-mapa-completo.py <pasta com os png> <saida.otmm>
#
# Formato .otmm (little-endian): u32 assinatura "OTMM", u16 início dos dados, u16 versão 1,
# u32 flags, string de descrição; depois blocos de 64x64 sqm: u16 x, u16 y, u8 z, u16 tamanho,
# zlib de 64*64 tiles de 3 bytes (flags, cor 8-bit, velocidade/10); termina com x=y=65535, z=255.
import glob
import os
import re
import struct
import sys
import zlib

from PIL import Image

BLOCK = 64
WAS_SEEN = 1  # sem isso o pathfinding trata o sqm como desconhecido e corta o caminho
NOT_WALKABLE = 4
EMPTY_COLOR = 255
YELLOW = (255, 255, 0)


def to8bit(r, g, b):
    return (r // 51) * 36 + (g // 51) * 6 + (b // 51)


def main(src, out):
    pattern = re.compile(r'Minimap_Color_(\d+)_(\d+)_(\d+)\.png$')
    blocks = {}  # (bx, by, z) -> bytearray
    for path in sorted(glob.glob(os.path.join(src, 'Minimap_Color_*.png'))):
        m = pattern.search(os.path.basename(path))
        if not m:
            continue
        ox, oy, z = (int(v) for v in m.groups())
        color = Image.open(path).convert('RGB')
        wpath = os.path.join(src, 'Minimap_WaypointCost_%d_%d_%d.png' % (ox, oy, z))
        cost = Image.open(wpath).convert('RGB') if os.path.exists(wpath) else None
        cpx = color.load()
        wpx = cost.load() if cost else None
        w, h = color.size
        for y in range(h):
            for x in range(w):
                r, g, b = cpx[x, y]
                if (r, g, b) == (0, 0, 0):
                    continue  # nada ali
                flags = WAS_SEEN
                speed = 10
                if wpx:
                    wr, wg, wb = wpx[x, y]
                    if (wr, wg, wb) == YELLOW:
                        flags |= NOT_WALKABLE
                    elif wr == wg == wb and wr > 0:
                        speed = max(1, min(255, wr // 10))
                tx, ty = ox + x, oy + y
                key = (tx - tx % BLOCK, ty - ty % BLOCK, z)
                data = blocks.get(key)
                if data is None:
                    data = bytearray(bytes((0, EMPTY_COLOR, 10)) * (BLOCK * BLOCK))
                    blocks[key] = data
                i = ((ty % BLOCK) * BLOCK + (tx % BLOCK)) * 3
                data[i] = flags
                data[i + 1] = to8bit(r, g, b)
                data[i + 2] = speed

    desc = b'OTMM 1.0'
    header = struct.pack('<IHHI', 0x4D4D544F, 0, 1, 0) + struct.pack('<H', len(desc)) + desc
    start = len(header)
    header = header[:4] + struct.pack('<H', start) + header[6:]
    with open(out, 'wb') as f:
        f.write(header)
        for (bx, by, z) in sorted(blocks, key=lambda k: (k[2], k[1], k[0])):
            comp = zlib.compress(bytes(blocks[(bx, by, z)]), 9)
            f.write(struct.pack('<HHBH', bx, by, z, len(comp)))
            f.write(comp)
        f.write(struct.pack('<HHB', 65535, 65535, 255))
    print('%d blocos, %.1f MB' % (len(blocks), os.path.getsize(out) / 1e6))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
