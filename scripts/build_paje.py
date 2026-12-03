#!/usr/bin/env python3
"""Pajé (p216.196) — folha assets/pixel-art/aldeia/paje.png: 128 px, 8 colunas, olhando para a direita.
Linha 0 parado (0–7: balança o maracá) · linha 1 agradece (8–15: ergue o maracá e faz reverência)."""
import os
import numpy as np
from PIL import Image, ImageOps
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(ROOT, "scripts/art-src/paje"); F = 128
def fr(n):
    im = Image.open(os.path.join(S, n + ".png")).convert("RGBA"); out = []
    for i in range(1, min(9, im.width // F)):
        a = np.array(im.crop((i * F, 0, i * F + F, F))); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); out.append(a)
    return out
sheet = Image.new("RGBA", (F * 8, F * 2))
for r, n in enumerate(["idle", "agradece"]):
    for c, a in enumerate(fr(n)): sheet.alpha_composite(ImageOps.mirror(Image.fromarray(a)), (c * F, r * F))
sheet.save(os.path.join(ROOT, "assets/pixel-art/aldeia/paje.png"), optimize=True); print("pajé ok")
