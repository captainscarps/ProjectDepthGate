#!/usr/bin/env python3
"""Desenha (pixel a pixel) o arco de arenito do Deserto Esquecido, de frente, e corta em 3 peças:
ds-ruina-e (pilar esquerdo), ds-ruina-m (vão central, sem colisão), ds-ruina-d (pilar direito)."""
import os
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets/pixel-art/newmaps")
rng = np.random.default_rng(7)
W, H = 168, 150
CX, CY = 84, 64            # centro do arco (linha da imposta)
RI, RO = 34, 50            # raio interno / externo do anel de aduelas
PX0, PX1 = 14, 50          # pilar esquerdo; o direito é o espelho
TOP, COR = 6, 15           # topo da cornija / base da cornija
BASE = 140                 # chão dos pilares

OUTL = np.array([66, 40, 24], np.float32)
LIGHT = np.array([226, 182, 116], np.float32)
MID = np.array([198, 148, 86], np.float32)
DARK = np.array([146, 98, 56], np.float32)
MORT = np.array([112, 74, 44], np.float32)
GOLD = np.array([240, 208, 120], np.float32)

yy, xx = np.mgrid[0:H, 0:W]
mx = np.where(xx < CX, xx, W - 1 - xx)            # espelho para desenhar um lado só (depois "quebramos" a simetria)
r = np.sqrt((xx - CX + .5) ** 2 + (yy - CY) ** 2)

# ---------- formas ----------
pillar = (mx >= PX0) & (mx < PX1) & (yy >= CY) & (yy < BASE)
plinth = (mx >= PX0 - 4) & (mx < PX1 + 4) & (yy >= BASE) & (yy < BASE + 8)
capital = (mx >= PX0 - 3) & (mx < PX1 + 3) & (yy >= CY - 2) & (yy < CY + 4)       # imposta saliente
block = (xx >= PX0) & (xx < W - PX0) & (yy >= COR) & (yy < CY)
opening = (r < RI) & (yy < CY)
ring = (r >= RI) & (r < RO) & (yy < CY)
spandrel = block & ~opening & ~ring
cornice = (xx >= PX0 - 4) & (xx < W - PX0 + 4) & (yy >= TOP) & (yy < COR)
body = (pillar | plinth | capital | block | cornice) & ~opening
alive = body.copy()

# ---------- ruínas (quebra assimétrica) ----------
alive &= ~((xx > 118) & (yy < 40) & ((xx - 118) * 0.9 > (yy - 6) * 1.2 + (np.sin(xx / 3.0) * 2)))          # canto superior direito arrancado
alive &= ~((xx > 138) & (yy < 58) & ((xx - 138) > (yy - 40) * 0.6 + 2 + np.sin(yy / 2.5) * 1.5) & (yy > 30))
alive &= ~((xx > 60) & (xx < 78) & (yy >= TOP) & (yy < TOP + 5) & (np.sin(xx / 2.0) > -.2))                 # lascas na cornija
alive &= ~((mx >= PX0) & (mx < PX0 + 9) & (yy >= BASE - 9) & (yy < BASE) & (xx < CX) & (rng.random((H, W)) < 0.0))
# pedras que faltam (buracos pequenos) no tímpano
for _ in range(5):
    hx, hy = int(rng.integers(PX0 + 6, W - PX0 - 20)), int(rng.integers(COR + 4, CY - 20))
    if np.sqrt((hx - CX) ** 2 + (hy - CY) ** 2) > RO + 6:
        alive[hy:hy + 7, hx:hx + 14] = False
alive &= body

