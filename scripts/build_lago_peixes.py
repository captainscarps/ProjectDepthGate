#!/usr/bin/env python3
"""Pesca do Lago Sereno: folha dos 16 peixes (72x48), miniaturas do quadro, quadro de madeira, troféu, pedestal vazio e sombras.
Fontes: scripts/art-src/lago-peixes (gerar_lago_peixes.py). Saída: assets/pixel-art/lago-pesca/*.png.   Uso: python3 scripts/build_lago_peixes.py"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); S = "scripts/art-src/lago-peixes/"; O = "assets/pixel-art/lago-pesca/"; os.makedirs(O, exist_ok=True)
# mesma ordem de __LP em scripts/source/lago-pesca.js
F = ["lambari-1", "musgo-2", "pedra-2", "libelula-2", "vagalume-1", "lua-2", "solar-1", "vitral-2", "folha-3", "abobora-1", "cristal-2", "geada-1", "gota-1", "trovao-1", "fantasma-1", "guardiao-3"]
def op(n):
    a = np.array(Image.open(S + n + ".png").convert("RGBA")); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); a[a[..., 3] == 0] = 0; im = Image.fromarray(a); return im.crop(im.getbbox())
sh = Image.new("RGBA", (72 * 8, 96)); mi = Image.new("RGBA", (17 * 16, 11))
for i, n in enumerate(F):
    a = op(n); a = a if a.width <= 72 and a.height <= 48 else a.crop((0, 0, 72, 48)); sh.paste(a, (i % 8 * 72 + (72 - a.width) // 2, i // 8 * 48 + (48 - a.height) // 2))
    k = min(17 / a.width, 11 / a.height); b = np.array(a.convert("RGBa").resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.BOX).convert("RGBA")); b[..., 3] = np.where(b[..., 3] > 90, 255, 0)
    b[..., :3] = np.clip(b[..., :3] * 1.08, 0, 255); b = Image.fromarray(b); mi.paste(b, (i * 17 + (17 - b.width) // 2, (11 - b.height) // 2))
sh.save(O + "peixes.png"); mi.save(O + "minis.png")
def sombra(im, kx, ky):
    m = np.array(im)[..., 3] > 0; h, w = m.shape; o = np.zeros((int(h + h * ky) + 3, int(w + h * kx) + 3), bool)
    for x in range(w):
        yy = np.nonzero(m[:, x])[0]
        if len(yy): u = h - 1 - yy; o[np.round(h - 1 + u * ky).astype(int), np.round(x + u * kx).astype(int)] = 1
    o = nd.binary_closing(np.pad(o, 3), iterations=2)[3:-3, 3:-3]; a = np.zeros((*o.shape, 4), "uint8"); a[o] = (0, 0, 0, 255); return Image.fromarray(a)
def tom(im, k): a = np.array(im).astype(float); a[..., :3] *= k; return Image.fromarray(a.clip(0, 255).astype("uint8"))
q = tom(op("quadrao-1"), [.9, .92, .9]); q.save(O + "quadro.png"); sombra(q, .34, .2).save(O + "quadro-sombra.png")
t = op("trofeu-2"); t.save(O + "trofeu.png"); sombra(t, .2, .13).save(O + "trofeu-sombra.png")
p = np.array(t); H = p.shape[0]; r = p[..., :3].astype(int); y0 = next(y for y in range(H // 2, H) if (p[y, :, 3] > 0).sum() > 40 and (r[y, :, 1] > 110)[p[y, :, 3] > 0].mean() < .25)
p[:y0] = 0; g = np.nonzero(p[y0 + 2, :, 3])[0]; ca, rx = (g.min() + g.max()) / 2, (g.max() - g.min()) / 2; YY, XX = np.mgrid[0:H, 0:p.shape[1]]; e = ((XX - ca) / rx) ** 2 + ((YY - y0 - 1) / 5) ** 2
p[e <= 1.12] = (40, 14, 20, 255); p[e <= .92] = (128, 60, 56, 255); p[e <= .7] = (100, 42, 44, 255); Image.fromarray(p).save(O + "pedestal.png"); print("quadro", q.size, "trofeu", t.size, "corte", y0)
a = np.array(q); c = (a[..., :3].min(-1) > 170) & (a[..., 3] > 0); yy, xx = np.nonzero(nd.binary_opening(c, iterations=3)); print("papel", xx.min(), yy.min(), xx.max(), yy.max())
