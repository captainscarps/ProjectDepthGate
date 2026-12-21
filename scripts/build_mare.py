#!/usr/bin/env python3
"""A Maré (p216.363) — chão "assado" da fase rio2 (noite de tempestade): mar escuro com espuma, ilhotas, passagens de pedra na
correnteza e a arena enorme do Olho da Tempestade. Mesma técnica de build_ilhas.py (meia resolução, penhascos do PixelLab).
Geometria: scripts/art-src/ilhas/rio_mare_geo.json  ->  assets/pixel-art/newmaps/rmb-<x>-<y>.png + rmb-meta.json
Uso: python3 scripts/build_mare.py"""
import os, json, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
from scipy.spatial import cKDTree
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/ilhas"); OUT = os.path.join(ROOT, "assets/pixel-art/newmaps")
T = 32; rnd = random.Random(11); np.random.seed(11)
G = json.load(open(os.path.join(SRC, "rio_mare_geo.json")))
W, H = G["world"]["cols"], G["world"]["rows"]; PW, PH = W * T, H * T
rooms = [r["rect"] for r in G["rooms"]]; corr = G["corr"]; AR = G["arena"]
def noise(h, w, s, seed):
    r = np.random.RandomState(seed); a = r.rand(h // s + 2, w // s + 2)
    return np.array(Image.fromarray((a * 255).astype(np.uint8)).resize(((w // s + 2) * s, (h // s + 2) * s), Image.BICUBIC))[:h, :w] / 255.0
def fbm(h, w, seed): return noise(h, w, 64, seed) * .5 + noise(h, w, 24, seed + 1) * .3 + noise(h, w, 8, seed + 2) * .2
S = 2; w2, h2 = PW // S, PH // S
yy, xx = np.mgrid[0:h2, 0:w2]; wob = fbm(h2, w2, 3)
land = np.zeros((h2, w2), bool)
for r in rooms:
    x0, y0, x1, y1 = r["x"] * T // S, r["y"] * T // S, (r["x"] + r["w"]) * T // S, (r["y"] + r["h"]) * T // S
    m = 7 + (wob * 9).astype(int)
    inside = (xx >= x0 - m) & (xx < x1 + m) & (yy >= y0 - m) & (yy < y1 + 2 + (wob * 4).astype(int))
    cx = np.clip(xx, x0, x1 - 1); cy = np.clip(yy, y0, y1 - 1); inside &= np.hypot(xx - cx, yy - cy) <= (m + 1)
    land |= inside
    rr_ = np.random.RandomState(r["x"] * 31 + r["y"]); per = 2 * ((x1 - x0) + (y1 - y0))
    for k in range(per // 30):
        side = rr_.randint(3); t_ = rr_.rand()
        if side == 0: px_, py_ = x0 + t_ * (x1 - x0), y0
        elif side == 1: px_, py_ = x0 + (rr_.rand() < .5) * (x1 - x0), y0 + t_ * (y1 - y0) * .85
        else: px_, py_ = x0 + t_ * (x1 - x0), y0 + rr_.rand() * 10
        rad = 10 + rr_.rand() * 22; land |= (xx - px_) ** 2 + ((yy - py_) * 1.2) ** 2 <= rad ** 2
land = ndimage.gaussian_filter(land.astype(float), 2.2) > .5
for r in rooms: land[r["y"] * T // S - 2:(r["y"] + r["h"]) * T // S + 2, r["x"] * T // S - 2:(r["x"] + r["w"]) * T // S + 2] = True
bridge = np.zeros((h2, w2), bool); BR = []
for c in corr:
    x0, y0, x1, y1 = c["x"] * T // S, c["y"] * T // S, (c["x"] + c["w"]) * T // S, (c["y"] + c["h"]) * T // S
    bridge[y0:y1, x0:x1] = True; BR.append((x0, y0, x1, y1, "h" if c["w"] > c["h"] else "v"))
bridge &= ~land
CH = 34; cliff = np.zeros((h2, w2), bool); cliff_top = np.full((h2, w2), -1)
for x in range(w2):
    col = land[:, x]
    for b in np.nonzero(np.diff(np.r_[col.astype(int), 0]) == -1)[0]:
        h = CH + int(wob[min(b, h2 - 1), x] * 6); cliff[b + 1:b + 1 + h, x] = True; cliff_top[b + 1:b + 1 + h, x] = b + 1
cliff &= ~land & ~bridge; solid = land | cliff
dist = ndimage.distance_transform_edt(~solid)
# ── mar de tempestade ──
shallow = np.array([30, 78, 104]); mid = np.array([16, 46, 78]); deep = np.array([8, 22, 46])
t = np.clip(dist / 52, 0, 1)[..., None]
water = np.where(t < .5, shallow * (1 - t * 2) + mid * (t * 2), mid * (1 - (t - .5) * 2) + deep * ((t - .5) * 2))
water += ((fbm(h2, w2, 11) - .5) * 22)[..., None]
# cristas de onda: traços longos e claros (ventania)
cr = (noise(h2, w2, 3, 21) > .90) & (noise(h2, w2, 36, 22) > .45); water[cr] = water[cr] * .55 + np.array([140, 176, 200]) * .45
fo = noise(h2, w2, 2, 31)
f1 = (dist > 0) & (dist < 3.5 + fo * 3); water[f1] = water[f1] * .22 + np.array([205, 228, 238]) * .78
f2 = (dist > 6) & (dist < 9) & (fo > .5); water[f2] = water[f2] * .5 + np.array([160, 195, 215]) * .5
img = water.copy()
# ── penhascos ──
def crop(im):
    a = np.array(im)[:, :, 3] > 0; ys, xs = np.nonzero(a); return im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
CL = []
for i in (0, 2, 3):
    c = crop(Image.open(os.path.join(SRC, "penhasco", f"opcoes-{i}.png")).convert("RGBA")); c = c.crop((0, int(c.height * .16), c.width, c.height))
    CL.append(np.array(c.resize((int(c.width * (CH + 6) / c.height), CH + 6), Image.NEAREST)).astype(float))
cl_img = np.zeros((h2, w2, 3))
for x in range(w2):
    src = CL[(x // 60) % len(CL)]; sx = x % src.shape[1]
    for y in np.nonzero(cliff[:, x])[0]:
        px = src[min(src.shape[0] - 1, y - cliff_top[y, x]), sx]; cl_img[y, x] = px[:3] if px[3] > 0 else [30, 28, 30]
fy = np.where(cliff, (yy - cliff_top) / CH, 0); cl_img *= (1 - np.clip(fy - .5, 0, 1) * .6)[..., None]
cl_img = cl_img * np.array([.50, .60, .74]); img[cliff] = cl_img[cliff]
# ── terra: grama escura de luar e pedra molhada ──
g0 = np.array([40, 68, 58]); g1 = np.array([56, 88, 72]); g2 = np.array([28, 50, 48])
gn = fbm(h2, w2, 41); gs = noise(h2, w2, 3, 42)
grass = g0 + (g1 - g0) * np.clip((gn - .45) * 3, 0, 1)[..., None]
grass = np.where((gn < .38)[..., None], g2 + (g0 - g2) * ((gn / .38)[..., None]), grass); grass += ((gs - .5) * 14)[..., None]
dn = fbm(h2, w2, 51); wet = dn > .6; grass[wet] = grass[wet] * .35 + np.array([70, 76, 84]) * .65     # pedra molhada
edge = land & ~ndimage.binary_erosion(land, iterations=3); grass[edge] *= .75
lip = land & ~ndimage.binary_erosion(land, iterations=1); grass[lip] = [30, 38, 40]
tuf = (noise(h2, w2, 1, 71) > .965) & land & ~lip; grass[tuf] = [26, 48, 40]
tuf2 = np.roll(tuf, -1, 0) & land; grass[tuf2] = [84, 120, 100]
img[land] = grass[land]
# ── p216.379: arena de lajes de pedra molhada (assentadas em fiadas), rachaduras, musgo, poças, selo de runas e a poça central ──
cx_, cy_ = AR["cx"] * T // S, AR["cy"] * T // S
ar = [r for r in G["rooms"] if r["id"] == "mare-05"][0]["rect"]
ax0, ay0, ax1, ay1 = ar["x"] * T // S, ar["y"] * T // S, (ar["x"] + ar["w"]) * T // S, (ar["y"] + ar["h"]) * T // S
inar = land & (xx >= ax0 - 6) & (xx < ax1 + 6) & (yy >= ay0 - 6) & (yy < ay1 + 6)
rr = np.random.RandomState(5)
fl = np.zeros((h2, w2, 3)); lab = np.zeros((h2, w2), np.int32); sid = 0; y0_ = 0
SLAB = np.zeros((h2, w2, 2), np.int16)   # posição dentro da laje (u, v)
while y0_ < h2:
    hh_ = int(rr.randint(27, 44)); x0_ = -int(rr.randint(0, 60))
    while x0_ < w2:
        ww_ = int(rr.randint(44, 90)); xa, xb, ya, yb = max(0, x0_), min(w2, x0_ + ww_), y0_, min(h2, y0_ + hh_)
        if xb > xa:
            sid += 1; lab[ya:yb, xa:xb] = sid
            tone = rr.randint(-14, 14); tint = rr.randint(-4, 5)
            fl[ya:yb, xa:xb] = [64 + tone, 72 + tone + rr.randint(-2, 3), 86 + tone + tint]
            uu, vv = np.meshgrid(np.arange(xb - xa), np.arange(yb - ya)); SLAB[ya:yb, xa:xb, 0] = np.minimum(uu, (xb - xa) - 1 - uu); SLAB[ya:yb, xa:xb, 1] = np.minimum(vv, (yb - ya) - 1 - vv)
            # luz vinda de cima-esquerda: leve degradê dentro da laje
            gx = (uu / max(1, xb - xa)) * -8 + (vv / max(1, yb - ya)) * -10 + 5; fl[ya:yb, xa:xb] += gx[..., None]
        x0_ += ww_
    y0_ += hh_
gr_ = np.zeros((h2, w2), bool); gr_[1:, :] |= lab[1:, :] != lab[:-1, :]; gr_[:, 1:] |= lab[:, 1:] != lab[:, :-1]
hi = np.zeros((h2, w2), bool); hi[:-1, :] |= (lab[:-1, :] == lab[1:, :]) & False
top_edge = np.zeros((h2, w2), bool); top_edge[:-1, :] = (lab[:-1, :] != lab[1:, :]); top_edge = np.roll(top_edge, 1, 0) & ~gr_      # 1ª linha de baixo da juntas => luz
left_edge = np.zeros((h2, w2), bool); left_edge[:, :-1] = (lab[:, :-1] != lab[:, 1:]); left_edge = np.roll(left_edge, 1, 1) & ~gr_
bot_edge = np.zeros((h2, w2), bool); bot_edge[1:, :] = (lab[1:, :] != lab[:-1, :]); bot_edge = np.roll(bot_edge, -2, 0) & ~gr_
fl += (noise(h2, w2, 2, 97) - .5)[..., None] * 15 + (noise(h2, w2, 6, 98) - .5)[..., None] * 12      # grão e manchas da pedra
fl[top_edge | left_edge] += 20; fl[bot_edge] -= 18
# rachaduras: caminhos aleatórios escuros que atravessam as lajes
cr_ = np.zeros((h2, w2), bool)
for _ in range(120):
    px_, py_ = rr.randint(0, w2), rr.randint(0, h2); ang = rr.rand() * 6.28
    for st_ in range(rr.randint(10, 34)):
        ang += (rr.rand() - .5) * 1.1; px_ += np.cos(ang) * 1.4; py_ += np.sin(ang) * 1.4
        if 0 <= int(py_) < h2 and 0 <= int(px_) < w2: cr_[int(py_), int(px_)] = True
        if rr.rand() < .06: ang += rr.choice([-1, 1]) * .9
fl[cr_ & ~gr_] = fl[cr_ & ~gr_] * .45
# lascas nas quinas e musgo nas juntas úmidas
chip = (noise(h2, w2, 1, 99) > .93) & (gr_ | top_edge | left_edge | bot_edge); fl[chip] *= .55
gd = ndimage.distance_transform_edt(~gr_); mossn = fbm(h2, w2, 77)
moss = (mossn > .66) & (gd < 3); fl[moss] = fl[moss] * .35 + np.array([46, 84, 62]) * .65
moss2 = (mossn > .72) & (gd < 7) & (noise(h2, w2, 2, 78) > .6); fl[moss2] = fl[moss2] * .5 + np.array([54, 92, 66]) * .5
fl[gr_] = [18, 22, 30]
cob = fl.copy()
# ── onde fica pavimentado: quase toda a arena, com a beirada irregular (lajes soltas e grama) ──
m_edge = np.minimum.reduce([xx - ax0, ax1 - xx, yy - ay0, ay1 - yy]).astype(float)
paved = inar & (m_edge > 5 + fbm(h2, w2, 93) * 26) & ndimage.binary_erosion(land, iterations=5)
paved &= ~((fbm(h2, w2, 94) > .74) & (m_edge < 70))      # buracos onde as lajes se soltaram
img[paved] = fl[paved]
# poças de chuva nos desníveis (refletem o céu escuro)
pud = paved & (fbm(h2, w2, 96) > .71) & (np.hypot(xx - cx_, yy - cy_) > 200)
pud = ndimage.binary_opening(pud, iterations=2)
pd_ = ndimage.distance_transform_edt(pud); pb = np.clip(pd_ / 9, 0, 1)[..., None]
pcol = np.array([14, 28, 48]) * (1 - pb) + np.array([22, 44, 70]) * pb
sky = (np.sin((xx * .9 + yy * 1.6) / 11.0) > .93) & pud; pcol[sky] = pcol[sky] * .6 + np.array([96, 128, 160]) * .4
img[pud] = pcol[pud]; rimp = ndimage.binary_dilation(pud, iterations=1) & ~pud & paved; img[rimp] = np.array([92, 108, 124])
# ── poça central (de onde sai o Cthulhu) ──
pool_d = np.hypot((xx - cx_) * 1.0, (yy - cy_) * 1.15); pool = pool_d < 120
pt = np.clip(pool_d / 120, 0, 1)[..., None]; pw_ = np.array([6, 14, 30]) * (1 - pt) + np.array([18, 46, 70]) * pt
pool_w = pool_d + (fbm(h2, w2, 95) - .5) * 14
rings = (np.sin(pool_w / 7.0) > .9) & pool & (pool_d > 16); pw_[rings] = pw_[rings] * .78 + np.array([110, 150, 180]) * .22
img[pool] = pw_[pool]; rim = (pool_d >= 120) & (pool_d < 127); img[rim] = [26, 34, 46]
rim2 = (pool_d >= 127) & (pool_d < 129); img[rim2 & paved] = [86, 104, 118]
# ── selo de runas ao redor da poça: gravado na laje (apagado) e, em outra textura, o brilho que pulsa no jogo ──
seal = np.zeros((h2, w2), bool); sd = np.hypot(xx - cx_, (yy - cy_) * 1.0); ang_ = np.arctan2(yy - cy_, xx - cx_)
def ring(r0, th=1.2): return (np.abs(sd - r0) < th)
seal |= ring(140, 1.3) | ring(150, .7) | ring(196, 1.3) | ring(205, .7)
for k in range(8): a0 = k * np.pi / 4 + .39; seal |= (np.abs(np.sin(ang_ - a0)) * sd < .9) & (np.cos(ang_ - a0) > 0) & (sd > 150) & (sd < 196)
GLY = [rr.rand(5, 3) > .45 for _ in range(14)]; NG = 36
for gi in range(NG):
    th = gi * 2 * np.pi / NG; g = GLY[rr.randint(len(GLY))]; R0 = 160
    for gy_ in range(5):
        for gx_ in range(3):
            if not g[gy_, gx_]: continue
            for sub in range(3):
                px__ = cx_ + (R0 + gy_ * 5 + sub * 1.2) * np.cos(th) - (gx_ - 1) * 5 * np.sin(th); py__ = cy_ + (R0 + gy_ * 5 + sub * 1.2) * np.sin(th) + (gx_ - 1) * 5 * np.cos(th)
                if 0 <= int(py__) < h2 - 1 and 0 <= int(px__) < w2 - 1: seal[int(py__):int(py__) + 2, int(px__):int(px__) + 2] = True
tri = np.zeros((h2, w2), bool)
for rot in (np.pi / 2, -np.pi / 2 + np.pi / 3 * 0 + np.pi / 3):
    P = [(cx_ + 140 * np.cos(rot + k * 2 * np.pi / 3), cy_ + 140 * np.sin(rot + k * 2 * np.pi / 3)) for k in range(3)]
    for a, b in ((0, 1), (1, 2), (2, 0)):
        for s_ in np.linspace(0, 1, 260): px__ = P[a][0] + (P[b][0] - P[a][0]) * s_; py__ = P[a][1] + (P[b][1] - P[a][1]) * s_; tri[int(py__):int(py__) + 2, int(px__):int(px__) + 2] = True
seal |= tri; seal &= paved | (sd > 130) & land & (m_edge > 8) & ~pool
seal &= ~pool
img[seal] = img[seal] * .35 + np.array([64, 138, 142]) * .65
SEAL_MASK = seal
# ── passagens de pedra na correnteza (corredores) ──
POS = []
for (x0, y0, x1, y1, o) in BR:
    bm = bridge[y0:y1, x0:x1]
    if not bm.any(): continue
    sh = np.zeros((h2, w2), bool); sh[y0 + 4:y1 + 4, x0 + 3:x1 + 3] = True; sh &= ~solid & ~bridge; img[sh] *= .6
    for yy_ in range(y0, y1):
        for xx_ in range(x0, x1):
            if not bridge[yy_, xx_]: continue
            k = (xx_ - x0) if o == "h" else (yy_ - y0); q = (yy_ - y0) if o == "h" else (xx_ - x0)
            stone = cob[yy_, xx_] * .88; edge_ = q < 3 or q > ((y1 - y0) if o == "h" else (x1 - x0)) - 4
            img[yy_, xx_] = stone * (.7 if edge_ else 1)
    # correnteza: riscos de espuma que cruzam a passagem na direção do fluxo
    nz = (noise(h2, w2, 2, 61) > .93) & bridge; img[nz] = img[nz] * .5 + np.array([200, 225, 238]) * .5
for (x0, y0, x1, y1, o) in BR:   # muretas de pedra molhada nas duas bordas (em meia resolução: a camada de cobertura precisa ser idêntica ao chão)
    if o == "h":
        for yb in (y0 + 1, y1 - 3): img[yb:yb + 2, x0:x1] = [96, 112, 126]
    else:
        for xb in (x0 + 1, x1 - 3): img[y0:y1, xb:xb + 2] = [96, 112, 126]
img = np.clip(img, 0, 255)
base = Image.fromarray(img.astype(np.uint8)).resize((PW, PH), Image.NEAREST).convert("RGBA")
# ── objetos: rochas no mar, colunas e arcos ruínas ──
def load(p, h=None, w=None, dark=.62):
    im = crop(Image.open(p).convert("RGBA"))
    if h: im = im.resize((max(1, round(im.width * h / im.height)), h), Image.NEAREST)
    if w: im = im.resize((w, max(1, round(im.height * w / im.width))), Image.NEAREST)
    a = np.array(im).astype(float); a[..., :3] *= np.array([dark * .9, dark * 1.0, dark * 1.18]); return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
free = ~(solid | bridge); free_px = np.array(Image.fromarray((free * 255).astype(np.uint8)).resize((PW, PH), Image.NEAREST)) > 0
taken = np.zeros((PH, PW), bool)
def fits(x, y, w, h, pad=10):
    x0, y0, x1, y1 = int(x - w / 2) - pad, int(y - h) - pad, int(x + w / 2) + pad, int(y) + pad
    if x0 < 0 or y0 < 0 or x1 >= PW or y1 >= PH: return False
    return free_px[y0:y1, x0:x1].all() and not taken[y0:y1, x0:x1].any()
def put(im, x, y):
    taken[max(0, int(y - im.height)):int(y), max(0, int(x - im.width / 2)):int(x + im.width / 2)] = True
ROCKS = []; ROCK = [load(os.path.join(SRC, "rochas", f"opcoes-{i}.png"), h=hh) for i, hh in ((0, 78), (1, 70), (2, 84), (3, 56), (0, 54), (2, 60))]
placed = 0
for k in range(9000):
    if placed >= 120: break
    im = ROCK[rnd.randrange(len(ROCK))]; x, y = rnd.randrange(40, PW - 40), rnd.randrange(60, PH - 20)
    if fits(x, y, im.width, im.height, 22): put(im, x, y); placed += 1; ROCKS.append((x, y, im))
FRONT = []; FT = {}
PIL = [load(os.path.join(SRC, "pilares", f"opcoes-{i}.png"), h=hh) for i, hh in ((0, 130), (1, 124), (2, 118), (3, 126))]
ARC = [load(os.path.join(SRC, "arco", f"opcoes-{i}.png"), h=hh) for i, hh in ((0, 150), (1, 160), (2, 150), (3, 150))]
def tex(name, im): FT[name] = im; return name
for i_, (x, y, im) in enumerate(ROCKS): FRONT.append([int(x), int(y), tex(f"rmb-r{i_}", im), 1, 0])      # p216.379: rochas do mar são sprites (a água anima por baixo delas)
n = 0
for r in rooms:   # colunas quebradas nos cantos de cada ilhota; arena: anel de pilares
    X0, Y0, X1, Y1 = r["x"] * T, r["y"] * T, (r["x"] + r["w"]) * T, (r["y"] + r["h"]) * T
    big = r["w"] > 30
    spots = [(X0 + 12, Y0 + 14), (X1 - 12, Y0 + 14), (X0 + 12, Y1 - 6), (X1 - 12, Y1 - 6)] if not big else \
        [(X0 + (X1 - X0) * f, Y0 + 12) for f in (.1, .26, .42, .58, .74, .9)] + [(X0 + (X1 - X0) * f, Y1 - 4) for f in (.1, .3, .5, .7, .9)] + [(X0 + 10, Y0 + (Y1 - Y0) * f) for f in (.25, .5, .75)] + [(X1 - 10, Y0 + (Y1 - Y0) * f) for f in (.25, .5, .75)]
    for (x, y) in spots:
        if any(c["x"] * T - 90 < x < (c["x"] + c["w"]) * T + 90 and c["y"] * T - 90 < y < (c["y"] + c["h"]) * T + 110 for c in corr): continue
        if abs(x - AR["cx"] * T) < 4 * T and abs(y - AR["cy"] * T) < 4 * T: continue
        k = rnd.randrange(4); FRONT.append([int(x), int(y), tex(f"rmb-p{n}", PIL[k] if (rnd.random() < .8 or big) else ARC[k]), 1, 16]); n += 1
# ══ p216.379: camadas que o jogo anima por cima do mar (ondas, espuma de costa, cachoeiras, névoa, selo de runas) ══
Image.fromarray(np.dstack([img.astype(np.uint8), np.where((solid | bridge) & ~pool, 255, 0).astype(np.uint8)]), "RGBA").save(os.path.join(OUT, "rmb-cover.png"))   # chão que NÃO é água (cobre as ondas)
def pnoise(n, s, seed): a = ndimage.gaussian_filter(np.random.RandomState(seed).rand(n, n), s, mode="wrap"); return (a - a.min()) / (a.max() - a.min())
def up2(a): return Image.fromarray(a, "RGBA").resize((a.shape[1] * 2, a.shape[0] * 2), Image.NEAREST)
rw = np.random.RandomState(404); N = 128
A = np.zeros((N, N, 4), float)   # cristas de onda (vento de oeste): traços curtos e arqueados que o jogo faz correr
def plot(a, x, y, c, al):
    x %= N; y %= N; a[y, x] = np.maximum(a[y, x], [c[0], c[1], c[2], al])
for _ in range(54):
    cx0, cy0, L = rw.randint(0, N), rw.randint(0, N), rw.randint(9, 24); bright = rw.rand() < .4
    for i in range(-L // 2, L // 2 + 1):
        yy_ = int(round(cy0 + (i / (L / 2)) ** 2 * 1.6)); plot(A, cx0 + i, yy_, (150, 196, 224), 150)
        if abs(i) < L * .3: plot(A, cx0 + i, yy_ - 1, (226, 242, 252), 230 if bright else 150)
for _ in range(60): plot(A, rw.randint(0, N), rw.randint(0, N), (210, 232, 246), 170)
up2(A.astype(np.uint8)).tobytes()  # (p216.379: arte antiga em código, não é mais gravada; a água vem do PixelLab → build_agua_art.py)
B = np.zeros((N, N, 4), float); pn = pnoise(N, 3.2, 7); pm = pnoise(N, 1.3, 8); sm = np.clip((pn - .52) / .2, 0, 1)
B[..., :3] = [86, 160, 196]; B[..., 3] = (sm * 120 + (pm > .62) * sm * 90)
up2(B.astype(np.uint8)).tobytes()  # (p216.379: arte antiga em código, não é mais gravada; a água vem do PixelLab → build_agua_art.py)
# espuma de costa: duas faixas (uma avança quando a outra recua; o jogo alterna o brilho delas)
def foam(d0, d1, seed):
    m = (dist > d0) & (dist < d1) & ~bridge; pat = noise(h2, w2, 3, seed) > .36; a = ndimage.gaussian_filter((m & pat).astype(float), 1.2); a = np.clip(a * 1.7, 0, 1)
    q = np.array(Image.fromarray((a * 255).astype(np.uint8)).resize((w2 // 2, h2 // 2), Image.BOX)); out = np.zeros((h2 // 2, w2 // 2, 4), np.uint8); out[..., :3] = [214, 236, 246]; out[..., 3] = q; return out
Image.fromarray(foam(2, 8, 301), "RGBA").tobytes()  # (p216.379: arte antiga em código, não é mais gravada; a água vem do PixelLab → build_agua_art.py); Image.fromarray(foam(7, 14, 302), "RGBA").tobytes()  # (p216.379: arte antiga em código, não é mais gravada; a água vem do PixelLab → build_agua_art.py)
# cachoeiras nos penhascos (água da chuva escorrendo para o mar) + névoa da queda
WP, WH_, WN = 20, 40, 5
def wf_frame(f):
    a = np.zeros((WH_, 13, 4), np.uint8); sh = f * (WP // WN)
    for x in range(13):
        xl = abs(x - 6) / 6.0; off = (x * 7) % WP; ln = 5 + (x * 3) % 5
        for y in range(WH_):
            w_ = 1.0 - .15 * np.sin(y / 3.0 + x)    # leve ondulação nas bordas
            if xl > w_ - .04: continue
            phase = (y + sh + off) % WP
            if phase < ln: c = (232, 246, 252, 245)
            elif (phase + 8) % WP < 3: c = (160, 210, 234, 235)
            else: c = (98, 168, 206, 215)
            if xl > .72: c = (c[0] * .78, c[1] * .84, c[2] * .9, 190)
            if y < 3: c = (c[0], c[1], c[2], int(c[3] * (.5 + y * .17)))
            a[y, x] = c
    a[:, 0, 3] = a[:, 0, 3] // 2; a[:, 12, 3] = a[:, 12, 3] // 2
    return a
sheet = np.concatenate([np.array(up2(wf_frame(f))) for f in range(WN)], 1); Image.fromarray(sheet, "RGBA").tobytes()  # (p216.379: arte antiga em código, não é mais gravada; a água vem do PixelLab → build_agua_art.py)
def mist_frame(f, nf=4):
    a = np.zeros((14, 28), float); yy2, xx2 = np.mgrid[0:14, 0:28]
    for k in range(7):
        ph = ((f / nf) + k / 7.0) % 1.0; cx0 = 14 + (k - 3) * 3.0 + np.sin(k * 2.1) * 2; cy0 = 11 - ph * 7; r = 2.5 + ph * 4.5; al = (1 - ph) ** 1.3
        a = np.maximum(a, np.clip(1 - np.hypot((xx2 - cx0) / 1.5, yy2 - cy0) / r, 0, 1) * al)
    o = np.zeros((14, 28, 4), np.uint8); o[..., :3] = [226, 242, 250]; o[..., 3] = (a * 210).astype(np.uint8); return o
Image.fromarray(np.concatenate([np.array(up2(mist_frame(f))) for f in range(4)], 1), "RGBA").tobytes()  # (p216.379: arte antiga em código, não é mais gravada; a água vem do PixelLab → build_agua_art.py)
FALLS = []; wr = np.random.RandomState(77)
for r in G["rooms"]:
    X0, X1, Y1 = r["rect"]["x"] * T // S, (r["rect"]["x"] + r["rect"]["w"]) * T // S, (r["rect"]["y"] + r["rect"]["h"]) * T // S
    want = 9 if r["rect"]["w"] > 30 else (3 if r["rect"]["w"] >= 11 else 2); cand = []
    for x in range(X0 + 16, X1 - 16):
        col = land[:, x]; bs = np.nonzero(np.diff(np.r_[col.astype(int), 0]) == -1)[0]; bs = bs[(bs > Y1 - 14) & (bs < Y1 + 14)]
        if len(bs) and cliff[bs[0] + 1:bs[0] + 1 + WH_ - 6, x - 7:x + 8].all() and not bridge[bs[0]:bs[0] + 50, x - 12:x + 12].any() and not any(c["x"] * T // S - 18 < x < (c["x"] + c["w"]) * T // S + 18 and abs(bs[0] - c["y"] * T // S) < 120 for c in corr): cand.append((x, int(bs[0]) + 1))
    if not cand: continue
    step = max(1, len(cand) // want); picks = cand[step // 2::step][:want]
    for (x, yt) in picks: FALLS.append([x * 2, yt * 2 - 6, 1 + (wr.rand() < .3)])
PUDS = [[int(x) * 2, int(y) * 2] for y, x in np.argwhere(pud)[wr.choice(max(1, int(pud.sum())), min(160, int(pud.sum())), replace=False)]] if pud.any() else []
# selo de runas: brilho (o jogo faz pulsar com a tempestade)
R_ = 214; sy0, sy1, sx0, sx1 = cy_ - R_, cy_ + R_, cx_ - R_, cx_ + R_
sm_ = SEAL_MASK[sy0:sy1, sx0:sx1]; gl = np.zeros((2 * R_, 2 * R_, 4), np.uint8); halo = np.clip(ndimage.gaussian_filter(sm_.astype(float), 3.2) * 2.4, 0, 1)
gl[..., :3] = [90, 214, 208]; gl[..., 3] = (halo * 120).astype(np.uint8); gl[sm_] = [196, 255, 246, 255]
Image.fromarray(gl, "RGBA").save(os.path.join(OUT, "rmb-seal.png"))
Z = 512; cols, rows = math.ceil(PW / Z), math.ceil(PH / Z)
os.makedirs(OUT, exist_ok=True)
for y in range(rows):
    for x in range(cols): base.crop((x * Z, y * Z, min(PW, (x + 1) * Z), min(PH, (y + 1) * Z))).convert("RGB").save(os.path.join(OUT, f"rmb-{x}-{y}.png"))
for k, im in FT.items(): im.save(os.path.join(OUT, k + ".png"))
json.dump({"chunk": Z, "cols": cols, "rows": rows, "front": FRONT, "falls": FALLS, "puddles": PUDS, "seal": [cx_ * 2, cy_ * 2, R_ * 2], "pool": [cx_ * 2, cy_ * 2, 240], "ver": 2}, open(os.path.join(OUT, "rmb-meta.json"), "w"), separators=(",", ":"))
os.makedirs("/tmp/qa", exist_ok=True)
pv = base.copy()
for x, y, t_, sc, *_ in sorted(FRONT, key=lambda f: f[1]): im = FT[t_]; pv.alpha_composite(im, (int(x - im.width / 2), int(y - im.height)))
pv.convert("RGB").resize((PW // 3, PH // 3), Image.LANCZOS).save("/tmp/qa/mare_mapa.png"); pv.convert("RGB").crop((2900, 400, 4700, 1700)).resize((900, 650)).save("/tmp/qa/mare_arena.png")
print("ok", len(FRONT), "pilares,", placed, "rochas;", cols, "x", rows, "pedaços")
