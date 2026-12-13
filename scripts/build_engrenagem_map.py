#!/usr/bin/env python3
"""Cidade das Engrenagens (cenário Steampunk) — monta o mapa pintado da fase a partir da arte enviada pelo Rafael
(scripts/art-src/engrenagem: três cenas prontas e três folhas de peças).

Escala: 1 bloco do jogo (32 px) = 51,2 px da arte; o jogo desenha com escala 0,625 (o herói fica do tamanho certo
perto das portas, barris e postes; com o zoom 2 da câmera a arte aparece a 1,25× do original). Cada cena = 30×20 blocos.
Mundo 85 × 60 blocos:
  • Salão da Fornalha  (interior da fábrica, chefe) ...... cena fabrica-dentro   blocos (0, 5)
  • Pátio da Fábrica   (fábrica por fora) ................ cena fabrica-fora     blocos (35, 5)
  • Pátio dos Trilhos  (montado) ......................... blocos 65–84 × 5–29
  • Rua das Caldeiras  (montada) ......................... blocos 35–64 × 25–39
  • Praça do Relógio   (cidade, começo no cais) ........... cena cidade          blocos (35, 40)
Áreas montadas: chão sintetizado com retalhos do chão das próprias cenas (engrenagem_quilt.py), trilho e vagões
recortados da cena da fábrica, prédios e objetos das folhas sem a franja branca. Tudo que fica em pé (prédios, postes,
árvores, arcos e portões das cenas) vira peça "da frente" desenhada por cima do herói quando ele passa por trás.

Uso: python3 scripts/build_engrenagem_map.py   → assets/pixel-art/engrenagem/egb-*, egf-*, egb-meta.json,
     scripts/engrenagem_level.json, scripts/art-src/engrenagem/base.png e grade.png (conferência)."""
import glob, json, math, os, random, sys
import numpy as np, cv2
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrenagem_cut import peca
import engrenagem_quilt as Q

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "scripts", "art-src", "engrenagem")
OUT = os.path.join(ROOT, "assets", "pixel-art", "engrenagem")
SC = .625                      # escala de desenho no jogo
K = 32 / SC                    # px da arte por bloco = 51,2
COLS, ROWS = 85, 60
W, H = round(COLS * K), round(ROWS * K)
CH = 512
px = lambda t: int(round(t * K))
CENAS = {"int": ("fabrica-dentro.png", 0, 5), "ext": ("fabrica-fora.png", 35, 5), "city": ("cidade.png", 35, 40)}
RUA = (35, 25, 30, 15)         # x, y, w, h em blocos
TRI = (65, 5, 20, 25)

# ───────────────────────── colisão das cenas: retângulos em px da cena (x0, y0, x1, y1) ─────────────────────────
o = 128 / 3                                   # (as listas abaixo foram medidas numa grade de 42,67 px)
def R(c0, r0, c1, r1): return (c0 * o, r0 * o, (c1 + 1) * o, (r1 + 1) * o)
SOL = {
 "city": [R(*r) for r in [(0, 0, 14, 8), (15, 0, 17, 9), (18, 1, 18, 5), (21, 1, 23, 5), (24, 0, 26, 5), (22, 5, 24, 5), (27, 0, 31, 6), (32, 0, 35, 5),
          (22, 6, 27, 9), (28, 7, 28, 8), (29, 5, 35, 11), (17, 10, 22, 14), (26, 14, 26, 14), (28, 12, 33, 15), (27, 15, 28, 16),
          (33, 14, 34, 15), (34, 12, 35, 23), (21, 17, 24, 17), (28, 17, 35, 17), (22, 15, 24, 16), (31, 16, 32, 16),
          (20, 18, 22, 23), (29, 18, 35, 23), (23, 21, 24, 23), (28, 21, 28, 23),
          (11, 15, 16, 16), (10, 19, 16, 23), (4, 10, 9, 16), (2, 13, 3, 16), (0, 9, 3, 12), (0, 13, 1, 23), (9, 11, 11, 13),
          (12, 14, 13, 14), (10, 14, 10, 15), (2, 19, 4, 20), (8, 19, 10, 20), (0, 21, 4, 23), (8, 21, 9, 23)]],
 "city_open": [R(*r) for r in [(23, 18, 28, 20), (25, 21, 27, 23), (17, 17, 19, 23), (16, 0, 17, 0)]],
 "ext": [R(*r) for r in [(0, 0, 35, 10), (0, 11, 16, 11), (24, 11, 31, 11), (34, 11, 35, 11), (11, 10, 16, 12), (24, 11, 26, 12), (0, 12, 1, 23),
         (8, 12, 8, 13), (2, 14, 9, 18), (10, 17, 10, 18), (11, 14, 13, 16), (14, 15, 14, 15), (0, 19, 14, 23), (19, 17, 26, 23),
         (27, 16, 35, 23), (28, 13, 33, 13), (17, 16, 18, 16), (34, 16, 35, 16)]],
 "ext_open": [R(*r) for r in [(32, 2, 33, 10), (31, 2, 31, 4), (31, 7, 31, 8), (32, 11, 33, 11), (17, 11, 23, 11), (34, 12, 35, 15), (15, 17, 18, 23)]]
            + [(1320, 210, 1376, 290)],
 "int": [R(*r) for r in [(0, 0, 35, 2), (0, 0, 1, 23), (34, 0, 35, 23), (0, 21, 35, 23), (2, 2, 9, 8), (10, 4, 11, 5), (13, 2, 22, 8), (23, 4, 30, 8),
         (30, 3, 33, 6), (33, 2, 33, 20), (12, 10, 24, 12), (2, 9, 9, 14), (2, 15, 3, 20), (4, 16, 9, 20), (26, 10, 33, 16),
         (26, 17, 30, 20), (31, 17, 33, 20), (14, 19, 14, 20), (20, 19, 20, 20)]],
}

