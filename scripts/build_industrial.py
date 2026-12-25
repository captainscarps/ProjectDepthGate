#!/usr/bin/env python3
"""Industrial City (p216.402): monta a cidade a partir do pacote Steampunk City enviado pelo Rafael (o pacote original NÃO vai para o repositório).
Uso: CITY_PACK=/pasta/dos/png python3 scripts/build_industrial.py
Saída: assets/pixel-art/industrial/{ci-X-Y.png (chão, 512 px), ci-p<n>.png/json (peças), ci-meta.json} e scripts/source/industrial-data.js"""
import hashlib, json, math, os, random
import cv2, numpy as np
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); PK = os.environ["CITY_PACK"]; OUT = "assets/pixel-art/industrial"; os.makedirs(OUT, exist_ok=True)
T, W, H = 32, 120, 96; PW, PH = W * T, H * T; rs = np.random.RandomState(7); rnd = random.Random(7)
op = lambda n: Image.open(os.path.join(PK, n)).convert("RGBA")
SH = {f"H{i}": op(f"2048-tile-B-0{i}.png") for i in range(1, 6)} | {f"L{i}": op(f"tile-B-0{i}.png") for i in range(1, 6)}; A2 = [op(n) for n in ("Tile_A2 (2).png", "Tile_A2-1 (2).png", "Tile_A2-2.png", "Tile_A2-3.png")]
# ── setores (blocos de 32 px) ──
R = {"estacao": (44, 70, 32, 22), "praca": (42, 30, 36, 28), "usina": (4, 30, 32, 26), "fabricas": (84, 30, 32, 26), "porto": (4, 66, 34, 26), "bairro": (82, 66, 34, 26), "fundicao": (42, 4, 36, 20)}
NOME = {"estacao": "Estação Central", "praca": "Praça do Relógio", "usina": "Usina a Vapor", "fabricas": "Distrito das Fábricas", "porto": "Porto dos Dirigíveis", "bairro": "Bairro dos Relojoeiros", "fundicao": "Grande Fundição"}
COR = [(56, 58, 8, 12), (36, 42, 6, 6), (78, 42, 6, 6), (38, 78, 6, 6), (76, 78, 6, 6), (16, 56, 6, 10), (98, 56, 6, 10), (57, 24, 6, 6)]
walk = np.zeros((H, W), bool)
for x, y, w, h in list(R.values()) + COR: walk[y:y + h, x:x + w] = True
up = lambda m: cv2.resize(m.astype(np.uint8), (PW, PH), interpolation=cv2.INTER_NEAREST) > 0
WK = up(walk); YY, XX = np.mgrid[0:PH, 0:PW].astype(np.int32)
def low(sc, seed):                                                         # ruído suave 0..1
    q = np.random.RandomState(seed).rand(PH // sc + 3, PW // sc + 3).astype(np.float32); return cv2.resize(q, (PW, PH), interpolation=cv2.INTER_CUBIC)
N1, N2, N3 = low(96, 1), low(28, 2), low(7, 3)
def ladrilho(im, reps=None):
    a = np.array(im.convert("RGB")); h, w = a.shape[:2]; return np.tile(a, (PH // h + 1, PW // w + 1, 1))[:PH, :PW].astype(np.float32)
a2 = lambda s, r, c: ladrilho(A2[s].crop((c * 96 + 24, r * 144 + 72, c * 96 + 72, r * 144 + 120)))
def tinta(t, cor, k=1., base=None): l = t.mean(2, keepdims=True); m = base or l.mean(); return (l / m) ** 1.1 * np.array(cor, np.float32) * k
def placas(S, cor, reb=True, seed=3, rach=0.):                            # placas rebitadas (cobre) ou lajes de concreto
    gx, gy = XX % S, YY % S; q = np.random.RandomState(seed).rand(PH // S + 1, PW // S + 1).astype(np.float32); v = q[YY // S, XX // S]
    b = (.93 + .13 * v + (N3 - .5) * .09 + (N2 - .5) * .1)[..., None] * np.array(cor, np.float32)
    b[(gx == S - 1) | (gy == S - 1) | (gx == S - 2) & (gy < 1)] *= .46; b[(gx == S - 2) | (gy == S - 2)] *= .8; b[(gx == 0) | (gy == 0)] *= 1.24
    if reb:
        for ax in (5, S - 8):
            for ay in (5, S - 8): m = (gx >= ax) & (gx < ax + 3) & (gy >= ay) & (gy < ay + 3); b[m] *= .62; m = (gx >= ax) & (gx < ax + 2) & (gy >= ay) & (gy < ay + 2); b[m] *= 1.95
    f = np.clip((N1 * .6 + N2 * .55 - .74) * 5, 0, 1)[..., None]; f = np.round(f * 3) / 3; b = b * (1 - f * .3) + np.array((66, 42, 32), np.float32) * f * .3; return b
def tijolo(bw, bh, cor, seed=5):
    j = YY // bh; x = XX + (j % 2) * (bw // 2); i = x // bw; q = np.random.RandomState(seed).rand(PH // bh + 2, PW // bw + 3).astype(np.float32); v = q[j, i]; gx, gy = x % bw, YY % bh
    b = (.84 + .3 * v + (N3 - .5) * .1 + (N2 - .5) * .1)[..., None] * np.array(cor, np.float32); b[(gx == 0) | (gy == 0)] *= .52; b[(gy == 1) & (gx > 0)] *= 1.17; b[(gy == bh - 1) | (gx == bw - 1)] *= .84; return b
COBRE, LAJE, TIJ = placas(64, (134, 92, 66)), placas(64, (124, 118, 112), False, 9), tijolo(24, 12, (130, 116, 100))
CHAPA = tinta(a2(3, 1, 3), (96, 90, 88)); GRADE = tinta(a2(1, 2, 0), (104, 94, 88)); ASF = tinta(a2(2, 1, 2), (84, 80, 80)); PARAL = tinta(a2(0, 2, 7), (138, 120, 100)); TABUA = tinta(a2(3, 2, 6), (140, 104, 74)); BRITA = tinta(a2(3, 3, 2), (92, 82, 76)); GRAMA = tinta(a2(1, 3, 0), (92, 112, 58)); ZEBRA = a2(3, 3, 4) * .8; ENGR = tinta(a2(3, 0, 5), (112, 96, 84))
M = LAJE.copy()
def area(t, x, y, w, h, meio=None):                                        # pinta um retângulo (em blocos) com meio-fio
    x0, y0, x1, y1 = (round(v * T) for v in (x, y, x + w, y + h)); M[y0:y1, x0:x1] = t[y0:y1, x0:x1]
def meiofio(mask, cor=(176, 150, 116), esp=5):                             # contorno claro + sombra interna, como na referência
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (esp * 2 + 1,) * 2); m = mask.astype(np.uint8); dil = cv2.dilate(m, k) > 0; b = dil & ~mask & WK; M[b] = np.array(cor) * (.9 + .16 * N2[b])[:, None]
    o = cv2.dilate(m, np.ones((3, 3), np.uint8)) > 0; M[o & ~mask & WK] *= .5; o2 = (cv2.dilate(dil.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0) & ~dil & WK; M[o2] *= .55; s = np.roll(~mask, (6, 3), (0, 1)) & mask & ~np.roll(~WK, (6, 3), (0, 1)); M[s] *= .84
def zona(t, mask, **k): M[mask & WK] = t[mask & WK]; meiofio(mask & WK, **k) if k.get("esp", 1) else None
def ret(x, y, w, h): return (XX >= x * T) & (XX < (x + w) * T) & (YY >= y * T) & (YY < (y + h) * T)
def arred(x, y, w, h, r=22): m = np.zeros((PH, PW), np.uint8); x0, y0, x1, y1 = int(x * T), int(y * T), int((x + w) * T) - 1, int((y + h) * T) - 1; cv2.rectangle(m, (x0 + r, y0), (x1 - r, y1), 1, -1); cv2.rectangle(m, (x0, y0 + r), (x1, y1 - r), 1, -1); [cv2.circle(m, (cx, cy), r, 1, -1) for cx in (x0 + r, x1 - r) for cy in (y0 + r, y1 - r)]; return m > 0
def circ(cx, cy, r): return (XX - cx * T) ** 2 + (YY - cy * T) ** 2 < (r * T) ** 2
for id_, t in (("usina", CHAPA), ("fabricas", ASF), ("porto", TABUA), ("bairro", PARAL), ("fundicao", CHAPA)): area(t, *R[id_])
# ruas: cobre (leste-oeste e anéis) e avenida de tijolo (norte-sul)
ruas = ret(4, 42, 112, 6) | ret(38, 78, 44, 6) | arred(8, 76.5, 26, 6.5) | arred(86, 77, 27, 6) | ret(16, 40, 6, 42) | ret(98, 40, 6, 42) | ret(30, 78, 10, 6) | ret(80, 78, 8, 6); zona(COBRE, ruas)
av = ret(57, 24, 6, 68); praca = circ(60, 45, 8.6); zona(TIJ, av | praca)
M[circ(60, 45, 6.4) & ~circ(60, 45, 6.05)] *= .5
def engrenagem(cx, cy, r, dentes, cor, larg=.16, esc=1.):                  # engrenagem embutida no chão
    dx, dy = XX - cx * T, YY - cy * T; d = np.hypot(dx, dy) / T; an = np.arctan2(dy, dx); de = r * (1 + .045 * np.sign(np.sin(an * dentes))); m = (d < de) & (d > r * (1 - larg)); m |= (d < r * .3) & (d > r * .2) | (np.abs(np.sin(an * 3)) * d < r * .05) & (d < r * .9) & (d > r * .25)
    b = (.9 + .2 * N2 + (N3 - .5) * .1)[..., None] * np.array(cor, np.float32); s = np.roll(m, (3, 2), (0, 1)) & ~m; M[s] *= .55; M[m] = b[m]; e = m & ~np.roll(m, (1, 1), (0, 1)); M[e] *= 1.35; e = m & ~np.roll(m, (-1, -1), (0, 1)); M[e] *= .6
engrenagem(60, 45, 7.7, 30, (142, 98, 64), .13)
# estação: leito de brita, trilhos e plataforma
def trilho(x0, x1, yc):
    m = ret(x0, yc - 1.15, x1 - x0, 2.3); M[m] = BRITA[m]; y = yc * T; g = (XX - x0 * T) % 20; q = m & (g < 9) & (np.abs(YY - y) < 27); M[q] = (TABUA[q] * .52); M[m & (g == 0) & (np.abs(YY - y) < 27)] *= 1.3; M[m & (g == 9) & (np.abs(YY - y) < 27)] *= .5
    for s in (-1, 1):
        yy = y + s * 17; q = m & (YY >= yy - 3) & (YY < yy + 3); M[q] = (92, 88, 92); M[m & (YY >= yy - 3) & (YY < yy - 1)] = (186, 180, 176); M[m & (YY >= yy + 3) & (YY < yy + 6)] *= .5
    for yy in (yc - 1.15, yc + 1.15): q = ret(x0, yy - .1, x1 - x0, .2); M[q] = np.array((168, 142, 108)) * (.86 + .2 * N2[q])[:, None]; q = ret(x0, yy + .1, x1 - x0, .05); M[q] *= .45
trilho(44, 76, 75.6); trilho(84, 98 - .3, 53.6); trilho(104.3, 116, 53.6)
q = ret(56.4, 74.3, 7.2, 2.6); M[q] = TABUA[q] * .92; M[q & (XX % 16 == 0)] *= .5                     # passagem de nível
zona(TIJ, ret(44, 72.2, 32, .1), esp=0)
# bairro: praças com grama e cercas; vielas
for x, y, w, h in ((84, 86.2, 12.4, 4.6), (105.4, 86.2, 9.4, 4.6)): zona(GRAMA, arred(x, y, w, h, 26), cor=(150, 134, 116), esp=7)
zona(TIJ, ret(82, 73.6, 34, 2.4) | ret(82, 84, 34, 1.6), esp=3)
# usina: grelhas de vapor e base das caldeiras
for x, y, w, h in ((5.5, 49.5, 9, 5), (23.5, 49.5, 11, 5), (24, 35.5, 10, 4.5), (5.5, 35.5, 9, 4.5)): zona(ENGR, arred(x, y, w, h, 12), cor=(140, 100, 66))
# fábricas: docas zebradas
for x, y, w, h in ((86, 36, 10, 4.6), (105, 36, 10, 4.6)): m = arred(x, y, w, h, 8); zona(ZEBRA, m, esp=0); m2 = arred(x + .5, y + .5, w - 1, h - 1, 6); M[m2] = GRADE[m2]; meiofio(m2, (60, 52, 50), 1)
# porto: passarelas de carga
CEU = ret(4, 87, 34, 5.01); c1 = np.clip((low(120, 71) * .55 + low(44, 72) * .35 + low(16, 73) * .2 - .3) * 1.5, 0, 1); c1 = np.clip((YY / T - 87) / 5 * .75 + (c1 - .5) * .42, 0, 1); c1 = np.round(c1 * 11) / 11
cc = np.array((72, 58, 72)) * (1 - c1[..., None]) + np.array((206, 150, 112)) * c1[..., None]; M[CEU] = cc[CEU]; q = CEU & (YY < 87 * T + 34); M[q] = (np.array((92, 62, 44)) * (.8 + .3 * N2)[..., None])[q]; M[q & (XX % 32 < 3)] *= .5; M[q & (YY < 87 * T + 5)] = (176, 124, 82); q = CEU & (YY >= 87 * T + 34) & (YY < 87 * T + 62); M[q] *= .62
for x in range(5, 38, 4): q = ret(x, 87, .45, 4.99); M[q] = (np.array((104, 70, 50)) * (.75 + .3 * N3)[..., None])[q]; M[q & (XX % 32 < 3)] *= 1.4
# fundição: arena com anel zebrado e canais de metal derretido
cx, cy = 60, 14.4; dd = np.hypot((XX - cx * T) / 1.45, YY - cy * T) / T; m = dd < 7.9; M[m] = ZEBRA[m] * .9; m = dd < 7.55; M[m] = ENGR[m]; M[(dd < 7.6) & (dd > 7.5)] *= .4; M[(dd < 7.98) & (dd > 7.88)] *= .4
engrenagem(60, 14.4, 4.2, 18, (128, 84, 54), .16)
LAVA = np.zeros((PH, PW), bool)
for x0 in (44.2, 74.4): LAVA |= arred(x0, 8.4, 1.4, 13.6, 14)
bo = cv2.dilate(LAVA.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0; M[bo] = np.array((72, 62, 62)) * (.8 + .4 * N2[bo])[:, None]; M[bo & ~np.roll(bo, (2, 2), (0, 1))] = (132, 112, 100); f = np.clip(N2 * .8 + N3 * .3, 0, 1); f = np.round(f * 4) / 4; M[LAVA] = (np.array((214, 74, 16)) * (1 - f[..., None]) + np.array((255, 206, 84)) * f[..., None])[LAVA]
# desgaste do chão: manchas, rachaduras, óleo
M *= (.9 + .2 * N1)[..., None]
cr = np.zeros((PH, PW), np.uint8)
for _ in range(420):
    x, y = rnd.randrange(PW), rnd.randrange(PH); y = y - 6 * T if CEU[y, x] else y; a = rnd.random() * 6.28
    for k in range(rnd.randrange(3, 9)): a += rnd.uniform(-.7, .7); nx, ny = int(x + math.cos(a) * 7), int(y + math.sin(a) * 6); cv2.line(cr, (x, y), (nx, ny), 1, 1); x, y = nx, ny
cr = (cr > 0) & WK & ~LAVA; M[cr] *= .56; M[np.roll(cr, 1, 0) & ~cr & WK] *= 1.14
# (as manchas de óleo saíram na p216.404: pareciam sombras redondas soltas no chão)
# ── fora das ruas: telhados de chapa com altura ──
ids = np.zeros((H, W), np.int32)
for y in range(H):
    j = y // 7
    for x in range(W): ids[y, x] = j * 97 + (x + (j * 5) % 9) // 9 + 1
ids[walk] = 0; ID = cv2.resize(ids.astype(np.float32), (PW, PH), interpolation=cv2.INTER_NEAREST).astype(np.int32); RT = np.zeros_like(M); fora = ~WK
pal = np.random.RandomState(11).rand(4000); MATS = [placas(48, (142, 86, 56), True, 21), tinta(a2(3, 1, 1), (112, 98, 90)), tinta(a2(1, 2, 5), (118, 74, 58)), placas(64, (104, 92, 86), True, 31)]
h1 = pal[ID % 4000]; mi = (h1 * 4).astype(int) % 4
for k in range(4): m = fora & (mi == k); RT[m] = MATS[k][m]
RT *= (.72 + .34 * pal[(ID * 7) % 4000])[..., None]
sul = fora & (np.roll(ID, -30, 0) != ID); sul[-30:] = False; ID[-1] = ID[-2]; j30 = sul.copy(); RT[j30] = np.array((58, 42, 38)) * (.8 + .4 * N2[j30])[:, None]; RT[j30 & (XX % 48 < 2)] *= .6                                 # face sul do prédio
jan = j30 & ~(np.roll(ID, -21, 0) != ID) & (np.roll(ID, -24, 0) == ID) ; jw = j30 & (XX % 48 > 14) & (XX % 48 < 32) & (pal[(XX // 48 * 31 + ID * 13) % 4000] > .45) & (np.roll(ID, -9, 0) == ID) & (np.roll(ID, -23, 0) != ID); RT[jw] = (232, 164, 78); RT[jw & (XX % 48 == 23)] = (90, 56, 36)
bd = np.zeros((PH, PW), bool)
for dy, dx in ((0, 9), (0, -9), (9, 0)): bd |= np.roll(ID, (dy, dx), (0, 1)) != ID
bd |= (np.roll(ID, -39, 0) != ID) & ~j30; bd &= fora & ~j30; RT[bd] = (np.array((150, 96, 60)) * (.8 + .3 * N2)[..., None])[bd]; bi = bd & ~(cv2.erode(bd.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0); RT[bi] *= .55; RT[bd & ~np.roll(bd, 2, 0) & ~bi] *= 1.3
sm = fora & ~bd & ~j30 & (np.roll(bd, (14, 8), (0, 1))); RT[sm] *= .7
dist = cv2.distanceTransform(fora.astype(np.uint8), cv2.DIST_L2, 5); RT *= np.clip(1.02 - np.maximum(0, dist - 40) / 330, .3, .84)[..., None]
# ── paredes de fundo (face norte dos setores): 3 blocos de altura ──
top = walk & ~np.roll(walk, 1, 0); MUR = tijolo(18, 9, (104, 74, 60), 15); CIM = placas(48, (112, 84, 66), True, 41); JAN = []; EIX = []
par = np.zeros((PH, PW), bool)
for y in range(H):
    x = 0
    while x < W:
        if top[y, x] and y > 3:
            x1 = x
            while x1 < W and top[y, x1]: x1 += 1
            ya, yb, xa, xb = (y - 3) * T, y * T, x * T, x1 * T; s = (slice(ya, yb), slice(xa, xb)); est = CIM if y in (4, 30) and not (42 <= x < 78 and y == 30) else MUR; RT[s] = est[s]; g = RT[s]; h = yb - ya
            gr = np.linspace(.62, 1.02, h)[:, None, None]; g *= gr; g[:9] = (150, 100, 62); g[0] = (214, 158, 104); g[8] = (66, 40, 30); g[9:13] *= .5; g[-12:] = (76, 64, 60); g[-12] = (128, 108, 94); g[-1] = (30, 24, 26)
            for px in range(0, xb - xa, 128):
                p = g[9:-1, px:px + 14]; p[...] = np.array((120, 78, 52)); p[:, 0:2] = (176, 122, 80); p[:, -2:] = (62, 38, 30); p[::16] = (74, 46, 34)
                if px + 128 <= xb - xa:
                    for wx in (36, 84): JAN.append((xa + px + wx, ya + 28)); w = g[26:66, px + wx - 2:px + wx + 26]; w[...] = (62, 40, 32); w[2:-4, 2:-2] = (238, 176, 92); w[2:14, 2:-2] = (252, 214, 138); w[:, 13:15] = (70, 44, 34); w[19:21] = (70, 44, 34); w[-4:] = (150, 100, 66)
            par[ya:yb, xa:xb] = True; x = x1
        else: x += 1
M[fora] = RT[fora]
sh = WK & np.roll(par, 26, 0); M[sh] *= .74; sh = WK & np.roll(fora, 12, 1) & ~np.roll(par, 12, 1); M[sh] *= .76
bs = WK & (np.roll(fora & ~par, -3, 0)); M[bs] *= .6
# ── peças ──
B2, S14 = (0, 0, 2, 2), 1.42
P = {}
def peca(n, sh_, x, y, w, h, esc=1., comp=0): P[n] = (sh_, x, y, w, h, esc)
for i, (x, y) in enumerate([(0, 0), (2, 0), (4, 0), (6, 0), (8, 0), (10, 0), (12, 0), (14, 0), (10, 2), (12, 2), (14, 2)]): peca(f"casa{i}", "H1", x, y, 2, 2, S14)
peca("casaP", "H1", 2, 0, 2, 2, 1.18); peca("galP", "H1", 8, 8, 2, 2, 1.25)
for i in range(5): peca(f"torre{i}", "H1", i * 2, 2, 2, 4, .92 if i == 2 else 1.1)
for i, (x, y) in enumerate([(10, 4), (12, 4), (14, 4), (0, 6), (2, 6), (4, 6), (6, 6)]): peca(f"fab{i}", "H1", x, y, 2, 2, 1.7)
for i, (x, y) in enumerate([(8, 6), (10, 6), (12, 6), (14, 6), (0, 8), (2, 8), (4, 8), (8, 8), (10, 8)]): peca(f"gal{i}", "H1", x, y, 2, 2, 1.55)
for i, (x, y) in enumerate([(12, 8), (0, 10), (4, 10), (8, 10)]): peca(f"dir{i}", "H1", x, y, 2, 2, 1.7)
for i, (x, y) in enumerate([(14, 8), (2, 10), (10, 10), (6, 10)]): peca(f"nav{i}", "H1", x, y, 2, 2, 1.45)
peca("relogio", "H1", 12, 10, 1, 2, .62)
for i in range(4): peca(f"cald{i}", "H1", i, 12, 1, 2, .62)
for i in range(8): peca(f"post{i}", "H1", 6 + i, 12, 1, 2, .62)
for i, (x, y) in enumerate([(12, 14), (13, 14), (14, 14), (10, 15), (11, 15), (12, 15), (13, 15), (14, 15)]): peca(f"caixa{i}", "H1", x, y, 1, 1, .5)
for i, (x, y) in enumerate([(13, 10), (15, 10), (13, 11), (14, 11), (0, 14), (2, 14), (4, 14), (5, 14), (10, 14), (11, 14), (0, 15), (5, 15)]): peca(f"mq{i}", "H1", x, y, 1, 1, .62)
for i in range(4): peca(f"lamp{i}", "L4", i, 0, 1, 3)
for i in range(4): peca(f"cerca{i}", "L4", 4, i, 3, 1)
peca("mura0", "L4", 0, 6, 2, 2); peca("mura1", "L4", 2, 6, 2, 2)
for i in range(3): peca(f"caixac{i}", "L4", 7 + i, 0, 1, 2)
for i, (x, y) in enumerate([(8, 6), (10, 6), (12, 6), (6, 8)]): peca(f"placa{i}", "L4", x, y, 2, 2)
for i, (x, y) in enumerate([(8, 8), (10, 8), (12, 8)]): peca(f"trem{i}", "H4", x, y, 2, 2, 1.3)
for i, (x, y) in enumerate([(0, 0), (2, 0), (0, 4), (0, 6)]): peca(f"loco{i}", "H3", x, y, 2, 2, 1.3)
peca("loco4", "H1", 6, 8, 2, 2, 1.3)
for i in range(4): peca(f"estatua{i}", "L4", i * 2, 12, 2, 2)
for i, (x, y) in enumerate([(8, 12), (0, 14), (4, 14)]): peca(f"banco{i}", "L4", x, y, 2, 2, .8)
for i in range(4): peca(f"lixo{i}", "L4", 6 + i, 14, 1, 2)
peca("arco", "H4", 12, 12, 2, 2, .62); peca("portao0", "H4", 8, 10, 2, 2, .4); peca("portao1", "H4", 10, 10, 2, 2, .4); peca("grade", "L4", 4, 10, 4, 2)
peca("cx0", "L4", 0, 10, 2, 2); peca("cx1", "L4", 2, 10, 2, 2)
for i, (x, y) in enumerate([(4, 0), (6, 0), (4, 2), (6, 2), (8, 2), (4, 6), (6, 6), (8, 6), (4, 14), (6, 14)]): peca(f"maq{i}", "L3", x, y, 2, 2)
for i, (x, y) in enumerate([(10, 4), (12, 4), (14, 4), (10, 6), (12, 6), (14, 6), (0, 14)]): peca(f"boil{i}", "L3", x, y, 2, 2)
for i in range(5): peca(f"painel{i}", "L3", 4 + i * 2, 10, 2, 2)
peca("bomba0", "L3", 12, 0, 1, 2); peca("bomba1", "L3", 10, 2, 2, 2); peca("bomba2", "L3", 0, 8, 1, 2)
peca("tanque0", "L2", 0, 8, 2, 4); peca("tanque1", "L2", 2, 8, 2, 4)
for i, (x, y) in enumerate([(0, 8), (2, 8), (6, 8), (0, 10), (2, 10)]): peca(f"alamb{i}", "L5", x, y, 2, 2)
for i, (x, y) in enumerate([(4, 10), (6, 10), (8, 10), (14, 10), (2, 12), (4, 12)]): peca(f"mec{i}", "L5", x, y, 2, 2)
peca("prensa", "L5", 12, 2, 2, 4); peca("caldT", "L5", 14, 2, 2, 4); peca("lanterna", "L5", 8, 8, 2, 2, .5); peca("garra0", "L5", 8, 4, 2, 2); peca("garra1", "L5", 10, 4, 2, 2); peca("garraC", "L5", 10, 2, 2, 2, 1.2); [peca(f"relp{i}", "L3", x, y, 2, 2) for i, (x, y) in enumerate(((10, 0), (14, 0), (4, 4)))]
peca("oculos", "L5", 4, 4, 2, 2); peca("bolso", "L5", 4, 6, 2, 2); peca("coracao", "L5", 2, 8, 2, 2)
for i, (x, y) in enumerate([(8, 0), (10, 0), (12, 0), (10, 2), (12, 2), (8, 4), (10, 4), (8, 8), (10, 8), (14, 8)]): peca(f"eng{i}", "L2", x, y, 2, 2)
for i, (x, y) in enumerate([(6, 0), (4, 2), (6, 2), (8, 2)]): peca(f"vap{i}", "L5", x, y, 2, 2)
peca("dirig0", "H5", 8, 0, 4, 2, 1.); peca("dirig1", "H5", 0, 4, 4, 2, 1.); peca("dirigN", "H3", 14, 2, 2, 2, 1.5); peca("dirigV", "H3", 14, 12, 2, 2, 1.3)
for i, (x, y) in enumerate([(8, 14), (4, 2), (0, 2), (2, 6), (4, 6), (0, 6)]): peca(f"tel{i}", "L2", x, y, 2, 2, .8)
peca("canoH", "L2", 1, 0, 4, 1); peca("canoV", "L2", 0, 0, 1, 2); peca("valv", "L2", 14, 0, 2, 2); peca("mano", "L2", 4, 8, 2, 2, .8)
def escala(im, s):                                                         # amplia sem borrar: vizinho 4x e média; reduz por média; borda dura
    if s == 1: a = np.array(im)
    else:
        a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; w, h = max(1, round(im.width * s)), max(1, round(im.height * s))
        if s > 1: a = cv2.resize(a, None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST)
        a = cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA); k = np.maximum(a[..., 3:], 1) / 255; a[..., :3] = np.clip(a[..., :3] / k, 0, 255); a = a.astype(np.uint8)
    a[a[..., 3] < 118] = 0; a[a[..., 3] > 0, 3] = 255; return Image.fromarray(a)
IMG = {}; HD = {}                                                          # IMG = tamanho final (sombras, prévia) · HD[n] = (arte nítida, escala usada no jogo)
FURA = ("ban", "loc", "tre", "boi", "tan", "maq", "ala", "cal", "pre", "mq", "est", "rel", "cer")   # peças em que o "chão claro" do pacote some
for n, (s, x, y, w, h, e) in P.items():
    if s[0] == "L": s = "H" + s[1]; e *= .375                              # sempre da folha grande
    c = 128; im = SH[s].crop((x * c, y * c, (x + w) * c, (y + h) * c)); a = np.array(im); m = (a[..., 3] > 90).astype(np.uint8); k, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8); vap = n.startswith("vap")
    if k > 2 and not vap:                                                  # tira sobras de peças vizinhas que tocam a borda do recorte
        big = 1 + st[1:, 4].argmax()
        for i in range(1, k):
            bx, by, bw, bh, ar = st[i]
            if i != big and ar < st[big, 4] * .06 and (bx == 0 or by == 0 or bx + bw == im.width or by + bh == im.height): a[lab == i] = 0
    if not vap:
        bra = (a[..., :3].min(2) > 196) & (a[..., 3] < 255) & (a[..., 3] > 0); a[bra] = 0
        base = np.arange(a.shape[0])[:, None] > a.shape[0] * (.5 if n.startswith("ban") else .7); cl = (a[..., :3].min(2) > (136 if n.startswith("ban") else 160)) & (np.ptp(a[..., :3].astype(int), 2) < 36) & (a[..., 3] > 0) & base   # chão claro desenhado junto da peça
        k2, l2, s2, _ = cv2.connectedComponentsWithStats(cl.astype(np.uint8), connectivity=4)
        for i in range(1, k2):
            if s2[i, 4] > 70: a[l2 == i] = 0 if n[:3] in FURA or n[:2] == "mq" else (46, 38, 44, 255)
    a[a[..., 3] < 118] = 0; cr = Image.fromarray(a); fs = 1 if e >= .8 else min(1, 2 * e); hd = escala(cr, fs) if fs < 1 else escala(cr, 1); HD[n] = (hd.crop(hd.getchannel("A").getbbox()), e / fs); im = escala(cr, e); IMG[n] = im.crop(im.getchannel("A").getbbox())
MBF = json.load(open("assets/pixel-art/newmaps/mb-props.json"))["frames"]; MBI = op_ = Image.open("assets/pixel-art/newmaps/mb-props.png").convert("RGBA")
for n, v in MBF.items(): f = v["frame"]; IMG["mb:" + n] = MBI.crop((f["x"], f["y"], f["x"] + f["w"], f["y"] + f["h"]))
def sombra(im, X, Y, forte=1.):                                            # sombra projetada: a silhueta da própria peça deitada no chão, para a direita e um pouco à frente
    h, w = im.height, im.width; ef = min(h, 96 + max(0, h - 96) * .26) / h; kx, ky = .62 * ef, .36 * ef; A = np.array(im.getchannel("A")).astype(np.float32) / 255
    A *= np.linspace(.62, 1, h)[:, None]                                   # mais fraca longe do pé
    W2, H2 = int(w + kx * h) + 8, int(ky * h) + 10; Mx = np.float32([[1, -kx, kx * h + 2], [0, -ky, ky * h + 2]]); d = cv2.warpAffine(A, Mx, (W2, H2), flags=cv2.INTER_AREA)
    x0, y0 = X - w // 2 - 2, Y - 4; xa, ya, xb, yb = max(0, x0), max(0, y0), min(PW, x0 + W2), min(PH, y0 + H2)
    if xb > xa and yb > ya: q = SOMB[ya:yb, xa:xb]; np.maximum(q, (d[ya - y0:yb - y0, xa - x0:xb - x0] * 255 * forte).clip(0, 255).astype(np.uint8), out=q)
    pe = A[int(h * .9):].max(0) > .3; xs = np.nonzero(pe)[0]                # contato: só onde a peça encosta no chão
    for v in xs: x = X - w // 2 + v; 0 <= x < PW and CONT.__setitem__((slice(max(0, Y - 5), min(PH, Y + 4)), x), 255)
CONT = np.zeros((PH, PW), np.uint8)
# colocação: (peça, x, y da base em blocos, {fl, s:(largura, altura do pé sólido em px), f: some quando o herói passa atrás})
VT = []; O = []; SOL = []; LUZ = []; VAPOR = []; GIRA = []; SOMB = np.zeros((PH, PW), np.uint8)
def pos(n, x, y, fl=0, s=None, f=None, dp=None, sm=1):
    im = IMG[n]; X, Y = round(x * T), round(y * T); big = im.height > 150; O.append([n, X, Y, fl, 1 if (f if f is not None else big) else 0, dp if dp is not None else Y])
    if s is None: s = (round(im.width * .86), max(10, min(60, round(im.height * .2)))) if im.width > 40 else (max(12, round(im.width * .7)), 10)
    if s: SOL.append([X - s[0] // 2, Y - s[1], s[0], s[1]])
    if sm: sombra(im, X, Y)
    return X, Y, im
LP = {"lamp0": (0, 118, 0xffcf86), "lamp1": (0, 118, 0xffc070), "lamp2": (0, 118, 0xffcf86), "lamp3": (0, 126, 0xffe6b4)}
def lamp(i, x, y): n = f"lamp{i}"; X, Y, im = pos(n, x, y, s=(12, 8)); LUZ.append([X, Y - LP[n][1], 150, LP[n][2]])
def fundo(y, itens):                                                       # fila de prédios encostados na parede do fundo; o pé sólido vai até a parede
    for n, x, *r in itens: dy = r[0] if r else 0; im = IMG[n]; X, Y, _ = pos(n, x, y + 2.1 + dy, s=False); SOL.append([X - round(im.width * .45), y * T, round(im.width * .9), round((2.1 + dy) * T) - 6])
def solido(x, y, w, h): SOL.append([round(x * T), round(y * T), round(w * T), round(h * T)])
# ESTAÇÃO
fundo(70, [("gal3", 49.6), ("gal5", 70.6)]); [pos(n, x, y, **k) for n, x, y, k in (("loco2", 49.2, 76.5, {}), ("loco0", 70.6, 76.5, {}))]
pos("relogio", 54.6, 73.4, s=(18, 10)); pos("relogio", 65.4, 73.4, s=(18, 10)); [lamp(1, x, y) for x, y in ((55.4, 80.6 - 3.2), (64.6, 77.4), (55.4, 85.4), (64.6, 85.4), (48, 85.4), (72, 85.4), (48, 91), (72, 91))]
for x in (46.4, 51.4, 68.6, 73.6): pos("banco0", x, 88.6)
[pos(n, x, y) for n, x, y in (("caixa0", 45.4, 79.8 - 1.9), ("caixa2", 46.9, 77.95), ("caixa4", 74.8, 78), ("caixa1", 73.2, 78), ("placa3", 53.6, 87), ("lixo1", 66.4, 88), ("caixac0", 53, 91), ("caixa5", 45.2, 86.4), ("caixa3", 74.8, 86.4), ("estatua0", 50, 86.4), ("estatua3", 70, 86.4))]
# PRAÇA
pos("torre2", 60, 46.2, s=(130, 60)); fundo(30, [("casaP", 47.6), ("galP", 73.2)]); [pos(f"estatua{i}", x, y) for i, (x, y) in enumerate(((52.4, 40.6), (67.6, 40.6), (52.4, 51.6), (67.6, 51.6)))]
[lamp(3, x, y) for x, y in ((55.6, 34.6), (64.4, 34.6), (50.2, 42), (69.8, 42), (50.2, 49.6), (69.8, 49.6), (55.6, 57), (64.4, 57))]; [pos("banco2", x, y) for x, y in ((54, 53.6), (66, 53.6), (46, 40.8), (74, 40.8), (46, 51), (74, 51))]
[pos(n, x, y) for n, x, y in (("caixac2", 53.8, 33.4), ("lixo0", 66.2, 34), ("placa1", 53.8, 56), ("placa2", 66.4, 56), ("mq4", 44, 56), ("caixa6", 45.6, 56.8), ("caixa0", 76.4, 56.6), ("caixa2", 75, 57.2), ("relogio", 44, 40.6), ("bomba0", 76.4, 40), ("alamb0", 43.8, 53.6), ("mec2", 75.6, 54))]
for x in (43.6, 46.6, 49.6): pos("cerca0", x + .4, 57.7, s=(140, 8))
for x in (70, 73, 76): pos("cerca0", x + .4 - .2, 57.7, s=(140, 8))
# USINA
fundo(30, [("fab1", 9.4), ("fab2", 27.6)]); fundo(30, [("tanque0", 16.8, -.2), ("tanque1", 20.4, -.2)])
for x, y, n in ((7.4, 38.8, "tanque0"), (10.2, 39.2, "alamb1"), (12.8, 38.8, "tanque1"), (26, 38.9, "boil4"), (29, 39.1, "boil5"), (32, 38.9, "boil3"), (7.2, 53.4, "caldT"), (10, 53.6, "maq3"), (12.8, 53.2, "alamb4"), (25.4, 53.4, "tanque1"), (28.4, 53.8, "maq2"), (32, 53.4, "tanque0")): pos(n, x, y)
[lamp(0, x, y) for x, y in ((15.2, 41.2), (22.8, 41.2), (15.2, 49.4), (22.8, 49.4), (34.8, 41.2), (4.8, 49.2))]; [pos(n, x, y) for n, x, y in (("painel1", 18.9, 35.4), ("caixa2", 24, 34.6), ("mq9", 34.6, 48.9 + .6), ("caixa7", 5, 55.4), ("caixa1", 34.8, 55.2), ("mec1", 14.4, 55.4), ("mq5", 23.4, 55.5))]
# FÁBRICAS
fundo(30, [("fab4", 90.4), ("fab5", 109.4), ("gal2", 100.4, -.1)])
for x, y, n in ((88, 39.6, "maq4"), (91.2, 39.8, "prensa"), (94.2, 39.6, "maq1"), (107, 39.6, "maq0"), (110.2, 39.8, "prensa"), (113.2, 39.6, "maq7"), (89.6, 54.3, "loco3"), (111, 54.3, "loco1")): pos(n, x, y)
[lamp(1, x, y) for x, y in ((97.2, 41.2), (104.8, 41.2), (97.2, 49.6), (104.8, 49.6), (85, 41.2), (115.2, 49.6), (85, 50.6))]; [pos(n, x, y) for n, x, y in (("caixa0", 86, 51), ("caixa3", 87.6, 51.2), ("caixa2", 95.4, 51), ("caixa1", 106.2, 51), ("caixa4", 114.8, 41), ("mec4", 115, 36), ("mec3", 85.4, 36.4), ("painel3", 97, 36), ("painel0", 103.8, 36), ("caixa5", 108.4, 50.8), ("mq2", 113, 51), ("bomba2", 93.6, 51))]
# PORTO
fundo(66, [("dir1", 9), ("gal6", 28.4)]); pos("dir2", 33, 86.6); pos("dir0", 22.6, 86.6); pos("nav1", 11.6, 90.4, s=False, sm=0); solido(4, 87, 34, 5); [pos("cerca0", x, 87.1, s=False) for x in (6.2, 9.3, 14.6, 17.6, 27.8, 36.6)]
[lamp(2, x, y) for x, y in ((15.2, 75.6), (22.8, 75.6), (8, 84.4), (27, 84.6), (36.8, 76.8), (18.6, 84.8))]; [pos(n, x, y) for n, x, y in (("caixa0", 5.4, 73.8), ("caixa1", 7, 74.6), ("caixa3", 5.2, 76), ("caixa2", 24.4, 73.6), ("caixa4", 34.8, 73.4), ("caixa5", 36.4, 74.2), ("caixa0", 36.2, 85.6), ("caixa6", 28.4, 85.6), ("caixa7", 16.2, 85.6), ("mec5", 24.6, 76), ("mq6", 5.4, 86), ("alamb2", 5.4, 84.2), ("placa0", 14, 76))]
# BAIRRO
fundo(66, [("casa0", 88.2), ("casa8", 108.6)]); [fundo(66, [(n, x)]) for n, x in (("casa9", 96.1), )]
pos("casa2", 90.2, 90.6, s=(290, 60)); pos("casa10", 110.2, 90.6, s=(150, 60)); [lamp(1, x, y) for x, y in ((84, 75.9), (97, 76.6), (105, 76.6), (114.6, 75.9), (84, 85.6), (97.2, 85.6), (104.8, 85.6), (114.6, 85.6))]
[pos(n, x, y) for n, x, y in (("caixac0", 93, 72.6), ("caixac1", 112.8, 72.8), ("banco0", 94.8, 88.6), ("lixo2", 84.6, 72.6), ("bomba1", 105, 73), ("estatua1", 101, 90.6), ("banco0", 97.8, 90.8), ("banco0", 104.4, 90.8), ("relogio", 114.8, 72.4), ("caixa7", 115, 88), ("lixo0", 106.6, 88.2))]
for x in (84.2,): pos("cerca2", x + .8, 91.6, s=(140, 8)); pos("cerca2", 95.4, 91.7, s=(140, 8)); pos("cerca2", 106.6, 91.7, s=(140, 8)); pos("cerca2", 114, 91.7, s=(140, 8))
# FUNDIÇÃO
fundo(4, [("tanque0", 45), ("tanque1", 47.4), ("fab6", 52.6), ("fab0", 67.6), ("tanque1", 73), ("tanque0", 75.4)]); [pos(n, x, y) for n, x, y in (("maq6", 47.6, 23.2), ("maq5", 72.4, 23.2), ("mec0", 50.8, 23.4), ("boil4", 69.2, 23.4))]
[lamp(1, x, y) for x, y in ((55.6, 23.4), (64.4, 23.4))]; solido(44, 8.2, 1.8, 14); solido(74.2, 8.2, 1.8, 14)
for y in (10, 15, 20): LUZ.append([round(44.9 * T), y * T, 190, 0xff7a28]); LUZ.append([round(75.1 * T), y * T, 190, 0xff7a28])
# telhados: chaminés, tanques, canos e engrenagens paradas (assadas no chão, já escurecidas)
TV = []; q = np.random.RandomState(5); C = ["tel0", "tel0", "tel1", "tel4", "tel5", "boil0", "boil3", "boil4", "cald1", "cald2", "eng7", "eng0", "canoH", "valv", "tanque1", "caixa0", "tel3"]
for _ in range(2600):
    n = C[q.randint(len(C))]; im = IMG[n]; w, h = im.size; x, y = q.randint(8, PW - w - 8), q.randint(8, PH - h - 48)
    if not (fora & ~par & ~bd & ~j30)[y + h // 2:y + h + 3, x:x + w].all() or WK[max(0, y - 6):y + h, x:x + w].any() or par[y:y + h, x:x + w].any() or any(abs(x - a) < 118 and abs(y - b) < 92 for a, b in TV): continue
    TV.append((x, y)); a = np.array(im); k = a[..., 3] > 0; kk = np.roll(np.pad(k, ((0, 10), (0, 12))), (5, 7), (0, 1)); s4 = (slice(y, min(PH, y + h + 10)), slice(x, min(PW, x + w + 12))); kk = kk[:s4[0].stop - y, :s4[1].stop - x]; M[s4][kk] *= .6; v = float(np.clip(1.02 - max(0, dist[y + h // 2, x + w // 2] - 40) / 330, .3, .8)); sh_ = np.zeros((h, w), np.uint8); s2 = (slice(y, y + h), slice(x, x + w)); s3 = (slice(y + h - 9, y + h + 5), slice(x + 4, min(PW, x + w + 8)));  M[s2][k] = a[..., :3][k] * v
    n == "tel0" and VT.append([x + w // 2, y + 4])
# engrenagens giratórias nas paredes, vapor e luz das janelas
def gira(n, x, y, v, e=1.): GIRA.append([n, round(x * T), round(y * T), v, e])
[gira(*q) for q in (("eng2", 60, 2.6, .5, 1.5), ("eng1", 57.6, 1.6, -.6, .9), ("eng3", 62.6, 1.7, -.6, .9), ("eng6", 13.2, 28.6, .8), ("eng4", 15, 29.2, -1), ("eng2", 33.8, 28.4, .5), ("eng7", 95.6, 28.5, .6), ("eng5", 104.9, 28.6, -.7), ("eng8", 53.2, 28.6, .5), ("eng8", 66.8, 28.6, -.5), ("eng2", 15.4, 64.5, .5))]
VAPOR = [[round(x * T), round(y * T), k] for x, y, k in ((19, 44.8, 1), (31, 45, 1), (91, 45, 1), (110, 45.2, 1), (60, 62, 1), (49, 81, 1), (71, 81, 1), (19, 60, 1), (101, 61, 1), (89, 80, 1), (12, 79.8, 1), (29, 79.8, 1), (48.4, 45, 1), (71.6, 45, 1), (47.8, 13, 1), (72.2, 13, 1))]
bu = SH["L4"].crop((8 * 48, 4 * 48, 10 * 48, 6 * 48)).crop((14, 14, 82, 82)); g = np.zeros((68, 68), bool); yy, xx = np.mgrid[0:68, 0:68]; g = np.hypot(xx - 34, yy - 34) < 33
for x, y, _ in VAPOR:                                                      # bueiros
    a = np.array(bu)[..., :3].astype(np.float32); s = (slice(y - 34, y + 34), slice(x - 34, x + 34)); M[s][g] = a[g] * (1.02, .94, .86)
S = cv2.GaussianBlur(SOMB, (0, 0), 1.1).astype(np.float32) / 255; C = cv2.GaussianBlur(CONT, (0, 0), 2.2).astype(np.float32) / 255; S = np.maximum(S * .54, C * .58); S[~WK | LAVA | CEU] = 0; M *= (1 - S)[..., None]
M = np.clip(M * (1.03, 1., .97), 0, 255).astype(np.uint8)
# ── 8 blocos a mais em cima (os prédios da Fundição não cabiam) ──
DY = 8; pad = M[7 * T:15 * T].copy(); pad[:, 40 * T:80 * T] = pad[:, 0:40 * T][:, ::-1]; M = np.concatenate([pad, M]); H += DY; PH += DY * T; dy = DY * T
R = {k: (x, y + DY, w, h) for k, (x, y, w, h) in R.items()}; COR = [(x, y + DY, w, h) for x, y, w, h in COR]
for o in O: o[2] += dy; o[5] += dy
for l in (SOL, LUZ, VAPOR, VT): 
    for o in l: o[1] += dy
for o in GIRA: o[2] += dy
JAN = [(x, y + dy) for x, y in JAN]
# ── interiores: faixa preta abaixo da cidade, com seis lugares para explorar ──
IH = 26; IY = H + 7; M = np.concatenate([M, np.zeros((IH * T, PW, 3), np.uint8)]); H += IH; PH += IH * T
A4 = [op(n) for n in ("Auto-tile-A4-Walls-1.png", "Auto-tile-A4-walls-2.png", "Auto-tile-A4-walls-3.png")]; PISO = lambda s, r_, c, cor, k=1.: tinta(a2(s, r_, c), cor, k)
LIG = []; INT = {}; SOMI = np.zeros((IH * T, PW), np.uint8)
def tinta2(t, cor): return np.clip(t / t.mean() * np.array(cor, np.float32), 0, 255)
def interior(id_, nome, x, w, h, piso, par_, cor_par, itens, luzes, porta=None):
    y = IY; R[id_] = (x, y, w, h); NOME[id_] = nome; X0, Y0, X1, Y1 = x * T, y * T, (x + w) * T, (y + h) * T; g = M[Y0 - 3 * T:Y0, X0:X1]
    hh, ww = g.shape[:2]; tw = par_.crop((0, 0, 96, 96)); t = np.array(tw.convert("RGB")).astype(np.float32); t = np.tile(t, (1, ww // 96 + 1, 1))[:96, :ww]; t = np.clip(t / t.mean() * np.array(cor_par), 0, 255); g[:] = (t * np.linspace(.66, 1.02, hh)[:, None, None]).clip(0, 255)
    g[:7] = (62, 42, 34); g[7:9] = (34, 22, 20); g[-9:] = (70, 48, 38); g[-9] = (132, 94, 66); g[-1] = (24, 16, 16)
    f = np.tile(np.array(piso.convert("RGB")).astype(np.float32), (h * T // piso.height + 1, w * T // piso.width + 1, 1))[:h * T, :w * T]; q = np.random.RandomState(x); n = cv2.resize(q.rand(h + 2, w + 2).astype(np.float32), (w * T, h * T), interpolation=cv2.INTER_CUBIC); f *= (.86 + .24 * n)[..., None]
    f[:22] *= np.linspace(.6, 1, 22)[:, None, None]; f[:, :12] *= np.linspace(.62, 1, 12)[None, :, None]; f[:, -12:] *= np.linspace(1, .62, 12)[None, :, None]; M[Y0:Y1, X0:X1] = f.clip(0, 255)
    for a, b, c, d in ((X0 - 12, Y0 - 3 * T - 10, X0, Y1 + 12), (X1, Y0 - 3 * T - 10, X1 + 12, Y1 + 12), (X0 - 12, Y0 - 3 * T - 10, X1 + 12, Y0 - 3 * T), (X0 - 12, Y1, X1 + 12, Y1 + 12)): M[b:d, a:c] = (58, 40, 34); M[b:b + 2, a:c] = (112, 78, 56); M[b:d, a:a + 2] = (92, 64, 48); M[d - 2:d, a:c] = (26, 18, 18)
    px = (x + w / 2) * T; a, b = int(px - 34), int(px + 34); M[Y1:Y1 + 12, a:b] = (150, 118, 84); k = np.linspace(0, .5, 46)[:, None, None]; z = M[Y1 - 46:Y1, a - 4:b + 4]; z[:] = (z + (np.array((255, 206, 130)) - z) * k * .55).clip(0, 255).astype(np.uint8); m = M[Y1 - 20:Y1 - 2, a + 4:b - 4]; m[:] = (108, 52, 40); m[:2] = m[-2:] = (190, 140, 78); m[:, :2] = m[:, -2:] = (190, 140, 78)
    for n, ix, iy, *o in itens:
        o = o[0] if o else {}; im = IMG[n]; X, Y = round((x + ix) * T), round((y + iy) * T); par__ = iy <= 0; O.append([n, X, Y, o.get("fl", 0), 0, Y if not par__ else Y0 - 1000]); s_ = o.get("s", None if not par__ else False)
        if s_ is None: s_ = (round(im.width * .9), max(12, min(34, round(im.height * .3))))
        if s_: SOL.append([X - s_[0] // 2, Y - s_[1], s_[0], s_[1]])
        if not par__ and o.get("sm", 1): SI.append((im, X, Y))
    for lx, ly, rr, c in luzes: LUZ.append([round((x + lx) * T), round((y + ly) * T), rr, c])
    INT[id_] = [round(px), Y1 - 26, round(px), Y1 - 8]
SI = []; L_ = lambda i, r_, c: A4[i].crop((c * 96, r_ * 240 + 144, c * 96 + 96, r_ * 240 + 240)); P_ = lambda s, r_, c: Image.fromarray(np.array(A2[s].crop((c * 96 + 24, r_ * 144 + 72, c * 96 + 72, r_ * 144 + 120)).convert("RGB")))
Q = 0xffc27a
interior("i_dan", "Casa do Dan", 3, 15, 9, P_(3, 2, 4), L_(0, 0, 5), (120, 84, 58), [("mb:cama", 2, 3.4), ("mb:mesa_lateral", 3.7, 1.5), ("mb:vela_ouro", 3.7, .75, {"s": False, "sm": 0}), ("mb:estante_peq", 6.2, 1.2), ("mb:quadro_montanha", 9.4, -1), ("painel1", 12.2, 1.5), ("mb:mesa_longa", 4.6, 6.4), ("mec0", 4.1, 5.7, {"s": False, "sm": 0}), ("mb:cad_verd_costas", 4.6, 7.6), ("caixa0", 13.8, 4.2), ("mec1", 13.4, 7.6), ("mb:lareira", 9.4, 1.3), ("eng4", 14, -1.1)], [(3.7, .2, 120, Q), (9.4, .9, 190, 0xff9a40), (12, 5, 150, Q)])
interior("i_relojoeiro", "Relojoaria", 22, 16, 9, P_(2, 0, 2), L_(1, 0, 4), (112, 72, 50), [("mb:relogio_pe", 1.2, 1.3), ("mb:relogio_pe", 2.6, 1.3), ("relp0", 5, -.9), ("relp1", 8, -.7), ("relp2", 11, -.9), ("mb:relogio_pe", 13.4, 1.3), ("mb:relogio_pe", 14.8, 1.3), ("mb:balcao_longo", 8, 4.4), ("mb:relogio_mesa", 6.7, 3.75, {"s": False, "sm": 0}), ("mb:relogio_mesa", 9.6, 3.75, {"s": False, "sm": 0}), ("mb:armario_vidro", 5, 1.4), ("mb:armario_vidro", 11, 1.4), ("mb:sofa_verde", 2.6, 7.2), ("mb:planta_verde", 14.8, 7.6), ("mec3", 13, 5.4)], [(8, 1.2, 210, Q), (2, 5, 150, Q), (14, 5, 150, Q)])
interior("i_torre", "Mecanismo da Torre", 42, 16, 10, P_(3, 1, 3), L_(0, 1, 6), (110, 84, 66), [("mec4", 2.2, 1.7), ("prensa", 5, 1.6), ("cx0", 8, -.7), ("prensa", 11, 1.6), ("mec5", 13.8, 1.7), ("eng1", 2.6, -1), ("eng3", 13.4, -1), ("maq5", 3, 6.6), ("maq0", 13, 6.6), ("cald1", 1.1, 9), ("cald3", 14.9, 9), ("maq1", 8, 4.4)], [(8, .6, 220, 0xffb050), (3, 6, 150, Q), (13, 6, 150, Q)])
interior("i_caldeiras", "Sala das Caldeiras", 62, 16, 10, P_(3, 1, 2), L_(0, 0, 3), (92, 74, 68), [("tanque0", 1.6, 1.9), ("tanque1", 4.2, 1.9), ("caldT", 6.8, 1.9), ("tanque0", 9.4, 1.9), ("tanque1", 12, 1.9), ("tanque0", 14.5, 1.9), ("boil4", 2, 6.4), ("boil5", 14, 6.4), ("maq3", 8, 5.6), ("mq5", 1.2, 9.2), ("caixa2", 14.8, 9.2)], [(1.6, 1.4, 170, 0xff7a2c), (6.8, 1.4, 170, 0xff7a2c), (12, 1.4, 170, 0xff7a2c), (8, 6, 140, 0xff9a40)])
interior("i_oficina", "Oficina de Montagem", 82, 17, 10, P_(2, 1, 2), L_(1, 1, 7), (100, 96, 96), [("painel0", 2.2, 1.6), ("painel2", 5.4, 1.6), ("cx1", 8.6, -.7), ("painel3", 11.6, 1.6), ("painel4", 14.8, 1.6), ("garra0", 7, 4.4, {"s": (40, 14)}), ("garra1", 10.4, 4.4, {"s": (40, 14)}), ("maq6", 2.4, 6.6), ("maq2", 14.4, 6.6), ("caixa0", 1.2, 9.3), ("caixa1", 2.8, 9.3), ("maq4", 8.6, 7.1)], [(8.5, .6, 200, 0xbfe0ff), (2.4, 5, 150, Q), (14.4, 5, 150, Q)])
interior("i_armazem", "Armazém do Porto", 103, 14, 9, P_(1, 2, 7), L_(0, 2, 5), (108, 82, 62), [("caixa0", 1.2, 1.5), ("caixa1", 2.9, 1.5), ("caixa3", 4.5, 1.5), ("caixa2", 12.8, 1.6), ("caixa4", 11.2, 1.5), ("caixa5", 1.3, 3.6), ("caixa0", 12.7, 4), ("caixa1", 12.6, 5.9), ("caixa6", 3, 4.2), ("caixa7", 5.2, 6), ("loco4", 7, -.4, {"s": False}) if 0 else ("eng2", 7, -1), ("lanterna", 3.2, 7.8, {"s": (14, 8)}), ("caixa3", 1.4, 7.6)], [(3.2, 7.2, 150, Q), (10.6, 2.6, 150, Q), (7, 1, 120, Q)])
off = (H - IH) * T; CONT = np.zeros((PH, PW), np.uint8); SOMB = np.zeros((PH, PW), np.uint8)
for im, X, Y in SI: sombra(im, X, Y, .9)
S = np.maximum(cv2.GaussianBlur(SOMB[off:], (0, 0), 1.1) / 255. * .44, cv2.GaussianBlur(CONT[off:], (0, 0), 2.2) / 255. * .5); dentro = np.zeros((IH * T, PW), bool)
for k, (x, y, w, h) in R.items(): k.startswith("i_") and dentro.__setitem__((slice(y * T - off, (y + h) * T - off), slice(x * T, (x + w) * T)), True)
S[~dentro] = 0; M[off:] = (M[off:] * (1 - S)[..., None]).astype(np.uint8)
def base_de(n, x0): o = next(o for o in O if o[0] == n and abs(o[1] - x0 * T) < 40); return o[1], o[2]
PORTAS = [[id_, base_de(n, x0)[0] + dx, base_de(n, x0)[1]] for id_, n, x0, dx in (("i_dan", "casa8", 108.6, 41), ("i_relojoeiro", "casa0", 88.2, 0), ("i_torre", "torre2", 60, -4), ("i_caldeiras", "fab1", 9.4, -94), ("i_oficina", "gal2", 100.4, -48), ("i_armazem", "gal6", 28.4, -39))]
# ── gravação ──
json_kw = dict(separators=(",", ":")); chunks = []
for f in os.listdir(OUT): f.startswith("ci-") and os.remove(os.path.join(OUT, f))
for y in range(0, PH, 512):
    for x in range(0, PW, 512): c = M[y:y + 512, x:x + 512]; Image.fromarray(c).quantize(200, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(f"{OUT}/ci-{x // 512}-{y // 512}.png"); chunks.append(f"{x // 512},{y // 512}")
usa = {o[0] for o in O} | {g[0] for g in GIRA} | {f"vap{i}" for i in range(4)} | {"garraC", "dirigN", "dirigV", "portao0", "portao1", "valv", "mano", "eng0", "cald1"}
usa = {n for n in usa if not n.startswith("mb:")}; L = sorted(usa, key=lambda n: -HD[n][0].height); pgs = []; pg = None
for n in L:
    im = HD[n][0]; w, h = im.width + 2, im.height + 2
    for pg in pgs + [None]:
        if pg is None: pg = {"im": Image.new("RGBA", (2048, 2048)), "x": 0, "y": 0, "rh": 0, "fr": {}}; pgs.append(pg)
        if pg["x"] + w > 2048:
            if pg["y"] + pg["rh"] + h > 2048: continue
            pg["y"] += pg["rh"]; pg["x"] = 0; pg["rh"] = 0
        if pg["y"] + h > 2048: continue
        pg["im"].paste(im, (pg["x"] + 1, pg["y"] + 1)); pg["fr"][n] = {"frame": {"x": pg["x"] + 1, "y": pg["y"] + 1, "w": im.width, "h": im.height}}; pg["x"] += w; pg["rh"] = max(pg["rh"], h); break
FR = {}
for i, pg in enumerate(pgs): im = pg["im"].crop((0, 0, 2048, pg["y"] + pg["rh"])); im.quantize(256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(f"{OUT}/ci-p{i}.png"); json.dump({"frames": pg["fr"], "meta": {"image": f"ci-p{i}.png", "size": {"w": im.width, "h": im.height}, "scale": "1"}}, open(f"{OUT}/ci-p{i}.json", "w"), **json_kw); FR |= {n: i for n in pg["fr"]}
json.dump({"chunk": 512, "chunks": chunks, "pages": len(pgs)}, open(f"{OUT}/ci-meta.json", "w"), **json_kw)
D = {"world": {"cols": W, "rows": H}, "rooms": {k: {"id": k, "name": NOME[k], "rect": dict(zip("xywh", v))} for k, v in R.items()}, "corr": [dict(zip("xywh", c)) for c in COR], "pg": FR, "sc": {n: round(HD[n][1], 4) for n in FR}, "int": INT, "portas": PORTAS, "city": H - IH, "o": O, "sol": SOL, "luz": LUZ, "vap": VAPOR, "vt": VT, "gira": GIRA, "jan": JAN}
open("scripts/source/industrial-data.js", "w", encoding="utf-8").write("/* gerado por scripts/build_industrial.py — não editar à mão */\nconst __IC = " + json.dumps(D, ensure_ascii=False, **json_kw) + ";\n")
for n, a in (("oculos", "oculos"), ("bolso", "relogio"), ("coracao", "caldeira")): im = HD[n][0].copy(); k = 30 / max(im.size); im = escala(im, k); t = Image.new("RGBA", (32, 32)); t.paste(im, ((32 - im.width) // 2, (32 - im.height) // 2)); t.save(f"{OUT}/icon-{a}.png")
# prévia completa
pv = Image.fromarray(M).convert("RGBA")
for n, x, y, fl, f, dp in sorted(O, key=lambda o: o[5]): im = IMG[n]; pv.alpha_composite(im, (x - im.width // 2, max(0, y - im.height)))
for n, x, y, v, e in GIRA: im = IMG[n]; pv.alpha_composite(im, (x - im.width // 2, y - im.height // 2))
pv.convert("RGB").save("/tmp/city/mapa.png"); print("peças", len(O), "páginas", len(pgs), "KB", sum(os.path.getsize(f"{OUT}/{f}") for f in os.listdir(OUT)) // 1024)
