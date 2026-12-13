#!/usr/bin/env python3
"""Cidade das Engrenagens (cenário Steampunk) — monta o mapa pintado da fase a partir da arte enviada pelo Rafael
(scripts/art-src/engrenagem: três cenas prontas e três folhas de peças).

Mundo em blocos de 32 px (99 × 69). As cenas entram na resolução original: 1 bloco = 128/3 px da pintura, e o jogo
desenha os pedaços com escala 0,75 (com o zoom 2 da câmera, a arte aparece a 1,5× do original — nítida).
  • Salão da Fornalha   (interior da fábrica, chefe) ......... cena fabrica-dentro  blocos (0, 6)
  • Pátio da Fábrica    (fábrica por fora) ................... cena fabrica-fora    blocos (39, 6)
  • Pátio dos Trilhos   (montado com as folhas) .............. blocos 75–98 × 6–32
  • Rua das Caldeiras   (montada com as folhas) .............. blocos 39–74 × 30–44
  • Praça do Relógio    (cidade, começo no cais) .............. cena cidade         blocos (39, 45)
A porta grande da fábrica leva ao Salão da Fornalha (passagem feita no jogo, por engrenagem.js).

Etapas:  base  → art-src/engrenagem/base.png (+ grade.png para conferir a colisão)
         (gerar_engrenagem_cena.py pinta no PixelLab só as emendas e as áreas montadas)
         final → assets/pixel-art/engrenagem/egb-<x>-<y>.png, egb-meta.json e scripts/engrenagem_level.json
Uso: python3 scripts/build_engrenagem_map.py [base|final]"""
import json, math, os, random, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrenagem_cut import peca
import engrenagem_chao as CHAO

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "scripts", "art-src", "engrenagem")
OUT = os.path.join(ROOT, "assets", "pixel-art", "engrenagem")
COLS, ROWS = 99, 69
K = 128 / 3                      # px da pintura por bloco
W, H = round(COLS * K), round(ROWS * K)
CH = 512
px = lambda t: int(round(t * K))

CENAS = {"int": ("fabrica-dentro.png", 0, 6), "ext": ("fabrica-fora.png", 39, 6), "city": ("cidade.png", 39, 45)}

# ───────────────────────────── colisão das cenas (blocos locais, retângulos inclusivos c0,r0,c1,r1) ─────────────────────────────
SOL = {
 "city": [(0, 0, 14, 8), (15, 0, 17, 9), (18, 1, 18, 5), (21, 1, 23, 5), (24, 0, 26, 5), (22, 5, 24, 5), (27, 0, 31, 6), (32, 0, 35, 5),
          (22, 6, 27, 9), (28, 7, 28, 8), (29, 5, 35, 11), (17, 10, 22, 14), (26, 14, 26, 14), (28, 12, 33, 15), (27, 15, 28, 16),
          (33, 14, 34, 15), (34, 12, 35, 23), (21, 17, 24, 17), (28, 17, 35, 17), (22, 15, 24, 16), (31, 16, 32, 16),
          (20, 18, 22, 23), (29, 18, 35, 23), (23, 21, 24, 23), (28, 21, 28, 23),
          (11, 15, 16, 16), (10, 19, 16, 23), (4, 10, 9, 16), (2, 13, 3, 16), (0, 9, 3, 12), (0, 13, 1, 23), (9, 11, 11, 13),
          (12, 14, 13, 14), (10, 14, 10, 15), (2, 19, 4, 20), (8, 19, 10, 20), (0, 21, 4, 23), (8, 21, 9, 23)],
 "ext": [(0, 0, 35, 10), (0, 11, 16, 11), (24, 11, 31, 11), (34, 11, 35, 11), (11, 10, 16, 12), (24, 11, 26, 12), (0, 12, 1, 23),
         (8, 12, 8, 13), (2, 14, 9, 18), (10, 17, 10, 18), (11, 14, 13, 16), (14, 15, 14, 15), (0, 19, 14, 23), (19, 17, 26, 23),
         (27, 16, 35, 23), (28, 13, 33, 13), (17, 16, 18, 16), (34, 16, 35, 16)],
 "ext_open": [(32, 2, 33, 10), (31, 2, 31, 4), (31, 7, 31, 8), (32, 11, 33, 11), (17, 11, 23, 11)],
 "int": [(0, 0, 35, 2), (0, 0, 1, 23), (34, 0, 35, 23), (0, 21, 35, 23), (2, 2, 9, 8), (10, 4, 11, 5), (13, 2, 22, 8), (23, 4, 30, 8),
         (30, 3, 33, 6), (33, 2, 33, 20), (12, 10, 24, 12), (2, 9, 9, 14), (2, 15, 3, 20), (4, 16, 9, 20), (26, 10, 33, 16),
         (26, 17, 30, 20), (31, 17, 33, 20), (14, 19, 14, 20), (20, 19, 20, 20)],
}
# andáveis do cais na praça (a água em volta é parede)
CITY_OPEN = [(23, 18, 28, 20), (25, 21, 27, 23), (17, 17, 19, 23), (16, 0, 17, 0)]


