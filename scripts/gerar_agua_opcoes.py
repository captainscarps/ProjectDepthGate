#!/usr/bin/env python3
"""Primeiros quadros da água da Maré no PixelLab (generate-image-v2, 128 px, 4 opções por pedido): scripts/art-src/agua/<peça>/opcoes-<0..3>.png.
Depois: scripts/gerar_agua_pixellab.py anima a opção escolhida. Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_agua_opcoes.py [peça…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE = os.path.join(ROOT, "scripts/art-src/agua")
STYLE = "detailed pixel art for a top-down dark fantasy action RPG, night storm, dark blue and teal palette, clean shading"
PECAS = {   # nome: (descrição, sem fundo?)
 "mar": ("seamless top-down texture of a violent stormy dark sea filling the whole image, rolling waves with white foam crests and streaks, no land, no border", False),
 "onda": ("top-down view of a long rolling stormy sea wave crest with white foam on its edge, dark teal water, seen from above", True),
 "redemoinho": ("top-down view of a big dark whirlpool vortex in the sea, water spiraling inward with white foam swirls, seen from above", True),
 "arrebentacao": ("top-down view of a large wave crashing on dark wet rocks, white spray and foam bursting, seen from above", True),
 "espuma-costa": ("top-down view of sea foam and small waves washing along a rocky shore edge, white foam lines, seen from above", False),
}
def um(k):
    D = os.path.join(BASE, k); os.makedirs(D, exist_ok=True)
    if os.path.exists(os.path.join(D, "opcoes-0.png")): return k + " já existe"
    d, nb = PECAS[k]
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": d + ", " + STYLE, "image_size": {"width": 128, "height": 128}, "no_background": nb})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    return k + " ok"
if __name__ == "__main__":
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(um, sys.argv[1:] or list(PECAS)): print(r, flush=True)
