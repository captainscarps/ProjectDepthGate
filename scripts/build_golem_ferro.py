#!/usr/bin/env python3
"""Golem de Ferro — folha do chefe a partir do modelo do Rafael (scripts/art-src/golem-ferro/modelo.png).
A arte não é redesenhada: o modelo é animado por partes (pernas, braços, cabeça, chaminé) com deformação suave nos
movimentos pequenos e peças rígidas nos grandes (o soco e a morte, em que ele se desmonta). A fornalha do peito e os
olhos pulsam, a fumaça da chaminé sobe em loop e o vapor sai dos canos nos golpes.
Folha 8×6 de 256×256 (mesma ordem do Golem de Lava): andar 0–7, parado 8–15, ataque 16–23 (preparo 16–19,
golpe 20–23), dano 24–27, morte 32–39, fase 40–47.
Saída: assets/pixel-art/bosses/boss-iron-golem.png"""
import math, os
import numpy as np, cv2
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts", "art-src", "golem-ferro", "modelo.png")
OUT = os.path.join(ROOT, "assets", "pixel-art", "bosses", "boss-iron-golem.png")
FW = 256
WS = .4                    # escala de trabalho
FS = .45                   # trabalho → folha (total 0,18)

# ── modelo sem o fundo branco, separado em corpo e fumaça ──
a = np.array(Image.open(SRC).convert("RGBA"))
rgb = a[..., :3].astype(int); white = rgb.min(-1) > 235
n, lab = cv2.connectedComponents(white.astype(np.uint8), connectivity=4)
bgl = np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])
alpha = np.where(np.isin(lab, bgl) & white, 0, 255).astype(np.uint8)
if (a[..., 3] < 10).mean() > .05: alpha = np.where(a[..., 3] > 128, 255, 0).astype(np.uint8)   # o modelo já vem com fundo transparente
# franja clara do recorte
inner = cv2.erode(alpha, np.ones((3, 3), np.uint8)); fr = (alpha > 0) & (inner == 0) & (rgb.min(-1) > 200)
alpha[fr] = 0
a[..., 3] = alpha
H0, W0 = alpha.shape
gray = (np.abs(rgb[..., 0] - rgb[..., 2]) < 40) & (rgb.max(-1) > 110)
yy, xx = np.mgrid[0:H0, 0:W0]
smoke = (alpha > 0) & (yy < 175) & ~((xx > 500) & (xx < 680) & (yy > 140)) & gray
smoke |= (alpha > 0) & (yy < 150)
body = a.copy(); body[smoke, 3] = 0
smk = a.copy(); smk[~smoke, 3] = 0

def work(img): return cv2.resize(img, (round(W0 * WS), round(H0 * WS)), interpolation=cv2.INTER_AREA)
B = work(body).astype(np.float32); SM = work(smk).astype(np.float32)
h, w = B.shape[:2]
P = lambda x, y: (x * WS, y * WS)

