"""Golens refeitos (p216.215): Golem de Lava (elite do Vulcão), Titã de Magma (chefe do Vulcão no Infinito) e Golem de Gelo
(chefe do Inverno Eterno). Etapa 1 (conceito): generate-image-v2 128 px, 4 opções por golem, perfil olhando para a esquerda.
Saída: scripts/art-src/golens/<chave>/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_golens.py conceito [chave…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE = os.path.join(ROOT, "scripts/art-src/golens")
STYLE = ("full body, side view facing left, standing on the ground, detailed pixel art boss sprite for a dark fantasy action RPG, "
         "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
DESC = {
 "lava-golem": "a hulking lava golem made of cracked black volcanic rock plates, glowing orange molten magma seeping through the cracks, "
               "massive heavy fists, hunched broad shoulders, small glowing ember eyes, smoke and sparks rising from its back",
 "magma-titan": "a colossal magma titan, the heart of the volcano: a towering giant of dark basalt armor with a huge glowing molten core in "
                "its chest, horns of obsidian, rivers of bright lava flowing down its arms, crown of flames on its head, enormous stone fists",
 "icegolem": "a massive ice golem made of jagged blue glacier ice and frosted grey stone, a glowing cyan crystal core in its chest, "
             "icicle spikes on shoulders and back, heavy frozen fists, cold mist drifting around it, small glowing pale blue eyes",
}
def conc(k):
    D = os.path.join(BASE, k); os.makedirs(D, exist_ok=True)
    if os.path.exists(os.path.join(D, "opcoes-0.png")): return k + " já existe"
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": DESC[k] + ", " + STYLE, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    return k + " ok"
if sys.argv[1:2] == ["conceito"]:
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(conc, sys.argv[2:] or list(DESC)): print(r, flush=True)
