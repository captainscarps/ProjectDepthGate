#!/usr/bin/env python3
"""Ilhas no estilo arquipélago tropical (p216.228) — monta o chão "assado" da fase rio.
Desenha a água turquesa (rasa perto das ilhas, funda longe) com espuma batendo nos penhascos, as ilhas de grama com a
parede de penhasco aparecendo embaixo (só nas faixas de parede: a área andável não muda), caminhos de pedra ligando as
pontes ao centro de cada sala, pontes de tábua com cordas e postes, rochas no mar, e o cais com o barco na entrada.
Peças do PixelLab em scripts/art-src/ilhas (scripts/gerar_ilhas.py); palmeiras, bananeiras e juncos da aldeia.
Saída: assets/pixel-art/newmaps/rib-<x>-<y>.png (pedaços de 512 px) + rib-meta.json ("front": objetos altos que ficam na
frente/atrás do herói pela altura) + rib-p<n>.png (texturas desses objetos).
Geometria: scripts/art-src/ilhas/rio_geo.json (paredes, salas e corredores tirados do jogo).
Uso: python3 scripts/build_ilhas.py"""
import os, json, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/ilhas"); OUT = os.path.join(ROOT, "assets/pixel-art/newmaps")
A = os.path.join(ROOT, "assets/pixel-art")
T = 32; rnd = random.Random(7); np.random.seed(7)
G = json.load(open(os.path.join(SRC, "rio_geo.json")))
W, H = G["world"]["cols"], G["world"]["rows"]; PW, PH = W * T, H * T
walk = np.array([[c == "." or c == " " for c in row] for row in G["grid"]])
rooms = [r["rect"] for r in G["rooms"]]; corr = G["corr"]

