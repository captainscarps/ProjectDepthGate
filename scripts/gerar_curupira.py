"""Curupira (p216.196) — chefe da aldeia nas Profundezas Amazônicas. PixelLab animate-pixminimax em 128 px.
Fonte: scripts/art-src/curupira/src.png — gerado com /create-image-pro-flash (o único modelo que desenhou os pés virados
de verdade, como na lenda): olha para a ESQUERDA, calcanhares para a frente (esquerda) e dedos para trás (direita). Saída: tiras <anim>.png.
Montagem: scripts/build_curupira.py → assets/pixel-art/bosses/boss-curupira.png.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_curupira.py [anim…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 128; S = os.path.join(ROOT, "scripts/art-src/curupira")
SUBJ = ("Curupira: wiry forest spirit, reddish-brown skin, white paint, hair of flames, leaf loincloth, burning staff. "
        "His feet are REVERSED: facing left, heels point left and toes point right, in every single frame")
JOBS = {
 "walk": ("creeping forward to the left in a low crouched sneaking walk, small steps, the feet stay reversed (heels to the left, toes to the right) on every step, flaming hair swaying, staff held low", 8),
 "idle": ("standing in a crouched guard stance, swaying, the flaming hair flickering and blazing, the staff tip burning, eyes glowing", 8),
 "attack": ("keeps facing left and keeps both reversed feet planted in the same place: only the arms move, swinging the burning staff forward to the left and hurling a ball of fire to the left, then back to the stance", 8),
 "special": ("stays in side view facing left: plants the staff, throws the head back and the flaming hair erupts into a big blaze, then slams the staff on the ground sending fire outward", 8),
 "hurt": ("flinches back from a heavy hit, the flaming hair flaring, then recovers to the stance", 4),
 "death": ("staggers, the flames of the hair die down to smoke, drops the staff and collapses to the ground lying still", 8),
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
