"""Curupira (p216.196) — chefe da aldeia nas Profundezas Amazônicas. PixelLab animate-pixminimax em 128 px.
Fonte: scripts/art-src/curupira/src.png — p216.201, no visual da referência do usuário: magro, pele escura com veios de
lava em espiral, cabeça de chamas, colar de contas, saia de palha, sem arma. Desenho de /create-image-pro-flash com cada pé
virado em volta do tornozelo (calcanhar para a frente, dedos para trás, como na lenda). Saída: tiras <anim>.png.
Montagem: scripts/build_curupira.py → assets/pixel-art/bosses/boss-curupira.png.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_curupira.py [anim…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 128; S = os.path.join(ROOT, "scripts/art-src/curupira")
SUBJ = ("Curupira: thin wiry demon, dark brown skin with glowing orange lava vein swirls, head of rising flames, white bead "
        "necklace, straw skirt, no weapon. Feet REVERSED: facing left, heels point left, toes point right")
JOBS = {
 "walk": ("creeping forward to the left in a low crouched sneaking walk with small steps, arms and long fingers swaying, the flames on the head flickering", 8),
 "idle": ("crouched in place swaying like a wild animal, breathing, fingers twitching, the flames on the head blazing and flickering, lava veins pulsing", 8),
 "attack": ("keeps facing left with both feet planted in place: pulls one clawed hand back gathering fire, then thrusts the hand forward to the left throwing a burst of fire, then back to the crouch", 8),
 "special": ("keeps facing left with feet planted: throws the head back screaming, the flames on the head erupt into a huge blaze and the lava veins glow bright, then slams both hands on the ground", 8),
 "hurt": ("flinches back from a heavy hit, the flames on the head flaring, then recovers to the crouch", 4),
 "death": ("staggers, the flames on the head die down to smoke, the lava veins fade, and he collapses to the ground lying still", 8),
}
want = sys.argv[1:]; src = Image.open(os.path.join(S, "src.png")).convert("RGBA")
for name, (desc, n) in JOBS.items():
    if want and name not in want: continue
    dst = os.path.join(S, name + ".png")
    if os.path.exists(dst): continue
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "west", "subject_description": SUBJ, "initial_pose": "side view facing left"})))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); print("curupira", name, len(fr), flush=True)
