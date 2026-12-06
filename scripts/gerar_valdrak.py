"""Castelo de Valdrak — "a festa interrompida e a corrupção do Observador" (p216.246).
Peças isoladas (map-objects do PixelLab, fundo transparente, já no tamanho do jogo), com um recorte do próprio castelo
como referência de estilo (as cores e o traço do mapa). Conceito aprovado: scripts/art-src/valdrak/conceito-*.png.
Saída: scripts/art-src/valdrak/pecas/<peça>.png  → copiadas por scripts/build_valdrak.py.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_valdrak.py patio.png salao.png [peça…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts/art-src/valdrak/pecas"); os.makedirs(OUT, exist_ok=True)
PAT, SAL = Image.open(sys.argv[1]).convert("RGB"), Image.open(sys.argv[2]).convert("RGB")
FL, WA, FA = (300, 560, 620, 880), (180, 290, 600, 430), (660, 200, 940, 440)   # caixas de referência: chão, muro, fachada
SF, SW = (880, 620, 1150, 790), (440, 210, 720, 320)                           # salão: chão, parede
TOP, SIDE = "high top-down", "side"
# peça: (fundo, caixa, (w, h), vista, descrição)
P = {
 # ── fora: a festa interrompida
 "olho":        (PAT, FA, (96, 72), SIDE, "a giant evil purple eye with a slit pupil growing out of a stone castle wall, cracked stone and purple veins around it, glowing"),
 "tentaculo1":  (PAT, WA, (72, 128), SIDE, "a dark purple slimy tentacle climbing up a castle wall from the ground, curling at the top, with small glowing suckers"),
 "tentaculo2":  (PAT, WA, (88, 112), SIDE, "two dark purple tentacles twisting out of the ground, curling, glowing purple tips"),
 "rei_caido":   (PAT, FL, (128, 80), TOP, "a toppled broken white stone statue of a crowned bearded king lying on its side on cobblestones, cracked, pieces broken off"),
 "coroa":       (PAT, FL, (40, 32), TOP, "a broken stone crown fragment lying on the ground"),
 "barraca1":    (PAT, FL, (112, 96), TOP, "an overturned wooden medieval market stall with a torn blue and white striped cloth awning, broken crates"),
 "barraca2":    (PAT, FL, (104, 88), TOP, "a collapsed wooden festival market stall with a torn red cloth roof, apples and pumpkins spilled"),
 "frutas":      (PAT, FL, (64, 40), TOP, "scattered red apples, orange pumpkins and fruits spilled on cobblestones, flat on the ground"),
 "bandeirolas": (PAT, FL, (128, 48), TOP, "a fallen string of colorful triangular festival bunting flags lying on the ground, red blue and yellow"),
 "lanternas":   (PAT, FL, (64, 40), TOP, "three fallen crumpled paper festival lanterns on the ground, red, pink and yellow"),
 "mesa_virada": (PAT, FL, (80, 56), TOP, "an overturned wooden festival table with a fallen bench and a spilled tankard"),
 "veias1":      (PAT, FL, (128, 96), TOP, "flat glowing purple corruption veins and cracks spreading across a stone floor like lightning, magical, flat ground decal"),
 "veias2":      (PAT, FL, (96, 72), TOP, "flat glowing purple corruption cracks with dark tendrils on the ground, small, flat ground decal"),
 "estandarte":  (PAT, WA, (40, 96), SIDE, "a torn tattered dark red royal banner with a golden crown hanging from an iron rod, ripped"),
 # ── fora: o povo que fugiu (Trilha, Clareira)
 "tenda":       (PAT, FL, (104, 88), TOP, "a torn abandoned canvas refugee tent with a broken pole, blankets and a sack inside"),
 "fogueira":    (PAT, FL, (48, 40), TOP, "a cold extinguished campfire with burnt logs and a ring of stones, an iron pot tipped over"),
 "trouxas":     (PAT, FL, (56, 40), TOP, "abandoned travel bundles, cloth sacks and a small wooden toy horse on the ground"),
 "carroca":     (PAT, FL, (112, 80), TOP, "an abandoned wooden refugee cart with a broken wheel, loaded with sacks and a torn cloth cover"),
 # ── dentro
 "banquete":    (SAL, SF, (128, 80), TOP, "a long royal banquet table with a white cloth, abandoned feast: rotten food, roast, knocked over goblets and candles, top-down"),
 "cadeira":     (SAL, SF, (40, 48), TOP, "a knocked over ornate red velvet wooden chair lying on its side"),
 "louca":       (SAL, SF, (56, 40), TOP, "broken plates, spilled golden goblets and bread scattered on a stone floor, flat"),

 # ── p216.247: versões maiores e mais peças (o pátio precisa ficar cheio como no conceito)
 "olho_g":      (PAT, FA, (160, 120), SIDE, "a huge evil purple demonic eye with a glowing slit pupil bursting out of a cracked stone castle facade, purple veins and dark tendrils radiating around it"),
 "tentaculo_g1": (PAT, WA, (112, 200), SIDE, "a huge dark purple slimy tentacle rising from the ground and climbing a castle wall, curling at the top, glowing purple suckers, dark fantasy"),
 "tentaculo_g2": (PAT, WA, (120, 180), SIDE, "two huge dark purple tentacles twisting together rising from cracked ground, curled tips, glowing purple suckers"),
 "caixotes":    (PAT, FL, (96, 80), TOP, "a pile of broken wooden crates and barrels from a market, some smashed open, straw spilling"),
 "barril":      (PAT, FL, (48, 56), TOP, "a toppled wooden barrel with a broken lid, wine spilled"),
 "banca":       (PAT, FL, (112, 88), TOP, "a broken wooden market stall frame without roof, a torn cloth hanging, a fallen sign"),
 "carrinho":    (PAT, FL, (96, 72), TOP, "an overturned small wooden fruit cart with apples and oranges spilled around"),
 "bandeirola_g": (PAT, FL, (176, 64), TOP, "a long fallen string of colorful triangular festival bunting flags lying across the ground, red blue yellow, some torn"),
 "toldo":       (PAT, FL, (112, 96), TOP, "a collapsed torn blue cloth festival tent canopy lying on the ground with broken poles"),
 "lanterna_g":  (PAT, FL, (48, 48), TOP, "a big fallen round red paper festival lantern, crumpled, on the ground"),
 "tapecaria":   (SAL, SW, (48, 88), SIDE, "a torn hanging royal tapestry with a faded king portrait, ripped and burned at the bottom, purple stains"),
 "veias_parede": (SAL, SW, (80, 80), SIDE, "glowing purple corruption veins and tendrils spreading over a stone brick wall, with a small eye in the cracks"),
 "teia":        (SAL, SW, (48, 48), SIDE, "a dusty cobweb in a corner"),
}
def gera(k):
    bg, box, (w, h), v, desc = P[k]; dst = os.path.join(OUT, k + ".png")
    if os.path.exists(dst): return k + " já existe"
    ref = bg.crop(box).resize((w, h), Image.LANCZOS)
    lr = job(post("/map-objects", {"description": desc + ", dark fantasy pixel art", "image_size": {"width": w, "height": h}, "view": v,
         "outline": "single color outline", "shading": "medium shading", "detail": "medium detail",
         "background_image": b64(ref), "inpainting": {"type": "oval", "fraction": .85}}))
    L = images_of(lr)
    if not L: return k + " sem imagem"
    L[0].convert("RGBA").save(dst); return k + " ok"
if __name__ == "__main__":
    ks = sys.argv[3:] or list(P)
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(gera, ks): print(r, flush=True)
