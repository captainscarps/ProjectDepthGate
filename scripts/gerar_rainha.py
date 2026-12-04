"""Rainha Necromante refeita (p216.217) — Senhora da Floresta Sombria.
Etapa 1 (conceito): generate-image-v2 128 px, 4 opções, perfil olhando para a esquerda.
Saída: scripts/art-src/rainha-necro/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_rainha.py conceito"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/rainha-necro"); os.makedirs(D, exist_ok=True)
DESC = ("the Necromancer Queen, a tall pale undead sorceress queen with long flowing black hair, glowing violet eyes, an ornate golden "
        "crown with curved horns, a long elegant black and deep purple gown with gold trim and a high collar, a tattered dark cape, "
        "holding a tall bone staff topped with a skull and a floating violet soul flame, wisps of ghostly purple mist around her")
STYLE = ("full body, side view facing left, standing on the ground, detailed pixel art boss sprite for a dark fantasy action RPG, "
         "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
if sys.argv[1:2] == ["conceito"] and not os.path.exists(os.path.join(D, "opcoes-0.png")):
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": DESC + ", " + STYLE, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    print("conceito ok")

# Etapa 2 (animações, opção 1 escolhida): animate-pixminimax 128 px, perfil olhando para a esquerda.
# Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_rainha.py anim [nome…]
SUBJ = ("a tall pale undead necromancer queen with long black hair, glowing violet eyes, a golden horned crown, a long black and purple "
        "gown with gold trim, a tattered dark cape, holding a bone staff topped with a ram skull and a violet soul flame")
JOBS = {
 "walk": ("glides slowly forward, gown and cape flowing, steps one after the other, staff held upright, purple mist trailing", 8),
 "idle": ("standing regally, breathing, cape and hair drifting, the violet flame on the staff flickering, free hand slowly curling", 8),
 "attack": ("stays in side view facing left: raises the bone staff overhead charging violet energy, then thrusts it forward releasing a burst of purple dark magic, then recovers", 8),
 "cast": ("raises both arms, staff lifted high, violet flame flaring huge, purple souls and mist swirling up from the ground around her as she summons the dead", 8),
 "hurt": ("recoils back from a hit, head and shoulders jerking back, cape flaring, then recovers", 4),
 "death": ("staggers, drops the staff, the crown falls, she collapses to the ground and dissolves into violet mist and dark smoke", 8),
}
def _anim(name):
    desc, n = JOBS[name]; dst = os.path.join(D, name + ".png")
    if os.path.exists(dst): return name + " já existe"
    src = Image.open(os.path.join(D, "opcoes-0.png")).convert("RGBA"); src.save(os.path.join(D, "src.png"))
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "west", "subject_description": SUBJ, "initial_pose": "side view facing left, standing"})))
    F = 128; st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); return f"{name} {len(fr)}"
if sys.argv[1:2] == ["anim"]:
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(_anim, sys.argv[2:] or list(JOBS)): print(r, flush=True)
