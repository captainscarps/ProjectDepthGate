#!/usr/bin/env python3
"""Corrida da Araí para baixo e para cima (p216.262). A corrida de frente e de costas gerada no p216.251 saiu de perfil
(ela corria de lado). Refeita no PixelLab (animate-pixminimax, 1 geração cada; scripts/art-src/arai2/
a-dir-south-run2.png e a-dir-north-run2.png: 9 quadros 128×128, quadro 0 = parada) e posta nas linhas 4 (corrida de
frente) e 5 (corrida de costas) de shaman-pack-dirs.png, com o mesmo alinhamento da folha (o quadro 0 é casado com a
pose parada da linha). A Araí de Penas já corria de frente e de costas e não muda.
Uso: python3 scripts/corrida_frente_costas_arai.py"""
import os
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SH = os.path.join(ROOT, "assets/pixel-art/characters/shaman-pack-dirs.png"); SRC = os.path.join(ROOT, "scripts/art-src/arai2")
a = np.array(Image.open(SH).convert("RGBA"))
def bb(x):
    ys, xs = np.nonzero(x[..., 3] > 40); return xs.mean(), ys.max()
for row, d in ((4, "south"), (5, "north")):
    s = np.array(Image.open(os.path.join(SRC, f"a-dir-{d}-run2.png")).convert("RGBA"))
    cx0, fy0 = bb(a[row * 128:(row + 1) * 128, 0:128]); cx1, fy1 = bb(s[:, 0:128])
    dx, dy = int(round(cx0 - cx1)), int(fy0 - fy1)
    for i in range(1, 9):
        f = s[:, i * 128:(i + 1) * 128]; o = np.zeros_like(f)
        ys, xs = slice(max(0, dy), 128 + min(0, dy)), slice(max(0, dx), 128 + min(0, dx))
        yo, xo = slice(max(0, -dy), 128 + min(0, -dy)), slice(max(0, -dx), 128 + min(0, -dx))
        o[ys, xs] = f[yo, xo]
        a[row * 128:(row + 1) * 128, i * 128:(i + 1) * 128] = o
    print(d, "linha", row, "desloc", dx, dy)
Image.fromarray(a).save(SH, optimize=True)
