#!/usr/bin/env python3
"""Fazenda do Ziel (p216.398) — área nova à esquerda da Morada do Descanso. Monta o mapa e as peças a partir do pacote "Farm tileset" do Winlu
(FARM_PACK=<pasta "Farm tilesheet">; fica FORA do repositório: a licença permite usar e editar no jogo, mas não redistribuir o pacote),
das peças de scripts/art-src/fazenda (gerar_fazenda_pecas.py), do chão e das árvores da floresta do jogo. Cercas, viveiro e celeiro são montados aqui.
Saída: assets/pixel-art/fazenda/{chao-*-*.png, pecas.png, pecas.json, moinho.png, abelhas.png, bichos.png, vaca.png, porco.png} e
scripts/source/fazenda.json (→ fazenda.js a partir de fazenda.tpl.js).   Uso: FARM_PACK=... python3 scripts/build_fazenda.py"""
import json, os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PA = os.path.join(ROOT, "assets/pixel-art"); FO = os.path.join(PA, "forest-open")
OUT = os.path.join(PA, "fazenda"); os.makedirs(OUT, exist_ok=True); SRC = os.path.join(ROOT, "scripts/art-src/fazenda"); PK = os.environ["FARM_PACK"]; T = 32
R = np.random.RandomState(1218); op = lambda p: Image.open(p).convert("RGBA"); fr = lambda n: op(os.path.join(FO, n + ".png"))
C0, RX, RY, RW, RH = 144, 154, 2, 60, 42; COLS = RX + RW + 10; ROWS = 53
W, H = (COLS - C0) * T, ROWS * T; ox, oy = (RX - C0) * T, RY * T
YY, XX = np.mgrid[0:H, 0:W]; LX, LY = XX - ox, YY - oy
def noise(h, w, s, seed):
    n = nd.gaussian_filter(np.random.RandomState(seed).randn(h, w), s, mode="wrap"); return n / n.std()
