"""Peças da Fazenda do Ziel que não vêm no pacote (p216.398) — PixelLab generate-image-v2, com peças do pacote da fazenda (Winlu) como
referência de estilo. O pacote fica FORA do repositório (a licença não deixa redistribuir): FARM_PACK=<pasta "Farm tilesheet">.
Saída: scripts/art-src/fazenda/<peça>-<i>.png.   Uso: FARM_PACK=... PIXELLAB_API_KEY=... python3 scripts/gerar_fazenda_pecas.py [peças…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/fazenda"); os.makedirs(D, exist_ok=True)
PK = os.environ["FARM_PACK"]; TS = Image.open(os.path.join(PK, "tilesets/Fantasy_farm.png")).convert("RGBA")
COOP = TS.crop((288, 112, 384, 300)); TROUGH = TS.crop((192, 460, 384, 506)); WM = Image.open(os.path.join(PK, "characters/!$Windmill.png")).convert("RGBA").crop((130, 60, 300, 432))
V = ", detailed 16-bit pixel art prop for a top-down fantasy farm RPG, 3/4 front view from slightly above, dark weathered brown wood, crisp pixels, thin dark outline, soft light from the upper left, muted natural colors, no ground, no grass, no cast shadow, no text, isolated on transparent background"
P = {
 "celeiro": (400, 344, WM, "a large medieval barn seen from the front, wide thatched straw gable roof with wooden ridge beam, dark log plank walls, big closed wooden double doors in the center, small hay loft window above the doors, log corners"),
 "canil": (112, 96, COOP, "a sturdy wooden dog kennel house with a round arched open doorway and a sloped plank roof, a bone shaped emblem above the door"),
 "toca": (144, 112, None, "a wolf den, mossy grey boulders stacked forming a low cave with a dark opening in the front"),
 "casagato": (80, 128, COOP, "a tall wooden cat tower house, two small plank cabins stacked with round holes, a rope wrapped post and a small platform on top"),
 "ratos": (128, 80, COOP, "a long low wooden rodent hutch with three small round burrow holes in the front, plank roof with some straw sticking out"),
 "poleiro": (128, 144, None, "a bare branching perch tree with thick twisting brown branches without leaves, two small twig nests and a hanging wooden bird feeder"),
 "banho": (48, 56, None, "a small grey stone bird bath with blue water"),
 "arco": (208, 160, TROUGH, "a wooden farm entrance gate arch, two thick log posts joined by a wide horizontal blank wooden sign board hanging at the top, open passage below, see-through opening"),
 "placa": (48, 56, TROUGH, "a small blank wooden sign board on a single post"),
 "espantalho": (64, 96, None, "a scarecrow with straw hat, patched brown shirt, straw hands, on a wooden cross pole"),
 "carroca": (128, 104, TROUGH, "a wooden two wheeled hand cart loaded with golden hay, seen from the side"),
 "arvore": (160, 176, None, "a big leafy oak tree with a dense rounded canopy of layered dark teal green leaves, thick twisted brown trunk with roots"),
 "macieira": (112, 128, None, "an apple tree with a round dense dark teal green leafy canopy full of small red apples, short brown trunk"),
 "rocha": (72, 56, None, "a low grey green mossy boulder made of angular facets"),
 "arbusto": (64, 48, None, "a low dense leafy bush with dark teal green leaves"),
 "tronco": (104, 56, None, "a fallen hollow dark brown log with bark and a bit of moss, lying horizontally"),
 "machado": (64, 64, None, "a tree stump with a small axe stuck in it"),
 "barris": (112, 96, TROUGH, "three wooden barrels with grey iron hoops, one lying on its side, and two linen grain sacks"),
}
def go(k):
    w, h, ref, d = P[k]; q = {"description": d + V, "image_size": {"width": w, "height": h}, "no_background": True}
    if ref is not None: q["reference_images"] = [{"image": b64(ref), "size": {"width": ref.width, "height": ref.height}, "usage_description": "art style reference only: same wood colors, pixel density, outline and shading"}]
    try: r = images_of(job(post("/generate-image-v2", q)))
    except Exception as e: return print(k, "ERRO", str(e)[:200], flush=True)
    for i, im in enumerate(r): im.save(os.path.join(D, f"{k}-{i}.png"))
    print(k, len(r), r[0].size, flush=True)
with ThreadPoolExecutor(3) as ex: list(ex.map(go, sys.argv[1:] or P))
