"""Botes de esqueletos da missão do navio (parte dos canhões), montados com a arte que já está no jogo:
o bote a remo de assets/pixel-art/barco/barco-vazio.png e os esqueletos de assets/pixel-art/enemies/ (metade de cima,
sentados atrás da borda do bote), com bandeira pirata rasgada na popa e lanterna na proa.
Saída: assets/pixel-art/navio/botes.png — 3 quadros de 192x104 lado a lado (uma variação por bote).
Uso: python3 scripts/build_navio_botes.py"""
import os
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = lambda *p: os.path.join(ROOT, "assets", "pixel-art", *p)
FW, FH = 192, 104
boat = Image.open(A("barco", "barco-vazio.png")).convert("RGBA"); boat = boat.crop(boat.getbbox())   # 160x45
def skel(f, i, flip=False, cut=34):
    im = Image.open(A("enemies", f)).convert("RGBA").crop((i * 80, 0, i * 80 + 80, 80)); im = im.crop(im.getbbox())
    im = im.crop((0, 0, im.width, min(im.height, cut)))
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
def flag(d, x, y, seed):
    d.rectangle([x, y, x + 1, y + 44], fill=(70, 44, 24, 255)); d.rectangle([x + 1, y, x + 1, y + 44], fill=(110, 72, 38, 255))
    cloth = [(x + 2, y + 2), (x + 24, y + 3), (x + 21, y + 7), (x + 25, y + 11), (x + 19, y + 13), (x + 23, y + 17), (x + 2, y + 17)]
    d.polygon(cloth, fill=(22, 18, 22, 255)); d.line(cloth + [cloth[0]], fill=(52, 44, 48, 255))
    sx, sy = x + 9, y + 6   # caveira
    d.rectangle([sx, sy, sx + 5, sy + 4], fill=(226, 220, 204, 255)); d.rectangle([sx + 1, sy + 5, sx + 4, sy + 6], fill=(226, 220, 204, 255))
    d.point([(sx + 1, sy + 2), (sx + 4, sy + 2)], fill=(22, 18, 22, 255)); d.line([(sx - 2, sy + 9), (sx + 7, sy + 12)], fill=(226, 220, 204, 255)); d.line([(sx - 2, sy + 12), (sx + 7, sy + 9)], fill=(226, 220, 204, 255))
    for k in range(seed % 3 + 1): d.point((x + 16 + k * 3, y + 15), fill=(0, 0, 0, 0))
def lantern(d, x, y):
    d.rectangle([x, y, x + 1, y + 22], fill=(60, 40, 22, 255)); d.line([(x, y), (x - 5, y)], fill=(60, 40, 22, 255))
    d.rectangle([x - 8, y + 1, x - 3, y + 8], fill=(40, 34, 30, 255)); d.rectangle([x - 7, y + 2, x - 4, y + 7], fill=(255, 196, 90, 255)); d.point((x - 6, y + 4), fill=(255, 245, 200, 255))
CREW = [  # (folha, quadro, x, espelhado)
    [("skeleton-ai.png", 0, 26, False), ("skeleton-warrior-ai.png", 4, 66, False), ("skeleton-ai.png", 9, 104, True)],
    [("skeleton-archer-ai.png", 2, 30, False), ("skeleton-ai.png", 6, 74, True), ("skeleton-warrior-ai.png", 12, 108, True)],
    [("skeleton-warrior-ai.png", 0, 34, False), ("skeleton-mage-ai.png", 3, 76, False), ("skeleton-ai.png", 14, 110, True)],
]
out = Image.new("RGBA", (FW * 3, FH), (0, 0, 0, 0))
for v, crew in enumerate(CREW):
    fr = Image.new("RGBA", (FW, FH), (0, 0, 0, 0)); d = ImageDraw.Draw(fr)
    bx, by = 8, FH - boat.height - 2
    flag(d, bx + 150, by - 40, v); lantern(d, bx + 6, by - 18)
    for f, i, x, fl in crew:
        s = skel(f, i, fl); fr.alpha_composite(s, (bx + x - s.width // 2, by + 10 - s.height))
    fr.alpha_composite(boat, (bx, by))
    out.alpha_composite(fr, (v * FW, 0))
out.save(A("navio", "botes.png")); print("botes.png", out.size)