# ───────────── colisão fina (p216.336): traçada em cima da arte de cada cena, em px da cena ─────────────
# ANDA: retângulos andáveis (x0, y0, x1, y1); BLOQ: obstáculos — ("r", x0, y0, x1, y1) ou ("e", cx, cy, rx, ry), sempre
# a BASE do objeto (onde ele toca o chão), porque o corpo do herói é um quadrado de 18 px nos pés.
ANDA = {
 "city": [(795, 0, 898, 262), (690, 250, 1240, 742), (280, 388, 700, 742), (1235, 520, 1440, 742), (187, 742, 430, 840),
          (205, 838, 305, 1024), (765, 738, 875, 885), (760, 880, 830, 1024), (1142, 728, 1206, 1000), (995, 796, 1215, 886)],
 "ext": [(130, 548, 1536, 768), (768, 505, 1536, 548), (850, 488, 940, 520), (667, 760, 793, 1024)],
 "int": [(90, 185, 1460, 892)],
}
BLOQ = {
 "city": [("e", 852, 550, 140, 92), ("r", 1000, 318, 1186, 412), ("r", 660, 365, 700, 428), ("r", 530, 585, 576, 652),
          ("r", 1088, 585, 1132, 648), ("r", 545, 300, 640, 386), ("r", 447, 382, 507, 422), ("r", 1180, 290, 1242, 372),
          ("r", 1120, 240, 1340, 272), ("r", 1200, 560, 1412, 688), ("r", 1172, 645, 1238, 720), ("r", 1405, 610, 1458, 674),
          ("r", 1342, 700, 1398, 742), ("r", 880, 728, 1142, 796), ("r", 1206, 728, 1440, 796), ("r", 925, 695, 990, 735),
          ("r", 993, 668, 1050, 742), ("r", 488, 660, 742, 742), ("r", 100, 512, 432, 756), ("r", 415, 600, 470, 712),
          ("r", 1235, 495, 1536, 542), ("r", 320, 784, 432, 846), ("r", 178, 830, 207, 950), ("r", 303, 830, 335, 950),
          ("r", 995, 796, 1062, 856), ("r", 1130, 735, 1142, 796), ("r", 1206, 735, 1218, 796), ("r", 1130, 886, 1142, 1000), ("r", 1206, 886, 1218, 1000), ("r", 868, 725, 910, 885),
          ("r", 230, 360, 285, 420), ("r", 640, 240, 700, 262), ("r", 438, 520, 500, 600), ("r", 965, 256, 1010, 300)],
 "ext": [("r", 0, 505, 130, 900), ("r", 100, 556, 432, 768), ("r", 440, 606, 582, 708), ("r", 562, 636, 632, 708),
         ("r", 452, 500, 672, 602), ("r", 716, 640, 772, 716), ("r", 1193, 598, 1492, 642), ("r", 1038, 505, 1110, 562),
         ("r", 1160, 662, 1536, 800), ("r", 380, 760, 460, 830), ("r", 600, 740, 667, 1024), ("r", 793, 740, 870, 1024),
         ("r", 0, 0, 1536, 488), ("r", 0, 488, 850, 505), ("r", 940, 488, 1536, 505)],
 "int": [("r", 90, 90, 400, 365), ("r", 423, 183, 517, 277), ("r", 556, 150, 992, 385), ("r", 527, 428, 1066, 545),
         ("r", 90, 378, 392, 642), ("r", 85, 555, 148, 684), ("r", 78, 652, 382, 712), ("r", 92, 655, 142, 905),
         ("r", 196, 705, 404, 866), ("r", 126, 745, 186, 834), ("r", 598, 818, 644, 892), ("r", 876, 818, 924, 892),
         ("r", 1192, 468, 1362, 658), ("r", 1128, 652, 1448, 716), ("r", 1408, 655, 1448, 875), ("r", 1150, 575, 1186, 716),
         ("r", 1383, 528, 1442, 648), ("r", 1336, 702, 1415, 895), ("r", 1088, 745, 1288, 884), ("r", 1012, 178, 1268, 368),
         ("r", 1282, 148, 1445, 288), ("r", 1398, 85, 1462, 645), ("r", 1118, 416, 1448, 478), ("r", 1124, 416, 1186, 515),
         ("r", 300, 140, 390, 365), ("r", 990, 180, 1015, 250), ("r", 1262, 180, 1290, 300)],
}


# peças "da frente" recortadas das cenas (retângulo em px da cena, linha da base em px): o herói passa por trás
FRENTE_CENA = {
 "city": [((740, 36, 1010, 250), 238, [(795, 152, 898, 250)], [(742, 95, 790, 240), (902, 95, 950, 240)]),
          ((490, 430, 660, 662), 650), ((1070, 430, 1200, 665), 652), ((640, 230, 770, 420), 412, [], [(662, 290, 696, 410)]),
          ((720, 380, 970, 655), 600), ((940, 250, 1190, 420), 410), ((1170, 470, 1440, 705), 690, [], [(1250, 560, 1350, 690)]), ((415, 600, 500, 690), 685),
          ((900, 660, 1010, 760), 745), ((1250, 700, 1330, 760), 745)],
 "ext": [((600, 740, 862, 962), 958, [(667, 822, 793, 958)], [(600, 760, 668, 958), (792, 760, 862, 958), (600, 745, 862, 822)]), ((700, 505, 805, 728), 718), ((395, 630, 475, 835), 828), ((450, 605, 570, 705), 698),
         ((540, 760, 640, 960), 950), ((820, 770, 900, 960), 950)],
 "int": [((520, 410, 1100, 545), 540), ((585, 800, 640, 880), 875), ((845, 800, 900, 880), 875)],
}


def cena_img(k):
    im = Image.open(os.path.join(A, CENAS[k][0])).convert("RGBA")
    if k == "ext": im = abrir_fabrica(im)
    if k == "city":                                                   # abertura no guarda-corpo, em cima da escada do píer
        im = im.copy(); rampa = im.crop((1142, 820, 1206, 890))
        im.paste(rampa, (1142, 730)); im.paste(rampa.crop((0, 0, 64, 20)), (1142, 800))
    return im


def abrir_fabrica(im):
    """portão de baixo aberto (folhas giradas contra os pilares, a calçada passa) e a saída leste sem o poste"""
    im = im.copy()
    esq, dir_ = im.crop((642, 822, 730, 917)), im.crop((730, 822, 818, 917))
    im.paste(im.crop((642, 922, 818, 1017)), (642, 822))
    sh = Image.new("RGBA", (176, 95), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    for i in range(30): d.line((0, i, 176, i), (12, 8, 8, int(170 * (1 - i / 30))))
    im.alpha_composite(sh, (642, 822))
    im.alpha_composite(esq.resize((24, 95), Image.LANCZOS), (642, 822))
    im.alpha_composite(dir_.resize((24, 95), Image.LANCZOS), (794, 822))
    im.paste(im.crop((1340, 450, 1436, 650)), (1440, 450))            # saída leste: calçada e trilho no lugar do poste
    return im


def grade_cena(k):
    """máscara de parede da cena na grade nova (30×20): bloco é parede se mais da metade for parede"""
    m = np.zeros((1024, 1536), np.uint8)
    for x0, y0, x1, y1 in SOL[k]: m[int(y0):int(y1), int(x0):int(x1)] = 1
    for x0, y0, x1, y1 in SOL.get(k + "_open", []): m[int(y0):int(y1), int(x0):int(x1)] = 0
    if k == "ext": m[11 * 43:12 * 43 + 2, 31 * 43 - 4:33 * 43] = 1                # caixote pendurado
    g = cv2.resize(m.astype(np.float32), (30, 20), interpolation=cv2.INTER_AREA) > .5
    g = g.astype(np.uint8)
    if k == "city": g[0, 17:19] = 0; g[1:4, 17:19] = 0; g[0, 14:17] = 1; g[0, 19:22] = 1   # só o vão do arco (2 blocos)
    if k == "ext":
        g[14:20, 13:16] = 0; g[13, 12:17] = 0; g[14:20, 12] = 1; g[14:20, 16] = 1      # vão do portão (3 blocos)
        g[9:13, 28:30] = 0; g[9:13, 29] = 0
    if k == "int": g[19, :] = 1
    return g


# ───────────────────────── recortes com fundo limpo ─────────────────────────
_cache = {}
def P(k, i, sc=1., flip=False):
    key = (k, i, sc, flip)
    if key not in _cache:
        im = peca(k, i)
        if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        if sc != 1: im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * sc))), Image.LANCZOS)
        a = np.array(im); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); _cache[key] = Image.fromarray(a)
    return _cache[key]


