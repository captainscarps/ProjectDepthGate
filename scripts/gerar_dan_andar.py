"""Dan andando e correndo em todas as direções (p216.319) — PixelLab animate-with-skeleton-v3: o esqueleto é estimado
na pose parada de cada direção (rot-<dir>.png, 192×192) e o movimento ("walk" / "run", 8 quadros) é escrito pelo
modelo virado para a direção pedida, então a pose de costas continua de costas (a animação só por texto virava o Dan
de frente). Saída: scripts/art-src/dan/sk3-<dir>-<walk|run>.png (8 quadros de 192). ~3 gerações cada.
Uso: python3 scripts/gerar_dan_andar.py [dir-tipo …]"""
import os, sys, json
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/dan")
DESC = "bald dwarf engineer with a thick black beard and brass goggles, red cape, big leather backpack, brown leather clothes and apron, holding a steel wrench"
DIRS = {"south": ("rot-south", "south"), "north": ("rot-north", "north"), "se": ("rot-se", "south-east"), "ne": ("rot-ne", "north-east"), "side": ("rot-side", "east")}
def one(name):
    d, k = name.split("-"); dst = os.path.join(D, f"sk3-{name}.png")
    if os.path.exists(dst): return name + " já existe"
    src, direc = DIRS[d]; im = Image.open(os.path.join(D, src + ".png")).convert("RGBA")
    kp = post("/estimate-skeleton", {"image": b64(im)})["keypoints"]
    fr = images_of(job(post("/animate-with-skeleton-v3", {"description": DESC, "action": k, "direction": direc, "view": "low top-down" if d != "side" else "side",
        "first_frame": b64(im), "first_frame_keypoints": kp, "write_motion_frames": 8, "no_background": True})))
    out = Image.new("RGBA", (192 * len(fr), 192))
    for i, f in enumerate(fr): out.alpha_composite(f.convert("RGBA").resize((192, 192)), (i * 192, 0))
    out.save(dst); return name
if __name__ == "__main__":
    want = sys.argv[1:] or [f"{d}-{k}" for d in DIRS for k in ("walk", "run")]
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(one, want): print(r, flush=True)
