#!/usr/bin/env python3
"""Trilha da Aldeia da Mata, ponta de cima (Profundezas Amazônicas, p216.266).
Depois da p216.265 (suavizar_trilha_aldeia.py) o trecho vertical da trilha ainda terminava cortado reto no capim,
um pouco abaixo da clareira de terra da aldeia. Aqui a trilha continua numa curva suave até a clareira e se desfaz na
terra dela: a textura vem do próprio trecho vertical (copiada ao longo da curva), com a mesma borda ondulada, a faixa
de terra mais escura na beira e a transição para o capim. Na entrada da clareira a trilha some aos poucos.
Guarda os blocos originais em scripts/art-src/bqb-trilha2-orig/ na 1ª vez e sempre parte deles (pode rodar de novo).
Uso: python3 scripts/suavizar_trilha_aldeia2.py"""
import os, shutil
import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NM = os.path.join(ROOT, "assets/pixel-art/newmaps"); OR = os.path.join(ROOT, "scripts/art-src/bqb-trilha2-orig"); os.makedirs(OR, exist_ok=True)
Z = 512; TILES = [(x, y) for x in (4, 5) for y in (0, 1)]; X0 = 4 * Z
for x, y in TILES:
    o = os.path.join(OR, f"bqb-{x}-{y}.png"); os.path.exists(o) or shutil.copy(os.path.join(NM, f"bqb-{x}-{y}.png"), o)
ims = {(x, y): np.array(Image.open(os.path.join(OR, f"bqb-{x}-{y}.png")).convert("RGB")) for x, y in TILES}
H, W = 2 * Z, 2 * Z
A = np.zeros((H, W, 3), np.float32)
for (x, y), im in ims.items(): A[y * Z:y * Z + im.shape[0], (x - 4) * Z:(x - 4) * Z + im.shape[1]] = im
src = A.copy()

# curva (coordenadas do mapa inteiro): sai de dentro do trecho vertical e entra na clareira da aldeia
P0, P1, P2 = np.array([2513.0, 560.0]), np.array([2513.0, 400.0]), np.array([2622.0, 352.0])
CX, CY, RX, RY = 2738.0, 400.0, 200.0, 150.0          # clareira de terra (elipse aproximada)
t = np.linspace(0, 1, 400)[:, None]
C = (1 - t) ** 2 * P0 + 2 * (1 - t) * t * P1 + t ** 2 * P2
C[:, 0] -= X0
seg = np.hypot(*np.diff(C, axis=0).T); S = np.concatenate([[0], np.cumsum(seg)])   # comprimento ao longo da curva

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
# para cada pixel: distância até a curva, posição ao longo dela (s) e lado (deslocamento perpendicular)
box = (xx > C[:, 0].min() - 60) & (xx < C[:, 0].max() + 60) & (yy > C[:, 1].min() - 60) & (yy < C[:, 1].max() + 60)
py, px = yy[box], xx[box]
D = np.full(py.shape, 1e9, np.float32); Sx = np.zeros_like(D); Pp = np.zeros_like(D)
for k in range(len(C) - 1):
    a, b = C[k], C[k + 1]; v = b - a; L = (v ** 2).sum()
    u = np.clip(((px - a[0]) * v[0] + (py - a[1]) * v[1]) / L, 0, 1)
    qx, qy = a[0] + u * v[0], a[1] + u * v[1]; d = np.hypot(px - qx, py - qy)
    m = d < D; D[m] = d[m]; Sx[m] = S[k] + u[m] * np.sqrt(L)
    Pp[m] = ((px - a[0]) * v[1] - (py - a[1]) * v[0])[m] / np.sqrt(L)

rng = np.random.default_rng(11); nz = ndimage.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 7); nz = nz / nz.std()
HW = 21.5
R = HW + nz[box] * 3.2
e = R - D
# textura: copia do trecho vertical já pronto (x 2513 ± largura, y 640…900), ao longo da curva
ty = (640 + (Sx % 250)).astype(int); tx = np.clip(2513 - X0 + np.clip(Pp, -HW + 2, HW - 2), 0, W - 1).astype(int)
tex = src[ty, tx]
# some aos poucos ao entrar na clareira
inC = ((px + X0 - CX) / RX) ** 2 + ((py - CY) / RY) ** 2
fade = np.clip((inC - 0.55) / 0.45, 0, 1)            # 1 fora da clareira, 0 já dentro da terra dela
fade = np.minimum(fade, np.clip(Sx / 30, 0, 1) * 0 + 1)
inside = e > 0
out = A[box].copy()
al = (inside * fade)[:, None]
col = tex.copy()
rim = inside & (e < 4.5); col[rim] = col[rim] * (0.78 + 0.05 * e[rim])[:, None]
out = out * (1 - al) + col * al
soft = (e > -2.5) & (e <= 0); out[soft] = out[soft] * (1 - 0.12 * fade[soft])[:, None]
A[box] = out
res = np.clip(A, 0, 255).astype(np.uint8)
for (x, y), im in ims.items():
    Image.fromarray(res[y * Z:y * Z + im.shape[0], (x - 4) * Z:(x - 4) * Z + im.shape[1]]).save(os.path.join(NM, f"bqb-{x}-{y}.png"), optimize=True)
print("ponta da trilha ligada à clareira")