class Mapa:
    def __init__(s):
        s.can = Image.new("RGBA", (W, H), (10, 8, 10, 255))
        s.g = np.ones((ROWS, COLS), np.uint8)
        s.front = []            # (x_px, base_px, img, nome)
        s.foot = []             # bases sólidas dos objetos montados (x0, y0, x1, y1) px do mundo
        s.tex = {}

    def frente(s, img, x, base, nome):
        s.front.append((x, base, img, nome))

    def objeto(s, k, i, x, y, sc=1., flip=False, pe=(.8, .3), front=True):
        """objeto das folhas com a base em (x, y) px do mundo; pe = (fração da largura, fração da altura) que é parede"""
        im = P(k, i, sc, flip)
        nome = f"{k}{i}-{int(sc * 100)}{'f' if flip else ''}"
        if front: s.frente(im, x, y, nome)
        else: s.can.alpha_composite(im, (int(x - im.width / 2), int(y - im.height)))
        if pe:
            fw, fh = im.width * pe[0], max(K * .6, im.height * pe[1])
            s.foot.append((x - fw / 2, y - fh, x + fw / 2, y - 2))
            c0, c1 = int((x - fw / 2) / K + .25), int((x + fw / 2) / K - .25)
            r0, r1 = int((y - fh) / K + .3), int((y - 1) / K)
            s.g[max(0, r0):r1 + 1, max(0, c0):c1 + 1] = 1
        return im


# ───────────────────────── chão sintetizado ─────────────────────────
_src = {}
def chao(kind, w, h, seed):
    if kind not in _src: _src[kind] = Q.fontes("cob") if kind == "cob" else Q.fontes("gra", P=40, frac=.55)
    return Q.quilt(_src[kind], w, h, seed=seed) if kind == "cob" else Q.quilt(_src[kind], w, h, P=40, O=10, seed=seed)


def casar(img, ref, f=.85):
    """leva média e contraste de cada canal de img para os de ref (o chão montado fica com a luz da cena ao lado)"""
    a = img.astype(np.float32); r = ref.reshape(-1, 3).astype(np.float32)
    m0, s0 = a.reshape(-1, 3).mean(0), a.reshape(-1, 3).std(0) + 1e-3
    out = (a - m0) / s0 * (s0 + (r.std(0) - s0) * f) + m0 + (r.mean(0) - m0) * f
    return out.clip(0, 255).astype(np.uint8)


def ref_cena(k, boxes):
    a = np.asarray(cena_img(k).convert("RGB"))
    return np.concatenate([a[y0:y1, x0:x1].reshape(-1, 3) for x0, y0, x1, y1 in boxes])


REF_COB = lambda: np.concatenate([ref_cena("city", [(790, 0, 900, 120), (780, 260, 1000, 400)]), ref_cena("ext", [(660, 930, 800, 1020), (780, 520, 990, 590)])])
REF_GRA = lambda: ref_cena("city", [(0, 600, 90, 700), (40, 430, 120, 480)])


