"""Sombra Invocada (p216.220) — invocação da Rainha Necromante, resistente a golpes físicos.
Etapa 1 (conceito): generate-image-v2 128 px, 4 opções, perfil olhando para a esquerda.
Saída: scripts/art-src/sombra/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_sombra.py conceito"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/sombra"); os.makedirs(D, exist_ok=True)
DESC = ("a summoned shadow wraith, a hunched ghostly humanoid made of living black smoke and darkness, no legs, its lower body trailing off "
        "into wisps of black mist, long thin clawed arms, a hooded shadowy head with two glowing violet eyes, faint violet embers and "
        "cracks of light inside its dark body, floating slightly above the ground")
STYLE = ("full body, side view facing left, floating, detailed pixel art enemy sprite for a dark fantasy action RPG, "
         "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
if sys.argv[1:2] == ["conceito"] and not os.path.exists(os.path.join(D, "opcoes-0.png")):
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": DESC + ", " + STYLE, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    print("conceito ok")


# Etapa 2 (animações, opção 1 escolhida): animate-pixminimax 128 px, perfil olhando para a esquerda.
# Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_sombra.py anim [nome…]
SUBJ = ("a floating shadow wraith of black smoke with a deep hood, glowing violet eyes, long thin clawed arms and a smoky tail instead of legs")
JOBS = {
 "walk": ("glides forward through the air, smoky tail rippling and trailing behind, body bobbing gently, claws reaching ahead", 8),
 "idle": ("hovers in place, bobbing slowly up and down, smoke tail swirling, hood and arms drifting", 8),
 "attack": ("stays in side view facing left: pulls back its clawed arm, then lunges forward slashing with long shadow claws, then floats back", 8),
 "hurt": ("recoils back from a hit, smoky body rippling and scattering for a moment, then reforms", 4),
 "death": ("writhes and dissolves into scattering black smoke and fading violet wisps until nothing is left", 8),
}
def _anim(name):
    desc, n = JOBS[name]; dst = os.path.join(D, name + ".png")
    if os.path.exists(dst): return name + " já existe"
    src = Image.open(os.path.join(D, "opcoes-0.png")).convert("RGBA"); src.save(os.path.join(D, "src.png"))
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "west", "subject_description": SUBJ, "initial_pose": "side view facing left, floating"})))
    F = 128; st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); return f"{name} {len(fr)}"
if sys.argv[1:2] == ["anim"]:
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(_anim, sys.argv[2:] or list(JOBS)): print(r, flush=True)
