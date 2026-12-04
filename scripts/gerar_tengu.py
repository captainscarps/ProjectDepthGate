"""Senhor Tengu refeito (p216.211) — Guardião das Ilhas.
Etapa 1 (conceito): generate-image-v2 128 px, 4 opções, perfil olhando para a esquerda.
Saída: scripts/art-src/tengu/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_tengu.py conceito"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/tengu"); os.makedirs(D, exist_ok=True)
DESC = ("the Tengu Lord, a Japanese mountain yokai warrior: a red tengu face with a very long nose, fierce eyes and bushy white eyebrows, "
        "long wild white hair, large black crow wings on the back, a small black tokin cap, dark crimson and black samurai-monk robes with a "
        "rope belt, prayer beads, wooden geta sandals, holding a curved katana in one hand and a feather fan in the other")
STYLE = ("full body, side view facing left, standing on the ground, detailed pixel art boss sprite for a dark fantasy action RPG, "
         "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
if sys.argv[1:2] == ["conceito"] and not os.path.exists(os.path.join(D, "opcoes-0.png")):
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": DESC + ", " + STYLE, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    print("conceito ok")