def grade_cenas(g):
    """marca no mundo (g: 1 = parede) o chão das três cenas"""
    for k, (_, X, Y) in CENAS.items():
        loc = np.zeros((24, 36), np.uint8)
        for c0, r0, c1, r1 in SOL[k]: loc[r0:r1 + 1, c0:c1 + 1] = 1
        if k == "ext":
            for c0, r0, c1, r1 in SOL["ext_open"]: loc[r0:r1 + 1, c0:c1 + 1] = 0
            loc[5:7, 31:33] = 1                                   # caixote pendurado no guindaste
            loc[12:16, 34:36] = 0                                 # saída leste (trilhos)
            loc[17:24, 15:19] = 0                                 # portão aberto
        if k == "city":
            for c0, r0, c1, r1 in CITY_OPEN: loc[r0:r1 + 1, c0:c1 + 1] = 0
        g[Y:Y + 24, X:X + 36] = np.minimum(g[Y:Y + 24, X:X + 36], loc)


# ───────────────────────────── áreas montadas (rua e pátio dos trilhos) ─────────────────────────────
def chao_base(w, h, seed, fonte):
    """chão em ladrilhos das folhas (miolo de cada ladrilho, sem a borda chanfrada), com bordas irregulares"""
    rnd = random.Random(seed); out = Image.new("RGB", (w, h))
    tiles = [peca(k, i).convert("RGB") for k, i in fonte]
    tiles = [t.crop((7, 7, t.width - 7, t.height - 7)) for t in tiles]
    for y in range(-40, h, 62):
        for x in range(-40, w, 62):
            p = rnd.choice(tiles)
            if rnd.random() < .5: p = p.transpose(Image.FLIP_LEFT_RIGHT)
            if rnd.random() < .5: p = p.transpose(Image.FLIP_TOP_BOTTOM)
            m = Image.new("L", p.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, p.size[0] - 1, p.size[1] - 1), 14, 255)
            out.paste(p, (x + rnd.randint(-10, 10), y + rnd.randint(-8, 8)), m.filter(ImageFilter.GaussianBlur(3)))
    return out


PEDRA = [("B", 77), ("B", 78), ("B", 81), ("A", 54)]
MATO = [("B", 79), ("B", 80), ("A", 53)]


def colar(can, im, x, y, sc=1.0, flip=False, anc=(.5, 1.)):
    """cola um recorte RGBA na pintura (x, y em px da pintura; âncora na base do objeto)"""
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if sc != 1: im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * sc))), Image.LANCZOS)
    a = np.array(im); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); im = Image.fromarray(a)
    can.alpha_composite(im, (int(round(x - im.width * anc[0])), int(round(y - im.height * anc[1]))))
    return im.size


