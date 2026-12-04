"""Dragão Pálido refeito (p216.226) — chefe do Vulcão de Cinzas, cinza-cinza com brasas.
Etapa 1 (conceito): generate-image-v2 256 px, 4 opções, de lado virado para a DIREITA (como os outros dragões).
Saída: scripts/art-src/dragoes/palido/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_palido.py conceito
Etapa 2: o escolhido vira src.png e as animações saem com scripts/gerar_dragoes2.py palido (SUBJ["palido"])."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/dragoes/palido"); os.makedirs(D, exist_ok=True)
DESC = ("a huge pale ash-grey dragon of the volcano: scales the color of cold ash and grey stone, cracked with thin glowing orange ember "
        "lines, a long horned head with burning orange eyes, jagged dark grey spikes along the spine, big tattered ash-grey wings with "
        "smoldering edges, a long spiked tail, embers and ash drifting off its body, menacing and ancient")
STYLE = ("full body, standing on four legs in side view facing right, wings raised, detailed pixel art boss sprite for a dark fantasy "
         "action RPG, clean dark outline, rich shading, soft top-left light, isolated on transparent background")
if sys.argv[1:2] == ["conceito"]:   # a 256 px cada pedido devolve 1 imagem: pede até ter 4
    from concurrent.futures import ThreadPoolExecutor
    falta = [i for i in range(4) if not os.path.exists(os.path.join(D, f"opcoes-{i}.png"))]
    def um(i):
        im = images_of(job(post("/generate-image-v2", {"description": DESC + ", " + STYLE, "image_size": {"width": 256, "height": 256}, "no_background": True})))[0]
        im.save(os.path.join(D, f"opcoes-{i}.png")); return i
    with ThreadPoolExecutor(4) as ex: print("conceitos", list(ex.map(um, falta)))
