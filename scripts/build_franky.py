#!/usr/bin/env python3
"""Franky — monta a folha do chefe a partir dos quadros recortados (build_franky_cortar.py).
Folha 8×6 de 256×256 (mesma ordem do Golem de Lava): andar 0–7, parado 8–15, ataque 16–23 (preparo 16–19, golpe 20–23),
dano 24–27, morte 32–39, fase 40–47 (a pancada no chão). Os pés ficam alinhados num ponto fixo.
O desenho original já olha para a direita (como as folhas do jogo); FRANKY_FLIP=1 espelha.
Saída: assets/pixel-art/bosses/boss-franky.png"""
import os, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); Q = os.path.join(ROOT, "scripts/art-src/franky/q")
OUT = os.path.join(ROOT, "assets/pixel-art/bosses/boss-franky.png"); FW = 256; SC = .78; FLIP = os.environ.get("FRANKY_FLIP", "0") == "1"
FOOT_X, FOOT_Y = 128, 246
def ld(n, c): return [Image.open(os.path.join(Q, f"{n}-{i}.png")).convert("RGBA") for i in range(c)]
def hard(im):
    from scipy import ndimage
    a = np.array(im); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); al = a[..., 3] > 0; lab, n = ndimage.label(al)
    if n > 1:
        sz = ndimage.sum(al, lab, range(1, n + 1)); a[~np.isin(lab, [i + 1 for i, v in enumerate(sz) if v >= 40])] = 0
    return Image.fromarray(a)
def anchor(im):
    a = np.array(im)[..., 3] > 0; ys, xs = np.nonzero(a); h = ys.max() - ys.min() + 1
    low = ys >= ys.max() - max(6, int(h * .28)); return xs[low].mean(), ys.max()
def put(im):
    im = hard(im); cx, b = anchor(im); w, h = im.size
    im = im.resize((max(1, round(w * SC)), max(1, round(h * SC))), Image.LANCZOS); cx *= SC; b = (b + 1) * SC
    a = np.array(im); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); im = Image.fromarray(a)
    f = Image.new("RGBA", (FW, FW)); f.alpha_composite(im, (round(FOOT_X - cx), round(FOOT_Y - b)))
    return f.transpose(Image.FLIP_LEFT_RIGHT) if FLIP else f
I, W, A1, A2, H, D = ld("idle", 4), ld("walk", 8), ld("attack1", 6), ld("attack2", 6), ld("hit", 4), ld("death", 6)
seq = ([W[i] for i in range(8)] + [I[i] for i in [0, 1, 2, 3, 3, 2, 1, 0]] +
       [A1[i] for i in [0, 1, 2, 2, 3, 4, 5, 5]] + [H[i] for i in range(4)] + [H[0]] * 0 +
       [Image.new("RGBA", (4, 4))] * 4 + [D[i] for i in [0, 1, 2, 3, 4, 5, 5, 5]] + [A2[i] for i in [0, 1, 1, 2, 3, 4, 5, 5]])
assert len(seq) == 48
sheet = Image.new("RGBA", (FW * 8, FW * 6))
for i, im in enumerate(seq):
    if im.size == (4, 4): continue
    sheet.alpha_composite(put(im), ((i % 8) * FW, (i // 8) * FW))
sheet.save(OUT, optimize=True); print(OUT, sheet.size)
