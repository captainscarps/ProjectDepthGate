#!/usr/bin/env python3
"""Castelo de Valdrak (p216.246): recorta as peças geradas (scripts/gerar_valdrak.py) e grava
assets/pixel-art/valdrak/vd-<peça>.png (alfa duro, sem margem, no tamanho do jogo). As veias de corrupção não usam
estas peças (as do PixelLab saíram como manchas rosas): são desenhadas pelo jogo (valdrak.js)."""
import os
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/valdrak/pecas"); OUT = os.path.join(ROOT, "assets/pixel-art/valdrak"); os.makedirs(OUT, exist_ok=True)
USAR = ["olho", "tentaculo1", "rei_caido", "barraca1", "barraca2", "frutas", "bandeirolas", "lanternas", "mesa_virada", "estandarte",
        "tenda", "fogueira", "trouxas", "carroca", "banquete", "cadeira", "louca", "tapecaria",
        "tentaculo_g1", "caixotes", "barril", "banca", "carrinho", "bandeirola_g", "toldo", "lanterna_g"]
for k in USAR:
    a = np.array(Image.open(os.path.join(SRC, k + ".png")).convert("RGBA")); a[..., 3] = np.where(a[..., 3] > 110, 255, 0)
    im = Image.fromarray(a); im = im.crop(im.getbbox()); im.save(os.path.join(OUT, f"vd-{k}.png"), optimize=True); print(k, im.size)
