#!/usr/bin/env python3
"""Aldeia da Mata (p216.200) — peças apoiadas no chão. Fonte: scripts/art-src/aldeia/<obj>.png. Saída: assets/pixel-art/aldeia/.
Para não parecerem flutuando: (1) as últimas linhas da própria peça escurecem (sombra de contato: onde a palha toca o chão),
(2) a sombra no chão segue o CONTORNO da base da peça (não é uma faixa reta) e escapa só alguns pixels para baixo e para
a direita (luz vindo de cima à esquerda), mais forte junto da peça. A sombra genérica do jogo é tirada em curupira.js."""
import os
import numpy as np
from PIL import Image
from scipy import ndimage
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "scripts/art-src/aldeia"); O = os.path.join(ROOT, "assets/pixel-art/aldeia")
CFG = {"oca-a": (9, 5), "oca-b": (9, 5), "maloca": (9, 5), "jirau": (3, 3), "canoa": (3, 3), "rede": (3, 3), "fogueira": (3, 3)}   # (alcance da sombra, linhas de contato)
for k, (reach, contact) in CFG.items():
    a = np.array(Image.open(os.path.join(S, k + ".png")).convert("RGBA")).astype(float); h0, w0 = a.shape[:2]
    m = a[..., 3] >= 128; ys, xs = np.nonzero(m); base = ys.max()
    P = reach + 3; H, W = h0 + P, w0 + P
    out = np.zeros((H, W, 4)); out[:h0, :w0] = a
    # sombra de contato na própria peça: escurece as linhas de baixo de cada coluna
    for x in range(w0):
        col = np.nonzero(m[:, x])[0]
        if not len(col): continue
        yb = col.max()
        for d in range(contact):
            y = yb - d
            if y >= 0 and m[y, x]: out[y, x, :3] *= .4 + .6 * d / contact
    # sombra no chão: a silhueta da base (só a faixa de baixo) deslocada para baixo/direita e desfocada
    band = np.zeros((H, W), bool); low = m.copy(); low[:max(0, base - 10)] = False; band[:h0, :w0] = low
    sh = np.zeros((H, W))
    for d in range(1, reach + 1): sh = np.maximum(sh, np.roll(np.roll(band, d, 0), d // 2, 1) * (1 if d <= 3 else 1 - (d - 3) / (reach - 1)))
    sh = ndimage.gaussian_filter(sh, .7) * .95
    sh[np.pad(m, ((0, P), (0, P)))] = 0                      # só fora da peça
    alpha = np.clip(sh, 0, .76)                                # < 200: o jogo segue apoiando pela base da arte
    under = (out[..., 3] == 0) & (alpha > 0.02)
    out[under, :3] = [14, 18, 10]; out[under, 3] = alpha[under] * 255
    Image.fromarray(out.astype(np.uint8)).save(os.path.join(O, k + ".png"), optimize=True); print(k, (W, H))
