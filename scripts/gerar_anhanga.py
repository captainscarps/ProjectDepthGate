"""Anhangá refeito (p216.209) — chefe final das Profundezas Amazônicas.
Etapa 1 (conceito): generate-image-v2 128 px, 4 opções, usando a referência que o usuário mandou
(scripts/art-src/anhanga/referencia.jpg: máscara de crânio de cervo com galhada, juba de pelo, pintura vermelha, tanga
com losangos, pernas de cervo e cajado com olho) só como referência de personagem; o estilo é o pixel art do jogo.
Saída: scripts/art-src/anhanga/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_anhanga.py conceito"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/anhanga")
DESC = ("Anhanga, a tall lean forest spirit guardian: a white deer skull mask with large branching antlers, a shaggy grey fur mane "
        "over the shoulders, pale grey skin with red stripe body paint on the chest and thighs, a white loincloth with a black diamond "
        "pattern, digitigrade deer legs with black hooves, holding a tall carved wooden staff topped with a spear blade with an eye symbol, "
        "the other hand raised with long claws, mysterious and menacing")
STYLE = ("full body, side view facing left, standing on the ground, detailed pixel art boss sprite for a dark fantasy action RPG, "
         "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
if sys.argv[1:2] == ["conceito"] and not os.path.exists(os.path.join(D, "opcoes-0.png")):
    ref = Image.open(os.path.join(D, "referencia.jpg")).convert("RGBA"); ref.thumbnail((256, 256))
    body = {"description": DESC + ", " + STYLE, "image_size": {"width": 128, "height": 128}, "no_background": True,
            "reference_images": [{"image": b64(ref), "size": {"width": ref.width, "height": ref.height},
                                  "usage_description": "character design reference (mask, antlers, mane, body paint, loincloth, deer legs, staff); redraw it in pixel art"}]}
    for i, im in enumerate(images_of(job(post("/generate-image-v2", body)))): im.save(os.path.join(D, f"opcoes-{i}.png"))
    print("conceito ok")
