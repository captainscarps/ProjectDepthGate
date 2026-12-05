"""Portas novas por região (p216.236). Etapa 1: porta FECHADA de frente (128 px, 4 opções) em cada estilo.
Etapa 2 (abre): a escolhida é repintada com a passagem aberta (inpaint-v3, só a área da folha) — o resto é montado
por scripts/build_portas.py (quadros de abrir, trancada e a versão lateral).
Saída: scripts/art-src/portas/<estilo>/opcoes-<n>.png, aberta.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_portas.py conceito|abre [estilo…]"""
import os, sys, json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE = os.path.join(ROOT, "scripts/art-src/portas")
STYLE = ("front view, a closed double door filling a wide square frame that touches the left, right and bottom edges, flat front-facing, "
         "detailed pixel art for a top-down dark fantasy action RPG, clean dark outline, rich shading, soft top-left light, isolated on transparent background")
EST = {
 "ruinas": "an ancient heavy wooden double door set inside a weathered mossy stone archway, old dark wood planks with rusty iron bands, tree roots and ivy creeping over the stone arch",
 "catacumbas": "a crypt double door of rusted wrought iron bars set inside a dark carved stone archway with a small skull keystone, cobwebs, dark passage behind the bars",
 "fortaleza": "a heavy fortress double door of dark oak reinforced with thick riveted steel plates and bands, set inside a massive grey stone block frame with a small iron shield emblem",
 "glacial": "a frozen double door of pale blue ancient wood covered in frost and ice crystals, set inside an arch of icy grey stone with icicles hanging from the top",
 "portao": "a huge iron portcullis gate double door with spiked bars and a red banner with gold trim above, set inside a massive dark stone archway with two torch brackets",
}
def conc(k):
    D = os.path.join(BASE, k); os.makedirs(D, exist_ok=True)
    if os.path.exists(os.path.join(D, "opcoes-0.png")): return k + " já existe"
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": EST[k] + ", " + STYLE, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    return k + " ok"
def abre(k):
    D = os.path.join(BASE, k); sel = json.load(open(os.path.join(BASE, "escolhas.json")))[k]
    src = Image.open(os.path.join(D, f"opcoes-{sel['op']}.png")).convert("RGBA")
    bg = Image.new("RGBA", src.size, (0, 0, 0, 0)); bg.alpha_composite(src); x0, y0, x1, y1 = sel["folha"]
    m = Image.new("L", src.size, 0); ImageDraw.Draw(m).rectangle((x0, y0, x1, y1), fill=255)
    lr = job(post("/inpaint-v3", {"description": "the same doorway with the doors fully opened and gone, showing a dark shadowy stone passage going inward, same arch, same style",
              "inpainting_image": {"image": b64(bg), "size": {"width": 128, "height": 128}}, "mask_image": {"image": b64(m.convert("RGB")), "size": {"width": 128, "height": 128}}, "no_background": True}))
    L = images_of(lr); L[0].convert("RGBA").resize(src.size, Image.NEAREST).save(os.path.join(D, "aberta.png")); return k + " aberta"
def correntes(_=None):
    D = os.path.join(BASE, "correntes"); os.makedirs(D, exist_ok=True)
    if os.path.exists(os.path.join(D, "opcoes-0.png")): return "correntes já existe"
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": "two heavy rusty iron chains crossed in a big X shape with a large old iron padlock hanging in the center where they cross, front view, pixel art for a dark fantasy RPG, clean dark outline, isolated on transparent background", "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    return "correntes ok"
if __name__ == "__main__":
    if sys.argv[1] == "correntes": print(correntes()); sys.exit()
    fn = {"conceito": conc, "abre": abre}[sys.argv[1]]
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(fn, sys.argv[2:] or list(EST)): print(r, flush=True)
