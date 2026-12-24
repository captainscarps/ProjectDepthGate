"""Pirâmide do Deserto Esquecido (p216.395) — PixelLab generate-image-v2, com a estátua de Anúbis do mapa como referência de estilo.
Saída: scripts/art-src/piramide/p<n>-<i>.png. A sombra e o recorte final saem de scripts/build_piramide.py.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_piramide.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/piramide"); os.makedirs(D, exist_ok=True)
REF = Image.open(os.path.join(ROOT, "assets/pixel-art/newmaps/ds-estatua.png")).convert("RGBA")
V = ("detailed pixel art game asset for a top-down RPG, high three-quarter view, clean thin dark brown outline, warm sandstone palette, sunlight from the upper left, "
     "left face brightly lit and right face in deep shade, no ground, no cast shadow, isolated on transparent background, the whole building visible with margin")
A = [
 "a huge ancient Egyptian pyramid temple seen from the front corner, two visible faces, many thin weathered courses of sandstone blocks with cracks and missing stones, a small worn golden capstone, "
 "a monumental entrance portal at the bottom center with a dark doorway, carved hieroglyph lintel, winged sun disc and two pillars, a short stone stairway, sand drifts piled against the base",
 "a grand ancient Egyptian pyramid seen from the front, wide triangular silhouette, stepped rows of many small worn sandstone bricks, chipped edges and dark cracks, golden capstone, "
 "a carved temple gate with a dark doorway and hieroglyph frieze in the middle of the base, stairs, blown sand covering the lower corners",
]
for n, d in enumerate(A):
    r = images_of(job(post("/generate-image-v2", {"description": d + ", " + V, "image_size": {"width": 400, "height": 300}, "no_background": True,
        "reference_images": [{"image": b64(REF), "size": {"width": REF.width, "height": REF.height}, "usage_description": "art style reference only (same stone colors, outline and shading), not the subject"}]})))
    for i, im in enumerate(r): im.save(os.path.join(D, f"p{n}-{i}.png")); print(n, i, im.size, flush=True)