def noise(h, w, s, seed):
    r = np.random.RandomState(seed); a = r.rand(h // s + 2, w // s + 2)
    return np.array(Image.fromarray((a * 255).astype(np.uint8)).resize(((w // s + 2) * s, (h // s + 2) * s), Image.BICUBIC))[:h, :w] / 255.0
def fbm(h, w, seed): return (noise(h, w, 64, seed) * .5 + noise(h, w, 24, seed + 1) * .3 + noise(h, w, 8, seed + 2) * .2)

# ── máscaras (meia resolução: pixels de 2×2, como a arte do jogo) ──────────────────────────────────────────────────────
S = 2; w2, h2 = PW // S, PH // S
yy, xx = np.mgrid[0:h2, 0:w2]
land = np.zeros((h2, w2), bool); cliff_bot = np.full(w2, -1)
wob = fbm(h2, w2, 3)
for r in rooms:
    x0, y0, x1, y1 = r["x"] * T // S, r["y"] * T // S, (r["x"] + r["w"]) * T // S, (r["y"] + r["h"]) * T // S
    m = 7 + (wob * 9).astype(int)   # borda orgânica: 7–16 px (meia resolução) para fora da área andável
    inside = (xx >= x0 - m) & (xx < x1 + m) & (yy >= y0 - m) & (yy < y1 + 2 + (wob * 4).astype(int))
    # cantos arredondados
    cx = np.clip(xx, x0, x1 - 1); cy = np.clip(yy, y0, y1 - 1); d = np.hypot(xx - cx, yy - cy)
    inside &= d <= (m + 1)
    land |= inside
    per = 2 * ((x1 - x0) + (y1 - y0)); rr_ = np.random.RandomState(r["x"] * 31 + r["y"])
    for k in range(per // 26):   # lóbulos irregulares presos à borda (só para fora: a área andável fica toda em terra)
        side = rr_.randint(3); t_ = rr_.rand()
        if side == 0: px_, py_ = x0 + t_ * (x1 - x0), y0
        elif side == 1: px_, py_ = x0 + (rr_.rand() < .5) * (x1 - x0), y0 + t_ * (y1 - y0) * .85
        else: px_, py_ = x0 + t_ * (x1 - x0), y0 + rr_.rand() * 10
        rad = 10 + rr_.rand() * 22
        land |= (xx - px_) ** 2 + ((yy - py_) * 1.2) ** 2 <= rad ** 2
land = ndimage.gaussian_filter(land.astype(float), 2.2) > .5
for r in rooms:   # garante a área andável inteira
    land[r["y"] * T // S - 2:(r["y"] + r["h"]) * T // S + 2, r["x"] * T // S - 2:(r["x"] + r["w"]) * T // S + 2] = True
# corredores = pontes sobre a água (as células do corredor fora das salas)
bridge = np.zeros((h2, w2), bool); BR = []
for c in corr:
    x0, y0, x1, y1 = c["x"] * T // S, c["y"] * T // S, (c["x"] + c["w"]) * T // S, (c["y"] + c["h"]) * T // S
    bridge[y0:y1, x0:x1] = True; BR.append((x0, y0, x1, y1, "h" if c["w"] > c["h"] else "v"))
bridge &= ~land
# penhasco: abaixo da borda de baixo de cada ilha, 34 px (meia resolução = 68 px no jogo)
CH = 34
lab, n = ndimage.label(land)
cliff = np.zeros((h2, w2), bool); cliff_top = np.full((h2, w2), -1)
for x in range(w2):
    col = land[:, x]; ys = np.nonzero(col)[0]
    if not len(ys): continue
    # cada trecho contínuo de terra nesta coluna termina num penhasco
    br = np.nonzero(np.diff(np.r_[col.astype(int), 0]) == -1)[0]
    for b in br:
        h = CH + int(wob[min(b, h2 - 1), x] * 6)
        cliff[b + 1:b + 1 + h, x] = True; cliff_top[b + 1:b + 1 + h, x] = b + 1
cliff &= ~land
solid = land | cliff
dist = ndimage.distance_transform_edt(~solid)

# ── água ────────────────────────────────────────────────────────────────────────────────────────────────────────────
shallow = np.array([48, 176, 182]); mid = np.array([26, 136, 162]); deep = np.array([16, 86, 134])
t = np.clip(dist / 46, 0, 1)[..., None]
water = np.where(t < .5, shallow * (1 - t * 2) + mid * (t * 2), mid * (1 - (t - .5) * 2) + deep * ((t - .5) * 2))
n1 = fbm(h2, w2, 11); water += ((n1 - .5) * 26)[..., None]
# reflexos: traços curtos claros
wav = (noise(h2, w2, 3, 21) > .93) & (noise(h2, w2, 40, 22) > .5)
water[wav] = water[wav] * .7 + np.array([150, 225, 225]) * .3
# espuma: anel branco na base do penhasco e anel ralo mais longe
fo = noise(h2, w2, 2, 31)
f1 = (dist > 0) & (dist < 3.5 + fo * 2.5); water[f1] = water[f1] * .25 + np.array([236, 252, 250]) * .75
f2 = (dist > 6) & (dist < 8.5) & (fo > .55); water[f2] = water[f2] * .5 + np.array([200, 245, 240]) * .5
img = np.zeros((h2, w2, 3)); img[:] = water

# ── penhasco (textura do PixelLab repetida na horizontal) ─────────────────────────────────────────────────────────────
def crop(im):
    a = np.array(im)[:, :, 3] > 0; ys, xs = np.nonzero(a); return im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
CL = []
for i in (0, 2, 3):
    c = crop(Image.open(os.path.join(SRC, "penhasco", f"opcoes-{i}.png")).convert("RGBA"))
    c = c.crop((0, int(c.height * .16), c.width, c.height))   # sem o musgo de cima (a grama da ilha cobre a borda)
    CL.append(np.array(c.resize((int(c.width * (CH + 6) / c.height), CH + 6), Image.NEAREST)).astype(float))
cl_img = np.zeros((h2, w2, 3)); xoff = 0; k = 0
for x in range(w2):
    src = CL[(x // 60) % len(CL)]; sx = x % src.shape[1]
    ys = np.nonzero(cliff[:, x])[0]
    for y in ys:
        sy = min(src.shape[0] - 1, y - cliff_top[y, x]); px = src[sy, sx]
        cl_img[y, x] = px[:3] if px[3] > 0 else [46, 40, 36]
# sombreado: escurece a parte de baixo (molhada) e as pontas laterais
fy = np.where(cliff, (yy - cliff_top) / CH, 0)
cl_img *= (1 - np.clip(fy - .55, 0, 1) * .55)[..., None]
img[cliff] = cl_img[cliff]

# ── grama ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
g0 = np.array([96, 150, 56]); g1 = np.array([122, 172, 66]); g2 = np.array([74, 122, 44])
gn = fbm(h2, w2, 41); gs = noise(h2, w2, 3, 42)
grass = g0 + (g1 - g0) * np.clip((gn - .45) * 3, 0, 1)[..., None]
grass = np.where((gn < .38)[..., None], g2 + (g0 - g2) * ((gn / .38)[..., None]), grass)
grass += ((gs - .5) * 18)[..., None]
# terra/areia em manchas
dn = fbm(h2, w2, 51); dirt = (dn > .66)
grass[dirt] = grass[dirt] * .35 + np.array([170, 138, 88]) * .65
# beirada: grama mais escura e um lábio de rocha na borda
edge = land & ~ndimage.binary_erosion(land, iterations=3)
grass[edge] *= .72
lip = land & ~ndimage.binary_erosion(land, iterations=1)
grass[lip] = [52, 58, 40]
for g_ in G["rooms"]:
    if g_["id"] != "rio-12": continue
    q = g_["rect"]; X0, Y0, X1, Y1 = (q["x"] - 2) * T // S, (q["y"] + q["h"] * .42) * T // S, (q["x"] + q["w"] + 2) * T // S, (q["y"] + q["h"] + 3) * T // S
    sand = land & (xx >= X0) & (xx < X1) & (yy >= Y0 + (noise(h2, w2, 10, 81) * 16).astype(int)) & (yy < Y1)
    sc_ = np.array([226, 200, 142]) + ((noise(h2, w2, 2, 82) - .5) * 30)[..., None]
    grass[sand] = sc_[sand]; grass[sand & lip] = [150, 126, 86]
tuf = (noise(h2, w2, 1, 71) > .965) & land & ~lip & ~(grass[..., 0] > 200); grass[tuf] = [58, 96, 34]
tuf2 = np.roll(tuf, -1, 0) & land; grass[tuf2] = [140, 190, 80]
flo = (noise(h2, w2, 1, 72) > .994) & land & ~edge; fc = np.random.RandomState(73).randint(3, size=(h2, w2))
grass[flo & (fc == 0)] = [232, 70, 62]; grass[flo & (fc == 1)] = [246, 238, 210]; grass[flo & (fc == 2)] = [250, 200, 70]
img[land] = grass[land]

# ── caminhos de pedra: da boca de cada ponte até o centro da sala ──────────────────────────────────────────────────────
path = np.zeros((h2, w2), bool)
def seg(ax, ay, bx, by, wdt):
    m = Image.new("L", (w2, h2)); d = ImageDraw.Draw(m); d.line([(ax, ay), (bx, by)], fill=255, width=wdt)
    d.ellipse([bx - wdt / 2, by - wdt / 2, bx + wdt / 2, by + wdt / 2], fill=255); d.ellipse([ax - wdt / 2, ay - wdt / 2, ax + wdt / 2, ay + wdt / 2], fill=255)
    return np.array(m) > 0
for r in rooms:
    cx, cy = (r["x"] + r["w"] / 2) * T / S, (r["y"] + r["h"] / 2) * T / S
    for (x0, y0, x1, y1, o) in BR:
        bx, by = (x0 + x1) / 2, (y0 + y1) / 2; rx0, ry0, rx1, ry1 = r["x"] * T / S, r["y"] * T / S, (r["x"] + r["w"]) * T / S, (r["y"] + r["h"]) * T / S
        if o == "h" and ry0 <= by <= ry1 and (abs(x0 - rx1) < 20 or abs(x1 - rx0) < 20):
            ex = rx1 if abs(x0 - rx1) < 20 else rx0; path |= seg(ex, by, cx, by, 30) | seg(cx, by, cx, cy, 24)
        if o == "v" and rx0 <= bx <= rx1 and (abs(y0 - ry1) < 20 or abs(y1 - ry0) < 20):
            ey = ry1 if abs(y0 - ry1) < 20 else ry0; path |= seg(bx, ey, bx, cy, 30) | seg(bx, cy, cx, cy, 24)
    path |= seg(cx - 1, cy, cx + 1, cy, 44)
path &= ndimage.binary_erosion(land, iterations=4)
path &= ~((noise(h2, w2, 5, 61) > .8) & ~ndimage.binary_erosion(path, iterations=3))   # borda quebrada
# pedras do calçamento: pedras irregulares (Voronoi) com rejunte escuro e luz em cima
from scipy.spatial import cKDTree
rr = np.random.RandomState(5); pts = np.c_[rr.rand(9000) * w2, rr.rand(9000) * h2]
_, lbl = cKDTree(pts).query(np.c_[xx.ravel(), yy.ravel()]); lbl = lbl.reshape(h2, w2)
cols_ = np.array([150, 138, 118]) + rr.randint(-26, 26, (len(pts), 1)) + np.c_[rr.randint(-8, 8, len(pts)), np.zeros(len(pts)), rr.randint(-10, 6, len(pts))]
cob = cols_[lbl].astype(float)
mort = np.zeros((h2, w2), bool); mort[1:, :] |= lbl[1:, :] != lbl[:-1, :]; mort[:, 1:] |= lbl[:, 1:] != lbl[:, :-1]
up = np.zeros((h2, w2), bool); up[1:, :] = (lbl[1:, :] != lbl[:-1, :]); cob[np.roll(up, 1, 0) & ~mort] += 24
cob[mort] = [66, 60, 50]
img[path] = cob[path]

# ── pontes ────────────────────────────────────────────────────────────────────────────────────────────────────────────
POSTS = []
for (x0, y0, x1, y1, o) in BR:
    bm = bridge[y0:y1, x0:x1]
    if not bm.any(): continue
    # sombra na água
    sh = np.zeros((h2, w2), bool); sh[y0 + 5:y1 + 5, x0 + 3:x1 + 3] = True; sh &= ~solid & ~bridge; img[sh] *= .62
    for yy_ in range(y0, y1):
        for xx_ in range(x0, x1):
            if not bridge[yy_, xx_]: continue
            k = (xx_ - x0) if o == "h" else (yy_ - y0)   # tábuas atravessadas ao caminho
            q = (yy_ - y0) if o == "h" else (xx_ - x0)
            plank = k // 7; gap = k % 7 == 6
            base = np.array([122, 86, 52]) + ((plank * 37) % 5 - 2) * 7
            c = base * (.55 if gap else 1) * (1 - .1 * (q % 11 == 0))
            img[yy_, xx_] = c
    # bordas escuras + postes e cordas
    if o == "h":
        for yb in (y0, y1 - 1): img[yb, x0:x1][bridge[yb, x0:x1]] = [62, 42, 26]
        for px in range(x0 + 4, x1, 26): POSTS += [(px, y0 + 1), (px, y1 - 2)]
    else:
        for xb in (x0, x1 - 1): img[y0:y1, xb][bridge[y0:y1, xb]] = [62, 42, 26]
        for py in range(y0 + 4, y1, 26): POSTS += [(x0 + 1, py), (x1 - 2, py)]
base = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((PW, PH), Image.NEAREST).convert("RGBA")
dr = ImageDraw.Draw(base)
for (x0, y0, x1, y1, o) in BR:
    X0, Y0, X1, Y1 = x0 * S, y0 * S, x1 * S, y1 * S
    if o == "h":
        for yb in (Y0 + 4, Y1 - 6): dr.line([(X0, yb), (X1, yb)], fill=(196, 160, 104), width=2)
    else:
        for xb in (X0 + 4, X1 - 6): dr.line([(xb, Y0), (xb, Y1)], fill=(196, 160, 104), width=2)
for (px, py) in POSTS:
    X, Y = px * S, py * S; dr.rectangle([X - 4, Y - 6, X + 4, Y + 6], fill=(78, 52, 30)); dr.rectangle([X - 4, Y - 6, X + 4, Y - 3], fill=(138, 98, 58))

# ── objetos ───────────────────────────────────────────────────────────────────────────────────────────────────────────
def load(p, h=None, w=None):
    im = crop(Image.open(p).convert("RGBA"))
    if h: im = im.resize((max(1, round(im.width * h / im.height)), h), Image.NEAREST)
    if w: im = im.resize((w, max(1, round(im.height * w / im.width))), Image.NEAREST)
    return im
free = ~(solid | bridge)
free_px = Image.fromarray((free * 255).astype(np.uint8)).resize((PW, PH), Image.NEAREST); free_px = np.array(free_px) > 0
taken = np.zeros((PH, PW), bool)
def fits(x, y, w, h, pad=10):
    x0, y0, x1, y1 = int(x - w / 2) - pad, int(y - h) - pad, int(x + w / 2) + pad, int(y) + pad
    if x0 < 0 or y0 < 0 or x1 >= PW or y1 >= PH: return False
    return free_px[y0:y1, x0:x1].all() and not taken[y0:y1, x0:x1].any()
def put(im, x, y):   # base (abaixo de tudo)
    base.alpha_composite(im, (int(x - im.width / 2), int(y - im.height))); taken[max(0, int(y - im.height)):int(y), max(0, int(x - im.width / 2)):int(x + im.width / 2)] = True
RID = {g_["id"]: g_["rect"] for g_ in G["rooms"]}
# cachoeiras no penhasco de baixo da Corredeira (fora da boca da ponte)
q = RID["rio-00"]; QX0, QX1, QY1 = q["x"] * T, (q["x"] + q["w"]) * T, (q["y"] + q["h"]) * T
for k, f in enumerate((.2, .72)):
    im = load(os.path.join(SRC, "cachoeira", f"opcoes-{(0, 2)[k]}.png"), h=124); x = QX0 + (QX1 - QX0) * f
    if any(c["x"] * T - 90 < x < (c["x"] + c["w"]) * T + 90 and c["y"] * T >= QY1 - 40 for c in corr): x += 160
    put(im, x, QY1 + 92)
# corais em volta da Enseada dos Corais
q = RID["rio-22"]; CR = [load(os.path.join(SRC, "corais", f"opcoes-{i}.png"), h=hh) for i, hh in ((0, 86), (1, 74), (2, 92), (3, 80))]
for k in range(3000):
    if sum(1 for _ in range(0)) or k > 2999: break
cn = 0
for k in range(4000):
    if cn >= 9: break
    im = CR[rnd.randrange(4)]; x = rnd.randrange(q["x"] * T - 200, (q["x"] + q["w"]) * T + 200); y = rnd.randrange(q["y"] * T - 120, (q["y"] + q["h"]) * T + 260)
    if 0 < x < PW and 0 < y < PH and fits(x, y, im.width, im.height, 8): put(im, x, y); cn += 1
# rochas no mar
ROCK = [load(os.path.join(SRC, "rochas", f"opcoes-{i}.png"), h=hh) for i, hh in ((0, 78), (1, 70), (2, 84), (3, 56), (0, 54), (2, 60))]
placed = 0
for k in range(4000):
    if placed >= 46: break
    im = ROCK[rnd.randrange(len(ROCK))]; x, y = rnd.randrange(40, PW - 40), rnd.randrange(60, PH - 20)
    if fits(x, y, im.width, im.height, 18): put(im, x, y); placed += 1
# cais e barco na entrada (Margem das Ilhas): à esquerda da sala, na água
ent = next(r for r in G["rooms"] if r["id"] == "rio-01")["rect"]
dock = load(os.path.join(SRC, "cais", "opcoes-1.png"), w=200)
dx, dy = ent["x"] * T - 70, (ent["y"] + ent["h"] * .62) * T
base.alpha_composite(dock, (int(dx - dock.width / 2), int(dy - dock.height / 2)))
boat = load(os.path.join(SRC, "barco", "opcoes-0.png"), w=120)
base.alpha_composite(boat, (int(dx - boat.width / 2 - 30), int(dy + dock.height / 2 - 20)))
taken[int(dy - 140):int(dy + 160), int(dx - 160):int(dx + 120)] = True

# objetos altos (na frente/atrás do herói pela altura): palmeiras e plantas na beira das ilhas
FRONT, FT = [], {}
def ftex(name, im):
    if name not in FT: FT[name] = im
    return name
PALM = [load(os.path.join(A, "aldeia", f"nat-palmeira{i}.png"), h=150) for i in range(4)]
BAN = [load(os.path.join(A, "aldeia", f"nat-bananeira{i}.png"), h=78) for i in range(4)]
MAR = [load(os.path.join(A, "aldeia", f"nat-margem{i}.png"), h=58) for i in range(4)]
for r in rooms:
    X0, Y0, X1, Y1 = r["x"] * T, r["y"] * T, (r["x"] + r["w"]) * T, (r["y"] + r["h"]) * T
    spots = [(X0 + 8, Y0 + 10), (X1 - 8, Y0 + 10), (X0 + 4, Y1 - 6), (X1 - 4, Y1 - 6)]
    spots += [(X0 + (X1 - X0) * f, Y0 + 6) for f in (.3, .7)]
    def perto_ponte(x, y):   # não tapa a boca das pontes
        for c in corr:
            cx0, cy0, cx1, cy1 = c["x"] * T, c["y"] * T, (c["x"] + c["w"]) * T, (c["y"] + c["h"]) * T
            if cx0 - 110 < x < cx1 + 110 and cy0 - 110 < y < cy1 + 130: return True
        return False
    for i, (x, y) in enumerate(spots):
        if perto_ponte(x, y): continue
        if i < 4 and rnd.random() < .85:
            n = rnd.randrange(4); FRONT.append([int(x), int(y), ftex(f"rib-p{n}", PALM[n]), 1, 18])   # 5º campo: tronco sólido (largura)
        else:
            n = rnd.randrange(4); FRONT.append([int(x), int(y), ftex(f"rib-p{4 + n}", BAN[n]), 1, 24])
    for f in (.18, .5, .82):   # juncos (fora da boca das pontes)
        if perto_ponte(X0 + (X1 - X0) * f, Y1): continue
        n = rnd.randrange(4); FRONT.append([int(X0 + (X1 - X0) * f + rnd.randrange(-20, 20)), int(Y1 + 4), ftex(f"rib-p{8 + n}", MAR[n]), 1])
# barris, caixotes e bandeira no cais
FRONT.append([int(dx + 40), int(dy + 6), ftex("rib-p12", load(os.path.join(A, "props", "barrel.png"), h=34)), 1])
FRONT.append([int(dx + 62), int(dy + 14), ftex("rib-p13", load(os.path.join(A, "props", "crate.png"), h=30)), 1])
FRONT.append([int(ent["x"] * T + 22), int((ent["y"] + 2) * T), ftex("rib-p14", load(os.path.join(A, "props", "banner.png"), h=86)), 1])

# sombras das palmeiras no chão
sh = Image.new("RGBA", (PW, PH)); sd = ImageDraw.Draw(sh)
for x, y, t_, s, *_ in FRONT:
    w = FT[t_].width * .55; sd.ellipse([x - w / 2, y - 7, x + w / 2, y + 5], fill=(0, 0, 0, 70))
base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(2)))

for k, (pth, hh) in json.load(open(os.path.join(SRC, "ilhas_props.json"))).items(): FT[k] = load(os.path.join(ROOT, pth), h=hh)
os.makedirs(OUT, exist_ok=True); Z = 512; cols, rows = math.ceil(PW / Z), math.ceil(PH / Z)
for y in range(rows):
    for x in range(cols):
        base.crop((x * Z, y * Z, min(PW, (x + 1) * Z), min(PH, (y + 1) * Z))).convert("RGB").save(os.path.join(OUT, f"rib-{x}-{y}.png"), optimize=True)
for k, im in FT.items(): im.save(os.path.join(OUT, k + ".png"), optimize=True)
json.dump({"chunk": Z, "cols": cols, "rows": rows, "front": FRONT}, open(os.path.join(OUT, "rib-meta.json"), "w"), separators=(",", ":"))
pv = base.copy()
for x, y, t_, sc, *_ in sorted(FRONT, key=lambda f: f[1]): im = FT[t_]; pv.alpha_composite(im, (int(x - im.width / 2), int(y - im.height)))
pv.convert("RGB").resize((PW // 2, PH // 2), Image.LANCZOS).save("/tmp/qa/ilhas_mapa.png"); pv.convert("RGB").crop((0, 650, 900, 1250)).save("/tmp/qa/ilhas_entrada.png")
print("ok", len(FRONT), "objetos na frente,", placed, "rochas;", sorted(FT))
