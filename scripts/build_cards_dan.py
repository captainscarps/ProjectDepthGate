"""Cartas de habilidade do Dan (p216.326): tiras de 8 quadros de 128 para a janela da carta de nível —
bomba (pavio e explosão), torreta gatling e canhão (disparando), constructo (soco) e exoesqueleto (andando de frente).
Saída: assets/pixel-art/ui/cards/dan-{bomba,torreta,canhao,constructo,exo}.png. Uso: python3 scripts/build_cards_dan.py"""
import os
import numpy as np
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = os.path.join(ROOT, "assets/pixel-art/characters"); OUT = os.path.join(ROOT, "assets/pixel-art/ui/cards"); os.makedirs(OUT, exist_ok=True)


def frames(p, F):
    im = Image.open(os.path.join(CH, p)).convert("RGBA"); return [im.crop((i * F, 0, i * F + F, F)) for i in range(im.width // F)]


def fitb(im, H=104, foot=120):
    """centraliza o desenho no quadro de 128 com o pé em 'foot' e altura no máximo H"""
    bb = im.getchannel("A").getbbox(); c = im.crop(bb); k = min(1, H / c.height, 118 / c.width)
    if k < 1: c = c.resize((max(1, round(c.width * k)), max(1, round(c.height * k))), Image.LANCZOS)
    a = np.array(c); a[..., 3] = np.where(a[..., 3] >= 110, 255, 0); c = Image.fromarray(a)
    o = Image.new("RGBA", (128, 128)); o.alpha_composite(c, ((128 - c.width) // 2, foot - c.height)); return o


def strip(fr, name):
    o = Image.new("RGBA", (128 * 8, 128))
    for i, f in enumerate(fr[:8]): o.alpha_composite(f, (i * 128, 0))
    o.save(os.path.join(OUT, f"dan-{name}.png")); print(name)


def tint(im, rgb):
    a = np.array(im).astype(np.float32); a[..., :3] *= np.array(rgb) / 255; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# bomba: pavio piscando e estouro no fim
b = Image.open(os.path.join(CH, "dan-bomba.png")).convert("RGBA"); b = b.crop(b.getchannel("A").getbbox()); b = b.resize((b.width * 3, b.height * 3), Image.NEAREST)
bf = []
for i in range(8):
    o = Image.new("RGBA", (128, 128)); d = ImageDraw.Draw(o)
    if i < 6:
        bb = tint(b, (255, 150, 130)) if i % 2 else b; o.alpha_composite(bb, ((128 - b.width) // 2, 118 - b.height))
        fx, fy = 64 + b.width // 4, 118 - b.height - 2
        for k in range(3 + i % 3): d.rectangle([fx + (k * 7 + i * 3) % 11 - 5, fy - (k * 5 + i * 2) % 9, fx + (k * 7 + i * 3) % 11 - 3, fy - (k * 5 + i * 2) % 9 + 2], fill=(255, 210, 120, 255))
    else:
        r = 26 if i == 6 else 42
        d.ellipse([64 - r, 92 - r * .7, 64 + r, 92 + r * .7], fill=(255, 140, 60, 255)); d.ellipse([64 - r * .6, 92 - r * .42, 64 + r * .6, 92 + r * .42], fill=(255, 225, 150, 255))
    bf.append(o)
strip(bf, "bomba")
t = frames("dan-torreta.png", 128); tf = [fitb(f, 96) for f in (t[1:9] if len(t) >= 9 else t)]
strip(tf, "torreta"); strip([tint(f, (255, 200, 154)) for f in tf], "canhao")
c = frames("dan-constructo.png", 192); strip([fitb(f, 104) for f in (c[9:17] if len(c) >= 17 else c[:8])], "constructo")
e = Image.open(os.path.join(CH, "dan-exo-dirs.png")).convert("RGBA"); strip([fitb(e.crop((i * 128, 0, i * 128 + 128, 128)), 110) for i in range(1, 9)], "exo")   # de frente: o Dan aparece no cockpit
