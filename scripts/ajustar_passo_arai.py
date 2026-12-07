#!/usr/bin/env python3
"""Passo da Araí mais fluido (p216.261). Nas linhas de andar de frente (0) e de costas na diagonal (1) da folha de
direções, os 8 quadros gerados não tinham passo uniforme: pares quase iguais (ela "parava") seguidos de saltos, e na
linha 1 os dois últimos quadros seguravam a lança de outro jeito. Ficam só os quadros com passo regular (escolhidos pela
diferença entre quadros vizinhos, incluindo a volta do ciclo), nas primeiras colunas; o jogo usa n quadros nessa linha
(hero-dirs.js, __HDIRS.shaman.n) e alonga o passo de cada quadro para o ciclo continuar cobrindo a mesma distância.
Roda uma vez (marca em scripts/art-src/arai-passo.json). Uso: python3 scripts/ajustar_passo_arai.py"""
import os, json
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(ROOT, "assets/pixel-art/characters"); MARK = os.path.join(ROOT, "scripts/art-src/arai-passo.json")
ESC = {0: (1, 2, 3, 5, 7), 1: (0, 1, 3, 4, 5)}          # índices dos quadros de andar (coluna = índice + 1)
done = json.load(open(MARK)) if os.path.exists(MARK) else {}
for f in ("shaman-pack-dirs.png", "shaman-penas-dirs.png"):
    if done.get(f): continue
    a = np.array(Image.open(os.path.join(C, f)).convert("RGBA"))
    for r, sel in ESC.items():
        fr = [a[r * 128:(r + 1) * 128, (i + 1) * 128:(i + 2) * 128].copy() for i in range(8)]
        for k in range(8): a[r * 128:(r + 1) * 128, (k + 1) * 128:(k + 2) * 128] = fr[sel[k]] if k < len(sel) else fr[sel[k % len(sel)]]
    Image.fromarray(a).save(os.path.join(C, f), optimize=True); done[f] = 1; print("ok", f)
json.dump(done, open(MARK, "w"))
