#!/usr/bin/env python3
"""Árvores de Eldervale e da Cidadela Glacial (PixelLab), desenhadas já no tamanho do jogo: copa estreita, tronco à mostra, sem ampliar.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_arvores.py <conjunto>…  → scripts/art-src/arvores/<conjunto>-<i>.png"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, balance
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art-src/arvores"); os.makedirs(D, exist_ok=True)
P = ", highly detailed 16-bit pixel art tree for a top-down fantasy RPG, slender natural proportions, the trunk clearly visible in the lower third with roots gripping the ground, airy layered crown made of many small leaf clusters with a few gaps showing branches, fine single-pixel leaf detail, crisp pixels, thin soft dark outline, natural muted colors, soft light from the upper left, one single tree per image, centered, full tree visible, no ground, no grass, no shadow, transparent background"
C = {
 "carvalho": (96, 128, "four different young oak trees with medium green leaves and brown bark, crown slightly wider than tall but narrow" + P),
 "olmo": (96, 128, "four different tall slim elm trees with an upright oval crown, fresh green leaves, grey-brown bark" + P),
 "betula": (96, 128, "four different elegant birch trees with thin white bark trunks with dark marks and light green delicate foliage" + P),
 "pinheiro": (96, 128, "four different slim tall fir trees, narrow conical crown with separated drooping branches, dark bluish green needles, visible thin trunk at the base" + P),
 "outono": (96, 128, "four different slender maple trees in early autumn, leaves in golden, amber and soft orange, brown bark" + P),
 "jovem": (64, 80, "four different small young leafy trees about half the size of an adult tree, thin trunk, small rounded airy crown, fresh green leaves" + P),
 "moita": (64, 48, "four different low wild forest bushes and ferns with fine detailed leaves, green, a few tiny white flowers on one of them, highly detailed 16-bit pixel art for a top-down fantasy RPG, crisp pixels, thin soft dark outline, muted natural colors, soft light from the upper left, one bush per image, centered, no ground, no shadow, transparent background"),
 "jovemN": (64, 80, "four different small young fir trees in winter about half the size of an adult tree, narrow cone, dark blue-green needles dusted with fresh snow" + P),
 "nevado": (96, 128, "four different slim tall fir trees in winter, narrow conical crown with separated branches, dark blue-green needles lightly dusted with fresh snow on top of each branch, visible thin trunk" + P),
}
def um(n):
    w, h, d = C[n]; L = images_of(job(post("/generate-image-v2", {"description": d, "image_size": {"width": w, "height": h}, "no_background": True})))
    for i, im in enumerate(L): im.save(f"{D}/{n}-{i}.png")
    return n, len(L), L[0].size
if __name__ == "__main__":
    a = balance()["subscription"]["generations"]
    with ThreadPoolExecutor(3) as x:
        for r in x.map(um, sys.argv[1:] or list(C)): print(r, flush=True)
    print("custo", round(a - balance()["subscription"]["generations"], 1), "restam", round(balance()["subscription"]["generations"]))
