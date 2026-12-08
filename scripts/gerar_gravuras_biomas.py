"""Gravuras dos biomas do Códice (p216.278) — PixelLab generate-image-v2, paisagem 16:9, estilo da gravura da Glacial.
Saída: scripts/art-src/gravuras-biomas/<id>-<n>.png (pula o que já existe). Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_gravuras_biomas.py id…"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/gravuras-biomas"); os.makedirs(D, exist_ok=True)
REF = Image.open(os.path.join(ROOT, "assets/images/codex_maps/map_glacial.jpg")).convert("RGB").resize((256, 144), Image.LANCZOS)
V = "dark fantasy pixel art landscape illustration, wide cinematic side view, detailed layered background, atmospheric light and fog, rich moody palette, no text, no characters in foreground"
A = {
 "forest": "Eldervale ancient enchanted forest: colossal moss-covered oak trees like pillars, hanging ivy curtains, a hidden clearing with a small ceremonial campfire and stone altar with offerings, morning mist, shafts of soft green-gold light",
}
W, H = int(os.environ.get("W", 384)), int(os.environ.get("H", 216))
for k in (sys.argv[1:] or A):
    if os.path.exists(os.path.join(D, k + "-0.png")): print("existe", k); continue
    body = {"description": A[k] + ", " + V, "image_size": {"width": W, "height": H}, "no_background": False,
            "reference_images": [{"image": b64(REF), "size": {"width": REF.width, "height": REF.height}, "usage_description": "art style reference only (same pixel art painting style and level of detail), not the subject"}]}
    for i, im in enumerate(images_of(job(post("/generate-image-v2", body)))): im.convert("RGB").save(os.path.join(D, f"{k}-{i}.png"))
    print(k, flush=True)
