#!/usr/bin/env python3
"""Cthulhu de perfil (p216.383): o sprite antigo era de frente e simétrico (parecia lutar de costas). Redesenha o quadro de repouso
(scripts/art-src/cthulhu2/orig-sheet.png, linha 2 coluna 1) no PixelLab (create-image-pixflux, 256×256, init_image, vista lateral)
→ scripts/art-src/cthulhu2/base-<i>.png (opções). Escolha uma, copie como src.png e rode scripts/gerar_cthulhu2.py.
Uso: PIXELLAB_API_KEY=$(cat ~/.depthgate-keys/.pxl) python3 scripts/gerar_cthulhu2_base.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(ROOT, "scripts/art-src/cthulhu2")
c = Image.open(os.path.join(S, "orig-sheet.png")).convert("RGBA").crop((0, 256, 256, 512))
D = ("Cthulhu boss, huge winged cosmic horror with an octopus-like head of writhing tentacles, glowing red eyes, olive-green scaly muscular body, long clawed hands, "
     "large bat wings with purple-pink membranes, strict side profile view, the whole body turned to face right, head in profile with the tentacles hanging forward to the right, one arm forward, near wing spread behind, hunched menacing, full body, highly detailed pixel art, dark fantasy")
for i in range(2):
    r = images_of(job(post("/create-image-pixflux", {"description": D, "image_size": {"width": 256, "height": 256}, "no_background": True, **({"init_image": b64(c), "init_image_strength": [150, 80][i]} if i < 2 else {}), "view": "side", "direction": "east"})))
    r[0].save(os.path.join(S, f"base-{i}.png")); print("base", i, r[0].size, flush=True)