# ---------- pedras (fiadas) ----------
def stone_ids(course_h, block_w, region):
    cour = (yy - (TOP if region == "top" else CY)) // course_h
    off = (cour % 2) * (block_w // 2)
    col = (xx + off) // block_w
    ey = (yy - (TOP if region == "top" else CY)) % course_h
    ex = (xx + off) % block_w
    return cour, col, ex, ey

col_img = np.zeros((H, W, 3), np.float32)
tone = np.zeros((H, W), np.float32)

# pilar / plinto: pedras largas
cp, cc, ex, ey = stone_ids(12, 36, "pil")
seed = (cp * 31 + cc * 17).astype(np.int64)
rt = np.sin(seed * 12.9898) * 43758.5453; rt = rt - np.floor(rt)
base_tone = 0.45 + rt * 0.35
edge_l = (ex == 0); edge_t = (ey == 0); edge_b = (ey == 11); edge_r = (ex == 35)
# tímpano e cornija: pedras menores
cp2, cc2, ex2, ey2 = stone_ids(9, 20, "top")
seed2 = (cp2 * 31 + cc2 * 17).astype(np.int64)
rt2 = np.sin(seed2 * 12.9898) * 43758.5453; rt2 = rt2 - np.floor(rt2)
mortar_pil = (ey == 11) | (ex == 35) | (ex == 0) & False
mortar_top = (ey2 == 8) | (ex2 == 19)
# anel: aduelas radiais
ang = np.arctan2(CY - yy, xx - CX + .5)          # 0..pi
seg = np.floor(ang / (np.pi / 11.0)).astype(int)
sang = ang / (np.pi / 11.0) - seg
mortar_ring = (sang < 0.07) | (sang > 0.93)
ring_seed = np.sin(seg * 78.233) * 43758.5453; ring_seed -= np.floor(ring_seed)

is_pil = pillar | plinth | capital
is_top = spandrel | cornice

t = np.where(is_pil, base_tone, np.where(is_top, 0.25 + rt2 * 0.35, 0.62 + ring_seed * 0.3))
img = np.zeros((H, W, 3), np.float32)
for c in range(3):
    # t em [0,1]: interpola DARK→MID→LIGHT
    a = np.where(t < .5, DARK[c] + (MID[c] - DARK[c]) * (t / .5), MID[c] + (LIGHT[c] - MID[c]) * ((t - .5) / .5))
    img[..., c] = a

# luz vinda de cima-esquerda: realce no topo/esquerda de cada pedra, sombra embaixo/direita
def hl(mask_top, mask_left, mask_bot, mask_right, region):
    img[region & mask_top] = img[region & mask_top] * .82 + LIGHT * .18 + 12
    img[region & mask_left] = img[region & mask_left] * .86 + LIGHT * .14
    img[region & mask_bot] = img[region & mask_bot] * .78
    img[region & mask_right] = img[region & mask_right] * .86
hl((ey == 1) & True, (ex == 1), (ey == 10), (ex == 34), is_pil)
hl((ey2 == 0), (ex2 == 0), (ey2 == 7), (ex2 == 18), is_top)
img[is_pil & mortar_pil] = MORT
img[is_top & mortar_top] = MORT
img[ring & mortar_ring] = MORT
ring_lit = ring & ((sang > .1) & (sang < .22))
img[ring_lit] = img[ring_lit] * .9 + LIGHT * .1 + 8

ringline_o = (r >= RO - 1) & (r < RO) & (yy < CY) & (yy >= COR)
ringline_i = (r >= RI) & (r < RI + 1) & (yy < CY)
img[ringline_o & alive] = OUTL * 1.1
img[ringline_i & alive] = OUTL * 1.1
# chave do arco: aduela central maior e mais clara, com glifo dourado
key = ring & (np.abs(xx - CX + .5) < 7) & (yy < CY - RI + 0) & (r < RO + 5) | ((r >= RO - 2) & (r < RO + 5) & (np.abs(xx - CX + .5) < 7) & (yy < CY))
key = key & (yy < CY) & ((np.abs(xx - CX + .5) < 7))
img[key & (r < RO)] = img[key & (r < RO)] * .5 + LIGHT * .5
alive |= key & (r >= RO) & (r < RO + 5) & (yy >= COR - 2)
kb = (np.abs(xx - CX + .5) < 7) & (yy >= CY - RO + 1) & (yy < CY - RI)
img[kb & (np.abs(xx - CX + .5) >= 6)] = OUTL * 1.1
img[kb & (np.abs(xx - CX + .5) < 6)] = img[kb & (np.abs(xx - CX + .5) < 6)] * .8 + GOLD * .2

# faixa decorada na cornija (friso) e glifos dourados
frieze = cornice & (yy >= COR - 5) & (yy < COR - 1)
img[frieze] = img[frieze] * .75
for gx in range(PX0 + 6, W - PX0 - 4, 11):
    for gy in (COR - 4,):
        img[gy:gy + 2, gx:gx + 3] = GOLD * .85
# placas esculpidas nos pilares
for (x0, x1) in ((PX0 + 7, PX1 - 7), (W - PX1 + 7, W - PX0 - 7)):
    for (y0, y1) in ((CY + 12, CY + 40), (CY + 48, BASE - 14)):
        panel = (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
        img[panel] = img[panel] * .72
        img[(xx >= x0) & (xx < x1) & (yy == y0)] = DARK * .8
        img[(xx == x0) & (yy >= y0) & (yy < y1)] = DARK * .8
        img[(xx == x1 - 1) & (yy >= y0 + 1) & (yy < y1)] = LIGHT * .95
        img[(xx >= x0 + 1) & (xx < x1) & (yy == y1 - 1)] = LIGHT * .95
        # glifos
        for gy in range(y0 + 4, y1 - 4, 6):
            for gx in range(x0 + 4, x1 - 4, 5):
                if rng.random() < .75:
                    img[gy:gy + 2, gx:gx + 2] = GOLD * (.75 + rng.random() * .2)
                if rng.random() < .4:
                    img[gy + 2:gy + 4, gx:gx + 1] = GOLD * .7

# interior do vão: lateral dos pilares escurecida (profundidade) e intradorso do arco
soffit = ((r >= RI - 4) & (r < RI) & (yy < CY)) | ((mx >= PX1 - 4) & (mx < PX1) & (yy >= CY) & (yy < BASE))
soffit &= alive
img[soffit & (xx < CX)] = img[soffit & (xx < CX)] * .62
img[soffit & (xx >= CX)] = img[soffit & (xx >= CX)] * .52

sh = ((mx >= PX1 - 6) & (mx < PX1) & (yy >= CY + 4) & (yy < BASE) & alive)
img[sh] = img[sh] * .78
# rachaduras
def crack(x, y, n):
    for _ in range(n):
        if 0 <= x < W and 0 <= y < H and alive[y, x]:
            img[y, x] = OUTL * 1.2
        x += int(rng.integers(-1, 2)); y += 1
for cx0, cy0 in ((24, 92), (40, 70), (130, 100), (146, 76), (100, 30), (66, 24)):
    crack(cx0, cy0, int(rng.integers(10, 22)))

# manchas de areia acumulada na base
sand = np.array([214, 170, 104], np.float32)
drift = alive & (yy >= BASE - 6) & (rng.random((H, W)) < (0.35 * np.clip((yy - (BASE - 6)) / 8.0, 0, 1)))
img[drift] = img[drift] * .5 + sand * .5

# ---------- escombros ----------
rub = np.zeros((H, W), bool)
def blob(cx, cy, rx, ry):
    m = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 < 1
    return m
for (cx, cy, rx, ry) in ((10, 146, 7, 4), (22, 148, 5, 3), (34, 147, 4, 3), (148, 147, 8, 4), (160, 145, 5, 4), (132, 148, 5, 3), (56, 147, 3, 2), (114, 147, 3, 2)):
    rub |= blob(cx, cy, rx, ry)
rub &= ~alive
rt3 = rng.random((H, W))
img[rub] = np.where(rt3[rub, None] < .35, LIGHT, np.where(rt3[rub, None] < .75, MID, DARK))
alive |= rub

# ---------- contorno ----------
a = alive.copy()
pad = np.pad(a, 1)
nb = pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:]
edge = a & ~nb
img[edge] = OUTL
# realce interno de 1px no topo
up = np.pad(a, ((1, 0), (0, 0)))[:-1]
topedge = a & ~up
img[topedge] = np.clip(img[topedge] * 1.0 + 0, 0, 255); img[topedge] = OUTL
# sombra projetada no chão (translúcida) sob os pilares
rgba = np.zeros((H, W, 4), np.uint8)
rgba[..., :3] = np.clip(img, 0, 255).astype(np.uint8)
rgba[..., 3] = np.where(alive, 255, 0)
shadow = ((((xx - 32) / 30.0) ** 2 + ((yy - 146) / 4.0) ** 2) < 1) | ((((xx - 136) / 30.0) ** 2 + ((yy - 146) / 4.0) ** 2) < 1)
shadow &= ~alive
rgba[shadow] = (40, 24, 12, 90)

full = Image.fromarray(rgba, "RGBA")
full.save("/tmp/arco_full.png")
# três peças: pilar esquerdo (0-64), vão (64-104), pilar direito (104-168)
full.crop((0, 0, 64, H)).save(f"{OUT}/ds-ruina-e.png")
full.crop((64, 0, 104, H)).save(f"{OUT}/ds-ruina-m.png")
full.crop((104, 0, 168, H)).save(f"{OUT}/ds-ruina-d.png")
print("OK — arco desenhado")
