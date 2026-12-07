#!/usr/bin/env python3
"""Peças dos desafios (p216.260): escolhe uma opção de cada (scripts/art-src/desafios/<peça>-<n>.png), recorta, reduz
para o tamanho de jogo e grava assets/pixel-art/puzzles/pzn-<textura>.png — uma por textura antiga (pz-*), que o jogo
troca na hora (relicario.js). Pilares: a runa azul é recolorida para a cor de cada pilar; placa acesa: anel dourado
brilhando. Uso: python3 scripts/build_pecas_desafio.py"""
import os, colorsys
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "scripts/art-src/desafios"); O = os.path.join(ROOT, "assets/pixel-art/puzzles")
ESC = {"braseiro": 1, "espelho": 0, "pilar": 2, "placa": 0, "pedra": 0, "plaqueta": 0, "poste": 0, "reinicio": 0}
ALT = {"braseiro": 40, "espelho": 56, "pilar": 60, "placa": 30, "pedra": 46, "plaqueta": 40, "poste": 38, "reinicio": 36}   # altura em jogo
def peca(k):
    im = Image.open(os.path.join(A, f"{k}-{ESC[k]}.png")).convert("RGBA"); a = np.array(im)
    ys, xs = np.nonzero(a[..., 3] > 30); im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    h = ALT[k]; w = max(1, round(im.width * h / im.height)); im = im.resize((w, h), Image.LANCZOS)
    a = np.array(im); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return a
def save(a, key): Image.fromarray(a).save(os.path.join(O, f"pzn-{key}.png"), optimize=True); print(key, a.shape[1], a.shape[0])
save(peca("braseiro"), "brazier"); e = peca("espelho"); save(e, "mirror-a"); save(e[:, ::-1].copy(), "mirror-b")
for k, key in (("pedra", "stone"), ("plaqueta", "plaque"), ("poste", "post"), ("reinicio", "reset")): save(peca(k), key)
p = peca("placa"); save(p, "plate")
on = p.astype(np.float32); r, g, b = on[..., 0], on[..., 1], on[..., 2]; ouro = (r > g + 15) & (g > b + 10) & (r > 120)
on[ouro, 0] = 255; on[ouro, 1] = np.minimum(255, g[ouro] * 1.25 + 40); on[ouro, 2] = np.minimum(255, b[ouro] + 90); save(on.astype(np.uint8), "plate-on")
pl = peca("pilar"); f = pl.astype(np.float32) / 255; brilho = (f[..., 2] > f[..., 0] + .25) & (f[..., 2] > .55)   # runa azul acesa
for k, col in enumerate([0x7fefff, 0xc896ff, 0xffd26a, 0x8aeea6]):
    q = pl.copy(); hh, ss, _ = colorsys.rgb_to_hsv(((col >> 16) & 255) / 255, ((col >> 8) & 255) / 255, (col & 255) / 255)
    for y, x in zip(*np.nonzero(brilho)):
        _, s0, v0 = colorsys.rgb_to_hsv(*f[y, x, :3]); rr, gg, bb = colorsys.hsv_to_rgb(hh, min(1, s0 * (ss / .5) if ss else 0), v0)
        q[y, x, :3] = [int(rr * 255), int(gg * 255), int(bb * 255)]
    save(q, f"pillar-{k}")
