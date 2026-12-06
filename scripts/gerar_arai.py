"""Araí (Xamã) refeita no PixelLab (p216.250) — mesmo caminho do Druida novo.
Etapa 1 (conceito): 4 opções de 128 px, de lado olhando para a direita, com a Araí atual como referência do
personagem e o Druida novo como referência de estilo (traço e tamanho de pixel dos heróis).
Saída: scripts/art-src/arai2/opcoes-<n>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_arai.py conceito"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, "scripts/art-src/arai2")
CH = os.path.join(ROOT, "assets/pixel-art/characters")
SUBJ = ("Arai, a young indigenous Brazilian warrior shaman woman, athletic, warm brown skin, long black hair in a high ponytail with a small green feather, "
        "a red war paint stripe across the eyes, jade green and leather tribal top and a short leaf-and-leather skirt with a long front cloth, "
        "jade green arm and leg wraps, barefoot, holding a long blue stone-tipped spear, dark fantasy action RPG hero")
if sys.argv[1:2] == ["conceito"]:
    ref = Image.open(os.path.join(CH, "shaman-pack-t0-body.png")).convert("RGBA").crop((0, 0, 128, 128))
    sty = Image.open(os.path.join(ROOT, "scripts/art-src/druida/druid-src.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
    L = images_of(job(post("/generate-image-v2", {"description": SUBJ + ", full body, side view facing right, standing idle pose, pixel art",
        "image_size": {"width": 128, "height": 128}, "no_background": True,
        "reference_images": [{"image": b64(ref), "size": {"width": 128, "height": 128}, "usage_description": "the character to draw: same person, outfit colors and spear"}],
        "style_image": {"image": b64(sty), "size": {"width": 128, "height": 128}}})))
    for i, im in enumerate(L): im.save(os.path.join(OUT, f"opcoes-{i}.png"))
    print(len(L), "opções")