def seg(pts, wd, X=LX, Y=LY):
    d = np.full(X.shape, 1e9)
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        t = np.clip(((X - ax) * (bx - ax) + (Y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2 + 1e-9), 0, 1); d = np.minimum(d, np.hypot(X - ax - t * (bx - ax), Y - ay - t * (by - ay)))
    return wd - d
def ell(cx, cy, rx, ry): return (1 - np.sqrt(((LX - cx) / rx) ** 2 + ((LY - cy) / ry) ** 2)) * min(rx, ry)
def box(x0, y0, x1, y1, r=14): return r - np.hypot(np.maximum(np.maximum(x0 + r - LX, LX - x1 + r), 0), np.maximum(np.maximum(y0 + r - LY, LY - y1 + r), 0))
def tile(t, h=H, w=W): return np.tile(t, (h // t.shape[0] + 1, w // t.shape[1] + 1) + (1,) * (t.ndim - 2))[:h, :w]
def grade(im, s=.96, k=(.97, .98, .95)):                                 # mesma luz da floresta: um pouco menos saturado
    a = np.array(im.convert("RGBA")); c = a[..., :3].astype(float); l = c.mean(-1, keepdims=True); a[..., :3] = np.clip((l + (c - l) * s) * np.array(k), 0, 255); return Image.fromarray(a)
def noshadow(im, thr=200): a = np.array(im); a[a[..., 3] < thr] = 0; return Image.fromarray(a)
def trim(im): return im.crop(im.getbbox())

# ═════════ peças do pacote ═════════
TS = op(os.path.join(PK, "tilesets/Fantasy_farm.png")); ch = lambda n: op(os.path.join(PK, "characters", n)); c = lambda x0, y0, x1, y1: grade(TS.crop((x0, y0, x1, y1)))
TRIGO, RESTO = c(0, 0, 48, 96), c(48, 36, 96, 96); ABOB, REPO, CENO, NABO = c(0, 96, 48, 144), c(0, 144, 48, 192), c(0, 192, 48, 240), c(48, 192, 96, 240)
UVA, TOMA, MILHO, GIRA = c(48, 116, 96, 192), c(0, 258, 48, 336), c(48, 288, 96, 384), c(0, 336, 48, 422)
P = {}                                                                 # nome → imagem (âncora: meio, pé)
P["monte"] = trim(noshadow(c(126, 0, 306, 96), 60)); P["monte2"] = trim(c(96, 118, 192, 162)); P["feno"] = trim(c(98, 200, 144, 232)); P["feno2"] = trim(c(144, 208, 192, 240))
g = c(288, 112, 384, 300); P["galinheiro"] = trim(noshadow(g))
P["ovos"] = trim(c(200, 294, 236, 322)); P["ovos2"] = trim(c(250, 306, 278, 324)); P["ovo"] = trim(c(114, 308, 128, 322))
for n, x in (("cocho-v", 96), ("cocho-f", 192), ("cocho-a", 288)): P[n] = trim(noshadow(c(x, 460, x + 96, 506)))
def pz(n, i): return trim(noshadow(op(os.path.join(SRC, f"{n}-{i}.png")), 128))
for n, i in (("canil", 1), ("toca", 0), ("casagato", 1), ("ratos", 1), ("poleiro", 0), ("banho", 2), ("espantalho", 4), ("carroca", 1), ("barris", 2)): P[n] = pz(n, i)
for n, m, i in (("maca", "macieira", 0), ("maca2", "macieira", 2), ("rocha", "rocha", 13), ("rocha2", "rocha", 5), ("rocha3", "rocha", 7), ("tronco", "tronco", 7), ("tronco2", "tronco", 5), ("machado", "machado", 5), ("toco", "machado", 0), ("arb", "arbusto", 4)): P[n] = pz(m, i)
for n, i in (("arvore", 3), ("arvore2", 1)):                           # a macieira sem maçãs vira árvore de sombra
    a = np.array(pz("macieira", i)).astype(int); m = nd.binary_dilation((a[..., 0] > a[..., 1] + 40) & (np.mgrid[0:a.shape[0], 0:a.shape[1]][0] < a.shape[0] * .66), iterations=1) & (a[..., 3] > 0); q = np.roll(a, (5, 7), (0, 1)); q2 = np.roll(a, (-6, 5), (0, 1))
    u = m & (q[..., 1] > q[..., 0] + 10); a[u] = q[u]; m &= ~u; u = m & (q2[..., 1] > q2[..., 0] + 10); a[u] = q2[u]; m &= ~u; a[m, :3] = [38, 98, 92]; P[n] = Image.fromarray(a.astype("uint8"))
def ampl(im, k): return im.resize((round(im.width * k), round(im.height * k)), Image.NEAREST)
P["muro"] = trim(noshadow(c(672, 529, 768, 576), 60))
# ── madeira das cercas, na paleta do cocho do pacote ──
OUTL, DK, MD, LT, HI = [np.array(q, float) for q in ((41, 32, 36), (62, 48, 48), (84, 66, 58), (110, 87, 71), (143, 117, 92))]
wn = noise(768, 1024, .7, 3) * 5 + np.repeat(noise(768, 1, 1, 4), 1024, 1) * 3
def cv(w, h): return np.zeros((h, w, 4), float)
def fil(a, x, y, w, h, col, seed=0):
    x0, y0 = max(0, int(x)), max(0, int(y)); x1, y1 = min(a.shape[1], int(x + w)), min(a.shape[0], int(y + h))
    if x1 > x0 and y1 > y0: a[y0:y1, x0:x1, :3] = np.clip(np.array(col) + wn[(seed * 37) % 100:(seed * 37) % 100 + y1 - y0, (seed * 91) % 300:(seed * 91) % 300 + x1 - x0, None], 0, 255); a[y0:y1, x0:x1, 3] = 255
def post(a, x, y, h, w=11, s=0):                                       # mourão: topo claro serrado, luz à esquerda
    fil(a, x, y - h, w, h, OUTL, s); a[int(y - h), int(x), 3] = a[int(y - h), int(x + w - 1), 3] = 0
    fil(a, x + 1, y - h + 5, w - 2, h - 6, MD, s); fil(a, x + 1, y - h + 5, 2, h - 6, LT, s + 1); fil(a, x + w - 4, y - h + 5, 3, h - 6, DK, s + 2); fil(a, x + 1, y - h + 1, w - 2, 4, HI, s + 3); fil(a, x + 3, y - h + 2, w - 6, 1, LT, s); 
    fil(a, x + 4, y - h + 9 + s % 7, 1, 7, DK, s)
def rail(a, x0, x1, y, s=0, th=8): fil(a, x0, y, x1 - x0, th, OUTL, s); fil(a, x0, y + 1, x1 - x0, 2, LT, s + 1); fil(a, x0, y + 3, x1 - x0, th - 5, MD, s + 2); fil(a, x0, y + th - 2, x1 - x0, 1, DK, s + 3)
def cerca(w, s=0, h=40):                                              # trecho horizontal, com escora em V a cada dois vãos (como nas imagens de referência)
    a = cv(w, h + 2); n = max(1, round(w / 48)); st = (w - 11) / n; px = [round(i * st) for i in range(n + 1)]
    for i in range(n):
        x0, x1 = px[i] + 9, px[i + 1] + 2
        if (i + s) % 2 == 0:
            for t in np.linspace(0, 1, 60): xx, yy = x0 + (x1 - x0) * t, h - 6 - 15 * t if (i // 2) % 2 == 0 else h - 21 + 15 * t; fil(a, xx, yy, 2, 6, OUTL); 
            for t in np.linspace(0, 1, 60): xx, yy = x0 + (x1 - x0) * t, h - 6 - 15 * t if (i // 2) % 2 == 0 else h - 21 + 15 * t; fil(a, xx, yy + 1, 2, 2, LT, i); fil(a, xx, yy + 3, 2, 2, DK, i)
    rail(a, 4, w - 4, 11, s); rail(a, 4, w - 4, 25, s + 2, 7)
    for i, x in enumerate(px): post(a, x, h, h, s=s * 3 + i)
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
def cercav(h, s=0):                                                    # trecho vertical (visto de cima: trave estreita e mourões), assado no chão
    a = cv(13, h + 40); fil(a, 3, 12, 7, h + 14, OUTL, s); fil(a, 4, 12, 5, h + 13, MD, s); fil(a, 4, 12, 1, h + 13, LT, s); fil(a, 8, 12, 1, h + 13, DK, s)
    n = max(1, round(h / 48))
    for i in range(n + 1): post(a, 1, 40 + i * h / n, 38, 11, s + i)
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
def prancha(w, h, s=0, base=MD, step=9):                              # parede de tábuas verticais
    a = cv(w, h)
    for i, x in enumerate(range(0, w, step)): fil(a, x, 0, step, h, base * (1 + .05 * ((i * 7) % 3 - 1)), s + i); fil(a, x, 0, 1, h, OUTL, s); fil(a, x + 1, 0, 1, h, LT * .92, s)
    return a
# ── celeiro: telhado de palha do pacote + toras do moinho + portão, com gablete de toras e um puxado lateral de tábuas ──
def limpa(n):                                                          # moda dos 12 quadros: tira as pás da frente da construção
    a = np.array(ch(n)); s = np.stack([a[r * 432:r * 432 + 432, q * 432:q * 432 + 432] for r in range(4) for q in range(3)]); k = (s.astype(np.uint32) * np.array([1, 256, 65536, 1 << 24], np.uint32)).sum(-1); k.sort(0)
    best, bc = k[0].copy(), np.zeros(k[0].shape, int)
    for i in range(12): q = (k == k[i]).sum(0); m = q > bc; best[m] = k[i][m]; bc[m] = q[m]
    return Image.fromarray(np.stack([(best >> (8 * i)) & 255 for i in range(4)], -1).astype("uint8"))
LOG = limpa("!$Windmill.png")
def toras(w, h):                                                       # parede de toras com cantos encaixados
    q = LOG.crop((144, 348, 288, 388)); L, Rr = q.crop((0, 0, 24, 40)), q.crop((120, 0, 144, 40)); M = q.crop((24, 0, 120, 40)); M2 = LOG.crop((24 + 144, 268, 144 + 120, 308)); o = Image.new("RGBA", (w, h))
    m = np.array(LOG.crop((168, 345, 264, 390))); per = 15; row = m[:per * 3]
    strip = np.concatenate([row, row[:, ::-1]], 1); full = np.tile(strip, (h // row.shape[0] + 1, w // strip.shape[1] + 1, 1))[:h, :w]; o.paste(Image.fromarray(full))
    e = np.array(LOG.crop((144, 345, 168, 390))); e2 = np.array(LOG.crop((264, 345, 288, 390)))
    o.paste(Image.fromarray(np.tile(e, (h // 45 + 1, 1, 1))[:h]), (0, 0)); o.paste(Image.fromarray(np.tile(e2, (h // 45 + 1, 1, 1))[:h]), (w - 24, 0)); return o
def predio(rx0, ry0, rx1, ry1, wh, doorn, vig, win=True, casa=False):              # telhado (recorte do pacote) sobre parede de toras
    roof = TS.crop((rx0, ry0, rx1, ry1)); ra = np.array(roof); w, h = roof.size; sol = ra[..., 3] > 200; ra2 = ra.copy(); ra2[~sol] = 0
    bw = w - 42; x0 = 21; top = int(np.nonzero(sol[:, w // 2])[0].max()); o = Image.new("RGBA", (w, h + wh)); wall = toras(bw, h + wh - top)
    wa = np.array(wall); yy, xx = np.mgrid[0:wa.shape[0], 0:bw]; low = np.array([np.nonzero(sol[:, x])[0].max() if sol[:, x].any() else h for x in range(w)]); wa[yy + top < low[x0:x0 + bw][None, :] - 6] = 0
    sh = (yy + top < low[x0:x0 + bw][None, :] + 16); wa[..., :3][sh] = wa[..., :3][sh] * .6                              # sombra do beiral
    o.alpha_composite(Image.fromarray(wa), (x0, top))
    if casa: return grade(fachada(o, ra2, w, h + wh))
    cx, by = w // 2, h + wh; d = ch("!$Gate_Farm.png").crop((0, 0, 144, 144)); d = trim(d); o.alpha_composite(d, (cx - d.width // 2, by - d.height))
    if win: a = cv(34, 30); fil(a, 0, 0, 34, 30, OUTL); fil(a, 2, 2, 30, 26, LT); fil(a, 5, 5, 24, 20, (24, 18, 30)); fil(a, 16, 5, 2, 20, MD); o.alpha_composite(Image.fromarray(np.clip(a, 0, 255).astype("uint8")), (cx - 17, by - d.height - 44))
    f = P["feno"]; win and o.alpha_composite(f.crop((6, 4, 34, 18)), (cx - 14, by - d.height - 30))
    o.alpha_composite(Image.fromarray(ra2), (0, 0)); return grade(o)
def fachada(o, ra2, w, by):                                           # casa do Ziel: porta com degrau, duas janelas acesas com venezianas e floreiras, óculo no frontão e chaminé de pedra
    cx = w // 2; I = lambda a: Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
    a = cv(46, 66); fil(a, 0, 0, 46, 66, OUTL); fil(a, 1, 1, 44, 65, LT); fil(a, 1, 1, 44, 2, HI); fil(a, 5, 6, 36, 60, OUTL); a[7:, 6:40] = prancha(34, 59, 4, np.array((112, 74, 48.)), 8)
    fil(a, 6, 16, 34, 4, (70, 72, 78)); fil(a, 6, 48, 34, 4, (70, 72, 78)); fil(a, 6, 16, 34, 1, (112, 114, 120)); fil(a, 6, 48, 34, 1, (112, 114, 120)); fil(a, 33, 34, 4, 5, (196, 164, 90)); fil(a, 34, 35, 2, 2, (240, 214, 140))
    o.alpha_composite(I(a), (cx - 23, by - 66)); a = cv(60, 7); fil(a, 0, 0, 60, 7, OUTL); fil(a, 1, 1, 58, 3, (150, 148, 142)); fil(a, 1, 4, 58, 2, (112, 112, 112)); o.alpha_composite(I(a), (cx - 30, by - 6))
    for sx in (cx - 66, cx + 66):
        a = cv(58, 56); fil(a, 11, 0, 36, 36, OUTL); fil(a, 12, 1, 34, 34, LT); fil(a, 15, 4, 28, 28, (70, 44, 30)); fil(a, 16, 5, 26, 26, (244, 196, 104)); fil(a, 16, 5, 26, 9, (252, 222, 146)); fil(a, 16, 24, 26, 7, (222, 160, 78)); fil(a, 28, 4, 2, 28, MD); fil(a, 15, 17, 28, 2, MD)
        for x in (0, 48): fil(a, x, 1, 10, 34, OUTL); fil(a, x + 1, 2, 8, 32, (70, 104, 96)); [fil(a, x + 1, y, 8, 1, (50, 78, 74)) for y in range(4, 34, 4)]; fil(a, x + 1, 2, 1, 32, (98, 136, 124))
        fil(a, 7, 38, 44, 12, OUTL); fil(a, 8, 39, 42, 10, MD * 1.1); fil(a, 8, 39, 42, 2, HI)
        q = np.random.RandomState(int(sx)); [fil(a, x, 34 + q.randint(3), 4, 5, ((58, 116, 76), (76, 138, 86))[q.randint(2)]) for x in range(8, 48, 3)]
        for x in range(9, 48, 5): c_ = ((214, 70, 74), (240, 200, 96), (226, 128, 160))[q.randint(3)]; y = 32 + q.randint(5); fil(a, x, y, 4, 4, c_); fil(a, x + 1, y + 1, 1, 1, (255, 240, 190))
        o.alpha_composite(I(a), (sx - 29, by - 66))
    a = cv(26, 26); yy, xx = np.mgrid[0:26, 0:26]; d = np.hypot(xx - 12.5, yy - 12.5); a[d < 13] = [*OUTL, 255]; a[d < 12] = [*LT, 255]; a[d < 9] = [*OUTL, 255]; a[d < 8] = [246, 204, 116, 255]; a[12:14, 5:21] = [*MD, 255]; a[5:21, 12:14] = [*MD, 255]; o.alpha_composite(I(a), (cx - 13, by - 116))
    o.alpha_composite(Image.fromarray(ra2), (0, 0))
    a = cv(30, 62); fil(a, 0, 0, 30, 62, (38, 38, 44)); q = np.random.RandomState(8)                                      # chaminé saindo da água direita do telhado
    for j, y in enumerate(range(8, 62, 8)):
        x = 1 - (j % 2) * 5
        while x < 29: w_ = q.randint(8, 12); b_ = np.array((118, 126, 126.)) * (.86 + q.rand() * .24) * (1 if x < 16 else .8); x0_, x1_ = max(1, x), min(29, x + w_ - 1); x1_ > x0_ and (fil(a, x0_, y, x1_ - x0_, 7, b_, j), fil(a, x0_, y, x1_ - x0_, 1, b_ * 1.2, j)); x += w_
    fil(a, 0, 0, 30, 8, (38, 38, 44)); fil(a, 1, 1, 28, 5, (146, 154, 152)); fil(a, 7, 2, 16, 3, (24, 22, 28))
    for x in range(30): y = 50 + x // 3 - 4; a[min(61, y + 8):, x] = 0
    o.alpha_composite(I(a), (cx + 46, 44)); return o
P["celeiro"] = trim(predio(402, 238, 654, 460, 62, 0, 0)); P["casa"] = trim(predio(402, 0, 654, 224, 58, 0, 0, False, True))
# ── viveiro: estufa de ferro e vidro, com base de tábuas (ambiente controlado para as aves) ──
VW, VD, VH = 372, 132, 104
FE, FL, FD = np.array((46, 66, 66.)), np.array((92, 124, 118.)), np.array((28, 38, 42.))
def ferro(a, x, y, w, h): fil(a, x, y, w, h, FD); (fil(a, x + 1, y, w - 2, h, FE), fil(a, x + 1, y, 1, h, FL)) if h > w else (fil(a, x, y + 1, w, h - 2, FE), fil(a, x, y + 1, w, 1, FL))
def viveiro():
    h = VD + VH + 26; a = cv(VW, h); top = 26; yy, xx = np.mgrid[0:h, 0:VW]
    rf = (yy >= top) & (yy < top + VD); a[rf] = [176, 216, 214, 26]                                                        # teto de vidro (visto de cima)
    fc = yy >= top + VD; a[fc] = [186, 222, 220, 18]
    br = (((xx + (yy - top) * .9) % 93) < 13) & rf | (((xx + (yy - top) * .9) % 93 > 18) & ((xx + (yy - top) * .9) % 93 < 22)) & rf; a[br] = [226, 246, 244, 50]
    br = ((xx + yy * .55) % 124 < 11) & fc; a[br] = [226, 246, 244, 34]
    mesh = fc & (((xx + yy) % 9 == 0) | ((xx - yy) % 9 == 0)); a[mesh] = [74, 98, 96, 92]                                   # tela na frente
    n = 6
    for i in range(n + 1): x = round(i * (VW - 6) / n); ferro(a, x + 1, top, 4, VD); ferro(a, x, top + VD, 6, VH)
    for j in (0, .5, 1): ferro(a, 0, top + round(j * (VD - 5)), VW, 5)
    for i in range(n):                                                                                                      # arcos na frente
        x0 = i * (VW - 6) / n + 3; w = (VW - 6) / n
        for t in np.linspace(0, np.pi, 90): ferro(a, x0 + w / 2 - np.cos(t) * (w / 2 - 2) - 1, top + VD + 30 - np.sin(t) * 24, 3, 3)
    ferro(a, 0, top + VD + 34, VW, 4); ferro(a, 0, top + VD - 3, VW, 7)
    for x in range(0, VW, 24): fil(a, x, h - 20, 24, 20, MD, x); fil(a, x, h - 20, 1, 20, OUTL); fil(a, x + 1, h - 20, 23, 2, HI, x); fil(a, x + 1, h - 3, 23, 2, DK, x)
    fil(a, 0, h - 21, VW, 1, OUTL); fil(a, 0, h - 1, VW, 1, OUTL)
    for i in range(n + 1):                                                                                                  # pináculos
        x = round(i * (VW - 6) / n) + 3; fil(a, x - 1, top + VD - 13, 3, 11, FD); fil(a, x, top + VD - 13, 1, 10, FL); fil(a, x - 3, top + VD - 17, 7, 5, FD); fil(a, x - 2, top + VD - 16, 4, 3, (172, 146, 84))
    dx = VW // 2 - 24; fil(a, dx, top + VD + 36, 48, VH - 36, FD); a[top + VD + 40:h - 4, dx + 4:dx + 44] = [150, 190, 190, 66]; ferro(a, dx + 22, top + VD + 40, 4, VH - 44)   # porta dupla
    for x in (dx + 18, dx + 28): fil(a, x, h - 38, 3, 5, (188, 160, 92))
    for x in (0, 1): fil(a, dx + 3 + x * 24, h - 26, 19, 22, MD, 5 + x); fil(a, dx + 3 + x * 24, h - 26, 19, 2, HI)
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
P["viveiro"] = viveiro()
# ── placa de cercado e portal de entrada ──
def tabua(a, x, y, w, h, s): fil(a, x, y, w, h, OUTL, s); fil(a, x + 1, y + 1, w - 2, h - 2, MD * 1.06, s + 1); fil(a, x + 1, y + 1, w - 2, 2, HI, s + 2); fil(a, x + 1, y + h // 2, w - 2, 1, DK, s); fil(a, x + 1, y + h - 3, w - 2, 2, DK, s + 3)
a = cv(46, 46); post(a, 18, 46, 40, 10, 4); tabua(a, 0, 4, 46, 27, 2); fil(a, 5, 7, 36, 21, (120, 92, 62)); fil(a, 6, 8, 34, 19, (222, 198, 152), 3); fil(a, 6, 25, 34, 2, (190, 162, 118)); fil(a, 38, 8, 2, 19, (200, 174, 128)); [fil(a, x, y, 2, 2, (150, 150, 150)) for x, y in ((2, 7), (42, 7), (2, 26), (42, 26))]; P["placa"] = Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
def portal():
    w, h = 40, 236                                                      # estrada leste-oeste: o portal fica de lado; dois mourões altos, viga em cima
    return None
def torre(h, s): a = cv(26, h); fil(a, 3, 6, 20, h - 6, OUTL, s); fil(a, 4, 7, 18, h - 8, MD, s); fil(a, 4, 7, 5, h - 8, LT, s); fil(a, 17, 7, 5, h - 8, DK, s); fil(a, 1, 0, 24, 9, OUTL, s); fil(a, 2, 1, 22, 5, HI, s); [fil(a, 3, y, 20, 5, (150, 128, 92), y) or fil(a, 3, y + 4, 20, 1, OUTL) for y in (h - 40,)]; return a
def letreiro():
    w, h = 214, 118; a = cv(w, h); t = torre(h, 5)
    for x in (0, w - 26): m = t[..., 3] > 0; a[:, x:x + 26][m] = t[m]
    rail(a, 0, w, 16, 4, 13); fil(a, 0, 15, w, 1, OUTL); fil(a, 0, 28, w, 1, OUTL)
    for x in (50, w - 54): fil(a, x, 28, 3, 12, (120, 122, 126)); fil(a, x, 28, 1, 12, (170, 172, 176))
    tabua(a, 34, 38, w - 68, 36, 6); fil(a, 35, 50, w - 70, 1, OUTL); fil(a, 35, 62, w - 70, 1, OUTL); return Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
P["letreiro"] = letreiro()

# ═════════ planta da fazenda (px da sala) ═════════
ROAD = 704; PENS = {"vaca": (96, 800, 560, 1004), "porco": (96, 1084, 560, 1262), "cao": (640, 800, 932, 1004), "lobo": (640, 1084, 932, 1262), "gato": (1028, 800, 1320, 1004), "rato": (1028, 1084, 1320, 1262), "galinha": (1416, 800, 1844, 1262)}
VIV = (1196, 640)                                                        # canto esquerdo e base do viveiro
PLACE = [("casa", 664, 514), ("celeiro", 974, 520), ("monte", 1094, 604), ("feno", 1004, 622), ("carroca", 826, 640), ("barris", 868, 552), ("espantalho", 1464, 330), ("feno2", 884, 640),
  ("canil", 706, 902), ("canil", 850, 896), ("toca", 730, 1192), ("casagato", 1086, 912), ("casagato", 1262, 896), ("ratos", 1110, 1168), ("ratos", 1246, 1182),
  ("cocho-f", 200, 854), ("cocho-a", 330, 854), ("cocho-v", 420, 1136), ("cocho-a", 180, 1136), ("galinheiro", 1500, 1000), ("feno", 1590, 900), ("feno2", 1770, 960), ("cocho-f", 1744, 870), ("monte2", 1470, 1200),
  ("poleiro", VIV[0] + 84, VIV[1] - 44), ("banho", VIV[0] + 322, VIV[1] - 38), ("poleiro", VIV[0] + 300, VIV[1] - 94), ("espantalho", 652, 372), ("barris", 470, 566), ("monte2", 420, 560),
  # pomar atrás do celeiro, árvores de sombra, pedras, troncos e moitas
  ("maca", 508, 150), ("maca2", 402, 104), ("maca", 1050, 196), ("maca2", 1042, 104), ("maca", 262, 96), ("arvore", 110, 230), ("arvore2", 74, 400), ("arvore", 170, 500), ("arvore2", 500, 960), ("arvore", 1790, 1226), ("arvore2", 60, 1230), ("arvore2", 600, 1290), ("arvore", 1370, 1294),
  ("machado", 1168, 672), ("toco", 468, 230), ("tronco", 220, 966), ("tronco2", 1470, 1100), ("rocha", 56, 690), ("rocha2", 500, 650), ("rocha3", 900, 976), ("rocha", 1290, 1240), ("rocha2", 62, 1056), ("rocha3", 1700, 1236), ("rocha", 890, 1160),
  ("arb", 610, 778), ("arb", 1006, 1066), ("arb", 1348, 784), ("arb", 1392, 1066), ("arb", 1180, 392), ("arb", 40, 900), ("arb", 1870, 540), ("arb", 336, 160), ("arb", 552, 560), ("arb", 1056, 268), ("arb", 1284, 984), ("arb", 40, 580)]
MOI = (330, 540); ARCO = (1722, 652)

# ───────── área andável ─────────
walk = np.zeros((ROWS, W // T), bool)
for r in range(RH):
    for q in range(RW):
        u, v = (q + .5 - RW / 2) / (RW / 2), (r + .5 - RH / 2) / (RH / 2); walk[RY + r, RX - C0 + q] = abs(u) ** 9 + abs(v) ** 9 < 1.0
rr = RY + ROAD // T; walk[rr - 1:rr + 2, RX - C0 + RW - 2:] = True                # estrada de saída (leste)
# ───────── chão ─────────
# grama própria: o verde da floresta em manchas de quatro tons, com lâminas soltas e tufos espalhados ao acaso (sem padrão repetido)
def tons(n, cores, cortes): o = np.zeros((H, W, 3)); o[:] = cores[0]; [o.__setitem__(n > t, c_) for t, c_ in zip(cortes, cores[1:])]; return o
n0 = noise(H, W, 34, 40) + noise(H, W, 9, 41) * .45 + noise(H, W, 2, 42) * .22
img = tons(n0, np.array([[104, 134, 86], [111, 140, 89], [118, 146, 93], [126, 152, 97]], float), (-1.0, -.1, .95))
def riscos(n, seed, cores, h0, h1, masc=None):                          # lâminas de grama de 2 a 5 px, em V ou inclinadas
    q = np.random.RandomState(seed); xs, ys = q.randint(3, W - 4, n), q.randint(8, H - 2, n)
    for x, y, k, t, hh in zip(xs, ys, q.randint(len(cores), size=n), q.randint(3, size=n), q.randint(h0, h1, n)):
        if masc is not None and not masc[y, x]: continue
        cc = cores[k]
        for j in range(hh): img[y - j, x + (0, j // 2, -(j // 2))[t]] = cc
        if t == 0 and hh > 2: img[y - 1, x + 1] = cc; img[y - 2, x + 2] = cc
dens = noise(H, W, 26, 43)
riscos(52000, 44, np.array([[90, 120, 76], [97, 127, 80], [84, 113, 73]], float), 2, 4); riscos(30000, 45, np.array([[136, 163, 103], [142, 166, 104], [130, 158, 100]], float), 2, 4)
riscos(26000, 46, np.array([[78, 108, 70], [88, 119, 75], [146, 170, 106]], float), 3, 6, dens > .55); riscos(5200, 47, np.array([[158, 164, 98], [150, 158, 94]], float), 2, 5, dens < -.3)
img *= (1 + noise(H, W, 70, 8) * .022)[..., None]
b21 = np.array(op(os.path.join(ROOT, "scripts/art-src/lago-coracao/orig/frb-2-0.png")).convert("RGB")); full = np.array(fr("frb-2-2").convert("RGB")).astype(float)
dirt = full[1240 - 1024:1384 - 1024, 1424 - 1024:1488 - 1024]; dirt = np.concatenate([dirt, dirt[:, ::-1]], 1); dirt = np.concatenate([dirt, dirt[::-1]], 0)
# terra batida própria, no mesmo espírito: quatro tons + pedrinhas com sombra
n1 = noise(H, W, 18, 50) * .8 + noise(H, W, 4, 51) * .6 + noise(H, W, 1.1, 52) * .55
DT = tons(n1, np.array([[134, 101, 69], [144, 110, 75], [153, 118, 81], [162, 127, 88]], float), (-1.1, -.1, 1.1)); q_ = np.random.RandomState(53)
for x, y, t in zip(q_.randint(2, W - 5, 9000), q_.randint(2, H - 5, 9000), q_.randint(5, size=9000)):
    if t < 3: DT[y, x:x + 2] = [118, 88, 62]
    else: w_ = 2 + t % 3; DT[y:y + 2, x:x + w_] = [168, 152, 130]; DT[y, x:x + w_ - 1] = [186, 172, 150]; DT[y + 2, x:x + w_] = [110, 82, 60]
e = noise(H, W, 5, 11) * 2.6 + noise(H, W, 1.3, 12) * 1.2; e2 = noise(H, W, 24, 13) * 9
def pinta(f, tex, rim=.86):
    m = f + e > 0; img[m] = tex[m]; rr_ = m & (nd.distance_transform_edt(m) < 2.2); img[rr_] *= rim; return m
nd_ = [seg([(2100, ROAD), (1700, ROAD + 4), (1300, ROAD - 4), (900, ROAD), (560, ROAD + 6), (150, ROAD)], 34), seg([(596, ROAD), (598, 1040), (592, 1230)], 24), seg([(980, ROAD), (978, 1040), (982, 1236)], 32), seg([(1368, ROAD), (1370, 1040), (1366, 1230)], 26),
       seg([(120, 1044), (600, 1042), (980, 1040), (1370, 1044)], 24), ell(890, 612, 250, 92) + e2, ell(330, 596, 170, 66) + e2, seg([(1464, 330), (1466, 380), (1590, 392), (1604, 460), (1602, ROAD)], 20), box(VIV[0] + 140, 636, VIV[0] + 232, 700), seg([(330, 560), (330, ROAD)], 26), seg([(664, 505), (664, ROAD)], 22), seg([(819, 640), (819, 520), (817, 400), (822, 268)], 17), seg([(610, 262), (1010, 266)], 13)]
est = pinta(np.maximum.reduce(nd_), DT)
x0, y0, x1, y1 = PENS["galinha"]; pinta(np.maximum(ell(1630, 1050, 190, 150) + e2, seg([(1630, ROAD), (1630, 1000)], 26)), DT)
x0, y0, x1, y1 = PENS["vaca"]; pinta(ell(260, 868, 170, 30) + e2 * .6, DT); pinta(ell(1174, 926, 90, 30) + e2 * .5, DT); pinta(ell(790, 940, 96, 34) + e2 * .5, DT); pinta(ell(1180, 1215, 90, 28) + e2 * .5, DT); pinta(ell(820, 1206, 80, 32) + e2 * .5, DT)
lama = DT * np.array([.66, .60, .56]); f = np.maximum(ell(300, 1196, 190, 52), ell(420, 1150, 110, 34)) + e2 * .8; m = pinta(f, lama, .8)      # lamaçal dos porcos
agua = (f - 24 + e > 0) & (noise(H, W, 12, 17) > .55); img[agua] = img[agua] * .5 + np.array([70, 78, 76]) * .5; bd = agua & ~nd.binary_erosion(agua, iterations=1); img[bd] = img[bd] * .72; sh = nd.binary_erosion(agua, iterations=3) & (noise(H, W, 3, 18) > 1.2); img[sh] = img[sh] + 26
chao_lobo = box(642, 1086, 930, 1260, 20)
# lajotas de pedra da floresta não: caminho de terra em toda a fazenda; terra arada nas lavouras
def arada(x0, y0, x1, y1):
    f = box(x0 - 8, y0 - 6, x1 + 8, y1 + 8, 12); t = DT * np.array([.74, .70, .66]); t = t * (1 - .13 * ((LY % 16) < 5))[..., None]; pinta(f, t, .82)
objs, solids, sombras = [], [], []                                     # objs: [peça, x, y(pé), extra]; solids: x,y,w,h
def bake(im, x, y):
    a = np.array(im.convert("RGBA")).astype(float); X, Y = int(ox + x), int(oy + y); h, w = a.shape[:2]; d = img[Y:Y + h, X:X + w]; k = a[..., 3:4] / 255; d[:] = d * (1 - k) + a[..., :3] * k
def lavoura(im, x, y, cols, rows, st=48, nome=None, dens=1.):
    h = im.height
    for r in range(rows):
        strip = Image.new("RGBA", (cols * 48, h))
        for q in range(cols):
            if R.rand() <= dens: strip.alpha_composite(im if R.rand() < .5 or nome is None else im.transpose(Image.FLIP_LEFT_RIGHT), (q * 48, 0))
        if nome and r == 0: k = f"{nome}-{cols}"; P[k] = strip; objs.append([k, x + cols * 24, y + 48]); 
        else: bake(strip, x, y + r * st + 48 - h)
    solids.append([x, y, cols * 48, (rows - 1) * st + 44])
# trigo, com corredor de palha no meio
arada(1104, 100, 1440, 330); arada(1488, 100, 1824, 330)
for x in range(1440, 1488, 48):
    for y in range(96, 336, 48): bake(RESTO.crop((0, 12, 48, 60)), x, y)
P["muro2"] = Image.new("RGBA", (P["muro"].width * 2 - 2, P["muro"].height)); P["muro2"].paste(P["muro"]); P["muro2"].paste(P["muro"], (P["muro"].width - 2, 0)); [(objs.append(["muro2", x, 90]), solids.append([x - 94, 78, 188, 13])) for x in (698, 888)]
lavoura(TRIGO, 1104, 96, 7, 5); lavoura(TRIGO, 1488, 96, 7, 5)
arada(1648, 424, 1840, 560); lavoura(MILHO, 1648, 424, 4, 3, nome="milho")
arada(84, 566, 230, 650); lavoura(GIRA, 88, 584, 3, 1, nome="girassol")
for i, (im, x, y, cc, rw) in enumerate([(UVA, 604, 96, 8, 1), (TOMA, 604, 148, 4, 1), (ABOB, 796, 148, 4, 1), (REPO, 604, 200, 4, 1), (CENO, 796, 200, 4, 1)]): lavoura(im, x, y, cc, rw, nome="uva" if im is UVA else None)
PLACE = [q for q in PLACE if not (q[0] == "espantalho" and q[1] == 652)]
# ───────── cercas ─────────
def hf(x0, x1, y, s=0, gap=None):
    for a_, b_ in ([(x0, x1)] if gap is None else [(x0, gap[0]), (gap[1], x1)]):
        k = f"cerca-{b_ - a_}-{s % 2}"; P.setdefault(k, cerca(b_ - a_, s % 2)); objs.append([k, (a_ + b_) / 2, y]); solids.append([a_, y - 9, b_ - a_, 11])
def vf(x, y0, y1, s=0): vs.append((x, y0, y1, s)); solids.append([x - 5, y0 - 4, 10, y1 - y0 + 4])
vs = []
for i, (k, (x0, y0, x1, y1)) in enumerate(PENS.items()):
    hf(x0, x1, y0, i, (1596, 1664) if k == "galinha" else None); hf(x0, x1, y1, i + 1); vf(x0 + 6, y0, y1, i); vf(x1 - 6, y0, y1, i + 2)
hf(1092, 1440, 352, 0); hf(1488, 1836, 352, 1); hf(84, 236, 664, 0)
# ───────── sombras (silhueta projetada; luz de cima, à esquerda) ─────────
def cast(a, kx, ky, col):
    m = a[..., 3] > 127; h, w = m.shape; base = np.nonzero(m.any(1))[0].max(); W2, H2 = int(w + h * kx) + 3, int(h + h * ky) + 3; o = np.zeros((H2, W2), bool)
    for x in range(w):
        yy = np.nonzero(m[:, x])[0]
        if not len(yy): continue
        b = yy.max() if col else base
        for up in (0, .5): u = b - yy + up; o[np.round(b + u * ky).astype(int), np.round(x + u * kx).astype(int)] = True
    return nd.binary_closing(np.pad(o, 3), iterations=2)[3:-3, 3:-3]
SM = np.zeros((H, W), bool)
def somb(k, x, y, kx=.3, ky=.16, col=True):
    a = np.array(P[k]); m = cast(a, kx, ky, col); X, Y = int(ox + x - a.shape[1] / 2), int(oy + y - a.shape[0]); y1_, x1_ = min(H, Y + m.shape[0]), min(W, X + m.shape[1]); SM[max(0, Y):y1_, X:x1_] |= m[max(0, -Y):y1_ - Y, :x1_ - X]
for k, x, y in objs: (k.startswith("cerca") or k == "muro2") and somb(k, x, y, .26, .2)
for x, y0, y1, s in vs: SM[int(oy + y0 + 2):int(oy + y1 + 2), int(ox + x + 6):int(ox + x + 15)] = True
for k, x, y in PLACE: somb(k, x, y, *((.16, .10) if k in ("celeiro", "casa") else (.3, .16)), k not in ("poleiro", "espantalho") and not k.startswith(("maca", "arvore")))
somb("letreiro", *ARCO, .2, .14); P["_torre"] = noshadow(limpa("!$Windmill2.png")); somb("_torre", MOI[0], MOI[1], .2, .1); del P["_torre"]
SM[oy + VIV[1] - VD + 6:oy + VIV[1] + 10, ox + VIV[0] + VW - 2:ox + VIV[0] + VW + 26] = True
img[SM] *= .66
for x, y0, y1, s in vs: bake(cercav(int(y1 - y0), s), x - 6, y0 - 40)
# viveiro por dentro: grama viva, laguinho e flores
x0, y0 = VIV[0], VIV[1] - VD; m = box(x0, y0, x0 + VW, VIV[1], 2) > 0; img[m] = img[m] * np.array([.98, 1.05, .98])
lag = ell(x0 + 196, y0 + 74, 62, 27) + e * .5; w_ = lag > 0; sh = (lag > -5) & ~w_; img[sh] = [150, 142, 124]; sh2 = (lag > -5) & (lag < -3.4); img[sh2] = [92, 84, 78]
img[w_] = np.array([58, 120, 142]) + np.clip(lag[w_] / 27, 0, 1)[:, None] * np.array([-14, -20, -16]); gl = w_ & (noise(H, W, 2.2, 23) > 1.7); img[gl] = [128, 178, 186]
def flores(cx, cy, n, sx, sy, cols):
    for _ in range(n):
        x, y = int(ox + cx + R.randn() * sx), int(oy + cy + R.randn() * sy)
        if not (4 < x < W - 4 and 4 < y < H - 4) or est[y, x]: continue
        cc = np.array(cols[R.randint(len(cols))], float); img[y + 2:y + 6, x] = [64, 104, 58]; img[y + 4, x + 1] = [74, 116, 62]
        if _ % 3: img[y - 2:y, x - 2:x] = cc; img[y - 2:y, x + 1:x + 3] = cc * .94; img[y + 1:y + 3, x - 2:x] = cc * .9; img[y + 1:y + 3, x + 1:x + 3] = cc * .84; img[y, x - 1:x + 2] = cc; img[y - 1:y + 2, x] = cc; img[y:y + 1, x] = [244, 220, 128]
        else: img[y - 1, x] = img[y + 1, x] = img[y, x - 1] = img[y, x + 1] = cc; img[y, x] = [240, 214, 120]
AZ, RO, AM = (128, 168, 214), (206, 116, 128), (230, 184, 92)
for q in ((x0 + 50, y0 + 100, 14, 26, 9), (x0 + 330, y0 + 108, 12, 20, 8), (120, 740, 12, 30, 8), (1880, 740, 14, 30, 14), (1180, 600, 8, 10, 20), (560, 640, 14, 24, 10), (1560, 560, 8, 8, 40), (60, 1050, 14, 14, 60), (420, 960, 14, 60, 14), (180, 960, 10, 30, 12), (1290, 960, 8, 12, 10), (1040, 470, 12, 14, 14), (600, 540, 9, 24, 6), (740, 536, 9, 18, 6), (150, 300, 24, 40, 60), (1000, 300, 22, 30, 70), (680, 1240, 7, 14, 6)): flores(*q, [AZ, RO, AM])
# palha solta no pátio
pal = [np.array(q, float) for q in ((196, 158, 92), (164, 124, 70), (222, 190, 124))]
for cx, cy, n, sx, sy in ((1050, 556, 90, 70, 12), (880, 560, 40, 60, 16), (1500, 1012, 50, 50, 12), (1470, 1206, 40, 50, 8), (200, 866, 40, 60, 8), (1630, 1060, 60, 120, 80), (1744, 884, 30, 50, 8), (1110, 1178, 26, 40, 8), (420, 566, 40, 50, 8)):
    for _ in range(n):
        x, y, L_ = int(ox + cx + R.randn() * sx), int(oy + cy + R.randn() * sy), R.randint(3, 8); s = R.choice([-1, 0, 1]); cc = pal[R.randint(3)]
        for t in range(L_): img[np.clip(y + (t * s) // 2, 0, H - 1), np.clip(x + t, 0, W - 1)] = cc
for k, x, y in (("ovos", 1560, 1030), ("ovos2", 1700, 1130), ("ovo", 1580, 1120), ("ovo", 1790, 1050), ("ovos2", 1604, 904)): im = P[k]; bake(im, x, y)
for k in ("ovos", "ovos2", "ovo"): del P[k]
# muro baixo de pedra do pacote atrás da horta
mur = grade(TS.crop((384 + 0, 578, 528, 624))); 
# ───────── luz da mata e árvores ─────────
wm = np.ones((H, W), bool)
for r in range(ROWS):
    for q in range(W // T): wm[r * T:r * T + T, q * T:q * T + T] = not walk[r, q]
inn = nd.distance_transform_edt(wm); amb = np.clip(1 - nd.gaussian_filter(wm.astype(float), 34) * .62, .3, 1); img *= amb[..., None]
TR = {f"frt-{i}-{v}": np.array(fr(f"frt-{i}-{v}")) for i in range(6) for v in (0, 422, 835)}; names = list(TR); TSH = {k: cast(a, .42, .24, False) for k, a in TR.items()}; done = SM.copy()
def shadow(k, x, y, f=.6):
    a, m = TR[k], TSH[k]; x0, y0 = int(round(x - a.shape[1] / 2)), int(round(y - a.shape[0])); sx, sy = max(0, -x0), max(0, -y0); ex, ey = min(m.shape[1], W - x0), min(m.shape[0], H - y0)
    if ex > sx and ey > sy: s_ = (slice(y0 + sy, y0 + ey), slice(x0 + sx, x0 + ex)); q = m[sy:ey, sx:ex] & ~done[s_]; img[s_][q] *= f; done[s_] |= q
def stamp(a, x, y, dark=1.):
    h, w = a.shape[:2]; x0, y0 = int(round(x - w / 2)), int(round(y - h)); sx, sy = max(0, -x0), max(0, -y0); ex, ey = min(w, W - x0), min(h, H - y0)
    if ex <= sx or ey <= sy: return
    p = a[sy:ey, sx:ex]; m = p[..., 3] > 127; img[y0 + sy:y0 + ey, x0 + sx:x0 + ex][m] = p[..., :3][m] * dark
trees = []
for gy in range(-10, H + 90, 21):
    for gx in range(-20, W + 30, 30):
        x, y = gx + R.randint(-10, 11) + (gy // 21 % 2) * 15, gy + R.randint(-7, 8); cx, cy = min(W - 1, max(0, x)), min(H - 1, max(0, y))
        if not wm[cy, cx] or inn[cy, cx] < 5: continue
        if x > ox + RW * T - 70 and abs(y - oy - ROAD - 60) < 40 and inn[cy, cx] < 16: continue
        trees.append((y, x, inn[cy, cx]))
front = []
def covers(x, y, k):
    h, w = TR[k].shape[:2]; r0, r1 = max(0, int(y - h) // T), min(ROWS - 1, int(y - 14) // T); c0, c1 = max(0, int(x - w / 2) // T), min(W // T - 1, int(x + w / 2) // T); return walk[r0:r1 + 1, c0:c1 + 1].any()
for y, x, q in sorted(trees):
    k = names[R.randint(len(names))] if q >= 26 else names[R.choice([0, 3, 6, 9, 12, 15, 0, 3, 15, 1, 5, 8])]; dark = float(np.interp(q, [30, 70, 150], [1, .72, .5]))
    if q < 40: shadow(k, x, y)
    stamp(TR[k], x, y, dark)
    if q < 60 and dark == 1. and covers(x, y, k): front.append([k, int(x - ox), int(y - oy)])
img = np.clip(img, 0, 255).astype("uint8")
# ═════════ saída ═════════
CK = 512; ncx, ncy = -(-W // CK), -(-H // CK)
for i in range(ncx):
    for j_ in range(ncy): Image.fromarray(img[j_ * CK:j_ * CK + CK, i * CK:i * CK + CK]).save(os.path.join(OUT, f"chao-{i}-{j_}.png"), optimize=True)
its = sorted(P.items(), key=lambda q: -q[1].height); AW = 1024; x = y = rh = 0; pos = {}                    # atlas simples em prateleiras
for k, im in its:
    if x + im.width + 2 > AW: x, y, rh = 0, y + rh + 2, 0
    pos[k] = (x, y, im.width, im.height); x += im.width + 2; rh = max(rh, im.height)
at = Image.new("RGBA", (AW, y + rh)); [at.paste(P[k], pos[k][:2]) for k in P]; at.save(os.path.join(OUT, "pecas.png"), optimize=True)
json.dump({"frames": {k: {"frame": dict(zip("xywh", v))} for k, v in pos.items()}, "meta": {"scale": "1"}}, open(os.path.join(OUT, "pecas.json"), "w"), separators=(",", ":"))
# moinho de pedra: 12 quadros, com a porta do pacote no pé da torre (só onde a pá não está na frente)
A = np.array(ch("!$Windmill2.png")); base = np.array(limpa("!$Windmill2.png")); gt = np.array(ch("!$Windmill2_Gate.png").crop((0, 0, 144, 144))); FR = []
for d in range(4):
    for f_ in range(3):
        q = A[d * 432:d * 432 + 432, f_ * 432:f_ * 432 + 432].copy(); same = (q == base).all(-1); s_ = q[288:432, 144:288]; m = (gt[..., 3] > 200) & same[288:432, 144:288]; m[:24] = False; s_[m] = gt[m]; FR.append(q)
fs = [grade(Image.fromarray(q)) for q in FR]; mo = Image.new("RGBA", (432 * 4, 432 * 3)); [mo.paste(im, (i % 4 * 432, i // 4 * 432)) for i, im in enumerate(fs)]; mo.quantize(255, method=2, dither=0).save(os.path.join(OUT, "moinho.png"), optimize=True)
be = ch("!farm_bees.png"); bs = Image.new("RGBA", (48 * 3, 96)); [bs.paste(be.crop((i * 48, 0, i * 48 + 48, 96)), (i * 48, 0)) for i in range(3)]; grade(bs).save(os.path.join(OUT, "abelhas.png"), optimize=True)
# grade de colisão da sala (mata) + colisões dos objetos
X0 = RX * T; w0 = lambda x, y: [int(round(x + X0)), int(round(y + RY * T))]; walls = []
for r in range(RH):
    q = 0
    while q < RW:
        if not walk[RY + r, RX - C0 + q]:
            q1 = q
            while q1 < RW and not walk[RY + r, RX - C0 + q1]: q1 += 1
            walls.append([RX + q, RY + r, q1 - q, 1]); q = q1
        else: q += 1
FOOTW = {"celeiro": (208, 66), "casa": (208, 60), "monte": (160, 34), "carroca": (84, 18), "barris": (88, 20), "canil": (62, 26), "toca": (100, 34), "casagato": (44, 18), "ratos": (92, 24), "poleiro": (30, 10), "banho": (24, 10), "espantalho": (14, 8), "cocho-f": (80, 20), "cocho-a": (80, 20), "cocho-v": (80, 20),
  "galinheiro": (90, 44), "monte2": (50, 12), "maca": (26, 12), "maca2": (26, 12), "arvore": (26, 12), "arvore2": (26, 12), "rocha": (42, 16), "rocha2": (42, 16), "rocha3": (42, 16), "tronco": (62, 14), "tronco2": (62, 14), "machado": (34, 14), "toco": (34, 14), "feno": (0, 0), "feno2": (0, 0), "arb": (30, 10)}
for k, x, y in PLACE:
    w_, h_ = FOOTW[k]
    if w_: solids.append([x - w_ / 2, y - h_, w_, h_ - 1])
solids += [[MOI[0] - 72, MOI[1] - 60, 144, 58], [VIV[0], VIV[1] - VD, VW, VD], [ARCO[0] - 104, ARCO[1] - 10, 22, 10], [ARCO[0] + 82, ARCO[1] - 10, 22, 10]]
FLAT = ("feno", "feno2")
data = dict(rect=[RX, RY, RW, RH], cols=COLS, org=[C0 * T, 0], ck=[ncx, ncy], walls=walls, solid=[[int(round(v)) for v in (x + w / 2 + X0, y + h / 2 + RY * T, w, h)] for x, y, w, h in solids],
  objs=[[k, *w0(x, y), 1 if k in FLAT else 0] for k, x, y in sorted(objs + PLACE, key=lambda q: q[2])], front=[[k, *w0(x, y)] for k, x, y in front], pens={k: w0(a, b) + w0(c_, d) for k, (a, b, c_, d) in PENS.items()},
  viv=w0(VIV[0], VIV[1]) + [VW, VD, VH], moinho=w0(*MOI), letreiro=w0(*ARCO), ent=w0(RW * T - 40, ROAD), dono=w0(944, 588), esposa=w0(722, 560), fumaca=w0(664 + 61, 514 - 230), lago=w0(VIV[0] + 196, VIV[1] - VD + 74))
json.dump(data, open(os.path.join(ROOT, "scripts/source/fazenda.json"), "w"), separators=(",", ":"))
SR = os.path.join(ROOT, "scripts/source"); tp = os.path.join(SR, "fazenda.tpl.js")
if os.path.exists(tp): open(os.path.join(SR, "fazenda.js"), "w", encoding="utf-8").write(open(tp, encoding="utf-8").read().replace("/*DADOS*/null", json.dumps(data, separators=(",", ":"))))
# prévia
pv = Image.fromarray(img).convert("RGBA"); L = [(y, k, x) for k, x, y in objs + PLACE] + [(VIV[1], "viveiro", VIV[0] + VW / 2)] + [(ARCO[1], "letreiro", ARCO[0])]
L = [(y, P[k], x) for y, k, x in L] + [(MOI[1], grade(Image.fromarray(FR[0])), MOI[0])] + [(y, Image.fromarray(TR[k]), x) for k, x, y in front]
for y, im, x in sorted(L, key=lambda q: q[0]):
    X, Y = int(ox + x - im.width / 2), int(oy + y - im.height); X < 0 or Y < 0 or pv.alpha_composite(im, (X, Y)) if Y >= 0 and X >= 0 else pv.alpha_composite(im.crop((max(0, -X), max(0, -Y), im.width, im.height)), (max(0, X), max(0, Y)))
pv.convert("RGB").save("/tmp/farm/mapa.png"); print("ok", W, H, at.size, len(front), len(solids), sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT)) // 1024, "KB")
