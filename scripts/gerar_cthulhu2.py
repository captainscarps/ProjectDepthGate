#!/usr/bin/env python3
"""Cthulhu de perfil (p216.383) — animações com PixelLab animate-pixminimax (256 px) a partir de scripts/art-src/cthulhu2/src.png
(escolhido por gerar_cthulhu2_base.py) → tiras scripts/art-src/cthulhu2/<anim>.png; montagem: scripts/build_cthulhu2.py.
Uso: PIXELLAB_API_KEY=$(cat ~/.depthgate-keys/.pxl) python3 scripts/gerar_cthulhu2.py [anim…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64, balance
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 256; S = os.path.join(ROOT, "scripts/art-src/cthulhu2")
SUBJ = "Cthulhu, a huge winged cosmic horror with an octopus head of tentacles, glowing red eyes, green muscular body, purple bat wings, clawed hands and a curled tail"
JOBS = {
 "idle": ("facing right in side profile, breathing heavily in a menacing hunch: chest rising and falling, wings slowly flexing, head tentacles swaying, claws flexing, tail swaying", 8),
 "walk": ("walking to the right in slow heavy strides, side view, one leg lifting at a time, the body swaying, wings half-open flapping lightly, head tentacles swaying, tail swishing", 8),
 "attack": ("faces right: pulls a clawed arm far back, then slashes it forward to the right with the whole body lunging, then returns to the hunch", 8),
 "slam": ("faces right: raises both clawed fists and spreads the wings high, then smashes both fists down onto the ground in front with the whole body, then straightens up", 8),
 "hurt": ("facing right, recoils from a heavy hit, head thrown back, wings jerking open, then recovers", 4),
 "death": ("facing right, staggers, drops to the knees, wings drooping, then collapses forward to the right onto the ground and lies still", 8),
}
src = Image.open(os.path.join(S, "src.png")).convert("RGBA")
def um(name):
    desc, n = JOBS[name]; dst = os.path.join(S, name + ".png")
    if os.path.exists(dst): return name + " já existe"
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "east", "subject_description": SUBJ, "initial_pose": "hunched menacing side profile facing right"})))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); return f"{name} {len(fr)} quadros"
if __name__ == "__main__":
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(um, sys.argv[1:] or list(JOBS)): print(r, flush=True)
