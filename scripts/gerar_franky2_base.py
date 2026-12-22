#!/usr/bin/env python3
"""Franky em alta resolução (p216.381): redesenha o modelo do Rafael (scripts/art-src/franky/q/walk-0.png, 110×152 px) no PixelLab (create-image-pixflux, 256×256, init_image)
→ scripts/art-src/franky2/base-<i>.png (opções). Escolha uma, copie como src.png e rode scripts/gerar_franky2.py.
Uso: PIXELLAB_API_KEY=$(cat ~/.depthgate-keys/.pxl) python3 scripts/gerar_franky2_base.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(ROOT, "scripts/art-src/franky2")
im = Image.open(os.path.join(ROOT, "scripts/art-src/franky/q/walk-0.png")).convert("RGBA"); k = 256 * .92 / im.height
im = im.resize((round(im.width * k), 235), Image.LANCZOS); c = Image.new("RGBA", (256, 256)); c.alpha_composite(im, ((256 - im.width) // 2, 256 - 235 - 6))
D = ("Frankenstein's monster boss, huge stitched green-skinned brute with a flat square head, messy purple hair, scars and stitches, glowing yellow eyes, "
     "tattered torn brown-orange long coat over a dark ragged shirt, dark pants, heavy brown boots, big clenched fists, hunched menacing three-quarter pose facing right, full body, highly detailed pixel art, dark fantasy")
for i in range(3):
    r = images_of(job(post("/create-image-pixflux", {"description": D, "image_size": {"width": 256, "height": 256}, "no_background": True, "init_image": b64(c), "init_image_strength": [880, 780, 680][i], "view": "side", "direction": "east"})))
    r[0].save(os.path.join(S, f"base-{i}.png")); print("base", i, r[0].size, flush=True)
