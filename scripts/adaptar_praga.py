#!/usr/bin/env python3
"""A Carga (Port-Séverin): elenco feito de CÓPIAS das folhas do jogo, sem PixelLab. Cada parte (pele, cabelo, roupa, acessório) é separada por cor e
posição e ganha uma rampa própria, com os limites de claro e escuro medidos na folha inteira: a mudança sai igual em todos os quadros e direções.
Os originais não são tocados. Saída: assets/pixel-art/praga/. Uso: adaptar_praga.py [nome…]  ·  prévia lado a lado: --previa pasta"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); A, O = "assets/pixel-art/", "assets/pixel-art/praga/"; os.makedirs(O, exist_ok=True)
hx = lambda s: np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in s.split()], float)
R = {  # rampas do escuro ao claro
 "marinho": hx("0d1226 18213f 24335a 344a78 4c6796 6f8ab2"), "cinza": hx("23242c 3a3c46 565963 757882 979aa0 b9bab9"), "linho": hx("3d3a3c 6a6462 958d84 bcb3a5 dbd3c3 f0ebdd"),
 "azulgasto": hx("161d2c 26344a 3a4f6b 54708d 7690a8 9db3c2"), "azulsaia": hx("20222f 383c50 565c74 7d8499 a6abb8 c9ccd2"), "castanho": hx("1c100c 33201a 503226 6f4835 926348 b38560"), "castanhofrio": hx("17110f 2a1f1b 423029 5b453a 786051 957e6c"),
 "preto": hx("08080c 121318 1e2026 2d3037 40444b 5a5e64"), "barro": hx("1e140d 38261a 563b27 745338 937050 ad8d6a"), "vinho": hx("1c0710 360f1e 561a2c 77283c 9a4050 ba6268"), "grisalho": hx("2a2a30 4a4a50 6c6c70 909092 b2b2b0 d2d1cc"),
 "morto": hx("242a2c 3e4746 5b6762 7b8880 9daa9e c1cabb"), "doente": hx("262b22 424b3a 626d54 848f71 a7b092 cbd0b6"), "azulmorto": hx("151a22 252e3a 3a4654 54626f 72808a 94a0a6"), "trapo": hx("1b1815 312c26 4a433a 665d51 857b6c a59c8b"),
 "aco": hx("20242c 3c444f 616c78 8d98a3 bcc6cd eef3f4"), "azulordem": hx("0a0e1c 131a31 1e2948 2c3b62 41547f 6076a0"), "cinzacasaco": hx("17181c 2a2c31 41444a 5d6167 7c8085 9ea2a4"), "palido": hx("2c2c2a 4f504a 767870 9da095 c2c4b6 e3e4d6"),
 "fita": hx("3a0a10 6e1420 a82230 d84048"), "ocre": hx("2a1a0c 4a3018 6f4a26 966a38 b98d50 d8b478"), "verdegarrafa": hx("0c1612 16261f 243a2f 375243 517060 74917e"), "tijolo": hx("200e0a 3c1a12 5e2c1e 82422c a2603f bd8360"),
}
def hsv(a): c = a[..., :3].astype(float); mx, mn = c.max(-1), c.min(-1); d = mx - mn + 1e-9; r, g, b = c[..., 0], c[..., 1], c[..., 2]; h = np.where(mx == r, (g - b) / d % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60; return np.where(mx - mn < 1, 0, h), np.where(mx > 0, (mx - mn) / (mx + 1e-9), 0), mx / 255
lum = lambda a: a[..., :3].astype(float) @ np.array((.3, .59, .11))
dil = lambda m, n=1: nd.binary_dilation(m, iterations=n)
class Q:      # um quadro: cor, posição relativa ao corpo e o que já foi pintado
    def __init__(s, a, vista, i):
        s.a = a; s.o = a.copy(); s.v, s.i = vista, i; s.op = a[..., 3] > 60; s.h, s.s, s.l = hsv(a); s.L = lum(a); ys, xs = np.nonzero(s.op); s.y0, s.y1, s.x0, s.x1 = ys.min(), ys.max(), xs.min(), xs.max(); s.H = s.y1 - s.y0 + 1; H, W = s.op.shape; s.Y, s.X = np.mgrid[0:H, 0:W]; s.t = (s.Y - s.y0) / s.H
        c = (s.t > .45) & (s.t < .9) & s.op; s.cx = np.median(s.X[c]) if c.any() else (s.x0 + s.x1) / 2
        s.borda = s.op & ~nd.binary_erosion(s.op); s.lim = {}
def folha(f, w, h, vistas): im = np.array(Image.open(A + f).convert("RGBA")); im[im[..., 3] < 60] = 0; n = im.shape[1] // w; return im, [(r, c, Q(im[r * h:r * h + h, c * w:c * w + w].copy(), vistas[r] if r < len(vistas) else "lado", c)) for r in range(im.shape[0] // h) for c in range(n) if (im[r * h:r * h + h, c * w:c * w + w, 3] > 60).any()]
def par(f1, v1, f2, v2, w=128): a, A1 = folha(f1, w, w, v1); b, B1 = folha(f2, w, w, v2); return [(a, A1), (b, B1)], A1 + B1     # lado + direções: mesmos limites de luz
def pinta(F, parte, rampa, mistura=1, lo=3, hi=97, gama=1, topo=1):      # parte(q) → máscara; limites de luz da folha toda
    M = [parte(q) & q.op for _, _, q in F]; V = np.concatenate([q.L[m] for (_, _, q), m in zip(F, M)]) if any(m.any() for m in M) else None
    if V is None or not len(V): return print("   parte vazia:", rampa)
    a, b = np.percentile(V, lo), np.percentile(V, hi); P = R[rampa]; X = np.linspace(0, 1, len(P))
    for (_, _, q), m in zip(F, M):
        t = np.clip((q.L[m] - a) / max(1, b - a), 0, 1) ** gama * topo; t = np.round(t * 11) / 11; n = np.stack([np.interp(t, X, P[:, k]) for k in range(3)], -1); q.a[m, :3] = np.clip(q.a[m, :3] * (1 - mistura) + n * mistura, 0, 255)
def ponto(q, y, x, c):
    if 0 <= y < q.op.shape[0] and 0 <= x < q.op.shape[1]: q.a[y, x] = (*c, 255)
ruido = np.random.default_rng(1720).random((512, 512))
def mancha(q, m, pts, cor, f=.55):       # manchas presas ao corpo (posição relativa), com borda irregular
    for dx, t, rx, ry in pts:
        cx, cy = q.cx + dx * q.H, q.y0 + t * q.H; e = ((q.X - cx) / (rx * q.H)) ** 2 + ((q.Y - cy) / (ry * q.H)) ** 2; k = m & (e + (ruido[(q.Y - q.y0) % 512, (q.X - int(q.cx)) % 512] - .5) * .7 < 1); q.a[k, :3] = q.a[k, :3] * (1 - f) + np.array(cor) * f
def comp(m, mn):   # só os pedaços com pelo menos mn pixels
    l, n = nd.label(m, np.ones((3, 3))); z = nd.sum(m, l, range(1, n + 1)) if n else []; return np.isin(l, [i + 1 for i, v in enumerate(z) if v >= mn])
def solto(q):   # apaga fiapos que ficaram separados do corpo
    k = q.a[..., 3] > 60; q.a[k & ~comp(k, 40)] = 0
PELE = lambda q: (q.h > 6) & (q.h < 34) & (q.s > .22) & (q.s < .74) & (q.l > .56)
def olhos(q, pele, cor=(214, 226, 214), faixa=(.05, .24), n=1):   # olho = pixels escuros cercados de pele, na altura dos olhos
    m = (q.L < 95) & q.op & (q.t < faixa[1]) & (q.t > faixa[0]) & ~q.borda & (nd.uniform_filter(pele.astype(float), 5) > .36); l, k = nd.label(m); c = sorted(range(1, k + 1), key=lambda i: -np.sum(l == i))
    for i in c[:2 if q.v == "frente" else n]: ys, xs = np.nonzero(l == i); y, x = int(np.median(ys)), int(np.median(xs)); ponto(q, y, x, cor); q.H > 90 and ponto(q, y, x + 1, cor)
V5, V6 = ("lado", "lado", "lado", "costas", "frente"), ("lado", "lado", "lado", "soco", "costas", "frente")
def odile():
    im, F = folha("irkal/gente-anciana.png", 128, 128, V5); xale = lambda q: (q.h > 245) & (q.h < 335) & (q.s > .16) & (q.L > 20)
    mao = lambda q: comp((q.h < 27) & (q.s > .32) & (q.L > 108) & (q.t < .47), 6); vest = lambda q: ~xale(q) & (q.L > 20) & (((q.t > .45) & (q.t < .958) & (q.h < 75)) | ((q.h > 27) & (q.h < 75) & (q.s > .1) & (q.t > .28) & (q.t <= .45) & ~dil(mao(q))))
    touca = lambda q: (q.s < .24) & (q.t < .125) & (q.L > 40); pinta(F, xale, "marinho", gama=1.45); pinta(F, vest, "cinza", gama=1.25)
    av = lambda q: vest(q) & (q.t > .47) & (q.t < .87) & (np.abs(q.X - (q.cx - .02 * q.H)) < (.075 + .05 * (q.t - .47)) * q.H); pinta(F, touca, "linho", gama=.6)
    for _, _, q in F:
        m = av(q); P = R["linho"]; t = .5 + .42 * np.clip((q.L[m] - 60) / 95, 0, 1); q.a[m, :3] = np.stack([np.interp(t, np.linspace(0, 1, 6), P[:, c]) for c in range(3)], -1); b = m & ~nd.binary_erosion(m); q.a[b, :3] = q.a[b, :3] * .74
        mancha(q, m, [(-.05, .585, .03, .02), (.02, .69, .034, .027), (-.03, .8, .028, .02)], (104, 112, 62), .5); mancha(q, m, [(.035, .62, .016, .015), (-.065, .725, .016, .018)], (126, 70, 46), .5)
    return im, F
def colette():
    im, F = folha("dunmere/gente-ewan.png", 128, 128, V6); cab = lambda q: ((q.h < 24) | (q.h > 345)) & (q.s > .55) & (q.t < .42); fort = lambda q: (q.L > 135) & (q.h < 40) & (q.s < .62) & (q.s > .2) & ~cab(q)
    pele = lambda q: fort(q) | (dil(fort(q), 2) & (q.h < 30) & (q.s > .28) & (q.s < .66) & (q.L > 88)); pano = lambda q: ~cab(q) & ~dil(pele(q)) & ((q.t > .305) | ((q.t > .25) & ~dil(fort(q), 4))) & (q.t < .8) & (q.L > 16)
    saia = lambda q: pano(q) & (q.t > .62) & (np.abs(q.X - q.cx) < .18 * q.H) & ((q.t < .74) | (q.L > 45)); tun = lambda q: pano(q) & (q.t <= .62); pinta(F, tun, "azulgasto", lo=2, hi=98); pinta(F, saia, "azulgasto", lo=2, hi=98, topo=.7); pinta(F, cab, "castanho", lo=1, hi=99)
    for _, _, q in F:
        m = comp(cab(q) & q.op & (q.t < .36), 60); xs = np.nonzero(m.any(0))[0]; a, b = xs.min(), xs.max(); fundo = np.array([np.nonzero(m[:, x])[0].max() if m[:, x].any() else -1 for x in range(m.shape[1])]); yb = fundo.max(); face = dil(fort(q) & (q.t < .33)); pt = np.zeros_like(m)
        # trança: sai da nuca e cai pelo ombro/costas, gomos alternados com contorno, laço vermelho na ponta; nunca sobre o rosto
        fx = np.nonzero(face)[1]
        x0 = a + .83 * (b - a) if q.v == "frente" else (a + b) / 2 + (0 if not len(fx) else .1 * (b - a)) if q.v == "costas" else a + .76 * (b - a); x0 = min(x0, b - 5); col = np.nonzero(m[:, int(x0)])[0]; y = (int(col.max()) if len(col) else yb) - 3; fim = round(q.y0 + .5 * q.H)
        for j, yy in enumerate(range(y, fim + 1)):
            g = j % 6; w = (2, 3, 4, 4, 3, 2)[g] if yy < fim - 5 else (2, 2, 3, 3, 2, 1)[yy - fim + 5]; xc = int(x0 + (1 if j // 6 % 2 else 0) + .05 * j)
            for d in range(-w, w + 1):
                x = xc + d
                if face[yy, x]: continue
                c = (24, 14, 12) if abs(d) == w else [np.interp((.62, .56, .46, .38, .3, .24)[g] - .035 * d * (1 if j // 6 % 2 else -1), np.linspace(0, 1, 6), R["castanho"][:, z_]) for z_ in range(3)]
                if yy in (fim - 6, fim - 7) and abs(d) < w: c = (196, 44, 56) if yy == fim - 7 else (128, 22, 36)
                ponto(q, yy, x, tuple(int(v_) for v_ in c)); pt[yy, x] = 1
        # saia: fecha o vão entre as pernas do calção, com pregas
        for y in range(q.y0 + round(.655 * q.H), q.y0 + round(.795 * q.H)):
            z = np.nonzero(q.op[y] & ~((q.L[y] > 135) & (q.h[y] < 35) & (q.s[y] > .25)))[0]
            if len(z) < 6: continue
            x0, x1 = max(z.min(), q.cx - .17 * q.H), min(z.max(), q.cx + .17 * q.H); bar = .775 + .02 * (ruido[21, (np.arange(128) - int(q.cx)) // 3 % 512])
            for x in range(int(x0), int(x1) + 1):
                if (y - q.y0) / q.H > bar[x] or (y - q.y0) / q.H < .655 + .045 * ruido[31, (x - int(q.cx)) // 2 % 512] + .012 * ((x - int(q.cx)) % 3 == 0): continue      # a barra da túnica cai em pontas sobre a saia
                if (y - q.y0) / q.H < .668 + .045 * ruido[31, (x - int(q.cx)) // 2 % 512] + .012 * ((x - int(q.cx)) % 3 == 0): q.a[y, x] = (26, 36, 56, 255); continue
                u = (y - q.y0 - .655 * q.H) / (.13 * q.H); pr = np.sin((x - q.cx) * (.62 - .12 * u) + .9) + .5 * np.sin((x - q.cx) * .29 + 2); tm = .3 + .1 * np.clip(pr * (.35 + u), -1.6, 1.3) - .07 * (abs(x - q.cx) > .1 * q.H); tm = round(tm * 14) / 14; k = 1 if x in (int(x0), int(x1)) or (y + 1 - q.y0) / q.H > bar[x] else 0; c = np.array([np.interp(tm, np.linspace(0, 1, 6), R["azulgasto"][:, z_]) for z_ in range(3)]); q.a[y, x] = (20, 22, 34, 255) if k else (*np.clip(c, 0, 255), 255)
        mao = comp(fort(q) & (q.t > .42) & (q.t < .72), 10); l, n = nd.label(mao)
        if n: i = min(range(1, n + 1), key=lambda i: nd.center_of_mass(l == i)[1]); M = l == i; cy, cx = nd.center_of_mass(M); z = dil(M, 3) & ~dil(M) & (q.t > .36) & (q.t < .66) & (q.Y <= cy + 1) & q.op & (q.L > 16); q.a[z, :3] = np.where((q.L[z] > 38)[:, None], (196, 44, 56), (104, 18, 30))      # fita no pulso
    return im, F
def bastien():
    im, F = folha("dunmere/gente-refuc.png", 128, 128, V6); fort = lambda q: (q.L > 118) & (q.s > .3) & (q.h < 32) & (q.l > .55)
    face = lambda q: (q.v != "costas") & (q.t > .07) & (q.t < .245) & (dil(comp(fort(q) & (q.t < .25), 5), 2) | ((q.v == "frente") & dil(comp(fort(q) & (q.t < .25), 5), 5) & (q.L > 84))) & (q.L > 60); pele = lambda q: fort(q) | face(q)
    def caj(q):      # o cajado: reta pela ponta de baixo e pelo topo; no quadro de costas ele some atrás da capa
        if hasattr(q, "cj"): return q.cj
        m = np.zeros_like(q.op); E = []
        for y in range(q.y0 + round(.1 * q.H), q.y1 + 1):
            x = np.nonzero(q.op[y])[0]
            if len(x): r = x[:1 + int(np.argmax(np.append(np.diff(x) > 1, True)))]; len(r) <= .075 * q.H and E.append((y, r.mean(), len(r)))
        if q.v == "costas": f = np.array([0., q.x0 + 4]); yt = q.y0 + round(.2 * q.H); yb = q.y0 + round(.955 * q.H)
        elif q.v == "frente":
            b_ = [(y, np.nonzero(q.op[y])[0].min() + 2) for y in range(q.y0 + round(.86 * q.H), q.y0 + round(.94 * q.H))]; xb = np.median([x for _, x in b_]); f = np.array([0., xb]); yt = q.y0 + round(.205 * q.H); yb = np.nonzero(q.op[:, int(xb)])[0].max()
        else:
            E = [e for e in E if e[2] >= 3]; E = np.array(E); md = np.median(E[E[:, 0] < q.y0 + .45 * q.H, 1]) if (E[:, 0] < q.y0 + .45 * q.H).any() else E[:, 1].min(); E = E[np.abs(E[:, 1] - md) < .17 * q.H]; f = np.polyfit(E[:, 0], E[:, 1], 1); f = f if abs(f[0]) < .25 else np.array([0, E[:, 1].mean()]); yt = int(E[:, 0].min()); yb = int(E[:, 0].max())
            while yb < q.y1 and q.op[yb + 1, max(0, round(np.polyval(f, yb + 1)) - 1):round(np.polyval(f, yb + 1)) + 2].any() and (q.v != "costas" or yb < q.y0 + .95 * q.H): yb += 1
        q.linha = (f, yt, yb); m = (np.abs(q.X - np.polyval(f, q.Y)) < 2.6) & (q.Y >= yt) & (q.Y <= yb) & q.op & ~fort(q)
        if q.v == "costas": m &= (q.X <= np.polyval(f, q.Y) + 2) & ((q.t < .34) | (q.t > .8)) 
        q.cj = m; return m
    perna = lambda q: (q.t > .6) & (q.t < .84) & (q.v != "costas") & (q.L > 34) & (np.abs(q.X - q.cx) < .2 * q.H) & ~caj(q); capa = lambda q: ~pele(q) & ~caj(q) & ~perna(q) & (q.L > 8)
    pinta(F, capa, "preto", gama=.95); pinta(F, perna, "trapo", gama=1.1); pinta(F, caj, "ocre", gama=.9)
    for _, _, q in F:
        k = capa(q) | perna(q); alt = .87 if q.v != "costas" else .82; z = k & ~caj(q) & (q.t + (ruido[q.Y // 2, (q.X - int(q.cx)) // 2 % 512] - .5) * .1 > alt) & (q.L > 20); P = R["barro"]; t = np.clip(q.L[z] / 105, 0, 1); q.a[z, :3] = np.stack([np.interp(t, np.linspace(0, 1, 6), P[:, c]) for c in range(3)], -1)
        f, yt, yb = q.linha; la, C = 15, R["aco"]; antes = q.a.copy()
        if q.v == "costas":      # some com o cajado antigo e desenha a pá inteira, igual em todos os quadros
            fino = q.op & ~dil(nd.binary_opening(q.op, np.ones((9, 9))), 2) & (q.X < q.cx - .12 * q.H) & ((q.t < .36) | (q.t > .84)) & ~fort(q) & ~dil(fort(q)); q.a[fino] = 0; antes = q.a.copy(); q.op = q.op & ~fino
            for y in range(yt, yb - la + 2): [ponto(q, y, int(f[1]) + d, (30, 18, 12) if abs(d) == 2 else (168, 122, 62) if d < 1 else (128, 88, 46)) for d in range(-2, 3)]                                     # cajado → pá: lâmina de ferro na ponta e punho em T
        for y in range(yb - la + 1, yb + 1):
            u = (y - (yb - la)) / la; w = 5 if u < .7 else 5 - round((u - .7) * 13); x = round(np.polyval(f, y))
            for d in range(-w, w + 1): ponto(q, y, x + d, (18, 20, 26) if abs(d) == w or y in (yb - la + 1, yb) else C[4 if d < -1 else 3 if d < 2 else 2].astype(int))
        x = round(np.polyval(f, yt)); [ponto(q, yt - 1 + k_, x + d, (30, 18, 12) if k_ in (0, 3) or abs(d) == 5 else (150, 106, 56)) for k_ in range(4) for d in range(-5, 6)]
        if q.v == "costas": fr = q.op & ~caj(q); q.a[fr] = antes[fr]       # a pá passa por trás da capa
    return im, F
def vasseur():
    S_, F = par("npc/elf-2.png", ("lado",) * 5, "direcoes/elf-2.png", ("costas", "frente")); verde = lambda q: (q.h > 52) & (q.h < 165) & (q.s > .2) & (q.L > 20); cab = lambda q: (q.t < .36) & (q.h < 40) & (q.s > .2) & (q.L < 112) & (q.L > 16) & ~((q.L > 95) & (q.s < .4))
    pinta(F, verde, "vinho", topo=.56); pinta(F, cab, "grisalho", lo=12, gama=1.1)
    for _, _, q in F:      # barba rala e grisalha na parte de baixo do rosto: o desenho original é imberbe
        f_ = comp((q.h < 34) & (q.s > .15) & (q.L > 130) & (q.t < .24), 6)
        if q.v == "costas" or not f_.any(): continue
        ys = np.nonzero(f_.any(1))[0]; q.ry = ys; z = f_ & (q.Y > ys[0] + .66 * (ys[-1] - ys[0])); q.a[z, :3] = np.where(((q.X + q.Y)[z] % 2 == 0)[:, None], (148, 146, 148), (174, 170, 168))
    return S_
def etienne():
    im, F = folha("valdrak/npc/camp-rapaz-0.png", 128, 128, ("lado", "lado")); cam = lambda q: comp((q.h > 27) & (q.h < 50) & (q.s > .7) & (q.t > .2) & (q.t < .62), 12); verde = lambda q: (q.h > 50) & (q.h < 170) & (q.s > .15) & (q.L > 20); cab = lambda q: (q.t < .2) & (q.h < 30) & (q.s > .5) & (q.l < .78) & (q.L > 20)
    calca = lambda q: (q.t > .58) & (q.t < .8) & (q.L < 72); pel = lambda q: (q.h < 45) & (q.s > .3) & (q.L > 72) & ~cam(q) & ~cab(q); somb = lambda q: dil(cam(q) | pel(q), 2) & (q.h < 26) & (q.s > .45) & (q.L > 24) & (q.L <= 72) & ~cab(q) & ~calca(q)
    pinta(F, cam, "azulgasto", lo=0, topo=.82); pinta(F, verde, "azulmorto", topo=.5); pinta(F, pel, "morto", lo=8); pinta(F, somb, "azulmorto", gama=1.5); pinta(F, cab, "castanhofrio")
    for _, _, q in F: olhos(q, pel(q), (226, 238, 232), (.05, .2))
    return im, F
def figurante(f, vistas, roupa): 
    im, F = folha(f, 128, 128, vistas); roupa(F); return im, F
def morto_carreg(pele="morto", faixas=0):
    im, F = folha("irkal/gente-carregador.png", 128, 128, V5); saco = lambda q: (q.h > 12) & (q.h < 62) & (q.s < .56) & (q.t < .475) & (q.L > 24) & ~pel(q); pel = lambda q: (q.h < 30) & (q.s > .42) & (q.l > .36) & ~saiote(q) & ((q.s > .5) | (q.L > 120) | (q.t > .6)) | ((q.t > .78) & ((q.h < 32) | (q.h > 340)) & (q.s > .3) & (q.L > 16)); saiote = lambda q: (q.t > .475) & (q.L > 20) & (q.h < 52) & ((q.t < .69) | ((q.t < .76) & (q.h > 21) & (q.s < .62) & (q.l < .74))); cab = lambda q: (q.t < .13) & (q.L < 62)
    verdes = lambda q: (q.h > 80) & (q.h < 200) & (q.s > .3); [q.a.__setitem__(verdes(q) & q.op, 0) for _, _, q in F]
    pinta(F, pel, pele, lo=4); pinta(F, saiote, "trapo"); pinta(F, saco, "trapo", gama=.85 if not faixas else .7); pinta(F, cab, "preto", gama=.7)
    for _, _, q in F:
        rs = saiote(q); corte = rs & (q.t > .66) & (ruido[3, (q.X - int(q.cx)) % 512] > .56) & (q.t > .66 + .09 * ruido[5, (q.X - int(q.cx)) % 512]); q.a[corte & ~pel(q)] = (30, 27, 24, 255)   # barra rasgada
        if faixas:
            P = R["linho"]
            for t0, inc, dx in ((.27, .35, None), (.345, -.25, None), (.82, .2, None), (.87, -.2, None)):
                z = pel(q) & (np.abs(q.Y - (q.y0 + t0 * q.H) - (q.X - q.cx) * inc) < .019 * q.H); t = np.clip((q.L[z] - 40) / 150, 0, 1) * .55 + .4; q.a[z, :3] = np.stack([np.interp(t, np.linspace(0, 1, 6), P[:, c]) for c in range(3)], -1); b = pel(q) & ~z & np.roll(z, 1, 0); q.a[b, :3] = q.a[b, :3] * .7
        olhos(q, pel(q), (228, 240, 226), (.06, .118))
    return im, F
def morto_refua():
    im, F = folha("dunmere/gente-refua.png", 128, 128, V6); pel = lambda q: (q.h < 32) & (q.s > .3) & (q.l > .5) & (q.t < .56) & (q.L > 105); capa = lambda q: comp((q.s < .175) & (q.L > 24) & (q.t > .17), 30); marrom = lambda q: (q.s >= .2) & (q.h < 50) & ~pel(q) & (q.L > 20)
    pinta(F, pel, "morto"); pinta(F, capa, "azulmorto", .8, gama=1.35); pinta(F, marrom, "trapo")
    for _, _, q in F: q.v != "costas" and olhos(q, pel(q), (228, 240, 226), (.07, .17))
    return im, F
def fogo(q): return (q.h < 58) & (q.s > .62) & (q.l > .62) & (q.L > 70)
def guarda():
    S_, F = par("enemies/v2/nf-pyro-ashblade.png", ("lado",) * 5, "direcoes/nf-pyro-ashblade-v2.png", ("costas", "frente"))
    for _, _, q in F:
        fum = (q.s < .2) & (q.L > 120) & q.op; q.a[dil(fum) & (fum | ((q.s < .3) & (q.L > 90)))] = 0; viv = q.a[..., 3] > 60; quente = (q.h < 62) | (q.h > 340); br = quente & (q.s > .66) & (q.l > .56) & (q.L > 58) & viv
        L = comp(dil(br) & (q.s > .5) & (q.l > .3) & quente, 20) & viv; L |= dil(L, 2) & quente & (q.s > .3) & (q.L > 85) & viv; pq = br & ~L; olho = pq & (q.t > .07) & (q.t < .24) & dil(comp((q.L < 75) & q.op, 30)) & ((q.X > q.cx) if q.v == "lado" else True) & ~nd.binary_dilation(~q.op, iterations=3); q.a[pq & ~olho & ~nd.binary_erosion(q.op)] = 0; d = pq & ~olho & (q.a[..., 3] > 0); q.a[d, :3] = (52, 58, 78); q.fim = L | d | olho; q.lam = L; q.olho = olho
        q.pele = comp((q.h < 26) & (q.s > .32) & (q.s < .66) & (q.L > 78) & viv & ~L & (q.t > .2), 9); q.pele &= dil(nd.binary_opening(q.pele, np.ones((3, 3))), 2); q.pele |= dil(q.pele) & (q.h < 26) & (q.s > .32) & (q.L > 55) & viv & ~L
    viv = lambda q: (q.a[..., 3] > 60) & ~q.fim & ~q.pele & (q.L > 12); verm = lambda q: viv(q) & ((q.h < 40) | (q.h > 330)) & (q.s > .36)
    pinta(F, lambda q: q.lam, "aco", lo=5, hi=90); pinta(F, verm, "azulordem", gama=1.15); pinta(F, lambda q: viv(q) & ~verm(q), "cinzacasaco", .5, gama=1.1); pinta(F, lambda q: viv(q) & ~verm(q), "azulordem", .45)
    for _, _, q in F: r, g, b = (q.a[..., z].astype(int) for z in range(3)); m = (q.a[..., 3] > 60) & ~q.pele & ~q.olho & (r > b + 18); lu = (r * .3 + g * .59 + b * .11)[m][:, None]; q.a[m, :3] = np.clip(lu * (.62, .74, 1.1), 0, 255); cl = (q.a[..., :3].mean(-1) > 118) & (q.a[..., 3] > 60) & ~q.lam & ~q.pele & ~q.olho; q.a[cl, :3] = q.a[cl, :3] * .42; q.a[q.olho, :3] = (206, 220, 232); solto(q)
    M = [q for r, c, q in S_[0][1] if r == 4]; M[6].a = M[5].a.copy(); M[7].a = M[5].a.copy()      # a morte terminava em fumaça: agora termina caído
    return S_
def atirador():
    im, F = folha("enemies/v2/enemy-arqfogo.png", 128, 128, ("lado",) * 5 + ("costas", "frente"))
    for _, _, q in F:
        fg = (((q.h < 62) & (q.s > .6) & (q.l > .7)) | ((q.L > 205) & (q.t > .2)) | ((q.h < 30) & (q.s > .75) & (q.l > .5))) & q.op; g = dil(fg, 1) & q.op & ((q.h < 60) & (q.s > .55) | fg); q.a[g] = 0; q.a[..., 3][(q.a[..., 3] > 0) & ~comp(q.a[..., 3] > 0, 8)] = 0; q.a[q.a[..., 3] == 0] = 0
        # ponta de aço no fim da flecha: onde o fogo encostava no corpo do desenho
        viz = dil(comp(g, 12), 2) & (q.a[..., 3] > 0) & (q.t > .25)
        if viz.any(): ys, xs = np.nonzero(viz); i = np.argmax(xs - ys * .01) if True else 0; y, x = ys[i], xs[i]; [ponto(q, y + dy, x + dx, c) for dx, dy, c in ((0, 0, (141, 152, 163)), (1, 0, (188, 198, 205)), (1, 1, (97, 108, 120)), (2, 1, (238, 243, 244)), (0, 1, (60, 68, 79)))]
    viv = lambda q: q.a[..., 3] > 60; pinta(F, lambda q: viv(q) & (q.L > 10) & (((q.t < .35) & (q.s < .44) & (q.L < 105) & ~((q.h < 40) & (q.s > .3))) | ((q.t >= .35) & (q.t < .8) & (q.s < .24) & (q.L < 70) & (((q.h > 230) & (q.h < 262) & (q.L < 30)) | ((q.v == "costas") & (q.h > 200))))), "azulordem", topo=.75); return im, F
def costurado():
    S_, F = par("bosses/boss-franky.png", ("lado",) * 6, "direcoes/boss-franky.png", ("costas", "frente"), 256); pel = lambda q: (q.h > 42) & (q.h < 75) & (q.s > .28) & (q.L > 42); cas = lambda q: (q.h > 2) & (q.h < 32) & (q.s > .4) & (q.L > 28)
    for _, _, q in F: k = (q.t > .95) & ~dil(nd.binary_opening(q.op, np.ones((6, 6)))) & q.op; q.a[k] = 0; solto(q)      # riscos de sombra soltos no chão
    viv = lambda q: q.a[..., 3] > 60; bota = lambda q: cas(q) & viv(q) & (q.t >= .85); pinta(F, lambda q: pel(q) & viv(q), "palido"); pinta(F, lambda q: cas(q) & viv(q) & (q.t < .85), "cinzacasaco"); pinta(F, bota, "preto", gama=.8); return S_
def armadura():   # Corvin, fase 2: o roxo vira noite azulada e trapos do casaco preto caem dos ombros e da cintura
    S_, F = par("enemies/v2/enemy-bone-golem.png", ("lado",) * 5, "direcoes/enemy-bone-golem-v2.png", ("costas", "frente")); rx = lambda q: (q.h > 235) & (q.h < 310) & (q.s > .3); pinta(F, rx, "azulordem", gama=.9); osso = lambda q: (q.s < .32) & (q.L > 60); pinta(F, osso, "palido", .45)
    pinta(F, lambda q: ((q.h < 38) | (q.h > 330)) & (q.s > .3) & (q.L > 16) & (q.L < 130), "preto", gama=.85)
    return S_
def rp3(F): pinta(F, lambda q: (q.h > 60) & (q.h < 170) & (q.s > .12), "ocre", topo=.7); pinta(F, lambda q: (q.t > .18) & (q.t < .66) & (q.L < 46) & (q.s < .4) & (q.h > 60), "ocre", topo=.5); pinta(F, lambda q: ((q.h < 12) | (q.h > 330)) & (q.s > .25) & (q.t > .4) & (q.t < .83), "cinza", topo=.55)
def rp4(F): pinta(F, lambda q: ((q.h < 12) | (q.h > 300)) & (q.s > .28) & (q.t > .26) & (q.t < .84), "verdegarrafa", topo=.62); pinta(F, lambda q: (q.h > 150) & (q.h < 260) & (q.t < .6), "linho", gama=1.3)
def rlav(F): pinta(F, lambda q: ((q.h < 14) | (q.h > 340)) & (q.s > .45) & (q.t > .22) & (q.t < .6) & (q.l < .62), "azulgasto", topo=.6); pinta(F, lambda q: (q.h > 180) & (q.h < 260) & (q.t > .52) & (q.t < .88), "castanhofrio")
def fig(f, v, f2, roupa): S_, F = par(f, v, f2, ("costas", "frente")); roupa(F); return S_
TUDO = {"odile": odile, "colette": colette, "bastien": bastien, "vasseur": vasseur, "etienne": etienne, "carregador1": morto_carreg, "carregador2": morto_refua, "doente1": lambda: morto_carreg("doente", 1), "guarda": guarda, "atirador": atirador, "costurado": costurado, "armadura": armadura,
 "morador1": lambda: fig("npc/peasant-3.png", ("lado",) * 4, "direcoes/peasant-3.png", rp3), "morador2": lambda: fig("npc/peasant-4.png", ("lado",) * 4, "direcoes/peasant-4.png", rp4), "morador3": lambda: figurante("valdrak/npc/camp-lavrador-0.png", ("lado",) * 2, rlav)}
if __name__ == "__main__":
    for n in sys.argv[1:] or TUDO:
        S_ = TUDO[n](); S_ = S_ if isinstance(S_, list) else [S_]
        for suf, (im, F) in zip(("", "-dir"), S_):
            h, w = F[0][2].a.shape[:2]; out = np.zeros_like(im)
            for r, c, q in F: q.a[q.a[..., 3] < 60] = 0; q.a[q.a[..., 3] > 0, 3] = 255; out[r * h:r * h + h, c * w:c * w + w] = q.a
            Image.fromarray(out).save(O + n + suf + ".png", optimize=True); print(n + suf, out.shape[1], out.shape[0], len(np.unique(out.reshape(-1, 4), axis=0)), "cores", flush=True)
