#!/usr/bin/env python3
"""Fundo da oficina do minijogo da forja (PixelLab). Uso: PIXELLAB_API_KEY=… python3 scripts/gerar_forja_oficina.py
Saída: scripts/art-src/forja/oficina-<n>.png (400×232); recorte final em build_forja_mini.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from pixellab_api import post, job, images_of, b64
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = os.path.join(R, "scripts/art-src/forja"); os.makedirs(O, exist_ok=True)
D = ("interior of a medieval blacksmith workshop seen straight from the front like a stage, wide empty flagstone floor across the whole lower third, back wall of dark rough stone blocks with heavy oak posts and beams, "
     "iron tongs, hammers and horseshoes hanging from a wooden rail, a rack with a few swords and round shields on the wall, a small arched window with night blue light, two iron lanterns with candle flames, "
     "no furnace, no anvil, no barrels, no people, no electric light, no modern objects, dark warm fantasy pixel art, crisp single pixel outlines, the room fills the whole picture edge to edge")
ref = Image.open(os.path.join(O, "fornalha.png")).convert("RGBA")
b = {"description": D, "image_size": {"width": 400, "height": 232}, "no_background": False,
     "reference_images": [{"image": b64(ref), "size": {"width": ref.width, "height": ref.height}, "usage_description": "art style reference only: same pixel density, outline, palette and shading; do not copy the furnace"}]}
for i, im in enumerate(images_of(job(post("/generate-image-v2", b)))): im.convert("RGB").save(f"{O}/oficina-{i}.png"); print(i, im.size)
