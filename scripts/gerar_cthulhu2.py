#!/usr/bin/env python3
"""Cthulhu novo (p216.378) — a partir do retrato de alta definição (scripts/art-src/cthulhu/retrato.jpg → cthulhu2/src.png, 250 px de largura).
Animações com PixelLab animate-pixminimax (256 px) em tiras scripts/art-src/cthulhu2/<anim>.png; montagem: scripts/build_cthulhu2.py.
Uso: PIXELLAB_API_KEY=$(cat ~/.depthgate-keys/.pxl) python3 scripts/gerar_cthulhu2.py [anim…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64, balance
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 256; S = os.path.join(ROOT, "scripts/art-src/cthulhu2")
SUBJ = "Cthulhu, a huge winged lovecraftian monster with an octopus head full of tentacles, glowing red eyes, mossy green scaly muscular body, big bat wings with purple membranes and long clawed hands"
JOBS = {
 "idle": ("breathing heavily in a menacing crouch: chest rising and falling, the head tentacles writhing slowly, wings flexing slightly, claws twitching", 8),
 "walk": ("lumbering forward toward the viewer in heavy steps, the body swaying side to side, the head tentacles swinging, wings flapping slightly", 8),
 "attack": ("rears the right arm back and swipes the claws down hard toward the viewer, then returns to the crouch", 8),
 "special": ("rears up, raises both fists, gathers a glowing purple energy orb in front of the chest, then slams it forward", 8),
 "attack_b": ("stays facing the viewer: leans forward and rakes both huge claws downward in front of the body in a heavy swipe, tentacles whipping, then straightens back up", 8),
 "attack_c": ("stays facing the viewer: lifts one claw high above the head, then smashes it down hard onto the ground in front, the whole body lurching forward, then pulls back", 8),
 "special_b": ("stays facing the viewer with the same face: both arms spread wide, purple magic energy swirls and gathers around the open claws and in front of the chest, glowing brighter and brighter", 8),
 "special_c": ("stays facing the viewer with the same octopus head: the wings spread wide, the red eyes glow, a purple energy aura pulses around the whole body and bursts outward", 8),
 "hurt": ("recoils from a heavy hit, flinching back with the head thrown back, then recovers", 4),
 "death": ("the head drops, the body collapses forward onto the ground, wings drooping, and lies still", 8),
}
src = Image.open(os.path.join(S, "src.png")).convert("RGBA")
for name, (desc, n) in JOBS.items():
    if sys.argv[1:] and name not in sys.argv[1:]: continue
    dst = os.path.join(S, name + ".png")
    if os.path.exists(dst): continue
    a = balance()["subscription"]["generations"]
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "south", "subject_description": SUBJ, "initial_pose": "crouching menacingly, front view, wings spread"})))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); b = balance()["subscription"]["generations"]; print("cthulhu", name, len(fr), f"custo {a-b:.0f}", flush=True)
