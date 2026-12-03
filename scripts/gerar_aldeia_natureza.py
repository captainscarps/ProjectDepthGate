"""Natureza da Aldeia da Mata (p216.204) — árvores amazônicas, palmeiras, plantas, margem do rio, vitórias-régias e pedras.
PixelLab generate-image-v2 (128 px, 4 variações por pedido) com a oca da aldeia como referência de estilo.
Saída: scripts/art-src/aldeia-natureza/<nome>-<0..3>.png (pula o que já existe).
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_aldeia_natureza.py [nome…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/aldeia-natureza"); os.makedirs(D, exist_ok=True)
REF = Image.open(os.path.join(ROOT, "scripts/art-src/aldeia/oca-a.png")).convert("RGBA")
V = "pixel art game asset, 3/4 top-down RPG view, rich saturated tropical colors, clean dark outline, soft top-left light, isolated on transparent background"
A = {
 "sumauma": "a giant Amazon rainforest sumauma kapok tree with huge wavy buttress roots, thick grey trunk with vines and moss, wide lush layered dark green canopy",
 "palmeira": "a tall slender acai palm tree cluster from the Amazon, thin curved trunks, feathery green fronds with hanging bunches of dark purple acai berries",
 "bananeira": "a lush tropical banana plant clump with huge broad bright green leaves, a few torn leaves and a hanging bunch of green bananas",
 "margem": "a riverbank clump of tall green reeds, cattails and ferns growing from wet mud, for the edge of a jungle river",
 "vitoria": "giant Amazon water lily pads (victoria regia) floating flat, round green pads with raised rims and one big pink and white flower, seen from above",
 "pedras": "a group of smooth mossy wet river stones, grey and dark green moss, a little water sheen",
}
want = sys.argv[1:]
for k, desc in A.items():
    if want and k not in want: continue
    if os.path.exists(os.path.join(D, k + "-0.png")): continue
    body = {"description": desc + ", " + V, "image_size": {"width": 128, "height": 128}, "no_background": True,
            "reference_images": [{"image": b64(REF), "size": {"width": REF.width, "height": REF.height}, "usage_description": "art style reference only (same pixel art style, palette and shading), not the subject"}]}
    for i, im in enumerate(images_of(job(post("/generate-image-v2", body)))): im.save(os.path.join(D, f"{k}-{i}.png"))
    print(k, flush=True)
