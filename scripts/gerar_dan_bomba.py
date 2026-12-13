"""Bomba do Dan no chão (p216.320) — PixelLab generate-image-v2 48×48: a bomba de engrenagem que ele planta.
Saída: scripts/art-src/dan/bomba.png → assets/pixel-art/characters/dan-bomba.png (build no fim).
Uso: python3 scripts/gerar_dan_bomba.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
from PIL import Image
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p = os.path.join(ROOT, "scripts/art-src/dan/bomba.png")
if not os.path.exists(p):
    images_of(job(post("/generate-image-v2", {"description": "a round black iron steampunk bomb with brass bands, rivets and a small gear, short lit fuse on top, sitting on the ground, low top-down view, pixel art, dark outline, transparent background",
        "image_size": {"width": 48, "height": 48}, "no_background": True})))[0].save(p)
im = Image.open(p).convert("RGBA"); im = im.crop(im.getchannel("A").getbbox())
a = np.array(im); a[..., 3] = np.where(a[..., 3] >= 110, 255, 0); a[a[..., 3] == 0] = 0; im = Image.fromarray(a)
c = Image.new("RGBA", (48, 48)); c.alpha_composite(im, ((48 - im.width) // 2, 48 - im.height - 2)); c.save(os.path.join(ROOT, "assets/pixel-art/characters/dan-bomba.png"))
print("ok", im.size)
