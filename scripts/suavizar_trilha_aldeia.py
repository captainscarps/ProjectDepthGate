#!/usr/bin/env python3
"""Trilha da Aldeia da Mata (Profundezas Amazônicas, p216.265): o caminho de terra até a aldeia (feito por
scripts/build_aldeia_mapa.py) era um retângulo reto com contorno escuro e canto em ângulo reto — destoava das outras
trilhas da fase (borda ondulada, cantos redondos). Aqui ele é refeito por cima do mapa assado: a borda segue a linha
do caminho com ondulação (ruído suave), cantos e pontas arredondados, o contorno escuro some (o chão/mata de fora é
espelhado por cima dele) e a borda ganha uma faixa de terra mais escura e suave, como nas outras trilhas.
Lê os blocos originais guardados em scripts/art-src/bqb-trilha-orig/ (guarda na 1ª vez). Uso: python3 scripts/suavizar_trilha_aldeia.py"""
import os, shutil
import numpy as np
from PIL import Image
from scipy import ndimage
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NM = os.path.join(ROOT, "assets/pixel-art/newmaps"); OR = os.path.join(ROOT, "scripts/art-src/bqb-trilha-orig"); os.makedirs(OR, exist_ok=True)
Z = 512; TILES = [(x, y) for x in (3, 4, 5) for y in (0, 1, 2)]
X0, Y0 = 3 * Z, 0
for x, y in TILES:
    o = os.path.join(OR, f"bqb-{x}-{y}.png"); os.path.exists(o) or shutil.copy(os.path.join(NM, f"bqb-{x}-{y}.png"), o)
ims = {(x, y): np.array(Image.open(os.path.join(OR, f"bqb-{x}-{y}.png")).convert("RGB")) for x, y in TILES}
H = max(y for _, y in TILES) * Z + ims[(3, 2)].shape[0]; W = 3 * Z
A = np.zeros((H, W, 3), np.float32)
for (x, y), im in ims.items(): A[y * Z:y * Z + im.shape[0], (x - 3) * Z:(x - 3) * Z + im.shape[1]] = im
# retângulos antigos (com o contorno) e a linha do caminho, em coordenadas desta janela
OLD = [(2483 - X0, 469, 2544 - X0, 1007), (2040 - X0, 944, 2544 - X0, 1007)]
POLY = [(2513 - X0, 486), (2513 - X0, 975), (2050 - X0, 975)]
HW = 21.5
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def dseg(p, q):
    px, py = p; qx, qy = q; vx, vy = qx - px, qy - py; L = vx * vx + vy * vy
    t = np.clip(((xx - px) * vx + (yy - py) * vy) / L, 0, 1); return np.hypot(xx - (px + t * vx), yy - (py + t * vy))
D = np.minimum(dseg(POLY[0], POLY[1]), dseg(POLY[1], POLY[2]))
rng = np.random.default_rng(5); nz = ndimage.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 7); nz = nz / nz.std()
R = HW + nz * 3.2                                     # raio com ondulação
old = np.zeros((H, W), bool)
for x0, y0, x1, y1 in OLD: old[y0:y1, x0:x1] = True
new = D < R
src = A.copy()
# 1) fora do caminho novo mas dentro do retângulo antigo: espelha o que está fora do retângulo antigo
dist_out = ndimage.distance_transform_edt(old)       # distância até sair do retângulo antigo
_, (iy, ix) = ndimage.distance_transform_edt(old, return_indices=True)
need = old & ~new
ty, tx = iy[need], ix[need]
gy, gx = np.gradient(dist_out)
# reflete para fora: ponto de saída + (saída - ponto) com pequeno desvio
ry = np.clip(2 * ty - yy[need].astype(int) + 9 * np.sign(ty - yy[need]), 0, H - 1).astype(int)
rx = np.clip(2 * tx - xx[need].astype(int) + 9 * np.sign(tx - xx[need]), 0, W - 1).astype(int)
A[need] = src[ry, rx]
# 2) caminho novo que passa do retângulo antigo (as ondas): textura de terra de dentro, espelhada para dentro
inner = np.zeros((H, W), bool)   # miolo de cada retângulo (sem o contorno escuro de nenhum deles, nem o do encontro)
for x0, y0, x1, y1 in OLD: inner[y0 + 9:y1 - 9, x0 + 9:x1 - 9] = True
for x0, y0, x1, y1 in OLD:
    for xa, ya, xb, yb in OLD:
        if (xa, ya) != (x0, y0): inner[max(y0, ya) - 2:min(y1, yb) + 2, max(x0, xa) - 2:min(x1, xb) + 2] &= ~((xx[max(y0, ya) - 2:min(y1, yb) + 2, max(x0, xa) - 2:min(x1, xb) + 2] > 0) & False)
jun = np.zeros((H, W), bool); jun[944:1008, 2481 - X0:2498 - X0] = True
inner &= ~jun
_, (jy, jx) = ndimage.distance_transform_edt(~inner, return_indices=True)
lumS = src.mean(-1); escuro = (lumS < ndimage.median_filter(lumS, 9) - 28) & old   # traço escuro do contorno antigo
grow = new & (~inner | escuro)
grow |= new & jun   # encontro das duas trilhas (contorno antigo do trecho vertical)
A[grow] = src[np.clip(2 * jy[grow] - yy[grow].astype(int), 0, H - 1).astype(int) * 0 + jy[grow], jx[grow]] * 0 + src[jy[grow], jx[grow]]
# textura um pouco variada nas ondas (não ficar uma cor só): pega um ponto de dentro deslocado pela linha
sh = (nz[grow] * 9).astype(int)
A[grow] = src[np.clip(jy[grow] + sh, 0, H - 1), np.clip(jx[grow] - sh, 0, W - 1)]
# 3) borda: terra mais escura e transição suave para o capim (2–3 px)
e = R - D
rim = (e > 0) & (e < 4.5)
A[rim] = A[rim] * (0.78 + 0.05 * e[rim][:, None])
soft = (e > -2.5) & (e <= 0)
A[soft] = A[soft] * 0.88
out = np.clip(A, 0, 255).astype(np.uint8)
for (x, y), im in ims.items():
    t = out[y * Z:y * Z + im.shape[0], (x - 3) * Z:(x - 3) * Z + im.shape[1]]
    Image.fromarray(t).save(os.path.join(NM, f"bqb-{x}-{y}.png"), optimize=True)
print("trilha suavizada")
