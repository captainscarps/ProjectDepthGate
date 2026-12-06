"""Valdrak p216.249 — salas de dentro do castelo pintadas como cenas (mesmo método do Pátio: edit-images-v2 com texto
sobre o próprio cenário montado, blocos de 512 px em sequência). Antes de pintar, o vazio preto entre as salas vira
topo de parede de pedra (textura tirada da própria parede do castelo, escurecida), para o andar parecer um prédio.
Saída: scripts/art-src/valdrak/dentro/<andar>-<x>-<y>.png
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_valdrak_dentro.py <andar> <sala>"""
import os, sys, json
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C2 = os.path.join(ROOT, "assets/pixel-art/castle2")
OUT = os.path.join(ROOT, "scripts/art-src/valdrak/dentro"); os.makedirs(OUT, exist_ok=True)
def andar(f):
    D = json.load(open(os.path.join(ROOT, "assets/castle2/castle-data.json")))["floors"][f]["world"]
    im = Image.new("RGBA", (D["cols"] * 32, D["rows"] * 32))
    for x in range(8):
        for y in range(8):
            p = os.path.join(C2, f"c2{f}-{x}-{y}.png")
            if os.path.exists(p): im.alpha_composite(Image.open(p).convert("RGBA"), (x * 512, y * 512))
    return im
