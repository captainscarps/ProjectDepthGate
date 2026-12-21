#!/usr/bin/env python3
"""Água animada da Maré feita no PixelLab (p216.379): cachoeiras, ondas, arrebentação e o redemoinho da poça central.
Primeiro quadro: pixflux (texto → imagem, fundo transparente) ou uma peça do pack (cachoeira/); animação: animate-pixminimax (256 px).
Tiras em scripts/art-src/agua/<nome>.png (quadros 256×256 lado a lado). Uso: PIXELLAB_API_KEY=$(cat ~/.depthgate-keys/.pxl) python3 scripts/gerar_agua_pixellab.py <etapa> [nome…]
  etapa "anim": anima as opções escolhidas (scripts/gerar_agua_opcoes.py gera os primeiros quadros)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64, balance
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/agua"); F = 256
os.makedirs(D, exist_ok=True)
# primeiros quadros gerados do zero (128×128; ampliados 2× para 256)
BASES = {
 "onda": "a single large stormy sea wave crest rolling, dark blue-teal water with a curling white foam crest, top-down three-quarter view, pixel art, transparent background",
 "arrebentacao": "a sea wave crashing against dark wet rocks with white spray and foam splashing up, top-down three-quarter view, pixel art, transparent background",
 "redemoinho": "a swirling dark blue whirlpool vortex of water with white foam spirals, top-down view, pixel art, transparent background",
 "espuma": "a patch of white sea foam bubbles floating on dark stormy water, top-down view, pixel art, transparent background",
}
ANIM = {   # nome: (primeiro quadro, descrição do movimento, quadros, sem fundo?)
 "cachoeira-a": ("pack:cachoeira/opcoes-0.png", "the waterfall pours down continuously over the rock, bright streaks of water sliding downward, mist and foam swirling and rising at the bottom pool", 8, True),
 "cachoeira-b": ("pack:cachoeira/opcoes-2.png", "the waterfall pours down continuously, bright streaks of water sliding downward, mist and foam swirling and rising at the bottom", 8, True),
 "mar-a": ("agua:mar/opcoes-2.png", "the violent stormy sea churns, waves rolling and surging across the whole image, white foam streaks drifting and breaking, the water constantly moving", 8, False),
 "mar-b": ("agua:mar/opcoes-3.png", "the violent stormy sea churns, big waves rolling to the right across the whole image, white foam crests drifting and breaking, the water constantly moving", 8, False),
 "redemoinho": ("agua:redemoinho/opcoes-0.png", "the water spins around the whirlpool continuously, the foam spirals rotating, the vortex pulling inward", 8, True),
 "arrebentacao": ("agua:arrebentacao/opcoes-0.png", "waves surge and crash against the rocks, white spray bursting upward and falling, foam sliding back down", 8, True),
}
def first(spec):
    if spec.startswith("pack:"):
        im = Image.open(os.path.join(ROOT, "scripts/art-src/ilhas", spec[5:])).convert("RGBA")
    elif spec.startswith("agua:"):
        im = Image.open(os.path.join(D, spec[5:])).convert("RGBA")
    else:
        im = Image.open(os.path.join(D, spec)).convert("RGBA")
    if im.size != (F, F):
        c = Image.new("RGBA", (F, F)); k = max(1, F // max(im.size)); im = im.resize((im.width * k, im.height * k), Image.NEAREST); c.paste(im, ((F - im.width) // 2, (F - im.height) // 2)); im = c
    return im
etapa = sys.argv[1]; nomes = sys.argv[2:]
if etapa == "base":
    for n, d in BASES.items():
        if nomes and n not in nomes: continue
        for i in range(3):   # 3 opções por tema (escolha manual)
            dst = os.path.join(D, f"opcoes-{n}-{i}.png")
            if os.path.exists(dst): continue
            lr = job(post("/create-image-pixflux", {"description": d, "image_size": {"width": 128, "height": 128}, "no_background": True, "view": "high top-down"}))
            images_of(lr)[0].save(dst); print("base", n, i, flush=True)
else:
    for n, (src, desc, k, nb) in ANIM.items():
        if nomes and n not in nomes: continue
        dst = os.path.join(D, n + ".png")
        if os.path.exists(dst): continue
        a = balance()["subscription"]["generations"]
        fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(first(src)), "description": desc, "frame_count": k, "no_background": nb, "drift_threshold": 0, "direction": "south",
             "subject_description": desc.split(",")[0], "initial_pose": "static"})))
        st = Image.new("RGBA", (F * len(fr), F))
        for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
        st.save(dst); b = balance()["subscription"]["generations"]; print("anim", n, len(fr), f"custo {a-b:.0f}", flush=True)
