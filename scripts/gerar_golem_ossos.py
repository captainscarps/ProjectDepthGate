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
