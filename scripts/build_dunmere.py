#!/usr/bin/env python3
"""O Último Portão (p216.431): monta Dunmere, a fortaleza escocesa da família do Draven, a partir dos três pacotes comprados pelo Rafael
(Medieval Siege Castle, Medieval War Ruins e Viking — os pacotes originais NÃO vão para o repositório) e das peças de scripts/art-src/dunmere (PixelLab).
Escala: herói e morador = 48 px = 1,70 m (28 px por metro). Muralhas, torres e casas usam as folhas de 2048 px (1:1); objetos usam as folhas de 768 px;
móveis do pacote viking (desenhados ~1,9x maiores) entram reduzidos por ESC/ESCI.
Uso: DUN_PACK=/pasta/com/{ruins,siege,viking} python3 -I scripts/build_dunmere.py
Saída: assets/pixel-art/dunmere/{up-X-Y.png (chão, 512 px), up-p<n>.png/json (peças), up-mapa.png} e scripts/source/dunmere-data.js"""
import json, math, os
import cv2, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); PK = os.environ["DUN_PACK"]; OUT = "assets/pixel-art/dunmere"; ART = "scripts/art-src/dunmere"; PREV = os.environ.get("DUN_PREVIA", "/tmp/dun/previa"); os.makedirs(OUT, exist_ok=True)
G, W, HC, H = 48, 112, 94, 120; PW, PH = W * G, H * G
ab = lambda f: Image.open(f"{PK}/{f}").convert("RGBA")
S7 = {i: ab(f"siege/tile-B-0{i}.png") for i in range(1, 6)}; S2 = {i: ab(f"siege/2048-tile-B-0{i}.png") for i in (1, 2, 5)}; R7 = {i: ab(f"ruins/tile-B-0{i}.png") for i in range(1, 6)}; R2 = {5: ab("ruins/tile-B-05_2048.png")}; V7 = {i: ab(f"viking/{i} (1).png") for i in range(1, 7)}
FO = {"s": S7, "r": R7, "v": V7}
def c(f, x, y, w, h): return FO[f[0]][int(f[1])].crop((round(x * 48), round(y * 48), round((x + w) * 48), round((y + h) * 48)))
def g2(i, x, y, w, h, F=S2): return F[i].crop((round(x * 128), round(y * 128), round((x + w) * 128), round((y + h) * 128)))
A2 = [ab("siege/" + n) for n in ("Tile_A2 (2).png", "Tile_A2-1 (2).png")]; A4 = [ab("siege/Auto-tile-A4-" + n + ".png") for n in ("Walls-1", "walls-2", "walls-3", "walls-5")]
a2 = lambda s, r, k: A2[s].crop((k * 96 + 24, r * 144 + 72, k * 96 + 72, r * 144 + 120)); par4 = lambda s, r, k: A4[s].crop((k * 96, r * 240 + 144, k * 96 + 96, r * 240 + 240)); topo4 = lambda s, r, k: A4[s].crop((k * 96 + 24, r * 240 + 72, k * 96 + 72, r * 240 + 120))
YY, XX = np.mgrid[0:PH, 0:PW].astype(np.int32)
def low(sc, seed): q = np.random.RandomState(seed).rand(PH // sc + 3, PW // sc + 3).astype(np.float32); return cv2.resize(q, (PW, PH), interpolation=cv2.INTER_CUBIC)
N1, N2, N3 = low(120, 1), low(26, 2), low(6, 3)
def lad(im): a = np.array(im.convert("RGB")); h, w = a.shape[:2]; return np.tile(a, (PH // h + 1, PW // w + 1, 1))[:PH, :PW]
def tom(im, cor, k=1.): a = np.array(im.convert("RGB")).astype(np.float32); l = a.mean(2, keepdims=True); return Image.fromarray(np.clip((l / l.mean()) ** k * np.array(cor, np.float32), 0, 255).astype(np.uint8))
TX = {"grama": tom(a2(1, 1, 0), (84, 98, 66), .8), "seca": tom(a2(1, 1, 0), (112, 108, 74), .8), "terra": tom(a2(1, 0, 0), (104, 84, 66), .9), "pedra": tom(a2(0, 2, 7), (128, 126, 128), .9), "laje": tom(a2(0, 2, 6), (118, 116, 120), .9), "seixo": tom(a2(0, 1, 0), (100, 94, 90), .9), "areia": tom(a2(1, 0, 3), (164, 152, 130), .9), "rocha": tom(par4(0, 0, 7), (86, 88, 92), 1.), "assoa": tom(a2(0, 0, 4), (104, 76, 56), .85), "tabua": tom(a2(1, 2, 7), (112, 92, 78), .9), "negra": tom(a2(1, 3, 2), (72, 74, 82), .9), "agua": tom(a2(1, 0, 3), (52, 82, 100), 1.)}
for n in ("pedra", "laje", "negra"): TX[n] = TX[n].resize((32, 32), Image.LANCZOS)                       # pedra de calçada com 1 m, não 1,5 m
T_ = {}
def tx(n):
    if n not in T_: T_[n] = lad(TX[n])
    return T_[n]
M = tx("grama").copy(); PISO = np.zeros((H, W), np.uint8)                      # cor do minimapa: 0 mato 1 pedra 2 terra 3 madeira 4 água 5 areia 6 muralha 7 rocha
def ret(x, y, w, h): m = np.zeros((PH, PW), bool); m[max(0, round(y * G)):round((y + h) * G), max(0, round(x * G)):round((x + w) * G)] = True; return m
def uniao(L): m = np.zeros((PH, PW), bool); [m.__setitem__((slice(max(0, round(y * G)), round((y + h) * G)), slice(max(0, round(x * G)), round((x + w) * G))), True) for x, y, w, h in L]; return m
def linhaP(P, larg):                                                           # trilha por pontos (células), com largura
    m = np.zeros((PH, PW), np.uint8); cv2.polylines(m, [np.int32([[x * G, y * G] for x, y in P])], False, 1, round(larg * G)); return m > 0
def org(m, f=16, r=.42): return (cv2.blur(m.astype(np.float32), (f * 2 + 1,) * 2) + (N2 - .5) * r + (N3 - .5) * .22) > .5
def zona(n, m, borda=None):
    M[m] = tx(n)[m]
    if borda == "mato": e = cv2.dilate(m.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & ~m; M[e] = (M[e] * .74).astype(np.uint8)
def piso(v, x, y, w, h): PISO[int(y):math.ceil(y + h), int(x):math.ceil(x + w)] = v
def pisoM(v, m): q = m[G // 2::G, G // 2::G]; PISO[:q.shape[0], :q.shape[1]][q] = v
SET = {"charneca": ("Charneca de Dunmere", 0, 67, 61, 27), "refugiados": ("Campo dos Refugiados", 0, 49, 61, 18), "muralha": ("Muralha e Portão", 11, 41, 55, 8), "patio": ("Pátio de Dunmere", 14, 19, 48, 22), "torre": ("Torre da Família", 14, 1, 50, 18), "falesia": ("Falésia e Farol", 66, 1, 23, 46), "praia": ("Praia dos Barcos Longos", 61, 47, 51, 47)}
# ── mar ──
y_ = np.arange(PH) / G
costa = np.where(y_ < 47, 87.6 + .7 * np.sin(y_ * .62) + .5 * np.sin(y_ * 1.9), 83.4 + 1.1 * np.sin(y_ * .21 + 1) + .45 * np.sin(y_ * .9)); costa[(y_ >= 46) & (y_ < 49)] = np.interp(y_[(y_ >= 46) & (y_ < 49)], [46, 49], [87.6, 83.6])
D0 = (XX / G - costa[:, None]).astype(np.float32) + (N2 - .5) * .5 + (N3 - .5) * .12; D0[HC * G:] = -9
AGP = D0 > 0; PRAIA = YY > 47 * G
# ── chão ──
v = np.clip((N1 * .7 + N2 * .35 + (N3 - .5) * .3 - .5) * 3, 0, 1); v = np.round(v * 5) / 5 * .8; v[HC * G:] = 0; M = (M * (1 - v[..., None]) + tx("seca") * v[..., None]).astype(np.uint8)
for lim, cor, n in ((.60, (104, 70, 96), 5), (.66, (126, 84, 118), 6)):            # urze: manchas roxas da charneca
    q = (low(90, 11) * .72 + low(14, n) * .5) > lim + .17; q &= (YY > 49 * G) | (XX > 66 * G) | (YY < 12 * G); q &= (N3 > .42); M[q] = (M[q] * .55 + np.array(cor) * .45).astype(np.uint8)
EST = [linhaP([(9.5, 88), (12, 82), (18, 78.6), (25, 74), (31, 69.4), (36, 64), (38, 58), (38, 47)], 2.2), linhaP([(18, 78.6), (28, 82), (40, 84), (51, 85)], 1.3), linhaP([(12, 82), (8.5, 76), (9.6, 72)], 1.1), linhaP([(36, 64), (26, 61), (20, 56)], 1.3), linhaP([(37, 62), (47, 60), (54, 56)], 1.3), linhaP([(40, 84), (45, 77), (54, 73)], 1.)]
FALT = [linhaP([(62, 31), (68, 31), (71, 26), (74, 20), (77, 15), (77, 12.4)], 1.7), linhaP([(68, 31), (70, 37), (72, 42), (72, 48)], 1.7), linhaP([(75, 19), (81, 21), (84, 25)], 1.1)]
for g_ in (EST, FALT): m = org(np.logical_or.reduce(g_), 13); zona("terra", m & ~AGP, "mato"); pisoM(2, m)
m = org(ret(24, 51, 29, 13), 30); zona("terra", m & ((N2 + N3 * .4) > .62), None)
m = org(uniao([(14.4, 18, 47.4, 24.4)]), 4, .1); zona("terra", m); pisoM(2, m)
m = org(uniao([(35, 17, 6, 27), (15, 29.4, 46.8, 4.6), (27, 25, 22, 13), (17, 28, 10, 3), (49, 28, 11, 3)]), 14); zona("pedra", m, None); pisoM(1, m); j = m & ((N1 * .6 + N2 * .5) > .66) & (N3 > .5); M[j] = (M[j] * .7 + np.array((92, 92, 70)) * .3).astype(np.uint8)
e = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & ~m; M[e] = (M[e] * .7).astype(np.uint8)
m = org(ret(64.5, 47.4, 48, 46.6), 20, .3) & PRAIA & (YY < 93.4 * G); zona("areia", m, "mato"); pisoM(5, m); AR = m
j = m & (N1 + N2 * .3 > .86); M[j] = (M[j] * .9).astype(np.uint8)
M = np.clip(M * (np.round((.86 + .24 * N1) * 24) / 24)[..., None], 0, 255).astype(np.uint8)
# beira do mar: areia molhada, espuma, raso e fundo; na falésia, pedra escura
um = AR & (D0 > -1.1) & ~AGP; M[um] = (M[um] * np.array((.72, .74, .8))).astype(np.uint8); um = AR & (D0 > -.45) & ~AGP; M[um] = (M[um] * .86).astype(np.uint8)
r_ = ~PRAIA & (D0 > -1.3) & ~AGP & (YY < 47.4 * G); r_ = org(r_, 6, .3) & ~AGP; M[r_] = tx("rocha")[r_]; pisoM(7, r_)
w_ = tx("agua").astype(np.float32); fun = np.clip(D0 / 5, 0, 1)[..., None]; q = np.round((1.18 - .5 * fun) * 14) / 14; raso = np.array((70, 108, 118)); W3 = np.clip(w_ * q + (raso - w_ * .4) * np.clip(1 - D0 / 1.5, 0, 1)[..., None] * .35, 0, 255).astype(np.uint8); M[AGP] = W3[AGP]; pisoM(4, AGP)
for a, b, k in ((-.02, .1, 1), (.42, .5, .55), (.86, .92, .3)): e = (D0 > a) & (D0 < b) & (N3 > .3) & (YY < HC * G); M[e] = (M[e] * (1 - k * .8) + np.array((206, 220, 220)) * k * .8).astype(np.uint8)
AGV = AGP.copy()
SOL = []
def solido(x, y, w, h): SOL.append([round(x * G), round(y * G), round(w * G), round(h * G)])
# ── penhascos ──
FACE = np.array(TX["rocha"])
def penhasco(x0, x1, y, alt=2, esc=()):                                         # face de rocha voltada para o sul; esc = vãos com escada
    X = x0
    for a, b in sorted(esc) + [(x1, x1)]:
        if a > X:
            for px in range(round(X * G), round(a * G)):
                d = round(6 * math.sin(px * .031) + 4 * math.sin(px * .11) + 3 * (N3[round(y * G), px] - .5)); Y0, Y1 = round(y * G) + d, round((y + alt) * G) + round(5 * math.sin(px * .05 + 2)); h = Y1 - Y0
                f = FACE[np.arange(h) % FACE.shape[0], px % FACE.shape[1]].astype(np.float32); k = np.linspace(1.12, .58, h)[:, None] * (.9 + .2 * N2[Y0:Y1, px])[:, None]; M[Y0:Y1, px] = np.clip(f * k, 0, 255); M[Y0 - 3:Y0 + 2, px] = (132, 134, 128); M[Y0 + 2:Y0 + 4, px] = (46, 46, 52); M[Y1:Y1 + 12, px] = (M[Y1:Y1 + 12, px] * .62).astype(np.uint8); AGV[Y0:Y1, px] = False
            solido(X, y - .02, a - X, alt); piso(7, X, y, a - X, alt)
        if b > a: escadaP(a, b, y, alt)
        X = b
def escadaP(a, b, y, alt):                                                      # degraus de pedra que descem para o sul
    x0, x1, y0, n = round(a * G), round(b * G), round(y * G) - 4, round((alt * G + 14) / 9)
    for i in range(n): yy = y0 + i * 9; k = 1 - i * .018; M[yy:yy + 6, x0:x1] = np.clip(np.array((150, 148, 146)) * k * (.92 + .14 * N3[yy:yy + 6, x0:x1, None]), 0, 255).astype(np.uint8); M[yy, x0:x1] = np.array((186, 184, 180)) * k; M[yy + 6:yy + 9, x0:x1] = np.array((74, 74, 82)) * k
    for x in (x0 - 8, x1 - 4): M[y0 - 4:y0 + n * 9, x:x + 12] = (122, 120, 122); M[y0 - 4:y0 + n * 9, x:x + 2] = (170, 168, 166); M[y0 - 4:y0 + n * 9, x + 10:x + 12] = (56, 56, 64); SOL.append([x, y0 + 2, 12, n * 9 - 4])
    piso(1, a, y, b - a, alt)
penhasco(61.8, 89, 46.4, 2.2, [(71, 73)])
# ── muralhas: faixa do pacote com o adarve alargado para caber gente ──
B1 = np.array(S2[1].convert("RGB")); PISOM = B1[1050:1130, 780:1012]              # laje do adarve
def faixa(w):                                                                  # w em px → tira de 256 px de altura (parapeito de trás 34, adarve 72, parapeito da frente e face 150)
    t = B1[:256, 258:510]; t = np.concatenate([t[:, 6:248]] * (w // 242 + 2), 1)[:, :w]; o = np.zeros((256, w, 3), np.uint8); a = np.array(S2[1])[:256, 258:510, 3]; a = np.concatenate([a[:, 6:248]] * (w // 242 + 2), 1)[:, :w]
    o[:34] = t[36:70]; al = np.full((256, w), 255, np.uint8); al[:34] = a[36:70]; p = np.concatenate([np.concatenate([PISOM] * (w // 232 + 1), 1)[:, :w]] * 2)[:72]; o[34:106] = p; o[34:42] = (o[34:42] * .66).astype(np.uint8); f = t[80:230]; mk = np.zeros((150, w), bool); mk[:26] = np.abs(f[:26].astype(int) - np.array((160, 154, 158))).sum(2) < 26
    base = np.concatenate([p, p, p])[:150]; f = np.where(mk[..., None], base, f); o[106:256] = f; return o, al
FROSO = (.93, .95, .97)
def muroH(x0, x1, yb):
    X0, X1, Y1 = round(x0 * G), round(x1 * G), round(yb * G); o, al = faixa(X1 - X0); s = M[Y1 - 256:Y1, X0:X1]; q = (o * np.array(FROSO)).astype(np.uint8); mg = N2[Y1 - 256:Y1, X0:X1] + N1[Y1 - 256:Y1, X0:X1] * .5; mm = (np.arange(256)[:, None] > 214 + 40 * (1 - mg)) & (N3[Y1 - 256:Y1, X0:X1] > .4); q[mm] = (q[mm] * .7 + np.array((70, 84, 52)) * .3).astype(np.uint8); s[al > 0] = q[al > 0]
    M[Y1:Y1 + 22, X0:X1] = (M[Y1:Y1 + 22, X0:X1] * .6).astype(np.uint8); SOL.append([X0, Y1 - 256 + 6, X1 - X0, 32]); SOL.append([X0, Y1 - 146, X1 - X0, 146]); piso(6, x0, yb - 5, x1 - x0, 5)
def muroV(x, y0, y1, vaos=()):                                                 # muralha vista de cima, norte-sul: 96 px (ameias dos dois lados, laje no meio)
    X = round(x * G)
    for a, b in zip([y0] + [q[1] for q in vaos], [q[0] for q in vaos] + [y1]):
        A, B = round(a * G), round(b * G); h = B - A; p = np.concatenate([PISOM[:, :72]] * (h // 80 + 1))[:h]; M[A:B, X + 12:X + 84] = (p * np.array(FROSO)).astype(np.uint8); M[A:B, X + 12:X + 18] = (M[A:B, X + 12:X + 18] * .7).astype(np.uint8)
        for bx in (X, X + 82):
            M[A:B, bx:bx + 14] = (112, 108, 114); M[A:B, bx] = M[A:B, bx + 13] = (46, 42, 56)
            for yy in range(A, B - 24, 42): q = M[yy:yy + 26, bx:bx + 14]; q[:] = (176, 170, 168); q[:3] = (206, 200, 194); q[17:] = (128, 122, 128); q[0] = q[-1] = (46, 42, 56); q[:, 0] = q[:, -1] = (46, 42, 56)
            SOL.append([bx, A, 14, h])
        M[A:B, X + 96:X + 114] = (M[A:B, X + 96:X + 114] * .62).astype(np.uint8); piso(6, x, a, 2, b - a)
        if b != y1: fz = faixa(96)[0][128:256]; M[B - 0:B + 0] = M[B:B]; q = min(100, 3 * G); M[B:B + 60, X:X + 96] = (fz[-60:] * np.array(FROSO)).astype(np.uint8); SOL.append([X, B - 6, 96, 60]); SOL.append([X + 12, round(q * 0) + round([k for k in vaos if k[0] == b][0][1] * G) - 6, 72, 12])
SOLV = len(SOL)
def escadaL(x0, x1, y, dir_):                                                  # escada lateral encostada na muralha: sobe para dir_ (1 leste, -1 oeste)
    X0, X1, Y0 = round(x0 * G), round(x1 * G), round(y * G); n = (X1 - X0) // 12
    for i in range(n): xx = X0 + i * 12; k = (i if dir_ > 0 else n - 1 - i) / n; M[Y0:Y0 + 58, xx:xx + 12] = np.clip(np.array((128, 125, 128)) * (.86 + .36 * k) * (.94 + .1 * N3[Y0:Y0 + 58, xx:xx + 12, None]), 0, 255).astype(np.uint8); M[Y0:Y0 + 58, xx + (0 if dir_ > 0 else 11)] = (64, 60, 72); M[Y0:Y0 + 58, xx + (1 if dir_ > 0 else 10)] = (196, 190, 186); hf = round(8 + 40 * k); M[Y0 + 58:Y0 + 58 + hf, xx:xx + 12] = (B1[140:140 + hf, 270 + xx % 200:282 + xx % 200] * .84).astype(np.uint8); SOL.append([xx, Y0 + 58, 12, hf])
    M[Y0 - 4:Y0, X0:X1] = (70, 66, 78); SOL.append([X0, Y0 - 6, X1 - X0, 8]); piso(1, x0, y, x1 - x0, 1.2)
muroH(14, 31, 17.4); muroH(45, 62, 17.4); muroV(12.2, 12.2, 44, []); muroV(61.8, 12.2, 44, [(29.6, 32.4)]); muroH(12.2, 32.2, 48); muroH(43.8, 63.8, 48)
# ligações do adarve: tira o parapeito onde as faixas se encontram e onde a escada chega
def abre(x, y, w, h):
    global SOL; X0, Y0, X1, Y1 = round(x * G), round(y * G), round((x + w) * G), round((y + h) * G); q = PISOM[:min(80, Y1 - Y0)]; p = np.tile(PISOM, ((Y1 - Y0) // 80 + 1, (X1 - X0) // 232 + 1, 1))[:Y1 - Y0, :X1 - X0]; M[Y0:Y1, X0:X1] = (p * np.array(FROSO)).astype(np.uint8); N = []
    for a, b, w_1, h_1 in SOL:                                                   # recorta o vão dos sólidos
        if a >= X1 or a + w_1 <= X0 or b >= Y1 or b + h_1 <= Y0: N.append([a, b, w_1, h_1]); continue
        if b < Y0: N.append([a, b, w_1, Y0 - b])
        if b + h_1 > Y1: N.append([a, Y1, w_1, b + h_1 - Y1])
        t, u = max(b, Y0), min(b + h_1, Y1)
        if a < X0: N.append([a, t, X0 - a, u - t])
        if a + w_1 > X1: N.append([X1, t, a + w_1 - X1, u - t])
    SOL = N
abre(12.5, 42.4, 1.45, 1.3); abre(62.1, 42.4, 1.45, 1.3); abre(13.8, 43.4, .4, 1.4); abre(61.7, 43.4, .4, 1.4)
escadaL(14.1, 17.4, 37.2, -1); abre(13.9, 37.2, .35, 1.2); escadaL(58.5, 61.9, 37.2, 1); abre(61.75, 37.2, .35, 1.2)
# ── peças ──
IMG = {}; PX = {}
def limpa(im): a = np.array(im); a[a[..., 3] < 118] = 0; a[a[..., 3] > 0, 3] = 255; return Image.fromarray(a)
def semsombra(im):                                                             # tira a sombra cinza chapada que o pacote traz embaixo das peças
    a = np.array(im); r = a.astype(int); m = (np.abs(r[..., 0] - 178) < 22) & (np.abs(r[..., 1] - 176) < 22) & (np.abs(r[..., 2] - 186) < 22) & (a[..., 3] > 0); k, l, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=4)
    for i in range(1, k):
        x, y, w, h, ar = st[i]
        if ar > 14 and (cv2.dilate((l == i).astype(np.uint8), np.ones((3, 3), np.uint8)) * (a[..., 3] == 0)).any() and y + h > a.shape[0] * .6: a[l == i] = 0
    return Image.fromarray(a)
def corta(im, trim=True, soms=True):
    im = limpa(im)
    if soms: im = limpa(semsombra(im))
    if trim:
        a = np.array(im); k, l, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 0).astype(np.uint8), connectivity=8)
        if k > 2:
            big = 1 + st[1:, 4].argmax()
            for i in range(1, k):
                bx, by, bw, bh, ar = st[i]
                if i != big and (ar < 5 or ar < st[big, 4] * .08 and (bx == 0 or by == 0 or bx + bw == im.width or by + bh == im.height)): a[l == i] = 0
        im = Image.fromarray(a); im = im.crop(im.getbbox())
    return im
P = {  # nome: (folha, x, y, w, h) nas folhas de 768 px
 "tendaA": ("s5", 0, 0, 2, 2), "tendaB": ("s5", 2, 0, 2, 2), "tendaC": ("s5", 4, 0, 2, 2), "tendaD": ("s5", 0, 2, 2, 2), "tendaE": ("s5", 4, 2, 2, 2), "tendaF": ("s5", 0, 14, 2, 2), "tendaG": ("s5", 2, 14, 2, 2), "fogo0": ("s5", 6, 0, 2, 2), "fogo1": ("s5", 2, 2, 2, 2), "braseiro": ("s5", 2, 4, 2, 2), "corvoA": ("s5", 8, 0, 1, 2), "corvoB": ("s5", 2, 8, 1, 2), "torreV": ("s5", 5, 8, 1, 2), "aguiaV": ("s4", 9, 6, 1, 2), "aguiaP": ("s5", 6, 8, 1, 2), "flam0": ("s4", 14, 6, 1, 1), "flam1": ("s4", 13, 7, 1, 1),
 "racE": ("s5", 12, 2, 1, 2), "racL": ("s5", 13, 2, 1, 2), "racS": ("s5", 14, 2, 1, 2), "racM": ("s5", 8, 12, 2, 2), "caixA": ("s5", 8, 4, 1, 1), "caixB": ("s5", 9, 4, 1, 1), "caixC": ("s5", 8, 5, 1, 1), "caixQ": ("s5", 9, 5, 1, 1), "barrA": ("s5", 10, 4, 1, 1), "barrB": ("s5", 12, 4, 1, 1), "barrD": ("s5", 11, 5, 1, 1), "barrAg": ("s5", 12, 5, 1, 1), "rochaA": ("s5", 14, 4, 2, 2), "rochaB": ("s5", 6, 6, 2, 2), "rochaC": ("s5", 8, 6, 2, 2), "rochaD": ("s5", 10, 6, 2, 2), "rochaE": ("s5", 2, 10, 2, 2), "rochaF": ("s5", 4, 10, 2, 2), "ruiA": ("s5", 0, 10, 2, 2), "ruiB": ("s5", 6, 10, 2, 2), "ruiC": ("s5", 12, 10, 2, 2), "trouxa": ("s5", 12, 12, 2, 2), "comida": ("s5", 5, 4.6, 1, 1.4), "cercaA": ("s5", 12, 14, 2, 1), "cercaQ": ("s5", 12, 15, 2, 1), "bau": ("s5", 7, 4, 1, 2),
 "poco": ("s1", 13, 9, 1, 1), "bigorna": ("s1", 14, 9, 1, 1), "forno": ("s1", 15, 9, 1, 1), "feno0": ("s1", 12, 11, 1, 1), "feno1": ("s1", 13, 11, 1, 1), "fardo": ("s1", 14, 10.6, 1, .9), "bancaA": ("s1", 0, 12, 1, 1), "bancaB": ("s1", 1, 12, 1, 1), "bancaC": ("s1", 2, 12, 1, 1), "barris": ("s1", 5, 12, 1, 1), "barris2": ("s1", 6, 12, 1, 1), "legume": ("s1", 7, 12, 1, 1), "hortaA": ("s1", 10, 12, 1, 1), "hortaB": ("s1", 11, 12, 1, 1), "hortaC": ("s1", 12, 12, 1, 1), "caldF": ("s1", 3, 8, 1, 1),
 "boneco": ("s4", 0, 12, 1, 1), "boneco2": ("s4", 1, 12, 1, 1), "alvo": ("s4", 2, 12, 1, 1), "armA": ("s4", 4, 12, 1, 1), "armC": ("s4", 7, 12, 1, 1), "armD": ("s4", 6, 12, 1, 1), "guincho": ("s4", 4, 13, 1, 1), "guincho2": ("s4", 5, 13, 1, 1), "engren": ("s4", 2, 13, 1, 1), "corda": ("s4", 8, 15, 1, 1), "lenha": ("s4", 10, 8, 1, 1), "lenhaE": ("s4", 2, 8, 1, 1), "sacoA": ("s4", 6, 14, 1, 1), "sacoB": ("s4", 7, 14, 1, 1), "rolo0": ("s4", 4, 14, 1, 1), "rolo1": ("s4", 5, 14, 1, 1), "rolo2": ("s4", 14, 13, 1, 1), "cestoP": ("s4", 0, 8, 1, 1), "cestoV": ("s4", 1, 8, 1, 1), "carvao": ("s4", 4, 4, 1, 1), "baldeA": ("s4", 6, 4, 1, 1), "balde": ("s4", 14, 4, 1, 1), "flechas": ("s4", 5, 3, 1, 1), "aljava": ("s4", 11, 3, 1, 1), "entul0": ("s4", 5, 15, 1, 1), "entul1": ("s4", 14, 14, 2, 1), "entul2": ("s4", 4, 15, 1, 1), "cavalet": ("s4", 5, 11, 1, 1), "estacaF": ("s4", 5, 7, 1, 1), "bancada": ("s4", 6, 8, 1, 1), "bancada2": ("s4", 7, 8, 1, 1), "escudoP": ("s4", 5, 0, 1, 1), "escudoG": ("s4", 10, 0, 1, 1), "carneiro": ("s4", 0, 5, 2, 1),
 "palic": ("s3", 0, 0, 2, 2), "palicQ": ("s3", 4, 0, 2, 2), "palicB": ("s3", 6, 10, 2, 2), "espet": ("s3", 0, 2, 2, 2), "espet2": ("s3", 2, 2, 2, 2), "sacos0": ("s3", 8, 6, 2, 1), "sacos1": ("s3", 10, 6, 2, 1), "vigiaA": ("s3", 0, 12, 2, 4), "vigiaB": ("s3", 6, 12, 2, 4), "vigiaC": ("s3", 14, 8, 2, 4), "jaula": ("s3", 6, 0, 2, 2), "ripas": ("s3", 0, 5, 2, 1),
 "escada": ("s2", 12, 0, 2, 2), "catap": ("s5", 4, 12, 2, 2), "machado": ("s4", 7, 2, 1, 1), "balistaF": ("s2", 14, 0, 2, 2), "balistaQ": ("r4", 10, 10, 2, 1), "ariete": ("s2", 8, 2, 2, 2), "pedras": ("s2", 6, 13, 1, 1), "cordaG": ("s2", 7, 10, 1, 1),
 "cavA": ("r4", 0, 3, 2, 1), "cavB": ("r4", 4, 3, 2, 1), "cavC": ("r4", 0, 5, 2, 1), "cavD": ("r4", 2, 6, 2, 1), "cavE": ("r4", 0, 7, 2, 1), "carroA": ("r4", 14, 5, 2, 1), "carroB": ("r5", 4, 13, 2, 1), "carroC": ("r5", 2, 13, 2, 1), "tochaR": ("r5", 10, 15, 1, 1), "madeiras": ("r5", 5, 12, 1, 1), "blocos": ("r5", 8, 12, 1, 1), "blocos2": ("r5", 14, 12, 1, 1), "muroR0": ("r5", 6, 1.2, 2, 1.5), "muroR1": ("r5", 10, 1.2, 2, 1.5), "tronco": ("r4", 10, 12, 2, 1), "queimado": ("r4", 6, 8, 2, 2), "elmos": ("r4", 10, 9, 2, 1),
 "runaA": ("v3", 0, 6, 2, 2), "runaB": ("v3", 4, 6, 2, 2), "runaC": ("v3", 6, 6, 2, 2), "runaD": ("v3", 8, 6, 2, 2), "runaE": ("v3", 10, 6, 2, 2), "placaE": ("v3", 14, 8, 1, 2), "placaD": ("v3", 15, 8, 1, 2), "palheiro": ("v3", 0, 10, 2, 3), "palha2": ("v3", 4, 10, 2, 2), "lenhaG": ("v3", 6, 10, 2, 2), "lenhaP": ("v3", 8, 10, 2, 2), "toras": ("v3", 4, 12, 2, 2), "cepo": ("v3", 7, 12, 1, 1), "toco": ("v3", 11, 13, 1, 1), "muroP0": ("v3", 0, 14, 2, 2), "muroP1": ("v3", 10, 14, 2, 2), "pocoV": ("v3", 6, 14, 2, 2), "lareira": ("v3", 2, 0, 2, 1.7),
 "tendaV": ("v2", 14, 4, 2, 2), "tendaV2": ("v2", 14, 6, 2, 2), "tendaV3": ("v2", 14, 12, 2, 2), "tendaV4": ("v2", 14, 14, 2, 2), "barrV": ("v2", 8, 4, 1, 1.3), "caixV": ("v2", 11, 4, 1, 1.4), "caixW": ("v2", 11, 6, 2, 2), "redeV": ("v2", 9, 14.6, 2, 1.4), "ancora": ("v2", 13, 9, 1, 1), "remos": ("v2", 14, 11, 2, 1), "cordaV": ("v2", 11, 5.2, 1, .8), "escV": ("v2", 14, 9.3, 2, .7),
 "barcoL0": ("v2", 0, 4, 6, 4), "barcoL1": ("v2", 8, 8, 5, 4), "barcoL2": ("v2", 0, 12, 4, 4), "botinho": ("v1", 12, 11, 3, 1), "botinho2": ("v1", 12, 12, 3, 1), "cercaV": ("v1", 8, 10, 2, 1), "cercaV2": ("v1", 8, 13, 2, 1), "porteira": ("v1", 8, 14, 2, 1), "vigiaV": ("v1", 8, 4, 2, 4), "choupA": ("v1", 10, 0, 2, 2), "choupB": ("v1", 12, 0, 2, 2), "choupC": ("v1", 10, 2, 2, 2), "choupD": ("v1", 14, 6, 2, 2), "abrigo": ("v1", 12, 6, 2, 2), "abrigo2": ("v1", 14, 4, 2, 2),
 "camaA": ("v5", 0, 0, 2, 3), "camaB": ("v5", 2, 0, 2, 3), "camaC": ("v5", 4, 0, 2, 3), "camaG": ("v5", 3, 3, 3, 4), "camaU": ("v5", 0, 3, 3, 4), "pratA": ("v5", 8, 0, 2, 1), "pratB": ("v5", 8, 1, 2, 1), "pratC": ("v5", 10, 1, 2, 1), "ferrP": ("v5", 12, 0.4, 2, 1.3), "armario": ("v5", 14, 0, 2, 2), "bauV": ("v5", 8, 2.6, 2, 1.4), "bauP": ("v5", 12, 3, 2, 1), "bauA": ("v5", 12, 4, 2, 2), "banqA": ("v5", 14, 2, 1, 1), "banqB": ("v5", 6, 8, 1, 1), "mesaG": ("v5", 8, 5, 4, 2), "mesaV": ("v5", 6, 4, 2, 3), "mesaV2": ("v5", 6, 9, 2, 3), "bancoL": ("v5", 8, 7, 4, 1), "bancoM": ("v5", 0, 7, 3, 1), "bancoP": ("v5", 4, 7, 2, 1), "bancoF": ("v5", 0, 12, 3, 1), "tapG": ("v5", 8, 8, 4, 3), "tapP": ("v5", 0, 13, 3, 2), "pele": ("v5", 9, 11, 2, 2), "peleU": ("v5", 5, 13, 2, 2), "biombo": ("v5", 12, 8, 4, 3), "biombo2": ("v5", 8, 13.4, 4, 2.6), "tina": ("v5", 3, 13, 1, 2),
 "vasoA": ("v6", 0, 0, 1, 1), "vasoB": ("v6", 2, 0, 1, 1), "jarro": ("v6", 2, 1, 1, 1), "tigela": ("v6", 1, 2, 1, 1), "canecA": ("v6", 7, 0, 1, 1), "canecB": ("v6", 7, 2, 1, 1), "calice": ("v6", 5, 0, 1, 1), "caldA": ("v6", 10, 1, 1, 1), "caldB": ("v6", 8, 0, 1, 1), "lampT": ("v6", 9, 12.4, 1, 1.4), "tochaV": ("v6", 14, 0, 1, 2), "espeto": ("v6", 10, 4, 2, 2), "caldG": ("v6", 8, 4, 2, 2), "fardosV": ("v6", 0, 8, 2, 2), "sacosV": ("v6", 8, 8, 2, 2), "sacosW": ("v6", 2, 10, 2, 2), "barrisV": ("v6", 12, 10, 2, 2), "barrisW": ("v6", 10, 10, 2, 2), "camaPa": ("v6", 0, 14, 2, 2), "camaPb": ("v6", 4, 14, 2, 2), "camaPc": ("v6", 12, 12, 2, 2.6), "sacoV": ("v6", 10, 14.7, 1, 1.3), "sacoW": ("v6", 13, 14.7, 1, 1.3), "tendaW": ("v6", 12, 4, 4, 2), "tendaX": ("v6", 6, 6, 2, 2), "tendaY": ("v6", 14, 6, 2, 2), "tendaZ": ("v6", 2, 8, 2, 2), "tendaT": ("v6", 12, 2, 4, 2), "vela": ("v6", 7, 12.4, 1, 1.4),
}
for n, (f, *q) in P.items(): IMG[n] = corta(c(f, *q), soms=f[0] != "v")
def seguebranco(im): a = np.array(im); r = a[..., :3].astype(int); m = (r.min(2) > 150) & (r.max(2) - r.min(2) < 26) & (np.arange(a.shape[0])[:, None] > a.shape[0] * .66); a[m] = 0; i = limpa(Image.fromarray(a)); return i.crop(i.getbbox())
for n in ("cavA", "cavB", "cavC", "cavD", "cavE", "carroA", "carroB", "carroC", "ariete", "catap", "vigiaA", "vigiaB", "vigiaC"): IMG[n] = seguebranco(IMG[n])
for n in ("barcoL0", "barcoL1", "barcoL2"): IMG[n] = corta(c(P[n][0], *P[n][1:]), True, False)
def semgrama(im):                                                               # as árvores do pacote vêm sobre grama: recorta pelo contorno escuro
    a = np.array(im.convert("RGBA")); r = a[..., :3].astype(int); fu = np.median(np.concatenate([r[0], r[-1], r[:, 0], r[:, -1]]), 0); g = np.abs(r - fu).sum(2) < 40; f = np.zeros((a.shape[0] + 2, a.shape[1] + 2), np.uint8); q = g.astype(np.uint8); k, l = cv2.connectedComponents(q, connectivity=4); b = set(l[0]) | set(l[-1]) | set(l[:, 0]) | set(l[:, -1]); b.discard(0); a[np.isin(l, list(b))] = 0
    k, l, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 0).astype(np.uint8), connectivity=8); big = 1 + st[1:, 4].argmax(); a[l != big] = 0; i = Image.fromarray(a); return i.crop(i.getbbox())
def frio(im, s=.62, v=.86): a = np.array(im).astype(np.float32); l = a[..., :3].mean(2, keepdims=True); a[..., :3] = (l + (a[..., :3] - l) * s) * v * np.array((.97, 1, 1.02)); return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
for n, x, y in (("pinA", 15, 13), ("pinB", 13, 15), ("carA", 12, 14), ("carB", 13, 14), ("carC", 12, 15), ("rocA", 13, 13), ("rocB", 14, 13)): IMG[n] = frio(semgrama(g2(1, x, y, 1, 1)))
for n, x in (("bancaA", 0), ("bancaB", 1), ("bancaC", 2)): q = limpa(g2(1, x, 12, 1, 1)); q = q.crop(q.getbbox()); a = np.array(q); r = a[..., :3].astype(int); a[(r.max(2) - r.min(2) < 34) & (r.min(2) > 104) & (np.arange(a.shape[0])[:, None] > a.shape[0] * .68)] = 0; q = limpa(Image.fromarray(a)); q = q.crop(q.getbbox()); IMG[n] = limpa(q.resize((round(q.width * .74), round(q.height * .74)), Image.LANCZOS))   # bancas na altura de gente
# construções montadas com as folhas de 2048 px
def cola(w, h, L): o = Image.new("RGBA", (w, h)); [o.alpha_composite(limpa(i) if i.mode == "RGBA" else i.convert("RGBA"), (x, y)) for i, x, y in L]; return o
def meio(im, x0, x1, n): f = im.crop((x0, 0, x1, im.height)); o = Image.new("RGBA", (im.width + (x1 - x0) * n, im.height)); o.paste(im.crop((0, 0, x1, im.height)), (0, 0)); [o.paste(f, (x1 + i * (x1 - x0), 0)) for i in range(n)]; o.paste(im.crop((x1, 0, im.width, im.height)), (x1 + n * (x1 - x0), 0)); return o
FACA = S2[1].crop((264, 131, 506, 206))                                             # 6 fiadas de tijolo, repete na vertical
def tijolo(w, h): f = np.array(FACA); return Image.fromarray(np.tile(f, (h // f.shape[0] + 1, w // f.shape[1] + 1, 1))[:h, :w])
def ameia(w): t = S2[1].crop((264, 36, 348, 64)).resize((84, 28)); b = S2[1].crop((264, 110, 348, 131)); o = Image.new("RGBA", (w, 51)); [(o.paste(t, (x, 2)), o.paste(b, (x, 30))) for x in range(0, w, 84)]; return limpa(o)
def borda(im): a = np.array(im); h, w = a.shape[:2]; [a.__setitem__((slice(None), x, slice(0, 3)), np.where(a[:, x, 3:] > 0, np.array((44, 40, 54)), a[:, x, :3])) for x in (0, 1, w - 2, w - 1)]; return Image.fromarray(a)
def tinta(im, k): a = np.array(im).astype(np.float32); a[..., :3] *= np.array(k); return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
torreR = limpa(S2[1].crop((640, 512, 768, 768))); torreR = torreR.crop(torreR.getbbox()); torreS = limpa(S2[1].crop((896, 512, 1024, 768))); torreS = torreS.crop(torreS.getbbox())
def estica(im, y0, y1, n): f = im.crop((0, y0, im.width, y1)); o = Image.new("RGBA", (im.width, im.height + (y1 - y0) * n)); o.paste(im.crop((0, 0, im.width, y1)), (0, 0)); [o.paste(f, (0, y1 + i * (y1 - y0))) for i in range(n)]; o.paste(im.crop((0, y1, im.width, im.height)), (0, y1 + n * (y1 - y0))); return o
IMG["torreR"] = estica(torreS, 104, 129, 2); IMG["torreP"] = torreR; PX["torreP"] = torreR.width // 2
# portaria: o arco do pacote com o vão alargado (244 px) para passar grupo e lutar dentro; duas torres e o adarve de madeira em cima
gt = np.array(limpa(S2[1].crop((0, 256, 256, 512)))); mk = np.zeros((256, 256), np.uint8); cv2.ellipse(mk, (128, 134), (67, 35), 0, 180, 360, 1, -1); mk[134:, 61:196] = 1; gt[mk > 0] = 0; gt[240:, 61:196] = 0; gt = Image.fromarray(gt).crop((40, 40, 217, 243)); gt = np.array(gt); ch = gt[:, 74:102].copy(); esq, dirr = gt[:, :74], gt[:, 102:]
nk = 4; arco = np.concatenate([esq] + [ch] * (nk + 1) + [dirr], 1); arco = Image.fromarray(arco); VAO = 135 + nk * 28
aw = arco.width; tw = IMG["torreR"].width; por = Image.new("RGBA", (aw + tw * 2 - 16, 330)); par = borda(cola(aw, 330, [(tijolo(aw, 60), 0, 84), (ameia(aw), 0, 36)])); por.alpha_composite(par, (tw - 8, 0)); por.alpha_composite(arco, (tw - 8, 330 - 203 - 6)); tr = IMG["torreR"]; por.alpha_composite(tr, (0, 330 - tr.height)); por.alpha_composite(tr.transpose(Image.FLIP_LEFT_RIGHT), (por.width - tw, 330 - tr.height))
for x in (tw + 22, por.width - tw - 22 - 40): por.alpha_composite(IMG["torreV"], (x - 2, 130))
IMG["portaria"] = por; PORT = {"vao": VAO, "w": por.width}
gr = Image.open(f"{ART}/grade-0.png").convert("RGBA"); gr = limpa(gr); gr = gr.crop(gr.getbbox()); q = np.array(gr); per = 24; gx = np.concatenate([q[:, :q.shape[1] // 2], q[:, q.shape[1] // 2 - 0:]], 1); falta = VAO + 6 - gx.shape[1]; mid = gx.shape[1] // 2; IMG["grade"] = Image.fromarray(np.concatenate([gx[:, :mid], gx[:, mid - falta:mid], gx[:, mid:]], 1)[:, :VAO + 6] if falta > 0 else gx[:, :VAO + 6])
# torre da família: corpo alto e mais velho que o resto, contrafortes, torreões e o brasão
def janela(o, x, y, t=0): o.alpha_composite(limpa(S2[1].crop((792, 1160, 872, 1276) if t else (560, 640, 592, 668))), (x, y))
KW, KH = 496, 520; kp = Image.new("RGBA", (KW, KH)); corpo = borda(tijolo(KW - 72, KH - 100)); kp.alpha_composite(corpo, (36, 100)); kp.alpha_composite(borda(ameia(KW - 72)), (36, 52)); kp.alpha_composite(borda(cola(KW - 72, 26, [(tinta(tijolo(KW - 72, 26), (.7, .7, .74)), 0, 0)])), (36, 100))
for x in (36, 150, KW - 150 - 34, KW - 36 - 34): kp.alpha_composite(borda(tinta(tijolo(34, KH - 190), (1.06, 1.05, 1.04))), (x, 190))
for x in (92, 220, 352): [kp.alpha_composite(limpa(S2[1].crop((560, 1156, 592, 1230)) if 0 else c("s1", 6, 9, 1, 1)), (x, y)) for y in (152, 232)]
tel = limpa(S2[1].crop((1160, 550, 1272, 716))); tel = tel.crop(tel.getbbox())
for x in (0, KW - 128): t = estica(limpa(S2[1].crop((384, 512, 512, 768))), 104, 129, 3); t = t.crop(t.getbbox()); kp.alpha_composite(t, (x + 12, KH - t.height)); kp.alpha_composite(limpa(S2[1].crop((1160, 550, 1272, 668))), (x + 8 if x == 0 else x + 6, KH - t.height - 74))
pd = limpa(S2[1].crop((570, 1152, 710, 1280))); pd = pd.crop(pd.getbbox()); kp.alpha_composite(pd, (KW // 2 - pd.width // 2, KH - pd.height)); PX["torreF"] = KW // 2
for x in (KW // 2 - 96, KW // 2 + 66): kp.alpha_composite(limpa(S2[5].crop((640, 1024, 768, 1270)).resize((64, 123), Image.LANCZOS)) if 0 else IMG["aguiaV"], (x, KH - 170))
kpa = np.array(kp).astype(np.float32); kpa[..., :3] *= np.array((.84, .85, .88)); hera = (np.random.RandomState(7).rand(KH // 9 + 2, KW // 9 + 2)).astype(np.float32); hera = cv2.resize(hera, (KW, KH), interpolation=cv2.INTER_CUBIC); fin = np.random.RandomState(8).rand(KH, KW); hq = (hera * .8 + np.linspace(-.62, .3, KH)[:, None] + .25 * np.abs(np.linspace(-1, 1, KW))[None] > .84) & (kpa[..., 3] > 0) & (np.abs(np.arange(KW) - KW // 2)[None] > 96) & (fin > .12); kpa[hq, :3] = np.where(fin[hq][:, None] > .5, np.array((62, 82, 50)), np.array((44, 62, 42))); IMG["torreF"] = Image.fromarray(np.clip(kpa, 0, 255).astype(np.uint8))
# casas
casaL = limpa(S2[1].crop((0, 1280, 256, 1536))); casaN = limpa(S2[1].crop((256, 1280, 384, 1536))); gabA = limpa(S2[1].crop((384, 1280, 512, 1536))); gabM = limpa(S2[1].crop((512, 1280, 640, 1536))); gaA = limpa(S2[1].crop((1024, 1280, 1280, 1536))); gaB = limpa(S2[1].crop((1280, 1280, 1536, 1536)))
def junto(L, alt=256):                                                          # peças lado a lado, base alinhada; devolve a imagem e o x de cada uma
    bb = [i.crop(i.getbbox()) for i in L]; w = sum(i.width for i in bb) - 2 * (len(bb) - 1); h = max(i.height for i in bb); o = Image.new("RGBA", (w, h)); x, X = 0, []
    for i in bb: o.alpha_composite(i, (x, h - i.height)); X.append(x); x += i.width - 2
    return o, X, bb
def chaoterra(im): a = np.array(im); r = a[..., :3].astype(int); m = (r.mean(2) > 104) & (r.max(2) - r.min(2) < 20) & (np.arange(a.shape[0])[:, None] > a.shape[0] * .6); a[m, :3] = np.clip(np.array((96, 84, 72)) * (r[m].mean(1) / 178)[:, None], 0, 255); return Image.fromarray(a)
def semvao(im, x=128): a = np.array(im); v = [i for i in range(x - 12, x + 12) if (a[60:240, i, 3] > 0).mean() < .5]; a = np.delete(a, v, 1); k = v[0] if v else x; [a.__setitem__((slice(None), i), np.where((a[:, i, 3:] == 0) | (a[:, i, :3].sum(1, keepdims=True) < 170), a[:, k - 5 + (i - k) % 3 - 3], a[:, i])) for i in range(k - 4, k + 5)]; return Image.fromarray(a)
casaL = semvao(casaL); gaA, gaB = chaoterra(semvao(gaA)), chaoterra(semvao(gaB))
def soCinza(im): a = np.array(im.convert("RGBA")); r = a[..., :3].astype(int); a[r.max(2) - r.min(2) > 26] = 0; return Image.fromarray(a)
def chamine(o, x, y): ch_ = corta(c("v1", 10, 0, 2, 1)).crop((0, 0, 0, 0)) if 0 else V7[1].crop((543, 3, 559, 23)).resize((32, 40), Image.NEAREST); o.alpha_composite(limpa(soCinza(ch_)), (x, y))
o, X, bb = junto([casaL, gabM, casaL]); chamine(o, 60, 0); IMG["taverna"] = frio(o, .82, .92); PX["taverna"] = X[1] + bb[1].width // 2
o, X, bb = junto([gaA, gabA]); fr = limpa(S2[1].crop((1920, 1152, 2048, 1280))); fr = fr.crop(fr.getbbox()); o.alpha_composite(fr, (20, o.height - fr.height - 14)); bg = limpa(semsombra(S2[1].crop((1792, 1152, 1920, 1280)))); bg = bg.crop(bg.getbbox()); chamine(o, 30, 0); IMG["forja"] = frio(o, .82, .92); PX["forja"] = X[1] + bb[1].width // 2
o, X, bb = junto([gaB, gaA, ]); IMG["estabulo"] = frio(o, .8, .92)
o, X, bb = junto([casaN, gabA]); IMG["casaA"] = frio(o, .8, .92); PX["casaA"] = X[1] + bb[1].width // 2
o, X, bb = junto([gabM, casaN]); IMG["casaB"] = frio(o, .8, .92); PX["casaB"] = bb[0].width // 2
o, X, bb = junto([casaL, gabA]); IMG["casaC"] = frio(o, .8, .92); PX["casaC"] = X[1] + bb[1].width // 2
IMG["galpao"] = frio(gaA.crop(gaA.getbbox()), .8, .92)
def queima(im, seed=3):                                                        # versão destruída: buracos, fuligem e vigas à mostra
    a = np.array(im).astype(np.float32); h, w = a.shape[:2]; r = np.random.RandomState(seed); n1 = cv2.resize(r.rand(h // 16 + 2, w // 16 + 2).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); n2 = cv2.resize(r.rand(h // 5 + 2, w // 5 + 2).astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR); a[..., :3] *= (.42 + .4 * n1)[..., None] * np.array((1, .94, .92)); bu = ((n1 * .8 + n2 * .3) < .36) & (np.arange(h)[:, None] < h * .5); b = (cv2.dilate(bu.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & ~bu; a[bu & (a[..., 3] > 0), :3] = (22, 18, 22); a[b & (a[..., 3] > 0), :3] = (66, 44, 36); ys = np.arange(h)[:, None]; topo = ys < 40 + 60 * (n1 + n2 * .4 - .6); a[topo] = 0; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
IMG["estabuloQ"] = queima(IMG["estabulo"])
for n, f in (("farol", "farol-0"), ("drakkar", "drakkar-0"), ("drakkarQ", "drakkarq-0"), ("tendaJ", "tendajarl-0"), ("sino", "sino-0"), ("arieteN", "ariete-1")):
    p = f"{ART}/{f}.png"
    if os.path.exists(p): i = limpa(Image.open(p).convert("RGBA")); IMG[n] = i.crop(i.getbbox())
if "farol" in IMG: PX["farol"] = IMG["farol"].width // 2
if "tendaJ" in IMG: IMG["tendaJ"] = IMG["tendaJ"].resize((round(IMG["tendaJ"].width * .72), round(IMG["tendaJ"].height * .72)), Image.LANCZOS); IMG["tendaJ"] = limpa(IMG["tendaJ"]); PX["tendaJ"] = IMG["tendaJ"].width // 2
if "sino" in IMG: IMG["sino"] = limpa(IMG["sino"].resize((round(IMG["sino"].width * .62), round(IMG["sino"].height * .62)), Image.LANCZOS))
CASAS = {"taverna", "forja", "estabulo", "estabuloQ", "casaA", "casaB", "casaC", "galpao", "farol", "tendaJ", "torreF", "choupA", "choupB", "choupC", "choupD"}
BAL = {}
def balanco(n, base=True, amp=2.4):
    im = np.array(IMG.pop(n)); h, w = im.shape[:2]
    for k in range(6):
        o = np.zeros((h, w + 8, 4), np.uint8); f = math.sin(k / 6 * math.tau)
        for y in range(h): t = max(0, (1 - y / h) - .28) / .72 if base else y / h; d = round(f * amp * t + .6 * math.sin(k / 6 * math.tau + y * .22) * t); o[y, 4 + d:4 + d + w] = im[y]
        IMG[f"{n}#{k}"] = Image.fromarray(o)
    BAL[n] = 1
def bandeira(n, topo, x0):                                                    # só o pano ondula: o mastro fica parado
    im = np.array(IMG.pop(n)); h, w = im.shape[:2]
    for k in range(6):
        o = im.copy(); pano = slice(topo, round(h * .66)); o[pano] = 0
        for y in range(topo, round(h * .66)): t = (y - topo) / (h * .6); d = round(1.7 * t * math.sin(k / 6 * math.tau + y * .16)); q = np.roll(im[y], d, 0); q[:max(0, d)] = 0; o[y] = q
        m = im[:, w // 2 - 1:w // 2 + 2]; IMG[f"{n}#{k}"] = Image.fromarray(o)
    BAL[n] = 1
for n in ("pinA", "pinB", "carA", "carB", "carC"): balanco(n, True, 2)
for n in ("corvoA", "corvoB", "torreV", "aguiaV", "aguiaP"): bandeira(n, 10, 0)
exec(open("scripts/build_dunmere_mapa.py", encoding="utf-8").read())
