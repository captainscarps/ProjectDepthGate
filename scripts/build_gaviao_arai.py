#!/usr/bin/env python3
"""Folha do gavião-real da Araí (p216.263): quadros 0–4 bater de asas (scripts/art-src/arai-gaviao/a-asas.png 0–4),
quadro 5 pegando o item (a-mergulho.png 3). 64×64 por quadro, olhando para a direita (o jogo espelha), mesma escala em
todos. Saída: assets/pixel-art/characters/shaman-hawk.png. Uso: python3 scripts/build_gaviao_arai.py"""
import os
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/arai-gaviao")
A = Image.open(os.path.join(D, "a-asas.png")).convert("RGBA"); M = Image.open(os.path.join(D, "a-mergulho.png")).convert("RGBA")
fr = [A.crop((i * 128, 0, i * 128 + 128, 128)) for i in range(5)] + [M.crop((3 * 128, 0, 4 * 128, 128))]
al = np.zeros((128, 128), bool)
for f in fr: al |= np.array(f)[..., 3] > 40
ys, xs = np.nonzero(al); cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2; side = max(xs.max() - xs.min(), ys.max() - ys.min()) + 4
box = (int(cx - side / 2), int(cy - side / 2), int(cx + side / 2), int(cy + side / 2))
out = Image.new("RGBA", (64 * len(fr), 64))
for i, f in enumerate(fr):
    g = f.crop(box).resize((64, 64), Image.LANCZOS); a = np.array(g); a[..., 3] = np.where(a[..., 3] > 100, 255, 0); out.paste(Image.fromarray(a), (i * 64, 0))
out.save(os.path.join(ROOT, "assets/pixel-art/characters/shaman-hawk.png"), optimize=True); print("ok", out.size, box)
