"""Minotauro do Abismo refeito (p216.210) — conceito: generate-image-v2 128 px, 4 opções, perfil olhando para a esquerda.
Saída: scripts/art-src/minotauro/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_minotauro.py conceito"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/minotauro"); os.makedirs(D, exist_ok=True)
DESC = ("the Minotaur of the Abyss, a huge hulking bull-headed giant with dark brown fur, long curved ivory horns, glowing red eyes, "
        "an iron ring in the nose, a massive muscular chest, dark iron shoulder plates and bracers held by chains, a leather war kilt, "
        "hooved legs, gripping a giant double-bladed battle axe, faint purple abyssal runes glowing on the arms")
STYLE = ("full body, side view facing left, standing on the ground, detailed pixel art boss sprite for a dark fantasy action RPG, "
         "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
if sys.argv[1:2] == ["conceito"] and not os.path.exists(os.path.join(D, "opcoes-0.png")):
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": DESC + ", " + STYLE, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    print("conceito ok")

# Etapa 2 (animações, opção 3 escolhida): animate-pixminimax 128 px, perfil olhando para a esquerda.
# Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_minotauro.py anim [nome…]
SUBJ = ("a huge bull-headed minotaur with dark brown fur, long ivory horns, glowing red eyes, a nose ring, dark iron shoulder plates "
        "and chained bracers, a leather war kilt, hooves, holding a giant double-bladed battle axe")
JOBS = {
 "walk": ("stomping forward with heavy powerful strides, hooved legs stepping one after the other, the battle axe resting on the shoulder, shoulders swaying", 8),
 "idle": ("standing in place breathing heavily, the huge chest heaving, snorting steam from the nostrils, the axe resting on the shoulder", 8),
 "attack": ("stays in side view facing left: lifts the giant battle axe high above the head with both hands, then smashes it down hard onto the ground in front, then lifts it back", 8),
 "roar": ("throws the head back and roars furiously, chest puffed out, arms spread with the axe held high, the purple runes on the arms glowing bright", 8),
 "hurt": ("flinches back from a heavy hit, head jerking back, then recovers to the standing pose", 4),
 "death": ("staggers, drops the battle axe, falls to its knees and collapses onto the ground, lying still", 8),
}
if sys.argv[1:2] == ["anim"]:
    from pixellab_api import b64
    from PIL import Image
    F = 128; src = Image.open(os.path.join(D, "src.png")).convert("RGBA"); want = sys.argv[2:]
    for name, (desc, n) in JOBS.items():
        if want and name not in want: continue
        dst = os.path.join(D, name + ".png")
        if os.path.exists(dst): continue
        fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
             "drift_threshold": 0, "direction": "west", "subject_description": SUBJ, "initial_pose": "side view facing left"})))
        st = Image.new("RGBA", (F * len(fr), F))
        for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
        st.save(dst); print(name, len(fr), flush=True)
