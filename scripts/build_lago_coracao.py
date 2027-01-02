#!/usr/bin/env python3
"""Lago atrás do Coração da Floresta (p216.384). Pinta a área nova no mapa assado da floresta, só com peças do jogo:
  · chão fr-grass*, trilha recortada da trilha original, árvores frt-*; água com o padrão de fr-water e as cores medidas no lago do Despertar;
    pedras, juncos e vitórias-régias no mesmo desenho daquele lago; píer rp-pier; cabana, lenha e toco do Refúgio (hub/village/props.png), ampliados 2x com
    Scale2x para a mesma densidade de pixels da floresta.
A floresta cresce para a direita (colunas 92→138): nada do que já existia muda de lugar. A ligação é a trilha atrás da estátua da Guardiã.
Originais em scripts/art-src/lago-coracao/orig. Saída: forest-open/frb-2-0, frb-5-*, frb-6..8-0..2, frb-meta.json, lago-*.png e
scripts/source/lago-coracao.json (paredes, árvores de corte, posições), usado por scripts/source/lago-coracao.js.   Uso: python3 scripts/build_lago_coracao.py"""
import json, os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PA = os.path.join(ROOT, "assets/pixel-art"); FO = os.path.join(PA, "forest-open")
ORI = os.path.join(ROOT, "scripts/art-src/lago-coracao/orig"); T = 32
R = np.random.RandomState(2316)
CHAO = "--chao" in __import__("sys").argv   # p216.458: o chão pintado (frb-*) é do scripts/refloresta.py, que roda por cima; sem --chao este script não mexe nele
op = lambda p: Image.open(p).convert("RGBA"); fr = lambda n: op(os.path.join(FO, n + ".png"))
C0, COLS, ROWS = 92, 138, 48                       # a pintura cobre as colunas 92–143, linhas 0–47
X0 = C0 * T; W, H = (144 - C0) * T, ROWS * T
RX, RY, RW, RH = 100, 4, 32, 22                    # sala "lago" (em ladrilhos do mundo)
ox, oy = RX * T - X0, RY * T                       # canto da sala na pintura
def noise(h, w, s, seed):
    n = nd.gaussian_filter(np.random.RandomState(seed).randn(h, w), s, mode="wrap"); return n / n.std()
