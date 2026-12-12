"""Dan, o Tinkerer (p216.315) — PixelLab, a partir da arte do Rafael (scripts/art-src/dan/cut-dan.png).
1) base: edit-images-v2 deixa o Dan careca e com barba preta (óculos de latão na testa) → base-256.png e base-192.png
2) rot: generate-8-rotations-v3 a partir da base (três-quartos, olhando para a direita) → rot-<i>.png
3) anim: animate-pixminimax (quadros de 192, cor travada) — perfil: idle, walk, run, attack (golpe de chave), cast
   (constrói batendo com a chave), hurt, death; direções: dirs-<south|north|se|ne>-<walk|run>
4) extras: torreta-fogo, constructo-anda, constructo-soca, exo-anda, exo-soca, exo-parado, sel-idle, sel-acao
Saída: scripts/art-src/dan/*.png. Pula o que já existe. Uso: python3 scripts/gerar_dan.py [etapa|nome…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/dan"); P = lambda n: os.path.join(D, n + ".png")
SUBJ = ("Dan the tinkerer, a stocky dwarf engineer: completely bald head, thick black beard with brass beads, brass goggles with glowing orange lenses "
        "strapped on the forehead, red scarf and ragged red cape, brown leather armour with straps, belt with glowing orange vials, an apron with a gear "
        "emblem, a big backpack with a bedroll, leather gloves, a large steel wrench in his hand")


def fit(im, W, H, fill=.96):
    s = min(W * fill / im.width, H * fill / im.height); r = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    c = Image.new("RGBA", (W, H)); c.alpha_composite(r, ((W - r.width) // 2, H - r.height - 2)); return c


def strip(fr, path):
    W, H = fr[0].width, fr[0].height; s = Image.new("RGBA", (W * len(fr), H))
    for i, f in enumerate(fr): s.paste(f, (i * W, 0))
    s.save(path)


def base():
    if os.path.exists(P("base-256")): return "base já existe"
    src = fit(Image.open(P("cut-dan")).convert("RGBA"), 256, 256)
    L = images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(src), "width": 256, "height": 256}],
          "image_size": {"width": 256, "height": 256}, "seed": 7, "no_background": True,
          "description": "make the dwarf completely bald: remove all the white hair and the ponytail, a shiny bald scalp with the brass goggles strapped around it; "
                         "change the beard and the eyebrows from white to thick jet black (keep the brass beads in the beard); keep everything else exactly the same, "
                         "same pose, size, outfit, colours and pixel art style"})))
    L[0].save(P("base-256")); fit(L[0], 192, 192, .98).save(P("base-192")); return "base"


def rot():
    if os.path.exists(P("rot-7")): return "rot já existe"
    r = job(post("/generate-8-rotations-v3", {"first_frame": b64(P("base-192")), "first_frame_direction": "south-east", "no_background": True, "seed": 7, "description": SUBJ[:290]}))
    for i, im in enumerate(images_of(r)): im.save(P(f"rot-{i}"))
    return "rot"


A = {  # nome: (imagem inicial, direção, descrição, quadros)
    "idle": ("side", "east", "standing idle, breathing slowly, beard and cape gently swaying", 8),
    "walk": ("side", "east", "walking forward at a steady pace, one complete smooth walk cycle in place", 12),
    "run": ("side", "east", "running forward, one complete smooth run cycle in place, cape flowing", 12),
    "attack": ("side", "east", "swings the big steel wrench in a powerful overhead arc and strikes forward, then recovers", 8),
    "cast": ("side", "east", "kneels and quickly hammers on a device on the ground with the wrench, sparks flying, then stands up", 8),
    "hurt": ("side", "east", "recoils backwards from a hit, then recovers", 8),
    "death": ("side", "east", "staggers and falls down to the ground defeated", 8),
}
BACK = ", seen from behind: his back and backpack stay facing the viewer for the whole animation, he never turns around"
for d in ("south", "north", "se", "ne"):
    A[f"dirs-{d}-walk"] = (d, {"south": "south", "north": "north", "se": "south-east", "ne": "north-east"}[d], "walking forward at a steady pace, a full walk cycle in place" + (BACK if d in ("north", "ne") else ""), 8)
    A[f"dirs-{d}-run"] = (d, {"south": "south", "north": "north", "se": "south-east", "ne": "north-east"}[d], "running forward, a full run cycle in place" + (BACK if d in ("north", "ne") else ""), 8)
FIRST = {"side": "rot-side", "south": "rot-south", "north": "rot-north", "se": "rot-se", "ne": "rot-ne"}   # escolhidas a olho (ver rot-*.png)


def anim(name):
    dst = P(name)
    if os.path.exists(dst): return name + " já existe"
    first, direc, desc, n = A[name]
    im = Image.open(P(FIRST[first])).convert("RGBA")
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(im), "description": desc, "frame_count": n, "no_background": True, "drift_threshold": 0,
                                                  "direction": direc, "subject_description": SUBJ[:290], "view": "low top-down" if name.startswith("dirs-") else "side"})))
    strip([im] + fr[1:] if len(fr) > n else fr, dst); return name


if __name__ == "__main__":
    want = sys.argv[1:]
    if "base" in want: print(base())
    if "rot" in want: print(rot())
    names = [w for w in want if w in A] or ([k for k in A] if "anim" in want else [])
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(anim, names): print(r, flush=True)
