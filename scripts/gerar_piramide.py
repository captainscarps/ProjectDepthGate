"""Pirâmide do Deserto Esquecido (p216.396) — PixelLab generate-image-v2: vista de FRENTE e SEM porta (pedido do Rafael).
Saída: scripts/art-src/piramide/f<n>-<i>.png. O recorte e a sombra saem de scripts/build_piramide.py.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_piramide.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/piramide"); os.makedirs(D, exist_ok=True)
REF = Image.open(os.path.join(ROOT, "assets/pixel-art/newmaps/ds-estatua.png")).convert("RGBA")
V = ("detailed pixel art game asset for a top-down RPG, clean thin dark brown outline, warm sandstone palette, perfectly symmetrical isosceles triangle silhouette, "
     "straight frontal view, only the single front face is visible, horizontal straight base, solid wall of blocks with NO door, NO entrance, NO stairs, NO windows, NO pillars, "
     "no ground, no cast shadow, isolated on transparent background, whole pyramid visible with margin on all sides")
A = [
 "a huge ancient Egyptian pyramid seen exactly from the front, many thin horizontal courses of small weathered sandstone blocks, cracks, chipped and missing stones, small golden capstone at the top, light from the upper left with the right side slightly darker, blown sand along the base",
 "an ancient Egyptian pyramid, flat front elevation, stepped rows of eroded sandstone bricks with varied tones, deep cracks, a few faint worn hieroglyph bands carved in the stone, golden capstone, sand drifts at the two lower corners",
]
for n, d in enumerate(A):
    r = images_of(job(post("/generate-image-v2", {"description": d + ", " + V, "image_size": {"width": 400, "height": 300}, "no_background": True,
        "reference_images": [{"image": b64(REF), "size": {"width": REF.width, "height": REF.height}, "usage_description": "art style reference only (same stone colors, outline and shading), not the subject"}]})))
    for i, im in enumerate(r): im.save(os.path.join(D, f"f{n}-{i}.png")); print(n, i, im.size, flush=True)
