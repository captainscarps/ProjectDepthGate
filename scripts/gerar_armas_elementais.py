"""Ícones das armas elementais (PixelLab create-image-pro-flash, 80x80) → scripts/art-src/elementais/icones/<id>.png
Uso: python3 scripts/gerar_armas_elementais.py [id…]"""
import os, sys, json
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
from armas_elementais import ARMAS, desc_icone
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art-src/elementais/icones"); os.makedirs(D, exist_ok=True)
def one(k):
    p = os.path.join(D, k + ".png")
    if os.path.exists(p): return k, "ok"
    try:
        r = job(post("/create-image-pro-flash", {"description": desc_icone(k), "image_size": {"width": 80, "height": 80}, "no_background": True}))
        images_of(r)[0].save(p); return k, "novo"
    except SystemExit as e: return k, str(e)[:200]
if __name__ == "__main__":
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(one, sys.argv[1:] or list(ARMAS)): print(*r, flush=True)
