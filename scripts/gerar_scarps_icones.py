"""Ícones das habilidades, da árvore e das armas do Capitão Scarps (p216.317–318) — PixelLab generate-image-v2 32×32 (24×24 no jogo).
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
     "rum": "a bottle of red rum with a burning fury flame",
     # p216.318: armas do capitão e ícones da árvore dele
     "w-ancora": "a small black iron ship anchor weapon", "w-cutelo": "a curved pirate cutlass sword with brass guard",
     "w-gancho": "a sharp iron boarding hook on a short wooden handle", "w-arpao": "a whaling harpoon with barbed iron tip and rope",
     "w-dupla": "a double headed iron anchor with two flukes, heavy weapon", "w-machado": "a pirate boarding axe with a curved blade",
     "w-ouro": "a golden treasure anchor encrusted with red gems", "w-acorrentada": "an iron anchor attached to a long heavy chain",
     "papagaio": "a green and red pirate parrot head", "canhao": "a black ship cannon firing a cannonball with smoke",
     "leme": "a wooden ship steering wheel", "mare": "a dark blue ocean whirlpool wave",
     "lastro": "a heavy canvas ballast sandbag tied with rope",
     # p216.327: habilidades e passivas novas
     "barril": "a wooden gunpowder barrel with a lit fuse exploding in orange fire", "salva": "three black cannonballs falling from the sky onto a red target mark",
     "abordagem": "a pirate leaping down with an iron anchor smashing the ground, cracks and dust", "redemoinho": "an iron anchor whirling in a fast spinning circle with motion trails",
     "semarmadura": "a torn open white pirate shirt over a muscular tattooed chest with a red sash", "sede": "a red blood drop with a small pirate skull inside",
     "furia2": "a roaring bearded pirate face with a black eye patch, red rage aura"}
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
