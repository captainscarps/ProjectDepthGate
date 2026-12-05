#!/usr/bin/env python3
"""Ruínas Antigas no estilo bosque morto com ruínas (p216.232) — monta o chão "assado" da fase ruins (prefixo rub).
Toda área andável vira calçamento de pedra escura irregular (trilhas de terra na parte da floresta), com folhas vermelhas
secas; toda área de parede vira chão de floresta morta com névoa, árvores retorcidas (algumas com lanterna e crânio),
muros de pedra em ruína encostados no alto das salas, samambaias vermelhas, arcos com escadas e velas, carroça quebrada,
o portão de ferro com bandeiras na entrada e um riacho verde-azulado com pontes onde cruza o caminho.
Blocos de parede soltos dentro das salas (obstáculos que já existiam) viram pilares, troncos ou entulho no mesmo lugar.
Peças do PixelLab em scripts/art-src/ruinas (scripts/gerar_ruinas.py) e pilares de scripts/art-src/ilhas.
Saída: assets/pixel-art/newmaps/rub-<x>-<y>.png (pedaços de 512 px) + rub-meta.json + rub-p<n>.png (objetos da frente).
Geometria: scripts/art-src/ruinas/ruinas_geo.json (paredes, salas e corredores tirados do jogo).  Uso: python3 scripts/build_ruinas.py"""
import os, json, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
from scipy.spatial import cKDTree

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/ruinas"); IL = os.path.join(ROOT, "scripts/art-src/ilhas"); OUT = os.path.join(ROOT, "assets/pixel-art/newmaps")
T = 32; rnd = random.Random(9)
G = json.load(open(os.path.join(SRC, "ruinas_geo.json")))
W, H = G["world"]["cols"], G["world"]["rows"]; PW, PH = W * T, H * T
wall = np.array([[c == "#" for c in row] for row in G["grid"]])
ROOMS = {r["id"]: r["rect"] for r in G["rooms"]}
FOREST_ROW = 49   # da linha 49 para baixo é a parte da floresta

