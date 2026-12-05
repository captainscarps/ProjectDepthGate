"""Ruínas Antigas no estilo da referência (bosque morto com ruínas, riacho e portão) — p216.232.
Peças geradas no PixelLab (generate-image-v2, 128 px, 4 variações por pedido). Saída: scripts/art-src/ruinas/<peça>/opcoes-<0..3>.png.
A montagem do mapa é scripts/build_ruinas.py.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_ruinas.py [peça…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE = os.path.join(ROOT, "scripts/art-src/ruinas")
STYLE = ("detailed pixel art for a top-down dark fantasy action RPG, gloomy autumn colors, clean dark outline, rich shading, "
         "soft top-left light, isolated on transparent background")
PECAS = {
 "arvore": "a large dead twisted leafless tree with gnarled dark brown bark, curling bare branches and long hanging grey moss, thick roots, standing",
 "arvore-lanterna": "a dead twisted leafless tree with gnarled bark, a glowing old iron lantern and a small skull hanging from a branch, thick roots, standing",
 "muro": "a section of a crumbling old stone wall made of dark grey weathered blocks with moss, some blocks fallen, front view, wide",
 "arco": "an ancient crumbling stone archway ruin with dark grey blocks, hanging vines and moss, stone steps in front, lit candles on the steps, standing",
 "portao": "a wrought iron cemetery gate between two stone pillars, each pillar with a glowing iron lantern on top and a red banner with a gold fleur-de-lis hanging",
 "carroca": "an old broken wooden cart with a broken wheel, lying among red autumn leaves and a few mushrooms and an old skull, top-down slight angle",
 "plantas": "a small cluster of dark red autumn fern plants with withered leaves and a few red mushrooms, top-down slight angle",
 "ponte": "a small old wooden footbridge with planks and wooden posts with glowing lanterns on top, seen from above at a slight angle, horizontal",
}
def um(k):
    D = os.path.join(BASE, k); os.makedirs(D, exist_ok=True)
    if os.path.exists(os.path.join(D, "opcoes-0.png")): return k + " já existe"
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": PECAS[k] + ", " + STYLE, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    return k + " ok"
if __name__ == "__main__":
    with ThreadPoolExecutor(8) as ex:
        for r in ex.map(um, sys.argv[1:] or list(PECAS)): print(r, flush=True)
