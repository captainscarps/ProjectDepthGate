#!/usr/bin/env python3
"""Relicário Selado novo (p216.259) — o santuário dos desafios (os selos dos enigmas acendem as gemas; com todos acesos,
a casca de cristal quebra e solta a relíquia). PixelLab generate-image-v2, 128 px, 4 variações por pedido:
  base  — pedestal de pedra antiga com quatro encaixes de gema vazios na frente (sem nada em cima);
  casca — casca de cristal fechada (lascas em volta de um espaço vazio no meio, onde o orbe flutua).
Saída: scripts/art-src/relicario/<peça>-<0..3>.png. Montagem: scripts/build_relicario.py.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_relicario.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, balance
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/relicario"); os.makedirs(D, exist_ok=True)
V = ("pixel art game asset, 3/4 top-down dark fantasy RPG view, clean dark outline, soft top-left light, "
     "isolated on transparent background, centered, nothing else in the image")
A = {
 "base": "an ancient sealed reliquary altar: a short wide round pedestal of weathered grey-blue carved stone with gold trim and runes, "
         "four small empty round gem sockets in a row on its front face, a flat empty top, moss in the cracks",
 "casca": "a closed tall cage of sharp pale cyan magic crystal shards growing upward in a ring, translucent glowing ice-blue crystals, "
          "an empty hollow space in the middle, no pedestal, no orb",
}
b0 = balance()["subscription"]["generations"]
for k, desc in A.items():
    if os.path.exists(os.path.join(D, k + "-0.png")): continue
    body = {"description": desc + ", " + V, "image_size": {"width": 128, "height": 128}, "no_background": True}
    for i, im in enumerate(images_of(job(post("/generate-image-v2", body)))): im.save(os.path.join(D, f"{k}-{i}.png"))
    print(k, flush=True)
print("gasto", b0 - balance()["subscription"]["generations"])
