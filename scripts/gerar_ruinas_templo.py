"""Templo tomado pela floresta (p216.237) — salas de pedra das Ruínas Antigas (Entrada, Salão dos Antigos, Pátio,
Templo Perdido, Arena do Colosso).
Método sem emendas: nada é repintado por cima de uma captura do jogo. Cada peça é um sprite isolado com fundo
transparente (generate-image-v2, 128 px, 4 opções) — objetos com sombra própria e decalques de chão/parede com bordas
irregulares — e o jogo os coloca por cima do chão e das paredes que já existem (scripts/build_ruinas_templo.py).
Saída: scripts/art-src/ruinas-templo/<peça>/opcoes-<n>.png
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_ruinas_templo.py [peça…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE = os.path.join(ROOT, "scripts/art-src/ruinas-templo")
OBJ = ("top-down 3/4 view pixel art object for a dark fantasy action RPG, ancient temple ruins reclaimed by a dark green forest, "
       "mossy grey-green stone, clean dark outline, rich shading, soft light from top-left, small soft contact shadow on the ground, "
       "isolated on transparent background")
DEC = ("flat top-down ground decal pixel art for a dark fantasy action RPG, no outline, irregular organic soft edges that fade out, "
       "no shadow, isolated on transparent background")
WAL = ("front view pixel art overlay for a dark fantasy RPG stone dungeon wall, irregular organic edges, isolated on transparent background")
P = {
 # objetos (trocam as texturas antigas pequenas das Ruínas, mesmo lugar e mesma colisão)
 "coluna":   OBJ + ", a broken ancient stone column stump with a cracked fluted shaft, thick ivy and moss wrapped around it, a few stone chunks at its base, tall narrow object",
 "estatua":  OBJ + ", a weathered ancient stone statue of a robed guardian holding a sword on a square pedestal, covered in moss, roots climbing up the pedestal, tall narrow object",
 "altar":    OBJ + ", a cracked ancient stone altar block with carved runes, moss on top, small ferns and mushrooms growing at its base",
 "pedra":    OBJ + ", a big mossy boulder made of a fallen carved temple stone block, green moss and small ferns on top",
 "fonte":    OBJ + ", a small round ancient stone fountain basin with dark still water inside, cracked rim, moss and ivy over the rim",
 "braseiro": OBJ + ", an ancient bronze tripod brazier with green patina and glowing embers inside, vines creeping up the legs, tall narrow object",
 "fragmento": OBJ + ", a few fallen carved stone temple fragments and rubble lying flat on the floor, moss in the cracks, wide low object",
 # peças grandes novas (sólidas)
 "arvore":   OBJ + ", a gnarled old tree with a thick twisted trunk growing out of a broken stone floor, huge roots lifting cracked floor slabs, dark green leafy canopy",
 "escombros": OBJ + ", a collapsed pile of big carved stone blocks and a fallen column drum from a ruined temple ceiling, moss and ferns growing on it",
 # decalques de chão
 "musgo":    DEC + ", a patch of dark green moss and short grass growing between ancient stone floor tiles",
 "raizes":   DEC + ", thick gnarled tree roots crawling flat across a stone floor, dark brown bark with moss",
 "folhas":   DEC + ", a scattered pile of dry brown and dark green fallen leaves with a few small twigs",
 "rachadura": DEC + ", a long crack in an ancient stone floor with small grass and ferns growing out of it, dark gap",
 "mosaico":  DEC + ", a faded circular ancient stone floor mosaic with a sun rune, cracked and partly covered in moss",
 # sobre as paredes
 "hera":     WAL + ", thick ivy vines and leaves hanging down from the top of a wall, dark green, long dangling strands",
 "raizparede": WAL + ", thick tree roots breaking through and crawling down an ancient brick wall, with moss, spreading out",
}
def gera(k):
    D = os.path.join(BASE, k); os.makedirs(D, exist_ok=True)
    if os.path.exists(os.path.join(D, "opcoes-0.png")): return k + " já existe"
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": P[k], "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    return k + " ok"
if __name__ == "__main__":
    with ThreadPoolExecutor(8) as ex:
        for r in ex.map(gera, sys.argv[1:] or list(P)): print(r, flush=True)
