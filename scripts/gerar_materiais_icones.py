"""Ícones dos materiais da forja (madeira e água), PixelLab create-image-pro-flash 80x80 → assets/pixel-art/ui/materiais/<id>.png
Uso: python3 scripts/gerar_materiais_icones.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(R, "assets/pixel-art/ui/materiais"); os.makedirs(D, exist_ok=True)
B = "single fantasy RPG inventory item icon, pixel art, bold dark outline, warm hand painted shading, big readable shape filling the frame, centered, no text, no background: "
M = {"madeira": B + "three short chopped firewood logs stacked in a small bundle, brown bark and pale cut ends with growth rings",
     "agua": B + "a round wooden bucket with iron hoops and rope handle, full to the brim with clear bright blue water"}
for k, d in M.items():
    p = os.path.join(D, k + ".png")
    if not os.path.exists(p): images_of(job(post("/create-image-pro-flash", {"description": d, "image_size": {"width": 80, "height": 80}, "no_background": True})))[0].save(p)
    print(k, "ok")
