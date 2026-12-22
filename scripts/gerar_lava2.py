#!/usr/bin/env python3
"""Golem de Lava em alta resolução (piloto de chefes HD, p216.381) — animações com PixelLab animate-pixminimax (256 px) a partir de scripts/art-src/lava2/src.png
(escolhido por gerar_lava2_base.py) → tiras scripts/art-src/lava2/<anim>.png; montagem: scripts/build_lava2.py.
Uso: PIXELLAB_API_KEY=$(cat ~/.depthgate-keys/.pxl) python3 scripts/gerar_lava2.py [anim…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64, balance
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 256; S = os.path.join(ROOT, "scripts/art-src/lava2")
SUBJ = "a hulking lava golem boss made of cracked black volcanic rock plates with glowing orange molten magma in the cracks, massive fists, smoke rising from its shoulders, yellow glowing eyes"
JOBS = {
 "idle": ("breathing heavily in a menacing hunch: chest swelling and sinking, shoulders rolling, fists clenching, magma veins pulsing brighter and dimmer, smoke drifting", 12),
 "walk": ("walking to the right in heavy stomping steps, one massive leg lifting at a time, the whole body swaying, arms swinging, small embers falling at each step", 12),
 "attack": ("winds the right fist far back, then smashes a heavy punch forward to the right with the whole body, rock debris flying, then returns to the hunch", 12),
 "slam": ("raises both fists high above the head, then slams them down hard on the ground, magma and fire erupting around it, then straightens up", 12),
 "hurt": ("recoils from a heavy hit, flinching back, cracks flaring bright orange, then recovers", 8),
 "death": ("staggers, the magma light fading, then crumbles and collapses into a heap of dark rocks and dying embers", 12),
 "intro": ("rises up from a crouch out of the ground, magma bursting from the cracks, then rears back and roars with both arms spread wide, fire and smoke exploding from its shoulders", 12),
}
src = Image.open(os.path.join(S, "src.png")).convert("RGBA")
def um(name):
    desc, n = JOBS[name]; dst = os.path.join(S, name + ".png")
    if os.path.exists(dst): return name + " já existe"
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "east", "subject_description": SUBJ, "initial_pose": "hunched menacing three-quarter pose, facing slightly right"})))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); return f"{name} {len(fr)} quadros"
if __name__ == "__main__":
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(um, sys.argv[1:] or list(JOBS)): print(r, flush=True)
