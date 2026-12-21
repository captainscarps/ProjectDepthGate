#!/usr/bin/env python3
"""Cthulhu novo — monta a folha 8×6 de 256×256 (layout do Golem de Lava) a partir das tiras do PixelLab (scripts/gerar_cthulhu2.py):
andar 0–7, parado 8–15, ataque 16–23 (preparo 16–19, golpe 20–23), dano 24–27, morte 32–39, fase especial 40–47.
Saída: assets/pixel-art/bosses/boss-cthulhu.png"""
import os, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(ROOT, "scripts/art-src/cthulhu2"); OUT = os.path.join(ROOT, "assets/pixel-art/bosses/boss-cthulhu.png"); F = 256
def strip(n): im = Image.open(os.path.join(S, n + ".png")).convert("RGBA"); return [im.crop((i * F, 0, i * F + F, F)) for i in range(im.width // F)]
def hard(f): a = np.array(f); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return Image.fromarray(a)
W, I, A, SP, H, D = strip("walk"), strip("idle"), strip("attack_c"), strip("special_b"), strip("hurt"), strip("death")
seq = W[:8] + I[:8] + A[:8] + H[1:5] + [None] * 4 + D[:8] + SP[:8]
assert len(seq) == 48, len(seq)
sheet = Image.new("RGBA", (F * 8, F * 6))
for i, f in enumerate(seq):
    if f is not None: sheet.alpha_composite(hard(f), ((i % 8) * F, (i // 8) * F))
sheet.save(OUT, optimize=True); print(OUT, sheet.size)
