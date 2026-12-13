"""Ícones de interface desenhados (p216.321) — no lugar dos emojis: troféu e cadeado das conquistas.
PixelLab generate-image-v2 32×32 → assets/pixel-art/ui/icon-<nome>.png (24×24). Uso: python3 scripts/gerar_icones_ui.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
from PIL import Image
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/ui-icones"); os.makedirs(D, exist_ok=True); UI = os.path.join(ROOT, "assets/pixel-art/ui")
ST = ", single game ui icon, pixel art, dark outline, dark fantasy, transparent background"
I = {"trofeu": "a golden trophy cup with two handles", "cadeado": "a closed iron padlock, front view"}
for k, d in I.items():
    p = os.path.join(D, k + ".png")
    if not os.path.exists(p): images_of(job(post("/generate-image-v2", {"description": d + ST, "image_size": {"width": 32, "height": 32}, "no_background": True})))[0].save(p)
    im = Image.open(p).convert("RGBA"); im = im.crop(im.getchannel("A").getbbox())
    s = 22 / max(im.size); im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    a = np.array(im); a[..., 3] = np.where(a[..., 3] >= 110, 255, 0); a[a[..., 3] == 0] = 0; im = Image.fromarray(a)
    c = Image.new("RGBA", (24, 24)); c.alpha_composite(im, ((24 - im.width) // 2, (24 - im.height) // 2)); c.save(os.path.join(UI, f"icon-{k}.png")); print(k)
