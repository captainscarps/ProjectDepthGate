#!/usr/bin/env python3
"""Peças medievais da loja (conceito Sarah, p216.376) — PixelLab generate-ui-v2 / generate-image-v2, sem referência (carvalho com ferro, pergaminho, lacre de cera).
Saída: scripts/art-src/loja-med/<nome>.png.  Uso: python3 scripts/gerar_loja_med.py [nome…]   (chave: PIXELLAB_API_KEY)"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, balance
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/loja-med")
PAL = "dark oak wood, wrought iron, aged parchment, antique gold"
UI = {
 "moldura": ("large empty medieval shop window panel: dark oak planks with riveted wrought iron bands along the border, heavy iron corner brackets with small gold studs, plain empty dark wooden center, pixel art", 256, 256),
 "carta": ("empty medieval item card: a piece of aged parchment with torn uneven edges pinned with a small iron nail, plain empty center, pixel art", 96, 96),
 "carta-sel": ("empty medieval item card selected: aged parchment with torn edges, glowing gold outline around it, iron nail, plain empty center, pixel art", 96, 96),
 "detalhe": ("tall empty rolled parchment scroll: aged parchment sheet with wooden rolls and rounded ends at the top and bottom, plain empty center, pixel art", 128, 192),
 "botao": ("wide empty medieval button: oak wood plank plate with an iron border, rivets at both ends and thin gold inlay, no text, pixel art", 192, 56),
 "placa": ("empty hanging wooden shop sign board with two iron chains going up, carved dark oak with gold trim, plain empty center, no text, pixel art", 192, 64),
 "fala": ("wide empty stone plaque dialogue box: grey stone bricks with a riveted iron frame and iron corner brackets, plain empty dark center, pixel art", 256, 96),
 "lacre": ("round red wax seal stamped with a small crest, glossy, pixel art", 32, 32),
}
IC = {"i-vida": "a round glass potion flask with a cork, red liquid, sparkle", "i-escudo": "a round glass potion flask with a cork, golden glowing liquid",
      "i-furia": "a round glass potion flask with a cork, orange fiery liquid", "i-arcana": "a round glass potion flask with a cork, deep blue magical liquid"}
ICON = "single game item icon, pixel art, dark outline, warm colours, transparent background"
def one(n):
    p = os.path.join(D, n + ".png")
    if os.path.exists(p): return n + " já existe"
    if n in UI:
        d, w, h = UI[n]; images_of(job(post("/generate-ui-v2", {"description": d, "image_size": {"width": w, "height": h}, "no_background": True, "color_palette": PAL, "seed": 7})))[0].save(p)
    else:
        images_of(job(post("/generate-image-v2", {"description": IC[n] + ", " + ICON, "image_size": {"width": 32, "height": 32}, "no_background": True, "seed": 7})))[0].save(p)
    return n
if __name__ == "__main__":
    a = balance()["subscription"]["generations"]; w = sys.argv[1:] or list(UI) + list(IC)
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(one, w): print(r, flush=True)
    print("custo", a - balance()["subscription"]["generations"], flush=True)
