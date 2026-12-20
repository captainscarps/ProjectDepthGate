#!/usr/bin/env python3
"""Alline refeita para parecer com o retrato (p216.374) — PixelLab. Só a cabeça muda (pele morena sem sardas, orelhas redondas, um ramo de louro
de um lado em vez da coroa, cabelo castanho-avermelhado ondulado, brinco de pérola); roupa e pose iguais.
Etapas: python3 scripts/gerar_alline.py base [seed…] | anim   (chave: PIXELLAB_API_KEY). Saída: scripts/art-src/alline2/*.png
A folha do jogo é alline.png: 12 colunas × 5 linhas de 120×180 (idle 0-6 · idle2 12-18 · walk 24-31 · talk 36-43 · special 48-54)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from pixellab_api import post, job, images_of, b64, balance
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/alline2")
OLD = os.path.join(D, "alline-old.png")
if not os.path.exists(OLD): Image.open(os.path.join(ROOT, "assets/pixel-art/npc/alline.png")).save(OLD)
def fit(im, w, h, k=.9):
    im = im.crop(im.getbbox()); s = min(w * k / im.width, h * k / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.NEAREST)
    o = Image.new("RGBA", (w, h)); o.paste(im, ((w - im.width) // 2, h - im.height - round(h * .03)), im); return o
DESC = ("change only the head of the woman: warm tanned skin without freckles, ROUND ears (remove the pointed elf ears), remove the full leaf wreath and put a single small "
        "sprig of green laurel leaves tucked at one side of her head, long wavy chestnut-auburn hair with a few loose strands, a small pearl drop earring, a warm friendly smile; "
        "keep the olive vest with gold trim, dark sleeves, belt pouches, dark trousers, boots, the same pose, size and pixel art style")
def frame0(): return Image.open(OLD).convert("RGBA").crop((0, 0, 120, 180))
if sys.argv[1:2] == ["base"]:
    src = fit(frame0(), 256, 256, .95); src.save(os.path.join(D, "src.png"))
    for sd in [int(x) for x in sys.argv[2:]] or [3]:
        L = images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(src), "width": 256, "height": 256}],
            "image_size": {"width": 256, "height": 256}, "seed": sd, "no_background": True, "description": DESC})))
        L[0].save(os.path.join(D, f"base-{sd}.png")); print("seed", sd, flush=True)
SUBJ = "a young woman with long wavy chestnut-auburn hair, a green laurel sprig at one side of her head, pearl earring, olive vest with gold trim, dark sleeves, belt pouches, dark trousers and boots"
ANIM = {"idle": ("standing still with one hand on her hip, breathing gently, hair swaying slightly, loops seamlessly", 8),
        "idle2": ("standing relaxed, shifting her weight slightly and glancing around with a small smile, loops seamlessly", 8),
        "walk": ("walking at a calm pace, natural alternating steps, loops seamlessly", 8),
        "talk": ("talking and gesturing with one hand, small head nods, friendly expression, loops seamlessly", 8),
        "special": ("laughing happily and waving one hand, then returning to standing, loops seamlessly", 8)}
if sys.argv[1:2] == ["anim"]:
    from concurrent.futures import ThreadPoolExecutor
    src = fit(Image.open(os.path.join(D, "base-3.png")).convert("RGBA"), 192, 192, .95); src.save(os.path.join(D, "src192.png"))
    def one(k):
        desc, n = ANIM[k]
        fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
              "drift_threshold": 0, "direction": "south-east", "subject_description": SUBJ, "initial_pose": "three-quarter view facing right, standing, one hand on hip", "seed": 11})))
        fr = [f.convert("RGBA") for f in fr]; W, H = fr[0].size
        st = Image.new("RGBA", (W * len(fr), H))
        for i, f in enumerate(fr): st.paste(f, (i * W, 0))
        st.save(os.path.join(D, f"{k}.png")); return k, len(fr), (W, H)
    a = balance()["subscription"]["generations"]
    with ThreadPoolExecutor(5) as ex: print(list(ex.map(one, ANIM)), "custo", a - balance()["subscription"]["generations"], flush=True)
