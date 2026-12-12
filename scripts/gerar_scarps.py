"""Capitão Scarps jogável (p216.311) — PixelLab, no esquema das armaduras do ferreiro (mesmas animações do Samurai).
Referências: art-src/scarps/ref-front.png (edit-images-v2 sobre o Samurai parado: capitão pirata musculoso, cabelo e
barba castanhos, camisa branca aberta, colete de couro, faixa vermelha, casaco longo, âncora de ferro como arma) e
ref-back.png (o mesmo de costas, sobre o Samurai andando para cima).
transfer-outfit-v2 aplica o capitão nas MESMAS animações do Samurai (scripts/art-src/samurai/*.png, 192×192, 3 quadros
por pedido) trocando a katana pela âncora → scripts/art-src/armaduras/scarps-<anim>.png; as folhas do jogo saem de
build_armaduras_unicas.py scarps (berserker-scarps-body/-dirs/-sk.png).
Uso: python3 scripts/gerar_scarps.py ref-back | [anim…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "scripts/art-src/samurai"); O = os.path.join(ROOT, "scripts/art-src/armaduras"); K = os.path.join(ROOT, "scripts/art-src/scarps"); F = 192
FRONT = os.path.join(K, "ref-front.png"); BACK = os.path.join(K, "ref-back.png")
SIDE = "side view facing right"
ANIMS = {"idle": (FRONT, "the captain stands facing right in three-quarter view"), "walk": (FRONT, SIDE + ", walking"), "run": (FRONT, SIDE + ", running"),
         "attack": (FRONT, SIDE + ", swinging the heavy iron anchor in a big arc"),          "hurt": (FRONT, SIDE + ", getting hit"), "death": (FRONT, SIDE + ", falling down defeated"),
         "sk-slam": (FRONT, SIDE + ", slamming the anchor down on the ground"), "sk-spin": (FRONT, SIDE + ", spinning around with the anchor on its chain")}
# direções: só andando (folha "dirs" de 4 linhas; correr usa a mesma caminhada mais rápida) — economiza créditos
for d, ref, h in [("south", FRONT, "front view, walking toward the viewer"), ("se", FRONT, "three-quarter front view, walking down-right"),
                  ("north", BACK, "back view, walking away from the viewer"), ("ne", BACK, "three-quarter back view, walking up-right away from the viewer")]:
    ANIMS[f"dirs-{d}"] = (ref, h)
    for m in ("walk", "run"):                                           # p216.317: dirs2 (andar e correr) como o Samurai
        ANIMS[f"dirs2-{d}-{m}"] = (ref, h.replace("walking", "running") if m == "run" else h)
EXTRA = ("keep exactly the same pose, motion and body position of each frame; change the character into the pirate captain of the reference "
         "(hair, beard, white shirt, leather vest, red sash, long brown coat, boots) and replace the katana with the heavy black iron ship anchor "
         "of the reference, held the same way the sword was held; no helmet, no armor, no mask")


def chunks(n):
    out, i = [], 0
    while i < n:
        if n - i == 4: out += [(i, i + 2), (i + 2, n)]; break
        out.append((i, min(n, i + 3))); i += 3
    if out and out[-1][1] - out[-1][0] == 1:
        a, b = out.pop(); out[-1] = (out[-1][0], b - 1); out.append((b - 2, b))
    return out


def ref_back():
    if os.path.exists(BACK): return "ref-back já existe"
    st = Image.open(os.path.join(A, "dirs2-north-walk.png")).convert("RGBA").crop((0, 0, F, F))
    D = ("Turn this character, seen from the back, into the pirate captain of the reference seen from behind: long wavy dark brown hair, "
         "long ragged dark brown coat with gold trim, red sash, dark trousers and tall leather boots, a heavy black iron ship anchor held in the right hand "
         "instead of the katana; no helmet, no armor; same pose, size and position as the original, dark fantasy pixel art, transparent background")
    L = images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(st), "width": F, "height": F}],
                                                "image_size": {"width": F, "height": F}, "description": D, "seed": 7, "no_background": True})))
    L[0].save(BACK); return "ref-back"


def one(name):
    dst = os.path.join(O, f"scarps-{name}.png")
    if os.path.exists(dst): return name + " já existe"
    st = Image.open(os.path.join(A, name + ".png")).convert("RGBA")
    n = st.width // F
    fr = [st.crop((i * F, 0, i * F + F, F)) for i in range(n)]; out = [None] * n
    ref, hint = ANIMS[name]
    for x, y in chunks(n):
        r = job(post("/transfer-outfit-v2", {"reference_image": {"image": b64(ref), "size": {"width": F, "height": F}},
            "frames": [{"image": b64(f), "size": {"width": F, "height": F}} for f in fr[x:y]], "image_size": {"width": F, "height": F},
            "no_background": True, "additional_instructions": hint + "; " + EXTRA, "seed": 7}))
        for i, im in zip(range(x, y), images_of(r)): out[i] = im
    sh = Image.new("RGBA", (F * n, F))
    for i, im in enumerate(out): sh.paste(im if im is not None else fr[i], (i * F, 0))
    sh.save(dst); return f"{name} {n}"


if __name__ == "__main__":
    want = sys.argv[1:] or list(ANIMS)
    if "ref-back" in want:
        print(ref_back()); want = [w for w in want if w != "ref-back"]
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(one, want): print(r, flush=True)
