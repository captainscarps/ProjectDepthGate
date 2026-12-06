"""Arte-conceito do Castelo de Valdrak (p216.246): "a festa interrompida e a corrupção do Observador".
generate-with-style-v2 com recortes do próprio castelo como referência de estilo (256 px).
Saída: scripts/art-src/valdrak/conceito-<nome>-<n>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_valdrak_conceito.py patio.png salao.png"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts/art-src/valdrak")
PAT, SAL = Image.open(sys.argv[1]).convert("RGB"), Image.open(sys.argv[2]).convert("RGB")
def st(im, box): c = im.crop(box).resize((256, 256), Image.LANCZOS); return {"image": b64(c), "width": 256, "height": 256}
STY = "top-down 3/4 view pixel art map of a dark fantasy action RPG, same palette, outline and shading as the reference"
C = {
 "fora": ([st(PAT, (560, 40, 1060, 540)), st(PAT, (160, 420, 660, 920))],
   "a castle courtyard in front of a royal castle gate, a festival that was suddenly abandoned: fallen colorful bunting and paper lanterns, "
   "overturned market stalls and tables, scattered fruit, a toppled broken statue of a crowned king, glowing purple corruption veins and "
   "cracks spreading across the cobblestones toward the gate, dark purple tentacles creeping over the castle wall, a giant evil eye carved above the gate, "
   "red royal banners torn, moody purple and warm torch light"),
 "dentro": ([st(SAL, (440, 200, 940, 700)), st(SAL, (700, 300, 1200, 800))],
   "a royal great hall interior of a castle, a banquet that was abandoned mid-feast: long table with rotten food, knocked over chairs and goblets, "
   "torn royal tapestries on the stone walls, red carpet, candle chandeliers, glowing purple corruption veins creeping across the stone floor and up the walls, "
   "a few purple eyes in the cracks, warm candle light fighting purple gloom"),
}
def gera(k):
    sty, desc = C[k]
    L = images_of(job(post("/generate-with-style-v2", {"style_images": sty, "description": desc, "style_description": STY})))
    for i, im in enumerate(L): im.save(os.path.join(OUT, f"conceito-{k}-{i}.png"))
    return f"{k}: {len(L)} imagens"
if __name__ == "__main__":
    with ThreadPoolExecutor(2) as ex:
        for r in ex.map(gera, list(C)): print(r, flush=True)
