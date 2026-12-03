#!/usr/bin/env python3
"""Boiúna (p216.202) — folha do chefe a partir das tiras do PixelLab (scripts/gerar_boiuna.py).
Quadros 256×256, 8 colunas, espelhados para olhar à direita (padrão do jogo):
  0 rastejando (0–7) · 1 parada (8–15) · 2 bote (16–19 preparo, 20–23 mordida) · 3 dano (24–27) · 4 morte (32–39) ·
  5 especial (40–47: ergue-se e cospe um jato de água do rio) · 6–7 rastejar completo (48–59, 12 quadros em ciclo). Saída: assets/pixel-art/bosses/boss-boiuna.png"""
import os
import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "scripts/art-src/boiuna"); O = os.path.join(ROOT, "assets/pixel-art/bosses"); F = 256
def fr(a): im = Image.open(os.path.join(S, a + ".png")).convert("RGBA"); return [im.crop((i * F, 0, i * F + F, F)) for i in range(im.width // F)]
def hard(f):
    a = np.array(f); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); al = a[..., 3] > 0; lab, n = ndimage.label(al)
    if n > 1:
        sz = ndimage.sum(al, lab, range(1, n + 1)); a[~np.isin(lab, [i + 1 for i, s in enumerate(sz) if s >= 8])] = 0
    return a
def base(a): ys, xs = np.nonzero(a[..., 3]); cut = ys.max() - 40; return xs[ys >= cut].mean(), ys.max()
ref = base(hard(Image.open(os.path.join(S, "src.png")).convert("RGBA")))
def lock(L):   # o corpo enrolado fica no mesmo lugar (sem escorregar nem quicar)
    out = []
    for a in L:
        cx, b = base(a); out.append(np.roll(np.roll(a, int(ref[1] - b), 0), int(round(ref[0] - cx)), 1))
    return out
W2 = lock([hard(f) for f in fr("walk2")[1:13]])   # p216.203: rastejar novo em 12 quadros que fecham o ciclo
rows = [W2[:8], lock([hard(f) for f in fr("idle")[1:9]]), [hard(f) for f in fr("attack")[1:9]],
        [hard(f) for f in fr("hurt")[1:5]], [hard(f) for f in fr("death")[1:9]], [hard(f) for f in fr("special")[1:9]], W2[:8], W2[8:]]
sheet = Image.new("RGBA", (F * 8, F * 8))
for r, L in enumerate(rows):
    for c, a in enumerate(L[:8]): sheet.alpha_composite(ImageOps.mirror(Image.fromarray(a)), (c * F, r * F))
sheet.save(os.path.join(O, "boss-boiuna.png"), optimize=True)
hs = [np.nonzero(a[..., 3])[0] for a in rows[1]]; print("boiúna", [len(L) for L in rows], "altura parada:", float(np.median([h.max() - h.min() + 1 for h in hs])), "base", ref)