def noise(h, w, s, seed):
    r = np.random.RandomState(seed); a = r.rand(h // s + 2, w // s + 2)
    return np.array(Image.fromarray((a * 255).astype(np.uint8)).resize(((w // s + 2) * s, (h // s + 2) * s), Image.BICUBIC))[:h, :w] / 255.0
def fbm(h, w, seed): return noise(h, w, 64, seed) * .5 + noise(h, w, 24, seed + 1) * .3 + noise(h, w, 8, seed + 2) * .2

S = 2; w2, h2 = PW // S, PH // S; yy, xx = np.mgrid[0:h2, 0:w2]
wall2 = np.array(Image.fromarray((wall * 255).astype(np.uint8)).resize((w2, h2), Image.NEAREST)) > 0
# obstáculos soltos (componentes pequenos de parede cercados de chão) — continuam sólidos, só muda o desenho
lab, n = ndimage.label(wall); sizes = ndimage.sum(wall, lab, range(1, n + 1))
small = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s <= 10])
walk = ~wall | small            # para o desenho do chão, o obstáculo solto fica sobre o calçamento
walk2 = np.array(Image.fromarray((walk * 255).astype(np.uint8)).resize((w2, h2), Image.NEAREST)) > 0
# borda orgânica: o chão andável "derrama" 2–6 px (meia resolução) para fora, com ruído
d_out = ndimage.distance_transform_edt(~walk2); wob = fbm(h2, w2, 5)
floor = walk2 | (ndimage.gaussian_filter(walk2.astype(float), 3.5) > .32) & (d_out < 2 + wob * 6)
dist_in = ndimage.distance_transform_edt(floor)

# ── chão da floresta morta (área de parede) ─────────────────────────────────────────────────────────────────────────────
n1 = fbm(h2, w2, 11); n2 = noise(h2, w2, 3, 12)
g = np.array([44, 36, 34]) + ((n1 - .5) * 30)[..., None] + ((n2 - .5) * 14)[..., None]
g = np.where((n1 > .62)[..., None], g * .85 + np.array([70, 40, 30]) * .15, g)
img = g.copy()
# folhas secas espalhadas (vermelho/laranja) e raízes escuras
lv = (noise(h2, w2, 1, 21) > .955); lc = np.random.RandomState(22).randint(3, size=(h2, w2))
img[lv & (lc == 0)] = [140, 46, 34]; img[lv & (lc == 1)] = [168, 74, 40]; img[lv & (lc == 2)] = [104, 34, 30]

# ── riacho verde-azulado (área de parede, cruzando corredores com pontes) ──────────────────────────────────────────────
stream = np.zeros((h2, w2), bool)
def curve(pts, wdt):
    m = Image.new("L", (w2, h2)); d = ImageDraw.Draw(m)
    for a, b in zip(pts, pts[1:]): d.line([a, b], fill=255, width=wdt)
    for p in pts: d.ellipse([p[0] - wdt / 2, p[1] - wdt / 2, p[0] + wdt / 2, p[1] + wdt / 2], fill=255)
    return np.array(m) > 0
def P(c, r): return (c * T / S, r * T / S)
# um riacho desce pela esquerda, atravessa entre a parte de pedra e a floresta e sai pela direita
stream |= curve([P(1, 18), P(3, 24), P(2, 32), P(3, 40), P(9, 45), P(18, 46), P(26, 48.6), P(36, 49.2), P(46, 47), P(53, 44), P(59, 41)], 22)
stream |= curve([P(46, 47), P(50, 50), P(57, 52), P(59, 55)], 16)
stream &= ndimage.distance_transform_edt(~walk2) > 0   # fora do andável…
bridge = curve([P(26, 48.6), P(36, 49.2)], 22) & walk2   # …menos onde cruza o corredor: ponte
lake = np.zeros((h2, w2), bool)
q = ROOMS["rf-lago"]; lx, ly = P(q["x"] + q["w"] * .62, q["y"] + q["h"] * .45)
# o "Lago Sombrio" ganha a água nas manchas de parede soltas dentro da sala (já eram o lago)
inlake = np.zeros_like(small); inlake[q["y"]:q["y"] + q["h"], q["x"]:q["x"] + q["w"]] = small[q["y"]:q["y"] + q["h"], q["x"]:q["x"] + q["w"]]
lake = np.array(Image.fromarray((inlake * 255).astype(np.uint8)).resize((w2, h2), Image.NEAREST)) > 0
lake = ndimage.binary_dilation(lake, iterations=3)
water = (stream | lake) & ~floor | (lake & ~walk2)
wd = ndimage.distance_transform_edt(water)
wc = np.array([26, 92, 96]) + ((noise(h2, w2, 6, 31) - .5) * 24)[..., None]
wc = np.where((wd < 3)[..., None], np.array([40, 120, 118]), wc)
img[water] = wc[water]
gl = water & (noise(h2, w2, 2, 32) > .9); img[gl] = img[gl] * .5 + np.array([120, 230, 210]) * .5
bank = ndimage.binary_dilation(water, iterations=2) & ~water & ~floor; img[bank] = [34, 30, 28]

# ── calçamento (pedras irregulares) na parte de pedra; trilha de terra com pedras soltas na floresta ─────────────────
rr = np.random.RandomState(5); pts = np.c_[rr.rand(7000) * w2, rr.rand(7000) * h2]
_, lbl = cKDTree(pts).query(np.c_[xx.ravel(), yy.ravel()]); lbl = lbl.reshape(h2, w2)
base = np.array([74, 66, 62]) + rr.randint(-14, 14, (len(pts), 1)) + np.c_[rr.randint(-6, 6, len(pts)), np.zeros(len(pts)), rr.randint(-6, 4, len(pts))]
cob = base[lbl].astype(float)
mort = np.zeros((h2, w2), bool); mort[1:, :] |= lbl[1:, :] != lbl[:-1, :]; mort[:, 1:] |= lbl[:, 1:] != lbl[:, :-1]
up = np.zeros((h2, w2), bool); up[1:, :] = lbl[1:, :] != lbl[:-1, :]; cob[np.roll(up, 1, 0) & ~mort] += 16
cob[mort] = [40, 34, 32]
cob *= (.82 + .18 * fbm(h2, w2, 41))[..., None]   # manchas de sujeira
dirt = np.array([76, 60, 48]) + ((fbm(h2, w2, 43) - .5) * 26)[..., None] + ((noise(h2, w2, 2, 44) - .5) * 12)[..., None]
forest = yy >= FOREST_ROW * T / S
fl = np.where(forest[..., None], dirt, cob)
# nas trilhas da floresta, algumas pedras do calçamento antigo aparecendo
fl = np.where((forest & (noise(h2, w2, 9, 45) > .62))[..., None], cob * .9, fl)
edge = floor & (dist_in < 3); fl[edge] *= .7
fl[lv & (lc == 0)] = [128, 44, 32]; fl[lv & (lc == 1) & (noise(h2, w2, 1, 46) > .5)] = [150, 70, 38]
img[floor] = fl[floor]
# ponte de tábuas sobre o riacho
bx = np.nonzero(bridge.any(0))[0]
if len(bx):
    for x in range(bx.min(), bx.max() + 1):
        col = bridge[:, x]
        if not col.any(): continue
        k = x - bx.min(); c = np.array([104, 72, 44]) * (.55 if k % 6 == 5 else 1)
        img[col, x] = c
    by0, by1 = np.nonzero(bridge.any(1))[0][[0, -1]]
    img[by0, bx.min():bx.max()][bridge[by0, bx.min():bx.max()]] = [52, 34, 22]
    img[by1, bx.min():bx.max()][bridge[by1, bx.min():bx.max()]] = [52, 34, 22]
# sombra das paredes sobre o chão (embaixo de muro/árvore a borda de cima escurece)
sh = floor & ~ndimage.binary_dilation(~floor, structure=np.ones((7, 1)), origin=(-3, 0)) ^ floor
img[sh & floor] *= .72

out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((PW, PH), Image.NEAREST).convert("RGBA")

# ── objetos ──────────────────────────────────────────────────────────────────────────────────────────────────────────
def crop(im):
    a = np.array(im)[:, :, 3] > 0; ys, xs = np.nonzero(a); return im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
def load(p, h=None, w=None):
    im = crop(Image.open(p).convert("RGBA"))
    if h: im = im.resize((max(1, round(im.width * h / im.height)), h), Image.NEAREST)
    if w: im = im.resize((w, max(1, round(im.height * w / im.width))), Image.NEAREST)
    return im
FRONT, FT = [], {}
def ftex(name, im): FT.setdefault(name, im); return name
wallpx = np.array(Image.fromarray((wall * 255).astype(np.uint8)).resize((PW, PH), Image.NEAREST)) > 0
walkpx = ~wallpx
waterpx = np.array(Image.fromarray((water * 255).astype(np.uint8)).resize((PW, PH), Image.NEAREST)) > 0
taken = np.zeros((PH, PW), bool)
def free_at(x, y, w, h, need_wall=True, pad=4):
    x0, y0, x1, y1 = int(x - w / 2) - pad, int(y - h * .35) - pad, int(x + w / 2) + pad, int(y) + pad
    if x0 < 0 or y0 < 0 or x1 >= PW or y1 >= PH: return False
    return (wallpx[y0:y1, x0:x1].all() if need_wall else True) and not taken[y0:y1, x0:x1].any() and not waterpx[y0:y1, x0:x1].any()
def mark(x, y, w, h): taken[max(0, int(y - h * .35)):int(y) + 2, max(0, int(x - w / 2)):int(x + w / 2)] = True

TREE = [load(os.path.join(SRC, "arvore", f"opcoes-{i}.png"), h=hh) for i, hh in ((0, 150), (1, 160), (2, 140), (3, 150), (0, 120), (2, 112))]
TLAN = [load(os.path.join(SRC, "arvore-lanterna", f"opcoes-{i}.png"), h=150) for i in range(4)]
MURO = [load(os.path.join(SRC, "muro", f"opcoes-{i}.png"), h=hh) for i, hh in ((0, 74), (1, 80), (2, 70), (3, 82))]
FERN = [load(os.path.join(SRC, "plantas", f"opcoes-{i}.png"), h=hh) for i, hh in ((0, 40), (1, 44), (2, 38), (3, 42))]
ARCO = [load(os.path.join(SRC, "arco", f"opcoes-{i}.png"), h=hh) for i, hh in ((1, 128), (3, 124), (0, 120))]
PIL_ = [load(os.path.join(IL, "pilares", f"opcoes-{i}.png"), h=hh) for i, hh in ((0, 72), (2, 70), (3, 74))]
for i, im in enumerate(PIL_):   # pilares das ilhas: escurecidos para a pedra das ruínas
    a = np.array(im).astype(float); g_ = a[..., :3].mean(-1, keepdims=True); a[..., :3] = (a[..., :3] * .35 + g_ * .65) * [.66, .62, .62]; PIL_[i] = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
GATE = load(os.path.join(SRC, "portao", "opcoes-3.png"), h=150)
CART = load(os.path.join(SRC, "carroca", "opcoes-1.png"), h=78)

# 1) muros encostados no alto de cada trecho andável (onde a parede de cima encontra o chão), fora das bocas de corredor
corr = G["corr"]
def boca(x, y, m=70):
    return any(c["x"] * T - m < x < (c["x"] + c["w"]) * T + m and c["y"] * T - m < y < (c["y"] + c["h"]) * T + m for c in corr)
for rid, q in ROOMS.items():
    X0, X1, Y0 = q["x"] * T, (q["x"] + q["w"]) * T, q["y"] * T
    x = X0 + 30
    while x < X1 - 30:
        im = MURO[rnd.randrange(4)]
        if not boca(x, Y0) and wallpx[Y0 - 40:Y0 - 2, int(x - im.width * .35):int(x + im.width * .35)].all() and not taken[Y0 - 40:Y0, int(x - im.width / 2):int(x + im.width / 2)].any():
            FRONT.append([int(x), int(Y0 - 2), ftex(f"rub-m{MURO.index(im)}", im), 1]); mark(x, Y0 - 2, im.width, 60)
        x += im.width * .8 + rnd.randrange(10, 40)
# 2) arcos com escada e velas: no alto da Arena, do Salão dos Antigos e do Templo Perdido
for rid, fx, k in (("arena-colosso", .5, 0), ("salao-antigos", .5, 1), ("templo", .35, 2), ("patio", .7, 1)):
    q = ROOMS[rid]; x, y = (q["x"] + q["w"] * fx) * T, q["y"] * T + 6
    FRONT.append([int(x), int(y), ftex(f"rub-a{k}", ARCO[k]), 1]); mark(x, y, ARCO[k].width, 80)
# 3) portão de ferro com bandeiras embaixo da Trilha Amaldiçoada (por onde o herói chega)
q = ROOMS["rf-trilha"]; gx, gy = (q["x"] + q["w"] / 2) * T, (q["y"] + q["h"]) * T + 76
FRONT.append([int(gx), int(gy), ftex("rub-g", GATE), 1]); mark(gx, gy, GATE.width, 120)
# 4) carroça quebrada num canto do Pátio Arruinado (sólida)
q = ROOMS["patio"]; cx_, cy_ = (q["x"] + 2.2) * T, (q["y"] + q["h"] - 1.2) * T
FRONT.append([int(cx_), int(cy_), ftex("rub-c", CART), 1, 70])
# 5) obstáculos soltos: pilar (parte de pedra) ou árvore pequena (floresta), no lugar do bloco
for comp in range(1, n + 1):
    if sizes[comp - 1] > 10: continue
    ys, xs = np.nonzero(lab == comp); x, y = (xs.mean() + .5) * T, (ys.max() + 1) * T - 2
    if waterpx[int(y) - 8, int(x)]: continue
    if ys.min() >= FOREST_ROW:
        im = TREE[4 + rnd.randrange(2)]; nm = f"rub-t{4 + TREE.index(im) % 2}"
    else:
        k = rnd.randrange(3); im = PIL_[k]; nm = f"rub-pl{k}"
    FRONT.append([int(x), int(y), ftex(nm, im), 1]); mark(x, y, im.width, 30)
# 6) árvores mortas na área de parede, mais densas perto do chão andável; algumas com lanterna
dwall = ndimage.distance_transform_edt(wallpx[::8, ::8]) * 8
placed = 0
for k in range(60000):
    if placed >= 230: break
    x, y = rnd.randrange(20, PW - 20), rnd.randrange(60, PH - 4)
    dd = dwall[min(y // 8, dwall.shape[0] - 1), min(x // 8, dwall.shape[1] - 1)]
    if dd < 22 or (dd > 260 and rnd.random() < .7): continue
    lan = dd < 70 and rnd.random() < .14
    im = TLAN[rnd.randrange(4)] if lan else TREE[rnd.randrange(4)]
    if dd < 70 and boca(x, y, 110): continue
    # árvore embaixo de uma sala (copa sobre o chão) só se estiver bem afastada
    below_floor = walkpx[max(0, y - 150):y - 20, x].any()
    if below_floor and dd < 90: continue
    if not free_at(x, y, im.width * .45, 40): continue
    nm = f"rub-l{TLAN.index(im)}" if lan else f"rub-t{TREE.index(im)}"
    FRONT.append([int(x), int(y), ftex(nm, im), 1]); mark(x, y, im.width * .55, 50); placed += 1
# 7) samambaias vermelhas (baixas) na beira do chão e na parede
fp = 0
for k in range(40000):
    if fp >= 170: break
    x, y = rnd.randrange(10, PW - 10), rnd.randrange(30, PH - 4)
    dd = dwall[min(y // 8, dwall.shape[0] - 1), min(x // 8, dwall.shape[1] - 1)]
    if dd < 4 or dd > 120 or boca(x, y, 50): continue
    im = FERN[rnd.randrange(4)]
    if not free_at(x, y, im.width * .8, 20): continue
    out.alpha_composite(im, (int(x - im.width / 2), int(y - im.height))); mark(x, y, im.width * .6, 14); fp += 1

# sombras no chão dos objetos altos
shd = Image.new("RGBA", (PW, PH)); sd = ImageDraw.Draw(shd)
for x, y, t_, s, *_ in FRONT:
    w = FT[t_].width * .5; sd.ellipse([x - w / 2, y - 8, x + w / 2, y + 5], fill=(0, 0, 0, 80))
out.alpha_composite(shd.filter(ImageFilter.GaussianBlur(2)))
# névoa baixa sobre a área de parede (fica no chão assado; a névoa que se mexe é do jogo)
fog = (fbm(PH // 8, PW // 8, 71) > .55) & ~(np.array(Image.fromarray((floor * 255).astype(np.uint8)).resize((PW // 8, PH // 8))) > 0)
fogi = Image.fromarray((fog * 60).astype(np.uint8)).resize((PW, PH), Image.BILINEAR).filter(ImageFilter.GaussianBlur(10))
fl_ = Image.new("RGBA", (PW, PH), (70, 110, 110, 0)); fl_.putalpha(fogi); out.alpha_composite(fl_)

# texturas da frente com nomes finais rub-p<n>
names = sorted(FT); ren = {k: f"rub-p{i}" for i, k in enumerate(names)}
FRONT = [[x, y, ren[t]] + rest for x, y, t, *rest in FRONT]
os.makedirs(OUT, exist_ok=True); Z = 512; cols, rows = math.ceil(PW / Z), math.ceil(PH / Z)
for y in range(rows):
    for x in range(cols):
        out.crop((x * Z, y * Z, min(PW, (x + 1) * Z), min(PH, (y + 1) * Z))).convert("RGB").save(os.path.join(OUT, f"rub-{x}-{y}.png"), optimize=True)
for k in names: FT[k].save(os.path.join(OUT, ren[k] + ".png"), optimize=True)
json.dump({"chunk": Z, "cols": cols, "rows": rows, "front": FRONT}, open(os.path.join(OUT, "rub-meta.json"), "w"), separators=(",", ":"))
pv = out.copy()
for x, y, t_, *_ in sorted(FRONT, key=lambda f: f[1]):
    im = FT[names[int(t_[5:])]]; pv.alpha_composite(im, (int(x - im.width / 2), int(y - im.height)))
pv.convert("RGB").resize((PW // 2, PH // 2), Image.LANCZOS).save("/tmp/qa/ruinas_mapa.png")
print("ok", cols, "x", rows, "pedaços;", len(FRONT), "objetos;", placed, "árvores;", fp, "samambaias;", len(names), "texturas")
