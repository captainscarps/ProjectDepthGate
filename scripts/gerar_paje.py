"""Pajé da Aldeia da Mata (p216.196) — aparece depois que o Curupira é derrotado e agradece ao herói.
Fonte scripts/art-src/paje/src.png (generate-image-v2, olhando para a esquerda). Animações (PixelLab animate-pixminimax, 128 px):
idle (balança o maracá devagar) e agradece (ergue o maracá e faz uma reverência). Montagem: scripts/build_paje.py.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_paje.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 128; S = os.path.join(ROOT, "scripts/art-src/paje")
SUBJ = "a kind elderly Amazon indigenous pajé (shaman) with long grey hair, a macaw feather headdress, body paint, seed necklaces, a woven skirt and a gourd maracá rattle"
JOBS = {"idle": ("standing calmly, breathing slowly, gently shaking the maracá rattle at his side, the feathers swaying", 8),
        "agradece": ("stays in side view facing left: raises the maracá high in thanks, shakes it, then lowers it and bows his head respectfully, then straightens up", 8)}
src = Image.open(os.path.join(S, "src.png")).convert("RGBA")
for name, (desc, n) in JOBS.items():
    if sys.argv[1:] and name not in sys.argv[1:]: continue
    dst = os.path.join(S, name + ".png")
    if os.path.exists(dst): continue
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "west", "subject_description": SUBJ, "initial_pose": "side view facing left"})))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); print("pajé", name, len(fr), flush=True)
