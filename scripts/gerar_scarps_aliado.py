"""Capitão Scarps como aliado na missão do navio (p216.179) — PixelLab.
Fonte: scripts/art-src/scarps/scarps-src.png (128×128, de perfil 3/4 para a direita, sabre na mão direita).
animate-pixminimax direção leste (o oeste é o espelho no jogo):
  idle 8 quadros (respirando, sabre baixo) · run 8 quadros (correndo com o sabre) · attack 8 quadros (golpe de sabre)
Saída: scripts/art-src/scarps/<nome>.png (tiras de quadros 128×128). Monta: scripts/build_scarps_aliado.py
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_scarps_aliado.py [nome…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "scripts/art-src/scarps"); F = 128
SUBJ = ("a big muscular pirate captain with an eyepatch, dark messy hair and a thick beard, tattooed bare arms, an open "
        "white shirt under a sleeveless dark navy long coat with gold trim, a red sash at the waist, brown leather belts and "
        "boots, holding a curved cutlass in his right hand")
POSE = "standing in side view facing right, cutlass held low in the right hand"
JOBS = {
 "idle": ("standing still in a confident ready stance, breathing slowly, chest rising and falling, coat tails and red sash "
          "swaying slightly in the sea wind, cutlass held low, feet planted, no walking", 8),
 "run": ("running forward fast to the right with long powerful strides, body leaning forward, head facing the running "
         "direction, cutlass held ready in the right hand, free arm pumping, coat tails and red sash flapping behind", 8),
 "attack": ("a strong horizontal cutlass slash to the right: winds the cutlass back over the shoulder, steps forward and "
            "swings it hard across in front of him, then recovers to the ready stance, feet stay on the ground", 8),
 # p216.179: segunda versão (a primeira perdia o sabre na corrida e virava de costas no golpe)
 "run2": ("a looping run cycle to the right in side view: long strides, legs alternating clearly, body leaning slightly "
          "forward, the right hand keeps gripping the curved cutlass the whole time, blade pointing forward and up, the left "
          "arm swings, coat tails flap behind, his chest and face always turned to the right, never facing away", 8),
 "attack2": ("in side view facing right the whole time, he raises the curved cutlass high above his right shoulder, then "
             "slashes it down and forward in a wide arc in front of him with a short step forward, then returns to the ready "
             "stance; he never turns his back to the viewer, his face and chest stay turned to the right, cutlass always in "
             "his right hand", 8),
}
src = Image.open(os.path.join(S, "scarps-src.png")).convert("RGBA")
want = sys.argv[1:]
for name, (desc, n) in JOBS.items():
    if want and name not in want: continue
    dst = os.path.join(S, name + ".png")
    if os.path.exists(dst): continue
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "east", "subject_description": SUBJ, "initial_pose": POSE})))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f, (i * F, 0))
    st.save(dst); print(name, len(fr), fr[0].size if fr else None, flush=True)