YY, XX = np.mgrid[0:H, 0:W]; LX, LY = XX - ox, YY - oy
# ───────── clareira (orgânica) e lago ─────────
walk = np.zeros((ROWS, W // T), bool)
for r in range(RH):
    for c in range(RW):
        u, v = (c + .5 - RW / 2) / (RW / 2), (r + .5 - RH / 2) / (RH / 2)
        walk[RY + r, RX - C0 + c] = (abs(u) ** 3.4 + abs(v) ** 3.4) < .98
walk[RY + RH - 1:RY + RH + 5, 115 - C0:118 - C0] = True          # trilha de entrada (sul)
walk[RY + 16:RY + 19, 1:RX - C0 + 4] = True                          # p216.398: trilha para a Fazenda do Ziel (oeste)
nz = noise(H, W, 26, 5) * .055 + noise(H, W, 9, 6) * .014
def ell(cx, cy, rx, ry): return 1 - np.sqrt(((LX - cx) / rx) ** 2 + ((LY - cy) / ry) ** 2)
f = np.maximum.reduce([ell(238, 262, 206, 186), ell(150, 330, 118, 118), ell(420, 120, 330, 78), ell(330, 180, 170, 120)])
sm = lambda a, b, k=.10: np.log(np.exp(a / k) + np.exp(b / k)) * k
f = sm(sm(ell(236, 268, 200, 180), ell(140, 350, 110, 100)), sm(ell(430, 118, 320, 72), ell(300, 170, 180, 110))) + nz
lake = f > .06
lab, n = nd.label(lake); lake = lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1; lake = nd.binary_fill_holes(lake)
D = nd.distance_transform_edt(lake); DO = nd.distance_transform_edt(~lake)
# ───────── chão ─────────
img = np.zeros((H, W, 3), float)
G = [np.array(fr(f"fr-grass{i}").convert("RGB")).astype(float) for i in range(4)]
for r in range(ROWS):
    for c in range(W // T): img[r * T:r * T + T, c * T:c * T + T] = G[R.choice(4, p=[.4, .25, .2, .15])]
img *= (1 + noise(H, W, 60, 8) * .02)[..., None]                    # manchas largas de luz
orig = Image.new("RGBA", (6 * 512, 512))                                 # trilha: textura do corredor original
F0 = {(i, j): op(os.path.join(ORI if (i in (5,) or (i, j) == (2, 0)) else FO, f"frb-{i}-{j}.png")) for i in range(6) for j in range(5)}
full = Image.new("RGBA", (3072, 2560)); [full.paste(v, (i * 512, j * 512)) for (i, j), v in F0.items()]
full = np.array(full.convert("RGB")).astype(float)
dirt = full[1240:1384, 1424:1488]; dirt = np.concatenate([dirt, dirt[:, ::-1]], 1); dirt = np.concatenate([dirt, dirt[::-1]], 0)
def tile(t, h, w): return np.tile(t, (h // t.shape[0] + 1, w // t.shape[1] + 1, 1))[:h, :w]
def seg(pts, wd, X, Y):
    d = np.full(X.shape, 1e9)
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        t = np.clip(((X - ax) * (bx - ax) + (Y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2 + 1e-9), 0, 1)
        d = np.minimum(d, np.hypot(X - ax - t * (bx - ax), Y - ay - t * (by - ay)))
    return wd - d
def curve(p, n=14):                                                  # Catmull-Rom
    p = [p[0]] + p + [p[-1]]; o = []
    for i in range(1, len(p) - 2):
        a, b, c, d = map(np.array, p[i - 1:i + 3])
        for t in np.linspace(0, 1, n, endpoint=False): o.append(tuple(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)))
    return o + [p[-2]]
CAB = (560, 440)                                                     # cabana: centro e base (na sala)
DOOR = (CAB[0] - 148 + 136, CAB[1])
PIER = (240, 492)                                                     # píer: centro e pé
ent = (16.5 * T, RH * T + 150)
P1 = curve([ent, (528, 700), (536, 610), (556, 540), (DOOR[0], 446)]); P2 = curve([(548, 556), (470, 566), (380, 548), (300, 540), (PIER[0], 500)])
P3 = curve([(552, 552), (640, 540), (720, 500), (790, 470)])
P4 = curve([(330, 542), (240, 548), (150, 552), (60, 546), (-60, 542), (-180, 546), (-330, 544)])
e = noise(H, W, 5, 11) * 2.6 + noise(H, W, 1.3, 12) * 1.2
path = np.maximum.reduce([seg(P1, 23, LX, LY), seg(P2, 16, LX, LY), seg(P3, 15, LX, LY), seg(P4, 19, LX, LY), ell(DOOR[0], 470, 62, 26) * 26, ell(PIER[0], 505, 74, 24) * 24]) + e > 0
path &= ~lake
DT = tile(dirt, H, W); rim = path & (nd.distance_transform_edt(path) < 2.2)
img[path] = DT[path]; img[rim] = img[rim] * .86
# ───────── água ─────────
sh = (DO > 0) & (DO <= 7); img[sh] = img[sh] * .45 + np.array([118, 122, 74]) * .55 * (.92 + .1 * R.rand(int(sh.sum()))[:, None])   # grama úmida
bank = (DO > 0) & (DO <= 2.3); img[bank] = [173, 191, 153]
ramp_d = [0, 8, 13, 20, 30, 42, 56, 80, 400]; ramp = np.array([[78, 142, 152], [75, 140, 148], [66, 131, 144], [56, 120, 142], [50, 111, 138], [43, 101, 128], [38, 90, 120], [35, 84, 114], [33, 80, 110]], float)
bay = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - .5
dd = D + tile(bay[..., None], H, W)[..., 0] * 5 + noise(H, W, 14, 21) * 2.2
wat = np.stack([np.interp(dd, ramp_d, ramp[:, k]) for k in range(3)], -1)
wt = np.array(fr("fr-water").convert("RGB").crop((0, 0, 32, 32))).astype(float); det = wt - np.median(wt.reshape(-1, 3), 0)
det[np.abs(det).sum(2) > 130] = 0                                    # riscos de brilho: postos à parte
wat += tile(det, H, W) * np.interp(D, [0, 20, 60], [1., .95, .85])[..., None]
img[lake] = wat[lake]
edge = lake & (D <= 1.5); img[edge] = [122, 176, 176]
def rect(x, y, w, h, c): img[int(y):int(y + h), int(x):int(x + w)] = c
ys, xs = np.nonzero(D > 9)
for k in R.choice(len(xs), 170, replace=False): rect(xs[k], ys[k], R.choice([4, 6, 8]), 1, [178, 206, 178])
wtile = set()
for r in range(ROWS):
    for c in range(W // T):
        if lake[r * T:r * T + T, c * T:c * T + T].mean() > .42: wtile.add((c, r))
# elementos da margem (mesmo desenho do lago do Despertar, com volume)
def ellipse(cx, cy, rx, ry): return ((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2 <= 1
def stone(cx, cy, r, hue):
    a, b = r * 1.3, r * .95; o = ellipse(cx, cy, a + 1, b + 1); i = ellipse(cx, cy, a, b); base = np.array([[168, 158, 146], [150, 144, 118], [126, 142, 112]][hue], float)
    sd = ellipse(cx + 1, cy + b * .8, a + 1.5, b * .6) & ~i; img[sd] = img[sd] * .72
    img[o] = [70, 54, 62]; img[i] = base; img[i & (YY > cy + b * .3)] = base * .8; img[i & ellipse(cx - a * .3, cy - b * .4, a * .45, b * .35)] = np.minimum(base * 1.16, 255)
def reed(cx, cy, n):
    for k in range(n):
        x = int(cx + (k - n / 2) * 3 + R.randint(-1, 2)); h = R.randint(11, 21); lean = R.choice([-1, 0, 1]); g = [[58, 100, 56], [66, 116, 62], [48, 88, 52]][R.randint(3)]
        for j in range(h): xx = x + (lean if j > h * .6 else 0); rect(xx, cy - j, 2, 1, g); img[int(cy - j), int(xx)] = np.array(g) * 1.16
        if R.rand() < .6: hx = x + lean; rect(hx - 1, cy - h - 5, 4, 6, [92, 64, 58]); rect(hx - 1, cy - h - 5, 2, 5, [116, 82, 70]); rect(hx, cy - h - 7, 1, 2, [150, 150, 96])
def lily(cx, cy, r, fl):
    a, b = r, r * .72; o = ellipse(cx, cy, a + 1, b + 1) & lake; i = ellipse(cx, cy, a, b) & lake; notch = (np.abs(YY - cy) < (XX - cx) * .32) & (XX > cx)
    s = ellipse(cx + 1, cy + 2, a + 1, b + 1) & lake; img[s] = img[s] * .8
    img[o & ~notch] = [50, 98, 58]; img[i & ~notch] = [80, 142, 92]; img[i & ~notch & (YY < cy - b * .2)] = [98, 160, 104]
    if fl: rect(cx - 3, cy - 4, 6, 4, [214, 204, 200]); rect(cx - 2, cy - 5, 4, 5, [236, 226, 222]); rect(cx - 1, cy - 3, 2, 2, [226, 196, 110])
for _ in range(4000):                                                 # vitórias-régias em grupos na parte rasa
    if _ == 0: lilies = []
    if len(lilies) >= 26: break
    if lilies and R.rand() < .7: a = lilies[R.randint(len(lilies))]; x, y = a[0] + R.randint(-34, 35), a[1] + R.randint(-24, 25)
    else: x, y = R.randint(ox, ox + 720), R.randint(oy, oy + 470)
    r = R.choice([5, 6, 7, 8]); 
    if 0 <= y < H and 12 < D[y, x] < 48 and abs(x - ox - PIER[0]) > 46 and all(np.hypot(x - q[0], (y - q[1]) * 1.3) > r + q[2] + 3 for q in lilies): lilies.append((x, y, r))
for k, (x, y, r) in enumerate(sorted(lilies, key=lambda q: q[1])): lily(x, y, r, r > 5 and k % 3 == 0)
by, bx = np.nonzero((DO > 2) & (DO < 4)); used = []; items = []
for k in R.permutation(len(bx)):                                      # volta toda: pedras e moitas de juncos espalhadas, com respiros
    x, y = bx[k], by[k]
    if abs(x - ox - PIER[0]) < 38 and y > oy + 380: continue
    if any(np.hypot(x - u, y - v) < 19 for u, v in used): continue
    if R.rand() < .22: used.append((x, y)); continue
    used.append((x, y)); items.append((y, x, R.rand()))
for y, x, q in sorted(items):
    if q < .42: reed(x, y + 1, R.randint(3, 6)); stone(x + R.randint(-5, 6), y + 1, R.uniform(2.6, 4), R.randint(3))
    else: stone(x, y, R.uniform(3, 6.2), R.randint(3)); q > .8 and stone(x + 9, y + 2, R.uniform(2, 3.2), R.randint(3))
# ───────── peças com altura: cabana, lenha, toco, caixas (Refúgio), 2x ─────────
def scale2x(im):
    a = np.array(im); a[a[..., 3] < 250] = 0; a[(a[..., :3] == [116, 96, 77]).all(-1)] = 0;    # sem a sombra chapada que já vinha no contorno
    p = np.pad(a, ((1, 1), (1, 1), (0, 0))); B, Dn, L_, Rr = p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]
    eq = lambda u, v: (u == v).all(-1)[..., None]; o = np.zeros((a.shape[0] * 2, a.shape[1] * 2, 4), a.dtype); ne1 = ~eq(B, Dn) & ~eq(L_, Rr)
    o[0::2, 0::2] = np.where(ne1 & eq(L_, B), L_, a); o[0::2, 1::2] = np.where(ne1 & eq(B, Rr), Rr, a); o[1::2, 0::2] = np.where(ne1 & eq(L_, Dn), L_, a); o[1::2, 1::2] = np.where(ne1 & eq(Dn, Rr), Rr, a); return o
def grade(a):                                                           # paleta da floresta: um pouco menos saturada e mais fria
    c = a[..., :3].astype(float); l = c.mean(-1, keepdims=True); c = (l + (c - l) * .86) * np.array([.86, .9, .88]); a = a.copy(); a[..., :3] = np.clip(c, 0, 255); return a
PR = json.load(open(os.path.join(PA, "hub/village/props.json")))["frames"]; PI = op(os.path.join(PA, "hub/village/props.png")); size = {}
for n, k in (("cabana", "cabin"), ("lenha", "logs"), ("caixa", "crate"), ("saco", "sack")):
    q = PR[k]["frame"]; im = Image.fromarray(grade(scale2x(PI.crop((q["x"], q["y"], q["x"] + q["w"], q["y"] + q["h"]))))); im.save(os.path.join(FO, f"lago-{n}.png"), optimize=True); size[n] = im.size
# ───────── sombras: a silhueta de cada peça projetada no chão (luz de cima, à esquerda) ─────────
def cast(a, kx, ky, col):
    """máscara da sombra e canto dela em relação ao canto da peça. col=True: cada coluna parte do seu próprio pé (casas, caixas);
    col=False: tudo parte do pé da peça (árvores: tronco e copa deitados no chão)"""
    m = a[..., 3] > 127; h, w = m.shape; base = np.nonzero(m.any(1))[0].max(); W2, H2 = int(w + h * kx) + 3, int(h + h * ky) + 3; o = np.zeros((H2, W2), bool)
    for x in range(w):
        yy = np.nonzero(m[:, x])[0]
        if not len(yy): continue
        b = yy.max() if col else base
        for up in (0, .5): u = b - yy + up; o[np.round(b + u * ky).astype(int), np.round(x + u * kx).astype(int)] = True
    return nd.binary_closing(np.pad(o, 3), iterations=2)[3:-3, 3:-3]
PROPS = [("lenha", 735, 448), ("caixa", 432, 462), ("saco", 446, 474)]; SM = np.zeros((H, W), bool)
for n, x, y, kx, ky in [("cabana", *CAB, .15, .11)] + [(n, x, y, .34, .2) for n, x, y in PROPS]:
    a = np.array(fr("lago-" + n)); k = cast(a, kx, ky, True); x0, y0 = int(ox + x - a.shape[1] / 2), oy + y - a.shape[0]; SM[y0:y0 + k.shape[0], x0:x0 + k.shape[1]] |= k
SM &= ~lake; img[SM] = img[SM] * .64
# ───────── luz da mata e árvores ─────────
wm = np.ones((H, W), bool)
for r in range(ROWS):
    for c in range(W // T): wm[r * T:r * T + T, c * T:c * T + T] = not walk[r, c]
inn = nd.distance_transform_edt(wm)
amb = np.clip(1 - nd.gaussian_filter(wm.astype(float), 34) * .62, .3, 1); amb[lake] = np.maximum(amb[lake], .86); img *= amb[..., None]
TR = {f"frt-{i}-{v}": np.array(fr(f"frt-{i}-{v}")) for i in range(6) for v in (0, 422, 835)}; names = list(TR)
TS = {k: cast(a, .42, .24, False) for k, a in TR.items()}
def shadow(k, x, y, f=.6):                                            # sombra da árvore k com o pé em (x, y)
    a, m = TR[k], TS[k]; x0, y0 = int(round(x - a.shape[1] / 2)), int(round(y - a.shape[0])); sx, sy = max(0, -x0), max(0, -y0); ex, ey = min(m.shape[1], W - x0), min(m.shape[0], H - y0)
    if ex > sx and ey > sy: d = img[y0 + sy:y0 + ey, x0 + sx:x0 + ex]; q = m[sy:ey, sx:ex] & ~done[y0 + sy:y0 + ey, x0 + sx:x0 + ex]; d[q] = d[q] * f; done[y0 + sy:y0 + ey, x0 + sx:x0 + ex] |= q
done = SM.copy()                                                      # sombra sobre sombra não escurece duas vezes
def stamp(a, x, y, dark=1.):                                        # x = centro, y = pé
    h, w = a.shape[:2]; x0, y0 = int(round(x - w / 2)), int(round(y - h)); sx, sy = max(0, -x0), max(0, -y0); ex, ey = min(w, W - x0), min(h, H - y0)
    if ex <= sx or ey <= sy: return
    p = a[sy:ey, sx:ex]; m = p[..., 3] > 127; d = img[y0 + sy:y0 + ey, x0 + sx:x0 + ex]; d[m] = p[..., :3][m] * dark
trees = []
for gy in range(-10, H + 90, 21):
    for gx in range(-20, W + 30, 30):
        x, y = gx + R.randint(-10, 11) + (gy // 21 % 2) * 15, gy + R.randint(-7, 8); cx, cy = min(W - 1, max(0, x)), min(H - 1, max(0, y))
        if not wm[cy, cx] or inn[cy, cx] < 5: continue
        near = (ox + 400 < x < ox + 660) and y > oy + RH * T - 6 and inn[cy, cx] < 14
        if near or (x < ox + 40 and oy + 19 * T - 6 < y < oy + 19 * T + 34 and inn[cy, cx] < 14): continue        # copas não tapam a trilha do oeste
        trees.append((y, x, inn[cy, cx]))
front = []
for y, x, q in sorted(trees):
    k = names[R.randint(len(names))]
    if q < 26: k = [n for n in names if "-0" == n[-2:] or R.rand() < .5][0:] and names[R.choice([0, 3, 6, 9, 12, 15, 0, 3, 15, 1, 5, 8])]
    dark = float(np.interp(q, [30, 70, 150], [1, .72, .5]))
    if q < 40: shadow(k, x, y)
    stamp(TR[k], x, y, dark)
    if q < 60 and dark == 1.: front.append([int(X0 + x), int(y), k, x - TR[k].shape[1] / 2, y - TR[k].shape[0]])
def covers(x, y, k):                                                  # a copa entra na clareira? (vira peça da frente, por cima do herói)
    h, w = TR[k].shape[:2]; r0, r1 = max(0, int(y - h) // T), min(ROWS - 1, int(y - 14) // T); c0, c1 = max(0, int(x - w / 2) // T), min(W // T - 1, int(x + w / 2) // T)
    return walk[r0:r1 + 1, c0:c1 + 1].any()
front = [q[:3] + [1] for q in front if covers(q[0] - X0, q[1], q[2])]
sun = np.exp(-(((LX - 430) / 420) ** 2 + ((LY - 330) / 300) ** 2)); img *= (1 + sun * .07)[..., None] * np.array([1.0, 1.0, .985])
out = np.clip(img, 0, 255).astype("uint8")
# ───────── colunas 92–95 dos pedaços antigos + pedaços novos ─────────
for j in range(5):
    p = F0[(5, j)].copy()
    if j < 3: p.paste(Image.fromarray(out[j * 512:j * 512 + 512, :128]), (384, 0))
    CHAO and p.convert("RGB").save(os.path.join(FO, f"frb-5-{j}.png"), optimize=True)
for i in range(6, 9):
    for j in range(3): CHAO and Image.fromarray(out[j * 512:j * 512 + 512, i * 512 - X0:i * 512 - X0 + 512]).save(os.path.join(FO, f"frb-{i}-{j}.png"), optimize=True)
# ───────── trilha atrás da estátua (frb-2-0) ─────────
meta = json.load(open(os.path.join(ORI, "frb-meta.json")))
h2, w2 = 330, 200; bx0 = 1316; sub = full[:h2, bx0:bx0 + w2].copy(); SY, SX = np.mgrid[0:h2, 0:w2]; cx = 1420 - bx0
ne = noise(h2, w2, 6, 31) * 3 + noise(h2, w2, 1.5, 32) * 1.2
gm = (47 - np.abs(SX - cx)) + ne > 0; gm &= SY < 262 + ne * 3                      # faixa de grama aberta na mata
gr = np.zeros_like(sub)
for r in range(h2 // T + 1):
    for c in range(-1, w2 // T + 2):
        yy, xx = r * T, c * T - bx0 % T; t = G[R.randint(4)]; y1, x0, x1 = min(h2, yy + T), max(0, xx), min(w2, xx + T)
        if x1 > x0 and y1 > yy: gr[yy:y1, x0:x1] = t[:y1 - yy, x0 - xx:x1 - xx]
sub[gm] = gr[gm]
tm = seg(curve([(cx, -20), (cx - 5, 60), (cx + 4, 130), (cx - 3, 200), (cx, 262), (cx, 300)]), 17, SX, SY) + ne > 0
sub[tm] = tile(dirt, h2, w2)[tm]; tr = tm & (nd.distance_transform_edt(tm) < 2.2); sub[tr] *= .86
dk = np.interp(SY, [0, 70, 190, 250], [.42, .62, .9, 1])[..., None]; dk = np.where((gm | tm)[..., None], dk, 1); sub *= dk
full[:h2, bx0:bx0 + w2] = sub
side = []
for s in (-1, 1):
    for k, y in enumerate(range(10, 232, 31)): side.append((y + R.randint(-7, 8) + (s > 0) * 13, 1420 + s * (60 + R.randint(0, 22)), ["frt-5-0", "frt-2-835", "frt-1-0", "frt-0-0", "frt-3-0", "frt-4-0", "frt-1-422", "frt-2-0"][(k * 3 + (s > 0) * 5) % 8], y))
keep = [q for q in meta["front"] if not (1360 < q[0] < 1480 and q[1] < 262)]
for y, x, k, _ in sorted(side):
    a = TR[k]; h, w = a.shape[:2]; x0, y0 = int(x - w / 2), int(y - h); sy = max(0, -y0); m = a[sy:, :, 3] > 127
    m0 = np.zeros((512, 3072), bool); yy, xx = np.ogrid[0:512, 0:3072]; e2 = ((xx - x) / (w * .42)) ** 2 + ((yy - y + 2) / 6) ** 2 <= 1; full[:512][e2] *= .62
    full[y0 + sy:y0 + h, x0:x0 + w][m] = a[sy:, :, :3][m]; keep.append([int(x), int(y), k, 1])
f2 = np.clip(full[:512, 1024:1536], 0, 255).astype("uint8"); CHAO and Image.fromarray(f2).save(os.path.join(FO, "frb-2-0.png"), optimize=True)
meta["cols"] = 9; meta["front"] = keep + front
meta["skipWater"] = meta["skipWater"] + [f"{c + C0},{r}" for c, r in sorted(wtile)]
CHAO and json.dump(meta, open(os.path.join(FO, "frb-meta.json"), "w"), separators=(",", ":"))
# ───────── dados do jogo ─────────
walls = []; solid = np.zeros((RH, RW), bool)
for r in range(RH):
    for c in range(RW):
        solid[r, c] = not walk[RY + r, RX - C0 + c] or (c + RX - C0, r + RY) in wtile
for r in range(RH):
    for c in range(RW):
        x, y = c * T + 16, r * T + 16
        if CAB[0] - 140 < x < CAB[0] + 140 and CAB[1] - 260 < y < CAB[1]: solid[r, c] = True       # cabana
pc = PIER[0] // T; solid[(PIER[1] - 104) // T:PIER[1] // T + 1, pc] = False                          # o píer se anda
for r in range(RH):
    c = 0
    while c < RW:
        if solid[r, c]:
            c1 = c
            while c1 < RW and solid[r, c1]: c1 += 1
            walls.append([RX + c, RY + r, c1 - c, 1]); c = c1
        else: c += 1
for k in (0, 1, 2, 5):                                                 # sombra das árvores de corte: imagem à parte (some com a queda)
    m = TS[f"frt-{k}-0"]; q = np.zeros((*m.shape, 4), "uint8"); q[m] = [20, 28, 18, 255]; CHAO and Image.fromarray(q).save(os.path.join(FO, f"lago-sombra-{k}.png"), optimize=True)
CUT = [(782, 262, 0), (884, 232, 5), (846, 350, 1), (930, 398, 0), (800, 566, 5), (900, 540, 2), (700, 612, 1), (150, 622, 5), (330, 640, 0)]
for x, y, k in CUT: assert not solid[y // T, x // T], ("árvore em parede", x, y)
w0 = lambda x, y: [x + RX * T, y + RY * T]
json.dump({"rect": [RX, RY, RW, RH], "cols": COLS, "walls": walls, "cut": [w0(x, y) + [f"frt-{k}-0"] for x, y, k in CUT], "cabin": w0(*CAB), "door": w0(*DOOR), "pier": w0(*PIER),
           "props": [[n, *w0(x, y)] for n, x, y in PROPS], "in": w0(528, 720), "oeste": w0(-150, 544), "seta": w0(56, 520)},
          open(os.path.join(ROOT, "scripts/source/lago-coracao.json"), "w"), separators=(",", ":"))
SR = os.path.join(ROOT, "scripts/source"); open(os.path.join(SR, "lago-coracao.js"), "w", encoding="utf-8").write(open(os.path.join(SR, "lago-coracao.tpl.js"), encoding="utf-8").read().replace("/*DADOS*/null", open(os.path.join(SR, "lago-coracao.json")).read()))
print("água", len(wtile), "paredes", len(walls), "frente", len(front), size)
sg = op(os.path.join(ROOT, "scripts/art-src/fazenda/placa-7.png")).transpose(Image.FLIP_LEFT_RIGHT); a = np.array(sg); a[a[..., 3] < 128] = 0; sg = Image.fromarray(a); sg.crop(sg.getbbox()).save(os.path.join(FO, "lago-seta.png"), optimize=True)
if __name__ == "__main__":                                              # prévia
    pv = Image.fromarray(out).convert("RGBA"); L = [(CAB[1], "lago-cabana", CAB[0], CAB[1])] + [(y, f"frt-{k}-0", x, y) for x, y, k in CUT] + [(448, "lago-lenha", 735, 448), (462, "lago-caixa", 432, 462), (474, "lago-saco", 446, 474)]
    pr = op(os.path.join(PA, "river-prologue/rp-pier.png")); pv.alpha_composite(pr, (ox + PIER[0] - pr.width // 2, oy + PIER[1] - pr.height + 6))
    for x, y, k in CUT: m = fr(f'lago-sombra-{k}'); m.putalpha(m.split()[3].point(lambda v: int(v * .38))); a = fr(f'frt-{k}-0'); pv.alpha_composite(m, (int(ox + x - a.width / 2), oy + y - a.height))
    for _, k, x, y in sorted(L): a = fr(k); pv.alpha_composite(a, (int(ox + x - a.width / 2), oy + y - a.height))
    pv.crop((0, 0, ox + RW * T + 128, oy + RH * T + 190)).convert("RGB").save("/tmp/lago.png")
    Image.fromarray(np.clip(full[:640, 1024:1824], 0, 255).astype("uint8")).save("/tmp/trilha.png")
