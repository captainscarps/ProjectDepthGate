#!/usr/bin/env python3
"""Corta (pelo contorno) as peças do menu medieval geradas em scripts/art-src/loja-med → assets/pixel-art/ui/loja-med/ (usadas por loja-medieval.js)."""
import os
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(R, "scripts/art-src/loja-med"); O = os.path.join(R, "assets/pixel-art/ui/loja-med")
os.makedirs(O, exist_ok=True)
for n in ["moldura", "carta", "carta-sel", "detalhe", "botao", "placa", "fala", "lacre", "i-vida", "i-escudo", "i-furia", "i-arcana"]:
    im = Image.open(os.path.join(S, n + ".png")).convert("RGBA"); im = im.crop(im.getbbox()); im.save(os.path.join(O, n + ".png"), optimize=True); print(n, im.size)
