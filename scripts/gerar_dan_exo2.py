"""Exoesqueleto do Dan refeito (p216.325) — PixelLab: (1) edit-images-v2 tira o piloto antigo (cabelo branco) e põe o Dan
atual (careca, barba preta, óculos de latão) na arte do exo; (2) generate-8-rotations-v3 dá as direções; (3)
animate-with-skeleton-v3 anima andar (perfil, frente, costas, diagonais), soco e parado, com o esqueleto estimado em
cada pose (as costas ficam de costas). Saída: scripts/art-src/dan/exo2-*.png (quadros de 192).
Uso: python3 scripts/gerar_dan_exo2.py [base|rot|anim]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/dan"); P = lambda n: os.path.join(D, n + ".png")
DESC = ("a big steampunk brass and iron exoskeleton mech with huge mechanical fists and glowing orange vials, piloted by a stocky bald dwarf "
        "with a thick jet black beard and brass goggles sitting in the open cockpit on its chest")


def fit(im, W, H, fill=.96):
    s = min(W * fill / im.width, H * fill / im.height); r = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    c = Image.new("RGBA", (W, H)); c.alpha_composite(r, ((W - r.width) // 2, H - r.height - 2)); return c


def base():
    if os.path.exists(P("exo2-base")): return "base já existe"
    src = Image.open(P("base-exo")).convert("RGBA")
    L = images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(src), "width": 256, "height": 256}],
          "image_size": {"width": 256, "height": 256}, "seed": 11, "no_background": True,
          "description": "replace the old white-haired pilot inside the cockpit with a dwarf who is completely bald (shiny bald scalp, brass goggles strapped "
                         "around the head) and has a thick jet black beard; remove every white hair; keep the mech exactly the same: same pose, size, colours, "
                         "brass and iron armour, glowing orange vials, pixel art style"})))
    L[0].save(P("exo2-base")); fit(L[0], 192, 192, .98).save(P("exo2-base-192")); return "base"


def rot():
    if os.path.exists(P("exo2-rot-7")): return "rot já existe"
    r = job(post("/generate-8-rotations-v3", {"first_frame": b64(P("exo2-base-192")), "first_frame_direction": "south-east", "no_background": True, "seed": 11, "description": DESC[:290]}))
    for i, im in enumerate(images_of(r)): im.save(P(f"exo2-rot-{i}"))
    return "rot"


# nome: (pose inicial, direção, ação, quadros)
A = {"side-walk": ("exo2-side", "east", "walk", 8), "side-punch": ("exo2-side", "east", "punch", 8), "side-idle": ("exo2-side", "east", "idle", 4),
     "south-walk": ("exo2-south", "south", "walk", 8), "north-walk": ("exo2-north", "north", "walk", 8),
     "se-walk": ("exo2-se", "south-east", "walk", 8), "ne-walk": ("exo2-ne", "north-east", "walk", 8)}


def anim(name):
    dst = P("exo2-" + name)
    if os.path.exists(dst): return name + " já existe"
    first, direc, act, n = A[name]; im = Image.open(P(first)).convert("RGBA")
    kp = post("/estimate-skeleton", {"image": b64(im)})["keypoints"]
    fr = images_of(job(post("/animate-with-skeleton-v3", {"description": DESC, "action": act, "direction": direc, "view": "side" if direc == "east" else "low top-down",
        "first_frame": b64(im), "first_frame_keypoints": kp, "write_motion_frames": n, "no_background": True})))
    out = Image.new("RGBA", (192 * len(fr), 192))
    for i, f in enumerate(fr): out.alpha_composite(f.convert("RGBA").resize((192, 192)), (i * 192, 0))
    out.save(dst); return name


if __name__ == "__main__":
    w = sys.argv[1:] or ["base"]
    if "base" in w: print(base())
    if "rot" in w: print(rot())
    if "anim" in w:
        with ThreadPoolExecutor(4) as ex:
            for r in ex.map(anim, A): print(r, flush=True)
