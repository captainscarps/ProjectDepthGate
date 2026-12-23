#!/usr/bin/env python3
"""Heróis da campanha pegando água com balde — PixelLab. Mesmo processo de gerar_lenha_herois.py (mesma base e descrições), trocando a
vara por um balde. Saída em scripts/art-src/balde: <classe>-base.png e <classe>-agua.png (9 quadros de 256; o 0 é a base).
Montagem: build_balde_herois.py. Uso: PIXELLAB_API_KEY=… python3 scripts/gerar_balde_herois.py base|agua [classe…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from pixellab_api import post, job, images_of, b64, balance
from gerar_lenha_herois import SUBJ, canvas, ROOT, F
O = os.path.join(ROOT, "scripts/art-src/balde")
def base(c, seed=11):
    dst = os.path.join(O, f"{c}-base.png")
    if os.path.exists(dst): return c + " já existe"
    L = images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(canvas(c)), "width": F, "height": F}],
        "image_size": {"width": F, "height": F}, "seed": seed, "no_background": True,
        "description": "replace the " + ("spear" if c == "shaman" else "fishing rod") + " with an empty wooden water bucket with iron hoops and a rope handle: both hands hold "
        "the handle in front of the body and the bucket hangs from it at thigh height on the right side; nothing of the old pole remains; "
        "keep the character exactly the same: same face, outfit, colours, size, position, side pose facing right and pixel art style"})))
    L[0].convert("RGBA").save(dst); return c + " base ok"
def agua(c, seed=None):
    dst = os.path.join(O, f"{c}-agua.png")
    if os.path.exists(dst): return c + " já existe"
    b = {"first_frame": b64(Image.open(os.path.join(O, f"{c}-base.png"))), "frame_count": 8, "no_background": True, "drift_threshold": 0,
         "direction": "east", "subject_description": SUBJ[c] + ", holding a wooden water bucket by its rope handle with both hands",
         "initial_pose": "standing in side view facing right, holding a wooden bucket by the handle in front with both hands",
         "description": "side view facing right: bends the knees and the back and lowers the bucket straight down in front until its base rests at foot level, "
         "tilts the bucket forward for a moment, then the bucket is full, filled to the brim with bright saturated blue water visible inside its rim until the last frame, and the character lifts the heavy bucket and "
         "stands back up to the starting pose; feet stay planted, one bucket only, dry clean empty background"}
    if seed: b["seed"] = seed
    fr = images_of(job(post("/animate-pixminimax", b))); st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f if f.size == (F, F) else f.resize((F, F), Image.NEAREST), (i * F, 0))
    st.save(dst); return f"{c} agua {len(fr)} quadros"
if __name__ == "__main__":
    a = balance()["subscription"]["generations"]; fn = {"base": base, "agua": agua}[sys.argv[1]]
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(fn, sys.argv[2:] or list(SUBJ)): print(r, flush=True)
    n = balance()["subscription"]["generations"]; print("custo", a - n, "saldo", n)
