"""Ponte quebrada do prólogo (p216.323) — PixelLab generate-image-v2: metade de uma ponte de pedra dos Antigos vista de
cima, saindo da margem e terminando quebrada sobre a água (a outra metade é o espelho). Saída:
scripts/art-src/ponte/meia-<n>.png. Uso: python3 scripts/gerar_ponte_quebrada.py [n]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/ponte"); os.makedirs(D, exist_ok=True)
DESC = ("top-down view, one half of a broken ancient mossy grey stone bridge, a long straight horizontal stone walkway with low stone "
        "balustrades on both long sides, starting at the left with a stone abutment and ending on the right in a jagged broken edge "
        "with cracked crumbling stones, dark fantasy forest, pixel art, transparent background")
def one(n):
    p = os.path.join(D, f"meia-{n}.png")
    if os.path.exists(p): return p + " já existe"
    images_of(job(post("/generate-image-v2", {"description": DESC, "image_size": {"width": 192, "height": 96}, "no_background": True, "seed": 100 + n})))[0].save(p); return p
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(one, [int(a) for a in sys.argv[1:]] or [1, 2, 3]): print(r, flush=True)
