#!/usr/bin/env python3
"""Folha dos que dormem na taverna (hub/taverna/dorme.png/.json). De cada cena pronta (gerar_dormindo.py mesa:<id>) fica só o que está ACIMA do tampo: cadeira, pessoa, vela e caneca.
Assim cada um se senta nas mesas que a taverna já tem; a taverna não muda."""
import json, os
import numpy as np
import scipy.ndimage as nd
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = R + "/scripts/art-src/taverna-dorme/"; OUT = R + "/assets/pixel-art/hub/taverna/dorme"
ESC = {"warrior": 2, "berserker": 2, "archer": 2, "rogue": 3, "mage": 2, "druid": 1, "shaman": 2, "necromancer": 2, "hunter": 3, "fregues": 2, "freguesa": 3}; LARG = 29; SEMVELA = {"warrior", "berserker", "hunter"}   # dividem a mesa comprida: uma vela só
#                                  # variante · largura do tampo original em px do mapa
F, META = {}, {}
for n, i in ESC.items():
    a = np.array(Image.open(f"{D}mesa-{n}-{i}.png").convert("RGBA")); a[a[..., 3] < 110] = 0; a[..., 3][a[..., 3] > 0] = 255; v = a[..., 3] > 0
    larg = np.array([np.ptp(np.flatnonzero(r)) + 1 if r.any() else 0 for r in v]); tam = larg.max(); cols = np.flatnonzero(v[int(np.argmax(larg))]); x0, x1 = cols[0], cols[-1]; cx = (x0 + x1) / 2
    yb = next(y for y in range(len(v)) if larg[y] > tam * .86)                    # primeira linha do tampo (borda de trás)
    b = a.copy(); b[yb + 4:] = 0
    for y in range(yb - 3, yb + 4):                                               # nas linhas do tampo fica só o que continua de cima: prato da vela, braços, caneca
        cima = nd.binary_dilation(v[yb - 4], iterations=1); b[y][~cima] = 0
    l, k = nd.label(b[..., 3] > 0, np.ones((3, 3))); s = nd.sum(l > 0, l, range(1, k + 1)); b[~np.isin(l, [q for q in range(1, k + 1) if s[q - 1] > 60 or b[l == q][:, 0].mean() > 200 and b[l == q][:, 2].mean() < 130])] = 0
    if n in SEMVELA:                                                              # a vela é o bloco da esquerda, solto dos braços
        fg = np.argwhere((b[..., 0] > 225) & (b[..., 1] > 120) & (b[..., 2] < 130) & (np.arange(b.shape[1])[None] < x0 + tam * .3)); col = (b[..., 3] > 0).sum(0); f0 = int(np.median(fg[:, 1])); q = range(f0 + round(tam * .045), f0 + round(tam * .10)); corte = min(q, key=lambda c_: (col[c_], c_)); b[:, :corte + 1] = 0
    im = Image.fromarray(b); bb = im.getbbox(); im = im.crop(bb); e = LARG / tam; F[n] = im; c = np.array(im); ch = np.argwhere((c[..., 0] > 225) & (c[..., 1] > 120) & (c[..., 2] < 130) & (np.arange(c.shape[1])[None] < c.shape[1] * .3)); ve = ch.mean(0)
    META[n] = {"e": round(float(e), 4), "ox": round(float((cx - bb[0]) / im.width), 4), "h": round(float(im.height * e), 1), "vela": [round(float((ve[1] + bb[0] - cx) * e), 2), round(float((ve[0] - im.height) * e), 2)]}
z = np.zeros((18, 18, 4), np.uint8); g = np.zeros((18, 18), bool); g[3:7, 3:15] = g[11:15, 3:15] = 1                      # "z" como o da referência
for k in range(6): g[5 + k:8 + k, 11 - k:15 - k] = 1
b = nd.binary_dilation(g, np.ones((3, 3)), iterations=2); z[b] = (24, 20, 58, 255); z[g] = (104, 108, 214, 255); z[g & ~np.roll(g, 1, 0)] = (158, 162, 246, 255); z[g & ~np.roll(g, -1, 0)] = (74, 76, 170, 255); F["z"] = Image.fromarray(z)
W, x, y, rh, P = 512, 1, 1, 0, {}
for n in sorted(F, key=lambda n: -F[n].height):
    w, h = F[n].size
    if x + w + 1 > W: x, y, rh = 1, y + rh + 2, 0
    P[n] = (x, y, w, h); x += w + 2; rh = max(rh, h)
A = Image.new("RGBA", (W, y + rh + 1)); [A.paste(F[n], P[n][:2]) for n in F]; A.quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(OUT + ".png", optimize=True)
json.dump({"frames": {n: {"frame": {"x": x, "y": y, "w": w, "h": h}, "rotated": False, "trimmed": False, "spriteSourceSize": {"x": 0, "y": 0, "w": w, "h": h}, "sourceSize": {"w": w, "h": h}} for n, (x, y, w, h) in P.items()}, "meta": {"image": "dorme.png", "scale": "1", "size": {"w": W, "h": A.height}}}, open(OUT + ".json", "w"), separators=(",", ":"))
print(json.dumps(META, separators=(",", ":")))
