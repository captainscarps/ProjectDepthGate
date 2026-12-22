#!/usr/bin/env python3
"""Franky em alta resolução (p216.381) — animações com PixelLab animate-pixminimax (256 px) a partir de scripts/art-src/franky2/src.png
(escolhido por gerar_franky2_base.py) → tiras scripts/art-src/franky2/<anim>.png; montagem: scripts/build_franky2.py.
Uso: PIXELLAB_API_KEY=$(cat ~/.depthgate-keys/.pxl) python3 scripts/gerar_franky2.py [anim…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64, balance
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 256; S = os.path.join(ROOT, "scripts/art-src/franky2")
SUBJ = "Frankenstein's monster, a huge stitched green-skinned brute with a flat square head and messy purple hair, tattered brown-orange long coat, dark ragged clothes, heavy boots, big fists"
JOBS = {
 "idle": ("facing right, breathing heavily in a menacing hunch: chest rising and falling, shoulders swaying, fists clenching and unclenching, the coat tails stirring slightly", 8),
 "walk": ("walking to the right in heavy plodding steps, side view, one foot lifting at a time, the whole body swaying from side to side, arms swinging, the coat flapping", 8),
 "attack": ("faces right: winds the back fist far back, then throws a heavy punch forward to the right with the whole body, then returns to the hunch", 8),
 "slam": ("faces right: raises both clenched fists high above the head, then smashes them down hard onto the ground in front with the whole body, then straightens up", 8),
 "hurt": ("facing right, recoils from a heavy hit, flinching back with the head thrown back, then recovers", 4),
 "death": ("facing right, staggers, drops to the knees, then collapses forward to the right onto the ground and lies still", 8),
}
src = Image.open(os.path.join(S, "src.png")).convert("RGBA")
def um(name):
    desc, n = JOBS[name]; dst = os.path.join(S, name + ".png")
    if os.path.exists(dst): return name + " já existe"
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "east", "subject_description": SUBJ, "initial_pose": "hunched menacing three-quarter pose facing right, side view"})))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); return f"{name} {len(fr)} quadros"
if __name__ == "__main__":
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(um, sys.argv[1:] or list(JOBS)): print(r, flush=True)
