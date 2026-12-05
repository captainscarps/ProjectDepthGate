"""Portas laterais (paredes verticais) p216.238 — vista de cima: a porta é uma faixa estreita e comprida entre dois
batentes de pedra, como a parede vista de cima. 4 opções 128 px por estilo → scripts/art-src/portas/<estilo>/lado-<n>.png
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_portas_lado.py [estilo…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE = os.path.join(ROOT, "scripts/art-src/portas")
STY = ("top-down view from above of a closed door set in a thick dungeon wall that runs vertically (north to south), "
       "the door is a long narrow vertical slab seen from above filling the gap between two square stone door posts, one post at the top "
       "and one at the bottom, tall thin vertical object about one quarter as wide as tall, centered, "
       "pixel art for a top-down dark fantasy action RPG, clean dark outline, soft top-left light, isolated on transparent background")
EST = {"ruinas": "old dark wooden planks with rusty iron bands, mossy weathered stone posts with small roots",
       "catacumbas": "rusted wrought iron bars, dark carved stone posts with a small skull",
       "fortaleza": "dark oak reinforced with riveted steel plates, massive grey stone block posts",
       "glacial": "frozen pale blue wood with frost and ice crystals, icy grey stone posts with icicles",
       "portao": "spiked iron portcullis bars, massive dark stone posts with torch brackets"}
STY2 = ("a single tall thin vertical object seen from above in a top-down RPG: a square stone cap block at the top end, a square stone cap block "
        "at the bottom end, and one long narrow vertical door slab connecting them, about one fifth as wide as tall, centered, pixel art, clean dark outline, "
        "isolated on transparent background")
EST2 = {"fortaleza": "the slab is dark oak reinforced with riveted steel bands, grey stone block caps",
        "glacial": "the slab is frozen pale blue wood covered in frost, icy grey stone caps with small icicles"}
def gera2(k):
    D = os.path.join(BASE, k)
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": EST2[k] + ", " + STY2, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"lado2-{i}.png"))
    return k + " ok"
def gera(k):
    D = os.path.join(BASE, k)
    if os.path.exists(os.path.join(D, "lado-0.png")): return k + " já existe"
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": EST[k] + ", " + STY, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"lado-{i}.png"))
    return k + " ok"
if __name__ == "__main__":
    if sys.argv[1:2] == ["v2"]:
        with ThreadPoolExecutor(2) as ex:
            for r in ex.map(gera2, list(EST2)): print(r, flush=True)
        sys.exit()
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(gera, sys.argv[1:] or list(EST)): print(r, flush=True)