def juntar(cob, gra, mask, seed):
    """mask (px, 1 = calçada) → borda irregular com contorno escuro e a grama passando um pouco por cima"""
    rs = np.random.RandomState(seed); h, w = mask.shape
    nz = cv2.resize(rs.rand(h // 10 + 2, w // 10 + 2).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) * .5 \
       + cv2.resize(rs.rand(h // 45 + 2, w // 45 + 2).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) * .5
    m = cv2.GaussianBlur(mask.astype(np.float32), (0, 0), 16) + (nz - .5) * .55
    m = (m > .5).astype(np.uint8)
    m = cv2.resize(cv2.resize(m, (w // 2, h // 2), interpolation=cv2.INTER_NEAREST), (w, h), interpolation=cv2.INTER_NEAREST)
    out = np.where(m[..., None] > 0, cob, gra).astype(np.float32)
    ring = cv2.dilate(m, np.ones((5, 5), np.uint8)) - m
    out[(m > 0) & (cv2.dilate(1 - m, np.ones((7, 7), np.uint8)) > 0)] *= .78      # sombra da beirada da grama
    out[ring > 0] = out[ring > 0] * .55 + np.array([30, 50, 22]) * .45            # contorno escuro de mato
    return out.clip(0, 255).astype(np.uint8)


# ───────────────────────── fenda ─────────────────────────
FENDAS = [
 ([(37.5, 32.2), (41, 33.0), (44.5, 32.3), (48.5, 33.4), (52.5, 32.6), (56.5, 33.5), (60.5, 32.7), (63, 33.2)], 1.0, 1),
 ([(46.5, 49.0), (49.5, 49.8), (52.5, 49.2), (55, 50.4)], .55, 2),
 ([(48, 19.0), (51.5, 20.0), (55, 19.3), (58, 20.3)], .7, 3),
 ([(67.5, 22.8), (71, 23.8), (74.5, 23.0), (78, 24.0)], .6, 4),
 ([(5.5, 18.6), (8.5, 17.9), (11.5, 18.7), (15, 17.8), (18.5, 18.6)], .8, 5),
]


def fenda(can, livre, pts, larg, seed):
    r = random.Random(seed); hw, hh = W // 2, H // 2
    Pp = []
    for (a, b), (c, d) in zip(pts, pts[1:]):
        for t in np.linspace(0, 1, 9)[:-1]:
            Pp.append(((a + (c - a) * t) * K / 2 + r.uniform(-3, 3), (b + (d - b) * t) * K / 2 + r.uniform(-3, 3)))
    Pp.append((pts[-1][0] * K / 2, pts[-1][1] * K / 2))
    x0, y0 = int(min(p[0] for p in Pp)) - 40, int(min(p[1] for p in Pp)) - 40
    x1, y1 = int(max(p[0] for p in Pp)) + 40, int(max(p[1] for p in Pp)) + 40
    w, h = x1 - x0, y1 - y0; m = np.zeros((h, w), np.uint8); n = len(Pp)
    for i in range(n - 1):
        f = math.sin(math.pi * (i + .5) / (n - 1)) ** .6 * larg * 6 + 1.5
        a = (int(Pp[i][0] - x0), int(Pp[i][1] - y0)); b = (int(Pp[i + 1][0] - x0), int(Pp[i + 1][1] - y0))
        cv2.line(m, a, b, 1, max(1, int(f)))
        if r.random() < .22:
            ang = r.uniform(0, 2 * math.pi); q = a
            for _ in range(3):
                nq = (int(q[0] + math.cos(ang) * 5), int(q[1] + math.sin(ang) * 5)); cv2.line(m, q, nq, 1, 1); q = nq; ang += r.uniform(-.6, .6)
    gw = cv2.resize(livre.astype(np.uint8), (W // 2, H // 2), interpolation=cv2.INTER_NEAREST)
    gw = cv2.erode(gw, np.ones((5, 5), np.uint8))[y0:y1, x0:x1]
    m = m * gw[:h, :w]
    core = m > 0; rim = cv2.dilate(m, np.ones((3, 3), np.uint8)) > 0
    glow = np.clip(cv2.GaussianBlur(m.astype(np.float32), (0, 0), 7) * 2.2, 0, 1)
    inner = cv2.erode(m, np.ones((3, 3), np.uint8)) > 0; mid = cv2.erode(m, np.ones((5, 5), np.uint8)) > 0
    a = np.asarray(can.crop((x0 * 2, y0 * 2, x1 * 2, y1 * 2)).convert("RGB").resize((w, h), Image.NEAREST)).astype(np.float32)
    a = a * (1 - glow[..., None] * .25) + glow[..., None] * np.array([150, 60, 230]) * .35
    a[rim & ~core] *= .45; a[core] = (22, 9, 30); a[core & ~inner] = (86, 30, 140); a[inner & ~mid] = (40, 14, 60); a[mid] = (176, 96, 246)
    for _ in range(int(n * larg * 3)):
        i = r.randrange(n); x = int(Pp[i][0] - x0 + r.uniform(-12, 12)); y = int(Pp[i][1] - y0 + r.uniform(-9, 9))
        if 1 <= x < w - 2 and 1 <= y < h - 2 and not rim[y, x] and gw[y, x]: a[y:y + 2, x:x + 2] = (150, 120, 112); a[y + 1, x:x + 2] = (70, 52, 50)
    # só onde a fenda passa (o resto do recorte volta como estava)
    keep = cv2.dilate((glow > .03).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    orig = np.asarray(can.crop((x0 * 2, y0 * 2, x1 * 2, y1 * 2)).convert("RGB")).copy()
    big = np.asarray(Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize((w * 2, h * 2), Image.NEAREST))
    kb = cv2.resize(keep.astype(np.uint8), (w * 2, h * 2), interpolation=cv2.INTER_NEAREST) > 0
    orig[kb] = big[kb]
    can.paste(Image.fromarray(orig), (x0 * 2, y0 * 2))


# ───────────────────────── trilho e vagões da cena da fábrica ─────────────────────────
def trilho(comp):
    e = np.asarray(cena_img("ext").convert("RGB"))
    t = e[590:654, 1104:1168]                                          # 4 dormentes (período 16 px)
    reps = int(math.ceil(comp / 64))
    return Image.fromarray(np.concatenate([t] * reps, 1)[:, :int(comp)]).convert("RGBA")


def vagoes():
    e = cena_img("ext"); return e.crop((1150, 548, 1424, 654))


# ───────────────────────── rua ─────────────────────────
def montar_rua(M):
    x0, y0, w, h = RUA; X0, Y0 = px(x0), px(y0); Wp, Hp = px(w), px(h)
    mk = np.zeros((Hp, Wp), np.uint8)
    # estrada com a largura do portão da fábrica (176 px) e do vão do arco da praça; largo no meio
    for yy in range(Hp):
        t = yy / Hp
        cx = 730 if yy < 230 else (770 if yy < 560 else 770 + (yy - 560) / (Hp - 560) * 76)
        hw = 95 if yy < Hp - 160 else 95 - (yy - (Hp - 160)) / 160 * 44      # afunila até o vão do arco da praça (795–898)
        mk[yy, int(cx - hw):int(cx + hw)] = 1
    cv2.ellipse(mk, (770, 395), (560, 165), 0, 0, 360, 1, -1)
    cob = casar(chao("cob", Wp, Hp, 21), REF_COB()); gra = (chao("gra", Wp, Hp, 22) * .88).astype(np.uint8)
    # perto da praça o calçamento é o de pedras irregulares do vão do arco (mesma pedra de quem chega da cidade)
    Q.ZONAS["arco"] = {"cidade.png": [(796, 120, 900, 240), (800, 255, 990, 420)]}
    arco = casar(Q.quilt(Q.fontes("arco", P=40, frac=.9) or _src["cob"], Wp, 260, P=40, O=10, seed=24), REF_COB(), .5)
    rs = np.random.RandomState(25); t = np.linspace(0, 1, 260)[:, None]
    wm = ((t + (cv2.resize(rs.rand(24, Wp // 12).astype(np.float32), (Wp, 260)) - .5) * .5) > .45).astype(np.float32)[..., None]
    cob[Hp - 260:] = (cob[Hp - 260:] * (1 - wm) + arco * wm).astype(np.uint8)
    M.can.paste(Image.fromarray(juntar(cob, gra, mk, 23)), (X0, Y0))
    walk = cv2.resize(mk.astype(np.float32), (w, h), interpolation=cv2.INTER_AREA) > .55
    M.g[y0:y0 + h, x0:x0 + w] = 1 - walk; M.mk_rua = mk
    fenda(M.can, 1 - M.g, *FENDAS[0])
    L = lambda c, r: (X0 + c * K, Y0 + r * K)
    # casas e oficinas viradas para o largo (bases na beirada do largo)
    for (k, i, c, r, sc, fl) in [("A", 1, 3.0, 5.0, 1.25, False), ("B", 3, 7.6, 5.0, 1.15, False), ("B", 1, 22.4, 5.0, 1.1, False), ("B", 2, 26.9, 5.0, 1.05, False),
                                 ("A", 8, 22.6, 14.6, 1.3, False), ("C", 3, 27.0, 14.6, .85, False)]:
        M.objeto(k, i, *L(c, r), sc=sc, flip=fl, pe=(.86, .42))
    for c, r, i, fl in [(11.2, 3.6, 63, False), (17.2, 3.6, 64, True), (10.6, 11.0, 64, False), (19.6, 11.0, 63, True)]:
        M.objeto("B", i, *L(c, r), sc=1.05, flip=fl, pe=(.4, .1))
    for c, r, k, i in [(5.6, 9.6, "B", 72), (24.8, 9.4, "B", 52), (25.6, 9.5, "B", 73), (13.0, 6.8, "A", 10), (4.4, 9.4, "B", 75)]:
        M.objeto(k, i, *L(c, r), sc=1.0, pe=(.8, .45))
    M.objeto("A", 16, *L(24.0, 9.6), pe=(.8, .45))
    M.objeto("B", 67, *L(13.1, 1.4), pe=(.5, .2)); M.objeto("B", 69, *L(16.4, 1.4), flip=True, pe=(.5, .2))
    return mk


# ───────────────────────── pátio dos trilhos ─────────────────────────
def montar_trilhos(M):
    x0, y0, w, h = TRI; X0, Y0 = px(x0), px(y0); Wp, Hp = px(w), px(h)
    mk = np.zeros((Hp, Wp), np.uint8)
    mk[470:684, 0:120] = 1                                             # entrada (mesma altura da saída do pátio)
    mk[560:690, 900:Wp] = 1                                            # o trilho sai pelo leste
    cv2.rectangle(mk, (40, 300), (900, 1100), 1, -1)
    cv2.rectangle(mk, (560, 120), (900, 300), 1, -1)                   # rampa até o galpão
    Q.ZONAS["fab"] = {"fabrica-fora.png": [(1180, 470, 1536, 590), (1180, 650, 1536, 700), (760, 500, 990, 590)]}
    cob = casar(Q.quilt(Q.fontes("fab", P=40, frac=.85, files=("fabrica-fora.png",)), Wp, Hp, P=40, O=10, seed=31),
                ref_cena("ext", [(1180, 470, 1536, 590), (1180, 650, 1536, 690)]), .9); gra = (chao("gra", Wp, Hp, 32) * .88).astype(np.uint8)
    M.can.paste(Image.fromarray(juntar(cob, gra, mk, 33)), (X0, Y0))
    walk = cv2.resize(mk.astype(np.float32), (w, h), interpolation=cv2.INTER_AREA) > .55
    M.g[y0:y0 + h, x0:x0 + w] = 1 - walk; M.mk_tri = mk
    # linha de trilho que vem do pátio da fábrica (mesma altura) até a plataforma de carga
    tr = trilho(Wp); M.can.alpha_composite(tr, (X0, Y0 + 590))          # segue para o leste, some no mato
    M.can.alpha_composite(vagoes(), (X0 + 300, Y0 + 548))
    M.foot.append((X0 + 300, Y0 + 596, X0 + 574, Y0 + 650))                # vagões em cima do trilho
    fenda(M.can, 1 - M.g, *FENDAS[3])
    L = lambda c, r: (X0 + c * K, Y0 + r * K)
    M.objeto("B", 5, *L(14.3, 5.6), sc=1.35, pe=(.86, .4))             # galpão
    M.objeto("B", 36, *L(4.0, 21.2), sc=1.05, pe=(.85, .4))            # tanque
    for c, r in [(11.0, 19.6), (12.3, 19.9), (11.6, 20.4)]: M.objeto("C", 46, *L(c, r), sc=1.2, pe=(.6, .3))
    for c, r, k, i in [(15.4, 10.6, "B", 75), (16.6, 10.6, "B", 74), (1.9, 7.0, "B", 91), (8.6, 17.0, "B", 72), (15.6, 20.6, "C", 41), (3.5, 15.2, "A", 16)]:
        M.objeto(k, i, *L(c, r), sc=1.0, pe=(.8, .4))
    for c, r, i in [(2.4, 6.0, 63), (17.6, 6.0, 64), (17.6, 21.6, 65), (2.0, 21.4, 63)]:
        M.objeto("B", i, *L(c, r), sc=1.05, pe=(.4, .1))
    return mk


def borda(M, area, seed, mk=None):
    """árvores e arbustos (peças da frente) no mato em volta das áreas montadas e em cima das costuras"""
    r = random.Random(seed); x0, y0, w, h = area
    livre = (1 - M.g).astype(np.uint8); perto = cv2.dilate(livre, np.ones((3, 3), np.uint8))
    for rr in range(y0, y0 + h):
        for cc in range(x0, x0 + w):
            if not M.g[rr, cc] or perto[rr, cc]: continue
            tx, ty = (cc + .5) * K, (rr + .9) * K
            if any(fx - im.width / 2 - 30 < tx < fx + im.width / 2 + 30 and fy - im.height - 10 < ty < fy + 60 for fx, fy, im, _ in M.front): continue
            if r.random() < .45:
                k, i = r.choice([("A", 18), ("A", 18), ("A", 22), ("A", 18), ("A", 22), ("A", 21)])
                M.objeto(k, i, (cc + r.uniform(.3, .7)) * K, (rr + r.uniform(.8, 1.0)) * K, sc=r.choice([.8, .9]), flip=r.random() < .5, pe=None)
            elif r.random() < .35:
                k, i = r.choice([("A", 24), ("A", 26), ("A", 23), ("A", 29)])
                M.objeto(k, i, (cc + .5) * K, (rr + .9) * K, sc=.9, flip=r.random() < .5, pe=None)


def emenda_suave(M):
    """faixa de 28 px em que a área montada e a cena se misturam (sem linha reta de corte)"""
    a = np.asarray(M.can).astype(np.float32); B = 28
    for o_, k, a0, b0 in [("h", 25, 35, 65), ("h", 40, 35, 65), ("v", 65, 5, 25)]:
        if o_ == "h":
            y = px(k); x0, x1 = px(a0), px(b0)
            a[y - 3:y + 3, x0:x1] = cv2.GaussianBlur(a[y - 6:y + 6, x0:x1], (1, 5), 0)[3:9]
        else:
            x = px(k); y0, y1 = px(a0), px(b0)
            a[y0:y1, x - 3:x + 3] = cv2.GaussianBlur(a[y0:y1, x - 6:x + 6], (5, 1), 0)[:, 3:9]
    M.can = Image.fromarray(a.clip(0, 255).astype(np.uint8))


def ponte(M, sx0, sx1, linha, lado, prof=150, seed=0):
    """junção de caminho: espelha o calçamento da cena (lado = +1 cena embaixo, -1 cena em cima) por cima da área
    montada e mistura com borda irregular — o caminho continua sem linha reta"""
    a = np.asarray(M.can).astype(np.float32); rs = np.random.RandomState(seed)
    if lado > 0: faixa = a[linha:linha + prof, sx0:sx1][::-1]; dst = (linha - prof, linha)
    else: faixa = a[linha - prof:linha, sx0:sx1][::-1]; dst = (linha, linha + prof)
    h, w = faixa.shape[:2]
    t = np.linspace(1, 0, h)[:, None] if lado > 0 else np.linspace(0, 1, h)[:, None]   # 1 = colado na cena
    t = t[::-1] if lado > 0 else t[::-1]
    nz = cv2.resize(rs.rand(h // 12 + 2, w // 12 + 2).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    wgt = ((t + (nz - .5) * .5) > .5).astype(np.float32)
    wgt = cv2.resize(cv2.resize(wgt, (w // 2, h // 2), interpolation=cv2.INTER_NEAREST), (w, h), interpolation=cv2.INTER_NEAREST)
    edge = np.abs(np.arange(w) - w / 2) / (w / 2); wgt *= (edge < .92)[None, :]
    a[dst[0]:dst[1], sx0:sx1] = a[dst[0]:dst[1], sx0:sx1] * (1 - wgt[..., None]) + faixa * wgt[..., None]
    M.can = Image.fromarray(a.clip(0, 255).astype(np.uint8))


def mata(M, linha_px, x0, x1, livres, seed, horizontal=True):
    """faixa densa de árvores e arbustos por cima da costura (fora do caminho), em três fileiras desencontradas"""
    r = random.Random(seed)
    for fila, (dy, step) in enumerate([(-1.7, .62), (-.7, .55), (.35, .7)]):
        t = x0 + r.uniform(0, step * K)
        while t < x1:
            if not any(a - 40 < t < b + 40 for a, b in livres):
                k, i = r.choice([("A", 18), ("A", 18), ("A", 22), ("A", 18), ("A", 24), ("A", 26), ("A", 18), ("A", 22)] + ([("A", 21)] if r.random() < .25 else []))
                sc = r.uniform(.78, .95) if i in (18, 21, 22) else .95
                xx, yy = (t, linha_px + dy * K + r.uniform(-10, 10)) if horizontal else (linha_px + dy * K + r.uniform(-10, 10), t)
                M.objeto(k, i, xx, yy, sc=round(sc, 2), flip=r.random() < .5, pe=None)
            t += step * K * r.uniform(.8, 1.2)


def costuras(M):
    r = random.Random(77)
    for o_, k, a, b in [("h", 25, 35, 65), ("h", 40, 35, 65), ("v", 65, 5, 25)]:
        for t in np.arange(a, b, .55):
            c, rr = (t, k) if o_ == "h" else (k, t)
            ci, ri = int(c), int(rr)
            vz = [(ri + dy, ci + dx) for dy in (-2, -1, 0, 1) for dx in (-1, 0, 1)] if o_ == "h" else [(ri + dy, ci + dx) for dy in (-1, 0, 1) for dx in (-2, -1, 0, 1)]
            if any(0 <= y < ROWS and 0 <= x < COLS and not M.g[y, x] for y, x in vz): continue
            k2, i = r.choice([("A", 24), ("A", 26), ("A", 18), ("A", 23), ("A", 29), ("A", 22)])
            M.objeto(k2, i, c * K + r.uniform(-8, 8), rr * K + r.uniform(10, 26), sc=r.choice([.8, .9]), flip=r.random() < .5, pe=None)


def frente_cenas(M):
    """recorta (GrabCut) arcos, portões, postes, chafariz, barraca… das cenas para desenhar por cima do herói"""
    for k, lst in FRENTE_CENA.items():
        a = np.asarray(cena_img(k).convert("RGB")); _, X, Y = CENAS[k]
        for j, it in enumerate(lst):
            (x0, y0, x1, y1), base = it[0], it[1]; furos = it[2] if len(it) > 2 else []; fixo = it[3] if len(it) > 3 else []
            pad = 20; Xa, Ya, Xb, Yb = max(0, x0 - pad), max(0, y0 - pad), min(1536, x1 + pad), min(1024, y1 + pad)
            sub = np.ascontiguousarray(a[Ya:Yb, Xa:Xb][..., ::-1]); m = np.zeros(sub.shape[:2], np.uint8)
            cv2.grabCut(sub, m, (x0 - Xa, y0 - Ya, x1 - x0, y1 - y0), np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_RECT)
            mm = ((m == 1) | (m == 3)).astype(np.uint8)
            mm = cv2.morphologyEx(mm, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
            for fx0, fy0, fx1, fy1 in fixo: mm[max(0, fy0 - Ya):fy1 - Ya, max(0, fx0 - Xa):fx1 - Xa] = 1
            for fx0, fy0, fx1, fy1 in furos: mm[max(0, fy0 - Ya):fy1 - Ya, max(0, fx0 - Xa):fx1 - Xa] = 0   # vão por onde se passa
            mm[base - Ya:, :] = 0                                     # nada abaixo da base (o chão continua na pintura)
            rgba = np.dstack([a[Ya:Yb, Xa:Xb], mm * 255]).astype(np.uint8)
            ys, xs = np.nonzero(mm)
            if not len(ys): continue
            rgba = rgba[ys.min():base - Ya, xs.min():xs.max() + 1]
            im = Image.fromarray(rgba, "RGBA")
            cx = Xa + xs.min() + im.width / 2
            M.frente(im, px(X) + cx, px(Y) + base, f"c{k}{j}")


def mundo_cenas(M):
    for k, (f, X, Y) in CENAS.items():
        M.can.alpha_composite(cena_img(k), (px(X), px(Y)))
        M.g[Y:Y + 20, X:X + 30] = grade_cena(k)


# ───────────────────────── fase ─────────────────────────
SALAS = [
 ("eg-praca", "Praça do Relógio", (35, 40, 30, 20), {"enemies": [("DEMON", 50, 46), ("GHOST", 44, 50), ("DEMON", 55, 50), ("GHOST", 53, 45)]}),
 ("eg-rua", "Rua das Caldeiras", (35, 25, 30, 15), {"enemies": [("ORC_BRUTE", 50, 32, True), ("DEMON", 43, 32), ("DEMON_CASTER", 57, 31), ("DEMON", 53, 34), ("GHOST", 46, 30)],
                                                   "chests": [(39, 33)]}),
 ("eg-patio", "Pátio da Fábrica", (35, 5, 30, 20), {"enemies": [("ORC_BRUTE", 51, 17), ("DEMON_CASTER", 45, 16), ("DEMON", 56, 18), ("DEMON", 49, 19), ("GHOST", 53, 15), ("DEMON_CASTER", 60, 17)],
                                                   "chests": [(62, 7)]}),
 ("eg-trilhos", "Pátio dos Trilhos", (65, 5, 20, 25), {"enemies": [("ORC_BRUTE", 74, 19, True), ("DEMON", 70, 17), ("DEMON_CASTER", 79, 15), ("DEMON", 76, 25), ("GHOST", 72, 13)],
                                                       "chests": [(80, 26)]}),
 ("eg-fornalha", "Salão da Fornalha", (0, 5, 30, 20), {"final": True, "boss": "IRON_GOLEM", "banner": "SALÃO DA FORNALHA", "zoom": .9, "enemies": []}),
]


def runs(g, rect):
    x, y, w, h = rect; out = []
    for r in range(y, y + h):
        c = x
        while c < x + w:
            if g[r, c]:
                c0 = c
                while c < x + w and g[r, c]: c += 1
                out.append({"x": c0, "y": r, "w": c - c0, "h": 1})
            else: c += 1
    return out


def portas(g):
    """passagens de 2 blocos nas junções (achadas na grade)"""
    D = []
    def h_(nm, row, cs, rooms):
        cs = [c for c in cs if not g[row, c]]
        for c in cs[::2]:
            c = min(c, cs[-1] - 1) if len(cs) > 1 else c
            D.append({"id": f"porta-{nm}-{c}", "orientation": "h", "col": c, "row": row, "rooms": rooms})
    def v_(nm, col, rs, rooms):
        rs = [r for r in rs if not g[r, col]]
        for r in rs[::2]:
            r = min(r, rs[-1] - 1) if len(rs) > 1 else r
            D.append({"id": f"porta-{nm}-{r}", "orientation": "v", "col": col, "row": r, "rooms": rooms})
    h_("eg-arco", 41, range(35, 65), ["eg-praca", "eg-rua"])
    h_("eg-portao", 23, range(35, 65), ["eg-rua", "eg-patio"])
    v_("eg-trilhos", 64, range(5, 25), ["eg-patio", "eg-trilhos"])
    return D


CEL = 8 / SC                                    # célula fina: 8 px do jogo = 12,8 px da arte


def colisao(M):
    """andável em px da arte para o mundo todo → (g grosso 32 px, células finas 8 px, retângulos sólidos em px do jogo)"""
    Wm = np.zeros((H, W), np.uint8)
    for k, (_, X, Y) in CENAS.items():
        ox, oy = px(X), px(Y); loc = np.zeros((1024, 1536), np.uint8)
        for x0, y0, x1, y1 in ANDA[k]: loc[int(y0):int(y1), int(x0):int(x1)] = 1
        for o in BLOQ[k]:
            if o[0] == "r": loc[int(o[2]):int(o[4]), int(o[1]):int(o[3])] = 0
            else: cv2.ellipse(loc, (int(o[1]), int(o[2])), (int(o[3]), int(o[4])), 0, 0, 360, 0, -1)
        Wm[oy:oy + 1024, ox:ox + 1536] = np.maximum(Wm[oy:oy + 1024, ox:ox + 1536], loc)
    for (x0, y0, w, h), mk in ((RUA, M.mk_rua), (TRI, M.mk_tri)):
        X0, Y0 = px(x0), px(y0); m = cv2.dilate(mk.astype(np.uint8), np.ones((70, 70), np.uint8))      # beirada de grama de ~35 px
        Wm[Y0:Y0 + m.shape[0], X0:X0 + m.shape[1]] = np.maximum(Wm[Y0:Y0 + m.shape[0], X0:X0 + m.shape[1]], m)
    for x0, y0, x1, y1 in M.foot: Wm[max(0, int(y0)):int(y1), max(0, int(x0)):int(x1)] = 0
    # árvores, arbustos e pedras das áreas montadas: tronco/base sólido
    for x, base, im, nome in M.front:
        if nome.startswith("c"): continue
        a = np.asarray(im)[..., 3] > 0; ys, xs = np.nonzero(a)
        if not len(ys): continue
        bw = (xs.max() - xs.min()) * .55; bh = max(16, im.height * .2)
        Wm[max(0, int(base - bh)):int(base), max(0, int(x - bw / 2)):int(x + bw / 2)] = 0
    nx, ny = int(round(W / CEL)), int(round(H / CEL))
    cel = (cv2.resize(Wm.astype(np.float32), (nx, ny), interpolation=cv2.INTER_AREA) < .55).astype(np.uint8)
    g = cel[:ROWS * 4, :COLS * 4].reshape(ROWS, 4, COLS, 4).min(axis=(1, 3)).astype(np.uint8)
    rest = cel.copy()
    for r in range(ROWS):
        for c in range(COLS):
            if g[r, c]: rest[r * 4:r * 4 + 4, c * 4:c * 4 + 4] = 0
    rects, used = [], np.zeros_like(rest)
    for r in range(rest.shape[0]):
        c = 0
        while c < rest.shape[1]:
            if rest[r, c] and not used[r, c]:
                c0 = c
                while c < rest.shape[1] and rest[r, c] and not used[r, c]: c += 1
                r1 = r + 1
                while r1 < rest.shape[0] and rest[r1, c0:c].all() and not used[r1, c0:c].any(): r1 += 1
                used[r:r1, c0:c] = 1; rects.append([c0 * 8, r * 8, (c - c0) * 8, (r1 - r) * 8])
            else: c += 1
    return g, cel, rects, Wm


def main():
    M = Mapa()
    mundo_cenas(M)
    montar_rua(M); montar_trilhos(M)
    for f in FENDAS[1:3] + FENDAS[4:]: fenda(M.can, 1 - M.g, *f)
    frente_cenas(M)
    # caminhos atravessando as costuras sem linha reta (o calçamento da cena continua dentro da área montada)
    # praça → rua: a cor da estrada vai virando a da calçada da cena (sombreada pelas árvores) até a costura,
    # e as pedras da cena sobem um pouco por cima, com borda irregular
    a = np.asarray(M.can.convert("RGB")).astype(np.float32); y, xa, xb = px(40), px(35) + 720, px(35) + 990
    ref = a[y + 2:y + 34, px(35) + 800:px(35) + 895].reshape(-1, 3)
    D = 320; reg = a[y - D:y, xa:xb]; flat = reg.reshape(-1, 3)
    m0, s0 = flat.mean(0), flat.std(0) + 1e-3; tgt = (reg - m0) / s0 * ref.std(0) + ref.mean(0)
    wgt = (np.linspace(0, 1, D) ** 1.6)[:, None, None]
    a[y - D:y, xa:xb] = reg * (1 - wgt) + tgt * wgt
    # a cena tem uma linha escura na borda de cima: no caminho, troca as primeiras linhas por pedras de logo abaixo
    pa, pb = px(35) + 797, px(35) + 896
    a[y:y + 14, pa:pb] = a[y + 22:y + 36, pa:pb]
    # as pedras da cena sobem por cima da estrada, com borda de cima irregular em pedra inteira (sem pontilhado)
    D2 = 70; src = a[y + 14:y + 14 + D2, pa:pb][::-1]; wd = pb - pa; rs = np.random.RandomState(7)
    top = cv2.resize(rs.rand(1, wd // 22 + 2).astype(np.float32), (wd, 1), interpolation=cv2.INTER_CUBIC)[0] * 46 + 8
    msk = (np.arange(D2)[:, None] >= top[None, :]).astype(np.float32)
    msk = cv2.morphologyEx(msk, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))[..., None]
    a[y - D2:y, pa:pb] = a[y - D2:y, pa:pb] * (1 - msk) + src[::-1][::-1] * msk
    edge = (cv2.dilate(msk[..., 0], np.ones((3, 3), np.uint8)) - msk[..., 0]) > 0
    a[y - D2:y, pa:pb][edge] *= .6
    M.can = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    ponte(M, px(35) + 640, px(35) + 820, px(25), -1, 150, 2)                 # portão da fábrica → rua
    a = np.asarray(M.can.convert("RGB")).astype(np.float32); y0, y1, xs, D = px(5) + 455, px(5) + 700, px(65), 240   # pátio → trilhos
    fx = a[y0:y1, xs - D:xs][:, ::-1]; h = y1 - y0; rs = np.random.RandomState(3)
    nz = cv2.resize(rs.rand(h // 40 + 2, D // 40 + 2).astype(np.float32), (D, h), interpolation=cv2.INTER_CUBIC)
    nz = nz + cv2.resize(rs.rand(h // 10 + 2, D // 10 + 2).astype(np.float32), (D, h), interpolation=cv2.INTER_CUBIC) * .3
    t = np.linspace(1, 0, D)[None, :]
    ww = ((t + (nz - .65) * .45) > .45).astype(np.float32)
    ww = cv2.morphologyEx(ww, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); ww = cv2.morphologyEx(ww, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    ww = cv2.resize(cv2.resize(ww, (D // 2, h // 2), interpolation=cv2.INTER_NEAREST), (D, h), interpolation=cv2.INTER_NEAREST)
    ww *= (np.abs(np.arange(h) - h / 2) / (h / 2) < .9)[:, None]
    a[y0:y1, xs:xs + D] = a[y0:y1, xs:xs + D] * (1 - ww[..., None]) + fx * ww[..., None]
    M.can = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    M.can = M.can.convert("RGBA"); tr = trilho(px(20)); M.can.alpha_composite(tr, (px(65), px(5) + 590))  # o trilho por cima da ponte
    emenda_suave(M)
    mata(M, px(40), px(35), px(65), [(px(35) + 760, px(35) + 935)], 41)
    mata(M, px(25), px(35), px(65), [(px(35) + 630, px(35) + 830)], 42)
    mata(M, px(65), px(5), px(5) + 440, [], 43, horizontal=False); mata(M, px(65), px(5) + 720, px(30), [], 44, horizontal=False)
    borda(M, RUA, 6); borda(M, TRI, 12)
    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(os.path.join(OUT, "egb-*.png")) + glob.glob(os.path.join(OUT, "egf-*.png")): os.remove(f)
    # peças da frente: as que não estão em cima de chão andável perto também entram na pintura (sem custo no jogo)
    livre = cv2.dilate((1 - M.g).astype(np.uint8), np.ones((5, 5), np.uint8))
    front, usados = [], {}
    for x, base, im, nome in sorted(M.front, key=lambda t: t[1]):
        c0, c1 = int((x - im.width / 2) / K), int((x + im.width / 2) / K)
        r0, r1 = int((base - im.height) / K), int(base / K)
        perto = livre[max(0, r0):min(ROWS, r1 + 1), max(0, c0):min(COLS, c1 + 1)].any()
        M.can.alpha_composite(im, (int(x - im.width / 2), int(base - im.height)))
        if not perto and not nome.startswith("c"): continue
        if nome not in usados:
            usados[nome] = f"egf-{len(usados)}"; im.save(os.path.join(OUT, usados[nome] + ".png"))
        front.append([round(x * SC, 1), round(base * SC, 1), usados[nome]])
    can = M.can.convert("RGB"); can.save(os.path.join(A, "base.png"))
    a = np.asarray(can); nc, nr = math.ceil(W / CH), math.ceil(H / CH); have = []
    for y in range(nr):
        for x in range(nc):
            blk = a[y * CH:(y + 1) * CH, x * CH:(x + 1) * CH]
            if (np.abs(blk.astype(int) - (10, 8, 10)).sum(-1) > 12).mean() < .002: continue
            Image.fromarray(blk).save(os.path.join(OUT, f"egb-{x}-{y}.png")); have.append([x, y])
    hs = cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA).astype(int)
    warm = ((hs[..., 0] > 225) & (hs[..., 1] > 150) & (hs[..., 2] < 150)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(warm, 8); glow = []
    for i in sorted(range(1, n), key=lambda i: -st[i, 4]):
        if st[i, 4] < 4: break
        x, y = cen[i] * 4 * SC
        if all((x - q[0]) ** 2 + (y - q[1]) ** 2 > 45 ** 2 for q in glow): glow.append([round(x), round(y), round(min(3., st[i, 4] / 10), 1)])
    fd = [[[round(x * 32), round(y * 32)] for x, y in pts] for pts, _, _ in FENDAS]
    g, cel, solid, Wm = colisao(M)
    # porta da fábrica (px do mundo) e chegada dentro do salão
    door = [round((35 * K + 893) * SC), round((5 * K + 500) * SC)]
    inside = [round((0 * K + 768) * SC), round((5 * K + 790) * SC)]
    json.dump({"chunk": CH, "scale": SC, "cols": nc, "rows": nr, "have": have, "front": front, "glow": glow, "rifts": fd, "bg": 0x0a080a,
               "areas": {"int": [0, 5, 30, 20], "out": [35, 5, 50, 55]}, "door": door, "inside": inside, "solid": solid}, open(os.path.join(OUT, "egb-meta.json"), "w"))
    rooms = []
    for rid, nome, rect, ex in SALAS:
        Rr = {"id": rid, "name": nome, "rect": dict(zip("xywh", rect)), "ambient": .16, "walls": runs(g, rect),
              "enemies": [dict(type=e[0], col=e[1], row=e[2], **({"elite": True} if len(e) > 3 else {})) for e in ex.get("enemies", [])],
              "decor": [{"type": "chest", "col": c, "row": r, "solid": True} for c, r in ex.get("chests", [])]}
        for k in ("final", "boss", "banner", "zoom"):
            if k in ex: Rr[k] = ex[k]
        x0, y0, w0, h0 = rect
        for e in Rr["enemies"] + Rr["decor"]:
            ok = lambda c, r: not cel[r * 4 - 2:r * 4 + 6, c * 4 - 2:c * 4 + 6].any()
            if not ok(e["col"], e["row"]):
                best = min((abs(c - e["col"]) + abs(r - e["row"]), c, r) for r in range(y0 + 1, y0 + h0 - 1) for c in range(x0 + 1, x0 + w0 - 1) if ok(c, r))
                e["col"], e["row"] = best[1], best[2]
        rooms.append(Rr)
    sp = {"col": 57, "row": 56}
    assert not cel[sp["row"] * 4 + 1:sp["row"] * 4 + 3, sp["col"] * 4 + 1:sp["col"] * 4 + 3].any(), "começo em parede"
    lv = {"world": {"cols": COLS, "rows": ROWS}, "rooms": rooms, "corridors": [], "doors": portas(g), "spawn": sp}
    json.dump(lv, open(os.path.join(ROOT, "scripts", "engrenagem_level.json"), "w"), ensure_ascii=False)
    np.save(os.path.join(A, "grade.npy"), g)
    v = can.copy(); d = ImageDraw.Draw(v, "RGBA")
    for r in range(cel.shape[0]):
        for c in range(cel.shape[1]):
            if cel[r, c]: d.rectangle((c * CEL, r * CEL, (c + 1) * CEL - 1, (r + 1) * CEL - 1), (255, 0, 60, 90) if not g[r // 4, c // 4] else (255, 0, 60, 45))
    for dd in lv["doors"]:
        c, r = dd["col"], dd["row"]; ww, hh = (2, 1) if dd["orientation"] == "h" else (1, 2)
        d.rectangle((c * K, r * K, (c + ww) * K, (r + hh) * K), outline=(0, 255, 255, 255), width=4)
    v.resize((W // 2, H // 2)).save(os.path.join(A, "grade.png"))
    np.save(os.path.join(A, "celulas.npy"), cel); v.save(os.path.join(A, "grade-cheia.png"))
    print("sólidos finos", len(solid)); print("pedaços", len(have), "frente", len(front), "texturas", len(usados), "luzes", len(glow), "portas", len(lv["doors"]))


if __name__ == "__main__":
    main()