def sombra(can, x, y, w, h, a=90):
    s = Image.new("RGBA", can.size, (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.ellipse((x - w / 2, y - h / 2, x + w / 2, y + h / 2), (8, 6, 6, a))
    can.alpha_composite(s.filter(ImageFilter.GaussianBlur(6)))


RUA_X, RUA_Y, RUA_W, RUA_H = 39, 30, 36, 15
TRI_X, TRI_Y, TRI_W, TRI_H = 75, 6, 24, 27


def mascara_rua():
    """andável da rua (blocos locais 36×15)"""
    m = np.ones((RUA_H, RUA_W), np.uint8)
    m[0:3, 15:19] = 0                                    # sai do portão da fábrica
    m[2:7, 12:22] = 0
    m[5:11, 6:30] = 0                                    # largo no meio
    m[10:15, 16:23] = 0                                  # desce até o arco da praça
    m[11:15, 19:21] = 0
    m[7:10, 2:6] = 0                                     # beco à esquerda (baú)
    m[7:10, 30:34] = 0                                   # beco à direita
    # casas: base sólida
    for c0, r0, c1, r1 in [(6, 4, 10, 6), (25, 4, 29, 6), (6, 10, 9, 10), (27, 10, 29, 10), (12, 2, 13, 2), (20, 2, 21, 2)]:
        m[r0:r1 + 1, c0:c1 + 1] = 1
    return m


def mascara_trilhos():
    m = np.ones((TRI_H, TRI_W), np.uint8)
    m[12:16, 0:3] = 0                                    # vem do pátio da fábrica (linhas 18–21 do mundo)
    m[8:23, 2:21] = 0                                    # pátio
    m[3:8, 13:20] = 0                                    # rampa até o galpão
    for c0, r0, c1, r1 in [(3, 8, 7, 10), (15, 3, 19, 4), (8, 16, 11, 17), (14, 18, 18, 19), (2, 20, 4, 22), (18, 8, 20, 11), (11, 9, 12, 10)]:
        m[r0:r1 + 1, c0:c1 + 1] = 1
    return m


def chao(m, w, h, seed):
    """chão desenhado: pedra onde anda, grama no resto"""
    mk = cv2.resize((1 - m).astype(np.float32), (w, h), interpolation=cv2.INTER_NEAREST)
    a = CHAO.misturar(CHAO.pedras(w, h, seed), CHAO.grama(w, h, seed + 1), mk, seed + 2).astype(np.float32) * np.array([1.07, 1.0, .9])
    return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
    return Image.fromarray(CHAO.misturar(CHAO.pedras(w, h, seed), CHAO.grama(w, h, seed + 1), mk, seed + 2)).convert("RGBA")


def borda(can, m, X0, Y0, seed, livres=()):
    """árvores, arbustos e pedras nos blocos de parede que não estão colados ao chão (fecham a área como nas cenas)"""
    r = random.Random(seed); H_, W_ = m.shape; itens = []
    perto = cv2.dilate((1 - m).astype(np.uint8), np.ones((3, 3), np.uint8))
    for rr in range(H_):
        for cc in range(W_):
            if not m[rr, cc] or perto[rr, cc] or any(a <= cc <= c and b <= rr <= d for a, b, c, d in livres): continue
            if r.random() < .34: itens.append((rr + r.uniform(.6, 1.0), cc + r.uniform(.2, .8), r.choice([("A", 18), ("A", 18), ("A", 21), ("A", 22), ("A", 18)]), r.uniform(.75, .95)))
            elif r.random() < .25: itens.append((rr + .8, cc + .5, r.choice([("A", 24), ("A", 26), ("A", 23), ("A", 29), ("B", 90)]), r.uniform(.8, 1.0)))
    for rr, cc, (k, i), sc in sorted(itens):
        colar(can, peca(k, i), X0 + cc * K, Y0 + rr * K, sc=sc, flip=r.random() < .5)
    for _ in range(int(m.sum() * .35)):                                  # arbustos na beirada do chão
        rr, cc = r.randrange(H_), r.randrange(W_)
        if m[rr, cc] and perto[rr, cc] and not any(a <= cc <= c and b <= rr <= d for a, b, c, d in livres):
            colar(can, peca("A", r.choice([24, 26, 31, 29])), X0 + (cc + .5) * K, Y0 + (rr + .9) * K, sc=r.uniform(.7, .9), flip=r.random() < .5)


def montar_rua(can):
    X0, Y0 = px(RUA_X), px(RUA_Y); w, h = px(RUA_W), px(RUA_H)
    m = mascara_rua()
    # fundo: mata e pedras (fora da rua), pedra no chão da rua
    base = chao(m, w, h, 5)
    can.paste(base, (X0, Y0))
    borda(can, m, X0, Y0, 6, livres=[(0, 0, 11, 7), (24, 0, 35, 7), (0, 9, 12, 14), (24, 9, 35, 14)])
    fenda(can, *FENDAS[0])
    L = lambda c, r: (X0 + c * K, Y0 + r * K)
    # casas e oficinas dos dois lados
    colar(can, peca("B", 3), *L(8.2, 7.0), sc=1.15)                    # casa de duas chaminés
    colar(can, peca("B", 1), *L(27.3, 7.0), sc=1.1)                    # fornalha
    colar(can, peca("A", 1), *L(3.2, 7.0), sc=1.05)                    # forja pequena
    colar(can, peca("B", 2), *L(32.6, 7.0), sc=1.05)                   # torre-caldeira
    colar(can, peca("B", 5), *L(8.0, 14.6), sc=1.15)                   # galpão (sul)
    colar(can, peca("A", 8), *L(28.4, 14.4), sc=1.25)                  # caldeira
    colar(can, peca("B", 36), *L(3.5, 14.6), sc=1.0)                   # tanque
    colar(can, peca("C", 3), *L(33.0, 14.5), sc=.85)                   # máquina de roda
    # postes, faixas e miudezas
    for c, r, i, f in [(13.0, 3.2, 63, False), (21.8, 3.2, 64, True), (11.5, 10.2, 65, False), (23.6, 10.2, 63, True)]:
        sombra(can, *L(c, r), 40, 14); colar(can, peca("B", i), *L(c, r), sc=1.05, flip=f)
    for c, r, i in [(5.2, 9.9, 72), (31.3, 9.7, 52), (32.2, 9.8, 73), (3.0, 9.6, 75), (17.0, 10.7, 41)]:
        colar(can, peca("B", i), *L(c, r), sc=1.05)
    colar(can, peca("A", 16), *L(30.4, 9.8)); colar(can, peca("A", 10), *L(14.5, 6.9), sc=.9)
    colar(can, peca("B", 67), *L(16.1, 1.4), sc=1.0); colar(can, peca("B", 69), *L(19.4, 1.4), sc=1.0, flip=True)


def montar_trilhos(can):
    X0, Y0 = px(TRI_X), px(TRI_Y); w, h = px(TRI_W), px(TRI_H)
    m = mascara_trilhos()
    base = chao(m, w, h, 11)
    can.paste(base, (X0, Y0))
    borda(can, m, X0, Y0, 12, livres=[(13, 0, 21, 5), (1, 5, 9, 11), (17, 8, 22, 12)])
    fenda(can, *FENDAS[3])
    L = lambda c, r: (X0 + c * K, Y0 + r * K)
    # trilhos: linha que vem do pátio (linha 14 local) e se divide
    tr = peca("B", 56); cv = peca("B", 55); tw = (tr.width - 6) / K
    c = 0.0
    while c < 17: colar(can, tr, *L(c + tw / 2, 14.6), anc=(.5, .5)); c += tw
    colar(can, cv, *L(4.4, 16.0), anc=(.5, .5), flip=True)
    c = 5.3
    while c < 19: colar(can, tr, *L(c + tw / 2, 21.0), anc=(.5, .5)); c += tw
    colar(can, peca("B", 5), *L(17.0, 5.2), sc=1.25)                     # galpão de carga
    colar(can, peca("B", 23), *L(5.4, 11.0), sc=1.0)                     # guindaste
    colar(can, peca("B", 36), *L(19.4, 12.0), sc=1.05)                   # tanque d'água
    for c, r, i in [(16.3, 20.0, 50), (11.0, 21.4, 51), (3.4, 23.0, 72), (6.2, 17.7, 50), (12.5, 11.0, 48)]:
        colar(can, peca("B", i), *L(c, r), sc=1.05)
    for c, r in [(15.3, 19.6), (17.5, 19.6), (16.4, 20.3)]: colar(can, peca("C", 46), *L(c, r), sc=1.1)
    for c, r, i in [(20.5, 8.6, 63), (2.6, 8.6, 64), (20.6, 22.6, 65)]:
        sombra(can, *L(c, r), 40, 14); colar(can, peca("B", i), *L(c, r), sc=1.05)
    for c, r, i in [(3.0, 22.6, 91), (4.0, 22.8, 92), (19.6, 11.2, 74), (20.4, 11.3, 73)]:
        colar(can, peca("B", i), *L(c, r), sc=1.0)


def abrir_fabrica(im):
    """portão de baixo aberto (folhas giradas contra os pilares, a calçada passa) e a saída leste sem o poste no caminho"""
    im = im.copy()
    esq, dir_ = im.crop((642, 822, 730, 917)), im.crop((730, 822, 818, 917))
    chao_ = im.crop((642, 922, 818, 1017))                                   # calçada logo abaixo do portão
    im.paste(chao_, (642, 822))
    sh = Image.new("RGBA", (176, 95), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    for i in range(30): d.line((0, i, 176, i), (12, 8, 8, int(170 * (1 - i / 30))))
    im.alpha_composite(sh, (642, 822))
    im.alpha_composite(esq.resize((24, 95), Image.LANCZOS), (642, 822))
    im.alpha_composite(dir_.resize((24, 95), Image.LANCZOS), (794, 822))
    # saída leste: a calçada e o trilho continuam no lugar do poste
    im.paste(im.crop((1340, 450, 1436, 650)), (1440, 450))
    return im


def emendas(can):
    """arbustos e árvores em cima das costuras entre as cenas e as áreas montadas (só onde é parede)"""
    g = mundo(); r = random.Random(77)
    linhas = [("h", 30, 39, 75), ("h", 45, 39, 75), ("v", 75, 6, 30)]
    for o, k, a, b in linhas:
        for t in np.arange(a, b, .7):
            c, rr = (t, k) if o == "h" else (k, t)
            ci, ri = int(c), int(rr)
            vz = [(ri + dy, ci + dx) for dy in (-1, 0) for dx in (-1, 0, 1)] if o == "h" else [(ri + dy, ci + dx) for dy in (-1, 0, 1) for dx in (-1, 0)]
            if any(0 <= y < ROWS and 0 <= x < COLS and not g[y, x] for y, x in vz): continue
            kk = r.choice([("A", 24), ("A", 26), ("A", 18), ("A", 23), ("A", 29), ("A", 22)])
            colar(can, peca(*kk), c * K + r.uniform(-8, 8), rr * K + r.uniform(8, 26), sc=r.uniform(.7, .95), flip=r.random() < .5)


# fendas abertas pelo Golem (blocos do mundo): (pontos, largura, semente)
FENDAS = [
 ([(45, 37.6), (49, 38.6), (53, 37.4), (57.5, 38.9), (62, 37.8), (67, 39.0), (70, 38.3)], 1.0, 1),      # rua, de lado a lado
 ([(55, 57.5), (58.5, 58.3), (62, 57.6), (64.5, 59.2)], .55, 2),                                      # praça, perto do chafariz
 ([(57, 20.5), (60.5, 21.8), (64, 21.0), (67.5, 22.3)], .7, 3),                                       # pátio da fábrica
 ([(79, 24.6), (83, 25.6), (87, 24.8), (91, 26.0)], .6, 4),                                                      # pátio dos trilhos
 ([(9.5, 23.5), (13.5, 22.6), (17, 23.6), (21, 22.4), (24.5, 23.4)], .8, 5),                          # salão da fornalha
]


def fenda(can, pts, larg, seed):
    """rachadura no chão com o brilho violeta da Fenda: borda de pedra quebrada, miolo escuro, luz roxa por dentro"""
    r = random.Random(seed); hw, hh = W // 2, H // 2
    P = []
    for (a, b), (c, d) in zip(pts, pts[1:]):
        for t in np.linspace(0, 1, 9)[:-1]:
            P.append(((a + (c - a) * t) * K / 2 + r.uniform(-3, 3), (b + (d - b) * t) * K / 2 + r.uniform(-3, 3)))
    P.append((pts[-1][0] * K / 2, pts[-1][1] * K / 2))
    x0, y0 = int(min(p[0] for p in P)) - 40, int(min(p[1] for p in P)) - 40
    x1, y1 = int(max(p[0] for p in P)) + 40, int(max(p[1] for p in P)) + 40
    w, h = x1 - x0, y1 - y0
    m = np.zeros((h, w), np.uint8)
    n = len(P)
    for i in range(n - 1):
        f = math.sin(math.pi * (i + .5) / (n - 1)) ** .6 * larg * 6 + 1.5
        a = (int(P[i][0] - x0), int(P[i][1] - y0)); b = (int(P[i + 1][0] - x0), int(P[i + 1][1] - y0))
        cv2.line(m, a, b, 1, max(1, int(f)))
        if r.random() < .22:                                              # galhos da rachadura
            ang = r.uniform(0, 2 * math.pi); L_ = r.uniform(8, 20); q = a
            for _ in range(3):
                nq = (int(q[0] + math.cos(ang) * L_ / 3), int(q[1] + math.sin(ang) * L_ / 3)); cv2.line(m, q, nq, 1, 1); q = nq; ang += r.uniform(-.6, .6)
    gw = cv2.resize((1 - mundo()).astype(np.uint8), (hw + 1, hh + 1), interpolation=cv2.INTER_NEAREST)[y0:y1, x0:x1]
    gw = cv2.erode(gw, np.ones((5, 5), np.uint8))
    m = m * gw[:h, :w]
    core = m > 0
    rim = cv2.dilate(m, np.ones((3, 3), np.uint8)) > 0
    glow = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 7) * 2.2
    inner = cv2.erode(m, np.ones((3, 3), np.uint8)) > 0
    reg = can.crop((x0 * 2, y0 * 2, x1 * 2, y1 * 2)).convert("RGB").resize((w, h), Image.NEAREST)
    a = np.asarray(reg).astype(np.float32)
    a = a * (1 - np.clip(glow, 0, 1)[..., None] * .25) + np.clip(glow, 0, 1)[..., None] * np.array([150, 60, 230]) * .35  # luz roxa no chão em volta
    a[rim & ~core] = a[rim & ~core] * .45                                 # borda quebrada
    a[core] = (22, 9, 30)
    a[core & ~inner] = (86, 30, 140)
    mid = cv2.erode(m, np.ones((5, 5), np.uint8)) > 0
    a[inner & ~mid] = (40, 14, 60)
    a[mid] = (176, 96, 246)
    # lascas de pedra soltas
    for _ in range(int(n * larg * 3)):
        i = r.randrange(n); x = int(P[i][0] - x0 + r.uniform(-12, 12)); y = int(P[i][1] - y0 + r.uniform(-9, 9))
        if 1 <= x < w - 2 and 1 <= y < h - 2 and not rim[y, x]:
            a[y:y + 2, x:x + 2] = (150, 120, 112); a[y + 1, x:x + 2] = (70, 52, 50)
    out = Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize((w * 2, h * 2), Image.NEAREST)
    can.paste(out, (x0 * 2, y0 * 2))


def mundo():
    g = np.ones((ROWS, COLS), np.uint8)
    grade_cenas(g)
    g[RUA_Y:RUA_Y + RUA_H, RUA_X:RUA_X + RUA_W] = mascara_rua()
    g[TRI_Y:TRI_Y + TRI_H, TRI_X:TRI_X + TRI_W] = mascara_trilhos()
    return g


def base():
    can = Image.new("RGBA", (W, H), (10, 8, 10, 255))
    montar_rua(can); montar_trilhos(can)
    for k, (f, X, Y) in CENAS.items():
        im = Image.open(os.path.join(A, f)).convert("RGBA")
        if k == "ext": im = abrir_fabrica(im)
        can.alpha_composite(im, (px(X), px(Y)))
    emendas(can)
    for f in FENDAS[1:3] + FENDAS[4:]: fenda(can, *f)
    can.convert("RGB").save(os.path.join(A, "base.png"))
    g = mundo(); np.save(os.path.join(A, "grade.npy"), g)
    v = can.convert("RGB").copy(); d = ImageDraw.Draw(v, "RGBA")
    for r in range(ROWS):
        for c in range(COLS):
            if g[r, c]: d.rectangle((c * K, r * K, (c + 1) * K - 1, (r + 1) * K - 1), (255, 0, 60, 70))
    v.resize((W // 2, H // 2)).save(os.path.join(A, "grade.png")); print("base", W, H)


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


SALAS = [  # id, nome, rect, extra
 ("eg-praca", "Praça do Relógio", (39, 45, 36, 24), {"enemies": [("DEMON", 57, 54), ("GHOST", 50, 58), ("DEMON", 64, 60), ("GHOST", 61, 52)]}),
 ("eg-rua", "Rua das Caldeiras", (39, 30, 36, 15), {"enemies": [("ORC_BRUTE", 56, 37, True), ("DEMON", 49, 37), ("DEMON_CASTER", 64, 36), ("DEMON", 60, 39), ("GHOST", 52, 35)],
                                                   "chests": [(43, 38)]}),
 ("eg-patio", "Pátio da Fábrica", (39, 6, 36, 24), {"enemies": [("ORC_BRUTE", 60, 20), ("DEMON_CASTER", 52, 19), ("DEMON", 66, 21), ("DEMON", 57, 22), ("GHOST", 63, 18), ("DEMON_CASTER", 70, 19)],
                                                   "chests": [(71, 9)]}),
 ("eg-trilhos", "Pátio dos Trilhos", (75, 6, 24, 27), {"enemies": [("ORC_BRUTE", 86, 20, True), ("DEMON", 80, 19), ("DEMON_CASTER", 92, 17), ("DEMON", 88, 25), ("GHOST", 84, 15)],
                                                       "chests": [(93, 25)]}),
 ("eg-fornalha", "Salão da Fornalha", (0, 6, 36, 24), {"final": True, "boss": "IRON_GOLEM", "banner": "SALÃO DA FORNALHA", "zoom": .9, "enemies": []}),
]


def final():
    import glob
    can = Image.open(os.path.join(A, "base.png")).convert("RGB")
    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(os.path.join(OUT, "egb-*.png")): os.remove(f)
    a = np.asarray(can); nc, nr = math.ceil(W / CH), math.ceil(H / CH); have = []
    for y in range(nr):
        for x in range(nc):
            blk = a[y * CH:(y + 1) * CH, x * CH:(x + 1) * CH]
            if (np.abs(blk.astype(int) - (10, 8, 10)).sum(-1) > 12).mean() < .002: continue
            Image.fromarray(blk).save(os.path.join(OUT, f"egb-{x}-{y}.png")); have.append([x, y])
    # luzes: lampiões, janelas e fornalhas acesas (manchas quentes e claras)
    hs = cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA).astype(int)
    warm = ((hs[..., 0] > 225) & (hs[..., 1] > 150) & (hs[..., 2] < 150)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(warm, 8)
    glow = []
    for i in sorted(range(1, n), key=lambda i: -st[i, 4]):
        if st[i, 4] < 5: break
        x, y = cen[i] * 4 * .75
        if all((x - q[0]) ** 2 + (y - q[1]) ** 2 > 50 ** 2 for q in glow): glow.append([round(x), round(y), round(min(3., st[i, 4] / 12), 1)])
    # fendas (para o brilho animado)
    fd = [[[round(x * 32), round(y * 32)] for x, y in pts] for pts, _, _ in FENDAS]
    json.dump({"chunk": CH, "scale": .75, "cols": nc, "rows": nr, "have": have, "glow": glow, "rifts": fd, "bg": 0x0a080a,
               "areas": {"int": [0, 6, 36, 24], "out": [39, 6, 60, 63]}, "door": [59 * 32, 17 * 32 + 20], "inside": [18 * 32, 25 * 32 + 16]},
              open(os.path.join(OUT, "egb-meta.json"), "w"))
    g = mundo(); rooms = []
    for rid, nome, rect, ex in SALAS:
        R = {"id": rid, "name": nome, "rect": dict(zip("xywh", rect)), "ambient": .16, "walls": runs(g, rect),
             "enemies": [dict(type=e[0], col=e[1], row=e[2], **({"elite": True} if len(e) > 3 else {})) for e in ex.get("enemies", [])],
             "decor": [{"type": "chest", "col": c, "row": r, "solid": True} for c, r in ex.get("chests", [])]}
        for k in ("final", "boss", "banner", "zoom"):
            if k in ex: R[k] = ex[k]
        x0, y0, w0, h0 = rect
        for e in R["enemies"] + R["decor"]:                                  # se caiu em parede, vai para o chão livre mais perto
            if g[e["row"], e["col"]] or (e.get("type") == "chest" and g[e["row"] + 1, e["col"]]):
                best = min(((abs(c - e["col"]) + abs(r - e["row"]), c, r) for r in range(y0 + 1, y0 + h0 - 1) for c in range(x0 + 1, x0 + w0 - 1)
                            if not g[r, c] and not g[r + 1, c] and not g[r - 1, c] and not g[r, c - 1] and not g[r, c + 1]))
                print("  ajuste", rid, e["type"], (e["col"], e["row"]), "→", best[1:]); e["col"], e["row"] = best[1], best[2]
        rooms.append(R)
    lv = {"world": {"cols": COLS, "rows": ROWS}, "rooms": rooms, "corridors": [],
          "doors": [{"id": "porta-eg-rua", "orientation": "h", "col": 58, "row": 46, "rooms": ["eg-praca", "eg-rua"]},
                    {"id": "porta-eg-portao-a", "orientation": "h", "col": 54, "row": 28, "rooms": ["eg-rua", "eg-patio"]},
                    {"id": "porta-eg-portao-b", "orientation": "h", "col": 56, "row": 28, "rooms": ["eg-rua", "eg-patio"]},
                    {"id": "porta-eg-trilhos-a", "orientation": "v", "col": 74, "row": 18, "rooms": ["eg-patio", "eg-trilhos"]},
                    {"id": "porta-eg-trilhos-b", "orientation": "v", "col": 74, "row": 20, "rooms": ["eg-patio", "eg-trilhos"]}],
          "spawn": {"col": 65, "row": 64}}
    for d in lv["doors"]:
        for c, r in ([(d["col"], d["row"]), (d["col"] + 1, d["row"])] if d["orientation"] == "h" else [(d["col"], d["row"]), (d["col"], d["row"] + 1)]):
            assert not g[r, c], ("porta em parede", d["id"], c, r)
    assert not g[64, 65]
    json.dump(lv, open(os.path.join(ROOT, "scripts", "engrenagem_level.json"), "w"), ensure_ascii=False)
    print("pedaços", len(have), "luzes", len(glow))


if __name__ == "__main__":
    {"base": base, "final": final}[sys.argv[1] if len(sys.argv) > 1 else "base"]()
