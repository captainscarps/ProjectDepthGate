"""Ilhas refeitas no estilo arquipélago tropical (p216.228) — peças geradas no PixelLab (generate-image-v2, 128 px, 4 variações
por pedido). Saída: scripts/art-src/ilhas/<peça>/opcoes-<0..3>.png. A montagem do mapa é scripts/build_ilhas.py.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_ilhas.py [peça…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE = os.path.join(ROOT, "scripts/art-src/ilhas")
STYLE = ("detailed pixel art for a top-down dark fantasy action RPG, vibrant tropical colors, clean dark outline, rich shading, "
         "soft top-left light, isolated on transparent background")
PECAS = {
 "penhasco": "a front-facing section of a tall rocky island cliff wall seen from slightly above, dark grey-brown layered rock with cracks, "
             "green moss and hanging vines on the top edge, wet darker rock at the bottom, wide rectangular wall segment filling the width",
 "rochas": "a cluster of mossy grey sea rocks sticking out of turquoise water with white sea foam splashing around their base, top-down view",
 "cais": "a weathered wooden pier dock seen from above at a slight angle, wooden plank deck with thick wooden posts and rope railings, "
         "a lantern on a post, a few barrels and crates on it",
 "barco": "a small old wooden rowboat with two oars floating on turquoise water, seen from above at a slight angle, ripples around it",
}
def um(k):
    D = os.path.join(BASE, k); os.makedirs(D, exist_ok=True)
    if os.path.exists(os.path.join(D, "opcoes-0.png")): return k + " já existe"
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": PECAS[k] + ", " + STYLE, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    return k + " ok"
if __name__ == "__main__":
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(um, sys.argv[1:] or list(PECAS)): print(r, flush=True)
