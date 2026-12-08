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
 "cripta": "haunted crypt forest at night: cracked violated graves and leaning tombstones among twisted black trees, open stone crypt entrance glowing sickly green, thick ground fog, cold moonlight, a shadow of a three-headed rotting hound in the mist",
 "morta": "dead forest: grey barren ash ground, leafless pale dead trees, spectral blue mist with faint floating ghost wisps, a few glowing pale funeral veil flowers, absolute silence, dim overcast light",
 "bruxa": "witch hut on stilts hidden in a dark swamp forest: crooked wooden shack with glowing emerald windows, hanging herbs and skulls, bubbling cauldron with green smoke, murky water, mysterious twilight",
 "vulcao": "inside a huge volcano caldera: rivers of glowing magma, black basalt rocks, falling ash and embers, thick smoke, giant petrified pale dragon skeleton on the rocks, red-orange light",
 "fortress": "dragon fortress forge citadel built on magma rocks: huge stone towers with dragon statues, glowing forges and anvils, molten metal channels, chains and banners, ember sparks, hot orange light",
 "bosque": "deep dark Amazon rainforest in heavy tropical rain: giant buttress-root trees, dense dark foliage, lianas, a small waterfall, two ancient stone guardian statues of twin satyr sisters with spears, misty green light",
 "rio": "underground abyss river among small islands: crystal clear turquoise water reflecting strange stars and a floating city in the sky, glowing crystals on rocky shores, small wooden pier, ethereal light",
 "forest": "Eldervale ancient enchanted forest: colossal moss-covered oak trees like pillars, hanging ivy curtains, a hidden clearing with a small ceremonial campfire and stone altar with offerings, morning mist, shafts of soft green-gold light",
}
W, H = int(os.environ.get("W", 384)), int(os.environ.get("H", 216))
for k in (sys.argv[1:] or A):
    if os.path.exists(os.path.join(D, k + "-0.png")): print("existe", k); continue
    body = {"description": A[k] + ", " + V, "image_size": {"width": W, "height": H}, "no_background": False,
            "reference_images": [{"image": b64(REF), "size": {"width": REF.width, "height": REF.height}, "usage_description": "art style reference only (same pixel art painting style and level of detail), not the subject"}]}
    for i, im in enumerate(images_of(job(post("/generate-image-v2", body)))): im.convert("RGB").save(os.path.join(D, f"{k}-{i}.png"))
    print(k, flush=True)
