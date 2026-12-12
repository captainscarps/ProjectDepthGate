#!/usr/bin/env python3
"""Barco coberto do prólogo (p216.310): monta assets/pixel-art/barco/barco-capa.png — 9 quadros de 128×128 em coluna
(e, ese, se, sse, s, ene, ne, nne, n; o oeste é o espelho no jogo), cada um centrado pelo próprio casco (x=64, y=64)
para o barco não pular ao virar. Poses de scripts/art-src/barco/capa (gerar_barco_capa.py). O balanço, a lanterna e a
virada suave entre as 16 direções são feitos no jogo (arctic-prologue.js), sem quadros de animação da IA.
Uso: python3 scripts/build_barco_capa.py"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_barco_capa import POSES, DIRS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/barco/capa"); F = 128
sheet = Image.new("RGBA", (F, F * len(DIRS)))
for r, d in enumerate(DIRS):
    im = Image.open(os.path.join(SRC, POSES[d] + ".png")).convert("RGBA")
    a = np.array(im); a[..., 3] = np.where(a[..., 3] > 90, 255, 0); im = Image.fromarray(a)
    ys, xs = np.nonzero(a[..., 3])
    cx, cy = xs.mean(), ys.mean()
    dx, dy = round(64 - cx), round(64 - cy)
    dx = min(max(dx, -xs.min()), F - 1 - xs.max()); dy = min(max(dy, -ys.min()), F - 1 - ys.max())
    cell = Image.new("RGBA", (F, F)); cell.alpha_composite(im, (max(0, dx), max(0, dy)), (max(0, -dx), max(0, -dy)))
    sheet.alpha_composite(cell, (0, r * F))
sheet.save(os.path.join(ROOT, "assets/pixel-art/barco/barco-capa.png"), optimize=True); print("barco-capa", sheet.size)
