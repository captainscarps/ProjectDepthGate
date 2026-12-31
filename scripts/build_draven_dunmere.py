#!/usr/bin/env python3
"""Folha do Draven em Dunmere: assets/pixel-art/characters/warrior-dun.png (9 × 8 quadros de 128). Linhas: 0 guarda · 1 soco · 2 balde de lado ·
3 balde de frente · 4 balde de costas · 5 saco de lado · 6 saco de frente · 7 saco de costas; coluna 0 parado, 1–8 o movimento."""
import os, numpy as np
from PIL import Image
from scipy import ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = "scripts/art-src/draven-dunmere"
o = Image.new("RGBA", (1152, 1024))
def pes(a): y, x = np.nonzero(a[..., 3]); return y.max()
def saco(a):                                                                    # os sacos saíram laranja em duas vistas: todos ficam no mesmo linho cru
    r = a[..., :3].astype(float); mx, mn = r.max(2), r.min(2); m = (a[..., 3] > 0) & (r[..., 0] > 120) & (r[..., 0] > r[..., 2] + 34) & (r[..., 1] > r[..., 0] * .55); m[70:] = 0
    l = (r[m] * (.35, .5, .15)).sum(1, keepdims=True); a[..., :3][m] = np.clip(l * np.array((1.02, .92, .78)) + 4, 0, 255).astype(np.uint8); return a
for r, n in enumerate(["soco-guarda", "soco-golpe", "balde-e", "balde-s", "balde-n", "saco-e", "saco-s", "saco-n"]):
    I = Image.open(f"{D}/anim-{n}.png").convert("RGBA"); y0 = None
    for c in range(9):
        a = np.array(I.crop((c * 128, 0, c * 128 + 128, 128))); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); l, k = nd.label(a[..., 3] > 0, np.ones((3, 3))); s = nd.sum(a[..., 3] > 0, l, range(1, k + 1)); a[~np.isin(l, [i + 1 for i, v in enumerate(s) if v > 12])] = 0
        if n[:4] == "saco": a = saco(a)
        if n[:4] in ("saco", "bald"):                                           # o que ele carrega leva alfa 254: a pintura da armadura não muda a cor (dunmere.js)
            q = a[..., :3].astype(int); R, Gc, B_ = q[..., 0], q[..., 1], q[..., 2]; yy, xx = np.indices(R.shape)
            m = (R > 96) & (R - B_ > 10) & (R - B_ < 90) & (yy < 72) if n[:4] == "saco" else ((R - B_ > 40) | (B_ - R > 70)) & (yy > 44)
            m &= a[..., 3] > 0; topo = np.nonzero(a[..., 3])[0].min()
            if n[:4] == "saco":                                                 # o saco e a ponta amarrada (acima da gola de pelo)
                l, k = nd.label(nd.binary_opening(m, np.ones((3, 3)))); z = nd.sum(m, l, range(1, k + 1)); m0 = l == 1 + int(np.argmax(z)); lim = topo + {"e": 14, "s": 17, "n": 23}[n[-1]]
                for i in range(1, k + 1):
                    if yy[l == i].mean() < lim: m0 |= l == i
            else: bx, by = {"e": (71, 62), "s": (66, 70), "n": (78, 66)}[n[-1]]; m0 = m & (xx > bx) & (yy > by)
            m0 = nd.binary_fill_holes(nd.binary_dilation(m0, np.ones((3, 3)), 3) & (m | (R + Gc + B_ < 90))) & (a[..., 3] > 0); a[..., 3][m0] = 254
        dy = 118 - pes(a); a = np.roll(a, dy, 0); o.paste(Image.fromarray(a), (c * 128, r * 128))
o.save("assets/pixel-art/characters/warrior-dun.png", optimize=True); print("ok", os.path.getsize("assets/pixel-art/characters/warrior-dun.png"))
