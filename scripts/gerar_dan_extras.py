"""Dan, o Tinkerer (p216.315) — extras PixelLab a partir das artes do Rafael (scripts/art-src/dan/cut-*.png):
torreta atirando, constructo andando e socando, exoesqueleto parado/andando/socando (como inimigos: perfil virado
para a direita; o outro lado é o espelho) e a tela de escolha (pose, respiração e ação). Pula o que já existe.
Uso: python3 scripts/gerar_dan_extras.py"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
from gerar_dan import fit, strip, SUBJ
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/dan"); P = lambda n: os.path.join(D, n + ".png")
EXO = os.path.join(D, "base-exo.png")
for k, n in (("torreta", 128), ("constructo", 192), ("exo", 256)):
    p = P(f"base-{k}")
    if not os.path.exists(p): fit(Image.open(P(f"cut-{k}")).convert("RGBA"), n, n).save(p)
T = {
    "torreta-fogo": ("base-torreta", 8, "a steampunk gatling turret firing: the three barrels spin and flash with muzzle fire, recoil shakes the gun, the orange vials glow brighter", "a steampunk brass and iron gatling turret on four mechanical legs with glowing orange vials", "east"),
    "constructo-anda": ("base-constructo", 8, "walking forward with heavy mechanical steps, a full walk cycle in place, the furnace in its chest glowing", "a steampunk brass and iron golem construct robot with glowing orange eyes and a furnace chest", "east"),
    "constructo-soca": ("base-constructo", 8, "throws a heavy forward punch with its right fist, then pulls back", "a steampunk brass and iron golem construct robot with glowing orange eyes and a furnace chest", "east"),
    "exo-parado": ("base-exo", 8, "idle, the mech breathes steam, the orange vials pulse, the dwarf pilot inside looks around", "a big steampunk brass and iron exoskeleton mech piloted by a bald dwarf with a black beard sitting in the open cockpit", "east"),
    "exo-anda": ("base-exo", 8, "walking forward with heavy stomping mechanical steps, a full walk cycle in place, the dwarf pilot stays inside", "a big steampunk brass and iron exoskeleton mech piloted by a bald dwarf with a black beard sitting in the open cockpit", "east"),
    "exo-soca": ("base-exo", 8, "throws a powerful forward punch with its huge right mechanical fist, then pulls back, the dwarf pilot stays inside", "a big steampunk brass and iron exoskeleton mech piloted by a bald dwarf with a black beard sitting in the open cockpit", "east"),
    "sel-idle": ("base-256", 8, "slow idle breathing, the black beard and red cape gently swaying, the goggle lenses glowing softly", SUBJ, "south"),
    "sel-acao": ("base-256", 24, "pulls the glowing goggles down over his eyes, raises the big steel wrench and spins it once in his hand, pumps his fist proudly, then pushes the goggles back up onto his bald head and returns to his stance. Only one wrench.", SUBJ, "south"),
}


def one(name):
    if os.path.exists(P(name)): return name + " já existe"
    first, n, desc, subj, d = T[name]
    im = Image.open(P(first)).convert("RGBA")
    body = {"first_frame": b64(im), "description": desc, "frame_count": n, "no_background": True, "drift_threshold": 0, "direction": d, "subject_description": subj[:290]}
    if name in ("sel-acao", "constructo-soca", "exo-soca", "exo-parado", "torreta-fogo"): body["last_frame"] = b64(im)
    strip(images_of(job(post("/animate-pixminimax", body))), P(name)); return name


with ThreadPoolExecutor(4) as ex:
    for r in ex.map(one, T): print(r, flush=True)
