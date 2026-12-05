"""Ruínas tomadas pela floresta (p216.234) — salas da floresta das Ruínas Antigas.
As ruínas são pintadas POR CIMA da arte atual da fase (inpaint-v3 do PixelLab: só as áreas escolhidas são redesenhadas,
no mesmo estilo e luz). Cada sala: recorte 512×512 do chão assado (1 px = 1 px do jogo) em scripts/art-src/ruinas-floresta/
<sala>_base.png → <sala>_v0.png. A aplicação no jogo (pedaços rfb e colisão) é scripts/build_ruinas_floresta.py.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_ruinas_floresta.py [sala…]"""
import os, sys, json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/ruinas-floresta")
STYLE = ("top-down pixel art, same style, palette and lighting as the surrounding dark green forest, soft shading, "
         "ancient overgrown ruins reclaimed by the forest")
# sala: (origem do recorte no mundo, [(caixa no recorte, descrição, sólido?)])
SALAS = {
 "clareira": ((150, 1720), [
   ((128, 112, 262, 236), "a toppled ancient stone column broken in three pieces lying in the grass, covered in green moss and ivy, with a small mossy stone pedestal", True),
   ((326, 168, 446, 300), "a ruined weathered stone statue of a hooded knight on a cracked pedestal, overgrown with moss and creeping roots, a few fallen stone blocks around it", True),
   ((30, 250, 150, 360), "the corner of a crumbled ancient stone wall overgrown with moss, roots and ferns, a few scattered stone bricks", True),
   ((262, 300, 350, 430), "old cracked ancient stone paving slabs half buried in the dirt path, with moss and grass growing between the stones", False)]),
 "lago": ((1240, 1750), [
   ((360, 140, 476, 262), "a small ancient stone shrine on the bank of a pond, a mossy carved stone basin between two short broken pillars, ivy and roots", True),
   ((92, 120, 206, 212), "two broken mossy ancient stone pillars standing at the edge of a pond, roots wrapped around them, lily pads nearby", True),
   ((66, 278, 182, 364), "wide ancient cracked stone steps leading down into the pond water, covered in moss and small ferns", False)]),
 "bosque": ((752, 1520), [
   ((186, 186, 326, 272), "a crossroads of old cracked ancient stone paving slabs half buried in the dirt paths, moss and grass between the stones", False),
   ((334, 262, 456, 360), "a giant fallen stone head of an ancient king statue lying on its side in the grass, cracked, covered in moss and roots", True),
   ((56, 262, 172, 350), "a ruined ancient stone altar with a cracked top slab, moss, ivy and small mushrooms around it", True)]),
 "salao": ((752, 816), [   # sala de pedra (parte de cima): base é captura do jogo sem luz/personagens
   ((0, 52, 250, 116), "an ancient stone brick temple wall with big cracks, thick tree roots breaking through the bricks, green moss in the joints and faded carved runic inscriptions", False),
   ((262, 52, 512, 116), "an ancient stone brick temple wall with a broken hole letting light in, hanging ivy vines, water trickling down leaving wet dark stains, moss", False),
   ((196, 112, 316, 176), "a cracked ancient stone throne on a small stepped dais against the wall, covered in moss and creeping roots, top-down", True),
   ((56, 156, 140, 346), "two broken ancient stone columns standing in a temple hall, moss and roots wrapped around them, fallen stone chunks at their base, top-down", True),
   ((374, 156, 458, 346), "two broken ancient stone columns standing in a temple hall, ivy wrapped around them, cracked capitals, top-down", True),
   ((168, 236, 344, 360), "a faded cracked ancient circular stone mosaic on the temple floor, grass and small ferns growing through the cracks, fallen leaves, top-down", False)]),
 "trilha": ((752, 2048), [
   ((222, 330, 316, 444), "wide ancient cracked stone stairs going down along a forest path, moss and ferns on the sides", False),
   ((330, 326, 410, 404), "a toppled ancient stone obelisk with faded carved runes lying in the grass, mossy and cracked", True),
   ((236, 186, 344, 252), "a low crumbled ancient stone wall fragment overgrown with ivy and roots", True)]),
}
def sala(nome):
    org, areas = SALAS[nome]; dst = os.path.join(D, f"{nome}_v0.png")
    if os.path.exists(dst): return nome + " já existe"
    out = Image.open(os.path.join(D, f"{nome}_base.png")).convert("RGB")
    for k, (box, desc, _) in enumerate(areas):
        m = Image.new("L", out.size, 0); ImageDraw.Draw(m).rounded_rectangle(box, radius=26, fill=255)
        lr = job(post("/inpaint-v3", {"description": desc + ", " + STYLE,
                                      "inpainting_image": {"image": b64(out), "size": {"width": 512, "height": 512}},
                                      "mask_image": {"image": b64(m.convert("RGB")), "size": {"width": 512, "height": 512}}, "seed": 17 + k}))
        L = images_of(lr)
        if not L: raise SystemExit("sem imagem: " + str(lr)[:300])
        r = L[0].convert("RGB"); out = r.resize(out.size, Image.NEAREST) if r.size != out.size else r
    out.save(dst); return nome + " ok"
if __name__ == "__main__":
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(sala, sys.argv[1:] or list(SALAS)): print(r, flush=True)
    json.dump({n: {"org": o, "areas": [[list(b), s] for b, _, s in a]} for n, (o, a) in SALAS.items()}, open(os.path.join(D, "salas.json"), "w"))
