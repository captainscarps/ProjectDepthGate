"""Conceitos dos inimigos da Fortaleza dos Dragões (p216.207) — PixelLab generate-image-v2, 128 px, 4 opções cada,
perfil olhando para a ESQUERDA, sem referência (mesmo processo dos outros inimigos refeitos).
Saída: scripts/art-src/inimigos-novos/<inimigo>/opcoes-<0..3>.png (a escolhida vira src.png).
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_conceitos_fortaleza.py [inimigo…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = ("full body, side view facing left, standing on the ground, detailed pixel art game sprite for a dark fantasy action RPG, "
     "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
C = {
 "mk3e-wyrmling": "a young fire dragon wyrmling on four legs with crimson red scales, a glowing golden-orange belly, small leathery wings, little horns and embers drifting from its nostrils",
 "mk3e-wyrmling-shadow": "a young shadow dragon wyrmling on four legs with black and deep purple scales, glowing violet eyes, violet rune marks on the belly, small tattered wings and dark smoke wisps around it",
 "mk3e-drake": "a furious wingless fire drake on four legs, bigger and muscular, dark red and orange scales, a row of jagged spikes along the back, curved horns, glowing magma cracks between the scales and smoke from its jaws",
 "mk3e-dragon-priest": "a dragon cult priest in long dark purple and gold robes wearing a horned white dragon skull mask, holding a tall staff topped with a burning orange crystal, a sash with dragon symbols",
 "mk3e-dragon-knight": "a dragonkin knight, a tall humanoid dragon warrior with red scales and a reptile snout, dark iron plate armour with gold trim, a horned dragon helm, a small tail and a heavy spiked mace",
}
for k, d in C.items():
    if sys.argv[1:] and k not in sys.argv[1:]: continue
    D = os.path.join(ROOT, "scripts/art-src/inimigos-novos", k); os.makedirs(D, exist_ok=True)
    if os.path.exists(os.path.join(D, "opcoes-0.png")): continue
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": d + ", " + V, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    print(k, flush=True)
