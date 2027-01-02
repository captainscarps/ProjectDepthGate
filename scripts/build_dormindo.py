#!/usr/bin/env python3
"""Folha dos que dormem na taverna (hub/taverna/dorme.png/.json): tira os "z" desenhados, apara, e junta vela, caneca e o "z" do jogo. Fonte: scripts/gerar_dormindo.py."""
import json, os
import numpy as np
import scipy.ndimage as nd
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = R + "/scripts/art-src/taverna-dorme/"; OUT = R + "/assets/pixel-art/hub/taverna/dorme"
ESC = {"warrior": (2, 0), "berserker": (1, 0), "archer": (2, 1), "rogue": (2, 0), "mage": (2, 0), "druid": (2, 1), "shaman": (2, 0), "necromancer": (2, 1), "hunter": (3, 0), "fregues": (3, 0), "freguesa": (0, 0), "vela": (10, 0), "caneca": (17, 0)}   # variante, espelhado
F = {}
for n, (i, f) in ESC.items():
    a = np.array(Image.open(f"{D}{n}-{i}.png").convert("RGBA")); a[a[..., 3] < 110] = 0; a[..., 3][a[..., 3] > 0] = 255; l, k = nd.label(a[..., 3] > 0, np.ones((3, 3)))
    if k > 1: a[l != 1 + int(np.argmax(nd.sum(l > 0, l, range(1, k + 1))))] = 0
    im = Image.fromarray(a); im = im.crop(im.getbbox()); F[n] = im.transpose(Image.FLIP_LEFT_RIGHT) if f else im
z = np.zeros((13, 13, 4), np.uint8); z[1:12, 1:12] = (30, 24, 60, 255); cor = (122, 126, 214, 255)
z[2:5, 2:11] = cor; z[8:11, 2:11] = cor; z[2, 2:11] = (160, 164, 240, 255)
for k in range(4): z[5 + k - 1:5 + k + 1, 7 - k:10 - k] = cor
z[5:8, 1:3] = 0; z[5:8, 10:12] = 0; F["z"] = Image.fromarray(z)
W, x, y, rh, P = 512, 1, 1, 0, {}
for n in sorted(F, key=lambda n: -F[n].height):
    w, h = F[n].size
    if x + w + 1 > W: x, y, rh = 1, y + rh + 2, 0
    P[n] = (x, y, w, h); x += w + 2; rh = max(rh, h)
A = Image.new("RGBA", (W, y + rh + 1)); [A.paste(F[n], P[n][:2]) for n in F]; A.quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(OUT + ".png", optimize=True)
json.dump({"frames": {n: {"frame": {"x": x, "y": y, "w": w, "h": h}, "rotated": False, "trimmed": False, "spriteSourceSize": {"x": 0, "y": 0, "w": w, "h": h}, "sourceSize": {"w": w, "h": h}} for n, (x, y, w, h) in P.items()}, "meta": {"image": "dorme.png", "scale": "1", "size": {"w": W, "h": A.height}}}, open(OUT + ".json", "w"), separators=(",", ":"))
print({n: F[n].size for n in F}, A.size)
