"""Dragão novo (p216.181) — Dragão Ancião da Fortaleza (vermelho) e Dragão Pálido do Vulcão (cinza) — PixelLab.
Fonte: scripts/art-src/dragao/dragao-src.png (256×256, reduzida da arte de referência dragao-ref.png, virado para a direita).
animate-pixminimax, direção leste (o jogo espelha). Saída: scripts/art-src/dragao/<nome>.png (tiras 256×256).
O cinza é a mesma arte recolorida (scripts/build_dragoes.py). Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_dragao.py [nome…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "scripts/art-src/dragao"); F = 256
SUBJ = ("a huge red dragon with crimson scales, tan spiky horns and claws, a pale ridged belly, large torn purple-red "
        "bat wings, a long spiked tail, glowing orange eyes and a fiery mouth")
POSE = "standing on four legs in side view facing right, wings raised, mouth open"
JOBS = {
 "idle": ("standing in place breathing heavily, chest rising and falling, wings slowly folding and opening a little, tail "
          "swaying, head bobbing slightly with embers glowing in the mouth, it does not walk", 8),
 "walk": ("walking forward to the right with heavy powerful steps, four legs alternating, body swaying, wings half "
          "folded on the back, tail dragging and swinging behind", 8),
 "bite": ("a savage lunge attack to the right: rears the head back, then snaps forward biting hard with the jaws and "
          "slashes a front claw, then pulls back to the standing pose", 8),
 "breath": ("breathes a long stream of fire to the right: raises the head, inhales with the chest swelling, then thrusts "
            "the head forward and spews a big roaring jet of orange flames from the mouth, wings spread wide", 12),
 "fly": ("flying in the air above the ground to the right: the big wings flap powerfully up and down, legs tucked under "
         "the body, tail streaming behind, body high in the air", 8),
 "roar": ("a terrifying roar: rears up on the hind legs, spreads the wings fully, throws the head back and roars with the "
          "jaws wide open, then comes back down", 8),
 "hurt": ("recoils from a heavy hit: flinches back, head jerks away, wings flinch, then recovers", 4),
 "death": ("dies: staggers, the wings droop, the legs give way and the dragon collapses heavily onto its side on the ground "
           "and lies still", 8),
 # p216.181: segunda tentativa (o 1º voo girava o corpo; o 1º "hurt" saiu cuspindo uma bola de fogo — usado no ataque)
 "fly2": ("hovering high in the air flapping its big wings: the wings beat fully up and then fully down in a smooth loop, "
          "the body stays level facing right with the legs tucked, tail hanging behind, the same pose every cycle", 8),
 "hurt2": ("takes a heavy hit: the whole body flinches backwards, the head pulls back with eyes shut in pain, the wings "
           "jerk, no fire, then returns to the standing pose", 4),
}
src = Image.open(os.path.join(S, "dragao-src.png")).convert("RGBA")
want = sys.argv[1:]
for name, (desc, n) in JOBS.items():
    if want and name not in want: continue
    dst = os.path.join(S, name + ".png")
    if os.path.exists(dst): continue
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "east", "subject_description": SUBJ, "initial_pose": POSE})))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); print(name, len(fr), fr[0].size, flush=True)
