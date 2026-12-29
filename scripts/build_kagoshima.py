#!/usr/bin/env python3
"""Kagoshima (p216.422): monta a cidade feudal a partir do pacote "Japanese Feudal city" comprado pelo Rafael (o pacote original NÃO vai para o repositório).
Tudo em escala 1:1 (48 px por célula do pacote), sem ampliar nem reduzir. Uso: KAGO_PACK=/pasta/dos/png python3 -I scripts/build_kagoshima.py
Saída: assets/pixel-art/kagoshima/{kg-X-Y.png (chão, 512 px), kg-p<n>.png/json (peças), kg-mapa.png (minimapa), kg-agua-*} e scripts/source/kagoshima-data.js"""
import json, math, os, random
import cv2, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); PK = os.environ["KAGO_PACK"]; OUT = "assets/pixel-art/kagoshima"; os.makedirs(OUT, exist_ok=True)
G, W, HC, H = 48, 90, 72, 94; PW, PH = W * G, H * G; rnd = random.Random(4)
B = [None] + [Image.open(f"{PK}/tile-B-0{i}.png").convert("RGBA") for i in range(1, 6)]
A2 = [Image.open(f"{PK}/{n}").convert("RGBA") for n in ("Tile_A2 (2).png", "Tile_A2-1 (2).png", "Tile_A2-2.png", "Tile_A2-3.png")]; A4 = [Image.open(f"{PK}/Auto-tile-A4-{n}.png").convert("RGBA") for n in ("Walls-1", "walls-2", "walls-3", "walls-5")]
c = lambda s, x, y, w, h: B[s].crop((round(x * G), round(y * G), round((x + w) * G), round((y + h) * G)))
a2 = lambda s, r, k: A2[s].crop((k * 96 + 24, r * 144 + 72, k * 96 + 72, r * 144 + 120)); par4 = lambda s, r, k: A4[s].crop((k * 96, r * 240 + 144, k * 96 + 96, r * 240 + 240))
YY, XX = np.mgrid[0:PH, 0:PW].astype(np.int32)
def low(sc, seed): q = np.random.RandomState(seed).rand(PH // sc + 3, PW // sc + 3).astype(np.float32); return cv2.resize(q, (PW, PH), interpolation=cv2.INTER_CUBIC)
N1, N2, N3 = low(110, 1), low(26, 2), low(6, 3)
def lad(im): a = np.array(im.convert("RGB")); h, w = a.shape[:2]; return np.tile(a, (PH // h + 1, PW // w + 1, 1))[:PH, :PW]
def tom(im, cor, k=1.): a = np.array(im.convert("RGB")).astype(np.float32); l = a.mean(2, keepdims=True); return Image.fromarray(np.clip((l / l.mean()) ** k * np.array(cor, np.float32), 0, 255).astype(np.uint8))
def sat(im, s, v=1.): a = np.array(im.convert("RGB")).astype(np.float32); l = a.mean(2, keepdims=True); return Image.fromarray(np.clip((l + (a - l) * s) * v, 0, 255).astype(np.uint8))
TX = {"grama": c(4, 0, 14, 1, 1), "rua": c(1, 12, 14, 4, 2), "laje": sat(c(5, 4, 5, 2, 1), .55, .98), "placa": sat(c(5, 4, .5, 1, 1), .5, .97), "cinza": c(5, 1, 9.7, 2, 1), "lajmus": c(5, 6.5, 8, 1, 2), "musgo": sat(c(5, 1, 1, 2, 1), .8, 1.02), "terra": c(4, 9, 11, 1, .6),
      "seixo": c(4, 1, 10.1, 1, .8), "areia": sat(a2(1, 1, 3), .3, .9), "negra": a2(1, 3, 2), "agua": tom(c(4, 7, 8, 1, 1), (74, 122, 160), 1.5), "tabua": c(5, 8.05, 2.2, 3.9, 1.35), "tatami": tom(a2(0, 1, 1), (190, 176, 118), .8), "assoa": sat(a2(0, 0, 4), .8, .92), "assoc": sat(a2(0, 0, 1), .75, .82), "pedra": a2(0, 2, 6), "velho": a2(1, 2, 6)}
T_ = {}
def tx(n):
    if n not in T_: T_[n] = lad(TX[n])
    return T_[n]
M = tx("grama").copy(); PISO = np.zeros((H, W), np.uint8)                      # PISO: cor do minimapa e som dos passos (1 pedra, 2 terra, 3 madeira, 4 água)
def ret(x, y, w, h): m = np.zeros((PH, PW), bool); m[max(0, round(y * G)):round((y + h) * G), max(0, round(x * G)):round((x + w) * G)] = True; return m
def uniao(L): m = np.zeros((PH, PW), bool); [m.__setitem__((slice(max(0, round(y * G)), round((y + h) * G)), slice(max(0, round(x * G)), round((x + w) * G))), True) for x, y, w, h in L]; return m
def org(m, f=16, r=.42): return (cv2.blur(m.astype(np.float32), (f * 2 + 1,) * 2) + (N2 - .5) * r + (N3 - .5) * .22) > .5   # contorno irregular, de mato e terra
def zona(n, m, borda=None):
    M[m] = tx(n)[m]
    if borda == "meio":                                                      # meio-fio de pedra clara com contorno
        k = cv2.erode(m.astype(np.uint8), np.ones((13, 13), np.uint8)) > 0; b = m & ~k; M[b] = (np.array((168, 166, 156)) * (.92 + .14 * N2[b])[:, None]).astype(np.uint8); g = b & (((XX + YY) % 46) < 2); M[g] = (112, 114, 112)
        e = m & ~(cv2.erode(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0); M[e] = (78, 82, 86); i = b & (cv2.dilate(k.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0); M[i] = (120, 122, 122)
    elif borda == "mato": e = cv2.dilate(m.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & ~m; M[e] = (M[e] * .78).astype(np.uint8)
def piso(v, x, y, w, h): PISO[int(y):math.ceil(y + h), int(x):math.ceil(x + w)] = v
# ── setores (células) ──
SET = {"comercial": ("Rua do Mercado", 31, 38, 32, 33), "residencial": ("Bairro das Lanternas", 1, 38, 30, 33), "canais": ("Canais de Kagoshima", 1, 27, 52, 11), "religioso": ("Santuário do Monte", 1, 1, 52, 26), "antigo": ("Bairro Antigo", 63, 36, 26, 35), "margem": ("Margem dos Salgueiros", 53, 26, 36, 10), "tengu": ("Domínio do Tengu", 53, 1, 36, 25)}
AG = [(0, 34, 26, 4), (24, 32, 34, 6), (56, 33, 34, 4), (28, 37, 3, 17), (26, 52, 5, 3), (26, 54, 3, 18), (62, 36, 3, 19), (62, 53, 5, 3), (64, 55, 3, 17), (50, 0, 3, 33), (52, 24, 38, 3)]
LAGO = [(7, 19, 6, 3), (12, 56, 5, 3)]
agua_c = np.zeros((HC, W), bool)
for x, y, w, h in AG + LAGO: agua_c[y:y + h, x:x + w] = True
AGP = np.zeros((PH, PW), bool); AGP[:HC * G] = np.repeat(np.repeat(agua_c, G, 0), G, 1)
# ── chão ──
def caminho(L, n="terra"): m = org(uniao(L)) & ~AGP; zona(n, m, "mato"); [piso(2, *q) for q in L]
def rua(L, n="rua", b="meio"): zona(n, uniao(L) & ~AGP, b); [piso(1, *q) for q in L]
def SUJO(L, n, t):                                                             # musgo entre as pedras: pega primeiro as juntas escuras
    m = uniao(L) & ~AGP; l = M.mean(2); v = N1 * .6 + N2 * .5 - t; j = m & (v > -.06) & (l < 142 + 40 * (v > .04)) ; M[j] = np.clip(M[j] * .52 + np.array((70, 102, 48)) * .48, 0, 255).astype(np.uint8); e = m & (v > .02) & (N3 > .58); M[e] = (M[e] * .7 + np.array((92, 128, 58)) * .3).astype(np.uint8)
# comercial
rua([(31, 38, 31, 33)], "rua", None); rua([(31, 38, 31, 2.6), (32, 65, 30, .01)], "laje"); rua([(34, 45.2, 26, 8.4)], "placa"); rua([(44.5, 40.6, 5, 30)], "laje"); SUJO([(31, 41, 31, 30)], "seixo", .86)
# residencial
caminho([(1.5, 44.2, 26.5, 2), (1.5, 52, 24.5, 2.2), (1.5, 63.2, 24.5, 2.4), (8.8, 44, 2, 20), (19.8, 44, 2, 21), (1.5, 44, 2, 21), (13, 38.4, 1.8, 6), (3, 38.6, 25, 1.4)]); rua([(3.2, 57.6, 6, 6)], "seixo", None); rua([(22.6, 44.2, 5.4, 2)], "rua", None)
# canais: cais do norte
rua([(1, 28.6, 49, 5.6)], "laje", "meio"); rua([(44.5, 27.4, 5, 5)], "rua", None); SUJO([(1, 28, 49, 6)], "lajmus", .84)
# santuário
rua([(22, 14.6, 5, 14)], "laje"); rua([(18, 2, 13, 11.6)], "placa"); zona("areia", ret(33, 17.4, 11, 7), "meio"); caminho([(5, 13.9 + 1.4, 40, 1.6), (4, 25, 40, 1.8), (8, 3, 11, 1.8), (30, 6, 18, 1.8), (45.6, 3, 2, 9)]); rua([(3.4, 5, 9.6, 7)], "seixo", None)
# antigo
rua([(67, 37, 22, 35), (65, 37, 3, 16), ], "musgo", None); m = org(uniao([(70, 48, 5, 4), (80, 40, 8, 5), (68, 58, 6, 4), (83, 56, 6, 6), (76, 67, 8, 3), (74, 61, 3, 4)])) & ~AGP; zona("grama", m, "mato"); SUJO([(65, 37, 24, 35)], "grama", .8)
# margem norte e domínio do Tengu
zona("musgo", org(uniao([(54, 28.2, 34, 3.2), (69, 27, 4, 7), (69, 14, 4, 11), (56, 16, 32, 4)])) & ~AGP, "mato"); piso(1, 54, 28, 35, 3); zona("negra", org(uniao([(57, 3, 30, 11.4)]), 22) & ~AGP, "mato"); piso(1, 55, 3, 33, 18)
M = np.clip(M * (np.round((.9 + .2 * N1) * 24) / 24)[..., None], 0, 255).astype(np.uint8)
# corrupção no chão: manchas escuras violeta em volta do domínio e no bairro antigo
COR = np.clip(np.maximum.reduce([1 - np.hypot(XX - x * G, YY - y * G) / G / r for x, y, r in ((56, 9, 5), (87, 8, 5), (71, 1, 4), (85, 44, 4), (70, 60, 3.4), (86, 66, 4), (77, 50, 2.6), (60, 19, 4), (84, 19, 4))]) * 1.0 + (N2 - .5) * .9 + (N3 - .5) * .3, 0, 1)
k_ = np.round(np.clip(COR * 1.4, 0, .5) * 8) / 8; k_[AGP] = 0; M = (M * (1 - k_[..., None]) + np.array((52, 26, 66)) * k_[..., None]).astype(np.uint8)
def broto(X, Y):                                                               # pezinho de verdura: folhas em leque, luz em cima e sombra no chão
    for d, k, cor in ((1, (-3, -2, -1, 0, 1, 2, 3, 4), (46, 30, 22)), (0, (-3, 3), (58, 98, 48)), (-1, (-4, -3, -2, 0, 2, 3, 4), (74, 124, 56)), (-2, (-3, -1, 0, 1, 3), (100, 152, 68)), (-3, (-1, 0, 1), (128, 178, 84)), (-4, (0,), (164, 206, 110)), (0, (0,), (74, 124, 56)), (-1, (-1, 1), (50, 88, 44))):
        for a in k: M[Y + d, X + a] = cor
def horta(x, y, w, h):
    m = ret(x, y, w, h); M[m] = np.clip(tx("terra")[m] * .66, 0, 255).astype(np.uint8); g = m & (YY % 16 < 5); M[g] = (M[g] * .72).astype(np.uint8); [broto(X, Y) for Y in range(round(y * G) + 13, round((y + h) * G) - 1, 16) for X in range(round(x * G) + 8 + (Y // 16 % 2) * 5, round((x + w) * G) - 6, 14) if N3[Y, X] > .2]; e = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & ~m; M[e] = (70, 58, 44)
for q in ((4.4, 46.8, 3.4, 1.7), (11.6, 47.6, 4, 1.2), (21.6, 47, 3, 1.6), (4.2, 66.2, 3.4, 1.5), (11.6, 66.2, 4.4, 1.5), (21, 66.4, 3, 1.4)): horta(*q)
dd = np.hypot((XX - 71 * G) / 1.55, YY - 9 * G) / G                              # selo do Tengu no chão da arena
for a, b, k in ((5.0, 5.16, 1.7), (4.55, 4.62, 1.5), (2.1, 2.2, 1.6)): m = (dd > a) & (dd < b); M[m] = np.clip(M[m] * k + 22, 0, 255).astype(np.uint8)
an = np.arctan2(YY - 9 * G, (XX - 71 * G) / 1.55); m = (dd > 2.2) & (dd < 4.55) & (np.abs(np.sin(an * 4)) < .035 / np.maximum(dd, .1) * 1.6); M[m] = np.clip(M[m] * 1.45 + 16, 0, 255).astype(np.uint8)
# ── muros de arrimo e escadas (alturas) ──
SOL = []                                                                       # [x, y, w, h] em px
def solido(x, y, w, h): SOL.append([round(x * G), round(y * G), round(w * G), round(h * G)])
FACE = np.array(c(4, 12, 6, 4, 1).convert("RGB")); FACE[:9] = FACE[10:19]
def arrimo(x0, x1, y, esc=()):                                                 # degrau de 1 célula de altura voltado para o sul; esc = vãos com escada
    X = x0
    for a, b in sorted(esc) + [(x1, x1)]:
        if a > X:
            s = (slice(y * G, y * G + G), slice(X * G, a * G)); f = np.tile(FACE, (1, (a - X) // 4 + 1, 1))[:, :(a - X) * G]; M[s] = f; M[y * G:y * G + 7, X * G:a * G] = (170, 170, 160); M[y * G + 7:y * G + 9, X * G:a * G] = (70, 74, 78); M[y * G, X * G:a * G] = (206, 206, 196); M[y * G:y * G + 7, X * G:a * G:40] = (110, 112, 110)
            t = (slice(y * G + G, y * G + G + 16), slice(X * G, a * G)); M[t] = (M[t] * .62).astype(np.uint8); solido(X, y + .12, a - X, .84)
        if b > a: escada(a, b, y)
        X = b
def escada(a, b, y):
    x0, x1, y0 = a * G, b * G, y * G - 6
    for i in range(7): yy = y0 + i * 9; k = 1 - i * .035; M[yy:yy + 6, x0:x1] = (np.array((186, 184, 172)) * k * (.95 + .09 * N3[yy:yy + 6, x0:x1, None])).astype(np.uint8); M[yy, x0:x1] = np.array((214, 212, 200)) * k; M[yy + 6:yy + 9, x0:x1] = np.array((104, 104, 104)) * k
    for x in (x0 - 5, x1 - 7): M[y0 - 4:y0 + 66, x:x + 12] = (164, 162, 152); M[y0 - 4:y0 + 66, x:x + 2] = (208, 206, 194); M[y0 - 4:y0 + 66, x + 10:x + 12] = (78, 80, 84); M[y0 + 62:y0 + 66, x:x + 12] = (90, 92, 94); SOL.append([x, y0 + 2, 12, 60])
arrimo(1, 50, 13, [(22, 27), (5, 7)]); arrimo(53, 90, 15, [(69, 73)])
# ── água: parede de pedra na margem norte, lábio claro nas outras, sombra e textura ──
w_ = tx("agua"); M[AGP] = w_[AGP]
PAR = np.array(c(4, 12, 6, 4, 1).convert("RGB"))[8:]; PAR = np.concatenate([PAR, PAR[-8:]])
AGV = AGP.copy()
for y in range(HC):
    for x in range(W):
        if not agua_c[y, x]: continue
        X, Y = x * G, y * G
        if y > 0 and not agua_c[y - 1, x] and (x, y) and not (0 <= x < W and y == 0):
            h = 40; M[Y:Y + h, X:X + G] = (PAR[:h, (x % 4) * G:(x % 4) * G + G] * np.linspace(1, .74, h)[:, None, None]).astype(np.uint8); M[Y:Y + 5, X:X + G] = (172, 172, 162); M[Y, X:X + G] = (210, 210, 200); M[Y + 5:Y + 7, X:X + G] = (64, 70, 76); M[Y + h - 3:Y + h, X:X + G] = (44, 62, 76); M[Y + h:Y + h + 9, X:X + G] = (M[Y + h:Y + h + 9, X:X + G] * .66).astype(np.uint8); M[Y + h + 1:Y + h + 3, X:X + G][:, (np.arange(G) + x * 7) % 19 < 11] = (150, 196, 220); AGV[Y:Y + h, X:X + G] = False
lab = [((0, 1), 9), ((0, -1), 9), ((-1, 0), 9)]
for (dy, dx), e in lab:                                                        # bordas oeste/leste/sul
    b = AGP & ~np.roll(AGP, (dy * e, dx * e), (0, 1)); b[-1] = False; b[:, 0:2] = False; b[:, -2:] = False; b[0:2] = False
    if dx == 1: b[:, :e] = False
    if dx == -1: b[:, -e:] = False
    M[b] = (np.array((160, 160, 150)) * (.92 + .16 * N2[b])[:, None]).astype(np.uint8); o = b & ~np.roll(b, (dy, dx), (0, 1)); g = b & ((XX * abs(dy) + YY * abs(dx)) % 38 < 2); M[g] = (104, 106, 106); i = AGP & ~b & np.roll(b, (dy * 2, dx * 2), (0, 1)); M[i] = (52, 66, 80); AGV &= ~b
    if dx == 1: s = AGV & ~b & np.roll(b, 10, 1); M[s] = (M[s] * .72).astype(np.uint8)
# ── decks e pontes ──
PASSA = np.zeros((PH, PW), bool); MAD = np.zeros((PH, PW), bool)
def deque(x, y, w, h, postes=True):
    x0, y0, x1, y1 = (round(v * G) for v in (x, y, x + w, y + h)); M[y1:y1 + 12, x0 + 5:x1 + 5] = (M[y1:y1 + 12, x0 + 5:x1 + 5] * .55).astype(np.uint8); M[y0:y1, x1:x1 + 6] = (M[y0:y1, x1:x1 + 6] * .6).astype(np.uint8); AGV[y0:y1 + 7, x0:x1] = False
    M[y0:y1, x0:x1] = tx("tabua")[y0:y1, x0:x1]; M[y0:y0 + 2, x0:x1] = (70, 48, 38); M[y1 - 2:y1, x0:x1] = (176, 134, 98); M[y1:y1 + 7, x0:x1] = (92, 64, 48); M[y1 + 5:y1 + 7, x0:x1] = (50, 34, 30); M[y0:y1 + 7, x0:x0 + 2] = (50, 34, 30); M[y0:y1 + 7, x1 - 2:x1] = (50, 34, 30); PASSA[y0:y1 - 4, x0 + 4:x1 - 4] = True; MAD[y0:y1, x0:x1] = True; piso(3, x, y, w, h)
    if postes:
        for px in (x0 + 2, x1 - 14, *([(x0 + x1) // 2 - 6] if w > 3 else [])):
            for py in (y0 - 6, y1 - 12): p = M[py:py + 24, px:px + 12]; p[:] = (112, 78, 56); p[:, :3] = (152, 112, 82); p[:, -2:] = (56, 38, 32); p[:5] = (178, 138, 102); p[5] = (70, 48, 38); p[-1] = (56, 38, 32)
PV = np.array(c(5, 6.13, 1.65, 1.5, 3.33).convert("RGB")); SEG = PV[50:98]                      # ponte de madeira vista de cima (período de 48 px)
def ponteV(xc, y0, y1, w=72):                                                   # norte-sul; w = largura em px
    Y0, Y1 = round(y0 * G), round(y1 * G); s = np.tile(SEG, ((Y1 - Y0) // 48 + 2, 1, 1))[:Y1 - Y0]; esq, mei, dire = s[:, :24], s[:, 24:48], s[:, 48:]; n = w - 48; f = np.concatenate([esq, np.tile(mei, (1, n // 24 + 1, 1))[:, :n], dire], 1); X = round(xc * G) - w // 2
    M[Y0:Y1, X + w:X + w + 12] = (M[Y0:Y1, X + w:X + w + 12] * .55).astype(np.uint8); M[Y1:Y1 + 6, X:X + w] = (M[Y1:Y1 + 6, X:X + w] * .6).astype(np.uint8); M[Y0:Y1, X:X + w] = f; PASSA[Y0 - 10:Y1 + 10, X + 11:X + w - 11] = True; AGV[Y0:Y1, X:X + w] = False; MAD[Y0:Y1, X:X + w] = True
    for xx in (X, X + w - 9): SOL.append([xx, Y0 + 4, 9, Y1 - Y0 - 8])
    piso(3, xc - w / 96, y0, w / 48, y1 - y0)
PH_ = []                                                                        # pontes de pedra leste-oeste: [nome, x, base y]
def ponteH(xc, y): X, Y = round(xc * G) - 96, round((y * G - 96) / 8) * 8; PH_.append((X, Y)); PASSA[Y + 24:Y + 64, X - 4:X + 196] = True; piso(1, xc - 2, y - 1.4, 4, 1)
deque(33, 37.2, 4.6, 1.6); deque(38.4, 36, 1.8, 3); deque(54.6, 36.6, 3.4, 1.8); deque(5, 33.2, 5.4, 2.2); deque(15.4, 33.4, 2, 3); deque(28.4, 31.4, 7, 2.2); deque(80, 36.2, 5, 1.7, True); deque(66.2, 32, 1.8, 2.2)
ponteV(47, 31.6, 38.6, 144); ponteV(14, 33.4, 38.6, 72); ponteV(75.4, 32.6, 37.6, 72); ponteV(71, 23.4, 27.6, 120)
for x, y in ((29.5, 46.6), (27.5, 65.4), (63.5, 46.2), (65.5, 65.6), (51.5, 30.9)): ponteH(x, y)
# ── peças ──
IMG = {}
def limpa(im): a = np.array(im); a[a[..., 3] < 118] = 0; a[a[..., 3] > 0, 3] = 255; return Image.fromarray(a)
def peca(n, s, x, y, w, h, trim=True):
    im = limpa(c(s, x, y, w, h))
    if trim:
        a = np.array(im); k, l, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 0).astype(np.uint8), connectivity=8)
        if k > 2:
            big = 1 + st[1:, 4].argmax()
            for i in range(1, k):
                bx, by, bw, bh, ar = st[i]
                if i != big and ar < st[big, 4] * .08 and (bx == 0 or by == 0 or bx + bw == im.width or by + bh == im.height): a[l == i] = 0
        im = Image.fromarray(a); im = im.crop(im.getbbox())
    IMG[n] = im; return im
SG = {"W1": (0, 0), "W2": (2, 0), "W3": (4, 0), "D1": (6, 0), "S1": (8, 0), "M1": (10, 0), "P1": (0, 2), "P2": (2, 2), "HG": (4, 2), "L1": (6, 2), "L2": (8, 2), "ML": (10, 2), "Q1": (0, 4), "G1": (2, 4), "G2": (4, 4), "D2": (6, 4), "R1": (8, 4), "R2": (10, 4)}
PORTA = {"D1": 48, "D2": 70, "L1": 65}                                          # x da porta dentro do módulo
def modulo(n): return limpa(c(4, *SG[n], 2, 2))
def fila(L, fecha=True):
    o = Image.new("RGBA", (96 * len(L), 96)); [o.alpha_composite(modulo(n), (i * 96, 0)) for i, n in enumerate(L)]
    a = np.array(o)                                                             # fecha as pontas com o contorno do pacote
    for x in (0, a.shape[1] - 1) if fecha else (): m = a[:, x, 3] > 0; a[m, x, :3] = (38, 36, 44)
    return Image.fromarray(a)
def sobrado(cima, baixo, dx=0, sobe=58): u, d = fila(cima) if isinstance(cima, list) else cima, fila(baixo) if isinstance(baixo, list) else baixo; o = Image.new("RGBA", (max(d.width, u.width + dx), d.height + sobe)); o.alpha_composite(u, (dx, 0)); o.alpha_composite(d, (0, sobe)); return o
CASA = {"casaA": ["W1", "D1"], "casaB": ["G1", "D2"], "casaC": ["P1", "P2", "D2"], "casaD": ["Q1", "D2", "G2"], "casaE": ["S1", "D2"], "casaF": ["W2", "W3", "D1"], "casaG": ["G2", "D1"], "loja": ["L1", "L2"], "casaH": ["Q1", "HG", "D2"], "armazem": ["G2", "S1", "D2", "S1"]}
PX = {}
for n, L in CASA.items(): IMG[n] = fila(L); k = next((i for i, q in enumerate(L) if q in PORTA), None); PX[n] = k * 96 + PORTA[L[k]] if k is not None else None
IMG["estalagem"] = sobrado(["P1", "P2"], ["S1", "L1", "L2"], 96, 62); PX["estalagem"] = 96 + 65
cha = limpa(c(5, 0, 8, 6, 1.58)); IMG["cha"] = sobrado(["W2", "W3"], cha, 48, 66); PX["cha"] = 28
telha = c(4, 6, 2, 4, 1.0); faixa = c(4, 6, 2.94, 2, .42); u = Image.new("RGBA", (192, 66)); u.alpha_composite(telha, (0, 0)); u.alpha_composite(faixa.crop((0, 0, 68, 20)), (4, 46)); u.alpha_composite(faixa.crop((0, 0, 68, 20)), (62, 46)); u.alpha_composite(faixa.crop((0, 0, 68, 20)), (120, 46)); IMG["templo"] = sobrado(limpa(u), ["P1", "L1", "P2"], 48, 50); PX["templo"] = 96 + 65
IMG["irmao"] = sobrado(["W3"], ["G1", "L1", "Q1"], 96, 60); PX["irmao"] = 96 + 65
IMG["muroP"] = fila(["R1", "R2"]); IMG["muro"] = fila(["ML", "ML"], False).crop((0, 34, 192, 96)); IMG["muro1"] = fila(["ML"], False).crop((0, 34, 96, 96)); IMG["muroL"] = limpa(c(5, 12, 0, 4, 2)); IMG["portalua"] = limpa(c(5, 10, 14, 2, 2)); IMG["portaoS"] = limpa(c(5, 12, 14, 2, 2))
def ruina(im, seed, porta=None):                                                # casa abandonada: buracos, mofo e telhas caídas (feito sobre a própria peça do pacote)
    a = np.array(im).astype(np.float32); h, w = a.shape[:2]; r = np.random.RandomState(seed); n1 = cv2.resize(r.rand(h // 14 + 2, w // 14 + 2).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); n2 = cv2.resize(r.rand(h // 4 + 2, w // 4 + 2).astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR)
    l = a[..., :3].mean(2, keepdims=True); a[..., :3] = (l + (a[..., :3] - l) * .7) * np.array((.70, .72, .74)); v = (n1 * .7 + n2 * .4) > .74; a[v, :3] = a[v, :3] * .6 + np.array((58, 88, 52)) * .4
    lp = porta if porta is not None else -99; fx = np.arange(w)[None].repeat(h, 0); bu = ((n1 * .75 + n2 * .35) < .27) & (np.abs(fx - lp) > 34) & (a[..., 3] > 0); bu = cv2.morphologyEx(bu.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0; b = (cv2.dilate(bu.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & ~bu & (a[..., 3] > 0); a[bu, :3] = (24, 20, 30); a[b, :3] = (74, 58, 50); q = np.roll(bu, -1, 0) & ~bu & b; a[q, :3] = (120, 98, 80)
    ys = np.arange(h)[:, None]; topo = (ys < 14) & (np.sin(fx * .13 + seed) + n1 * 1.6 > 1.75); a[topo] = 0; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
for n, b, s in (("rA", "casaB", 3), ("rB", "casaC", 5), ("rC", "casaE", 8), ("rD", "casaD", 11), ("rE", "casaG", 14), ("aband", "casaF", 21), ("rM", "muro", 6), ("rP", "muroP", 9)): IMG[n] = ruina(IMG[b], s, PX.get(b)); PX[n] = PX.get(b)
P = {  # nome: (folha, x, y, w, h)
 "barcoT0": (1, 0, 0, 4, 2), "barcoT1": (1, 0, 2, 4, 2), "barcoT2": (1, 0, 4, 4, 2), "barco0": (1, 0, 6, 4, 1), "barco1": (1, 0, 7, 4, 1), "toldo": (1, 4, 0, 2, 2), "remo0": (1, 4, 4, 1, 2), "remo1": (1, 5, 4, 1, 2), "ancora": (1, 7, 3, 1, 1), "dragao0": (1, 0, 8, 2, 1), "dragao1": (1, 0, 9, 2, 1),
 "cercaE": (1, 0, 11, 2, 1), "cercaM": (1, 4, 11, 2, 1), "roda": (1, 8, 8, 2, 2), "cocho": (1, 12, 10, 2, 2), "gancho": (1, 6, 12, 1, 2), "postelamp": (1, 7, 12, 1, 2), "lantV": (1, 15, 12, 1, 1), "lantA": (1, 12, 12, 1, 1), "lantH": (1, 14, 12, 1, 1), "tanque": (1, 14, 13, 1, 1), "vasoP": (1, 15, 13, 1, 1), "jun0": (1, 8, 15, 1, .84), "jun1": (1, 9, 15, 1, .84), "planta0": (1, 10, 14, 1, .74), "planta1": (1, 11, 14, 1, 1), "pilha": (1, 10, 13, 1, 1), "incenso": (1, 13, 13, 1, 1), "marco": (1, 12, 13, 1, 1),
 "lpA": (2, 4, 2, 1, 2), "lpB": (2, 5, 2, 1, 2), "lpC": (2, 6, 2, 1, 2), "lpD": (2, 4, 4, 1, 2), "lsA": (2, 2, 4, 1, 2), "lsB": (2, 3, 4, 1, 2), "lsC": (2, 6, 4, 1, 2), "lsD": (2, 7, 0, 1, 2), "bancoP": (2, 8, 0, 2, 2), "bancoQ": (2, 10, 0, 2, 2), "bancoR": (2, 4, 7, 2, 1), "bonsaiA": (2, 12, 2, 1, 1.12), "bonsaiB": (2, 15, 2, 1, 1.12), "bonsaiC": (2, 13, 7, 1, 1), "bonsaiD": (2, 15, 7, 1, 1), "bonsaiE": (2, 7, 13, 1, 1), "estela0": (2, 14, 2, 1, 1.12), "estela1": (2, 12, 6.4, 1, 1.6), "estela2": (2, 14, 6.8, 1, 1.2), "cercaR": (2, 14, 5, 2, 1), "cercaB": (2, 12, 8, 2, 1), "arcoL": (2, 2, 8, 2, 2), "rochas": (2, 4, 13, 2, 1), "lsG": (2, 7, 14, 1, 2), "lpG": (2, 6, 13, 1, 2), "bacia": (2, 4, 14, 2, 1), "vicos": (2, 3, 12, 1, 1),
 "baulA": (3, 2, 0, 2, 2), "cestos": (3, 4, 2, 2, 2), "caixN": (3, 8, 2, 2, 2), "cestT": (3, 0, 4, 2, 2), "caixP": (3, 2, 4, 2, 2), "porce": (3, 8, 4, 2, 2), "est0": (3, 10, 2, 2, 2), "est1": (3, 12, 2, 2, 2), "est2": (3, 14, 2, 2, 2), "est3": (3, 10, 6, 2, 2), "est4": (3, 12, 6, 2, 2), "est5": (3, 14, 6, 2, 2), "est6": (3, 8, 10, 2, 2), "est7": (3, 10, 9.8, 2, 2.2), "est8": (3, 12, 10, 2, 2), "barrA": (3, 10, 4, 1, 1), "tina": (3, 11, 4, 1, 1), "vasoA": (3, 12, 4, 1, 1), "vasoB": (3, 13, 4, 1, 1), "vasoC": (3, 10, 5, 1, 1), "rede0": (3, 2, 12, 2, 2), "rede1": (3, 4, 12, 2, 2), "saco0": (3, 14, 12, 1, 1), "saco1": (3, 14, 14, 1, 1), "saco2": (3, 15, 14, 1, 1), "barrB": (3, 15, 12, 1, 1), "barrC": (3, 0, 12.6, 1, 1.4), "mascara": (3, 8, 9, 1, 1), "sake": (3, 9, 8.5, 1, 1.2), "presA": (3, 4, 6.5, 1, 1), "presB": (3, 5, 6.5, 1, 1), "presC": (3, 6, 8, 1, 1), "tecidos": (3, 3, 14.3, 1, 1.7), "cadeira": (3, 8, 12.4, 1, 1.6), "banq": (3, 10, 13, 1, 1), "mesaP": (3, 12, 13, 1, 1), "mesaG": (3, 10, 14.3, 2, 1.7), "mesaL": (3, 12, 14, 2, 2), "caixG": (3, 14, 10.6, 1, 1.4), "caixF": (3, 15, 10.5, 1, 1.5), "ferram": (3, 6, 14.3, 1, 1.7), "armario": (3, 0, 14.3, 1, 1.7), "balanca": (3, 14, 8.3, 1, 1.5), "xicara": (3, 6, 13, 1, 1), "tina2": (3, 6, 10, 1, 1), "tina3": (3, 7, 10, 1, 1), "vplA": (3, 9, 12, 1, 1), "vplB": (3, 11, 12, 1, 1), "vplC": (3, 13, 5, 1, 1),
 "cercaBa": (4, 0, 12, 2, 1), "arvB": (4, 12, 14, 2, 2), "arvC": (4, 14, 14, 2, 2), "pinho": (4, 15, 13, 1, 1), "placaE": (4, 12, 3, 1, 1), "bandS": (4, 15, 3, 1, 1), "bandE": (4, 13, 4, 1, 1), "bandC": (4, 6, 12, 1, 2), "placaC": (4, 10, 12, 1, 1), "bandV": (4, 14, 12, 1, 1), "caixH": (4, 10, 13, 1, 1), "caixI": (4, 11, 13, 1, 1), "caixJ": (4, 12, 13, 1, 1), "bancoM": (4, 13, 8.2, 1, .7), "balde0": (4, 12, 9, 1, 1), "balde1": (4, 13, 9, 1, 1), "flA": (4, 15, 2, 1, 1), "flB": (4, 14, 2, 1, 1), "flC": (4, 14, 10, 1, 1), "flD": (4, 14, 9, 1, 1), "flE": (4, 3, 13, 1, 1), "torii": (4, 8, 14, 2, 2), "toriiP": (4, 10, 14, 2, 2), "lsE": (4, 2, 12, 1, 1),
 "carne": (5, 15, 2, 1, 1), "banca0": (5, 14, 3, 1, 1), "banca1": (5, 15, 3, 1, 1), "barrG": (5, 14, 4, 1, 1), "banca2": (5, 15, 4, 1, 1), "banca3": (5, 15, 5, 1, 1), "bancoW": (5, 12, 2, 1, 1), "vasosA": (5, 13, 6, 1, 1), "vasosB": (5, 13, 7, 1, 1), "barrP": (5, 15, 6, 1, 1), "vasoS": (5, 14, 7, 1, 1), "fonte": (5, 8, 9, 1, 1), "nicho0": (5, 12, 8.4, 1, 1.6), "nicho1": (5, 13, 8.4, 1, 1.6), "salg0": (5, 14, 8, 2, 2), "salg1": (5, 12, 12, 2, 2), "salg2": (5, 14, 12, 2, 2), "tendaA": (5, 10, 10, 2, 2), "tendaV": (5, 12, 10, 2, 2), "tendaM": (5, 14, 10, 1.45, 2), "carnes": (5, 10, 12, 2, 2), "barr2": (5, 8.7, 12.8, 1.3, 1.2), "palm": (5, 12, 6, 1, 1), "lsF": (5, 12, 7, 1, 1), "bacA": (5, 8, 11, 1, 1)}
for n, q in P.items(): peca(n, *q)
ph = c(1, 8, 2, 4, 2); IMG["pontF"] = limpa(ph)
def frente(im, corte):                                                         # só a grade da frente da ponte (fica por cima de quem atravessa)
    a = np.array(im); w = a.shape[1]; ys = np.arange(a.shape[0])[:, None]; xs = np.arange(w); lim = np.interp(xs, *zip(*corte)); a[ys < lim[None]] = 0; return Image.fromarray(a)
IMG["pontF"] = frente(IMG["pontF"], [(0, 66), (18, 66), (19, 62), (30, 45), (33, 41), (41, 41), (42, 46), (148, 46), (149, 41), (158, 41), (162, 45), (173, 62), (174, 66), (192, 66)])
pb = np.array(limpa(ph)); pa = pb[..., 3] > 0
for X, Y in PH_:
    sb = np.roll(pa, (5, 8), (0, 1)) & ~pa; sb[:5] = False; sb[:, :8] = False; M[Y:Y + 96, X:X + 192][sb] = (M[Y:Y + 96, X:X + 192][sb] * .6).astype(np.uint8); M[Y:Y + 96, X:X + 192][pa] = pb[..., :3][pa]; AGV[Y:Y + 96, X:X + 192][pa] = False
    for x in (0, 156): SOL.append([X + x, Y + 8, 36, 16]); SOL.append([X + x, Y + 64, 36, 28])
# balanço de árvores e panos: quadros com linhas deslocadas em px inteiros (nada de girar nem esticar o desenho)
BAL = {}
def balanco(n, base=True, amp=2.4):
    im = np.array(IMG.pop(n)); h, w = im.shape[:2]; ps = []
    for k in range(6):
        o = np.zeros((h, w + 8, 4), np.uint8); f = math.sin(k / 6 * math.tau)
        for y in range(h): t = max(0, (1 - y / h) - .28) / .72 if base else y / h; d = round(f * amp * t + .6 * math.sin(k / 6 * math.tau + y * .22) * t); o[y, 4 + d:4 + d + w] = im[y]
        IMG[f"{n}#{k}"] = Image.fromarray(o); ps.append(o)
    BAL[n] = 1
def morta(n): a = np.array(IMG[n]).astype(np.float32); v = (a[..., 1] > a[..., 0] + 6)[..., None]; l = a[..., :3].mean(2, keepdims=True); a[..., :3] = np.where(v, l * np.array((.78, .62, .92)) * .86, a[..., :3] * .78); return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
IMG["arvX"], IMG["arvY"] = morta("arvB"), morta("arvC")
for n in ("arvB", "arvC", "arvX", "arvY", "salg0", "salg1", "salg2"): balanco(n)
for n in ("bandS", "bandE", "bandV", "bandC"): balanco(n, False, 1.7)
g = np.array(IMG.pop("roda")); hh, ww = g.shape[:2]; cx, cy, R = 41, 45, 37   # roda d'água: três quadros girando só o aro
for k in range(3):
    m = cv2.getRotationMatrix2D((cx, cy), k * 10, 1); r = cv2.warpAffine(g, m, (ww, hh), flags=cv2.INTER_NEAREST); o = g.copy(); yy, xx = np.mgrid[0:hh, 0:ww]; d = (np.hypot(xx - cx, yy - cy) < R) & (yy < 58); o[d] = r[d]; IMG[f"roda#{k}"] = Image.fromarray(o)
BAL["roda"] = 1
# ── colocação ──
O, LUZ, SOMB, CONT, PORTAS, POI = [], [], np.zeros((PH, PW), np.uint8), np.zeros((PH, PW), np.uint8), {}, {}
im_ = lambda n: IMG.get(n) or IMG[n + "#0"]
def sombra(im, X, Y, k=1.):
    A = np.array(im.getchannel("A")).astype(np.float32) / 255; h, w = A.shape; kx, ky = .42, .24; W2, H2 = int(w + kx * h) + 6, int(ky * h) + 8; d = cv2.warpAffine(A, np.float32([[1, -kx, kx * h + 2], [0, -ky, ky * h + 2]]), (W2, H2), flags=cv2.INTER_AREA); x0, y0 = X - w // 2 - 2, Y - 5; xa, ya, xb, yb = max(0, x0), max(0, y0), min(PW, x0 + W2), min(PH, y0 + H2)
    if xb > xa and yb > ya: q = SOMB[ya:yb, xa:xb]; np.maximum(q, (d[ya - y0:yb - y0, xa - x0:xb - x0] * 255 * k).clip(0, 255).astype(np.uint8), out=q)
    for v in np.nonzero(A[int(h * .92):].max(0) > .3)[0]: x = X - w // 2 + v; 0 <= x < PW and CONT.__setitem__((slice(max(0, Y - 4), min(PH, Y + 3)), x), 255)
FINO = {"lamp": (14, 8)}
# medida certa de cada peça (p216.425): o pacote foi desenhado para gente ~1,7x maior. Referência: morador = 48 px = 1,70 m (28 px por metro)
ESC = {**{f"est{i}": .6 for i in range(9)}, "mesaG": .56, "mesaL": .56, "mesaP": .6, "cadeira": .48, "banq": .42, "armario": .68, "ferram": .58, "baulA": .44, "tecidos": .55, "balanca": .5, "cestos": .5, "cestT": .5, "caixN": .5, "caixP": .5, "caixF": .55, "caixG": .55, "caixH": .62, "caixI": .62, "caixJ": .62, "porce": .5,
       "barrA": .62, "barrB": .62, "barrC": .5, "barrP": .62, "barr2": .62, "barrG": .62, "saco0": .55, "saco1": .55, "saco2": .55, "sake": .5, "vasoA": .62, "vasoB": .62, "vasoC": .5, "vasoS": .55, "vasosA": .62, "vasosB": .6, "tina": .6, "tina2": .55, "tina3": .55, "bacA": .5, "presA": .45, "presB": .45, "balde0": .7, "balde1": .7}
ESCI = {**ESC, "xicara": .3, "mascara": .42, "incenso": .55, "dragao0": .62, "dragao1": .62, "lsG": .62, "lpG": .56, "lsC": .66, "bancoR": .6, "vasoP": .72, "bonsaiA": .56, "bonsaiB": .56, "bonsaiC": .56, "bonsaiD": .56, "bonsaiE": .56, "vplA": .66, "vplB": .66, "vplC": .66, "flA": .66, "flB": .66, "flC": .66, "flD": .66, "flE": .66, "rede0": .62, "rede1": .62, "pilha": .55, "nicho1": .8, "gancho": .6, "carne": .6, "banca0": .62}
def pos(n, x, y, fl=0, s=None, f=None, dp=None, sm=1, sobe=0, e=None):                 # base no chão em (x, y) células; s = pé sólido (largura, profundidade)
    im = im_(n); X, Y = round(x * G), round(y * G); e = e or (ESCI if Y > HC * G else ESC).get(n, 1); im = im if e == 1 else im.resize((round(im.width * e), round(im.height * e)), Image.BOX); w, h = im.size
    if s is None: s = (w - 6, 54) if n in CASA or n in PX and h > 70 else (22, 12) if n in BAL and h > 60 else (max(10, round(w * .82)), 10 if e < 1 and w < 34 else 12 if w < 60 else 16)
    O.append([n, X, Y - sobe, fl, 1 if (f if f is not None else (w > 70 and h > 74)) else 0, dp if dp is not None else Y] + ([e] if e != 1 else [])); s and SOL.append([X - s[0] // 2, Y - s[1], s[0], s[1]]); sm and sombra(im, X, Y); return X, Y, im
REFUGIO = []                                                                   # portas de todas as casas: é para lá que os moradores correm
def casa(n, x, y, porta=None, **k):
    X, Y, im = pos(n, x, y, **k); SOL[-1][:] = [X - im.width // 2 + 2, Y - 56, im.width - 4, 54]
    if PX.get(n) is not None: REFUGIO.append([X - im.width // 2 + PX[n], Y])
    if porta: PORTAS[porta] = [X - im.width // 2 + PX[n], Y]
    return X, Y
LP = {"lpA": 74, "lpB": 74, "lpC": 70, "lpD": 74, "lsA": 74, "lsB": 72, "lsC": 70, "lpG": 76, "postelamp": 58}
def lamp(n, x, y): X, Y, im = pos(n, x, y, s=(16, 9), f=False); LUZ.append([X, Y - LP[n], 120, 0xffc470])
def lanterna(x, y, n="lantV", h=0): X, Y = round(x * G), round(y * G); O.append([n, X, Y - h, 0, 0, Y + 6]); LUZ.append([X, Y - h - 22, 86, 0xff8a4a if n == "lantV" else 0xffc470])
def varios(L): [pos(q[0], q[1], q[2], **(q[3] if len(q) > 3 else {})) for q in L]
def linha(n, x0, x1, y, passo): x = x0; [None for _ in iter(int, 1)] if passo <= 0 else [pos(n, x0 + passo * (i + .5), y, s=(round(passo * G), 8), f=False) for i in range(round((x1 - x0) / passo))]
for X, Y in PH_: O.append(["pontF", X + 96, Y + 96, 0, 0, Y + 92])
# 1. comercial
casa("loja", 37.4, 45, "i_loja"); casa("casaG", 42, 44.6); casa("casaH", 54, 44.8); casa("casaB", 59.4, 44.4); casa("estalagem", 37.4, 57.2, "i_estalagem"); casa("cha", 55, 57.2, "i_cha"); casa("casaA", 42, 57); casa("casaE", 60, 57)
casa("casaC", 34.4, 62.2); casa("casaD", 53.8, 62.2); casa("casaE", 40.6, 62); casa("casaA", 59.2, 62); casa("casaB", 33.4, 44.8); casa("casaH", 35.2, 67.2); casa("casaG", 41.4, 67); casa("casaF", 54.2, 67.2); casa("casaB", 60, 67)
varios([("banca2", 45.2, 50.2), ("banca3", 48.8, 50.2), ("tendaA", 57, 53.4, {"s": (84, 26)}), ("tendaV", 36.8, 53.2, {"s": (84, 26)}), ("banca0", 43, 52.8), ("caixG", 45.4, 53.2), ("saco1", 38.2, 49.9), ("caixI", 34.6, 50.2), ("barrA", 50.8, 52.9), ("cestT", 60.6, 52.6), ("vasoS", 51.8, 49.8), ("bancoM", 47, 54.6), ("lsD", 32.4, 52.4), ("bancoW", 32.8, 54.8), ("bonsaiD", 50.6, 45.6), ("caixJ", 31.8, 47.2 + 1.6), ("cercaE", 46, 41.9), ("cercaE", 48, 41.9)])
O.append(["placaE", round(38.9 * G), round(56.1 * G), 0, 0, round(57.2 * G) + 1]); O.append(["bandE", round(35.4 * G), round(56.3 * G), 0, 0, round(57.2 * G) + 1]); O.append(["placaC", round(54.1 * G), round(56.55 * G), 0, 0, round(57.2 * G) + 1]); O.append(["bandS", round(39.05 * G), round(44.8 * G) - 14, 0, 0, round(45 * G) + 1])
pos("bandC", 51.4, 57.6, s=(8, 8), f=False)
varios([("tendaA", 40.4, 49.4, {"s": (84, 26)}), ("tendaV", 53, 49.4, {"s": (84, 26)}), ("carnes", 57.2, 49.8, {"s": (80, 22)}), ("tendaM", 36.6, 49.8, {"s": (66, 24)}), ("banca0", 52.4, 52.6), ("banca1", 41, 52.7), ("vasosA", 54, 52.6), ("cestos", 38.8, 52.6), ("fonte", 47, 49.8, {"s": (34, 18)}), ("saco1", 42.6, 49.6), ("saco2", 43.4, 49.9), ("barr2", 55.2, 50), ("porce", 34.9, 52.8), ("caixP", 58.8, 53)])
[lamp(n, x, y) for n, x, y in (("lpA", 44.1, 46), ("lpA", 49.9, 46), ("lpB", 44.1, 53.4), ("lpB", 49.9, 53.4), ("lpC", 44.1, 41.6), ("lpC", 49.9, 41.6), ("lpA", 44.1, 60), ("lpA", 49.9, 60), ("lpB", 44.1, 66.8), ("lpB", 49.9, 66.8), ("postelamp", 32.6, 40.4), ("postelamp", 40.8, 40.2), ("postelamp", 53.8, 40.2), ("postelamp", 61, 40.4))]
[lanterna(x, y, "lantV", h) for x, y, h in ((36.3, 45.05, 34), (39.4, 45.05, 40), (37.9, 57.25, 36), (40.2, 57.25, 40), (52.4, 57.25, 30), (57.4, 57.25, 30), (54.6, 44.85, 36))]
varios([("salg0", 32.6, 48.4), ("salg1", 61, 48.6), ("salg2", 33, 41.4, {}), ("bancoP", 46, 46.6 - .4), ("bancoQ", 48.6, 46.2), ("bancoM", 34, 58.6), ("caixH", 32.4, 57.6), ("caixI", 33.4, 57.9), ("barrP", 32.2, 61), ("flA", 40.1, 57.5), ("flB", 43.7, 57.3), ("bonsaiA", 51.9, 58.4), ("bonsaiB", 58.3, 57.6), ("vasoS", 58, 45.2), ("flC", 51.5, 45.1), ("flD", 45, 45.3), ("saco0", 34.6, 45.5), ("barrA", 35.4 - 1.6, 45.3), ("tina2", 40.4, 45.4), ("bonsaiE", 33, 62.6), ("flE", 38.2, 62.6), ("vasosB", 51.4, 62.6), ("balde0", 57.2, 62.6), ("caixJ", 61.4, 62.5), ("barrB", 43, 62.5), ("gancho", 36.8, 40.2, {"s": (14, 8), "f": False}), ("caixN", 34.6, 40.4), ("rede0", 56.6, 40.6), ("barrG", 59, 40.4), ("saco1", 41.8, 40)])
for x in (33, 37, 41): pos("muro", x, 70.6, s=(192, 34))
for x in (53, 57, 61): pos("muro", x, 70.6, s=(192, 34))
pos("muro1", 44, 70.6, s=(96, 34)); pos("muro1", 50, 70.6, s=(96, 34)); X, Y, im = pos("portaoS", 47, 70.9, s=False); solido(45.9, 70.3, .35, .5); solido(47.75, 70.3, .35, .5); solido(45, 71.2, 4, .6); pos("muro1", 45.98 - .98, 70.6, s=(48, 34)); pos("muro1", 49, 70.6, s=(48, 34)) if 0 else None
varios([("bonsaiB", 38.8, 67.6), ("flA", 32.4, 67.6), ("bonsaiC", 51.4, 67.6), ("flB", 57.6, 67.5), ("arvB", 44.6 - 1, 69.6), ("arvC", 51.2, 69.6)])
# 2. residencial
casa("casaA", 6, 43.2); casa("casaB", 18, 43); casa("casaE", 23.6, 43.2); casa("casaD", 5.8 + .4, 51); casa("casaC", 14.8, 51, "i_ume"); casa("casaG", 23.4 + .1, 51); casa("irmao", 6.2, 62.4 - 4.4, "i_irmao"); casa("casaB", 23.4, 62.4); casa("casaF", 5.8, 70); casa("casaH", 13.6, 70); casa("casaE", 22.6, 70); casa("casaG", 23.4, 58)
varios([("cercaBa", 5.2, 46.9 - .25, {"s": (90, 8)}), ("cercaBa", 7, 46.65, {"s": (90, 8)}), ("cercaBa", 22, 46.9, {"s": (90, 8)}), ("cercaBa", 24, 46.9, {"s": (90, 8)}), ("cercaBa", 5, 66.1, {"s": (90, 8)}), ("cercaBa", 7, 66.1, {"s": (90, 8)}), ("cercaBa", 12.6, 66.1, {"s": (90, 8)}), ("cercaBa", 14.6, 66.1, {"s": (90, 8)}), ("cercaBa", 21.6, 66.3, {"s": (90, 8)}), ("cercaBa", 23.6, 66.3, {"s": (90, 8)}), ("vplA", 25.2, 58.5), ("caixH", 21.8, 58.5), ("arvB", 12, 49.2 - .1), ("salg2", 24.8, 61), ("arvC", 26.6, 49), ("arvB", 3, 48.9), ("balde1", 8.6, 49), ("saco0", 20.4 + .6, 49), ("flB", 8.6, 43.7), ("flE", 16, 43.5), ("bancoW", 20.6, 43.5), ("lsF", 11.4, 51.4), ("tanque", 21.6, 60.6)])
varios([("muro", 14, 62.6, {"s": (192, 34)}), ("muro1", 17, 62.6, {"s": (96, 34)}), ("arvB", 11.6, 42.4), ("salg1", 26, 41.6), ("salg0", 18.2, 58.6), ("salg2", 11.6, 60.2), ("arvC", 3.2, 48.6 - 6.6), ("pinho", 13.4, 55.6), ("bonsaiC", 16, 55.2), ("rochas", 17.6, 60.2), ("bancoP", 14.4, 61.4), ("lsG", 11.2, 56.4), ("jun1", 12, 55.5, {"s": False}), ("cercaBa", 2.6, 55.4), ("cercaBa", 4.6, 55.4), ("cercaBa", 13, 47.2), ("cercaBa", 15, 47.2), ("flA", 8.4, 51.4), ("flC", 3.6, 51.4), ("flD", 12, 51.5), ("flE", 17.6, 51.4), ("balde1", 18.4, 51.6), ("tina", 21.2, 43.6), ("caixG", 2.4, 43.8), ("cestT", 9.4, 43.6), ("barrC", 21.6, 51.4), ("vplB", 25.4, 51.4), ("cercaR", 2.4, 46.9), ("saco0", 22, 62.8), ("ferram", 26 - .8, 62.8), ("balde0", 3.4, 62.6 + .6), ("bonsaiD", 9.2, 58.5), ("estela0", 3, 59.4), ("palm", 3, 58.4 - .2), ("caixJ", 9.4, 70.2), ("bancoW", 18, 69.8), ("arvC", 18, 68.4)])
[lamp(n, x, y) for n, x, y in (("lpA", 8.3, 46.7), ("lpB", 19.3, 46.8), ("lpA", 22, 54.4), ("lpD", 8.2, 54.6), ("lpA", 19.4, 63), ("lpB", 10.9, 65.9), ("lpC", 25.6, 46.8), ("lpD", 3.2, 66), ("postelamp", 12.4, 40.4), ("lpA", 25.4, 65.8))]
[lanterna(x, y, "lantA", h) for x, y, h in ((5.2, 58.05, 34), (7.2, 58.05, 34), (13, 51.05, 32), (16.4, 51.05, 32))]
# 3. canais (cais do norte, pesca, roda d'água)
varios([("rede0", 4, 32), ("rede1", 11.6, 32.2), ("barrB", 9.4, 32), ("barrA", 10.2, 32.3), ("caixP", 18.4, 30.8), ("tina", 20.6, 31), ("tina3", 21.6, 30.6), ("caixH", 26.8, 31), ("caixI", 28, 31.1), ("gancho", 30.2, 31.4, {"s": (14, 8), "f": False}), ("banca0", 37.6, 31.2), ("carne", 39, 31), ("banca3", 40.6, 31.2), ("salg2", 42.8, 32.4 - .6), ("salg0", 19, 28.8 + .3), ("bancoW", 43, 30), ("cestT", 31.8, 30.6), ("saco1", 43.2, 31.4), ("roda", 2.6, 35.9, {"s": False}), ("remo1", 7.2, 33, {"s": (8, 6)}), ("ancora", 13.4, 33.6)])
[lamp(n, x, y) for n, x, y in (("postelamp", 6.4, 32.6), ("postelamp", 17.8, 32.8), ("postelamp", 27.6, 32.4), ("postelamp", 36.4, 31.8), ("lpC", 44, 31.4), ("lpC", 49.7 - .3, 33.2 - 1.2), ("lpA", 22, 28.6), ("lpA", 27, 28.6))]
casa("casaE", 7, 29.4); casa("casaA", 14.6, 29.4); casa("casaD", 34.6, 29.4); casa("casaG", 40.4, 29.4)
varios([("caixI", 9.6, 29.9), ("flC", 4.6, 29.8), ("arvB", 2.4, 29.4), ("salg1", 30, 29.4), ("lsD", 11.6, 29.5), ("arvC", 11.4, 26.6)])
# 4. santuário
pos("torii", 24.5, 28, s=False, f=True); solido(23.65, 27.7, .35, .35); solido(25.05, 27.7, .35, .35)
casa("templo", 24.5, 7, "i_templo"); [pos(n, x, y, s=(30, 14), f=False) for n, x, y in (("incenso", 24.5 + 2.2, 8.4), ("incenso", 24.5 - 2.4, 8.4))]
varios([("dragao0", 20.4, 9.6), ("dragao1", 28.8, 9.6), ("nicho0", 32.6, 5), ("nicho1", 34.4, 5), ("tanque", 28.8, 12.2), ("estela0", 5, 6.4), ("estela1", 7, 6.6), ("estela2", 9, 6.4), ("estela0", 11, 6.6), ("estela2", 5, 9), ("estela0", 7, 9.2), ("estela1", 9, 9), ("estela2", 11, 9.2), ("vasoP", 6, 11), ("vasoP", 10, 11), ("arvB", 3, 5), ("arvC", 14.6, 5.4), ("arvB", 16.4, 11.4), ("arvC", 33, 11.6), ("salg1", 38, 5.6), ("arvB", 41.4, 5.2), ("arvC", 37, 12), ("arvB", 43.2, 11.6), ("arvC", 14, 12.4 - .4), ("arvB", 2.6, 11.8)])
varios([("salg0", 5.4, 19), ("salg2", 14.8, 21.8), ("rochas", 14, 19.2 - .6), ("lsG", 6, 23.4), ("bancoP", 11, 24), ("jun0", 8.4, 19.6, {"s": False}), ("jun1", 12.2, 22.3, {"s": False}), ("bonsaiA", 4, 22.4), ("pilha", 35.4, 20.4), ("rochas", 39.6, 19.8), ("pilha", 41.8, 22.6), ("pinho", 37.6, 23), ("bonsaiB", 43, 19.6), ("bancoR", 38.6, 25.2), ("arvC", 46.8, 20), ("arvB", 47.4, 25.4), ("arvC", 31, 21), ("arvB", 18, 24.6), ("arvC", 18.2, 18.4), ("arvB", 31, 26.4 - .2), ("arvC", 2.6, 26.2), ("marco", 21.2, 27.4), ("marco", 27.8, 27.4)])
varios([("arvB", 9, 18.4 - .3), ("arvC", 17, 21.4), ("arvB", 3.4, 24.6), ("arvC", 31.4, 18.2), ("arvB", 45.2, 17.8), ("arvC", 44.8, 23.4), ("salg1", 31.8, 23.8), ("arvB", 36, 27.2), ("arvC", 42.6, 27.3), ("arvB", 14.4, 27.2), ("arvB", 34.6, 9.6), ("arvC", 40.6, 9.4), ("salg0", 44, 7.6), ("arvC", 48.4, 8.4), ("arvB", 48.6, 12.4), ("arvC", 15.8, 8.6), ("cercaBa", 34, 8.9, {"s": (90, 8)}), ("lsF", 36, 5.2), ("lsF", 40.2, 6), ("bancoR", 35.6, 5.6 + 1.2)])
for y in (16.6, 19.4, 22.2, 25): lamp("lsA", 21.3, y); lamp("lsA", 27.7, y)
[lamp(n, x, y) for n, x, y in (("lsB", 21, 7.6), ("lsB", 28, 7.6), ("lsC", 19, 12.4), ("lsC", 30, 12.4), ("lsA", 45, 5.4), ("lpG", 9.4, 25 - .4))]
for x in (45.4, 47.4): pos("cercaBa", x, 6.4 + 7.3 - 1.5, s=(96, 8), f=False)
pos("nicho0", 47.4, 4.4)
# 5. bairro antigo
casa("rB", 71.4, 44); casa("rA", 78.6, 44.4); casa("aband", 80, 54.2, "i_abandonada"); casa("rC", 71.4, 54); casa("rE", 86.4, 52.6); casa("armazem", 74.4, 65.6 - 3, "i_armazem"); casa("rD", 85, 64.6); casa("rA", 71.4, 70.4); casa("rC", 79, 70.2); casa("rE", 80.4, 49); casa("rB", 85, 70.4)
varios([("arvX", 74.6, 50.6), ("arvY", 77, 41.6), ("caixP", 87, 54), ("rochas", 74.4, 57.6), ("pilha", 81.8, 57.4), ("vasosB", 73.6, 47.4), ("cercaR", 78.6, 58.4), ("arvY", 72.4, 58.2), ("estela0", 88, 62), ("arvX", 88, 65), ("caixI", 83, 71), ("rochas", 76.4, 66.8), ("barrP", 68.4, 63.6), ("tendaV", 81, 45.6 - .6, {"s": (84, 26)})])
varios([("rM", 84.6, 41.6 + 3, {"s": (190, 30)}), ("rM", 88, 58, {"s": (190, 30)}), ("caixP", 69, 46), ("barrP", 75, 45.4), ("tendaM", 68.4, 50, {"s": (66, 24)}), ("vasosB", 77, 55), ("cestos", 83.8, 54.9), ("barrG", 74.8, 54.6), ("arvX", 87.4, 47.6), ("arvY", 68.4, 57), ("arvX", 81.6, 61.4), ("arvY", 88, 69.6), ("salg1", 67.4, 41), ("salg0", 87.4, 40.4), ("rochas", 77.4, 60), ("fonte", 77.6, 49, {"s": (34, 18)}), ("estela2", 82.6, 50), ("caixH", 79.4, 63.2), ("barrC", 69.8, 63), ("cercaR", 86.4, 60.6), ("lsF", 83.6, 58.4), ("pilha", 70.2, 59.6), ("saco0", 73, 46.4), ("bancoM", 82, 47.4), ("ancora", 82.4, 39.4), ("caixN", 80.6, 39.8), ("rede1", 72.4, 39.6), ("barrB", 69.2, 38.9)])
[lamp(n, x, y) for n, x, y in (("lsB", 68.6, 48), ("lsB", 77, 47), ("lsC", 76.6, 57.4), ("lsB", 84, 67.6), ("lsC", 69.4, 66.6), ("postelamp", 78, 39.6))]
# margem dos salgueiros
varios([("salg0", 56.4, 30.8 - .8), ("salg1", 61.6, 32), ("salg2", 66, 29.6), ("salg1", 80, 32.2), ("salg0", 84.4, 29.8), ("arvC", 88, 31.8), ("bancoP", 59, 29.6), ("rochas", 64, 28.6), ("estela1", 77.6, 29.2), ("jun1", 58.4, 33.6, {"s": False}), ("jun0", 82.2, 33.6, {"s": False}), ("pilha", 74, 28.6), ("caixJ", 65.2, 31.6), ("portalua", 87.4, 29, {"s": False, "f": True}) if 0 else ("lsE", 86.4, 29.6)])
[lamp(n, x, y) for n, x, y in (("lsA", 68.4, 28.4), ("lsA", 73.6, 28.4), ("lsC", 57.8, 32), ("lsC", 77, 32.2), ("lsA", 84, 32.2 - .4))]
# 6. domínio do Tengu
pos("toriiP", 71, 22.8, s=False, f=True); solido(70.15, 22.5, .35, .35); solido(71.55, 22.5, .35, .35)
varios([("arvX", 56, 18.6), ("arvY", 60, 22), ("arvX", 65.4, 19.4), ("arvY", 77.4, 19.6), ("arvX", 82, 22.4), ("arvY", 87, 18.8), ("rochas", 62.6, 18.2), ("rochas", 79.6, 18), ("estela0", 67, 22.8), ("estela1", 75, 22.8), ("estela2", 58, 23), ("estela0", 85, 23), ("pilha", 88, 22.6), ("arvX", 55.4, 23), ("dragao0", 67, 18), ("dragao1", 75, 18), ("arvY", 55.2, 6), ("arvX", 88, 6.2), ("arvY", 55, 12.6), ("arvX", 88.2, 13), ("nicho1", 62, 3.6), ("nicho0", 80, 3.6), ("rM", 66.4, 3.2, {"s": (190, 34)}), ("rM", 75.6, 3.2, {"s": (190, 34)}), ("toriiP", 71, 3.6, {"s": (90, 20)}), ("arvX", 58.4, 3.8), ("arvY", 84.4, 3.8), ("estela1", 60.4, 14), ("estela1", 82, 14)])
[lamp(n, x, y) for n, x, y in (("lsB", 68.4, 16.8), ("lsB", 73.6, 16.8), ("lsC", 58.6, 6.6), ("lsC", 58.6, 11), ("lsC", 84.6, 6.6), ("lsC", 84.6, 11), ("lsB", 65.4, 14), ("lsB", 77, 14))]
# contorno do mapa: mata e muros (sem beirada vazia)
for x in np.arange(1.2, 49, 2.6): pos(["arvB", "arvC", "arvB", "arvC"][int(x * 3) % 4], x, 2.2 + (int(x * 7) % 3) * .22, s=False, f=False) if not 18 < x < 31.5 else None
pos("muro", 20, 2.5, s=False); pos("muro", 24.5, 2.5, s=False); pos("muro", 29, 2.5, s=False); solido(0, 0, 50, 2.3)
for y in np.arange(15.6, 72, 3.1):
    if not 33 < y < 38.6: pos("arvB" if int(y) % 2 else "arvC", .7, y, s=False, f=False)
for y in np.arange(18, 72, 3.1):
    if not (24 < y < 27.4 or 32.6 < y < 38): pos(("arvY" if int(y) % 2 else "arvX") if y < 24 or y > 38 else "arvC", 89.3, y, s=False, f=False)
for x in np.arange(2, 31, 2.7): pos("arvC" if int(x) % 2 else "arvB", x, 72.4, s=False, f=False) if not 25.6 < x < 29.4 else None
for x in np.arange(68, 90, 2.7): pos("arvC" if int(x) % 2 else "arvB", x, 72.4, s=False, f=False)
for x in np.arange(54, 90, 2.6): pos("arvX" if int(x) % 2 else "arvY", x, 2, s=False, f=False)
solido(0, 0, 1.2, HC); solido(W - 1.2, 0, 1.2, HC); solido(0, HC - 1.1, W, 1.1); solido(53, 0, 37, 2)
q = np.random.RandomState(12); vd = (M[..., 1].astype(int) > M[..., 0].astype(int) + 10) & (M[..., 1].astype(int) > M[..., 2].astype(int) + 14) & ~AGP; vd[HC * G:] = False; oc = np.zeros((PH // 8 + 2, PW // 8 + 2), bool); usados = [(o[1], o[2]) for o in O]
for x, y, w, h in SOL: oc[max(0, y // 8 - 2):(y + h) // 8 + 3, max(0, x // 8 - 2):(x + w) // 8 + 3] = True
for _ in range(5200):
    x, y = q.randint(60, PW - 60), q.randint(110, HC * G - 60)
    if not vd[y - 14:y + 10, x - 20:x + 20].all() or oc[y // 8, x // 8] or any(abs(x - a) < 58 and -34 < y - b < 52 for a, b in usados): continue
    n = ["planta0", "planta1", "planta1", "planta1", "pinho", "pilha", "jun1"][q.randint(7)]; usados.append((x, y)); pos(n, x / G, y / G, s=None if n in ("pilha", "pinho") else False, f=False)
# ── interiores ──
M[HC * G:] = (6, 4, 6)
INT, SALAS = {}, {}
def sala(id_, nome, x, y, w, h, par, chao, amb=.5):                            # x,y,w,h em células (parede do fundo ocupa as 2 primeiras linhas)
    SALAS[id_] = [nome, x, y, w, h, amb]; p = np.array(par.convert("RGB")); X, Y, X1, Y1 = x * G, y * G, (x + w) * G, (y + h) * G; M[Y - 14:Y1 + 14, X - 12:X1 + 12] = (14, 11, 13); f = np.tile(p, (1, w // 2 + 1, 1))[:, :w * G]; M[Y:Y + 96, X:X1] = f; M[Y:Y + 8, X:X1] = (58, 40, 34); M[Y + 8, X:X1] = (24, 18, 18); M[Y + 92:Y + 96, X:X1] = (44, 30, 28)
    s = (slice(Y + 96, Y1), slice(X, X1)); M[s] = tx(chao)[s]; M[Y + 96:Y + 118, X:X1] = (M[Y + 96:Y + 118, X:X1] * .68).astype(np.uint8)
    for a, b in ((X - 10, X + 2), (X1 - 2, X1 + 10)): M[Y - 10:Y1 + 10, a:b] = (92, 62, 48); M[Y - 10:Y1 + 10, a:a + 2] = (134, 94, 70); M[Y - 10:Y1 + 10, b - 2:b] = (44, 30, 28)
    M[Y1:Y1 + 12, X - 10:X1 + 10] = (92, 62, 48); M[Y1:Y1 + 2, X - 10:X1 + 10] = (134, 94, 70); M[Y1 + 10:Y1 + 12, X - 10:X1 + 10] = (44, 30, 28); M[Y + 96:Y1, X1 - 12:X1 - 2] = (M[Y + 96:Y1, X1 - 12:X1 - 2] * .8).astype(np.uint8)
    cx = x + w // 2 + .5; a, b = round((cx - .8) * G), round((cx + .8) * G); M[Y1 - 2:Y1 + 12, a:b] = (150, 116, 80); M[Y1 - 2:Y1, a:b] = (196, 160, 112); M[Y1 + 5, a:b] = (110, 82, 58); M[Y1 - 26:Y1 - 4, a + 6:b - 6] = (118, 58, 50); M[Y1 - 24:Y1 - 6, a + 9:b - 9] = (146, 78, 62)
    INT[id_] = [round(cx * G), Y1 - 30, round(cx * G), Y1 - 2]; piso(3, x, y, w, h); LIVRE.append((X + 2, Y + 100, X1 - 2, Y1)); LIVRE.append((a, Y1 - 4, b, Y1 + 26)); return lambda n, cx_, cy_, **k: pos(n, x + cx_, y + cy_, **k)
LIVRE = []; sm0 = {"sm": 1}
def divis(x, y0, y1):                                                          # divisória de papel vista de cima
    X, a, b = round(x * G), round(y0 * G), round(y1 * G); M[a:b, X - 6:X + 6] = (92, 62, 48); M[a:b, X - 6:X - 4] = (134, 94, 70); M[a:b, X + 4:X + 6] = (44, 30, 28); M[a:b, X + 6:X + 14] = (M[a:b, X + 6:X + 14] * .72).astype(np.uint8); SOL.append([X - 6, a, 12, b - a])
def tapete(x, y, w, h, cor):
    X, Y, X1, Y1 = (round(v * G) for v in (x, y, x + w, y + h)); q = np.array(cor); M[Y:Y1, X:X1] = (q * (.94 + .1 * N3[Y:Y1, X:X1, None])).astype(np.uint8); M[Y + 4:Y + 6, X + 4:X1 - 4] = q * 1.35; M[Y1 - 6:Y1 - 4, X + 4:X1 - 4] = q * 1.35; M[Y + 4:Y1 - 4, X + 4:X + 6] = q * 1.35; M[Y + 4:Y1 - 4, X1 - 6:X1 - 4] = q * 1.35; M[Y1 - 1:Y1 + 1, X:X1] = q * .5
def futon(x, y, cor=(92, 108, 150)):                                           # 30×58: cabe um morador deitado
    X, Y = round(x * G), round(y * G); s = M[Y:Y + 58, X:X + 30]; s[:] = np.array(cor); s[:16] = (222, 216, 202); s[3:12, 6:24] = (240, 236, 226); s[12, 6:24] = (170, 160, 150); s[16:19] = np.array(cor) * 1.3; s[-2:] = np.array(cor) * .6; s[26::9, 4:-4] = np.array(cor) * .86; s[:, 0] = s[:, -1] = (48, 44, 56); s[0] = (48, 44, 56); M[Y + 58:Y + 61, X + 2:X + 31] = (M[Y + 58:Y + 61, X + 2:X + 31] * .6).astype(np.uint8)
def mesa(p, t, x, y, *em, **k):                                                # mesa com objetos sobre o tampo: (peça, deslocamento x em px)
    X, Y, im = p(t, x, y, **k)
    for q, dx in em: p(q, x + dx / G, y, s=False, sm=0, dp=Y + 1, sobe=round(im.height * .58) - (2 if q == "xicara" else 0))
P5 = lambda r, k: par4(3, r, k)
p = sala("i_loja", "Empório do Genzo", 2, 74, 10, 6, P5(0, 4), "assoa"); tapete(5.6, 77.5, 3.8, 1.2, (112, 72, 52))
[p(n, x, 2.5) for n, x in (("est0", .8), ("est1", 2.05), ("est3", 3.3), ("est5", 6.7), ("est8", 7.95), ("est7", 9.2))]; p("vasoA", 4.3, 2.4); p("sake", 5, 2.45); p("vasoB", 5.7, 2.4)
mesa(p, "mesaG", 4.5, 3.75, ("balanca", -12), ("xicara", 12)); mesa(p, "mesaG", 5.56, 3.75, ("vasosA", 0))
[p(*q) for q in (("cestT", .7, 3.9), ("cestos", .75, 4.8), ("saco1", .5, 5.6), ("saco2", 1.05, 5.7), ("saco0", 1.55, 5.55), ("caixN", 9.3, 5.6), ("caixH", 8.4, 5.65), ("porce", 9.2, 4.5), ("tecidos", 9.5, 3.5), ("presA", 2.6, 5.6), ("presB", 3.1, 5.65), ("barrA", 2.2, 4), ("barrB", 2.65, 4.1), ("banq", 6.6, 4.6), ("banq", 3.9, 4.8))]
p = sala("i_estalagem", "Estalagem da Garça", 17, 74, 14, 8, P5(1, 2), "assoc"); divis(26.2, 76, 78.6); divis(26.2, 80.2, 82); [tapete(x, y, 2.9, 1.8, (112, 56, 60)) for x, y in ((18, 78), (22.4, 78), (18, 80.05))]; futon(27.1, 76.35); futon(28.3, 76.35, (140, 88, 96)); futon(29.5, 76.35)
[p(n, x, 2.5) for n, x in (("est6", .8), ("est2", 2.05), ("est7", 3.3))]; p("sake", 6.6, 2.45); p("barrB", 7.2, 2.45); p("barrA", 7.7, 2.45); p("vplA", 8.6, 2.45); p("bonsaiC", 5.9, 2.45); mesa(p, "mesaG", 4.7, 3.55, ("xicara", -8), ("vasosA", 12)); mesa(p, "mesaG", 3.64, 3.55, ("banca0", 0))
for x, y in ((2.45, 5.35), (6.85, 5.35), (2.45, 7.4)): mesa(p, "mesaL", x, y, ("xicara", -13), ("xicara", 12)); p("cadeira", x - .85, y - .1); p("cadeira", x + .85, y - .1, fl=1)
p("banq", 1.2, 3.6); p("banq", 1.8, 3.6); p("vplB", .5, 7.7); p("lpG", .45, 4.6, s=(12, 8), f=False); p("lpG", 8.8, 7.75, s=(12, 8), f=False); p("vasoC", 5.6, 7.7)
p("armario", 13.6, 3.3); p("mesaP", 11.02, 2.75); p("xicara", 11.02, 2.75, s=False, sm=0, sobe=14, dp=round(76.75 * G) + 1); p("baulA", 13.4, 5.2); p("bonsaiC", 9.7, 7.6); mesa(p, "mesaP", 11.7, 5.9, ("xicara", 0)); p("banq", 11.1, 5.95); p("banq", 12.3, 5.95); p("vplB", 13.5, 7.6); p("vasoC", 9.65, 2.5)
p = sala("i_cha", "Casa de Chá da Lua", 37, 74, 11, 7, P5(1, 5), "tatami"); CHA = ((2, 5.1), (9, 5.1), (2, 6.5), (9, 6.5)); [tapete(37 + x - 1.05, 74 + y - .75, 2.1, 1.0, (70, 92, 84)) for x, y in CHA]
for x, y in CHA: mesa(p, "mesaP", x, y, ("xicara", 0)); p("banq", x - .68, y + .02); p("banq", x + .68, y + .02)
[p(n, x, 2.5) for n, x in (("est7", 3), ("est3", 4.25), ("est8", 6.75), ("est4", 8))]; p("vasoA", 5.2, 2.4); p("tina2", 5.75, 2.45); mesa(p, "mesaG", 4.97, 3.7, ("xicara", -13), ("xicara", 3)); mesa(p, "mesaG", 6.03, 3.7, ("vasosA", 6)); p("bonsaiA", .8, 2.6); p("bonsaiD", 10.2, 2.6); p("vplA", 1.7, 2.5); p("vplC", 9.3, 2.5); p("bonsaiE", .5, 3.8); p("vasoB", 10.5, 3.8); p("lpG", 3.7, 6.7, s=(12, 8), f=False); p("lpG", 7.3, 6.7, s=(12, 8), f=False)
p = sala("i_ume", "Casa da Dona Ume", 53, 74, 8, 6, P5(1, 1), "tatami"); tapete(54.2, 77.9, 2.6, 1.3, (120, 84, 60)); futon(59.9, 76.4, (104, 136, 104)); p("est4", .85, 2.5); p("est6", 2.1, 2.5); p("tina3", 3.1, 2.45); p("bacA", 3.65, 2.45); p("vplC", 4.4, 2.45); p("baulA", 5.3, 2.5); p("armario", 6.2, 2.5); mesa(p, "mesaP", 2.5, 4.75, ("xicara", 0)); p("banq", 1.75, 4.8); p("banq", 3.25, 4.8); p("cestos", .7, 4.1); p("saco0", .5, 5.6); p("flA", 7.5, 5.6); p("bonsaiE", 7.5, 4.6); p("flC", 1, 5.65)
p = sala("i_irmao", "Casa do Clã", 66, 74, 11, 7, P5(0, 1), "tatami"); tapete(69.75, 77.9, 3.6, 1.9, (52, 62, 104)); futon(66.5, 76.4, (150, 74, 70)); futon(67.5, 76.4, (62, 84, 140)); mesa(p, "mesaP", 5.55, 5, ("xicara", 0)); [p("banq", x, 5.05) for x in (4.75, 6.35)]
p("armario", 3.3, 2.5); mesa(p, "mesaG", 5.5, 2.55, ("mascara", 0)); p("vasoB", 4.7, 2.45); p("vasoA", 6.3, 2.45); p("ferram", 7.5, 2.5); p("baulA", 8.5, 2.5); p("est2", 9.8, 2.5); p("bonsaiB", 10.4, 6.6); p("vasoC", .6, 6.6); p("lsG", 10.4, 4, s=(16, 9), f=False); p("lpG", 3.2, 6.7, s=(12, 8), f=False); p("cestos", .8, 5); p("vplA", 10.5, 5.2)
p = sala("i_templo", "Salão das Cinzas", 2, 84, 11, 8, P5(1, 0), "assoa"); tapete(6.4, 86.4, 2.2, 5.3, (128, 50, 44)); mesa(p, "mesaG", 5.5, 2.75, ("incenso", 0)); p("dragao0", 3.4, 2.9); p("dragao1", 7.6, 2.9); p("vasoP", 4.7, 2.5); p("vasoP", 6.3, 2.5); p("lsG", 1, 2.7, s=(16, 9), f=False); p("lsG", 10, 2.7, s=(16, 9), f=False); [p("lpG", x, y, s=(12, 8), f=False) for x in (4, 7) for y in (4.4, 5.9, 7.4)]; [p("bancoR", x, y) for x in (2.1, 8.9) for y in (4.5, 5.6, 6.7)]; p("bonsaiA", 2.2, 2.6); p("bonsaiD", 8.8, 2.6)
p = sala("i_abandonada", "Residência Abandonada", 18, 86, 11, 7, sat(P5(1, 3), .6, .7), "velho"); p("est6", .8, 2.5); p("est2", 2.05, 2.5); p("vasosB", 2.95, 2.45); p("armario", 4, 2.5); p("barrC", 7.6, 2.5); p("caixP", 10.2, 2.7); p("caixH", 9.3, 2.55); mesa(p, "mesaG", 6, 4.5, ("xicara", 12)); p("cadeira", 5.1, 4.45); p("banq", 6.95, 4.6); p("cestos", .8, 6.2); p("pilha", 10.3, 6.4); p("baulA", 5.2, 2.5); p("balde1", 8.3, 2.5); p("saco0", 1.5, 6.45); p("banq", 3, 5.2); p("vasosB", 8.7, 6.5)
p = sala("i_armazem", "Armazém do Canal", 34, 86, 14, 7, P5(0, 4), "velho")
for q in (("caixN", .8, 2.7), ("caixN", 1.75, 2.7), ("caixP", 2.8, 2.7), ("caixH", 3.7, 2.5), ("caixI", 4.3, 2.55), ("barrP", 5, 2.5), ("rede0", 6.2, 2.6), ("rede1", 7.5, 2.6), ("cestT", 8.6, 2.6), ("caixF", 9.5, 2.5), ("caixG", 10.1, 2.5), ("caixJ", 10.6, 2.5), ("ferram", 11.3, 2.5), ("caixP", 12.2, 2.7), ("caixN", 13.2, 2.7), ("caixN", .8, 6.4), ("caixP", 1.8, 6.4), ("caixJ", .5, 5.3), ("barrB", 3.4, 4.5), ("barrA", 3.9, 4.6), ("barrB", 3.65, 4.95), ("caixP", 9.6, 4.6), ("caixH", 10.4, 4.65), ("saco0", 12.6, 6.4), ("saco1", 13.1, 6.3), ("saco2", 13.5, 6.5), ("barrP", 11.6, 6.45), ("cestos", 13.4, 5.3), ("gancho", 6.2, 4.4)): p(*q)
# gruta da raposa (sala secreta atrás do nicho)
p = sala("i_raposa", "Gruta da Raposa", 53, 86, 9, 7, tom(par4(0, 0, 7) if 0 else c(4, 12, 6, 2, 2).convert("RGB") and Image.fromarray(np.tile(np.array(c(4, 12, 6, 2, 1).convert("RGB")), (2, 1, 1))), (92, 96, 112), 1.2), "negra"); p("nicho1", 4.5, 3.2); p("lsC", 3.1, 3.2, s=(16, 9), f=False); p("lsC", 5.9, 3.2, s=(16, 9), f=False); p("vasoP", 3.6, 3.3); p("vasoP", 5.4, 3.3); p("vasoP", 1, 6); p("vasoP", 8, 6); p("pilha", 1.1, 3); p("pilha", 7.9, 2.9)
PORTAS["i_raposa"] = [round(47.4 * G), round(4.4 * G)]
# ── sombras, desgaste e gravação ──
s = cv2.blur(SOMB, (3, 3)).astype(np.float32) / 255; s = np.round(s * 4) / 4; s[AGV] *= .6; M = (M * (1 - s[..., None] * .36)).astype(np.uint8); k = (CONT > 0) & (s < .9); M[k] = (M[k] * .66).astype(np.uint8)
MATO = [IMG[n] for n in ("planta0", "planta1")]; TUF = np.array(c(4, 3.1, 6.25, 1.6, .5)); r = np.random.RandomState(9); GR = np.abs(M[::1].astype(int) - 0)
verde = (M[..., 1].astype(int) > M[..., 0].astype(int) + 14) & (M[..., 1].astype(int) > M[..., 2].astype(int) + 22); livre = cv2.erode((verde & ~AGP).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0; livre[HC * G:] = False
for _ in range(9000):
    x, y = r.randint(8, PW - 12), r.randint(8, HC * G - 12)
    if not livre[y, x]: continue
    t = r.randint(4)
    if t < 3:                                                                   # tufos de capim
        cor = (118, 152, 88) if t else (62, 96, 58)
        for dx, hh_ in ((-2, 3), (0, 5), (2, 4)): M[y - hh_:y, x + dx] = cor
        M[y, x - 3:x + 4] = (M[y, x - 3:x + 4] * .75).astype(np.uint8)
    else: cor = [(236, 214, 132), (222, 150, 160), (230, 230, 222)][r.randint(3)]; M[y - 1:y + 1, x:x + 2] = cor; M[y + 1:y + 3, x] = (62, 96, 58)
for _ in range(700):                                                            # folhas caídas perto das árvores
    n, X, Y, *_r = O[r.randint(len(O))]
    if n[:3] in ("arv", "sal"): x, y = X + r.randint(-52, 60), Y + r.randint(-6, 26); 0 < x < PW - 3 and 0 < y < HC * G - 3 and M.__setitem__((slice(y, y + 2), slice(x, x + 2)), (112, 146, 74) if r.rand() < .6 else (176, 142, 78))
fora = np.ones((PH, PW), bool); fora[:HC * G] = False
# máscara de colisão em blocos de 8 px → retângulos justos (água, muros, móveis…)
Q = 8; qw, qh = PW // Q, PH // Q; bl = np.zeros((qh, qw), bool); liv = ~AGP; liv[PASSA] = True; liv[HC * G:] = False
for x0, y0, x1, y1 in LIVRE: liv[y0:y1, x0:x1] = True
bl |= cv2.resize((~liv).astype(np.uint8), (qw, qh), interpolation=cv2.INTER_AREA) > 0
bl = (~liv).reshape(qh, Q, qw, Q).mean((1, 3)) > .5
for x, y, w, h in SOL:
    x0, y0, x1, y1 = max(0, round(x / Q)), max(0, round(y / Q)), min(qw, max(round(x / Q) + 1, round((x + w) / Q))), min(qh, max(round(y / Q) + 1, round((y + h) / Q))); bl[y0:y1, x0:x1] = True
# bolsões onde o herói entraria e ficaria preso (não ligados ao começo) viram sólidos
ab = cv2.morphologyEx((~bl).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0; bl |= ~ab   # frestas onde o corpo do herói (18 px) não cabe viram sólidas
hx, hy = 2, 2; co = cv2.dilate(bl.astype(np.uint8), np.ones((hy, hx), np.uint8), anchor=(1, 1)) > 0; k, l = cv2.connectedComponents((~co).astype(np.uint8), connectivity=4); SP = (47, 68.6); a = l[int(SP[1] * G / Q), int(SP[0] * G / Q)]; bons = {a} | {l[(v[1] - 8) // Q, v[0] // Q] for v in INT.values()}; ok = np.isin(l, list(bons)) & ~co; ok = cv2.dilate(ok.astype(np.uint8), np.ones((hy, hx), np.uint8), anchor=(0, 0)) > 0; bolso = ~bl & ~ok; bl |= bolso; print("bolsões fechados (blocos):", int(bolso.sum()), "· livres:", int((~bl).sum()))
perto = cv2.dilate((~bl).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0; RET = []; use = bl & perto; feito = np.zeros_like(bl)
for y in range(qh):
    x = 0
    while x < qw:
        if use[y, x] and not feito[y, x]:
            x1 = x
            while x1 < qw and use[y, x1] and not feito[y, x1] and x1 - x < 120: x1 += 1
            y1 = y + 1
            while y1 < qh and use[y1, x:x1].all() and not feito[y1, x:x1].any(): y1 += 1
            feito[y:y1, x:x1] = True; [RET.append([v * Q, y * Q, (min(x1, v + 144) - v) * Q, (y1 - y) * Q]) for v in range(x, x1, 144)]; x = x1   # no máximo 1152 px: o mapa de caminhos ignora sólidos com mais de 1200
        else: x += 1
nav = (~co); print("retângulos de colisão:", len(RET), "· objetos:", len(O))
# composto para prévia, reflexo da margem e minimapa
comp = Image.fromarray(M).convert("RGBA")
for n, X, Y, fl, f, dp, *esc_ in sorted(O, key=lambda q: q[5]):
    im = im_(n); im = im.resize((round(im.width * esc_[0]), round(im.height * esc_[0])), Image.BOX) if esc_ else im; im = im.transpose(Image.FLIP_LEFT_RIGHT) if fl else im; comp.alpha_composite(im, (max(0, X - im.width // 2), max(0, Y - im.height))) if X - im.width // 2 >= 0 and Y - im.height >= 0 and X + im.width // 2 < PW else comp.paste(im, (X - im.width // 2, Y - im.height), im)
comp.convert("RGB").save(os.environ.get("KAGO_PREVIA", "/tmp/kago/previa.png")); C_ = np.array(comp.convert("RGB"))
REG = []; AD = "assets/pixel-art/agua"
for i, (x, y, w, h) in enumerate([(0, 28, 50, 27), (50, 0, 40, 56), (26, 50, 3, 22), (64, 53, 3, 19), (6, 18, 8, 5), (11, 55, 7, 5)]):
    X, Y, X1, Y1 = x * G, y * G, (x + w) * G, (y + h) * G; m = AGV[Y:Y1, X:X1]; nm = f"kagoshima-{i}"; Image.fromarray((m[::2, ::2] * 255).astype(np.uint8)).save(f"{AD}/{nm}-m.png", optimize=True)
    d = np.zeros(m.shape, np.int32); a = np.zeros(m.shape[1], np.int32)
    for yy in range(m.shape[0]): a = np.where(m[yy], a + 1, 0); d[yy] = a
    yy, xx = np.nonzero(m & (d < 74)); sy = np.clip(Y + yy - 2 * d[yy, xx] - 30, 0, PH - 1); rf = np.zeros((*m.shape, 4), np.uint8); rf[yy, xx, :3] = C_[sy, X + xx] * np.array((.72, .84, .96)); rf[yy, xx, 3] = np.clip(150 - d[yy, xx] * 2, 0, 150); Image.fromarray(rf[::2, ::2]).save(f"{AD}/{nm}-r.webp", quality=70, method=6); REG.append([nm, X, Y, X1 - X, Y1 - Y, "agua"])
E = 2; mp = np.zeros((HC * E, W * E, 3), np.uint8); cor = {0: (110, 134, 84), 1: (186, 178, 154), 2: (184, 150, 104), 3: (142, 98, 66)}
for v, q in cor.items(): mp[np.repeat(np.repeat(PISO[:HC] == v, E, 0), E, 1)] = q
mp[np.repeat(np.repeat(agua_c & (PISO[:HC] != 3) & ~np.isin(PISO[:HC], [1]), E, 0), E, 1)] = (78, 128, 164)
for X, Y in PH_: mp[(Y + 38) * E // G:(Y + 70) * E // G + 1, X * E // G:(X + 192) * E // G] = (206, 202, 186)
for n, X, Y, fl, f, dp, *_ in O:
    if Y > HC * G: continue
    im = im_(n)
    if n in PX or n.startswith("muro") or n == "rM": a, b = (X - im.width // 2) * E // G, (X + im.width // 2) * E // G; mp[max(0, Y * E // G - (3 if n in PX else 1)):Y * E // G, max(0, a):b] = (66, 62, 74) if n[0] != "r" and n != "aband" else (84, 66, 92)
    elif n[:3] in ("arv", "sal"): mp[max(0, Y * E // G - 2):Y * E // G, max(0, X * E // G - 1):X * E // G + 1] = (74, 106, 62)
Image.fromarray(mp).save(f"{OUT}/kg-mapa.png", optimize=True)
for f in os.listdir(OUT):
    if f.startswith(("kg-p", "kg-0", "kg-1", "kg-2", "kg-3", "kg-4", "kg-5", "kg-6", "kg-7", "kg-8")): os.remove(f"{OUT}/{f}")
CH = []
for y in range(0, PH, 512):
    for x in range(0, PW, 512):
        t = M[y:y + 512, x:x + 512]; fo = y >= HC * G
        if t.max() < 2 or (y >= HC * G and not any(x < (q[1] + q[3]) * G + 16 and x + 512 > q[1] * G - 16 and y < (q[2] + q[4]) * G + 30 and y + 512 > q[2] * G - 16 for q in SALAS.values())): continue
        i = Image.fromarray(t).quantize(256, method=Image.MEDIANCUT, dither=Image.NONE); i.save(f"{OUT}/kg-{x // 512}-{y // 512}.png", optimize=True); CH.append([x // 512, y // 512])
us = {n for n, *_ in O} | {"lantA", "lantV", "barco0", "barco1", "barcoT0", "barcoT1", "barcoT2", "baulA", "tecidos", "presA", "mascara", "caixH", "sake", "vasoC", "cestos", "ancora", "bandE", "pilha", "rochas", "caixP"}
FR = sorted([n for n in IMG if n.split("#")[0] in us], key=lambda n: -IMG[n].height); pg, PGS, x, y, lh = {}, [], 0, 0, 0; S_ = 1024
for n in FR:
    im = IMG[n]; w, h = im.width + 2, im.height + 2
    if not PGS or x + w > S_: x, y, lh = 0, y + lh if PGS else 0, 0
    if not PGS or y + h > S_: PGS.append((Image.new("RGBA", (S_, S_)), {})); x = y = lh = 0
    PGS[-1][0].paste(im, (x + 1, y + 1)); PGS[-1][1][n] = {"frame": {"x": x + 1, "y": y + 1, "w": im.width, "h": im.height}, "rotated": False, "trimmed": False, "sourceSize": {"w": im.width, "h": im.height}, "spriteSourceSize": {"x": 0, "y": 0, "w": im.width, "h": im.height}}; pg[n] = len(PGS) - 1; x += w; lh = max(lh, h)
for i, (im, fr) in enumerate(PGS): im = im.crop((0, 0, S_, im.getbbox()[3] + 1)); im.save(f"{OUT}/kg-p{i}.png", optimize=True); json.dump({"frames": fr, "meta": {"image": f"kg-p{i}.png", "size": {"w": im.width, "h": im.height}, "scale": "1"}}, open(f"{OUT}/kg-p{i}.json", "w"), separators=(",", ":"))
D = {"G": G, "world": {"cols": PW // 32, "rows": PH // 32}, "hc": HC * G, "ch": CH, "pg": pg, "o": O, "sol": RET, "luz": LUZ, "bal": sorted(BAL), "portas": PORTAS, "casas": REFUGIO, "esc": ESCI, "int": INT, "set": {k: [v[0], *[q * G for q in v[1:]]] for k, v in SET.items()}, "salas": {k: [v[0], *[q * G for q in v[1:5]], v[5]] for k, v in SALAS.items()}, "agua": REG, "piso": ["".join(map(str, l)) for l in PISO[:HC]]}
open("scripts/source/kagoshima-data.js", "w").write("/* gerado por scripts/build_kagoshima.py — não editar à mão */\nconst __KG = " + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + ";\n")
Image.fromarray(np.where(np.repeat(np.repeat(bl, Q, 0), Q, 1)[..., None], (C_ * .55 + np.array((110, 0, 0))).astype(np.uint8), C_)).save("/tmp/kago/col.png"); print("setores", len(SET), "interiores", len(SALAS), "chão", len(CH), "páginas", len(PGS), {k: v for k, v in PORTAS.items()})
