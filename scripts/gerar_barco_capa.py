"""Barco coberto do prólogo (p216.310) — sem herói, 16 direções, PixelLab.
Fonte: scripts/art-src/barco/capa/e-128.png (arte enviada pelo Rafael, de perfil com a proa para a direita, reduzida a 128).
1) poses: A-0…7 = generate-8-rotations-v3 a partir do leste; rot-22 = /rotate −22°; B-0…7 = v3 a partir de rot-22.
   As poses de cada uma das 9 direções desenhadas (e, ese, se, sse, s, ene, ne, nne, n) ficam em POSES (escolhidas a olho).
2) balanço: animate-pixminimax com 12 quadros por direção (barco balançando na água, lanternas e flâmulas) →
   scripts/art-src/barco/capa/capa-<dir>.png (quadro 0 = a pose parada).
Uso: python3 scripts/gerar_barco_capa.py poses|balanco [dir…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64, img
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/barco/capa"); F = 128
P = lambda n: os.path.join(D, n + ".png")
SUBJ = ("a small wooden rowing boat with a rounded red canvas canopy painted with a gold compass rose over the back half, "
        "wooden ribs and iron brackets, an open front deck with a barrel, crates and a sack, two oars tied along the sides, "
        "small red banners hanging on the sides and a lantern hanging on a pole at the bow, no people")
SUBJ_C = "a small wooden rowing boat with a rounded red canvas canopy with a gold compass rose, an open front deck with cargo, oars tied on the sides, small red banners and a bow lantern, no people"
DIRS = ["e", "ese", "se", "sse", "s", "ene", "ne", "nne", "n"]
POSES = dict(e="A-0", ese="B-7", se="A-7", sse="B-5m", s="A-6", ene="B-3m", ne="A-1", nne="B-1", n="A-2")   # B-5m/B-3m = espelhos
NAT = dict(e="east", se="south-east", s="south", ne="north-east", n="north")
BOB = ("the boat floats on calm water and rocks very gently up and down, the hanging lanterns flicker and sway slightly, "
       "the small cloth banners flutter softly in the breeze, the boat keeps exactly the same heading, size and position")


def v3(src, tag):
    r = job(post("/generate-8-rotations-v3", {"first_frame": b64(src), "first_frame_direction": "east", "no_background": True,
                                               "seed": 7, "description": SUBJ}))
    for i, im in enumerate(images_of(r)):
        im.save(P(f"{tag}-{i}"))


def poses():
    if not os.path.exists(P("A-7")):
        v3(P("e-128"), "A")
    if not os.path.exists(P("rot-22")):
        r = job(post("/rotate", {"image_size": {"width": F, "height": F}, "from_image": b64(P("e-128")), "from_view": "high top-down",
                                 "to_view": "high top-down", "direction_change": -22}))
        img(r["image"]).save(P("rot-22"))
    if not os.path.exists(P("B-7")):
        v3(P("rot-22"), "B")
    return "poses"


def balanco(d):
    dst = P("capa-" + d)
    if os.path.exists(dst):
        return d + " (já)"
    body = {"first_frame": b64(P(POSES[d])), "description": BOB, "frame_count": 12, "no_background": True, "drift_threshold": 0,
            "subject_description": SUBJ_C, "view": "high top-down"}
    if d in NAT:
        body["direction"] = NAT[d]
    fr = images_of(job(post("/animate-pixminimax", body)))
    st = Image.new("RGBA", (F * (len(fr) + 1), F))
    st.paste(Image.open(P(POSES[d])).convert("RGBA"), (0, 0))
    for i, f in enumerate(fr):
        st.paste(f, ((i + 1) * F, 0))
    st.save(dst)
    return d


if __name__ == "__main__":
    etapa = sys.argv[1]
    if etapa == "poses":
        print(poses())
    else:
        with ThreadPoolExecutor(5) as ex:
            for r in ex.map(balanco, sys.argv[2:] or DIRS):
                print(r, flush=True)