# ── brilho da fornalha e dos olhos ──
bf = B[..., :3]; hsv = cv2.cvtColor(bf.clip(0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
GLOW = ((hsv[..., 0] < 32) & (hsv[..., 1] > 120) & (hsv[..., 2] > 200) & (B[..., 3] > 0)).astype(np.float32)
_zone = np.zeros((h, w), np.float32)
for x0, y0, x1, y1 in [(680, 585, 870, 705), (670, 385, 810, 455), (525, 235, 655, 325)]:
    _zone[int(y0 * WS):int(y1 * WS), int(x0 * WS):int(x1 * WS)] = 1
GLOW = ((bf[..., 0] > 140) & (B[..., 3] > 0)).astype(np.float32) * _zone * np.clip((bf[..., 1] - 20) / 200, .25, 1)

# ── pesos das partes (máscaras suaves) ──
def soft(poly, sig=12):
    m = np.zeros((h, w), np.float32)
    cv2.fillPoly(m, [np.array([[x * WS, y * WS] for x, y in poly], np.int32)], 1)
    return cv2.GaussianBlur(m, (0, 0), sig)
Wt = {
 "legL": soft([(300, 880), (640, 860), (640, 1247), (300, 1247)]),
 "legR": soft([(640, 900), (1010, 900), (1010, 1180), (640, 1180)]),
 "armL": soft([(150, 620), (480, 620), (480, 1010), (150, 1010)]),
 "armR": soft([(870, 600), (1110, 600), (1110, 950), (870, 950)]),
 "head": soft([(600, 300), (840, 300), (840, 520), (600, 520)], 8),
 "top": soft([(370, 130), (870, 130), (870, 320), (370, 320)], 8),
}
PIV = {"legL": P(500, 860), "legR": P(820, 900), "armL": P(400, 560), "armR": P(940, 560), "head": P(720, 520), "top": P(620, 330)}


def warp(img, moves, glob=(0, 0, 0, (0, 0)), sx=1., sy=1.):
    """moves: parte → (dx, dy, ângulo°) em px de trabalho; glob: (dx, dy, ângulo, pivô) do corpo todo"""
    X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    DX = np.zeros_like(X); DY = np.zeros_like(Y)
    for k, (dx, dy, ang) in moves.items():
        px_, py_ = PIV[k]; t = math.radians(ang); c, s = math.cos(t), math.sin(t)
        rx = c * (X - px_) - s * (Y - py_) + px_ - X; ry = s * (X - px_) + c * (Y - py_) + py_ - Y
        DX += Wt[k] * (rx + dx); DY += Wt[k] * (ry + dy)
    gx, gy, ga, (gpx, gpy) = glob; t = math.radians(ga); c, s = math.cos(t), math.sin(t)
    X2, Y2 = X - DX, Y - DY
    # corpo todo: rotação/escala em volta do pivô (inversa)
    Xc, Yc = X2 - gx - gpx, Y2 - gy - gpy
    Xs = (c * Xc + s * Yc) / sx + gpx; Ys = (-s * Xc + c * Yc) / sy + gpy
    return cv2.remap(img, Xs, Ys, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)


FOOT = (w * .5, h - 2)

def glow_boost(img, k):
    """k > 0: fornalha mais forte; k < 0: apagando"""
    g = warp_last_glow if False else None
    return img


def shade(img, glowmap, k, flash=0.):
    o = img.copy()
    if k:
        add = glowmap[..., None] * np.array([255, 170, 60], np.float32) * k
        o[..., :3] = o[..., :3] + add if k > 0 else o[..., :3] * (1 + glowmap[..., None] * k * .8)
    if flash: o[..., :3] = o[..., :3] * (1 - flash) + 255 * flash
    return o


def smoke_layer(t, strength=1., burst=0.):
    """fumaça da chaminé: o desenho original sobe, alarga e some em loop (duas cópias defasadas)"""
    out = np.zeros_like(SM)
    for ph in (0., .5):
        u = (t + ph) % 1.
        M = np.float32([[1 + u * .25, 0, -u * 18 + 10 * u], [0, 1 + u * .15, -u * 22]])
        cx, cy = 610 * WS, 160 * WS
        M[0, 2] += cx - cx * (1 + u * .25); M[1, 2] += cy - cy * (1 + u * .15)
        s = cv2.warpAffine(SM, M, (w, h), flags=cv2.INTER_LINEAR)
        f = (1 - abs(u - .35) / .65) if u > .35 else min(1, u / .2 + .3)
        s[..., 3] *= max(0, f) * strength * .9
        out = over(out, s)
    if burst:
        for i in range(10):
            cx = (610 + math.sin(i * 2.1) * 30) * WS; cy = (150 - burst * 60 - i * 6) * WS
            r = (14 + i * 2) * WS * (.6 + burst)
            m = np.zeros((h, w), np.float32); cv2.circle(m, (int(cx), int(cy)), int(r), 1, -1)
            m = cv2.GaussianBlur(m, (0, 0), 3) * (1 - burst) * .8
            puff = np.dstack([np.full((h, w), 200, np.float32), np.full((h, w), 196, np.float32), np.full((h, w), 204, np.float32), m * 255])
            out = over(out, puff)
    return out


def over(dst, src):
    sa = src[..., 3:4] / 255.; da = dst[..., 3:4] / 255.
    oa = sa + da * (1 - sa)
    oc = (src[..., :3] * sa + dst[..., :3] * da * (1 - sa)) / np.maximum(oa, 1e-6)
    return np.dstack([oc, oa * 255])


def steam(cx, cy, t, n=7, spread=40, rise=50, col=(214, 210, 220)):
    """jatos de vapor (px de trabalho)"""
    out = np.zeros((h, w, 4), np.float32)
    rs = np.random.RandomState(int(cx * 7 + cy))
    for i in range(n):
        ang = rs.uniform(-1, 1) * spread * math.pi / 180 - math.pi / 2
        d = t * rise * rs.uniform(.6, 1.1)
        x, y = cx + math.cos(ang) * d, cy + math.sin(ang) * d
        r = 3 + t * 9 * rs.uniform(.7, 1.2)
        m = np.zeros((h, w), np.float32); cv2.circle(m, (int(x), int(y)), int(r), 1, -1)
        m = cv2.GaussianBlur(m, (0, 0), 1.5) * (1 - t) * .85
        out = over(out, np.dstack([np.full((h, w), col[0], np.float32), np.full((h, w), col[1], np.float32), np.full((h, w), col[2], np.float32), m * 255]))
    return out


def sparks(cx, cy, t, n=14):
    out = np.zeros((h, w, 4), np.float32); rs = np.random.RandomState(5)
    for i in range(n):
        ang = rs.uniform(math.pi * 1.05, math.pi * 1.95); sp = rs.uniform(30, 75)
        x, y = cx + math.cos(ang) * sp * t, cy + math.sin(ang) * sp * t + 60 * t * t
        if 0 <= int(x) < w - 2 and 0 <= int(y) < h - 2:
            c = (255, 230, 120) if i % 2 else (255, 150, 40)
            out[int(y):int(y) + 2, int(x):int(x) + 2] = (*c, 255 * (1 - t))
    return out


def dust(cx, cy, t, wd=120):
    out = np.zeros((h, w, 4), np.float32)
    for side in (-1, 1):
        for i in range(5):
            x = cx + side * (12 + t * wd * (.4 + i * .15)); y = cy - i * 3 - t * 8
            r = 5 + t * 10
            m = np.zeros((h, w), np.float32); cv2.circle(m, (int(x), int(y)), int(r), 1, -1)
            m = cv2.GaussianBlur(m, (0, 0), 2) * (1 - t) * .7
            out = over(out, np.dstack([np.full((h, w), 150, np.float32), np.full((h, w), 130, np.float32), np.full((h, w), 118, np.float32), m * 255]))
    return out


# ── peça rígida: antebraço e punho direito (o que dá o soco) ──
fist_poly = [(872, 610), (1105, 610), (1105, 945), (900, 945), (872, 800)]
FM = np.zeros((h, w), np.uint8); cv2.fillPoly(FM, [np.array([[x * WS, y * WS] for x, y in fist_poly], np.int32)], 1)
FIST = B.copy(); FIST[..., 3] *= FM
BASE_NF = B.copy(); BASE_NF[..., 3] *= (1 - FM)
# o que ficava atrás do braço: preenche com a cor vizinha do corpo
hole = (FM > 0) & (cv2.dilate((BASE_NF[..., 3] > 0).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0) & (B[..., 3] > 0) & (np.arange(w)[None, :] < 905 * WS)
fill = cv2.inpaint(BASE_NF[..., :3].clip(0, 255).astype(np.uint8), ((BASE_NF[..., 3] < 1) & hole).astype(np.uint8), 4, cv2.INPAINT_TELEA).astype(np.float32)
BASE_NF[hole, :3] = fill[hole] * .8; BASE_NF[hole, 3] = 255
GLOW_NF = GLOW * (1 - FM)
SHOULDER = P(935, 610)


def rigid(img, ang, dx, dy, piv):
    M = cv2.getRotationMatrix2D(piv, -ang, 1.); M[0, 2] += dx; M[1, 2] += dy
    return cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR)


def to_frame(img, ox=0, oy=0):
    """trabalho → quadro 256 com os pés embaixo no meio"""
    sm = cv2.resize(img, (round(w * FS), round(h * FS)), interpolation=cv2.INTER_AREA)
    F = np.zeros((FW, FW, 4), np.float32)
    x0 = int(FW / 2 - 640 * WS * FS + ox); y0 = int(FW - 4 - sm.shape[0] + oy)
    xa, ya = max(0, x0), max(0, y0); xb, yb = min(FW, x0 + sm.shape[1]), min(FW, y0 + sm.shape[0])
    F[ya:yb, xa:xb] = sm[ya - y0:yb - y0, xa - x0:xb - x0]
    a_ = F[..., 3]; F[..., 3] = np.where(a_ > 100, 255, 0)
    return F


frames = [np.zeros((FW, FW, 4), np.float32) for _ in range(48)]
UP = ["armL", "armR", "head", "top"]

# andar 0–7
for i in range(8):
    t = i / 8; f = 2 * math.pi * t
    lL = max(0, math.sin(f)); lR = max(0, -math.sin(f))
    mv = {"legL": (6 * math.cos(f), -9 * lL, 0), "legR": (-6 * math.cos(f), -9 * lR, 0),
          "armL": (0, 0, 4 * math.sin(f)), "armR": (0, 0, -4 * math.sin(f)), "head": (1.5 * math.sin(f), 0, 0), "top": (0, 0, 0)}
    bob = -2.5 * abs(math.sin(f))
    for k in UP: d = mv[k]; mv[k] = (d[0], d[1] + bob, d[2])
    im = warp(B, mv); g = warp(GLOW, mv)
    im = shade(im, g, .25 + .15 * math.sin(f * 2))
    frames[i] = to_frame(over(im, smoke_layer(t)))

# parado 8–15 (respira)
for i in range(8):
    t = i / 8; f = 2 * math.pi * t; br = math.sin(f)
    mv = {"armL": (0, 1.5 * br, 1.2 * br), "armR": (0, 1.5 * br, -1.2 * br), "head": (0, 1.2 * br, 0), "top": (0, 1.4 * br, 0)}
    im = warp(B, mv, glob=(0, 0, 0, FOOT), sy=1 + .006 * br); g = warp(GLOW, mv, glob=(0, 0, 0, FOOT), sy=1 + .006 * br)
    im = shade(im, g, .2 + .25 * (.5 + .5 * math.sin(f)))
    frames[8 + i] = to_frame(over(im, smoke_layer(t)))

# ataque 16–23: ergue o punho (16–19) e esmaga o chão à frente (20–23)
ATK = [(-25, 0, -2, 0), (-70, 0, -4, .1), (-115, 0, -6, .25), (-135, 0, -7, .4),
       (-20, 6, 6, .9), (35, 10, 14, 1.), (38, 10, 14, .7), (15, 5, 6, .35)]
for i, (ang, lean, dy, glw) in enumerate(ATK):
    t = i / 8
    body_mv = {"head": (lean * .5, dy * .3, 0), "top": (lean * .4, dy * .2, 0), "armL": (lean * .3, 0, -3 if i < 4 else 4),
               "legL": (0, 0, 0), "legR": (0, 0, 0)}
    base = warp(BASE_NF, body_mv, glob=(lean, 0, lean * .4, FOOT)); g = warp(GLOW_NF, body_mv, glob=(lean, 0, lean * .4, FOOT))
    base = shade(base, g, .25 + .4 * glw)
    fist = rigid(FIST, ang, lean * 1.3, dy, SHOULDER)
    im = over(base, fist)
    lay = smoke_layer(t, 1., burst=.3 if i == 3 else 0)
    im = over(im, lay)
    if i in (4, 5): im = over(im, steam(*P(560, 150), (i - 3) / 3, n=6, rise=40))
    if i >= 5:
        tt = (i - 5) / 3 + .15
        im = over(im, dust(1060 * WS, h - 6, tt, 90)); im = over(im, sparks(1040 * WS, h - 10, tt))
    frames[16 + i] = to_frame(im)

# dano 24–27: recua, pisca
for i, (lean, fl) in enumerate([(-8, .7), (-12, .25), (-7, 0), (-2, 0)]):
    mv = {"head": (-3, 1, -3), "armL": (-2, 0, 4), "armR": (-2, 0, 5), "top": (-2, 0, 0)}
    im = warp(B, mv, glob=(lean * .3, 0, lean * .35, FOOT)); g = warp(GLOW, mv, glob=(lean * .3, 0, lean * .35, FOOT))
    im = shade(im, g, .15, flash=fl)
    if i < 2: im = over(im, sparks(760 * WS, 600 * WS, .3 + i * .35, 10))
    frames[24 + i] = to_frame(over(im, smoke_layer(i / 4)))
for i in range(28, 32): frames[i] = frames[24 + (i - 28) % 4].copy()

# morte 32–39: a fornalha apaga, ele ajoelha e desmonta em pedaços
rs = np.random.RandomState(9)
pts = np.argwhere(B[..., 3] > 0); sel = pts[rs.choice(len(pts), 14, replace=False)]
vor = np.zeros((h, w), np.int32)
D = np.full((h, w), 1e9, np.float32); Y_, X_ = np.mgrid[0:h, 0:w]
for k, (py_, px_) in enumerate(sel):
    d = (Y_ - py_) ** 2 + (X_ - px_) ** 2; m = d < D; D[m] = d[m]; vor[m] = k
for i in range(8):
    t = i / 7
    if i < 3:
        mv = {"head": (0, 3 * i, 4 * i), "armL": (0, 3 * i, 6 * i), "armR": (0, 3 * i, -6 * i), "top": (0, 2 * i, -3 * i)}
        im = warp(B, mv, glob=(0, 4 * i, 3 * i, FOOT), sy=1 - .04 * i); g = warp(GLOW, mv, glob=(0, 4 * i, 3 * i, FOOT), sy=1 - .04 * i)
        im = shade(im, g, -.35 * i)
        im = over(im, smoke_layer(i / 8, 1 - .3 * i))
        if i == 2: im = over(im, steam(*P(620, 250), .5, n=8, rise=40))
    else:
        u = (i - 2) / 5
        base = warp(B, {}, glob=(0, 8, 6, FOOT), sy=.88); base = shade(base, warp(GLOW, {}, glob=(0, 8, 6, FOOT), sy=.88), -1)
        im = np.zeros_like(base)
        for k in range(len(sel)):
            pc = base.copy(); pc[..., 3] *= (vor == k)
            cy, cx = sel[k]; fall = (h - 12 - cy) * min(1, u * 1.3)
            ang = (rs.uniform(-1, 1) * 70) * u; dx = (cx - w / 2) * .35 * u + rs.uniform(-6, 6) * u
            dyk = fall * (1 - (1 - min(1, u * 1.3)) ** 2) if cy < h - 30 else 0
            im = over(im, rigid(pc, ang, dx, dyk * .92, (float(cx), float(cy))))
        im = over(im, dust(w / 2, h - 6, min(1, u * 1.2), 140)) if i < 6 else im
        im = over(im, steam(w * .5, h - 40, min(.95, u), n=9, spread=70, rise=60, col=(170, 168, 176)))
    frames[32 + i] = to_frame(im)

# fase 40–47: a fornalha ruge, vapor por todos os canos, pisa forte (42–47 em loop no especial)
for i in range(8):
    t = i / 8; f = 2 * math.pi * t; k = min(1, i / 2)
    lift = max(0, math.sin(f * 2)) if i >= 2 else 0
    mv = {"armL": (0, -2 * k, -6 * k), "armR": (0, -2 * k, 6 * k), "head": (0, -2 * k, 0), "top": (0, -2 * k, 0),
          "legL": (0, -8 * lift if i % 4 < 2 else 0, 0), "legR": (0, -8 * lift if i % 4 >= 2 else 0, 0)}
    im = warp(B, mv, glob=(0, 0, 0, FOOT), sx=1 + .02 * k, sy=1 + .02 * k); g = warp(GLOW, mv, glob=(0, 0, 0, FOOT), sx=1 + .02 * k, sy=1 + .02 * k)
    im = shade(im, g, .5 + .5 * k + .25 * math.sin(f * 2))
    im = over(im, smoke_layer(t, 1.2, burst=(t * 2) % 1 * .8))
    im = over(im, steam(*P(415, 250), (t * 2) % 1, n=5, spread=30, rise=45))
    im = over(im, steam(*P(820, 220), ((t * 2) + .5) % 1, n=5, spread=30, rise=45))
    if i in (3, 7): im = over(im, dust(w / 2, h - 6, .4, 110))
    frames[40 + i] = to_frame(im)

sheet = np.zeros((6 * FW, 8 * FW, 4), np.uint8)
for i, F in enumerate(frames):
    r, c = divmod(i, 8); sheet[r * FW:(r + 1) * FW, c * FW:(c + 1) * FW] = F.clip(0, 255).astype(np.uint8)
Image.fromarray(sheet).save(OUT)
prev = Image.new("RGBA", (8 * FW, 6 * FW), (40, 40, 60, 255)); prev.alpha_composite(Image.fromarray(sheet))
prev.resize((8 * 128, 6 * 128), Image.NEAREST).save("/tmp/sp/t/golem_sheet.png")
print("ok", OUT)
