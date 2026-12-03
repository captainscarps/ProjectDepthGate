#!/usr/bin/env python3
"""Aldeia da Mata (p216.197) — sombra de chão desenhada embaixo das construções e objetos, para não parecerem
flutuando. Fonte: scripts/art-src/aldeia/<obj>.png (arte do PixelLab recortada). Saída: assets/pixel-art/aldeia/<obj>.png.
A sombra é uma elipse suave colada na base (alfa < 200, então o jogo continua apoiando o objeto pela base da arte — função $l).
A sombra genérica do jogo (elipse pequena embaixo de cada decoração) é tirada para essas peças em curupira.js."""
import os
import numpy as np
from PIL import Image, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "scripts/art-src/aldeia"); O = os.path.join(ROOT, "assets/pixel-art/aldeia")
CFG = {"oca-a": (1.04, 16, .55), "oca-b": (1.04, 16, .55), "maloca": (1.02, 16, .55), "jirau": (.95, 10, .4), "canoa": (.9, 10, .4), "rede": (.9, 9, .35), "fogueira": (1.0, 10, .45)}
for k, (wk, h, a) in CFG.items():
    im = Image.open(os.path.join(S, k + ".png")).convert("RGBA"); w0, h0 = im.size
    al = np.array(im)[..., 3]; ys, xs = np.nonzero(al >= 200); base = ys.max()
    pad = 6; W = w0 + 8; H = h0 + pad
    sh = Image.new("L", (W, H), 0); sw = w0 * wk
    from PIL import ImageDraw
    ImageDraw.Draw(sh).ellipse((W / 2 - sw / 2, base - h + 4, W / 2 + sw / 2, base + 4), fill=int(255 * a))   # a sombra fica colada na base (só 4 px abaixo)
    sh = sh.filter(ImageFilter.GaussianBlur(3)); sh = Image.fromarray(np.minimum(np.array(sh), 190).astype(np.uint8))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0)); black = Image.new("RGBA", (W, H), (12, 18, 8, 255)); out.paste(black, (0, 0), sh)
    out.alpha_composite(im, (4, 0)); out.save(os.path.join(O, k + ".png"), optimize=True); print(k, out.size)
