"""Efeitos das habilidades novas do Capitão Scarps (p216.327) — PixelLab generate-image-v2: barril de pólvora, bala de
canhão, âncora (para o Redemoinho). Saída: assets/pixel-art/characters/scarps-fx-<nome>.png.
Uso: python3 scripts/gerar_scarps_fx.py"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
from PIL import Image
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/scarps2/fx"); os.makedirs(D, exist_ok=True); OUT = os.path.join(ROOT, "assets/pixel-art/characters")
ST = ", pixel art game sprite, dark outline, transparent background, top-down game view"
I = {"barril": ("a small wooden gunpowder barrel with iron hoops and a short lit fuse on top", 48, 34),
     "bala": ("a round black iron cannonball with a small highlight", 32, 18),
     "ancora": ("a heavy black iron ship anchor with a ring and a short chain, lying flat, seen from above", 64, 52)}
def one(k):
    p = os.path.join(D, k + ".png")
    if not os.path.exists(p):
        d, z, _ = I[k]; images_of(job(post("/generate-image-v2", {"description": d + ST, "image_size": {"width": z, "height": z}, "no_background": True})))[0].save(p)
    im = Image.open(p).convert("RGBA"); im = im.crop(im.getchannel("A").getbbox()); t = I[k][2]
    s = t / max(im.size); im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    a = np.array(im); a[..., 3] = np.where(a[..., 3] >= 110, 255, 0); a[a[..., 3] == 0] = 0; Image.fromarray(a).save(os.path.join(OUT, f"scarps-fx-{k}.png")); return k
if __name__ == "__main__":
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(one, I): print(r, flush=True)
