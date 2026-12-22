#!/usr/bin/env python3
"""Golem de Lava em 256 px (piloto de chefes HD, p216.381): refina o quadro idle atual (128 px → 256 px, init_image) no PixelLab
→ scripts/art-src/lava2/base-<i>.png. Escolha uma, copie como src.png e rode scripts/gerar_lava2.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(ROOT, "scripts/art-src/lava2")
im = Image.open(os.path.join(S, "old-idle0.png")).convert("RGBA")
D = ("a hulking lava golem boss made of cracked black volcanic rock plates, glowing orange molten magma seeping through the cracks, massive fists, smoke rising from its shoulders, "
     "glowing yellow eyes, full body, front three-quarter view, highly detailed pixel art, dark fantasy")
for i, st in enumerate([900, 800, 700]):
    r = images_of(job(post("/create-image-pixflux", {"description": D, "image_size": {"width": 256, "height": 256}, "no_background": True, "init_image": b64(im), "init_image_strength": st})))
    r[0].save(os.path.join(S, f"base-{i}.png")); print("base", i, r[0].size, flush=True)
