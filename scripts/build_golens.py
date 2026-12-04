#!/usr/bin/env python3
"""Golens refeitos (p216.215) → assets/pixel-art/bosses/boss-<lava-golem|magma-titan|icegolem>.png, quadros 128×128, 8 colunas:
  0 andando (0–7) · 1 parado (8–15) · 2 socos no chão (16–19 preparo, 20–23 golpe) · 3 dano (24–27) · 4 morte (32–39)
  · 5 erupção/rugido (40–47: fase e especial).
Também as folhas do golpe caprichado (chefes-golpes.js): anim/boss-<chave>-windup.png e -strike.png.
Fontes: scripts/art-src/golens/<chave>/<anim>.png (scripts/gerar_golens.py anim; quadro 0 = pose base). Espelhado para a direita."""
import os
import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 128
B = os.path.join(ROOT, "assets/pixel-art/bosses")
def hard(f):
    a = np.array(f); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); al = a[..., 3] > 0; lab, n = ndimage.label(al)
    if n > 1:
        sz = ndimage.sum(al, lab, range(1, n + 1)); a[~np.isin(lab, [i + 1 for i, s in enumerate(sz) if s >= 6])] = 0
    return a
def anchor(a):
    ys, xs = np.nonzero(a[..., 3]); cut = ys.min() + (ys.max() - ys.min()) * .55; return xs[ys >= cut].mean(), ys.max()
for k in ("lava-golem", "magma-titan", "icegolem"):
    S = os.path.join(ROOT, "scripts/art-src/golens", k)
    def fr(a):
        im = Image.open(os.path.join(S, a + ".png")).convert("RGBA"); return [hard(im.crop((i * F, 0, i * F + F, F))) for i in range(1, im.width // F)]
    ref = anchor(hard(Image.open(os.path.join(S, "src.png")).convert("RGBA")))
    def lock(L):
        out = []
        for a in L:
            cx, b = anchor(a); out.append(np.roll(np.roll(a, int(ref[1] - b), 0), int(round(ref[0] - cx)), 1))
        return out
    rows = [lock(fr("walk")), lock(fr("idle")), fr("attack"), fr("hurt"), fr("death"), fr("special")]
    sheet = Image.new("RGBA", (F * 8, F * 6))
    for r, L in enumerate(rows):
        for c, a in enumerate(L[:8]): sheet.alpha_composite(ImageOps.mirror(Image.fromarray(a)), (c * F, r * F))
    sheet.save(os.path.join(B, f"boss-{k}.png"), optimize=True)
    def strip(L, path):
        im = Image.new("RGBA", (F * len(L), F))
        for i, a in enumerate(L): im.alpha_composite(ImageOps.mirror(Image.fromarray(a)), (i * F, 0))
        im.save(path, optimize=True)
    A = rows[2]; strip(A[0:4] + [A[3]], os.path.join(B, f"anim/boss-{k}-windup.png")); strip(A[4:8] + [A[7]], os.path.join(B, f"anim/boss-{k}-strike.png"))
    hs = [np.nonzero(a[..., 3])[0] for a in rows[1]]; print(k, "altura parada:", float(np.median([h.max() - h.min() + 1 for h in hs])))
