"""Golem de Ossos (p216.218) — invocação da Rainha Necromante, resistente a magia.
Etapa 1 (conceito): generate-image-v2 128 px, 4 opções, perfil olhando para a esquerda.
Saída: scripts/art-src/golem-ossos/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_golem_ossos.py conceito"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/golem-ossos"); os.makedirs(D, exist_ok=True)
DESC = ("an undead bone golem, a hulking brute built from many fused skeletons and bones: a huge ribcage torso, a large horned skull "
        "head with glowing violet eyes, massive arms made of femurs and vertebrae ending in heavy bony fists, small skulls embedded in "
        "its shoulders, old rusty chains wrapped around it, faint violet necromantic glow between the bones")
STYLE = ("full body, side view facing left, standing on the ground, detailed pixel art enemy sprite for a dark fantasy action RPG, "
         "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
if sys.argv[1:2] == ["conceito"] and not os.path.exists(os.path.join(D, "opcoes-0.png")):
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": DESC + ", " + STYLE, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    print("conceito ok")

# Etapa 2 (animações, opção 2 escolhida): animate-pixminimax 128 px, perfil olhando para a esquerda.
# Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_golem_ossos.py anim [nome…]
SUBJ = ("a hulking undead bone golem made of fused skeletons, a spiked skull head with glowing violet eyes, a ribcage torso with violet "
        "necromantic glow, small skulls and bone spikes on the shoulders, ropes wrapped around its arms, massive bony fists")
JOBS = {
 "walk": ("heavy lumbering walk forward, legs stepping one after the other, big bony arms swinging, bones rattling", 8),
 "idle": ("standing hunched, slow heavy breathing, ribcage glow pulsing violet, shoulders rising and falling", 8),
 "attack": ("stays in side view facing left: rears back raising one huge bony fist, then smashes it forward and down in a heavy punch, then recovers", 8),
 "hurt": ("recoils back from a hit, bones rattling and a few bone chips flying, then recovers", 4),
 "death": ("staggers, the violet glow fades, it falls apart into a pile of scattered bones and skulls on the ground", 8),
}
def _anim(name):
    desc, n = JOBS[name]; dst = os.path.join(D, name + ".png")
    if os.path.exists(dst): return name + " já existe"
    src = Image.open(os.path.join(D, "opcoes-1.png")).convert("RGBA"); src.save(os.path.join(D, "src.png"))
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "west", "subject_description": SUBJ, "initial_pose": "side view facing left, standing"})))
    F = 128; st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); return f"{name} {len(fr)}"
if sys.argv[1:2] == ["anim"]:
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(_anim, sys.argv[2:] or list(JOBS)): print(r, flush=True)
