#!/usr/bin/env python3
"""Móveis do interior da cabana do Lago Sereno, vistos de frente e de cima (perspectiva de RPG clássico) — PixelLab pixflux.
Saída: scripts/art-src/cabana/<peça>-<semente>.png. Uso: PIXELLAB_API_KEY=… python3 scripts/gerar_cabana_interior.py [peça…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ThreadPoolExecutor
from pixellab_api import post, job, images_of, balance
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art-src/cabana")
E = ("16-bit JRPG interior furniture sprite, strict front view facing the camera with the top surface visible from above, perfectly straight and symmetrical, no diagonal angle, "
     "rustic log cabin style, warm dark wood, clean dark outline, pixel art")
P = {   # peça: (largura, altura, descrição, sementes)
 "cama": (80, 96, "a rustic wooden double bed seen from the foot end, tall log headboard at the top, two white pillows side by side, white folded sheet, dark green wool blanket, wooden footboard at the bottom", (1, 2)),
 "armario": (64, 80, "a rustic two-door wooden wardrobe with iron handles", (1,)),
 "criado": (40, 48, "a small wooden nightstand with a lit candle on top", (1,)),
 "bau": (56, 48, "a closed wooden chest with iron bands", (1,)),
 "lareira": (96, 112, "a stone cabin fireplace with a burning log fire inside, thick wooden mantel shelf, stone chimney going up", (1, 2)),
 "fogao": (72, 72, "a kitchen counter of wood with a cutting board, bread, a knife and a clay pot on top", (1,)),
 "despensa": (64, 80, "wooden kitchen shelves with jars, clay pots, cheese and hanging dried herbs", (1,)),
 "mesa": (112, 80, "a long rustic wooden dining table with two plates, mugs and a loaf of bread on it", (1,)),
 "estante": (64, 96, "a tall wooden bookcase completely filled with colorful old magic books", (1, 2)),
 "livros": (48, 40, "a messy pile of old magic books stacked on the floor, one open", (1, 2)),
 "escrivaninha": (88, 72, "a wizard's wooden desk with an open spellbook, scrolls, a purple crystal, an ink bottle with a quill and a lit candle", (1,)),
 "arco": (112, 128, "an ancient stone portal archway frame with glowing blue runes carved on the stones, standing on two stone steps, the opening of the arch is completely empty and flat black", (1, 2, 3)),
 "suporte": (80, 72, "a wooden weapon rack stand holding swords, axes and spears upright in a row", (1, 2)),
 "arcos": (72, 64, "a wooden stand holding two bows and a quiver full of arrows", (1,)),
 "manequim": (56, 80, "a straw training dummy on a wooden post with arms spread and a red target painted on the chest", (1,)),
 "alvo": (56, 64, "a round straw archery target on a wooden tripod with three arrows stuck in it", (1,)),
}
def um(a):
    n, s = a; w, h, d, _ = P[n]; dst = os.path.join(O, f"{n}-{s}.png")
    if os.path.exists(dst): return
    L = images_of(job(post("/create-image-pixflux", {"description": d + ", " + E, "negative_description": "isometric, diagonal, 3/4 rotated, perspective tilt, floor, wall, background, shadow", "image_size": {"width": w, "height": h},
        "no_background": True, "view": "high top-down", "direction": "south", "seed": s})))
    L[0].convert("RGBA").save(dst); print(n, s, flush=True)
if __name__ == "__main__":
    a = balance()["subscription"]["generations"]
    with ThreadPoolExecutor(4) as ex: list(ex.map(um, [(n, s) for n in (sys.argv[1:] or P) for s in P[n][3]]))
    n = balance()["subscription"]["generations"]; print("custo", a - n, "saldo", n)
