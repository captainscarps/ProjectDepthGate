"""Sereias das Profundezas — chefes da parte 8 do navio no lugar das Górgonas (p216.180) — PixelLab.
Fonte: scripts/art-src/sereias/sereia-src.png (128×128, reduzida da arte de referência sereia-ref.png, virada para a direita).
animate-pixminimax, direção leste (o jogo espelha): idle, swim (avançar), claw (golpe de garras), scream (grito/canto:
preparo, fase e especial), hurt, death. Saída: scripts/art-src/sereias/<nome>.png (tiras 128×128).
A segunda sereia é a mesma arte com outra cor (build_sereias.py). Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_sereias.py [nome…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "scripts/art-src/sereias"); F = 128
SUBJ = ("deep sea siren queen floating above the ground: lavender skin, wild teal hair, golden spiked crown, pink fin "
        "ears, glowing white eyes, fanged mouth, golden shell bra, long claws, teal scaled mermaid tail with ragged purple fins")
POSE = "floating upright facing right, arms open with clawed hands, tail curled below"
JOBS = {
 "idle": ("hovering in place above the ground, body gently bobbing up and down, long teal hair and purple fins waving "
          "slowly as if underwater, clawed hands flexing, tail swaying, she does not move forward", 8),
 "swim": ("gliding forward to the right through the air like swimming underwater, the tail undulating in strong waves "
          "behind and below her, hair streaming back, body leaning forward, arms reaching ahead", 8),
 "claw": ("a vicious clawed slash to the right: she pulls her right clawed hand back, lunges forward and rakes it hard "
          "across in front of her, hair whipping, then recovers to the floating stance", 8),
 "scream": ("a terrifying siren scream: she arches back, spreads both clawed arms wide, throws her head forward and "
            "shrieks with her mouth wide open, hair flaring out around her, fins spreading, then holds the pose", 8),
 "hurt": ("recoils from a hit: flinches backwards, head jerks back, arms pulled in, then returns to floating", 4),
 "death": ("dies: shrieks weakly, her body twists and sinks slowly downward, arms falling limp, and she collapses onto "
           "the ground coiled in her tail, lying still", 8),
}
src = Image.open(os.path.join(S, "sereia-src.png")).convert("RGBA")
want = sys.argv[1:]
for name, (desc, n) in JOBS.items():
    if want and name not in want: continue
    dst = os.path.join(S, name + ".png")
    if os.path.exists(dst): continue
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "east", "subject_description": SUBJ, "initial_pose": POSE})))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f, (i * F, 0))
    st.save(dst); print(name, len(fr), flush=True)
