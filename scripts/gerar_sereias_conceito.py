"""Sereias refeitas (p216.210) — conceitos novos e SEPARADOS para as duas irmãs (antes a Partênope era a Ligeia recolorida).
generate-image-v2 128 px, 4 opções cada, flutuando e olhando para a DIREITA (como a folha das sereias).
Saída: scripts/art-src/sereias2/<ligeia|partenope>/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_sereias_conceito.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = ("full body, floating upright above the ground, side view facing right, detailed pixel art boss sprite for a dark fantasy action RPG, "
     "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
C = {
 "ligeia": "Ligeia, a beautiful but deadly deep sea siren: pale aqua-green skin with faint scales on the shoulders, long flowing sea-green hair with pearls and seaweed, glowing cyan eyes, a coral and pearl crown, a shell top, sharp webbed claws, a long emerald-teal scaled mermaid tail with translucent fan fins",
 "partenope": "Parthenope, a fierce crimson siren: pale grey-blue skin, long wild blood-red hair, glowing gold eyes, a fanged open mouth, a black and gold spiked crown, gold chains and a dark shell top, long black claws, a crimson red scaled mermaid tail with dark ragged spiny fins like a lionfish",
}
for k, d in C.items():
    if sys.argv[1:] and k not in sys.argv[1:]: continue
    D = os.path.join(ROOT, "scripts/art-src/sereias2", k); os.makedirs(D, exist_ok=True)
    if os.path.exists(os.path.join(D, "opcoes-0.png")): continue
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": d + ", " + V, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    print(k, flush=True)
