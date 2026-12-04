#!/usr/bin/env python3
"""Minotauro do Abismo refeito (p216.209) — monta assets/pixel-art/bosses/boss-minotaur.png no MESMO layout da folha antiga
(35 quadros de 128 px numa linha), porque outros chefes herdam as animações do Minotauro (Yt.ABYSS_GUARDIAN):
  parado 0–9 · andando 10–21 · golpe 22–26 (preparo 22–23, pancada 24–26) · dano 27–29 · morte 30–34.
Também refaz as folhas do golpe caprichado (chefes-golpes.js): anim/boss-minotaur-windup.png e -strike.png.
Fontes: scripts/art-src/minotauro/{walk,idle,attack,hurt,death}.png (scripts/gerar_minotauro.py anim; quadro 0 = pose base).
O desenho olha para a esquerda; aqui é espelhado para a direita, como a folha antiga."""
import os
import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(ROOT, "scripts/art-src/minotauro"); F = 128
B = os.path.join(ROOT, "assets/pixel-art/bosses")
def fr(a):
    im = Image.open(os.path.join(S, a + ".png")).convert("RGBA"); return [im.crop((i * F, 0, i * F + F, F)) for i in range(im.width // F)]
def hard(f):
    a = np.array(f); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); al = a[..., 3] > 0; lab, n = ndimage.label(al)
    if n > 1:
        sz = ndimage.sum(al, lab, range(1, n + 1)); a[~np.isin(lab, [i + 1 for i, s in enumerate(sz) if s >= 6])] = 0
    return a
def anchor(a):
    ys, xs = np.nonzero(a[..., 3]); cut = ys.min() + (ys.max() - ys.min()) * .55; return xs[ys >= cut].mean(), ys.max()
ref = anchor(hard(Image.open(os.path.join(S, "src.png")).convert("RGBA")))
def lock(L):
    out = []
    for a in L:
        cx, b = anchor(a); out.append(np.roll(np.roll(a, int(ref[1] - b), 0), int(round(ref[0] - cx)), 1))
    return out
W = lock([hard(f) for f in fr("walk")[1:9]]); I = lock([hard(f) for f in fr("idle")[1:9]])
A = [hard(f) for f in fr("attack")[1:9]]; H = [hard(f) for f in fr("hurt")[1:5]]; D = [hard(f) for f in fr("death")[1:9]]
seq = ([I[i] for i in [0, 1, 2, 3, 3, 4, 5, 6, 7, 7]] + [W[i] for i in [0, 1, 1, 2, 3, 3, 4, 5, 5, 6, 7, 7]] +
       [A[i] for i in [1, 3, 4, 5, 7]] + [H[i] for i in [0, 1, 2]] + [D[i] for i in [1, 3, 4, 6, 7]])
assert len(seq) == 35
def strip(L, path):
    im = Image.new("RGBA", (F * len(L), F))
    for i, a in enumerate(L): im.alpha_composite(ImageOps.mirror(Image.fromarray(a)), (i * F, 0))
    im.save(path, optimize=True)
strip(seq, os.path.join(B, "boss-minotaur.png"))
strip(A[0:4] + [A[3]], os.path.join(B, "anim/boss-minotaur-windup.png"))   # 4 quadros de preparo (+1: o carregador ignora o último)
strip(A[4:8] + [A[7]], os.path.join(B, "anim/boss-minotaur-strike.png"))
hs = [np.nonzero(a[..., 3])[0] for a in I]; print("altura parada:", float(np.median([h.max() - h.min() + 1 for h in hs])))
