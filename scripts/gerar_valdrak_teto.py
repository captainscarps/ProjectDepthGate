"""Valdrak p216.252 — lustres do Salão como peças do TETO: o PixelLab apaga o lustre pintado no chão (inpaint-v3:
só piso de pedra no lugar) e desenha o lustre isolado (map-objects, com o recorte da pintura como referência de
estilo). O jogo põe o lustre acima dos personagens (passa-se por baixo).
Saída: scripts/art-src/valdrak/dentro/teto-<sala>-<n>-{chao,lustre}.png"""
import os, sys, json
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, "scripts/art-src/valdrak/dentro")
SALA = "t-salao"; L = Image.open(os.path.join(ROOT, f"assets/pixel-art/valdrak/vd-{SALA}.png")).convert("RGBA")
R = json.loads(open(os.path.join(ROOT, "scripts/source/valdrak-salas.js")).read().split("__VD_SALAS = ")[1].split(";")[0])[SALA]
LUS = [(770, 974), (1097, 974), (932, 886)]      # centro de cada lustre no mundo
for i, (cx, cy) in enumerate(LUS):
    x, y = cx - R["x"] - 64, max(0, cy - R["y"] - 64); ey = cy - R["y"] - y   # centro do lustre dentro do recorte
    crop = L.crop((x, y, x + 128, y + 128)); crop.save(os.path.join(OUT, f"teto-{SALA}-{i}-orig.png"))
    dc, dl = (os.path.join(OUT, f"teto-{SALA}-{i}-{k}.png") for k in ("chao", "lustre"))
    if not os.path.exists(dc):
        m = Image.new("RGB", (128, 128), "black"); ImageDraw.Draw(m).ellipse((30, ey - 30, 98, ey + 32), fill="white")
        r = images_of(job(post("/inpaint-v3", {"description": "plain dark grey stone tile floor of a castle hall, top-down pixel art, nothing on it",
            "inpainting_image": {"image": b64(crop.convert("RGB")), "size": {"width": 128, "height": 128}},
            "mask_image": {"image": b64(m), "size": {"width": 128, "height": 128}}, "seed": 3})))
        r[0].convert("RGBA").save(dc)
    if False and not os.path.exists(dl):   # map-objects desenhou discos; o lustre sai da diferença pintura − chão
        r = images_of(job(post("/map-objects", {"description": "a round hanging iron chandelier with lit candles seen from above, dark fantasy pixel art",
            "image_size": {"width": 72, "height": 64}, "view": "high top-down", "outline": "single color outline", "shading": "medium shading",
            "detail": "medium detail", "background_image": b64(crop.resize((72, 64))), "inpainting": {"type": "oval", "fraction": .85}})))
        r[0].convert("RGBA").save(dl)
    print("lustre", i, flush=True)
