#!/usr/bin/env python3
"""O Lado Oculto da Floresta (p216.426): monta a região exclusiva da Araí a partir das peças de scripts/art-src/mata (gerar_mata.py) e da natureza da
Aldeia da Mata (assets/pixel-art/aldeia). Uso: python3 scripts/build_mata.py
Saída: assets/pixel-art/mata/{mt-X-Y.png (chão, 512 px), mto-X-Y.png (copas fechadas, por cima), mt-p<n>.png/json (peças), mt-mapa.png} , assets/pixel-art/agua/mata-* e scripts/source/mata-data.js"""
import glob, json, math, os, random
import cv2, numpy as np
from PIL import Image
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D, AL, OUT = "scripts/art-src/mata", "assets/pixel-art/aldeia", "assets/pixel-art/mata"; os.makedirs(OUT, exist_ok=True)
G, W, HC, H = 48, 104, 90, 121; PW, PH = W * G, H * G; PC = HC * G; rnd = random.Random(7); R_ = np.random.RandomState(7)
def low(sc, seed, h=PC): q = np.random.RandomState(seed).rand(h // sc + 3, PW // sc + 3).astype(np.float32); return cv2.resize(q, (PW, h), interpolation=cv2.INTER_CUBIC)
N1, N2, N3 = low(130, 1), low(30, 2), low(6, 3); YY, XX = np.mgrid[0:PC, 0:PW].astype(np.int32)
# ── 1. geografia (células de 48 px; y cresce para o sul) ──
SET = {"entrada": ("Boca da Mata", 36, 70, 28, 20), "orquideas": ("Clareira das Orquídeas", 2, 70, 34, 20), "silencio": ("Aldeia do Silêncio", 2, 44, 40, 26), "raizes": ("Encruzilhada das Raízes", 42, 44, 22, 26), "cinzas": ("Aldeia das Cinzas", 64, 44, 38, 46), "santuario": ("Santuário das Águas", 2, 4, 46, 40), "podre": ("Mata Adoecida", 48, 22, 54, 22), "caipora": ("Domínio da Caipora", 48, 4, 54, 18)}
q4 = lambda v: round(v * G / 4)
def curva(P):                                                                 # curva suave que passa pelos pontos
    P = [P[0], *P, P[-1]]; o = []
    for i in range(1, len(P) - 2):
        a, b, c, d = (np.array(P[i + k], np.float32) for k in (-1, 0, 1, 2))
        for t in np.linspace(0, 1, 14, endpoint=False): o.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    o.append(np.array(P[-2], np.float32)); return o
def tela(): return np.zeros((PC // 4, PW // 4), np.uint8)
def clar(m, x, y, rx, ry, v=255): cv2.ellipse(m, (q4(x), q4(y)), (q4(rx), q4(ry)), 0, 0, 360, v, -1)
def trilha(m, P, w, v=255): cv2.polylines(m, [np.array([[q4(a), q4(b)] for a, b in curva(P)], np.int32)], False, v, max(1, q4(w)), cv2.LINE_8)
def org(m, f=9, r=.5, r3=.16): return (cv2.resize(cv2.blur(m, (f, f)), (PW, PC), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255 + (N2 - .5) * r + (N3 - .5) * r3) > .5
CL = [(52, 81.4, 9, 4.6), (52, 66.6, 6.5, 3.4), (28, 83.4, 5, 3), (53, 57, 8, 6), (23, 58, 14.5, 9.6), (83.5, 60, 15.5, 10.6), (24, 29, 19, 13.4), (34, 37, 6, 4), (71, 33, 13, 8), (87, 34, 10, 7), (74, 13.4, 15.6, 8.4), (60, 30, 4.6, 3), (98, 46.4, 4, 3), (31, 69, 6, 2.8), (12, 72.4, 3.6, 2.4)]
TR = [([(44, 39.6), (45.4, 34), (42.4, 28), (38, 25.4)], 2), ([(52, 85), (52, 81), (53, 77), (52, 72), (52, 66), (53, 60)], 3), ([(45, 83), (39, 81.5), (34, 84), (28, 83)], 1.9), ([(47, 57), (42, 56), (36, 57.5), (30, 58)], 2.8), ([(60, 57.6), (66, 58), (72, 60), (80, 60)], 3), ([(21, 50), (19, 45), (22, 41), (23, 38)], 2.4), ([(50, 52), (47, 45), (42, 38.4), (36, 37)], 2.4), ([(57, 53), (61, 46), (65, 41), (68, 37)], 2.8), ([(84, 51), (87, 46), (85, 41), (86, 38)], 2.4), ([(73, 27), (71.4, 23.6), (73, 20)], 3), ([(27, 66), (28, 69), (32, 69)], 2.2), ([(92, 53), (96, 50), (98, 47)], 1.8), ([(62, 31), (65, 32), (68, 33)], 2.4), ([(17, 65), (13, 69), (12, 72)], 1.8), ([(28, 83), (22, 80), (15, 77), (12, 73)], 1.7)]
mL = tela(); [clar(mL, *q) for q in CL]; [trilha(mL, *q) for q in TR]; LIV = org(mL)
RIOP = [(34, 29), (39.6, 33), (41.4, 38.4), (42.6, 46), (41.6, 56), (42, 63), (45, 69.6), (52, 72.2), (62, 73), (73, 76.6), (88, 78), (104, 80.4)]
mR = tela(); trilha(mR, RIOP, 2.7); clar(mR, 23.6, 24.6, 11.6, 6.6); clar(mR, 30, 27, 6, 4); clar(mR, 29.4, 71.4, 4.4, 1.7); clar(mR, 78, 36.6, 4.6, 2.5); trilha(mR, [(29, 72), (36, 72.6), (43, 68)], 2)
AG = org(mR, 7, .26, .08); m = tela(); clar(m, 24, 29.6, 2.5, 1.4); clar(m, 17.6, 25.4, 1.2, .7); ILHA = org(m, 5, .2, .08); AG &= ~ILHA; LIV |= ILHA
lbl, st_, *_ = cv2.connectedComponentsWithStats((~AG).astype(np.uint8), connectivity=4)[1:]; AG |= np.isin(lbl, [i for i in range(1, len(st_)) if st_[i, 4] < 1200])
LIV |= (cv2.dilate(AG.astype(np.uint8), np.ones((37, 37), np.uint8)) > 0) & (N1 > .3)      # margem aberta em boa parte do rio
LIV &= ~AG
# pontes: [x, y, vertical]
PT = [(41.75, 56.5, 0), (41.35, 38, 0), (52.55, 72.45, 1)]; PONTE = np.zeros((PC, PW), bool)
for x, y, v in PT: a, b = (27, 100) if v else (92, 26); X, Y = round(x * G), round(y * G); PONTE[Y - b:Y + b, X - a:X + a] = True
# ── 2. chão ──
PAL = np.array([(24, 44, 34), (32, 58, 38), (42, 74, 42), (56, 92, 46), (74, 112, 52), (98, 134, 60)], np.float32)
fr = lambda s, a: np.repeat(np.random.RandomState(s).randint(0, a, PW // 2 + 1), 2)[:PW]
dB = cv2.distanceTransform(cv2.resize(LIV.astype(np.uint8), (PW // 4, PC // 4), interpolation=cv2.INTER_NEAREST), cv2.DIST_L2, 3); dB = cv2.resize(dB, (PW, PC), interpolation=cv2.INTER_LINEAR) * 4     # px até a mata
dF = cv2.distanceTransform(cv2.resize((~(LIV | AG)).astype(np.uint8), (PW // 4, PC // 4), interpolation=cv2.INTER_NEAREST), cv2.DIST_L2, 3); dF = cv2.resize(dF, (PW, PC), interpolation=cv2.INTER_LINEAR) * 4  # px mata adentro
v = .45 * N1 + .42 * N2 + .13 * N3 + np.clip(dB / 190, 0, 1) * .42 - .12; NV = np.clip(np.where(LIV | AG, 1 + v * 4.6, .9 - dF / 160 + N2 * .5), 0, 5).astype(np.int8); M = np.zeros((PH, PW, 3), np.uint8)
def franja(m, s, a=6): o = m.copy(); f = fr(s, a); [np.logical_or(o[k:], m[:-k] & (f >= k)[None], out=o[k:]) for k in range(1, a)]; return o      # borda em lâminas de capim (sempre para baixo)
C = np.repeat(np.repeat(PAL[0][None, None].astype(np.uint8), PC, 0), PW, 1)
for i in range(1, 6): C[franja(NV >= i, 20 + i)] = PAL[i]
del v
def mancha(P, s, r=.9, w=None): m = tela(); [trilha(m, q, w or 1.5) if isinstance(q, list) else clar(m, *q) for q in P]; return org(m, 7, r, .26)
TER = np.array([(82, 58, 44), (108, 76, 54), (132, 94, 64), (152, 110, 74)], np.float32)
def terra(m, pal=TER):
    m = m & LIV & (dB > 5); u = np.clip(1 + (N2 * 1.5 + N1 * .9 + N3 * .5), 0, 3.99).astype(np.int8); C[m] = pal[u[m]]
    e = m & ~(cv2.erode(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0); C[e] = pal[0] * .82; g = franja(~m, 31, 5) & m; g &= ~franja(~m, 31, 1); up = np.zeros_like(m); up[7:] = m[:-7]; s = m & ~up; C[s] = (C[s] * .78).astype(np.uint8); C[g & (dB > 8)] = PAL[2]
    return m
CAM = [([(52, 85), (52, 81), (53, 77), (52, 72), (52, 66), (53, 59)], 1.3), ([(53, 58), (47, 57), (42, 56.2), (36, 57.4), (24, 58)], 1.25), ([(53, 58), (60, 57.6), (66, 58), (72, 60), (82, 60)], 1.35), ([(22, 57), (21, 50), (19, 45), (22, 41), (24, 38)], .95), ([(52, 55), (47, 45), (42, 38.5), (36, 37), (28, 38.4)], .95), ([(55, 54), (61, 46), (65, 41), (68, 36)], 1.15), ([(84, 58), (84, 51), (87, 46), (85, 41), (86, 36)], .95), ([(70, 34), (73, 27), (71.4, 23.6), (73, 19)], 1.2), ([(25, 60), (27, 66), (28, 69), (31, 69)], .8), ([(12, 57), (23, 58), (34, 59)], 1.2), ([(23, 51), (23, 66)], 1), ([(72, 60), (94, 62)], 1.3), ([(83, 54), (82, 68)], 1.1)]
m = tela(); [trilha(m, *q) for q in CAM]; clar(m, 23, 58, 4.4, 2.8); clar(m, 82.4, 60, 4, 2.6); clar(m, 52, 82, 2.6, 1.6); [clar(m, x + (0 if v else k * 1.95), y + (k * 2.1 if v else 0), *((1, .75) if v else (.75, .85))) for x, y, v in PT for k in (-1, 1)]; TERRA = terra(org(m, 7, .62, .24))
m = tela(); clar(m, 24, 33.4, 9, 1.4); clar(m, 34, 30.6, 2.4, 2.4); clar(m, 13, 30, 2.6, 2); clar(m, 31, 70, 4, 1.2); terra(org(m, 7, .8, .3), np.array([(150, 122, 82), (176, 148, 102), (196, 168, 118), (210, 184, 134)], np.float32))   # areia da margem
QU = tela(); clar(QU, 84, 60, 13, 8.6); QUE = org(QU, 25, .9, .3) & LIV & (N1 * .5 + N2 * .5 > .4); C[QUE] = np.array([(30, 28, 30), (42, 38, 38), (58, 50, 48), (74, 62, 56)], np.float32)[np.clip(N2 * 2.4 + N3 * 1.4, 0, 3.99).astype(np.int8)[QUE]]; e = franja(QUE, 44, 5) & ~QUE & LIV; C[e] = (C[e] * .66).astype(np.uint8)
# corrupção: escurece e puxa para o violeta, com veios
K = tela(); clar(K, 74, 13.4, 19, 12); clar(K, 78, 33, 22, 10); clar(K, 60, 30, 5, 4); trilha(K, [(68, 37), (62, 45)], 3); COR = np.clip(cv2.resize(cv2.blur(K, (61, 61)), (PW, PC), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255 * 1.25 + (N1 - .5) * .5 + (N2 - .5) * .3 - .1, 0, 1); COR = np.round(COR * 5) / 5
l = C.astype(np.float32).mean(2, keepdims=True); C = np.clip(C * (1 - COR[..., None] * .62) + l * np.array((.56, .4, .82), np.float32) * COR[..., None] * .62, 0, 255).astype(np.uint8); del l
veio = np.abs(cv2.resize(np.random.RandomState(9).rand(PC // 74 + 3, PW // 74 + 3).astype(np.float32), (PW, PC), interpolation=cv2.INTER_CUBIC) - .5 + (N2 - .5) * .22); VE = (veio < .008) & (COR > .7) & LIV & (N2 > .42); C[(veio < .02) & (COR > .7) & LIV & (N2 > .42)] = (26, 16, 38); C[VE] = (122, 66, 196); del veio
# água: fundo escuro no meio, claro na beira, barranco no lado norte
dA = cv2.distanceTransform(cv2.resize(AG.astype(np.uint8), (PW // 4, PC // 4), interpolation=cv2.INTER_NEAREST), cv2.DIST_L2, 3); dA = cv2.resize(dA, (PW, PC), interpolation=cv2.INTER_LINEAR) * 4
AP = np.array([(74, 164, 158), (46, 132, 138), (32, 104, 122), (22, 78, 104), (16, 58, 86)], np.float32); u = np.clip(dA / 26 + (N2 - .5) * 2.2 + (N3 - .5) * .7, 0, 4.99).astype(np.int8); C[AG] = AP[u[AG]]
PO = AG & (COR > .4); C[PO] = np.array([(120, 78, 150), (88, 52, 118), (66, 38, 94), (48, 28, 72), (36, 22, 56)], np.float32)[u[PO]]
for k, cor in ((1, (38, 28, 26)), (2, (74, 54, 42)), (3, (92, 68, 50)), (4, (92, 68, 50)), (5, (74, 54, 42)), (6, (58, 42, 36)), (7, (44, 32, 30)), (8, (44, 32, 30)), (9, (30, 26, 34)), (10, (150, 214, 204)), (11, (112, 190, 184))):
    s = np.zeros_like(AG); s[k:] = ~AG[:-k]; s &= AG
    if k > 1: p = np.zeros_like(AG); p[k - 1:] = ~AG[:-(k - 1)]; s &= ~p
    C[s] = np.where((PO[s])[:, None], np.array(cor) * np.array((.8, .6, 1)), np.array(cor)).astype(np.uint8)
e = AG & (cv2.erode(AG.astype(np.uint8), np.ones((5, 5), np.uint8)) == 0) & (dA < 4); s = np.zeros_like(AG); s[11:] = ~AG[:-11]; e &= ~s; C[e] = np.where(PO[e][:, None], (150, 104, 180), (134, 206, 196)).astype(np.uint8)
e = ~AG & (cv2.dilate(AG.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0); C[e] = (C[e] * .62).astype(np.uint8)
AGV = AG.copy(); M[:PC] = C; del C, u, s, e
# ── 3. peças ──
def limpa(im): a = np.array(im.convert("RGBA")); a[a[..., 3] < 118] = 0; a[a[..., 3] > 0, 3] = 255; return Image.fromarray(a)
IMG = {}
for f in glob.glob(f"{D}/*-*.png"):
    n = os.path.basename(f)[:-4]
    if n.startswith("mov-"): continue
    im = limpa(Image.open(f)); IMG[n] = im.crop(im.getbbox())
for f in glob.glob(f"{AL}/nat-*.png") + [f"{AL}/{n}.png" for n in ("canoa", "jirau", "rede")]: im = limpa(Image.open(f)); IMG[os.path.basename(f)[:-4]] = im.crop(im.getbbox())
def tinge(n, k, d): a = np.array(IMG[n]).astype(np.float32); l = a[..., :3].mean(2, keepdims=True); a[..., :3] = a[..., :3] * (1 - k) + l * np.array(d) * k; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
for n in ("arv-copa-0", "arv-copa-1", "arv-escura-1", "arv-escura-2", "arv-alta-0", "arv-alta-3", "folhagem-0", "folhagem-1", "folhagem-6", "nat-margem1", "nat-margem3", "gigante2-0"): IMG["x" + n] = tinge(n, .72, (.8, .62, .98))     # a mesma mata, adoecida
for n in ("arv-copa-0", "arv-copa-2", "folhagem-1", "folhagem-6"): IMG["q" + n] = tinge(n, .8, (.72, .62, .54))
BAL = {}
def balanco(n, amp=1.6):                                                       # vento: três quadros, linhas deslocadas em px inteiros, mais no alto
    im = np.array(IMG.pop(n)); h, w = im.shape[:2]; B = 4
    for k, f in enumerate((-1, 0, 1)):
        o = np.zeros((h, w + B * 2, 4), np.uint8)
        for y in range(h): t = max(0, 1 - y / h - .18) / .82; d = round(f * amp * t + .7 * f * math.sin(y * .16) * t); o[y, B + d:B + d + w] = im[y]
        IMG[f"{n}#{k}"] = Image.fromarray(o)
    BAL[n] = 1
for n in list(IMG):
    if n.lstrip("xq").startswith(("arv-copa", "arv-alta", "arv-escura", "arv-ipe", "nat-bananeira", "nat-palmeira", "nat-margem", "nat-sumauma", "folhagem", "flores", "gigante", "cipo", "morta")) and n not in ("flores-15", "flores-9"): balanco(n, 2.2 if "folhagem" in n or "margem" in n or "flores" in n else 1.6)
im_ = lambda n: IMG.get(n) or IMG[n + "#1"]
ESC = {}                                                                       # medidas: 48 px = 1,70 m
def esc(p, e): ESC.update({n.split("#")[0]: e for n in IMG if n.startswith(p)})
for p, e in (("flores", .52), ("folhagem", .74), ("xfolhagem", .74), ("qfolhagem", .7), ("cogumelo", .46), ("morta", .72), ("utensilio", .54), ("pessoal", .52), ("movel", .74), ("rocha", .8), ("raiz-olho", .8), ("cerimonia", .95), ("totem", .8), ("tronco", .86), ("nat-margem", .72), ("xnat-margem", .72), ("nat-vitoria", .56), ("nat-bananeira", .95), ("movel-0", .95), ("movel2-3", .86), ("movel2-1", .82), ("movel2-7", .66), ("movel-3", .52), ("movel-8", .56), ("movel2-6", .72), ("cerca", .8), ("jirau", .95), ("utensilio-24", .6)): esc(p, e)
# ── 4. colocação ──
O, LUZ, SOL, ELI, PORTAS, FOGO, POI = [], [], [], [], {}, [], {}
SOMB = np.zeros((PH, PW), np.uint8)
def sombra(im, X, Y, k=1.):
    A = np.array(im.getchannel("A")).astype(np.float32) / 255; h, w = A.shape; kx, ky = .4, .22; W2, H2 = int(w + kx * h) + 6, int(ky * h) + 8; d = cv2.warpAffine(A, np.float32([[1, -kx, kx * h + 2], [0, -ky, ky * h + 2]]), (W2, H2), flags=cv2.INTER_AREA); x0, y0 = X - w // 2 - 2, Y - 6; xa, ya, xb, yb = max(0, x0), max(0, y0), min(PW, x0 + W2), min(PH, y0 + H2)
    if xb > xa and yb > ya: q = SOMB[ya:yb, xa:xb]; np.maximum(q, (d[ya - y0:yb - y0, xa - x0:xb - x0] * 255 * k).clip(0, 255).astype(np.uint8), out=q)
def pos(n, x, y, s=None, fl=0, f=None, dp=None, sm=1, sobe=0, e=None):          # base no chão em (x, y) células; s = pé sólido (raio x, raio y) em px ou False
    im = im_(n); X, Y = round(x * G), round(y * G); e = e or ESC.get(n, 1); w, h = round(im.width * e), round(im.height * e); O.append([n, X, Y - sobe, fl, 1 if (f if f is not None else h > 96) else 0, dp if dp is not None else Y] + ([e] if e != 1 else []))
    if s is None: s = (w * .4, max(5, min(12, w * .16)))
    s and ELI.append([X, Y - s[1] * .9, s[0], s[1]]); sm and sombra(im if e == 1 else im.resize((w, h), Image.BOX), X, Y, sm); return X, Y, w, h
def tronco_(n, x, y, **k): b = n.lstrip("xq"); r = (30, 11) if "gigante" in b else (22, 9) if "escura" in b or "ipe" in b or "sumauma" in b else (13, 7) if "copa" in b else (11, 6); return pos(n, x, y, s=k.pop("s", r), **k)
def casa(n, x, y, px, py, porta=None, pol=None, e=1):                           # px,py: soleira da porta dentro do desenho recortado
    X, Y, w, h = pos(n, x, y, s=False, e=e, f=1); L, T = X - w // 2, Y - h
    if pol: SOL.append(("pol", [(L + a * e, T + b * e) for a, b in pol]))
    else: ELI.append([X, Y - w * .2, w * .47, w * .2])
    if porta: PORTAS[porta] = [round(L + px * e), round(T + py * e)]
    return X, Y
def lista(L): [pos(q[0], q[1], q[2], **(q[3] if len(q) > 3 else {})) for q in L]
def fogo(x, y, e=1., s=(13, 7)): FOGO.append([round(x * G), round(y * G), e]); s and ELI.append([round(x * G), round(y * G) - 5, s[0] * e, s[1] * e]); LUZ.append([round(x * G), round(y * G) - 26, round(150 * e), 0xff8a3a])
def reserva(x, y, rx, ry): cv2.ellipse(RES, (q4(x), q4(y)), (q4(rx), q4(ry)), 0, 0, 360, 255, -1)
RES = tela(); [trilha(RES, q[0], q[1] + .5) for q in CAM]                        # onde a vegetação solta não entra
exec(open("scripts/build_mata_lugares.py").read())
# ── 5. mata: borda viva (peças), miolo fechado (pintado: por baixo ao norte, por cima ao sul) ──
F = ~(LIV | AG | PONTE); F4 = cv2.resize(F.astype(np.uint8), (PW // 4, PC // 4), interpolation=cv2.INTER_NEAREST) > 0; A4 = ~F4; up = np.full(F4.shape, 9999, np.int32); dn = up.copy(); a = np.full(F4.shape[1], 9999, np.int32)
for y in range(F4.shape[0]): a = np.where(A4[y], 0, np.minimum(a + 4, 9999)); up[y] = a
a[:] = 9999
for y in range(F4.shape[0] - 1, -1, -1): a = np.where(A4[y], 0, np.minimum(a + 4, 9999)); dn[y] = a
d4 = cv2.distanceTransform(F4.astype(np.uint8), cv2.DIST_L2, 5) * 4; c4 = cv2.resize(COR, (PW // 4, PC // 4), interpolation=cv2.INTER_NEAREST); q4_ = cv2.resize(cv2.blur(QU, (41, 41)), (PW // 4, PC // 4)) / 255.
sabor = lambda X, Y: "x" if c4[min(Y // 4, PC // 4 - 1), min(X // 4, PW // 4 - 1)] > .42 else "q" if q4_[min(Y // 4, PC // 4 - 1), min(X // 4, PW // 4 - 1)] > .3 else ""
ARV = {"": ["arv-copa-0", "arv-copa-1", "arv-copa-2", "arv-copa-3", "arv-copa-1", "arv-escura-0", "arv-escura-1", "arv-escura-2", "arv-escura-3", "arv-alta-0", "arv-alta-1", "arv-alta-2", "arv-alta-3", "nat-sumauma0", "nat-sumauma2", "nat-sumauma3", "nat-palmeira0", "nat-palmeira2", "nat-palmeira3", "nat-bananeira1", "nat-bananeira3", "arv-copa-0", "arv-copa-2", "arv-copa-3", "arv-escura-1", "arv-alta-1", "nat-palmeira1"],
       "x": ["xarv-copa-0", "xarv-copa-1", "xarv-escura-1", "xarv-escura-2", "xarv-alta-0", "xarv-alta-3", "retorcida-0", "retorcida-1", "retorcida-2", "retorcida-3"], "q": ["arv-queimada-0", "arv-queimada-1", "arv-queimada-2", "arv-queimada-3", "qarv-copa-0", "qarv-copa-2", "arv-copa-1", "arv-escura-1"]}
ARB = {"": ["folhagem-0", "folhagem-1", "folhagem-2", "folhagem-4", "folhagem-5", "folhagem-6", "folhagem-6", "folhagem-7", "folhagem-1", "nat-margem1", "nat-margem3", "folhagem-3", "folhagem-8"], "x": ["xfolhagem-0", "xfolhagem-1", "xfolhagem-6", "xfolhagem-6", "xnat-margem1", "xnat-margem3", "morta-0", "morta-11", "morta-13", "morta-3", "morta-1"], "q": ["qfolhagem-1", "qfolhagem-6", "morta-3", "folhagem-6"]}
class Malha:
    def __init__(s, c): s.c, s.g = c, {}
    def livre(s, X, Y, d): a, b = X // s.c, Y // s.c; k = math.ceil(d / s.c); return all((X - p) ** 2 + ((Y - q) * 1.35) ** 2 >= d * d for i in range(a - k, a + k + 1) for j in range(b - k, b + k + 1) for p, q in s.g.get((i, j), ()))
    def poe(s, X, Y): s.g.setdefault((X // s.c, Y // s.c), []).append((X, Y))
MA, MB = Malha(40), Malha(24); FUNDO, CIMA = [], []; FAIXA = 170
P = np.argwhere(F4); R_.shuffle(P)
for y, x in P[:260000]:                                                        # árvores
    X, Y = int(x) * 4 + 2, int(y) * 4 + 2; d = d4[y, x]
    if d < 16 or RES[y, x] or up[y, x] < 74 and d < 60 and rnd.random() < .93 or not MA.livre(X, Y, 58 if d < FAIXA else 50): continue
    sb = sabor(X, Y); n = f"arv-ipe-{rnd.randint(0, 3)}" if sb == "" and rnd.random() < .018 else rnd.choice(ARV[sb]); MA.poe(X, Y); MB.poe(X, Y)
    if d < FAIXA: tronco_(n, X / G, Y / G, fl=rnd.random() < .5, sm=.8 if d < 70 else 0, s=False)
    else: (CIMA if up[y, x] < dn[y, x] else FUNDO).append((n, X, Y, rnd.random() < .5))
B4 = np.argwhere(F4 & (d4 < 40)); R_.shuffle(B4)
for y, x in B4:                                                                # rodapé da mata: folhagem cerrada bem na beira
    X, Y = int(x) * 4 + 2, int(y) * 4 + 2
    if RES[y, x] or not MB.livre(X, Y, 30): continue
    MB.poe(X, Y); pos(rnd.choice(ARB[sabor(X, Y)]), X / G, Y / G, s=False, fl=rnd.random() < .5, sm=.5 if d4[y, x] < 20 else 0, f=0)
print("mata: vivas", len(O), "fundo", len(FUNDO), "por cima", len(CIMA))
def cola(dst, n, X, Y, fl, k):                                                  # pinta a árvore direto na tela, escurecida
    im = np.array(im_(n)); im = im[:, ::-1] if fl else im; h, w = im.shape[:2]; x0, y0 = X - w // 2, Y - h; xa, ya, xb, yb = max(0, x0), max(0, y0), min(PW, x0 + w), min(PC, Y)
    if xb <= xa or yb <= ya: return
    s = im[ya - y0:yb - y0, xa - x0:xb - x0]; m = s[..., 3] > 0; t = dst[ya:yb, xa:xb]; t[m] = np.dstack([np.clip(s[..., :3] * k, 0, 255), s[..., 3]])[m][:, :dst.shape[2]] if dst.shape[2] == 4 else np.clip(s[..., :3][m] * k, 0, 255)
for n, X, Y, fl in sorted(FUNDO, key=lambda q: q[2]): cola(M[:PC], n, X, Y, fl, .5)
TOPO = np.zeros((PC, PW, 4), np.uint8)
for n, X, Y, fl in sorted(CIMA, key=lambda q: q[2]): cola(TOPO, n, X, Y, fl, .56)
# ── 6. vida miúda nas clareiras ──
SOLTA = Malha(24); PQ = {"": [f"flores-{i}" for i in (0, 0, 5, 5, 6, 7, 10, 11, 13, 1, 2, 3, 4, 8, 12, 14)], "x": ["morta-0", "morta-3", "morta-5", "morta-6", "morta-8", "morta-10", "morta-14", "morta-4"], "q": ["morta-3", "flores-5", "morta-7"]}; CH_ = {"": [f"cogumelo-{i}" for i in (0, 1, 3, 10, 20, 21, 22, 22, 23, 24, 2, 15)] + ["flores-9", "flores-15", "flores-15"], "x": ["cogumelo-18", "cogumelo-19", "cogumelo-21", "cogumelo-24", "cogumelo-14"], "q": ["cogumelo-21", "cogumelo-24", "flores-15"]}
L4 = np.argwhere((cv2.resize((LIV & (dB > 12)).astype(np.uint8), (PW // 4, PC // 4), interpolation=cv2.INTER_NEAREST) > 0) & (RES == 0)); R_.shuffle(L4); nv = 0
for y, x in L4[:26000]:
    X, Y = int(x) * 4 + 2, int(y) * 4 + 2; k = N1[Y, X] * .6 + N2[Y, X] * .5; s = sabor(X, Y); perto = dB[Y, X] < 80
    if k < (.42 if perto else .6) or not SOLTA.livre(X, Y, 30 if perto else 44): continue
    SOLTA.poe(X, Y); nv += 1; t = rnd.random()
    if t < .62: pos(rnd.choice(PQ[s]), X / G, Y / G, s=False, sm=.5, f=0, fl=rnd.random() < .5)
    elif t < .72 and s != "q": pos(rnd.choice(ARB[s]), X / G, Y / G, s=(8, 5), f=0, fl=rnd.random() < .5, e=.62)
    else: n = rnd.choice(CH_[s]); im = im_(n); e = ESC.get(n, 1); im = limpa(im.resize((max(3, round(im.width * e)), max(3, round(im.height * e))), Image.LANCZOS)); cola(M[:PC], "_", X, Y, 0, 1) if 0 else M.__setitem__((slice(max(0, Y - im.height), Y), slice(max(0, X - im.width // 2), max(0, X - im.width // 2) + im.width)), np.where((np.array(im)[-(Y - max(0, Y - im.height)):, :, 3:] > 0), np.array(im)[-(Y - max(0, Y - im.height)):, :, :3], M[max(0, Y - im.height):Y, max(0, X - im.width // 2):max(0, X - im.width // 2) + im.width]) if X + im.width < PW else M[max(0, Y - im.height):Y, max(0, X - im.width // 2):max(0, X - im.width // 2) + im.width])
r = np.random.RandomState(5); cap = LIV & ~TERRA & ~QUE & (dB > 6)
for _ in range(52000):                                                          # lâminas de capim
    x, y = r.randint(8, PW - 12), r.randint(10, PC - 12)
    if not cap[y, x]: continue
    k = COR[y, x]; cor = np.array(((126, 158, 74), (88, 126, 56), (40, 72, 42))[r.randint(3)], np.float32) * (1 - k * .6) + np.array((92, 70, 120)) * k * .5
    for dx, hh in ((-2, 2 + r.randint(2)), (0, 3 + r.randint(4)), (2, 2 + r.randint(3))): M[y - hh:y, x + dx] = cor
s = cv2.blur(SOMB[:PC], (3, 3)).astype(np.float32) / 255; s = np.round(s * 4) / 4; s[AG] *= .5; M[:PC] = (M[:PC] * (1 - s[..., None] * .42)).astype(np.uint8); s = SOMB[PC:].astype(np.float32) / 255; M[PC:] = (M[PC:] * (1 - s[..., None] * .36)).astype(np.uint8)
# ── 7. colisão em blocos de 8 px ──
Q = 8; qw, qh = PW // Q, PH // Q; liv = np.zeros((PH, PW), np.uint8); liv[:PC] = cv2.dilate(LIV.astype(np.uint8), np.ones((17, 17), np.uint8)) & ~AG; liv[:PC][PONTE] = 1
for f_ in SALA_PISO: f_(liv)
sol = np.zeros((PH, PW), np.uint8)
for X, Y, a, b in ELI: cv2.ellipse(sol, (round(X), round(Y)), (max(4, round(a)), max(3, round(b))), 0, 0, 360, 1, -1)
for t, p in SOL: cv2.fillPoly(sol, [np.array(p, np.int32)], 1) if t == "pol" else cv2.rectangle(sol, (p[0], p[1]), (p[0] + p[2], p[1] + p[3]), 1, -1)
sol[:PC][PONTE] = 0; bl = (liv.reshape(qh, Q, qw, Q).mean((1, 3)) < .5) | (sol.reshape(qh, Q, qw, Q).mean((1, 3)) > .34)
ab = cv2.morphologyEx((~bl).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0; bl |= ~ab
k, l = cv2.connectedComponents((~bl).astype(np.uint8), connectivity=4); a = l[int(82 * G / Q), int(52 * G / Q)]; bons = {a} | {l[(v[1] - 14) // Q, v[0] // Q] for v in INT.values()}; bol = ~bl & ~np.isin(l, list(bons)); print("bolsões fechados:", int(bol.sum()), "blocos · alcançáveis:", int((l == a).sum())); bl |= bol
perto = cv2.dilate((~bl).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0; RET = []; use = bl & perto; feito = np.zeros_like(bl)
for y in range(qh):
    x = 0
    while x < qw:
        if use[y, x] and not feito[y, x]:
            x1 = x
            while x1 < qw and use[y, x1] and not feito[y, x1] and x1 - x < 144: x1 += 1
            y1 = y + 1
            while y1 < qh and use[y1, x:x1].all() and not feito[y1, x:x1].any(): y1 += 1
            feito[y:y1, x:x1] = True; RET.append([x * Q, y * Q, (x1 - x) * Q, (y1 - y) * Q]); x = x1
        else: x += 1
print("retângulos:", len(RET), "objetos:", len(O))
for nm, (X, Y) in PORTAS.items():                                               # toda porta tem de ser alcançável por fora
    j = l[max(0, Y // Q - 1):Y // Q + 6, X // Q - 3:X // Q + 4]; (j == a).any() or print("!! porta inacessível", nm, X, Y)
# ── 8. prévia, reflexos, minimapa ──
comp = Image.fromarray(M).convert("RGBA")
for n, X, Y, fl, f, dp, *es in sorted(O, key=lambda q: q[5]):
    im = im_(n); im = im.resize((max(1, round(im.width * es[0])), max(1, round(im.height * es[0]))), Image.BOX) if es else im; im = im.transpose(Image.FLIP_LEFT_RIGHT) if fl else im; comp.paste(im, (X - im.width // 2, Y - im.height), im)
C_ = np.array(comp.convert("RGB")); m = TOPO[..., 3] > 0; C_[:PC][m] = TOPO[..., :3][m]; Image.fromarray(C_).save("/tmp/mata/previa.png")
REG = []; AD = "assets/pixel-art/agua"
# p216.434: a distância até a margem sai do mapa inteiro (antes recomeçava na borda de cada recorte e desenhava uma faixa reta), cada pixel de água pertence a
# um recorte só, e o reflexo some aos poucos. Na queda-d'água, em vez da cachoeira de cabeça para baixo, só o clarão dela, com as bordas diluídas.
_W = AGV & ~PONTE[:PC]; _D = np.zeros((PC, PW), np.int16); a_ = np.zeros(PW, np.int16); _U = np.zeros((PC, PW), bool); _cx, _cy = POI["cachoeira"]
for yy in range(PC): a_ = np.where(_W[yy], a_ + 1, 0).astype(np.int16); _D[yy] = a_
def reflexo(X, Y, m, d):
    A = 116; yy, xx = np.nonzero(m & (d < A)); q = d[yy, xx].astype(np.int32); sy = np.clip(Y + yy - 2 * q - 6, 0, PC - 1); rf = np.zeros((*m.shape, 4), np.uint8); rf[yy, xx, :3] = C_[sy, X + xx] * np.array((.62, .8, .86)); al = 132 * (1 - q / A) ** 1.25
    u = np.abs(X + xx - _cx + (N2[Y + yy, X + xx] - .5) * 26) / 74.; k = (u < 1.25) & (np.abs(Y + yy - _cy - 60) < 190); w = np.clip(1.25 - u, 0, 1) * k      # perto da queda
    ris = (N1[Y + yy, X + xx] * .5 + np.sin((X + xx) * .55 + N2[Y + yy, X + xx] * 5) * .25 + .5); cl = np.array((150, 214, 226)) * (.72 + .28 * ris[:, None])
    k2 = np.clip(w * 2.2, 0, 1)[:, None]; rf[yy, xx, :3] = rf[yy, xx, :3] * (1 - k2) + cl * k2; al = al * (1 - k2[:, 0]) + k2[:, 0] * 120 * (1 - q / A) ** 1.7 * np.clip(w * 1.5, 0, 1) * (.55 + .45 * (ris > .52)); rf[yy, xx, 3] = np.clip(al, 0, 140); return rf
for i, (x, y, w, h, t) in enumerate([(11, 17, 26, 16, "agua"), (32, 26, 13, 20, "agua"), (37, 46, 9, 22, "agua"), (23, 67, 42, 9, "agua"), (62, 70, 42, 13, "agua"), (72, 33, 12, 8, "poca")]):
    X, Y, X1, Y1 = x * G, y * G, (x + w) * G, (y + h) * G; m = _W[Y:Y1, X:X1] & ~_U[Y:Y1, X:X1]; _U[Y:Y1, X:X1] = True; nm = f"mata-{i}"; Image.fromarray((m[::2, ::2] * 255).astype(np.uint8)).save(f"{AD}/{nm}-m.png", optimize=True)
    Image.fromarray(reflexo(X, Y, m, _D[Y:Y1, X:X1])[::2, ::2]).save(f"{AD}/{nm}-r.webp", quality=74, method=6); REG.append([nm, X, Y, X1 - X, Y1 - Y, t])
E = 2; f2 = lambda m: cv2.resize(m.astype(np.uint8), (W * E, HC * E), interpolation=cv2.INTER_AREA) > .5; mp = np.zeros((HC * E, W * E, 3), np.uint8); mp[:] = (28, 48, 36); f2_ = lambda m: cv2.resize(m.astype(np.float32), (W * E, HC * E), interpolation=cv2.INTER_AREA)
mp[f2_(LIV) > .45] = (92, 126, 66); mp[f2_(TERRA) > .34] = (168, 124, 82); mp[f2_(QUE) > .4] = (74, 62, 60); c_ = f2_(COR) > .5; mp[c_] = (mp[c_] * .5 + np.array((70, 40, 104)) * .5).astype(np.uint8); mp[f2_(AG) > .4] = (64, 146, 164); mp[(f2_(PO) > .4)] = (120, 74, 150); mp[f2_(PONTE & (AG | LIV)) > .5] = (196, 150, 98)
mpc = mp.copy(); mpc[c_] = (92, 126, 66); mpc[(f2_(TERRA) > .34) & c_] = (168, 124, 82); mpc[c_ & (f2_(LIV) <= .45) & (f2_(TERRA) <= .34)] = (28, 48, 36); mpc[f2_(PO) > .4] = (64, 146, 164)      # a mata curada: sem roxo
for n, X, Y, fl, f, dp, *es in O:
    if Y < PC and n.startswith(("oca", "maloca", "deposito", "gruta")): w = im_(n).width * (es[0] if es else 1); mp[max(0, Y * E // G - 3):Y * E // G + 1, max(0, round((X - w * .4) * E / G)):round((X + w * .4) * E / G) + 1] = (92, 50, 34) if "queimada" in n or "fogo" in n else (104, 60, 140) if "olho" in n else (150, 140, 130) if "gruta" in n else (222, 178, 104)
cs_ = np.isin(mp.reshape(-1, 3) @ np.array((65536, 256, 1)), [92 * 65536 + 50 * 256 + 34, 104 * 65536 + 60 * 256 + 140, 150 * 65536 + 140 * 256 + 130, 222 * 65536 + 178 * 256 + 104]).reshape(mp.shape[:2]); mpc[cs_] = mp[cs_]; Image.fromarray(mpc).save(f"{OUT}/mt-mapa-viva.png", optimize=True)
Image.fromarray(mp).save(f"{OUT}/mt-mapa.png", optimize=True)
# ── 9. saída ──
_c = Image.open(f"{D}/mov-chama.png").convert("RGBA"); _o = Image.new("RGBA", (512, 96)); [_o.paste(limpa(_c.crop((k * 64, 0, k * 64 + 64, 96))), ((k - 1) * 64, 0)) for k in range(1, 9)]; _o.save(f"{OUT}/chama.png", optimize=True)
for f in glob.glob(f"{OUT}/mt-[0-9p]*") + glob.glob(f"{OUT}/mto-*"): os.remove(f)
CH, CT, CC = [], [], []
def curar(rgb, k, agua=None):
    """a mesma arte depois da vitória: o roxo vira verde (na água, azul) e o cinza ganha cor de mata viva"""
    a = rgb.astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]; rx = np.clip((np.minimum(r, b) - g + 2) / 14, 0, 1)
    vd = np.stack([g * .82 + r * .12, b * .92 + 6, g * .66 + r * .1], -1); cz = np.stack([r * .84 + 4, g * 1.3 + 6, b * .7], -1); az = np.stack([g * .8, r * .55 + b * .5 + 8, b * 1.12 + 10], -1)
    n = vd * rx[..., None] + cz * (1 - rx[..., None])
    if agua is not None: n = np.where(agua[..., None], az, n)
    k = np.clip(k, 0, 1)[..., None]; return np.clip(a * (1 - k) + n * k, 0, 255).astype(np.uint8)
for y in range(0, PH, 512):
    for x in range(0, PW, 512):
        t = M[y:y + 512, x:x + 512]
        if y >= PC and not any(x < (q[1] + q[3]) * G + 30 and x + 512 > q[1] * G - 30 and y < (q[2] + q[4]) * G + 40 and y + 512 > q[2] * G - 70 for q in SALAS.values()): continue
        Image.fromarray(t).quantize(256, method=Image.MEDIANCUT, dither=Image.NONE).save(f"{OUT}/mt-{x // 512}-{y // 512}.png", optimize=True); CH.append([x // 512, y // 512])
        co = COR[y:y + 512, x:x + 512] if y < PC else None
        if co is not None and (co > .22).mean() > .015:
            kk = np.zeros((512, 512), np.float32); kk[:co.shape[0], :co.shape[1]] = np.clip(co - .2, 0, 1) * 4; po = np.zeros((512, 512), bool); po[:co.shape[0], :co.shape[1]] = PO[y:y + 512, x:x + 512]; q = f"{x // 512}-{y // 512}"; CC.append(q)
            Image.fromarray(curar(t, kk[:t.shape[0], :t.shape[1]], po[:t.shape[0], :t.shape[1]])).quantize(256, method=Image.MEDIANCUT, dither=Image.NONE).save(f"{OUT}/mt-{q}-c.png", optimize=True)
            tp = TOPO[y:y + 512, x:x + 512]
            if tp[..., 3].any(): tc = tp.copy(); tc[..., :3] = curar(tp[..., :3], kk[:tp.shape[0], :tp.shape[1]]); Image.fromarray(tc).quantize(200, method=Image.FASTOCTREE, dither=Image.NONE).save(f"{OUT}/mto-{q}-c.png", optimize=True)
        if y < PC and TOPO[y:y + 512, x:x + 512, 3].any(): Image.fromarray(TOPO[y:y + 512, x:x + 512]).quantize(200, method=Image.FASTOCTREE, dither=Image.NONE).save(f"{OUT}/mto-{x // 512}-{y // 512}.png", optimize=True); CT.append([x // 512, y // 512])
us = {n for n, *_ in O} | set(SOLTAS); FR = sorted([n for n in IMG if n.split("#")[0] in us], key=lambda n: -IMG[n].height); pg, PGS, x, y, lh = {}, [], 0, 0, 0; S_ = 2048
for n in FR:
    im = IMG[n]; w, h = im.width + 2, im.height + 2
    if not PGS or x + w > S_: x, y, lh = 0, y + lh if PGS else 0, 0
    if not PGS or y + h > S_: PGS.append((Image.new("RGBA", (S_, S_)), {})); x = y = lh = 0
    PGS[-1][0].paste(im, (x + 1, y + 1)); PGS[-1][1][n] = {"frame": {"x": x + 1, "y": y + 1, "w": im.width, "h": im.height}, "rotated": False, "trimmed": False, "sourceSize": {"w": im.width, "h": im.height}, "spriteSourceSize": {"x": 0, "y": 0, "w": im.width, "h": im.height}}; pg[n] = len(PGS) - 1; x += w; lh = max(lh, h)
for i, (im, fr_) in enumerate(PGS): im = im.crop((0, 0, S_, im.getbbox()[3] + 1)); im.save(f"{OUT}/mt-p{i}.png", optimize=True); json.dump({"frames": fr_, "meta": {"image": f"mt-p{i}.png", "size": {"w": im.width, "h": im.height}, "scale": "1"}}, open(f"{OUT}/mt-p{i}.json", "w"), separators=(",", ":"))
for i, (im, fr_) in enumerate(PGS):
    a = np.array(im.crop((0, 0, S_, im.getbbox()[3] + 1)))
    for n, f in fr_.items():
        if n[0] == "x" or n.startswith(("retorcida", "morta", "cogumelo", "cipo", "oca-olho", "ancestral")): f = f["frame"]; s_ = np.s_[f["y"]:f["y"] + f["h"], f["x"]:f["x"] + f["w"]]; a[s_][..., :3] = curar(a[s_][..., :3], np.ones((f["h"], f["w"]), np.float32))
    Image.fromarray(a).save(f"{OUT}/mt-pc{i}.png", optimize=True)
RET = [q for q in RET if not (q[2] <= 32 and q[3] <= 16 and 63 * G < q[0] < 85 * G and 11.9 * G < q[1] < 20.4 * G)]   # na arena a Caipora investe em linha reta: plantas e cogumelos não seguram ninguém
DD = {"G": G, "world": {"cols": PW // 32, "rows": math.ceil(PH / 32)}, "hc": PC, "ch": CH, "ct": CT, "cc": CC, "pg": pg, "o": O, "sol": RET, "luz": LUZ, "fogo": FOGO, "bal": sorted(BAL), "portas": PORTAS, "casas": [v for k, v in PORTAS.items() if "gruta" not in k], "int": INT, "esc": {n: ESC[n] for n in us if n in ESC}, "set": {k: [v[0], *[q * G for q in v[1:]]] for k, v in SET.items()}, "salas": {k: [v[0], *[q * G for q in v[1:5]], v[5]] for k, v in SALAS.items()}, "agua": REG, "poi": POI, "rio": [[round(a * G), round(b * G)] for a, b in RIOP],
      "piso": ["".join("4" if AG[y * G + 24, x * G + 24] else "2" if TERRA[y * G + 24, x * G + 24] else "0" for x in range(W)) for y in range(HC)], "cor": ["".join(str(int(COR[y * G + 24, x * G + 24] * 9)) for x in range(W)) for y in range(HC)]}
open("scripts/source/mata-data.js", "w").write("/* gerado por scripts/build_mata.py — não editar à mão */\nconst __MTD = " + json.dumps(DD, ensure_ascii=False, separators=(",", ":")) + ";\n")
Image.fromarray(np.where(np.repeat(np.repeat(bl, Q, 0), Q, 1)[..., None], (C_ * .55 + np.array((110, 0, 0))).astype(np.uint8), C_)).save("/tmp/mata/col.png"); print("chão", len(CH), "copas", len(CT), "páginas", len(PGS), "MB", round(sum(os.path.getsize(f) for f in glob.glob(f"{OUT}/*")) / 1e6, 1))
