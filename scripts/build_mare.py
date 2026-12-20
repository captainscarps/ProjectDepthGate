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
# arena: piso de lajes escuras + poça central (de onde sai o Cthulhu)
cx_, cy_ = AR["cx"] * T // S, AR["cy"] * T // S
ar = [r for r in G["rooms"] if r["id"] == "mare-05"][0]["rect"]
ax0, ay0, ax1, ay1 = ar["x"] * T // S, ar["y"] * T // S, (ar["x"] + ar["w"]) * T // S, (ar["y"] + ar["h"]) * T // S
inar = land & (xx >= ax0 - 6) & (xx < ax1 + 6) & (yy >= ay0 - 6) & (yy < ay1 + 6)
rr = np.random.RandomState(5); pts = np.c_[rr.rand(9000) * w2, rr.rand(9000) * h2]
_, lbl = cKDTree(pts).query(np.c_[xx.ravel(), yy.ravel()]); lbl = lbl.reshape(h2, w2)
cols_ = np.array([62, 70, 82]) + rr.randint(-14, 14, (len(pts), 1)) + np.c_[rr.randint(-4, 4, len(pts)), np.zeros(len(pts)), rr.randint(-4, 8, len(pts))]
cob = cols_[lbl].astype(float)
mort = np.zeros((h2, w2), bool); mort[1:, :] |= lbl[1:, :] != lbl[:-1, :]; mort[:, 1:] |= lbl[:, 1:] != lbl[:, :-1]; cob[mort] = [26, 30, 38]
patch = (fbm(h2, w2, 91) > .52) | ((xx - cx_) ** 2 + ((yy - cy_) * 1.0) ** 2 < 230 ** 2) & (fbm(h2, w2, 92) > .35)
arf = inar & patch & ndimage.binary_erosion(land, iterations=5)
img[arf] = cob[arf]
pool_d = np.hypot((xx - cx_) * 1.0, (yy - cy_) * 1.15); pool = pool_d < 120
pt = np.clip(pool_d / 120, 0, 1)[..., None]; pw_ = np.array([6, 14, 30]) * (1 - pt) + np.array([18, 46, 70]) * pt
pool_w = pool_d + (fbm(h2, w2, 95) - .5) * 14
rings = (np.sin(pool_w / 7.0) > .9) & pool & (pool_d > 16); pw_[rings] = pw_[rings] * .78 + np.array([110, 150, 180]) * .22
img[pool] = pw_[pool]; rim = (pool_d >= 120) & (pool_d < 126); img[rim] = [20, 26, 34]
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
base = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((PW, PH), Image.NEAREST).convert("RGBA")
dr = ImageDraw.Draw(base)
for (x0, y0, x1, y1, o) in BR:   # muretas de pedra molhada nas duas bordas
    X0, Y0, X1, Y1 = x0 * S, y0 * S, x1 * S, y1 * S
    if o == "h":
        for yb in (Y0 + 2, Y1 - 5): dr.line([(X0, yb), (X1, yb)], fill=(96, 112, 126), width=3)
    else:
        for xb in (X0 + 2, X1 - 5): dr.line([(xb, Y0), (xb, Y1)], fill=(96, 112, 126), width=3)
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
    base.alpha_composite(im, (int(x - im.width / 2), int(y - im.height))); taken[max(0, int(y - im.height)):int(y), max(0, int(x - im.width / 2)):int(x + im.width / 2)] = True
ROCK = [load(os.path.join(SRC, "rochas", f"opcoes-{i}.png"), h=hh) for i, hh in ((0, 78), (1, 70), (2, 84), (3, 56), (0, 54), (2, 60))]
placed = 0
for k in range(9000):
    if placed >= 120: break
    im = ROCK[rnd.randrange(len(ROCK))]; x, y = rnd.randrange(40, PW - 40), rnd.randrange(60, PH - 20)
    if fits(x, y, im.width, im.height, 22): put(im, x, y); placed += 1
FRONT = []; FT = {}
PIL = [load(os.path.join(SRC, "pilares", f"opcoes-{i}.png"), h=hh) for i, hh in ((0, 130), (1, 124), (2, 118), (3, 126))]
ARC = [load(os.path.join(SRC, "arco", f"opcoes-{i}.png"), h=hh) for i, hh in ((0, 150), (1, 160), (2, 150), (3, 150))]
def tex(name, im): FT[name] = im; return name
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
Z = 512; cols, rows = math.ceil(PW / Z), math.ceil(PH / Z)
os.makedirs(OUT, exist_ok=True)
for y in range(rows):
    for x in range(cols): base.crop((x * Z, y * Z, min(PW, (x + 1) * Z), min(PH, (y + 1) * Z))).convert("RGB").save(os.path.join(OUT, f"rmb-{x}-{y}.png"))
for k, im in FT.items(): im.save(os.path.join(OUT, k + ".png"))
json.dump({"chunk": Z, "cols": cols, "rows": rows, "front": FRONT}, open(os.path.join(OUT, "rmb-meta.json"), "w"), separators=(",", ":"))
os.makedirs("/tmp/qa", exist_ok=True)
pv = base.copy()
for x, y, t_, sc, *_ in sorted(FRONT, key=lambda f: f[1]): im = FT[t_]; pv.alpha_composite(im, (int(x - im.width / 2), int(y - im.height)))
pv.convert("RGB").resize((PW // 3, PH // 3), Image.LANCZOS).save("/tmp/qa/mare_mapa.png"); pv.convert("RGB").crop((2900, 400, 4700, 1700)).resize((900, 650)).save("/tmp/qa/mare_arena.png")
print("ok", len(FRONT), "pilares,", placed, "rochas;", cols, "x", rows, "pedaços")
