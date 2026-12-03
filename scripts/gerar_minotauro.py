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
