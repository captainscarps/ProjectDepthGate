"""Ícones das habilidades do Capitão Scarps (p216.317) — PixelLab generate-image-v2 32×32 (24×24 no jogo).
Saída: scripts/art-src/scarps/icones/<nome>.png → assets/pixel-art/ui/icon-scarps-<nome>.png (build no fim).
Uso: python3 scripts/gerar_scarps_icones.py"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
from PIL import Image
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/scarps/icones"); os.makedirs(D, exist_ok=True); UI = os.path.join(ROOT, "assets/pixel-art/ui")
ST = ", single game ability icon, pixel art, dark outline, pirate theme, transparent background"
I = {"ancora": "a heavy black iron ship anchor striking down with an orange impact burst", "grito": "a roaring pirate skull with a red bandana and sound waves",
     "casco": "a round wooden ship hull shield reinforced with iron bands", "arrastao": "an iron anchor dragged forward leaving a trail of sparks",
     "corrente": "an iron anchor spinning on a chain in a circle", "furia": "a red flaming anchor with crossed cutlasses",
     "rum": "a bottle of red rum with a burning fury flame"}
def one(k):
    p = os.path.join(D, k + ".png")
    if os.path.exists(p): return k + " já existe"
    images_of(job(post("/generate-image-v2", {"description": I[k] + ST, "image_size": {"width": 32, "height": 32}, "no_background": True})))[0].save(p); return k
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(one, I): print(r, flush=True)
for f in os.listdir(D):
    im = Image.open(os.path.join(D, f)).convert("RGBA"); im = im.crop(im.getchannel("A").getbbox())
    s = 22 / max(im.size); im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    a = np.array(im); a[..., 3] = np.where(a[..., 3] >= 110, 255, 0); a[a[..., 3] == 0] = 0; im = Image.fromarray(a)
    c = Image.new("RGBA", (24, 24)); c.alpha_composite(im, ((24 - im.width) // 2, (24 - im.height) // 2)); c.save(os.path.join(UI, "icon-scarps-" + f))
