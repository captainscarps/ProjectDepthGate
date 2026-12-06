#!/usr/bin/env python3
"""Celas do porão de Valdrak (p216.257): recorta da pintura (assets/pixel-art/valdrak/vd-s-celas.png) a grade da frente
das celas de cima — trilho de cima, barras, trilho de baixo e a porta aberta — numa peça à parte
(assets/pixel-art/valdrak/vd-s-celas-grade.png) que o jogo desenha NA FRENTE de quem está dentro da cela e atrás de quem
está no corredor. As barras são achadas pelo perfil das colunas (contorno escuro + miolo claro a cada ~16 px); o chão
entre elas fica transparente (vê-se o herói por entre as barras).
Uso: python3 scripts/build_celas_grade.py"""
import os
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "assets/pixel-art/valdrak/vd-s-celas.png"); X0, Y0 = 600, 0          # posição da camada no mundo
GX0, GX1, GY0, GY1 = 640, 1090, 184, 264                                                         # recorte (mundo)
im = np.array(Image.open(SRC).convert("RGBA"))
reg = im[GY0 - Y0:GY1 - Y0, GX0 - X0:GX1 - X0].copy(); lum = reg[..., :3].astype(float).mean(-1)
m = np.zeros(lum.shape, bool)
m[0:8] = True; m[64:72] = True                                     # trilhos (y 184–191 e 248–255)
prof = lum[12:60].mean(0)                                          # barras (y 196–243)
col = (prof > 48) | (prof < 30)
col = col | np.roll(col, 1) & (prof < 36) | np.roll(col, -1) & (prof < 36)
m[8:64, col] = True
d0, d1 = 712 - GX0, 744 - GX0                                      # porta aberta da cela da esquerda (desce até y 262)
chao = np.array([50, 29, 41]); door = np.abs(reg[:, d0:d1, :3].astype(float) - chao).sum(-1) > 40   # o que não é o chão de trás
m[:, d0:d1] |= door
m[72:, :] = False; m[72:, d0:d1] = door[72:]
reg[..., 3] = np.where(m, reg[..., 3], 0)
Image.fromarray(reg).save(os.path.join(ROOT, "assets/pixel-art/valdrak/vd-s-celas-grade.png"), optimize=True)
print("grade", reg.shape, int(m.sum()))
