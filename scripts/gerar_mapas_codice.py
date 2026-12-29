"""Ilustrações das regiões novas do Códice (PixelLab pixflux, 400x224, 1 geração cada) → assets/images/codex_maps/map_<id>.jpg
Uso: PIXELLAB_API_KEY=… python3 scripts/gerar_mapas_codice.py [ids]   (sem --gerar só remonta a partir de scripts/art-src/codice-mapas)"""
import base64, io, json, os, sys, urllib.request
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = R + "/scripts/art-src/codice-mapas"; os.makedirs(SRC, exist_ok=True)
E = ", side view landscape scene illustration, dark fantasy pixel art, detailed 16-bit game background, dramatic lighting, rich shading, no text, no characters, no user interface"
P = {
 "industrial": "steampunk industrial city street at dusk, brick factories with tall smoking chimneys, copper pipes, big brass gears, gas street lamps, glowing orange furnace gate at the end of a cobblestone street, wet pavement reflections",
 "rio2": "stormy ocean at night with huge waves around small rocky islets joined by narrow stone paths, heavy rain, purple lightning, giant dark tentacles rising from a whirlpool in the distance, green eerie glow",
 "mansao": "abandoned victorian mansion on a hill in a violent thunderstorm at night, iron gate, dead garden, broken windows with faint yellow light, lightning bolt behind the roof",
 "kagoshima": "feudal japanese canal city at dusk, white walled houses with dark tiled roofs, stone bridge over a calm canal, wooden boats, weeping willows, glowing red paper lanterns, a smoking volcano on the horizon, drifting ash",
 "dorf": "vast underground cave with grey basalt walls, glowing blue cobalt crystal veins, luminous hanging vines, moss clearing, stalagmites, abandoned mine cart and wooden supports",
 "navio": "old wooden galleon with torn dark sails on a stormy sea at night, glowing lanterns, rain, a green magical rift crack glowing on the deck, big waves",
 "coliseu": "ancient stone arena coliseum seen from the sand floor, round tiers of seats, purple banners, burning braziers, marble throne on the balcony, golden sunset light",
 "morada": "peaceful lake at sunset with a wooden pier and a cozy log cabin with smoke in the chimney, behind it a farm with a windmill, red barn, golden wheat field, green forest, warm light",
}
CORTE = {"dorf": (0, 16, 400, 200), "coliseu": (0, 0, 372, 208)}   # faixas pretas e rabiscos de canto que o gerador deixou
ids = [a for a in sys.argv[1:] if a in P] or list(P)
for k in ids:
    f = f"{SRC}/{k}.png"
    if "--gerar" in sys.argv:
        q = urllib.request.Request("https://api.pixellab.ai/v1/generate-image-pixflux", json.dumps({"description": P[k] + E, "image_size": {"width": 400, "height": 224}, "no_background": False, "text_guidance_scale": 9}).encode(), {"Authorization": "Bearer " + os.environ["PIXELLAB_API_KEY"], "Content-Type": "application/json"})
        r = json.load(urllib.request.urlopen(q, timeout=180)); Image.open(io.BytesIO(base64.b64decode(r["image"]["base64"].split(",")[-1]))).convert("RGB").save(f); print(k, r.get("usage"))
    a = Image.open(f).convert("RGB"); a = a.crop(CORTE[k]) if k in CORTE else a; a.resize((a.width * 3, a.height * 3), 0).save(f"{R}/assets/images/codex_maps/map_{k}.jpg", quality=90, subsampling=0)
