"""Exemplo do Castelo de Valdrak (p216.246) — peças isoladas no estilo do próprio mapa (map-objects do PixelLab com o
recorte do cenário como referência de estilo: sai com fundo transparente, no tamanho final do jogo, sem escala).
Saída: scripts/art-src/valdrak/<peça>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_valdrak_exemplo.py base_patio.png base_salao.png"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts/art-src/valdrak")
PAT, SAL = Image.open(sys.argv[1]).convert("RGB"), Image.open(sys.argv[2]).convert("RGB")
# peça: (fundo, caixa do fundo usada como referência, tamanho, descrição)
P = {
 "poco":      (PAT, (700, 560, 956, 816), (112, 112), "a medieval round stone water well with a pitched wooden roof on two posts, a crank, rope and wooden bucket, full object"),
 "boneco":    (PAT, (300, 560, 428, 688), (56, 80), "a straw training dummy shaped like a man with arms, tied with rope, wearing a dented iron helmet, mounted on a wooden post, full body"),
 "carroca":   (PAT, (1100, 600, 1356, 856), (112, 80), "a small wooden hay cart with a broken wheel and scattered straw, castle courtyard"),
 "estandarte": (PAT, (380, 380, 508, 508), (40, 96), "a tall iron banner pole with a hanging dark red banner with a golden crowned lion crest"),
 "floreira":  (PAT, (1200, 560, 1328, 688), (64, 48), "a long stone flower planter with red and purple flowers and green leaves"),
 "lustre":    (SAL, (736, 380, 992, 636), (112, 96), "a large hanging iron candle chandelier with lit candles seen from above, warm glow"),
 "lareira":   (SAL, (560, 200, 816, 456), (112, 96), "a big medieval stone wall fireplace with a carved stone mantel and chimney hood, burning logs inside, front view"),
 "tapete":    (SAL, (480, 640, 736, 896), (112, 72), "a round ornate dark red and gold royal rug lying flat on a stone floor, top-down"),
 "armadura":  (SAL, (1100, 600, 1356, 856), (64, 72), "a wooden weapon rack stand holding three swords, a halberd and a round shield, full object"),
}
SIDE = {"lareira"}
def gera(k):
    bg, box, (w, h), desc = P[k]; dst = os.path.join(OUT, k + ".png")
    if os.path.exists(dst): return k + " já existe"
    ref = bg.crop(box).resize((w, h), Image.LANCZOS)
    v = "side" if k in SIDE else "high top-down"
    lr = job(post("/map-objects", {"description": desc, "image_size": {"width": w, "height": h}, "view": v,
         "outline": "single color outline", "shading": "medium shading", "detail": "medium detail",
         "background_image": b64(ref), "inpainting": {"type": "oval", "fraction": .8}}))
    L = images_of(lr)
    if not L: return k + " sem imagem " + str(lr)[:200]
    L[0].convert("RGBA").save(dst); return k + " ok"
if __name__ == "__main__":
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(gera, list(P)): print(r, flush=True)
