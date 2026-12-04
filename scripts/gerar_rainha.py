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