def tapa_vazio(im):
    """vazio preto (fundo do mapa) → topo de parede: blocos de pedra escuros, irregulares"""
    a = np.array(im).astype(np.int16); v = (a[..., :3].max(-1) < 22)
    H, W = v.shape; t = np.zeros((H, W, 3), np.int16); rng = np.random.default_rng(3)
    base = np.array([46, 44, 50])
    for by in range(0, H, 16):
        off = 0 if (by // 16) % 2 == 0 else 12
        for bx in range(-off, W, 24):
            c = base + rng.integers(-6, 7)
            t[by:by + 16, max(0, bx):bx + 24] = c
            t[by + 15:by + 16, max(0, bx):bx + 24] = base - 18; t[by:by + 16, max(0, bx):max(0, bx) + 1] = base - 18
    a[v, :3] = t[v]; a[v, 3] = 255; return Image.fromarray(a.astype(np.uint8))
CLIMA = ("dark fantasy pixel art castle interior seen top-down, keep the walls, doorways, stairs and floor layout exactly in place, keep the same pixel size and outline, "
         "the plain dark stone areas around the room are thick castle walls seen from above, dim candle light with purple corruption gloom")
SALAS = {
 ("f0", "t-salao"): [(608, 864), (736, 864), (864, 864)],
 ("f0", "t-arsenal"): [(0, 800)], ("f0", "t-galeria"): [(1344, 800)], ("f0", "t-capela"): [(0, 320)], ("f0", "t-biblioteca"): [(1344, 320)],
 ("f0", "t-antecamara"): [(672, 320)], ("f0", "t-trono"): [(576, 0), (800, 0)],
 ("b1", "s-escada"): [(0, 0)], ("b1", "s-celas"): [(608, 0)], ("b1", "s-cripta"): [(480, 512), (672, 512)], ("b1", "s-passagem"): [(1088, 512)],
}
DESC = {
 "t-arsenal": "a castle armory left in chaos: toppled weapon racks, swords, spears and shields scattered on the floor, a broken suit of armor, "
              "overturned crates of arrows, a cold forge, purple corruption cracks creeping from the walls",
 "t-galeria": "a royal portrait gallery of heroes: framed paintings of the royal family hanging on the walls slashed and torn, broken marble busts on pedestals, "
              "a toppled knight statue, shattered glass on the floor, purple corruption cracks",
 "t-capela": "a royal chapel desecrated: wooden pews knocked over, a stone altar cracked with spilled candles, a cracked stained glass window casting colored light "
             "on the floor, fallen holy banners, glowing purple corruption cracks spreading on the floor",
 "t-biblioteca": "a royal library ransacked: tall bookshelves against the walls, one fallen bookshelf, books and loose pages scattered everywhere, a reading desk, "
                 "an open evil tome glowing purple on a lectern, purple corruption cracks",
 "t-antecamara": "a castle antechamber before the throne room: a statue of the crowned king covered in glowing purple veins, dark purple tentacles creeping "
                 "from the floor cracks, torn red carpet, overturned candelabras, heavy purple corruption",
 "t-trono": "a royal throne room fully taken by corruption: a cracked golden throne on a dais, dark purple tentacles bursting from the floor and climbing the pillars, "
            "a giant glowing purple eye on the back wall, wide glowing purple cracks everywhere, torn banners, dark purple mist",
 "s-escada": "a damp castle basement stair hall: wet stone floor with green moss, puddles, broken barrels and crates, cobwebs in the corners, chains on the walls, faint purple cracks",
 "s-celas": "castle dungeon prison cells: rusty iron bars, open cell doors, straw beds, chains and shackles on the walls, skeletons in a cell, puddles and moss, purple corruption cracks",
 "s-cripta": "a crypt of the kings: stone sarcophagi with carved lids, some lids pushed open with purple mist coming out, candles, skulls and bones, "
             "glowing purple corruption cracks spreading across the floor, dark purple tentacles",
 "s-passagem": "a forgotten narrow secret passage: cracked stone floor, roots coming through the walls, cobwebs, old bones, a few candles, glowing purple cracks",
 "t-salao": "a royal great hall where a feast was suddenly abandoned: long banquet tables with white cloths and rotten food, knocked over chairs, spilled goblets and plates, "
            "candle chandeliers, torn royal red tapestries and banners on the walls, a long red carpet, first glowing purple corruption cracks creeping across the stone floor from the walls",
}
if __name__ == "__main__":
    f, sala = sys.argv[1], sys.argv[2]
    can = tapa_vazio(andar(f))
    sb = os.path.join(OUT, "f0-608-864.png")
    if sala != "t-salao" and os.path.exists(sb):   # mesmo tom escuro do Salão já pintado, antes de pintar
        fl = lambda q: q[((q[..., :3].max(-1) - q[..., :3].min(-1)) < 30) & (q[..., 3] > 0) & (q[..., :3].max(-1) > 40)][:, :3].mean(0)
        k = fl(np.array(Image.open(sb).convert("RGBA")).astype(np.float32)) / (fl(np.array(andar("f0")).astype(np.float32)[864:1376, 608:1120]) + 1)
        a = np.array(can).astype(np.float32); a[..., :3] = np.clip(a[..., :3] * k, 0, 255); can = Image.fromarray(a.astype(np.uint8))
    can.save(os.path.join(OUT, f"{f}-base.png"))
    for x, y in SALAS[(f, sala)]:
        dst = os.path.join(OUT, f"{f}-{x}-{y}.png" if sala == "t-salao" else f"{sala}-{x}-{y}.png")
        if not os.path.exists(dst):
            base = can.crop((x, y, x + 512, y + 512))
            ds = DESC[sala] + (", fill the empty right half of the room too: another abandoned banquet table, fallen chairs, a broken suit of armor" if x > SALAS[(f, sala)][0][0] + 200 else "")
            L = images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(base), "width": 512, "height": 512}],
                  "image_size": {"width": 512, "height": 512}, "description": ds + ", " + CLIMA, "seed": 11})))
            L[0].convert("RGBA").save(dst)
        res = Image.open(dst).convert("RGBA"); can.paste(res, (x, y)); print("bloco", x, y, flush=True)
        if sala == "t-salao" and (x, y) == SALAS[(f, sala)][0]:   # o resto da base recebe o tom do 1º bloco (senão o PixelLab mantém o claro original)
            fl = lambda q: q[((q[..., :3].max(-1) - q[..., :3].min(-1)) < 30) & (q[..., 3] > 0) & (q[..., :3].max(-1) > 40)][:, :3].mean(0)
            r = np.array(res).astype(np.float32); a = np.array(can).astype(np.float32); raw = np.array(andar(f)).astype(np.float32)[y:y + 512, x:x + 512]
            k = fl(r) / (fl(raw) + 1); m = np.ones(a.shape[:2], bool); m[y:y + 512, x:x + 512] = False
            a[m, :3] = np.clip(a[m, :3] * k, 0, 255); can = Image.fromarray(a.astype(np.uint8))
