#!/usr/bin/env python3
"""Gavião-real da Araí (p216.263) — o "Espírito do Gavião-Real" (pega itens, poções e ouro) usava a águia do Druida.
1) conceito: generate-image-v2, 128 px, 4 opções (scripts/art-src/arai-gaviao/conceito-<n>.png);
2) animação: animate-pixminimax a partir da opção escolhida — bater de asas e mergulho com as garras.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_gaviao_arai.py conceito | anim <n>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64, balance
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/arai-gaviao")
SUBJ = "harpy eagle spirit (Brazilian gaviao-real): grey head with a black split crest, white chest, black band, dark grey wings, faint teal spirit glow at the wing tips"
b0 = balance()["subscription"]["generations"]
if sys.argv[1] == "conceito":
    body = {"description": "a " + SUBJ + ", flying, side view facing right, wings spread up, talons tucked, pixel art game sprite, "
            "clean dark outline, rich detail, isolated on transparent background, centered, nothing else",
            "image_size": {"width": 128, "height": 128}, "no_background": True}
    for i, im in enumerate(images_of(job(post("/generate-image-v2", body)))): im.save(os.path.join(D, f"conceito-{i}.png"))
else:
    src = Image.open(os.path.join(D, f"conceito-{sys.argv[2]}.png")).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)   # o conceito saiu olhando para a esquerda
    for nome, desc in (("asas", "flying in place flapping its wings up and down in a smooth loop, body steady, side view facing right"),
                       ("mergulho", "diving down and grabbing with its talons extended forward, wings swept back, then lifting up, side view facing right")):
        if os.path.exists(os.path.join(D, f"a-{nome}.png")): continue
        fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": 8, "no_background": True,
                                                         "drift_threshold": 0, "direction": "east", "subject_description": SUBJ, "initial_pose": "flying, side view facing right, wings spread", "seed": 5})))
        st = Image.new("RGBA", (128 * len(fr), 128))
        for i, f in enumerate(fr): st.paste(f.convert("RGBA").resize((128, 128), Image.NEAREST) if f.size != (128, 128) else f.convert("RGBA"), (i * 128, 0))
        st.save(os.path.join(D, f"a-{nome}.png")); print(nome, len(fr), flush=True)
print("gasto", b0 - balance()["subscription"]["generations"])
