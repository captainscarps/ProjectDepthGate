#!/usr/bin/env python3
"""Franky — recorta os 34 quadros da folha do Rafael (scripts/art-src/franky/folha.png) em scripts/art-src/franky/q/<anim>-N.png
(recorte justo, fundo transparente). Linhas: idle 4, walk 8, attack1 6, attack2 6, hit 4, death 6."""
import os, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/franky")
a = np.array(Image.open(os.path.join(D, "folha.png")).convert("RGBA")); al = a[..., 3] > 128; al[:, :200] = False
ROWS = [("idle", 4, 0, 165), ("walk", 8, 165, 329), ("attack1", 6, 329, 500), ("attack2", 6, 500, 690), ("hit", 4, 690, 865), ("death", 6, 865, 1024)]
os.makedirs(os.path.join(D, "q"), exist_ok=True); out = {}
for name, n, y0, y1 in ROWS:
    band = al[y0:y1]; col = band.any(0); xs = np.nonzero(col)[0]
    segs = []; s = xs[0]; p = xs[0]
    for x in xs[1:]:
        if x - p > 1: segs.append([s, p]); s = x
        p = x
    segs.append([s, p])
    while len(segs) > n:                    # junta os vãos menores (efeitos soltos)
        g = [segs[i + 1][0] - segs[i][1] for i in range(len(segs) - 1)]; i = int(np.argmin(g)); segs[i][1] = segs[i + 1][1]; del segs[i + 1]
    assert len(segs) == n, (name, len(segs), segs)
    out[name] = []
    for i, (x0, x1) in enumerate(segs):
        sub = a[y0:y1, x0:x1 + 1].copy(); m = al[y0:y1, x0:x1 + 1]; sub[~m] = 0
        ys = np.nonzero(m.any(1))[0]; sub = sub[ys.min():ys.max() + 1]
        Image.fromarray(sub).save(os.path.join(D, "q", f"{name}-{i}.png")); out[name].append(sub.shape[:2][::-1])
for k, v in out.items(): print(k, v)
