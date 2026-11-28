#!/usr/bin/env python3
"""Arte do Kraken das Profundezas (missão do navio) no PixelLab (generate-image-v2), com a imagem de referência do Rafael
(scripts/art-src/kraken/ref-usuario.png) como guia de estilo. Brutos em scripts/art-src/kraken/<k>.png (pula o que existe);
instala em assets/pixel-art/navio/kraken-*.png — o jogo usa essas imagens no lugar do desenho por código quando elas existem.
  python3 scripts/gerar_kraken_pixellab.py            (gera o que falta e instala)
  python3 scripts/gerar_kraken_pixellab.py cabeca      (só uma peça)"""
import os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64, balance
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/kraken"); OUT = os.path.join(ROOT, "assets/pixel-art/navio")
REF = Image.open(os.path.join(D, "ref-usuario.png")).convert("RGBA")
STY = ("dark fantasy pixel art, high detail, crisp dark outline, rich shading, warm purple-magenta kraken skin with ridges and scars, "
       "big round orange-peach suckers with dark centers, wet glossy highlights, terrifying sea monster. ")
P = {   # chave: (descrição, largura, altura, recorte da referência como guia)
 "cabeca": ("The head of the Kraken of the Deep rising from the sea, front view: enormous bulbous wrinkled mantle, deep ridges, barnacles and scars, "
            "two huge glowing orange-yellow eyes with black slit pupils and furious brows, a crown of short writhing tentacles around its base, "
            "dripping water. Monstrous and menacing.", 256, 224, (1050, 0, 1671, 360)),
 "tentaculo": ("A single giant kraken tentacle forming a thick arch (upside-down U), seen in 3/4 top-down view, emerging from the left, "
               "curving over and slamming down on the right, huge suckers along the underside, slime dripping.", 192, 160, (395, 215, 675, 425)),
 "tentaculo-ergue": ("A single giant kraken tentacle rearing straight up to strike, 3/4 top-down view, very thick base tapering to a curled hooked tip, "
                     "suckers along the inner curve, slime dripping, menacing.", 128, 192, (1195, 415, 1565, 690)),
}
print("saldo:", balance())
os.makedirs(OUT, exist_ok=True)
for k, (desc, w, h, box) in P.items():
    if len(sys.argv) > 1 and k not in sys.argv[1:]: continue
    raw = os.path.join(D, k + ".png")
    if not os.path.exists(raw):
        ref = REF.crop(box); ref.thumbnail((256, 256))
        body = {"description": STY + desc, "image_size": {"width": w, "height": h}, "no_background": True,
                "reference_images": [{"image": b64(ref), "size": {"width": ref.width, "height": ref.height}, "usage_description": "style and colour reference for the kraken: copy the skin colours, suckers and shading"}]}
        images_of(job(post("/generate-image-v2", body)))[0].save(raw); print("gerado", k, flush=True)
    shutil.copy(raw, os.path.join(OUT, "kraken-" + k + ".png")); print("instalado", k)
