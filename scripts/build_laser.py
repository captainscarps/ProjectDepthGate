#!/usr/bin/env python3
"""Folha do laser (p216.404): 3 linhas × 6 quadros de 64×48 — feixe (emenda na horizontal), clarão da boca, impacto. Saída: assets/pixel-art/fx/fx-laser.png"""
import math, os
import numpy as np
from PIL import Image
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); W, H, N = 64, 48, 6; yy, xx = np.mgrid[0:H, 0:W].astype(float); TAU = 2 * math.pi
COR = [(1.0, (255, 253, 236, 255)), (1.9, (255, 232, 120, 255)), (3.1, (255, 158, 40, 255)), (4.3, (222, 74, 14, 235)), (5.4, (140, 26, 10, 150))]
def pinta(d, r):                                                           # d = distância ao núcleo; r = raio de cada camada (mapa)
    o = np.zeros((H, W, 4), np.uint8)
    for k, c in reversed(COR): o[d < r * k] = c
    return o
S = Image.new("RGBA", (W * N, H * 3)); rs = np.random.RandomState(3); PF = [(rs.randint(1, 4), rs.rand() * TAU, rs.rand()) for _ in range(8)]
for f in range(N):
    t = f / N * TAU
    c = H / 2 + 1.1 * np.sin(xx / W * TAU * 2 - t * 2) + .7 * np.sin(xx / W * TAU * 3 + t); r = 3.1 + .7 * np.sin(xx / W * TAU * 2 - t * 3) + .45 * np.sin(xx / W * TAU * 5 - t * 2)
    o = pinta(np.abs(yy + .5 - c), r)
    for k, ph, u in PF:                                                    # faíscas correndo pelo feixe
        x = int((ph / TAU * W + f * W / N * (1 + (k > 2))) % W); y = int(H / 2 + (6 + 9 * u) * (1 if k % 2 else -1) + 2 * math.sin(t + ph)); o[max(0, y - 1):y + 1, x:min(W, x + 5)] = (255, 190, 70, 255); o[y, x:min(W, x + 3)] = (255, 246, 200, 255)
    S.paste(Image.fromarray(o), (f * W, 0))
    a = np.arctan2(yy + .5 - H / 2, xx + .5 - 20); d = np.hypot((xx + .5 - 20) / 1.25, yy + .5 - H / 2); rr = 3.4 + 1. * np.sin(a * 5 + t * 2) + .8 * np.cos(a * 3 - t) + 1.3 * np.exp(-(a / .5) ** 2); S.paste(Image.fromarray(pinta(d, rr)), (f * W, H))
    d = np.hypot((xx + .5 - 40), (yy + .5 - H / 2) / 1.15); a = np.arctan2(yy + .5 - H / 2, xx + .5 - 40); rr = 2.9 + 1.5 * np.abs(np.sin(a * 4 + f * 1.7)) ** 3 + .7 * np.sin(a * 7 - t * 2); o = pinta(d, rr)
    for k in range(9): g = k * .7 + f * .4; R = 9 + (f * 3 + k * 5) % 15; x, y = int(40 + math.cos(g) * R), int(H / 2 + math.sin(g) * R); 1 < x < W - 2 and 1 < y < H - 2 and o.__setitem__((slice(y - 1, y + 1), slice(x - 1, x + 1)), (255, 206, 92, 255))
    S.paste(Image.fromarray(o), (f * W, 2 * H))
S.save("assets/pixel-art/fx/fx-laser.png"); g = Image.new("RGBA", S.size, (70, 66, 74, 255)); g.alpha_composite(S); g.resize((W * N * 3, H * 9), 0).convert("RGB").save("/tmp/city/ls.png")
