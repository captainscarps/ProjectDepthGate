#!/usr/bin/env python3
"""A Carga: folha do Doutor Corvin (192 px, 8 colunas, olhando para a direita), a partir de scripts/art-src/praga/corvin/.
Linhas: 0 andar de lado · 1 parado · 2 andar para cima (costas de viés, com o bico à vista) · 3 andar para baixo · 4 preparo da estocada · 5 golpe · 6 frasco · 7 sino · 8 ferido · 9 morte."""
import os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D, W = "scripts/art-src/praga/corvin/", 192
L = [("walk", range(1, 9)), ("idle", range(1, 9)), ("walk-n3", range(1, 9)), ("walk-s2", range(1, 9)), ("estocada", [0, 1, 2, 3, 4, 5, 6, 6]), ("golpe", range(1, 9)), ("frasco", range(1, 9)), ("sino", range(1, 9)), ("dano", range(1, 9)), ("morte", range(1, 9))]
def limpa(im):
    a = np.array(im.convert("RGBA")); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); l, n = nd.label(a[..., 3] > 0, np.ones((3, 3)))
    if n > 1: s = nd.sum(a[..., 3] > 0, l, range(1, n + 1)); a[~np.isin(l, [i + 1 for i, v in enumerate(s) if v >= 14])] = 0
    a[a[..., 3] == 0] = 0; return Image.fromarray(a)
o = Image.new("RGBA", (W * 8, W * len(L))); pes = []
for r, (n, q) in enumerate(L):
    f = Image.open(D + n + ".png"); Q = [limpa(f.crop((i * W, 0, i * W + W, W))) for i in q]; base = max(im.getbbox()[3] for im in Q)      # a linha toda no mesmo chão (pé em 180)
    for c, im in enumerate(Q): o.paste(im, (c * W, r * W + 180 - base), im) if 180 - base >= 0 else o.paste(im.crop((0, base - 180, W, W)), (c * W, r * W)); pes.append(im.getbbox()[3] - im.getbbox()[1])
o.save("assets/pixel-art/severin/boss-corvin.png", optimize=True); print(o.size, "altura em pé", pes[8])
