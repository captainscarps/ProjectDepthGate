#!/usr/bin/env python3
"""O Último Portão (p216.431): monta Dunmere, a fortaleza escocesa da família do Draven, a partir dos três pacotes comprados pelo Rafael
(Medieval Siege Castle, Medieval War Ruins e Viking — os pacotes originais NÃO vão para o repositório) e das peças de scripts/art-src/dunmere (PixelLab).
Escala: herói e morador = 48 px = 1,70 m (28 px por metro). Muralhas, torres e casas usam as folhas de 2048 px (1:1); objetos usam as folhas de 768 px;
móveis do pacote viking (desenhados ~1,9x maiores) entram reduzidos por ESC/ESCI.
Uso: DUN_PACK=/pasta/com/{ruins,siege,viking} python3 -I scripts/build_dunmere.py
Saída: assets/pixel-art/dunmere/{up-X-Y.png (chão, 512 px), up-p<n>.png/json (peças), up-mapa.png} e scripts/source/dunmere-data.js"""
import json, math, os, sys
import cv2, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); sys.path.insert(0, "scripts")
from scipy.spatial import cKDTree
import sombra_chao as SC
PK = os.environ["DUN_PACK"]; OUT = "assets/pixel-art/dunmere"; ART = "scripts/art-src/dunmere"; PREV = os.environ.get("DUN_PREVIA", "/tmp/dun/previa"); os.makedirs(OUT, exist_ok=True)
G, W, HC, H = 48, 112, 94, 120; PW, PH = W * G, H * G
ab = lambda f: Image.open(f"{PK}/{f}").convert("RGBA")
S7 = {i: ab(f"siege/tile-B-0{i}.png") for i in range(1, 6)}; S2 = {i: ab(f"siege/2048-tile-B-0{i}.png") for i in (1, 2, 3, 4, 5)}; R7 = {i: ab(f"ruins/tile-B-0{i}.png") for i in range(1, 6)}; R2 = {i: ab(f"ruins/tile-B-0{i}_2048.png") for i in (4, 5)}; V7 = {i: ab(f"viking/{i} (1).png") for i in range(1, 7)}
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
# ── materiais (p216.435): nada de ladrilho repetido. Pedra = mosaico de lajes irregulares (o bloco tem 1536 px e fecha sem emenda); terra, grama e areia =
# paletas curtas sobre ruído do mapa inteiro, com pedrinhas, fendas e capim por cima; madeira = tábuas de comprimento sorteado ──
def mosaico(cel, semente, cores, junta, asp=1.3, p=5, solto=.36, fenda=.12, L=1536, grossa=1.7):
    r = np.random.RandomState(semente); nx, ny = round(L / (cel * asp)), round(L / cel); cx, cy = L / nx, L / ny; P = np.array([(((i + .5 * (j % 2) + .5 + r.uniform(-solto, solto)) * cx) % L / asp, ((j + .5 + r.uniform(-solto, solto)) * cy) % L) for j in range(ny) for i in range(nx)]); t = cKDTree(P, boxsize=(L / asp, L)); yy, xx = np.mgrid[0:L, 0:L]
    n = cv2.resize(r.rand(L // 8, L // 8).astype(np.float32), (L, L), interpolation=cv2.INTER_CUBIC); q = np.stack([((xx + (n - .5) * 5) % L) / asp, (yy + (np.roll(n, 99, 1) - .5) * 5) % L], -1).reshape(-1, 2); d, i = t.query(q, 2, p=p, workers=2); d1, d2 = d[:, 0].reshape(L, L), d[:, 1].reshape(L, L); l = i[:, 0].reshape(L, L)
    co = np.array(cores, np.float32); tom_ = r.choice(len(co), len(P), p=[.14, .3, .3, .18, .08][:len(co)]) if len(co) == 5 else r.randint(0, len(co), len(P)); o = co[tom_[l]]; o *= (.965 + .07 * (n > .5))[..., None]; g = (d2 - d1) < grossa; bor = (d2 - d1) < grossa + 2.2
    cl = bor & (np.roll(l, (3, 3), (0, 1)) != l); es = bor & (np.roll(l, (-3, -3), (0, 1)) != l) & ~cl; o[cl] *= 1.13; o[es] *= .84; o[g] = junta
    for _ in range(int(len(P) * fenda)):                                        # fendas curtas
        x, y = r.randint(0, L), r.randint(0, L); a = r.rand() * 6.28
        for k in range(r.randint(5, 14)): a += r.uniform(-.6, .6); x, y = (x + math.cos(a) * 1.4) % L, (y + math.sin(a) * 1.4) % L; o[int(y), int(x)] *= .74
    s_ = r.rand(L, L) > .985; o[s_ & ~g] *= .9; return np.clip(o, 0, 255).astype(np.uint8)
def tabuas(alt, semente, cores, junta, L=1536):
    r = np.random.RandomState(semente); o = np.zeros((L, L, 3), np.float32); co = np.array(cores, np.float32); v = cv2.resize(r.rand(L // 3, L // 24).astype(np.float32), (L, L), interpolation=cv2.INTER_LINEAR)
    for j in range(L // alt):
        y, x = j * alt, -r.randint(0, 90)
        while x < L: w = r.randint(76, 170); a, b = max(0, x), min(L, x + w); o[y:y + alt, a:b] = co[r.randint(len(co))] * r.uniform(.95, 1.05); o[y:y + alt, max(0, b - 1):b] = junta; [o.__setitem__((slice(yy, yy + 2), slice(xx, xx + 2)), np.array(junta) * 1.15) for xx in (a + 3, b - 6) for yy in (y + 4, y + alt - 6) if 0 < xx < L - 2]; x += w
        o[y:y + 1] *= 1.14; o[y + alt - 1:y + alt] = junta
    o *= (.9 + .18 * np.round(v * 5) / 5)[..., None]; return np.clip(o, 0, 255).astype(np.uint8)
def paleta(cores, v): co = np.array(cores, np.uint8); return co[np.clip((v * len(co)).astype(int), 0, len(co) - 1)]
def salpica(o, n, semente, cor_l, cor_d, grama=False):                           # detalhe miúdo: capim (riscos em pé) ou pedrinhas
    r = np.random.RandomState(semente); x, y = r.randint(2, PW - 4, n), r.randint(6, PH - 3, n); k = r.rand(n)
    if grama:
        for h in range(1, 5): q = k > (h - 1) * .24; m = o[y[q] - h, x[q]].astype(np.float32); o[y[q] - h, x[q]] = np.clip(m * np.where(k[q] > .5, 1.17, .82)[:, None], 0, 255)
    else:
        w = 1 + (k * 3).astype(int)
        for dx in range(4): q = w >= dx; o[y[q], x[q] + dx] = cor_l; o[y[q] + 1, x[q] + dx] = cor_d
    return o
def _grama(): return salpica(paleta([(60, 74, 50), (67, 82, 54), (74, 90, 58), (82, 98, 63), (90, 106, 68)], np.clip(.5 + (N1 - .5) * .7 + (N2 - .5) * .5 + (N3 - .5) * .42, 0, .999)), PW * PH // 46, 21, None, None, True)
def _seca(): return salpica(paleta([(92, 90, 60), (102, 99, 66), (112, 108, 72), (122, 117, 78)], np.clip(.5 + (N2 - .5) * .8 + (N3 - .5) * .5, 0, .999)), PW * PH // 50, 22, None, None, True)
def _terra():
    n4 = low(3, 31); o = paleta([(80, 63, 50), (89, 70, 55), (98, 78, 61), (107, 86, 67), (117, 95, 74)], np.clip(.5 + (N1 - .5) * .45 + (N2 - .5) * .62 + (N3 - .5) * .36 + (n4 - .5) * .16, 0, .999)); salpica(o, PW * PH // 420, 23, (132, 116, 98), (66, 52, 44)); salpica(o, PW * PH // 900, 24, (118, 114, 110), (60, 52, 48)); return o
def _areia():
    on = np.sin(YY * .55 + (N2 - .5) * 16 + XX * .03) * .5 + .5; o = paleta([(146, 134, 112), (155, 143, 119), (164, 152, 127), (172, 160, 135), (180, 168, 143)], np.clip(.5 + (N1 - .5) * .5 + (N2 - .5) * .42 + (N3 - .5) * .22 + (on > .86) * .1 - (on < .1) * .06, 0, .999)); return salpica(o, PW * PH // 700, 25, (190, 180, 158), (128, 116, 98))
MAT = {"grama": _grama, "seca": _seca, "terra": _terra, "areia": _areia, "pedra": lambda: lad(Image.fromarray(mosaico(27, 1, [(100, 99, 102), (112, 110, 113), (121, 119, 121), (130, 128, 129), (112, 112, 104)], (66, 64, 70)))), "laje": lambda: lad(Image.fromarray(mosaico(36, 2, [(118, 115, 119), (127, 124, 127), (136, 133, 135), (144, 141, 142), (124, 124, 116)], (76, 72, 82), 1.45, 7, .2, .2))),
       "seixo": lambda: lad(Image.fromarray(mosaico(17, 3, [(82, 77, 75), (92, 87, 84), (100, 94, 90), (110, 103, 98), (88, 80, 72)], (50, 45, 46), 1.15, 2.4, .42, .04))), "negra": lambda: lad(Image.fromarray(mosaico(44, 4, [(60, 61, 70), (67, 68, 78), (74, 75, 84), (80, 82, 92), (64, 68, 70)], (36, 36, 44), 1.2, 8, .1, .22))),
       "assoa": lambda: lad(Image.fromarray(tabuas(16, 5, [(96, 69, 50), (104, 76, 55), (112, 82, 60), (100, 74, 56)], (58, 40, 32)))), "tabua": lambda: lad(Image.fromarray(np.transpose(tabuas(16, 6, [(96, 80, 68), (106, 88, 75), (114, 96, 82), (100, 86, 76)], (58, 48, 44)), (1, 0, 2)))), "rocha": lambda: lad(Image.fromarray(mosaico(38, 7, [(68, 70, 75), (78, 80, 85), (88, 90, 94), (98, 100, 103), (76, 80, 74)], (42, 42, 50), .62, 3, .4, .3)))}
T_ = {}
def tx(n):
    if n not in T_: T_[n] = MAT[n]() if n in MAT else lad(TX[n])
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
costa = np.where(y_ < 47, 87.6 + .7 * np.sin(y_ * .62) + .5 * np.sin(y_ * 1.9), 83.4 + 1.1 * np.sin(y_ * .21 + 1) + .45 * np.sin(y_ * .9)); _a, _b = 45 * G, round(50.4 * G); _t = np.linspace(0, 1, _b - _a); _t = _t * _t * (3 - 2 * _t); costa[_a:_b] = costa[_a - 1] * (1 - _t) + costa[_b] * _t + .22 * np.sin(np.linspace(0, 3 * np.pi, _b - _a))       # a falésia e a praia se encontram numa curva só (antes havia dois degraus retos na emenda)
D0 = (XX / G - costa[:, None]).astype(np.float32) + (N2 - .5) * .5 + (N3 - .5) * .12; D0[HC * G:] = -9
AGP = D0 > 0; PRAIA = YY > 47 * G
# ── chão ──
v = np.clip((N1 * .7 + N2 * .35 + (N3 - .5) * .3 - .5) * 3, 0, 1); v = np.round(v * 5) / 5 * .8; v[HC * G:] = 0; M = (M * (1 - v[..., None]) + tx("seca") * v[..., None]).astype(np.uint8)
for lim, cor, n in ((.60, (104, 70, 96), 5), (.66, (126, 84, 118), 6)):            # urze: manchas roxas da charneca
    q = (low(90, 11) * .72 + low(14, n) * .5) > lim + .17; q &= (YY > 49 * G) | (XX > 66 * G) | (YY < 12 * G); q &= (N3 > .42); M[q] = (M[q] * .55 + np.array(cor) * .45).astype(np.uint8)
EST = [linhaP([(9.5, 88), (12, 82), (18, 78.6), (25, 74), (31, 69.4), (36, 64), (38, 58), (38, 47)], 2.2), linhaP([(18, 78.6), (28, 82), (40, 84), (51, 85)], 1.3), linhaP([(12, 82), (8.5, 76), (9.6, 72)], 1.1), linhaP([(36, 64), (26, 61), (20, 56)], 1.3), linhaP([(37, 62), (47, 60), (54, 56)], 1.3), linhaP([(40, 84), (45, 77), (54, 73)], 1.)]
FALT = [linhaP([(60, 31.5), (66, 31.5), (69, 30), (71, 26), (74, 20), (77, 15), (77, 12.4)], 1.7), linhaP([(68, 31), (70, 37), (72, 42), (72, 48)], 1.7), linhaP([(75, 19), (81, 21), (84, 25)], 1.1)]
for g_ in (EST, FALT): m = org(np.logical_or.reduce(g_), 13); zona("terra", m & ~AGP, "mato"); pisoM(2, m)
m = (N2 + N3 * .4 + (N1 - .5) * .5 - 1.1 * np.clip(np.sqrt(((XX / G - 38.5) / 16.5) ** 2 + ((YY / G - 57.4) / 7.6) ** 2) - .62, 0, 2)) > .62; m &= (YY > 49.5 * G) & (YY < 68 * G) & (XX < 58 * G); zona("terra", m, None)     # terra batida do campo: some aos poucos para fora, sem borda reta
m = org(uniao([(15.8, 18.4, 45.2, 23.6)]), 34, .62); zona("terra", m, "mato"); pisoM(2, m)
m = org(uniao([(35, 17, 6, 27), (15, 29.4, 46.8, 4.6), (27, 25, 22, 13), (17, 28, 10, 3), (49, 28, 11, 3)]), 14); zona("pedra", m, None); pisoM(1, m); j = m & ((N1 * .6 + N2 * .5) > .66) & (N3 > .5); M[j] = (M[j] * .7 + np.array((92, 92, 70)) * .3).astype(np.uint8)
e = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & ~m; M[e] = (M[e] * .7).astype(np.uint8)
_o = 64.3 + 1.0 * np.sin(y_ * .43 + .6) + .55 * np.sin(y_ * 1.07 + 2) + .25 * np.sin(y_ * 2.3); _d = (XX / G - _o[:, None]).astype(np.float32) + (N2 - .5) * 1.5 + (N3 - .5) * .7        # a areia entra no mato em línguas, com capim seco e areia espalhada na passagem
_y = PRAIA & (YY > 47.4 * G) & (YY < HC * G); q = _y & (_d > -1.5) & (_d <= 0); M[q] = (M[q] * .5 + tx("seca")[q] * .5).astype(np.uint8); q = _y & (_d > -.9) & (_d <= 0) & (N3 + N2 * .3 > .62); M[q] = (M[q] * .35 + tx("areia")[q] * .65).astype(np.uint8)
m = (_d > 0) & _y; zona("areia", m, "mato"); pisoM(5, m); AR = m; q = m & (_d < 1.1) & (N3 + N1 * .3 > .8); M[q] = (M[q] * .4 + tx("seca")[q] * .6).astype(np.uint8)
j = m & (N1 + N2 * .3 > .86); M[j] = (M[j] * .9).astype(np.uint8)
M = np.clip(M * (np.round((.86 + .24 * N1) * 24) / 24)[..., None], 0, 255).astype(np.uint8)
# beira do mar: areia molhada, espuma, raso e fundo; na falésia, pedra escura
um = AR & (D0 > -1.1) & ~AGP; M[um] = (M[um] * np.array((.72, .74, .8))).astype(np.uint8); um = AR & (D0 > -.45) & ~AGP; M[um] = (M[um] * .86).astype(np.uint8)
r_ = ~PRAIA & (D0 > -1.3) & ~AGP & (YY < 47.4 * G); r_ = org(r_, 6, .3) & ~AGP; M[r_] = tx("rocha")[r_]; pisoM(7, r_)
w_ = tx("agua").astype(np.float32); fun = np.clip(D0 / 5, 0, 1)[..., None]; q = np.round((1.18 - .5 * fun) * 14) / 14; raso = np.array((70, 108, 118)); W3 = np.clip(w_ * q + (raso - w_ * .4) * np.clip(1 - D0 / 1.5, 0, 1)[..., None] * .35, 0, 255).astype(np.uint8); M[AGP] = W3[AGP]; pisoM(4, AGP)
for a, b, k in ((-.02, .1, 1), (.42, .5, .55), (.86, .92, .3)): e = (D0 > a) & (D0 < b) & (N3 > .3) & (YY < HC * G); M[e] = (M[e] * (1 - k * .8) + np.array((206, 220, 220)) * k * .8).astype(np.uint8)
AGV = AGP.copy()
# ── marcas de uso (p216.436): o chão conta quem passa por ali ──
def pinta(m, cor, k): z = M[m].astype(np.float32); M[m] = np.clip(z * (1 - k) + np.array(cor) * k, 0, 255).astype(np.uint8)
def rodeiras(P, sep=.42, sem=0):                                                # sulcos de carroça: dois riscos fundos com a beira levantada, falhando aqui e ali
    P = np.array(P, float); d = np.gradient(P, axis=0) if len(P) > 1 else P; d /= np.maximum(1e-6, np.hypot(*d.T))[:, None]; nn = np.stack([-d[:, 1], d[:, 0]], 1)
    for l in (-1, 1):
        L = [tuple(np.int32(np.round(q * G))) for q in P + nn * sep * l]; a, b = np.zeros((PH, PW), np.uint8), np.zeros((PH, PW), np.uint8); cv2.polylines(a, [np.array(L)], False, 1, 5); cv2.polylines(b, [np.array(L) + (3, 2)], False, 1, 2); f = (N2 + N3 * .5 > .52) & ~AGP; pinta((a > 0) & f, (62, 48, 40), .5); pinta((b > 0) & (a == 0) & f, (138, 114, 90), .45)
def suave(P):                                                                   # Catmull-Rom com pontos a cada ~meio bloco
    P = [P[0], *P, P[-1]]; o = []
    for i in range(1, len(P) - 2):
        a, b, c__, d = (np.array(P[i + k], float) for k in (-1, 0, 1, 2)); n = max(4, int(np.hypot(*(c__ - b)) * 2)); o += [.5 * (2 * b + (c__ - a) * t + (2 * a - 5 * b + 4 * c__ - d) * t * t + (3 * b - a - 3 * c__ + d) * t ** 3) for t in np.linspace(0, 1, n, endpoint=False)]
    return o + [np.array(P[-2], float)]
def pisado(P, larg=.8):                                                         # caminho a pé: o mato rareia até virar terra, sem beira marcada
    m = cv2.blur(linhaP(suave(P), larg).astype(np.float32), (35, 35)); t = m * 1.5 + (N2 - .5) * .7 + (N3 - .5) * .5; v = ~AGP; M[(t > .74) & v] = tx("terra")[(t > .74) & v]; pinta((t > .5) & (t <= .74) & v, (96, 86, 60), .42)
def lama(x, y, rx, ry, agua=1):                                                 # terra encharcada, com um pouco de água parada no meio
    d = ((XX / G - x) / rx) ** 2 + ((YY / G - y) / ry) ** 2 + (N2 - .5) * .9 + (N3 - .5) * .35; y0, y1, x0, x1 = int((y - ry * 2) * G), int((y + ry * 2) * G), int((x - rx * 2) * G), int((x + rx * 2) * G); s_ = np.s_[max(0, y0):y1, max(0, x0):x1]; z = M[s_].astype(np.float32); q = d[s_]; z[q < 1] = z[q < 1] * .45 + np.array((66, 52, 42)) * .55; z[(q < 1.08) & (q >= 1)] *= .86
    if agua: a = q < .3; z[a] = np.array((74, 84, 88)) * (.94 + .12 * N3[s_][a][:, None]); z[(q < .36) & ~a] *= .72; b = a & (np.roll(q, 3, 0) >= .3); z[b] = (52, 56, 60); c_ = a & (np.roll(q, -3, 0) >= .3); z[c_] = (128, 140, 142)
    M[s_] = np.clip(z, 0, 255).astype(np.uint8)
def espalha(m, n, cores, sem, comp=3, alto=1):                                  # palha, folha, cinza, cascalho dentro de uma máscara
    q = np.random.RandomState(sem); yy, xx = np.nonzero(m); i = q.randint(0, max(1, len(yy)), n)
    for y, x in zip(yy[i], xx[i]):
        c_ = np.array(cores[q.randint(len(cores))]) * q.uniform(.88, 1.1); w = q.randint(1, comp + 1); M[y:y + alto, x:x + w] = np.clip(c_, 0, 255); M[min(PH - 1, y + alto), x:x + w] = (M[min(PH - 1, y + alto), x:x + w] * .66).astype(np.uint8)
def roda(x, y, rx, ry): return (((XX / G - x) / rx) ** 2 + ((YY / G - y) / ry) ** 2 + (N2 - .5) * .7) < 1
rodeiras(suave([(9.5, 88), (12, 82), (18, 78.6), (25, 74), (31, 69.4), (36, 64), (38, 58), (38, 49)])); rodeiras(suave([(18, 78.6), (28, 82), (40, 84), (50, 85)]), .34); rodeiras(suave([(63, 31.5), (69, 30), (71, 26), (74, 20), (77, 15)]), .34)
for P_ in ([(38, 55), (33, 55.4), (28.6, 56.6), (24, 57)], [(38.6, 57), (44, 56.6), (49, 56.4), (54, 57.4)], [(31.4, 54), (31.6, 57.6), (30, 60)], [(46.8, 54.6), (48, 57.4), (50, 60)], [(12, 82), (17, 84.6), (22, 87)], [(9.6, 72), (9.6, 69)], [(51, 85), (53.6, 83.2)], [(33.6, 66.4), (38, 69.6), (44, 70)], [(20, 56), (12, 57.6), (7.4, 58.6)], [(71, 33), (75, 36.4), (79, 42)], [(81, 21), (83.6, 26.4)]): pisado(P_)
lama(27, 58.4, 1.6, .8); lama(44, 58.6, 1.7, .8); lama(38.6, 61.6, 1.5, .7); lama(15.4, 79.8, 1.4, .6); lama(33, 33.4, 1.5, .55, 0); lama(24.6, 39.6, 2.6, .9); lama(28.8, 80.8, 1.2, .5)
espalha(roda(22.4, 38.6, 5.6, 1.6), 900, [(170, 144, 82), (150, 124, 68), (188, 164, 100)], 61, 5); pinta(roda(53.6, 27.5, 2.1, .62), (62, 56, 54), .34); espalha(roda(53.4, 27.4, 1.7, .5), 46, [(74, 70, 72), (92, 88, 88)], 62, 2); espalha(roda(26.8, 86.4, 2.4, 1), 400, [(176, 150, 84), (156, 130, 70)], 63, 5); espalha(roda(51.6, 85.2, 3, 1.2), 420, [(170, 134, 92), (144, 110, 74)], 64, 4)
espalha(cv2.dilate(linhaP(suave([(9.5, 88), (12, 82), (18, 78.6), (25, 74), (31, 69.4), (36, 64), (38, 58), (38, 49)]), 2.9).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & ~linhaP(suave([(9.5, 88), (12, 82), (18, 78.6), (25, 74), (31, 69.4), (36, 64), (38, 58), (38, 49)]), 1.9), 1500, [(126, 122, 118), (106, 102, 100), (142, 136, 128)], 65, 4, 2)
SOL = []
def solido(x, y, w, h): SOL.append([round(x * G), round(y * G), round(w * G), round(h * G)])
# ── penhascos ──
FACE = tx("rocha")[:1536, :1536]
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
def escadaP(a, b, y, alt): FALESC.append((a, b, y, alt))                        # desenhada depois, com as peças da muralha
FALESC = []
penhasco(61.8, 87.3, 46.4, 2.2, [(71, 73)])
# ── muralhas (p216.435) ── seção única: parapeito de trás, piso de lajes, parapeito da frente e face de tijolo de 3 m. O parapeito da FRENTE é objeto (entra
# na ordem de profundidade): quem anda junto dele fica com as pernas atrás das ameias, em vez de pisar em cima delas. O bloqueio acompanha só o que se vê.
B1 = np.array(S2[1].convert("RGB")); B1A = np.array(S2[1])[..., 3]; FROSO = np.array((.93, .95, .97)); AMEIAS, TRAS, LATER, ALTO, ESCS = [], [], [], [], []; ESC_ = np.array((46, 42, 56)); LV = 2.83   # LV: largura da muralha norte-sul, em células
def tijoloM(h, w): f = B1[131:206, 264:506]; return (np.tile(f, (h // 75 + 1, w // 242 + 1, 1))[:h, :w] * FROSO).astype(np.uint8)
def dente(img, x, y, w, alto, prof, al=None):                                   # uma ameia vista de cima e de frente: tampo claro (prof) + frente (alto)
    img[y:y + prof, x:x + w] = (184, 180, 180); img[y + 1:y + 3, x + 1:x + w - 1] = (212, 208, 204); img[y + prof - 2:y + prof, x + 1:x + w - 1] = (160, 156, 160); img[y + prof:y + prof + alto, x:x + w] = (138, 134, 140); img[y + prof:y + prof + alto, x + w - 4:x + w] = (116, 112, 120); img[y + prof + alto // 2, x:x + w] = (112, 108, 116); img[y + prof:y + prof + 1, x:x + w] = (104, 100, 110)
    for q in (np.s_[y, x:x + w], np.s_[y + prof + alto - 1, x:x + w], np.s_[y:y + prof + alto, x], np.s_[y:y + prof + alto, x + w - 1]): img[q] = ESC_
    if al is not None: al[y:y + prof + alto, x:x + w] = 255
def parapeitoF(w, sem=0):                                                       # parapeito da frente, 40 px: ameias em cima de uma cinta de pedra
    o = np.zeros((44, w, 3), np.uint8); al = np.zeros((44, w), np.uint8); o[22:44] = (146, 142, 147); o[22] = ESC_; o[23:26] = (188, 184, 184); o[26:34] = (150, 146, 150); o[34] = (100, 96, 106); o[35:41] = (164, 160, 162); o[41:43] = (92, 88, 98); o[43] = ESC_; al[22:] = 255; al[42:] = 255
    for x in range(19, w, 38): o[27:34, x] = (112, 108, 116)
    n = max(1, round(w / 46)); p = w / n
    for i in range(n): x = round(i * p + p * .2); dente(o, x, 0, round(p * .6), 14, 9, al)
    return o, al
def corta(ab, y):                                                               # um parapeito comprido em pedaços de até 520 px
    a, w = round(ab[0] * G), round(ab[1] * G) - round(ab[0] * G); k = 0; R = []
    while k < w: d = min(460, w - k) if w - k > 520 else w - k; R.append((a + k, y, d)); k += d
    return R
def muroH(x0, x1, yb, tr=None, fr=None):                                        # tr/fr = (início, fim) do parapeito de trás/da frente quando ele para no encontro com outra muralha: o canto fica aberto
    X0, X1, Y1 = round(x0 * G), round(x1 * G), round(yb * G); w = X1 - X0; T = Y1 - 230; F = Y1 - 150                                   # piso de T a F; face de F a Y1
    M[T - 6:F, X0:X1] = tx("laje")[T - 6:F, X0:X1]; M[T:T + 9, X0:X1] = (M[T:T + 9, X0:X1] * .62).astype(np.uint8); M[T + 9:T + 13, X0:X1] = (M[T + 9:T + 13, X0:X1] * .82).astype(np.uint8)
    f = tijoloM(150, w).astype(np.float32); mg = N2[F:Y1, X0:X1] + N1[F:Y1, X0:X1] * .5; f *= (1.06 - .2 * np.linspace(0, 1, 150) ** 1.5)[:, None, None]; f[:46] *= np.linspace(.62, 1, 46)[:, None, None]; mm = (np.arange(150)[:, None] > 104 + 46 * (1 - mg)) & (N3[F:Y1, X0:X1] > .42); f[mm] = f[mm] * .66 + np.array((66, 80, 50)) * .34; M[F:Y1, X0:X1] = np.clip(f, 0, 255); M[Y1 - 16:Y1 - 14, X0:X1] = (96, 92, 102); M[Y1 - 14:Y1, X0:X1] = np.clip(M[Y1 - 14:Y1, X0:X1] * 1.08, 0, 255).astype(np.uint8); M[Y1 - 1, X0:X1] = ESC_
    if 1:                                                                    # parapeito de trás, visto pelo lado do piso
        SOL.append([X0, T - 14, w, 16]); TRAS.extend(corta(tr or (x0, x1), T + 6))
    AMEIAS.extend(corta(fr or (x0, x1), F + 20))
    SOL.append([X0, F + 2, w, 150 - 2]); piso(6, x0, yb - 4.8, x1 - x0, 4.8)
def sombraMuro(X, A, B, larg=46):                                               # sombra da muralha no chão do lado leste, com a ponta em diagonal
    for i in range(larg): y0 = min(B, A + i); M[y0:B, X + i] = (M[y0:B, X + i] * (.64 if i < larg - 8 else .8)).astype(np.uint8)
def muroV(x, y0, y1, vao=None):                                                 # muralha norte-sul vista de cima; vao = (fim do trecho norte, começo do trecho sul)
    X, L = round(x * G), round(LV * G)
    for a, b, ponta in ([(y0, y1, 0)] if vao is None else [(y0, vao[0], 1), (vao[1], y1, 2)]):
        A, B = round(a * G), round(b * G); sombraMuro(X + L, round(17.4 * G) - 150 if x < 40 and a < 14 else A, B + (150 if ponta == 1 else 0)); M[A:B, X:X + L] = tx("laje")[A:B, X:X + L]; M[A:B, X + 26:X + 34] = (M[A:B, X + 26:X + 34] * .66).astype(np.uint8)
        LATER.extend([(X, A, B), (X + L - 26, A, B)]); ALTO.append([X, A - 20, L, B - A + 60])
        for bx in (X, X + L - 26):
            M[A:B, bx:bx + 26] = (142, 138, 143); M[A:B, bx + 2:bx + 5] = (172, 168, 170); M[A:B, bx + 21:bx + 24] = (112, 108, 116); M[A:B, bx] = M[A:B, bx + 25] = ESC_; n = max(1, round((B - A) / 46)); p_ = (B - A) / n
            for i in range(n): dente(M, bx, A + round(i * p_) + 3, 26, 12, 20)
            SOL.append([bx, A, 26, B - A])
        piso(6, x, a, 3, b - a)
        if ponta == 1:                                                          # ponta do trecho norte: parapeito e a face até o chão da passagem
            o, al = parapeitoF(L); f = tijoloM(150, L).astype(np.float32) * (1.04 - .22 * np.linspace(0, 1, 150))[:, None, None]; f[:, :3] *= .5; f[:, -5:] *= .66; f[:30] *= .8; M[B:B + 150, X:X + L] = f.astype(np.uint8); q = M[B - 40:B + 4, X:X + L]; q[al > 0] = (o * FROSO)[al > 0]; M[B + 149, X:X + L] = ESC_; SOL.append([X, B - 24, L, 172]); piso(6, x, b, 3, 3)
        if ponta == 2: TRAS.append((X, A + 6, L)); SOL.append([X, A - 14, L, 18])
def abre(x, y, w, h, piso_=True):                                               # tira o parapeito onde os trechos se encontram e recorta o vão dos sólidos
    global SOL; X0, Y0, X1, Y1 = round(x * G), round(y * G), round((x + w) * G), round((y + h) * G); N = []
    if piso_: M[Y0:Y1, X0:X1] = tx("laje")[Y0:Y1, X0:X1]
    for a, b, w_1, h_1 in SOL:
        if a >= X1 or a + w_1 <= X0 or b >= Y1 or b + h_1 <= Y0: N.append([a, b, w_1, h_1]); continue
        if b < Y0: N.append([a, b, w_1, Y0 - b])
        if b + h_1 > Y1: N.append([a, Y1, w_1, b + h_1 - Y1])
        t, u = max(b, Y0), min(b + h_1, Y1)
        if a < X0: N.append([a, t, X0 - a, u - t])
        if a + w_1 > X1: N.append([X1, t, a + w_1 - X1, u - t])
    SOL = N
def degraus(X0, X1, Y0, n, tom, seed=0, base=True):                             # lance que sobe para o norte: cada degrau tem piso (claro, 6 px), quina e espelho de blocos (10 px); o primeiro é uma laje mais larga e o último encosta no patamar
    q = np.random.RandomState(seed + 5); t = np.array(tom, np.float32); w = X1 - X0
    for i in range(n):
        y = Y0 + i * 16; k = 1.12 - .30 * i / n; g = (.95 + .1 * N3[y:y + 6, X0:X1, None]); M[y:y + 6, X0:X1] = np.clip(t * 1.18 * k * g, 0, 255); M[y, X0:X1] = np.clip(t * .66 * k, 0, 255); M[y + 5, X0:X1] = np.clip(t * 1.42 * k, 0, 255); M[y + 6:y + 16, X0:X1] = np.clip(t * .74 * k * (.95 + .1 * N3[y + 6:y + 16, X0:X1, None]), 0, 255); M[y + 6:y + 8, X0:X1] = np.clip(t * .5 * k, 0, 255); M[y + 15, X0:X1] = np.clip(t * .42 * k, 0, 255)
        x = X0 + q.randint(8, 26)
        while x < X1 - 5: M[y + 7:y + 15, x] = np.clip(t * .46 * k, 0, 255); M[y + 7:y + 15, x + 1] = np.clip(t * .92 * k, 0, 255); x += q.randint(17, 32)
        for _ in range(2): c0 = X0 + q.randint(6, w - 12); c1 = c0 + q.randint(4, 11); M[y + 4:y + 6, c0:c1] = np.clip(t * .82 * k, 0, 255)                  # quinas gastas pelo uso
        m0 = X0 + w // 2 - 13; M[y + 1:y + 5, m0:m0 + 26] = np.clip(M[y + 1:y + 5, m0:m0 + 26] * 1.05, 0, 255)
        if q.rand() < .4: xx = (X0 + q.randint(0, 7)) if q.rand() < .5 else X1 - q.randint(8, 14); M[y + 8:y + 14, xx:xx + 7] = (M[y + 8:y + 14, xx:xx + 7] * .6 + np.array((66, 82, 50)) * .4).astype(np.uint8)
    if base: y = Y0 + n * 16; M[y:y + 7, X0 - 5:X1 + 5] = np.clip(t * 1.04 * (.94 + .1 * N3[y:y + 7, X0 - 5:X1 + 5, None]), 0, 255); M[y + 7:y + 12, X0 - 5:X1 + 5] = np.clip(t * .56, 0, 255); M[y:y + 12, [X0 - 5, X1 + 4]] = ESC_; M[y + 11, X0 - 5:X1 + 5] = ESC_; M[y + 12:y + 17, X0 - 3:X1 + 9] = (M[y + 12:y + 17, X0 - 3:X1 + 9] * .62).astype(np.uint8)
def guarda(X, Y0, Y1, lado=1, tom=(150, 146, 150)):                             # mureta lateral da escada, 16 px: tampo, quina de luz e a face que desce; pilar no começo e no fim
    t = np.array(tom, np.float32); M[Y0:Y1, X:X + 16] = np.clip(t * (.96 + .08 * N3[Y0:Y1, X:X + 16, None]), 0, 255); M[Y0:Y1, X + 1:X + 4] = np.clip(t * 1.24, 0, 255); M[Y0:Y1, X + 12:X + 15] = np.clip(t * .74, 0, 255); M[Y0:Y1, X] = M[Y0:Y1, X + 15] = ESC_
    for y in range(Y0 + 22, Y1 - 10, 26): M[y, X + 1:X + 15] = np.clip(t * .62, 0, 255); M[y + 1, X + 1:X + 15] = np.clip(t * 1.12, 0, 255)
    for y in (Y1 - 26,): al = 22; M[y - 8:y + 14, X - 3:X + 19] = np.clip(t * 1.16, 0, 255); M[y - 7:y - 4, X - 2:X + 18] = np.clip(t * 1.36, 0, 255); M[y + 14:y + 14 + al, X - 3:X + 19] = np.clip(t * .78, 0, 255); M[y + 14:y + 17, X - 3:X + 19] = np.clip(t * .5, 0, 255); [M.__setitem__(z, ESC_) for z in (np.s_[y - 8, X - 3:X + 19], np.s_[y + 13, X - 3:X + 19], np.s_[y + 13 + al, X - 3:X + 19], np.s_[y - 8:y + 14 + al, X - 3], np.s_[y - 8:y + 14 + al, X + 18])]; M[y + 14 + al:y + 19 + al, X:X + 25] = (M[y + 14 + al:y + 19 + al, X:X + 25] * .6).astype(np.uint8)
def escadaN(x0, x1, ytopo, fora):                                              # escada da muralha: patamar no nível do adarve + lance de 14 degraus encostado na face de dentro; fora = +1 (mureta a leste) ou -1 (a oeste)
    X0, X1, T = round(x0 * G), round(x1 * G), round(ytopo * G); P = 62; n = 14; B = T + P + n * 16; a, b = (X0, X1 - 16) if fora > 0 else (X0 + 16, X1); gx = b if fora > 0 else a - 16
    if fora > 0:                                                               # sombra do corpo da escada no chão: larga no alto, some no pé
        for y in range(T + 20, B + 6): L = round(44 * min(1, (B + 6 - y) / (n * 16.))); M[y, X1:X1 + L] = (M[y, X1:X1 + L] * .64).astype(np.uint8)
    M[T:T + P, X0:X1] = tx("laje")[T:T + P, X0:X1]; M[T:T + 7, X0:X1] = (M[T:T + 7, X0:X1] * .66).astype(np.uint8); M[T + P - 3:T + P, a:b] = (196, 192, 190); degraus(a, b, T + P, n, (146, 142, 145), int(x0)); guarda(gx, T, B + 12, fora)
    TRAS.append((X0, T + 6, X1 - X0)); LATER.append((gx, T, B - 40)); ALTO.append([X0 - 4, T - 20, X1 - X0 + 8, P + n * 16 - 20]); SOL.append([X0, T - 14, X1 - X0, 16]); SOL.append([gx - 3, T, 22, B + 14 - T]); piso(1, x0, ytopo, x1 - x0, (B - T) / G); ESCS.append((X0, T - 40, X1, B + 14))
XO, XL = 12.2, 61.8                                                               # muralhas oeste e leste (a leste cresce para fora)
CO, CL = XO + LV - 26 / 48, XL + 26 / 48                                          # quina de dentro dos cantos oeste e leste
muroH(XO, 33.8, 17.4, fr=(CO, 33.8)); muroH(42.2, XL + LV, 17.4, fr=(42.2, CL)); muroV(XO, 12.8, 43.4); muroV(XL, 12.8, 43.4, (27.3, 32.7)); muroH(XO, 33, 48, tr=(CO, 33)); muroH(43, XL + LV, 48, tr=(43, CL))
VS, VN = 48 - 230 / 48, 17.4 - 230 / 48                                         # linha de cima do adarve sul e do norte
for x in (XO, XL): abre(x + .55, VN - .1, LV - 1.1, 1.9); abre(x + .55, VS - 1.1, LV - 1.1, 1.45); abre(x + .55, VN + 1.7, LV - 1.1, 3.2, False)     # os cantos: um piso só
abre(XO + LV - .56, VN + .05, .62, 1.55); abre(XL - .05, VN + .05, .62, 1.55); abre(XO + LV - .56, VS, .62, 1.6); abre(XL - .05, VS, .62, 1.6)
def fechaO(X, y0, y1, lado):                                                    # parapeito lateral nas pontas leste e oeste dos adarves: antes ali havia um bloqueio sem desenho
    A, B = round(y0 * G), round(y1 * G); n = max(1, round((B - A) / 46)); p_ = (B - A) / n; M[A:B, X:X + 26] = (142, 138, 143); M[A:B, X + 2:X + 5] = (172, 168, 170); M[A:B, X + 21:X + 24] = (112, 108, 116); M[A:B, X] = M[A:B, X + 25] = ESC_; [dente(M, X, A + round(i * p_) + 3, 26, 12, 20) for i in range(n)]; SOL.append([X, A, 26, B - A])
for y in (VN, VS): fechaO(round(XO * G), y - .75, y + 1.68, 0); fechaO(round((XL + LV) * G) - 26, y - .75, y + 1.68, 1)
sombraMuro(round((XL + LV) * G), round(VS * G), 48 * G)
for x, a, b in ((XO, VN + .27, VN + 1.8), (XO, VS - 1.1, VS + 1.66), (XL, VN + 1.6, VN + 1.8), (XL, VS - 1.1, VS)): z = np.s_[round(a * G):round(b * G), round(x * G) + 26:round(x * G) + 34]; M[z] = (M[z] * .66).astype(np.uint8)      # a sombra do parapeito segue inteira pelo canto
escadaN(XO + LV, XO + LV + 2, 35.4, 1); abre(XO + LV - .56, 35.45, .6, 1.2); escadaN(XL - 2, XL, 35.4, -1); abre(XL - .04, 35.45, .6, 1.2)
for a_, b_, y_e, al_ in FALESC:                                               # lance talhado na rocha, entre a trilha do farol e a praia
    X0, X1, Y0 = round(a_ * G), round(b_ * G), round(y_e * G) - 14; n = math.ceil((al_ * G + 26) / 16); degraus(X0, X1, Y0, n, (124, 122, 124), 31); guarda(X0 - 14, Y0 - 8, Y0 + n * 16 + 10, 1, (112, 112, 118)); guarda(X1 - 2, Y0 - 8, Y0 + n * 16 + 10, 1, (112, 112, 118)); SOL.extend([[X0 - 16, Y0 - 6, 18, n * 16 + 16], [X1 - 2, Y0 - 6, 18, n * 16 + 16]]); piso(1, a_, y_e, b_ - a_, al_); ESCS.append((X0 - 20, Y0 - 20, X1 + 20, Y0 + n * 16 + 20))
def _parF(): 
    for x, y, w in AMEIAS + TRAS: o, al = parapeitoF(w); IMG[f"parF{w}"] = Image.fromarray(np.dstack([(o * FROSO).astype(np.uint8), al]))
# ── peças ──
IMG = {}; PX = {}; _parF()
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
def semgrama(im, pedra=0, pe=.74):                                                      # as árvores do pacote vêm sobre grama: recorta pelo contorno, fecha os furos da copa e tira a mancha do pé
    a = np.array(im.convert("RGBA")); r = a[..., :3].astype(int); fu = np.median(np.concatenate([r[-1], r[:, 0], r[:, -1]]), 0); g = np.abs(r - fu).sum(2) < 40; k, l = cv2.connectedComponents(g.astype(np.uint8), connectivity=4); b = set(l[0]) | set(l[-1]) | set(l[:, 0]) | set(l[:, -1]); b.discard(0); m = ~np.isin(l, list(b))
    k, l, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=8); m = l == 1 + st[1:, 4].argmax(); ys = np.nonzero(m.any(1))[0]; h0, h1 = ys[0], ys[-1]
    if pedra: m &= ~(r[..., 1] > r[..., 0] + 5)
    else:
        q = m & (np.arange(a.shape[0])[:, None] > h1 - 9) & (r[..., 1] > r[..., 0] + 3); pc = np.median(r[q], 0) if q.any() else fu; lu = r.sum(2).astype(np.float32) / 3; dv = np.sqrt(np.maximum(0, cv2.blur(lu * lu, (3, 3)) - cv2.blur(lu, (3, 3)) ** 2)); bx = np.arange(a.shape[0])[:, None] > h0 + (h1 - h0) * pe; z = m & bx & (np.abs(r - pc).sum(2) < 60) & (dv < 5.5); z = cv2.dilate(cv2.morphologyEx(z.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)), np.ones((3, 3), np.uint8)) > 0; z &= m & bx & (r[..., 1] >= r[..., 0] - 2) & (lu > 40); k, l = cv2.connectedComponents(z.astype(np.uint8), connectivity=8); m &= ~np.isin(l, [i for i in set(l[max(0, h1 - 14):].ravel()) if i])
        for y in range(h0, h0 + int((h1 - h0) * .66)):                          # linha a linha: entre a borda esquerda e a direita da copa não há furo
            x = np.nonzero(m[y])[0]
            if len(x) > 1: m[y, x[0]:x[-1] + 1] = True
        c_ = np.nonzero(m[h0 + 8])[0]; cx = int(c_.mean()) if len(c_) else a.shape[1] // 2
        for y in range(h0, h0 + 5): m[y, :max(0, cx - 3 - (y - h0))] = False; m[y, cx + 4 + (y - h0):] = False
    m = m if pedra else (cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0) | (m & (np.arange(a.shape[0])[:, None] < h0 + (h1 - h0) * .7)); k, l, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=8); mx = st[1:, 4].max(); m = np.isin(l, [i for i in range(1, k) if st[i, 4] >= mx * (.06 if pedra else .999)]); a[~m] = 0; i = Image.fromarray(a); return i.crop(i.getbbox())
def descasca(im, n=9):                                                          # resto da sombra clara do pacote grudado no pé das peças
    a = np.array(im); h, w = a.shape[:2]
    for x in range(w):
        y = h - 1 - int(np.argmax(a[::-1, x, 3] > 0)) if (a[:, x, 3] > 0).any() else -1; k = 0
        while y > h * .5 and k < n and a[y, x, 3] and int(a[y, x, :3].min()) > 118 and int(a[y, x, :3].max()) - int(a[y, x, :3].min()) < 30: a[y, x] = 0; y -= 1; k += 1
    return limpa(Image.fromarray(a))
def frio(im, s=.62, v=.86): a = np.array(im).astype(np.float32); l = a[..., :3].mean(2, keepdims=True); a[..., :3] = (l + (a[..., :3] - l) * s) * v * np.array((.97, 1, 1.02)); return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
for n, x, y in (("pinA", 15, 13), ("pinB", 13, 15), ("carA", 12, 14), ("carB", 13, 14), ("carC", 12, 15), ("rocA", 13, 13), ("rocB", 14, 13)): IMG[n] = frio(semgrama(g2(1, x, y, 1, 1), n[:3] == "roc", {"pinB": .905, "pinA": .84}.get(n, .74)))
# escala (p216.435): as folhas de 768 px saíam pequenas perto da gente; estas peças vêm agora da folha de 2048 px, na altura certa (28 px = 1 m)
def hd(f, q, k): F = {"s": S2, "r": R2}[f[0]][int(f[1])]; x, y, w, h = q; i = F.crop((round(x * 128), round(y * 128), round((x + w) * 128), round((y + h) * 128))); i = descasca(corta(i)); i = limpa(i.resize((max(2, round(i.width * k * .375)), max(2, round(i.height * k * .375))), Image.LANCZOS)); return i.crop(i.getbbox())
HD = {**{n: 1.62 for n in ("tendaA", "tendaB", "tendaD", "tendaE", "tendaF", "tendaG")}, "vigiaA": 1.42, "vigiaB": 1.42, "vigiaC": 1.42, **{n: 1.36 for n in ("cavA", "cavB", "cavC", "cavD", "cavE")}, "carroA": 1.2, "carroB": 1.24, "carroC": 1.24, "rochaA": 1.36, "rochaB": 1.36, "rochaC": 1.36, "rochaD": 1.36, "rochaE": 1.36, "ruiA": 1.42, "ruiB": 1.42, "ruiC": 1.42, "poco": 1.42, "boneco": 1.14, "boneco2": 1.14, "alvo": 1.1, "racE": 1.1, "racL": 1.1, "racS": 1.1, "racM": 1.06, "bigorna": .96, "palic": 1.2, "palicQ": 1.2, "palicB": 1.2, "espet": 1.2, "espet2": 1.2, "jaula": 1.0, "feno0": 1.2, "feno1": 1.2, "fardo": 1.1, "barris": 1.16, "barris2": 1.16, "legume": 1.08, "hortaA": 1.3, "hortaB": 1.3, "hortaC": 1.3, "cercaA": 1.1, "cercaQ": 1.1, "muroR0": 1.4, "muroR1": 1.4, "queimado": 1.3, "balistaF": 1.0, "blocos": 1.2, "tronco": 1.2}
for n, k in HD.items(): f, *q = P[n]; IMG[n] = hd(f, q, k)
for n in ("cavA", "cavB", "cavC", "cavD", "cavE", "carroA", "carroB", "carroC", "vigiaA", "vigiaB", "vigiaC"): IMG[n] = seguebranco(IMG[n])
for n in P:
    if n not in HD and P[n][0][0] != "v" and not n.startswith(("fogo", "flam", "balde")): IMG[n] = descasca(IMG[n])
_mo = limpa(g2(1, 13, 12, 1.5, 1)); _a = np.array(_mo); _k, _l, _st, _ = cv2.connectedComponentsWithStats((_a[..., 3] > 0).astype(np.uint8), connectivity=8); _L = sorted([i for i in range(1, _k) if _st[i, 4] > 500 and _st[i, 2] < 90], key=lambda i: -_st[i, 4])[:6]
for n, i_ in zip(("sam0", "sam1", "sam2", "moi0", "moi1", "moi2"), sorted(_L, key=lambda i: (_st[i, 1] > 50, _st[i, 0]))): q = _a.copy(); q[_l != i_] = 0; x, y, w, h = _st[i_][:4]; i = descasca(Image.fromarray(q).crop((x, y, x + w, y + h))); i = i.crop(i.getbbox()); k = .62 if n == "sam0" else .7; IMG[n] = frio(limpa(i.resize((round(i.width * k), round(i.height * k)), Image.LANCZOS)), .56, .84)
for n in ("sam0", "sam1", "sam2", "moi0", "moi1", "moi2"): IMG.setdefault(n, IMG["sam0"])
for n in ("vigiaA", "vigiaB", "vigiaC"): a = np.array(IMG[n]); a[(a[..., :3].min(2) > 196) & (a[..., 3] > 0), :3] = (58, 42, 38); IMG[n] = Image.fromarray(a)
def recolore(im, cor, k=.8): a = np.array(im).astype(np.float32); l = a[..., :3].mean(2, keepdims=True); a[..., :3] = a[..., :3] * (1 - k) + l / 140 * np.array(cor) * k; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
IMG["tendaV"] = recolore(IMG["tendaE"], (92, 74, 62), .7); IMG["tendaV3"] = recolore(IMG["tendaG"], (74, 66, 66), .7); IMG["tendaV4"] = recolore(IMG["tendaE"], (78, 48, 44), .75).transpose(Image.FLIP_LEFT_RIGHT); IMG["tendaV2"] = recolore(IMG["tendaG"], (104, 82, 62), .6).transpose(Image.FLIP_LEFT_RIGHT); IMG["tendaX"] = recolore(IMG["tendaA"], (150, 138, 112), .55); IMG["tendaY"] = recolore(IMG["tendaB"], (128, 118, 100), .5); IMG["tendaZ"] = recolore(IMG["tendaG"], (120, 104, 84), .5)
_b = np.array(Image.open("assets/pixel-art/hub/village/anvil.png").convert("RGBA").crop((48, 0, 96, 48))); _b[_b[..., 3] < 200] = 0; _b = np.array(Image.fromarray(_b).crop(Image.fromarray(_b).getbbox())); IMG["bigorna"] = Image.fromarray(_b)     # bigorna no cepo, a mesma família da forja do Refúgio (a peça antiga era uma mesa com tampo de metal)
def novo(n, k=1.): i = limpa(Image.open(f"{ART}/novo/{n}-0.png").convert("RGBA")); a = np.array(i); r_ = a[..., :3].astype(int); h = a.shape[0]; ys = np.nonzero(a[..., 3].any(1))[0]; a[(r_[..., 1] > r_[..., 2] + 26) & (r_[..., 1] > r_[..., 0] - 8) & (np.arange(h)[:, None] > ys[-1] - 26)] = 0; i = limpa(Image.fromarray(a)); i = i.crop(i.getbbox()); return i if k == 1 else limpa(i.resize((round(i.width * k), round(i.height * k)), Image.LANCZOS))
for n, k in (("varal", 1), ("secador", .86), ("mantelete", .86), ("cruz", .8), ("antepassado", .9), ("tapecaria", .62)): IMG[n] = frio(novo(n, k), .84, .9)
for n in ("antepassado", "cruz"): i = np.array(IMG[n]).astype(np.float32); l = i[..., :3].mean(2, keepdims=True); i[..., :3] = np.clip((l * 1.05 + 34) * np.array((.98, 1, 1.02)) * (l > 14) + i[..., :3] * (l <= 14), 0, 214); IMG[n] = Image.fromarray(i.astype(np.uint8))      # estátua de pedra gasta, não de ferro
_cb = limpa(Image.open(f"{ART}/novo/casebre.png").convert("RGBA")); _cb = _cb.crop(_cb.getbbox())                  # casa de pedra das Terras Altas (PixelLab), porta na altura de gente
def _capim(a): q = np.array(a); r_ = q[..., :3].astype(int); q[(r_[..., 1] > r_[..., 0] + 6) & (r_[..., 1] > r_[..., 2] + 14) & (np.arange(q.shape[0])[:, None] > q.shape[0] * .8)] = 0; i = limpa(Image.fromarray(q)); i = i.crop(i.getbbox()); q = np.array(i); h, w = q.shape[:2]; q[h - 5:] = 0; h -= 5; q = q[:h]; x_ = np.nonzero(q[h - 34, :, 3])[0]; [q.__setitem__((y, slice(x_[0], x_[-1] + 1)), np.where(q[y, x_[0]:x_[-1] + 1, 3:] > 0, q[y, x_[0]:x_[-1] + 1], q[y - 26, x_[0] + 3 + np.arange(x_[-1] + 1 - x_[0]) % 54])) for y in range(h - 24, h)]; q[h - 24:, :x_[0]] = 0; q[h - 24:, x_[-1] + 1:] = 0; q[h - 1, x_[0]:x_[-1] + 1, :3] = (40, 36, 48); return Image.fromarray(q)
def _palha(a, cor):                                                             # só o telhado muda de cor: palha nova, palha velha, urze
    q = np.array(a).astype(np.float32); y1 = int(q.shape[0] * .62); t = q[:y1]; m = (t[..., 3] > 0) & (np.abs(t[..., 2] - t[..., 0]) < 22) & (t[..., :3].max(2) < 104); l = t[..., :3].mean(2, keepdims=True); t[m, :3] = (l / 74 * np.array(cor))[m]; return Image.fromarray(np.clip(q, 0, 255).astype(np.uint8))
_cb = _capim(_cb); IMG["choupA"] = frio(_palha(_cb, (124, 106, 70)), .86, .92); IMG["choupB"] = frio(_palha(_cb, (112, 92, 62)), .86, .92).transpose(Image.FLIP_LEFT_RIGHT); IMG["choupC"] = frio(_palha(_cb, (92, 86, 66)), .86, .92); IMG["abrigo2"] = frio(_palha(_cb, (100, 80, 58)), .8, .84)
for n in ("choupA", "choupB", "choupC", "abrigo2"): i = np.array(IMG[n]).astype(np.float32); h = i.shape[0]; y0 = round(h * .645); i[y0:y0 + 5, :, :3] *= .56; i[y0 + 5:y0 + 11, :, :3] *= .78; i[:y0, :, :3] *= np.linspace(1.14, .88, y0)[:, None, None]; IMG[n] = Image.fromarray(np.clip(i, 0, 255).astype(np.uint8))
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
def volume(im, eave, porta=None):                                               # telhado inclinado (claro em cima), sombra do beiral na fachada, pé da parede encardido e musgo
    a = np.array(im).astype(np.float32); h, w = a.shape[:2]; q = np.random.RandomState(w + h); n = cv2.resize(q.rand(h // 7 + 3, w // 7 + 3).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); yy = np.arange(h)[:, None]; e = np.broadcast_to(np.asarray(eave).reshape(1, -1), (1, w))
    k = np.where(yy < e, 1.16 - .34 * yy / np.maximum(1, e), np.where(yy < e + 5, .54, np.where(yy < e + 11, .72, np.where(yy < e + 15, .88, 1.)))); k = np.where(yy > h - 12, k * (.98 - .02 * (yy - h + 12)), k); a[..., :3] *= k[..., None]; mu = (yy < e - 3) & (n > .74) & (q.rand(h, w) > .25); a[mu, :3] = a[mu, :3] * .62 + np.array((70, 84, 48)) * .38; mu = (yy > h - 26) & (n > .7) & (q.rand(h, w) > .4) & (a[..., :3].max(2) > 70); a[mu, :3] = a[mu, :3] * .72 + np.array((66, 78, 50)) * .28; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def emenda(im, eave, x=None):                                                   # a junção no meio da parede vira uma coluna de madeira de verdade, e a do telhado uma tábua inteira
    a = np.array(im); x = x or a.shape[1] // 2; h = a.shape[0]; a[eave:h, x - 7:x + 6] = a[eave:h, POSTE:POSTE + 13]; a[:eave, x - 6:x + 6] = a[:eave, x - 36:x - 24]; return Image.fromarray(a)
def monta(alas, frentes, proj=12):                                              # corpo contínuo + portais que avançam: o portal fica NA FRENTE da parede (base mais baixa) e projeta sombra nela
    o, X, bb = junto(alas); H_ = o.height + proj; W_ = o.width; c_ = Image.new("RGBA", (W_, H_)); c_.alpha_composite(o, (0, 0)); a = np.array(c_); P_ = []
    for im, cx in frentes:
        i = im.crop(im.getbbox()); x = round(cx - i.width / 2); y = H_ - i.height; m = np.array(i)[..., 3] > 0
        for d, k in ((13, .8), (7, .72)):                                      # sombra do portal na parede, à direita e embaixo do beiral dele
            z = a[max(0, y + 4):H_, max(0, x + d):min(W_, x + d + i.width)]; mm = m[max(0, -y - 4):][:z.shape[0], max(0, -x - d):][:, :z.shape[1]]; z[..., :3][mm] = (z[..., :3][mm] * k).astype(np.uint8)
        c_ = Image.fromarray(a); c_.alpha_composite(i, (max(0, x), y)) if x >= 0 else None; a = np.array(c_); P_.append(round(cx))
    return Image.fromarray(a), P_
def chamine(o, x, y): ch_ = corta(c("v1", 10, 0, 2, 1)).crop((0, 0, 0, 0)) if 0 else V7[1].crop((543, 3, 559, 23)).resize((32, 40), Image.NEAREST); o.alpha_composite(limpa(soCinza(ch_)), (x, y))
_cl = casaL.crop(casaL.getbbox()); _cn = casaN.crop(casaN.getbbox()); BEIR = 117; POSTE = 65; _cl = emenda(_cl, BEIR); _ce = volume(_cl, BEIR); _cnv = volume(_cn, 83); _cm = _ce.crop((0, 0, 128, _ce.height))
def gab(im): i = im.crop(im.getbbox()); return volume(i, 0) if 0 else i
def palheiro(im):                                                               # chão do telheiro: terra com palha e escuro no fundo, no lugar do cinza liso
    a = np.array(im); i = a[..., :3].astype(int); m = (np.abs(i - np.array((72, 70, 60))).sum(2) < 44) & (i[..., 0] - i[..., 2] > 5) & (np.abs(i[..., 0] - i[..., 1]) < 7) & (a[..., 3] > 0) & (np.arange(a.shape[0])[:, None] > a.shape[0] * .62); m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
    if m.any(): ys = np.nonzero(m)[0]; y0, y1 = ys.min(), ys.max(); q = np.random.RandomState(5); g = np.linspace(.5, 1.02, y1 - y0 + 1); b_ = tx("terra")[300:300 + a.shape[0], 300:300 + a.shape[1]].astype(np.float32); yy, xx = np.nonzero(m); pl = q.rand(len(yy)) > .86; cc = b_[yy, xx]; cc[pl] = np.array((160, 134, 76)) * q.uniform(.7, 1.05, pl.sum())[:, None]; a[yy, xx, :3] = np.clip(cc * g[yy - y0][:, None], 0, 255)
    return Image.fromarray(a)
o, PP = monta([_ce, _cm, _ce], [(gab(gabM), _ce.width + _cm.width // 2 - 2)]); chamine(o, 60, 0); IMG["taverna"] = frio(o, .82, .92); PX["taverna"] = PP[0]
_ga = gaA.crop(gaA.getbbox()); _gb = gaB.crop(gaB.getbbox()); BG = 118; _ga, _gb = palheiro(volume(_ga, BG)), palheiro(volume(_gb, BG))
o, PP = monta([_ga, _cm], [(gab(gabA), _ga.width + _cm.width // 2 - 2)]); fr = limpa(S2[1].crop((1920, 1152, 2048, 1280))); fr = fr.crop(fr.getbbox()); o.alpha_composite(fr, (20, o.height - fr.height - 26)); chamine(o, 30, 0); IMG["forja"] = frio(o, .82, .92); PX["forja"] = PP[0]
o, X, bb = junto([_gb, _ga]); IMG["estabulo"] = frio(o, .8, .92)
o, PP = monta([_cnv, _cnv], [(gab(gabA), _cnv.width * 1.5 - 4)]); IMG["casaA"] = frio(o, .8, .92); PX["casaA"] = PP[0]
o, PP = monta([_cnv, _cnv], [(gab(gabM), _cnv.width * .5 + 2)]); IMG["casaB"] = frio(o, .8, .92); PX["casaB"] = PP[0]
o, PP = monta([_ce, _cm], [(gab(gabA), _ce.width + _cm.width * .5 - 4)]); IMG["casaC"] = frio(o, .8, .92); PX["casaC"] = PP[0]
IMG["galpao"] = frio(_ga, .8, .92)
def queima(im, seed=3):                                                        # queimado (p216.440): o telhado cede em poucos rombos grandes, com o escuro de dentro e os caibros à mostra; borda carbonizada com brasa, fuligem em degradê
    a = np.array(im).astype(np.float32); h, w = a.shape[:2]; r = np.random.RandomState(seed); lo = lambda c, i=cv2.INTER_CUBIC: cv2.resize(r.rand(h // c + 3, w // c + 3).astype(np.float32), (w, h), interpolation=i); n1, n2, n3 = lo(44), lo(14), lo(4, cv2.INTER_NEAREST); ys, xs = np.mgrid[0:h, 0:w]; al = a[..., 3] > 0; tel = h * .475; op = al.copy()
    campo = n1 + n2 * .42 + n3 * .07; topo = ys < 7 + 34 * np.clip(campo - .62, 0, 1); a[topo] = 0; al &= ~topo; furo = al & (campo < .56) & (ys < tel - 16) & (ys > 12)
    k, l = cv2.connectedComponents(furo.astype(np.uint8)); [furo.__setitem__(l == q, False) for q in range(1, k) if (l == q).sum() < 260]
    d = cv2.distanceTransform((~furo).astype(np.uint8), cv2.DIST_L2, 5); lum = a[..., :3].mean(2, keepdims=True); a[..., :3] = a[..., :3] * .55 + lum * .27; fu = np.clip(1 - d / 26, 0, 1) * .62 + np.clip(1 - (tel - ys) / tel, 0, 1) * (ys < tel) * .12 + .16 * (n2 - .4); a[..., :3] *= (1 - np.clip(fu, 0, .8))[..., None]
    dentro = np.array((30, 24, 28)) + (ys / h * 26)[..., None]; a[furo, :3] = dentro[furo]; cai = furo & ((xs + (n2 * 5).astype(int)) % 27 < 5) & (n1 + n3 * .1 > .2); a[cai, :3] = (62, 46, 40); a[furo & ((xs + (n2 * 5).astype(int)) % 27 == 0), :3] = (86, 64, 52); a[furo & (ys % 34 < 4) & (n1 > .3), :3] = (52, 40, 36)
    bo = ~furo & al & (d < 3.2); a[bo, :3] = (24, 19, 22); br = ~furo & al & (d >= 2) & (d < 4.6) & (n3 > .9); a[br, :3] = (168, 72, 32); a[~furo & al & (d < 2.4) & (n3 > .975), :3] = (226, 138, 58); bt = al & (cv2.erode(al.astype(np.uint8), np.ones((3, 3), np.uint8)) == 0) & (ys < tel); a[bt, :3] = (26, 21, 24)
    a[..., 3] = np.where(al, 255, 0); a[~al] = 0; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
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
