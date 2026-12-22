#!/usr/bin/env python3
"""Cthulhu de perfil (p216.383) — monta a folha 8×6 de 256×256 (layout do Golem de Lava) a partir das tiras do PixelLab (scripts/gerar_cthulhu2.py):
andar 0–7, parado 8–15, ataque 16–23 (preparo 16–19, golpe 20–23), dano 24–27, morte 32–39, fase (pancada no chão) 40–47.
Saída: assets/pixel-art/bosses/boss-cthulhu.png (a folha antiga, 110×152 px por quadro, está em git: p216.380). Escala/hitbox: patch_cthulhu.py / bundle."""
import os, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(ROOT, "scripts/art-src/cthulhu2"); OUT = os.path.join(ROOT, "assets/pixel-art/bosses/boss-cthulhu.png"); F = 256
def strip(n): im = Image.open(os.path.join(S, n + ".png")).convert("RGBA"); return [im.crop((i * F, 0, i * F + F, F)) for i in range(im.width // F)]
def hard(f): a = np.array(f); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return Image.fromarray(a)
W, I, A, SL, H, D = strip("walk")[1:9], strip("idle")[1:9], strip("attack")[1:9], strip("slam")[1:9], strip("hurt")[1:5], strip("death")[1:9]
A[2] = A[1]   # quadro 18 saiu com a asa borrada
seq = W + I + A + H + [None] * 4 + D + SL
assert len(seq) == 48, len(seq)
sheet = Image.new("RGBA", (F * 8, F * 6))
for i, f in enumerate(seq):
    if f is not None: sheet.alpha_composite(hard(f), ((i % 8) * F, (i // 8) * F))
sheet.save(OUT, optimize=True); print(OUT, sheet.size)
