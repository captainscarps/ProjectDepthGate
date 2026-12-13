#!/usr/bin/env python3
"""Loja nova (p216.328): peças do PixelLab (scripts/art-src/loja, gerar_loja_ui.py) → assets/pixel-art/ui/loja/.
• moldura: a metade de baixo espelhada em cima (a placa do topo atrapalhava o 9-slice);
• as outras peças recortadas no contorno; ícones (i-*, m-*) centralizados em 32×32.
Uso: python3 scripts/build_loja_ui.py"""
import os
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/loja"); OUT = os.path.join(ROOT, "assets/pixel-art/ui/loja"); os.makedirs(OUT, exist_ok=True)


def firm(im):
    a = np.array(im.convert("RGBA")); a[..., 3] = np.where(a[..., 3] >= 100, 255, 0); a[a[..., 3] == 0] = 0; return Image.fromarray(a, "RGBA")


def trim(im): return im.crop(im.getchannel("A").getbbox())


m = Image.open(os.path.join(SRC, "moldura.png")).convert("RGBA"); bb = m.getchannel("A").getbbox(); cy = (bb[1] + bb[3]) // 2
bot = m.crop((0, cy, m.width, bb[3])); mm = Image.new("RGBA", (m.width, bot.height * 2))
mm.alpha_composite(bot.transpose(Image.FLIP_TOP_BOTTOM), (0, 0)); mm.alpha_composite(bot, (0, bot.height)); firm(trim(mm)).save(os.path.join(OUT, "moldura.png"))
for n in ("carta", "carta-sel", "botao", "aba-on", "aba-off", "fita", "pilula", "detalhe"):
    firm(trim(Image.open(os.path.join(SRC, n + ".png")).convert("RGBA"))).save(os.path.join(OUT, n + ".png"))
for f in sorted(os.listdir(SRC)):
    if not (f.startswith("i-") or f.startswith("m-")): continue
    im = trim(Image.open(os.path.join(SRC, f)).convert("RGBA")); s = min(1, 30 / max(im.size)); im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS) if s < 1 else im
    c = Image.new("RGBA", (32, 32)); c.alpha_composite(firm(im), ((32 - im.width) // 2, (32 - im.height) // 2)); c.save(os.path.join(OUT, f))
for f in sorted(os.listdir(OUT)): print(f, Image.open(os.path.join(OUT, f)).size)
