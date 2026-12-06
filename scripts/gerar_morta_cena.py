#!/usr/bin/env python3
"""Floresta Morta pintada como cena (p216.256) — estilo "noite assombrada" (exemplo B aprovado).
1) base: monta o mapa inteiro (72×60 blocos de 32 px = 2304×1920) a partir das paredes da fase — clareiras com o chão
   de musgo da arte antiga, mata morta nas paredes, trilha de terra ligando os corredores — e escurece (como o exemplo).
2) pintura: blocos de 512 px em sequência (edit-images-v2, edit_with_text); cada bloco parte da base já com os vizinhos
   pintados por cima, para o estilo continuar nas emendas. Retoma de onde parou (pula blocos já salvos).
Saída: scripts/art-src/morta/base.png, bloco-<x>-<y>.png. Montagem: scripts/montar_morta_cena.py.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_morta_cena.py [base|pintar]"""
import os, sys, json, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(ROOT, "scripts/art-src/morta")
T, COLS, ROWS = 32, 72, 60; W, H = COLS * T, ROWS * T
XS = [0, 448, 896, 1344, 1792]; YS = [0, 469, 938, 1408]
SALAS = {  # rect em blocos (iguais aos da fase) e o que cada clareira tem
 "morta-00": ((8, 6, 12, 12), "the Valley of Crows: dead trees full of black crows, crow feathers and bones on the ground, an old scarecrow at the edge"),
 "morta-10": ((29, 7, 14, 10), "an opened crypt: a sunken stone crypt entrance with broken stone coffins and spilled bones near the tree line"),
 "morta-20": ((50, 5, 16, 12), "the throne glade of the Necromancer Queen: a dark ritual circle of pale stones and purple candles on the ground, bone totems at the edges, the middle kept open for the boss fight"),
 "morta-01": ((6, 25, 16, 10), "the cemetery gate: rows of crooked old gravestones and a rusty iron fence along the edges"),
 "morta-11": ((30, 24, 12, 12), "a ruined chapel: broken stone chapel walls and a collapsed arch at the edges, a cracked stone floor in the middle"),
 "morta-21": ((51, 25, 14, 10), "the Bone Trail: piles of bones and skulls along the trail, a fallen dead tree at the edge"),
 "morta-02": ((6, 45, 16, 11), "the swamp of the hanged: dark murky swamp pools at the edges with reeds, ropes hanging from dead branches"),
 "morta-12": ((29, 44, 14, 12), "a deep ossuary: walls of stacked skulls at the edges, bone piles and an old stone sarcophagus"),
 "morta-22": ((50, 45, 16, 11), "the crow altar: a moss-covered stone altar with black feathers, crows on dead trees, candles"),
}
CORR = [(42, 29, 9, 3), (35, 17, 3, 7), (13, 18, 3, 7), (57, 17, 2, 8), (22, 29, 8, 3), (20, 11, 9, 3),
        (13, 35, 3, 10), (35, 36, 3, 8), (57, 35, 3, 10), (22, 49, 7, 3), (43, 49, 7, 3)]
ESTILO = ("haunted necromancer's dead forest at night, top-down dark fantasy pixel art like a hand-painted RPG map: "
          "the open clearings are dark ashen earth covered in withered purple-grey grass, fallen black leaves and pale bone fragments, "
          "the trail is old cracked flagstones half buried in mud and roots, "
          "the dark areas are a thick wall of gnarled black dead trees with hanging moss and cobwebs, their roots crawling over the edges, "
          "faint sickly green will-o'-wisp lights and low purple mist pooling in the clearings")
REGRA = ("keep every clearing, trail and tree wall exactly where it is, the trail stays clear and walkable, "
         "keep the middle of each clearing open, put objects only near the edges, same pixel size, no text, no characters, no creatures")

def piso():
    m = np.zeros((ROWS, COLS), bool)
    for _, ((x, y, w, h), _) in SALAS.items(): m[y:y + h, x:x + w] = True
    for (x, y, w, h) in CORR: m[y:y + h, x:x + w] = True
    return m

