"""Exemplo (p216.234): Clareira das Raízes com ruínas tomadas pela floresta, pintadas POR CIMA da arte atual da fase
(inpaint-v3 do PixelLab: só as áreas brancas da máscara são redesenhadas, no mesmo estilo e luz da imagem).
Entrada: scripts/art-src/ruinas-floresta/clareira_base.png (512×512, chão assado + objetos da sala, 1 px = 1 px do jogo).
Saída: clareira_v<n>.png e a máscara usada.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_ruinas_floresta.py"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/ruinas-floresta")
base = Image.open(os.path.join(D, "clareira_base.png")).convert("RGB")
# áreas que recebem ruínas (fora da trilha e do centro andável)
AREAS = [((128, 112, 262, 236), "a toppled ancient stone column broken in three pieces lying in the grass, covered in green moss and ivy, with a small mossy stone pedestal"),
         ((326, 168, 446, 300), "a ruined weathered stone statue of a hooded knight on a cracked pedestal, overgrown with moss and creeping roots, a few fallen stone blocks around it"),
         ((30, 250, 150, 360), "the corner of a crumbled ancient stone wall overgrown with moss, roots and ferns, a few scattered stone bricks"),
         ((262, 300, 350, 430), "old cracked ancient stone paving slabs half buried in the dirt path, with moss and grass growing between the stones")]
mask = Image.new("L", base.size, 0); md = ImageDraw.Draw(mask)
for (x0, y0, x1, y1), _ in AREAS: md.rounded_rectangle((x0, y0, x1, y1), radius=26, fill=255)
mask.save(os.path.join(D, "clareira_mascara.png"))
STYLE = ("top-down pixel art, same style, palette and lighting as the surrounding dark green forest, soft shading, "
         "ancient overgrown ruins reclaimed by the forest")
def um(i):
    out = base.copy()
    for (box, desc) in AREAS:
        m = Image.new("L", base.size, 0); ImageDraw.Draw(m).rounded_rectangle(box, radius=26, fill=255)
        lr = job(post("/inpaint-v3", {"description": desc + ", " + STYLE, "inpainting_image": {"image": b64(out), "size": {"width": 512, "height": 512}},
                                              "mask_image": {"image": b64(m.convert("RGB")), "size": {"width": 512, "height": 512}}, "seed": 100 * i + len(desc) % 97}))
        L = images_of(lr)
        if not L: raise SystemExit("sem imagem: " + str(list(lr.keys())) + str(lr)[:300])
        r = L[0].convert("RGB")
        out = r.resize(base.size, Image.NEAREST) if r.size != base.size else r
    out.save(os.path.join(D, f"clareira_v{i}.png")); return i
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    with ThreadPoolExecutor(n) as ex: print(list(ex.map(um, range(n))))
