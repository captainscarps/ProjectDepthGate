#!/usr/bin/env python3
"""Monta assets/pixel-art/direcoes/<textura>.png (9×2: costas, frente; quadro 0 = parado) e a tabela __DIRD, a partir de art-src/direcoes.
Cada vista entra na MESMA altura visível e com o pé na MESMA linha do desenho de lado (medidas em art-src/direcoes/medidas.json)."""
import json, os, glob
import numpy as np
from PIL import Image
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = "scripts/art-src/direcoes/"; O = "assets/pixel-art/direcoes/"; os.makedirs(O, exist_ok=True)
M = json.load(open(D + "medidas.json")); TAB = {}
def vis(a): y = np.nonzero((a[..., 3] > 60).any(1))[0]; return (int(y[0]), int(y[-1]))
for f in sorted(glob.glob(D + "*-costas.png")):
    t = os.path.basename(f)[:-11]; g = D + t + "-frente.png"
    if not os.path.exists(g) or t not in M: continue
    w, h, y0, y1, fps, *esq = M[t]; o = Image.new("RGBA", (w * 9, h * 2))
    for j, p in enumerate((f, g)):
        im = Image.open(p).convert("RGBA"); q = im.height; F = [im.crop((i * q, 0, i * q + q, q)) for i in range(min(9, im.width // q))]; F += [F[-1]] * (9 - len(F)); a, b = vis(np.array(F[0])); s = (y1 - y0 + 1) / (b - a + 1); s = 1 if .96 < s < 1.04 else s
        P = [vis(np.array(x))[1] for x in F]
        for i, x in enumerate(F):
            pe = P[i] if abs(P[i] - b) > 3 else b        # tira o sobe-e-desce que o gerador às vezes põe no quadro inteiro
            z = x if s == 1 else x.resize((round(q * s), round(q * s)), Image.LANCZOS if s < 1 or h > 256 else Image.NEAREST); cx = (w - z.width) // 2; c = Image.new("RGBA", (w, h)); c.paste(z, (cx, y1 - round(pe * s)), z); n = np.array(c); n[..., 3] = np.where(n[..., 3] > 110, np.where(n[..., 3] > 215, 255, n[..., 3]), 0); o.paste(Image.fromarray(n), (i * w, j * h))
    o.quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(O + t + ".png", optimize=True); TAB[t] = [w, h, fps] + ([1] if esq and esq[0] else [])
open("scripts/source/direcoes-data.js", "w").write("const __DIRD = " + json.dumps(TAB, separators=(",", ":")) + ";\n"); print(len(TAB), "folhas")