def ladrilho(src, box, size, seed):
    p = Image.open(src).convert("RGB").crop(box); pw, ph = p.size; rnd = random.Random(seed)
    out = Image.new("RGB", size)
    for y in range(-ph // 2, size[1], ph // 2):
        for x in range(-pw // 2, size[0], pw // 2):
            q = p.transpose(Image.FLIP_LEFT_RIGHT) if rnd.random() < .5 else p
            msk = Image.new("L", (pw, ph), 0); ImageDraw.Draw(msk).ellipse((0, 0, pw, ph), 255)
            out.paste(q, (x + rnd.randint(-8, 8), y + rnd.randint(-8, 8)), msk.filter(ImageFilter.GaussianBlur(10)))
    return out

def base():
    """parte de cima (linhas 0–42) = arte antiga capturada no jogo (chão, trilha, mata; scripts/art-src/morta/mapa-env.png);
    a fileira nova (linhas 42–60) copia a fileira do meio (mesmo desenho de salas, 20 linhas abaixo) e os três
    corredores verticais novos copiam corredores verticais de cima; onde a clareira não bate com as paredes da fase,
    o bloco de 32 px é trocado pelo vizinho certo (chão ↔ mata)."""
    env = Image.open(os.path.join(A, "mapa-env.png")).convert("RGB")
    img = Image.new("RGB", (W, H)); img.paste(env.crop((0, 0, W, 42 * T)), (0, 0))
    img.paste(env.crop((0, 22 * T, W, 40 * T)), (0, 42 * T))
    for (sx, sy, dy, n) in [(12.5, 18, 35, 7), (34.5, 17, 36, 6), (56, 17, 35, 7)]:
        img.paste(env.crop((int(sx * T), sy * T, int(sx * T) + 4 * T, (sy + n) * T)), (int(sx * T), dy * T))
    a = np.array(img).astype(np.float32); m = piso()
    lum = np.array([[a[r * T + 4:r * T + 28, c * T + 4:c * T + 28].mean() for c in range(COLS)] for r in range(ROWS)])
    clara = lum > 70
    print("blocos trocados:", int((clara != m).sum()))
    for _ in range(4):
        for r in range(ROWS):
            for c in range(COLS):
                if clara[r, c] == m[r, c]: continue
                best = None
                for d in range(1, 8):
                    for dr, dc in ((0, -d), (0, d), (-d, 0), (d, 0)):
                        rr, cc = r + dr, c + dc
                        if 0 <= rr < ROWS and 0 <= cc < COLS and m[rr, cc] == m[r, c] and clara[rr, cc] == m[rr, cc]: best = (rr, cc); break
                    if best: break
                if best:
                    a[r * T:(r + 1) * T, c * T:(c + 1) * T] = a[best[0] * T:(best[0] + 1) * T, best[1] * T:(best[1] + 1) * T]; clara[r, c] = m[r, c]
    img = Image.fromarray(a.astype(np.uint8)); img = ImageEnhance.Brightness(img).enhance(.7)
    img.save(os.path.join(A, "base.png")); print("base", img.size)

def desc(x, y):
    ov = []
    for k, ((rx, ry, rw, rh), t) in SALAS.items():
        ix = max(0, min(x + 512, (rx + rw) * T) - max(x, rx * T)); iy = max(0, min(y + 512, (ry + rh) * T) - max(y, ry * T))
        if ix * iy > 0: ov.append((ix * iy, t))
    ov.sort(reverse=True)
    extra = "; ".join(t for _, t in ov[:2])
    return ESTILO + (("; in this area: " + extra) if extra else "") + "; " + REGRA

def pintar():
    from pixellab_api import post, job, images_of, b64, balance
    can = Image.open(os.path.join(A, "base.png")).convert("RGBA")
    b0 = balance()["subscription"]["generations"]
    for y in YS:
        for x in XS:
            dst = os.path.join(A, f"bloco-{x}-{y}.png")
            if not os.path.exists(dst):
                blk = can.crop((x, y, x + 512, y + 512))
                L = images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(blk), "width": 512, "height": 512}],
                      "image_size": {"width": 512, "height": 512}, "description": desc(x, y), "seed": 23})))
                L[0].convert("RGBA").save(dst); print("bloco", x, y, flush=True)
            can.paste(Image.open(dst).convert("RGBA"), (x, y))
    print("gasto", b0 - balance()["subscription"]["generations"])

if __name__ == "__main__":
    {"base": base, "pintar": pintar}[sys.argv[1] if len(sys.argv) > 1 else "base"]()
