"""Capitão Scarps refeito em alta (p216.327) — PixelLab, a partir da pose da tela de escolha (com o tapa-olho):
1) base: edit-images-v2 põe o capitão em três-quartos olhando para a direita, âncora na mão → base-256 / base-192
2) rot: generate-8-rotations-v3 → rot-<i>.png (escolhidas: rot-side/south/north/se/ne)
3) anim: animate-with-skeleton-v3 (esqueleto estimado em cada pose; a ação é escrita pelo modelo) — perfil: parado,
   andar, correr, ataque, dor, morte; direções: andar/correr; golpes das habilidades (linhas da folha "sk").
Saída: scripts/art-src/scarps2/*.png (quadros de 192). Pula o que já existe.
Uso: python3 scripts/gerar_scarps2.py [base|rot|anim|nome…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/scarps2"); P = lambda n: os.path.join(D, n + ".png")
DESC = ("muscular pirate captain with long dark brown hair, thick beard and a black eye patch over his left eye, tattooed arms, open white shirt, "
        "long brown leather coat, red sash, dark trousers and boots, carrying a heavy black iron ship anchor")


def fit(im, W, H, fill=.96):
    bb = im.getchannel("A").getbbox(); im = im.crop(bb)
    s = min(W * fill / im.width, H * fill / im.height); r = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    c = Image.new("RGBA", (W, H)); c.alpha_composite(r, ((W - r.width) // 2, H - r.height - 2)); return c


def base():
    if os.path.exists(P("base-256")): return "base já existe"
    src = Image.open(os.path.join(ROOT, "scripts/art-src/selecao-hd/scarps-pose.png")).convert("RGBA")
    L = images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(src), "width": 256, "height": 256}],
          "image_size": {"width": 256, "height": 256}, "seed": 21, "no_background": True,
          "description": "same pirate captain, now in a three-quarter view turned towards the right, standing in a ready fighting stance, "
                         "holding the heavy black iron anchor by its shank in his right hand, the anchor hanging low beside his leg; keep the black eye patch, "
                         "long dark hair, beard, tattoos, white shirt, brown long coat, red sash, boots; crisp pixel art with clean dark outlines, same colours"})))
    L[0].save(P("base-256")); fit(L[0], 192, 192, .97).save(P("base-192")); return "base"


def rot():
    if os.path.exists(P("rot-7")): return "rot já existe"
    r = job(post("/generate-8-rotations-v3", {"first_frame": b64(P("base-192")), "first_frame_direction": "south-east", "no_background": True, "seed": 21, "description": DESC[:290]}))
    for i, im in enumerate(images_of(r)): im.save(P(f"rot-{i}"))
    return "rot"


SIDE = ("side", "east", "side")
DIRV = {"south": ("south", "south"), "north": ("north", "north"), "se": ("se", "south-east"), "ne": ("ne", "north-east")}
A = {  # nome: (pose inicial, direção, vista, ação, quadros)
    "idle": ("side", "east", "side", "idle, breathing, coat swaying", 8),
    "walk": ("side", "east", "side", "walk", 8),
    "run": ("side", "east", "side", "run", 8),
    "attack": ("side", "east", "side", "swing the heavy anchor in a big overhead arc and smash it forward", 8),
    "hurt": ("side", "east", "side", "recoil backwards from a hit", 6),
    "death": ("side", "east", "side", "fall down to the ground defeated", 8),
    # golpes das habilidades
    "sk-golpe": ("side", "east", "side", "heavy two-handed anchor slam down onto the ground in front", 8),
    "sk-giro": ("side", "east", "side", "spin around in a full circle swinging the anchor around him", 8),
    "sk-impacto": ("side", "east", "side", "leap up high and crash down slamming the anchor into the ground", 8),
    "sk-arremesso": ("side", "east", "side", "throw a barrel forward with both hands", 8),
    "sk-grito": ("side", "east", "side", "raise the fist up and shout a battle command", 8),
    "sk-bloqueio": ("side", "east", "side", "brace and block with the anchor held in front", 6),
}
for d, (f, dirn) in DIRV.items():
    for k in ("walk", "run"): A[f"dirs-{d}-{k}"] = (f, dirn, "low top-down", k, 8)


TALL = {"attack", "sk-golpe", "sk-impacto", "sk-grito"}


def anim(name):
    dst = P(name)
    if os.path.exists(dst): return name + " já existe"
    first, direc, view, act, n = A[name]; im = Image.open(P("rot-" + first)).convert("RGBA")
    if name in TALL:   # golpes por cima da cabeça / salto: quadro de 256 com o capitão embaixo (a âncora não sai do quadro)
        c = Image.new("RGBA", (256, 256)); c.alpha_composite(im, (32, 64)); im = c
    kp = post("/estimate-skeleton", {"image": b64(im)})["keypoints"]
    for q in kp:
        if "z_index" in q: q["z_index"] = round(q["z_index"])
    fr = images_of(job(post("/animate-with-skeleton-v3", {"description": DESC, "action": act, "direction": direc, "view": view,
        "first_frame": b64(im), "first_frame_keypoints": kp, "write_motion_frames": n, "no_background": True})))
    Z = im.width; out = Image.new("RGBA", (Z * (len(fr) + 1), Z)); out.alpha_composite(im, (0, 0))
    for i, f in enumerate(fr): out.alpha_composite(f.convert("RGBA").resize((Z, Z)), ((i + 1) * Z, 0))
    out.save(dst); return name


if __name__ == "__main__":
    w = sys.argv[1:] or ["base"]
    if "base" in w: print(base())
    if "rot" in w: print(rot())
    names = [x for x in w if x in A] or (list(A) if "anim" in w else [])
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(anim, names): print(r, flush=True)
