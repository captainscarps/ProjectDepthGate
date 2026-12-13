"""Barco do prólogo visto de cima (p216.324): um sprite só (arte do Rafael, scripts/art-src/barco/barco-topo-orig.png),
girado pelo código em qualquer ângulo — sem poses por direção. Tira o fundo preto (só o preto ligado à borda), recorta
e reduz para 216 px de comprimento (o jogo desenha com 0,45 de escala). Saída: assets/pixel-art/barco/barco-topo.png.
Uso: python3 scripts/build_barco_topo.py"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
im = Image.open(os.path.join(ROOT, "scripts/art-src/barco/barco-topo-orig.png")).convert("RGBA")
a = np.array(im); dark = a[..., :3].max(-1) < 22
lab, n = ndimage.label(dark); edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
bg = np.isin(lab, list(edge)); bg = ndimage.binary_dilation(bg, iterations=1) & (a[..., :3].max(-1) < 40)
a[..., 3] = np.where(bg, 0, 255); im = Image.fromarray(a); im = im.crop(im.getchannel("A").getbbox())
W = 216; im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
b = np.array(im); b[..., 3] = np.where(b[..., 3] >= 120, 255, 0); b[b[..., 3] == 0] = 0
Image.fromarray(b).save(os.path.join(ROOT, "assets/pixel-art/barco/barco-topo.png")); print(im.size)
