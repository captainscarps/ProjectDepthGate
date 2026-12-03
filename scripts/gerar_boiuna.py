"""Boiúna (p216.202) — a cobra grande do rio, chefe da Aldeia da Mata nas Profundezas Amazônicas (substitui o Curupira).
Fonte: scripts/art-src/boiuna/src.png (generate-image-v2 256 px: cobra preta-esverdeada enrolada, cabeça erguida,
olhos amarelos, água escorrendo; olha para a ESQUERDA). Animações (PixelLab animate-pixminimax, 256 px) em tiras
<anim>.png; montagem: scripts/build_boiuna.py → assets/pixel-art/bosses/boss-boiuna.png.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_boiuna.py [anim…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 256; S = os.path.join(ROOT, "scripts/art-src/boiuna")
SUBJ = "Boiúna, a giant black-green river serpent with glossy scales, glowing yellow eyes and fanged jaws, water dripping from its body"
JOBS = {
 "idle": ("coiled on the ground with the head raised high, swaying the head and neck slowly side to side like a cobra, tongue flicking, coils breathing", 8),
 "walk": ("slithering forward to the left, the body sliding in smooth S-shaped waves along the ground, head raised and facing left", 8),
 "attack": ("keeps facing left: rears the head back, then lunges the head far forward to the left with jaws wide open biting, then pulls the head back up", 8),
 "special": ("keeps facing left: rears up very high, opens the jaws wide and sprays a powerful jet of river water forward to the left, then lowers the head", 8),
 "hurt": ("recoils from a heavy hit, the head jerking back and the coils tightening, then recovers", 4),
 "death": ("the head drops, the body goes limp and the giant snake collapses flat onto the ground and lies still", 8),
}
src = Image.open(os.path.join(S, "src.png")).convert("RGBA")
for name, (desc, n) in JOBS.items():
    if sys.argv[1:] and name not in sys.argv[1:]: continue
    dst = os.path.join(S, name + ".png")
    if os.path.exists(dst): continue
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "west", "subject_description": SUBJ, "initial_pose": "coiled, head raised, side view facing left"})))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); print("boiúna", name, len(fr), flush=True)
