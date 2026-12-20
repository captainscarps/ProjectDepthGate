#!/usr/bin/env python3
"""Sarah, a herborista (p216.374) — PixelLab. base: edit-images-v2 sobre o quadro parado da elfa antiga (elf-1) → cabelo
cobre ondulado, olhos verdes, blusa verde de ombros de fora com friso dourado e alça marrom (como no retrato).
Etapas: python3 scripts/gerar_sarah.py base [seed…] | anim   (chave: PIXELLAB_API_KEY). Saída: scripts/art-src/sarah/*.png"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from pixellab_api import post, job, images_of, b64, balance
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/sarah")
def fit(im, w, h, k=.9):
    im = im.crop(im.getbbox()); s = min(w * k / im.width, h * k / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.NEAREST)
    o = Image.new("RGBA", (w, h)); o.paste(im, ((w - im.width) // 2, h - im.height - round(h * .04)), im); return o
DESC = ("change the woman into the herbalist Sarah: long voluminous wavy copper-orange hair falling past her shoulders (rich ginger curls with lighter highlights), "
        "bright green eyes, a dark forest-green off-the-shoulder top with a golden trim along the neckline, a brown leather strap over one shoulder, "
        "a long dark green skirt with a golden hem, brown leather boots; remove the blonde hair; keep the same pose, size and pixel art style")
if sys.argv[1:2] == ["base"]:
    seeds = [int(x) for x in sys.argv[2:]] or [3]
    src = fit(Image.open(os.path.join(ROOT, "assets/pixel-art/npc/elf-1.png")).convert("RGBA").crop((0, 0, 128, 128)), 256, 256)
    src.save(os.path.join(D, "src.png"))
    for sd in seeds:
        a = balance()["subscription"]["generations"]
        L = images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(src), "width": 256, "height": 256}],
            "image_size": {"width": 256, "height": 256}, "seed": sd, "no_background": True, "description": DESC})))
        L[0].save(os.path.join(D, f"base-{sd}.png")); print("seed", sd, "custo", a - balance()["subscription"]["generations"], flush=True)
SUBJ = "a young woman herbalist with long wavy copper-orange hair, green eyes, dark green off-the-shoulder top with gold trim, brown strap, long green skirt, brown boots"
ANIM = {"idle": ("standing still, breathing gently, hands clasped in front, the hair and skirt sway slightly, loops seamlessly", 8),
        "talk": ("talking and gesturing with one hand, small head nods, friendly expression, loops seamlessly", 8)}
if sys.argv[1:2] == ["anim"]:
    from concurrent.futures import ThreadPoolExecutor
    base = Image.open(os.path.join(D, "base-3.png")).convert("RGBA"); src = fit(base, 128, 128, .93); src.save(os.path.join(D, "src128.png"))
    def one(k):
        desc, n = ANIM[k]
        fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
              "drift_threshold": 0, "direction": "east", "subject_description": SUBJ, "initial_pose": "side view facing right, standing, hands clasped", "seed": 11})))
        st = Image.new("RGBA", (128 * len(fr), 128))
        for i, f in enumerate(fr): st.paste(f.convert("RGBA").resize((128, 128), Image.NEAREST) if f.size != (128, 128) else f.convert("RGBA"), (i * 128, 0))
        st.save(os.path.join(D, f"{k}.png")); return k, len(fr)
    a = balance()["subscription"]["generations"]
    with ThreadPoolExecutor(2) as ex: print(list(ex.map(one, ANIM)), "custo", a - balance()["subscription"]["generations"], flush=True)
