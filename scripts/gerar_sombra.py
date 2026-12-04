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

