#!/usr/bin/env python3
"""Dunmere, segunda leva (p216.435): pássaros em voo e peças que faltavam para o acabamento. PixelLab (pixflux + animate-pixminimax).
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_dunmere2.py base|anim nome…   → scripts/art-src/dunmere/novo/"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64, balance
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art-src/dunmere/novo"); os.makedirs(D, exist_ok=True)
E = ", detailed 16-bit pixel art, crisp pixels, thin dark outline, soft light from the upper left, muted natural colors, isolated game asset, no ground, no shadow, no text"
C = ", straight front view, high top-down three-quarter RPG view, medieval Scotland 14th century, muted cold greys and browns" + E
B = {
 "corvo": (64, 64, "one black raven bird flying, side view facing right, both wings raised high and spread open, long feathers, wedge tail, strong beak, full body" + E),
 "gaivota": (64, 64, "one white and grey seagull bird flying, side view facing right, long wings raised high and spread open, black wing tips, yellow beak, full body" + E),
 "casebre": (240, 208, "one old scottish highland blackhouse cottage, thick dry stone walls of rough grey field stones, tall rounded heather and straw thatch roof tied down with ropes and hanging stones, short stone chimney with soot, one dark wooden plank door in the bottom center with stone lintel, one small shuttered window, moss at the base" + C),
 "varal": (144, 112, "one medieval clothesline, two rough wooden forked poles with a rope between them, hanging patched wool blankets, a linen shirt and a small child tunic in dull green, brown and cream" + C),
 "secador": (128, 112, "one viking fish drying rack, wooden A-frame poles with rows of split dried cod fish hanging from horizontal bars" + C),
 "mantelete": (112, 112, "one medieval siege mantlet, large standing shield wall of thick vertical oak planks with iron bands on a low frame with two small wooden wheels, several arrows stuck in the planks" + C),
 "cruz": (80, 128, "one old tall celtic high cross gravestone of grey stone with knotwork carvings, moss and lichen, slightly tilted, small rocks at the base" + C),
 "antepassado": (80, 128, "one old carved stone statue of a medieval knight ancestor standing with both hands on a sword pointing down, on a square stone plinth, weathered grey stone with moss" + C),
 "tapecaria": (112, 128, "one large old medieval heraldic wall tapestry hanging from a wooden rod, dark green cloth with a silver castle gate emblem in the center, worn silver border and fringe, flat front view" + E),
}
A = {"corvo": "flaps its wings in a full flying cycle, wings go down and up, stays in place, loops seamlessly", "gaivota": "flaps its long wings slowly in a full flying cycle, wings go down and up, stays in place, loops seamlessly"}
et = sys.argv[1]
for n in sys.argv[2:]:
    a = balance()["subscription"]["generations"]
    if et == "base":
        w, h, d = B[n]; L = images_of(job(post("/create-image-pixflux", {"description": d, "image_size": {"width": w, "height": h}, "no_background": True}))); [im.save(f"{D}/{n}-{len([f for f in os.listdir(D) if f.startswith(n + '-')])}.png") for im in L]
    else:
        im = Image.open(f"{D}/{n}.png").convert("RGBA"); L = images_of(job(post("/animate-pixminimax", {"first_frame": b64(im), "description": A[n], "frame_count": 8, "no_background": True, "drift_threshold": 0, "direction": "east", "subject_description": B[n][2].split(",")[0], "initial_pose": "static"}))); o = Image.new("RGBA", (im.width * len(L), im.height)); [o.paste(f, (i * im.width, 0)) for i, f in enumerate(L)]; o.save(f"{D}/{n}-voo.png")
    print(et, n, len(L), L[0].size, "custo", round(a - balance()["subscription"]["generations"], 2), flush=True)
