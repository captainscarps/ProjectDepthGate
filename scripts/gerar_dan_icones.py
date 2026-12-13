"""Ícones do Dan (p216.315) — PixelLab generate-image-v2 (32×32, reduzidos a 24 no build): armas de ferramenta e
construídas e as habilidades (bomba, torreta, canhão, constructo, vapor, exoesqueleto, golpe de chave).
Saída: scripts/art-src/dan/icones/<nome>.png. Uso: python3 scripts/gerar_dan_icones.py"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/dan/icones"); os.makedirs(D, exist_ok=True)
ST = ", single game inventory icon, pixel art, dark outline, steampunk brass and steel, transparent background"
I = {
 "chave": "a large steel adjustable wrench", "martelo": "a riveting hammer with a brass head", "cano": "a heavy red pipe wrench",
 "boca": "a double-ended steel spanner", "manopla": "a hydraulic brass gauntlet with pistons", "serra": "a steam-powered circular saw with a brass motor",
 "pistao": "a piston-powered war hammer with glowing orange steam vents", "eletrica": "an electric wrench crackling with blue sparks",
 "ab-golpe": "a steel wrench striking with an orange impact burst", "ab-torreta": "a small steampunk gatling turret on mechanical legs",
 "ab-canhao": "a small steampunk cannon turret firing an orange shell", "ab-constructo": "the head of a brass steam golem robot with glowing orange eyes",
 "ab-vapor": "a burst of white hot steam with brass gears", "ab-exo": "a steampunk brass exoskeleton mech fist",
 "ab-bomba": "a round black steampunk bomb with brass bands and a lit sparking fuse",   # p216.320: Bomba de Engrenagem
}
def one(k):
    p = os.path.join(D, k + ".png")
    if os.path.exists(p): return k + " já existe"
    images_of(job(post("/generate-image-v2", {"description": I[k] + ST, "image_size": {"width": 32, "height": 32}, "no_background": True})))[0].save(p); return k
with ThreadPoolExecutor(5) as ex:
    for r in ex.map(one, I): print(r, flush=True)
