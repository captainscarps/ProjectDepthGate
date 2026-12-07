#!/usr/bin/env python3
"""Peças dos desafios (p216.260) — PixelLab generate-image-v2, 4 variações por pedido, mesmo estilo do Relicário
(scripts/art-src/relicario/base-0.png como referência de estilo). Saída: scripts/art-src/desafios/<peça>-<0..3>.png.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_pecas_desafio.py [peça…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64, balance
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/desafios"); os.makedirs(D, exist_ok=True)
REF = Image.open(os.path.join(ROOT, "scripts/art-src/relicario/base-0.png")).convert("RGBA")
V = ("pixel art game asset, 3/4 top-down dark fantasy RPG view, clean dark outline, soft top-left light, "
     "isolated on transparent background, centered, nothing else in the image")
A = {
 "braseiro": "an unlit ancient iron brazier: a wide round iron bowl full of dark cold coals and ash on three short curved iron legs, "
             "standing on a small round grey-blue stone base, a plain flat stone plate on the front of the base, no fire",
}
want = sys.argv[1:]; b0 = balance()["subscription"]["generations"]
for k, desc in A.items():
    if want and k not in want: continue
    if os.path.exists(os.path.join(D, k + "-0.png")): continue
    body = {"description": desc + ", " + V, "image_size": {"width": 128, "height": 128}, "no_background": True,
            "reference_images": [{"image": b64(REF), "size": {"width": REF.width, "height": REF.height},
                                  "usage_description": "art style reference only (same pixel art style, palette and stone texture), not the subject"}]}
    for i, im in enumerate(images_of(job(post("/generate-image-v2", body)))): im.save(os.path.join(D, f"{k}-{i}.png"))
    print(k, flush=True)
print("gasto", b0 - balance()["subscription"]["generations"])
