#!/usr/bin/env python3
"""Cthulhu — recorta os 36 quadros da folha do Rafael (scripts/art-src/cthulhu/folha.png, fundo transparente) em
scripts/art-src/cthulhu/q/<anim>-N.png. Linhas: idle 3, walk 8, attack 6, special 7 (punhos, orbe, tentáculo), hit 4, death 8."""
import os, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/cthulhu")
a = np.array(Image.open(os.path.join(D, "folha.png")).convert("RGBA")); al = a[..., 3] > 128
NAMES = [("idle", 3), ("walk", 8), ("attack", 6), ("special", 7), ("hit", 4), ("death", 8)]
occ = al.any(1); bands = []; y = 0
while y < len(occ):
    if occ[y]:
        y0 = y
        while y < len(occ) and occ[y]: y += 1
        bands.append([y0, y])
    else: y += 1
while len(bands) > len(NAMES):          # junta faixas separadas por vão pequeno (asas soltas)
    g = [bands[i + 1][0] - bands[i][1] for i in range(len(bands) - 1)]; i = int(np.argmin(g)); bands[i][1] = bands[i + 1][1]; del bands[i + 1]
assert len(bands) == len(NAMES), bands
os.makedirs(os.path.join(D, "q"), exist_ok=True); out = {}
for (name, n), (y0, y1) in zip(NAMES, bands):
    xs = np.nonzero(al[y0:y1].any(0))[0]; segs = []; s = p = xs[0]
    for x in xs[1:]:
        if x - p > 1: segs.append([s, p]); s = x
        p = x
    segs.append([s, p])
    while len(segs) > n:
        g = [segs[i + 1][0] - segs[i][1] for i in range(len(segs) - 1)]; i = int(np.argmin(g)); segs[i][1] = segs[i + 1][1]; del segs[i + 1]
    assert len(segs) == n, (name, len(segs), segs)
    out[name] = []
    for i, (x0, x1) in enumerate(segs):
        sub = a[y0:y1, x0:x1 + 1].copy(); m = al[y0:y1, x0:x1 + 1]; sub[~m] = 0
        ys = np.nonzero(m.any(1))[0]; sub = sub[ys.min():ys.max() + 1]
        Image.fromarray(sub).save(os.path.join(D, "q", f"{name}-{i}.png")); out[name].append(sub.shape[:2][::-1])
for k, v in out.items(): print(k, v)
