#!/usr/bin/env python3
"""A Carga: mapa de Port-Séverin (porto do sul da França, 1720), missão da Seris e do Valthor.
Uso: python3 -I scripts/build_severin.py   (PRAGA_PACOTES=/tmp/praga: pacotes comprados, fora do repositório; só a arte composta entra no jogo)
Saída: assets/pixel-art/severin/ (chão em blocos de 512 e atlas), máscaras da água e scripts/source/severin-data.js. Medida: 28 px = 1 m, adulto = 48 px, porta ≈ 58 px."""
import os, json, math, glob
import numpy as np
from PIL import Image
from scipy import ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PK = os.environ.get("PRAGA_PACOTES", "/tmp/praga"); PA, PB = glob.glob(PK + "/a/*/")[0], glob.glob(PK + "/b/*/")[0]; OUT, PREV, NAV = "assets/pixel-art/severin", PK + "/previa", "assets/pixel-art/navio/tf"; os.makedirs(OUT, exist_ok=True)
G, W, H, Q = 48, 56, 64, 8; PW, PH = W * G, H * G; fl = lambda im: im.transpose(Image.FLIP_LEFT_RIGHT)
# ── recorte e limpeza das peças ──
def dura(im, mn=12):
    a = np.array(im.convert("RGBA")); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); l, n = nd.label(a[..., 3] > 0, np.ones((3, 3)))
    if n > 1: s = nd.sum(a[..., 3] > 0, l, range(1, n + 1)); a[~np.isin(l, [i + 1 for i, v in enumerate(s) if v >= mn])] = 0
    a[a[..., 3] == 0] = 0; return Image.fromarray(a)
def semsombra(im):                                                              # a sombra cinza-clara chapada do pacote sai; a do jogo tem a forma do objeto
    a = np.array(im.convert("RGBA")); r = a[..., :3].astype(int); v = a[..., 3] > 60; s = v & (r.max(2) - r.min(2) < 30) & (r.min(2) > 118) & (r.max(2) < 214); s |= (a[..., 3] > 0) & (a[..., 3] < 200)
    fora = nd.binary_dilation(np.pad(~v, 1, constant_values=True))[1:-1, 1:-1]; fora = nd.binary_propagation(fora & (s | ~v), mask=s | ~v); a[fora & s] = 0; return Image.fromarray(a)
def epx(im):                                                                    # dobra o desenho sem borrar (Scale2x)
    a = np.array(im); p = np.pad(a, ((1, 1), (1, 1), (0, 0)), "edge").astype(np.int64); k = p[..., 0] << 24 | p[..., 1] << 16 | p[..., 2] << 8 | p[..., 3]; P, A_, B_, C_, D_ = k[1:-1, 1:-1], k[:-2, 1:-1], k[1:-1, 2:], k[1:-1, :-2], k[2:, 1:-1]; o = np.repeat(np.repeat(P, 2, 0), 2, 1)
    o[::2, ::2] = np.where((C_ == A_) & (C_ != D_) & (A_ != B_), A_, P); o[::2, 1::2] = np.where((A_ == B_) & (A_ != C_) & (B_ != D_), B_, P); o[1::2, ::2] = np.where((D_ == C_) & (D_ != B_) & (C_ != A_), C_, P); o[1::2, 1::2] = np.where((B_ == D_) & (B_ != A_) & (D_ != C_), D_, P)
    return Image.fromarray(np.stack([o >> 24 & 255, o >> 16 & 255, o >> 8 & 255, o & 255], -1).astype(np.uint8))
def esc(im, k): return dura(im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS), 6)
CACHE = {}
def abre(f): CACHE.setdefault(f, Image.open(f).convert("RGBA")); return CACHE[f]
def rec(im, lim=1):                                                             # lim 1 limpa a sombra em toda a peça; 2 só no pé (panos brancos ficam); 0 nada
    if lim == 2: h = im.height; c = round(h * .80); b = Image.new("RGBA", im.size); b.paste(im.crop((0, 0, im.width, c)), (0, 0)); b.paste(semsombra(im).crop((0, c, im.width, h)), (0, c)); im = dura(b)
    else: im = dura(semsombra(im) if lim else im)
    return im.crop(im.getbbox())
def A(t, x, y, w, h, k, lim=1): return esc(rec(abre(f"{PA}2048-tile-B-0{t}.png").crop(tuple(round(v * 128) for v in (x, y, x + w, y + h))), lim), k)
def B(t, x, y, w, h, k=1, lim=1):
    im = rec(abre(f"{PB}tile-B-0{t}.png").crop(tuple(round(v * 48) for v in (x, y, x + w, y + h))), lim)
    return esc(epx(im), k / 2) if k > 1 else esc(im, k) if k != 1 else im
def tom(im, sat=1, mul=(1, 1, 1)): a = np.array(im).astype(float); g = a[..., :3].mean(2, keepdims=True); a[..., :3] = np.clip((g + (a[..., :3] - g) * sat) * np.array(mul), 0, 255); return Image.fromarray(a.astype(np.uint8))
IMG = {}
def peca(n, im, sat=.86, mul=(.97, .95, .97)): IMG[n] = tom(im, sat, mul); return IMG[n]
KA, KB = .68, 1.62
# casas: quatro do primeiro pacote (pedra, janelas pregadas, cruz na porta) e as de enxaimel do segundo
for n, x, y in (("casaP1", 2, 0), ("casaP2", 4, 0), ("casaP3", 8, 0), ("casaP4", 0, 2), ("casaP5", 2, 2), ("casaP6", 6, 2), ("casaP7", 0, 4), ("casaP8", 2, 4), ("casaP9", 0, 6), ("casaP10", 2, 6), ("casaL1", 0, 0), ("casaL2", 6, 0), ("capela", 10, 0)): peca(n, A(1, x, y, 2, 2, KA, 0))
for n, t, x, y, w, h in (("casaE1", 1, 2, 2, 2, 3), ("casaE2", 1, 6, 2, 2, 3), ("casaE3", 1, 8, 2, 2, 3), ("casaE4", 1, 10, 2, 2, 3), ("taverna", 1, 4, 5, 3.0, 3), ("casaN1", 7, 0, 4, 2, 2), ("casaN2", 7, 2, 4, 2, 2), ("casaN3", 7, 4, 4, 2, 2), ("casaN4", 7, 0, 2, 2, 2), ("casaN5", 7, 2, 0, 2, 2), ("loja1", 7, 8, 4, 2, 2), ("armazem1", 7, 12, 6, 2, 2), ("armazem2", 7, 14, 6, 2, 2), ("casaN6", 7, 0, 6, 2, 2), ("casaN7", 7, 12, 2, 2, 2), ("casebre", 7, 4, 8, 2, 2)): peca(n, B(t, x, y, w, h, KB, 0)) if n != "taverna" else None
peca("botica", B(1, 8, 5, 4, 2.9, 1.55, 0)); peca("torre", B(7, 8, 0, 2, 4, 1.9, 0))
t = B(1, 4, 5, 4, 2.99, 1.55, 0); a = np.array(t); h, w = a.shape[:2]; x0, x1, y0, y1 = round(w * .366), round(w * .645), round(h * .452), round(h * .556); pr = np.zeros((y1 - y0, x1 - x0, 3)); pr[:] = (98, 68, 54); rs = np.random.RandomState(2); pr[:, :] *= (1 + .06 * np.sin(np.arange(y1 - y0) * 1.4))[:, None, None]; [pr.__setitem__((rs.randint(y1 - y0), slice(a_, a_ + rs.randint(6, 22))), (78, 53, 44)) for a_ in rs.randint(0, x1 - x0, 12)]; a[y0:y1, x0:x1, :3] = pr; peca("solar", Image.fromarray(a))   # a casa grande do Vasseur, com a placa lisa
# muralha e portão pregado
m0 = abre(PB + "tile-B-01.png").crop((244, 384, 408, 528)); mu = Image.new("RGBA", (328, 144)); mu.paste(m0, (0, 0)); mu.paste(fl(m0), (164, 0)); peca("muro", mu, .7, (.84, .82, .88))
def portao(aberto=0):
    o = Image.new("RGBA", (232, 176)); m_ = IMG["muro"].crop((40, 0, 272, 144)); o.paste(m_, (0, 32)); p = A(5, 6, 6.3, 2, 1.7, .66); d = np.array(o); cx = 116
    yy, xx = np.mgrid[0:176, 0:232]; arco = (np.abs(xx - cx) < 74) & (yy > 84) | (np.hypot((xx - cx) / 74, (yy - 88) / 44) < 1) & (yy <= 88); borda = nd.binary_dilation(arco, iterations=9) & ~arco; d[borda] = (112, 104, 108, 255); ang = (np.arctan2(yy - 88, xx - cx) * 9).astype(int); junt = borda & ((ang != np.roll(ang, 1, 1)) | ((yy > 88) & (yy % 15 == 0))); d[junt] = (62, 56, 66, 255); d[nd.binary_dilation(arco | borda) & ~(arco | borda)] = (40, 34, 44, 255); d[arco] = (18, 15, 22, 255); d[nd.binary_dilation(arco) & borda] = (40, 34, 44, 255); o = Image.fromarray(d)
    if not isinstance(aberto, int):   # revisita: folhas dobradas para os lados e a estrada com sol do outro lado
        v = np.array(o); rua = np.asarray(aberto)[..., :3].astype(float)[:132, :232]; rua = np.concatenate([rua[::-1][-44:], rua])[:176] if rua.shape[0] < 176 else rua[:176]; L = rua.mean(-1, keepdims=True); q = (rua * .55 + L * .45) * np.array((1.75, 1.56, 1.24)); q *= np.clip(.62 + (yy - 60) / 150, .62, 1.12)[..., None]; v[arco, :3] = np.clip(q[arco], 0, 246).astype(np.uint8); dt = nd.distance_transform_edt(arco); so = arco & (dt < 16) & (yy < 120); v[so, :3] = (v[so, :3] * (.42 + .58 * (dt[so] / 16))[:, None]).astype(np.uint8); o = Image.fromarray(v); p = tom(p, .8, (.9, .86, .88)); w2 = p.width // 2
        for f_, x in ((p.crop((0, 0, w2, p.height)), cx - w2), (p.crop((w2, 0, p.width, p.height)), cx + w2 - 26)): f_ = f_.resize((26, p.height), Image.NEAREST); o.alpha_composite(f_, (x, 176 - p.height))
        return dura(o)
    p = tom(p, .8, (.9, .86, .88)); o.alpha_composite(p, (cx - p.width // 2, 176 - p.height)); tb = A(5, 11, 15, 1, 1, 1); tb = tb.crop((0, 0, tb.width, tb.height))
    for x, y, r in ((30, 104, 8), (26, 124, -7), (34, 142, 4)): b = Image.new("RGBA", (168, 15)); q = np.zeros((15, 168, 4), np.uint8); rs = np.random.RandomState(x + y); q[1:14] = (118, 84, 62, 255); q[1:3] = (150, 112, 82, 255); q[12:14] = (74, 50, 42, 255); q[0] = q[14] = (34, 24, 26, 255); q[:, 0:2] = q[:, -2:] = (34, 24, 26, 255); [q.__setitem__((slice(rs.randint(4, 11), None, 20), slice(a_, a_ + rs.randint(8, 30))), (92, 64, 50, 255)) for a_ in rs.randint(4, 140, 9)]; q[6:8, 8:10] = q[6:8, -10:-8] = (190, 186, 190, 255); b = Image.fromarray(q).rotate(r, Image.NEAREST, True); o.alpha_composite(b, (x, y - b.height // 2 + 6))
    return dura(o)
IMG["portao"] = portao()
# objetos do segundo pacote, já na medida
for n, t, x, y, w, h, k in (("poste", 6, 0, 0, 1, 3, .7), ("poste2", 6, 3, 0, 1, 3, .7), ("posteA", 6, 7, 0, 1, 3, .7), ("posteQ", 6, 4, 0, 1, 3, .7), ("braseiro", 6, 10, 1.9, 1, 1.1, .9), ("brasa", 6, 8, 2, 1, 1, .9), ("caixao1", 6, 0, 3, 2, 1, .8), ("caixao2", 6, 0, 5, 2, 1, .8), ("caixaoP", 6, 2, 3.8, 1, 2.2, .72), ("caixaoA", 6, 4, 5, 2, 1, .8), ("maca", 6, 10, 4, 2, 1, .78), ("macaV", 6, 8, 5, 2, 1, .78), ("lencois", 6, 12, 3.5, 2, 1.4, .6), ("carroca", 6, 0, 12, 2, 2, 1.05), ("carrocaT", 6, 4, 12, 2, 2, 1.05), ("carrocaC", 6, 4, 14, 2, 2, 1.05), ("carrocaP", 6, 2, 14.2, 2, 1.8, 1.05), ("caixas", 6, 8, 12, 2, 2, .78), ("caixas2", 6, 10, 12, 2, 2, .78), ("carrinho", 6, 12, 12.3, 2, 1.6, .9), ("entulho", 6, 14, 12.5, 2, 1.5, .9), ("feno", 6, 14, 14, 2, 2, .7), ("barris1", 5, 14, 7, 1, 1, .72), ("barris2", 5, 15, 7, 1, 1, .72), ("barrilD", 5, 13, 7, 1, 1, .75), ("sacosM", 5, 4, 10, 2, 2, .62), ("rato", 5, 12, 14, 1, 1, .42), ("rato2", 5, 13, 14, 1, 1, .42),
 ("bancaQ1", 4, 0, 2, 2, 2, 1.0), ("bancaQ2", 4, 2, 2, 2, 2, 1.0), ("bancaQ3", 4, 4, 2, 2, 2, 1.0), ("bancaQ4", 4, 6, 2, 2, 2, 1.0), ("bancaV1", 4, 8, 2, 2, 2, 1.0), ("bancaV2", 4, 6, 12.2, 2, 1.4, 1.0), ("bancaV3", 4, 10, 12.2, 2, 1.4, 1.0), ("mesaQ", 4, 2, 4.5, 2, 1.5, .8), ("carrocaQ", 4, 8, 4, 2, 2, .95), ("cx_caixao", 4, 10, 8, 2, 2, 1.0), ("cx_caixao2", 4, 14, 8.2, 2, 1.8, 1.0), ("pocoT", 4, 12, 10, 2, 2, 1.0), ("tabuas", 4, 2, 10, 2, 2, .9), ("lixo1", 4, 10, 14, 1, 1, .8), ("lixo2", 4, 12, 14, 1, 1, .8), ("fogo", 4, 4, 14, 1, 1, .9),
 ("cercaA", 2, 8, 11, 2, 1, .78), ("cercaB", 2, 4, 10, 2, 1, .78), ("cercaQ", 2, 8, 8, 2, 1, .78), ("placa", 2, 0, 10, 2, 2, .62), ("coluna", 2, 8, 2, 1, 2, .9), ("arcoR", 2, 10, 4, 2, 2, 1), ("ruina1", 2, 12, 4, 2, 2, .95), ("bomba", 2, 8, 14, 2, 2, .74), ("moita1", 2, 6, 3, 1, 1, .7), ("moita2", 2, 7, 5, 1, 1, .7), ("moita3", 2, 4, 7, 1, 1, .7), ("galho1", 2, 4, 1, 2, 1, .7), ("seca1", 2, 2, 1, 1, 1, .6), ("seca2", 2, 4, 0, 1, 1, .6), ("seca3", 2, 1, 6, 1, 1, .6), ("seca4", 2, 1, 7, 1, 1, .6), ("arvoreS", 2, 2, 4, 2, 2, 1.25),
 ("lap1", 7, 12, 10, 1, 1, .86), ("lap2", 7, 14, 10, 1, 1, .86), ("lap3", 7, 12, 11, 1, 1, .86), ("lap4", 7, 12, 12, 1, 1, .86), ("lap5", 7, 14, 12, 1, 1, .86), ("lap6", 7, 8, 13, 1, 1, .86), ("cruz1", 7, 15, 10, 1, 1, .86), ("cruz2", 7, 11, 12, 1, 1, .86), ("cruz3", 7, 11, 13, 1, 1, .86), ("cruz4", 7, 12, 13, 1, 1, .86)): peca(n, B(t, x, y, w, h, k, 0 if n in ("maca", "macaV", "lencois", "caixaoA", "bancaQ1", "bancaQ4") else 1))
for n, t, x, y, w, h, k in (("tenda1", 1, 0, 8, 2, 2, .5), ("tenda2", 1, 2, 8, 2, 2, .5), ("estandarte", 1, 6, 8, 2, 2, .42), ("poco", 5, 8, 2, 2, 2, .42), ("barricada", 1, 2, 14, 2, 2, .38), ("arv1", 5, 12, 2, 2, 2, .62), ("arv2", 5, 14, 2, 2, 2, .62), ("arv3", 5, 10, 6, 2, 2, .62), ("arv4", 5, 14, 0, 2, 2, .62), ("arvC", 5, 12, 0, 2, 2, .5), ("corda", 4, 12, 2, 1, 1, .24), ("caixaC", 4, 12, 10, 2, 2, .25), ("caixaG", 4, 10, 10, 2, 2, .25), ("barrilA", 5, 0, 12, 1, 1, .27), ("barrilB", 5, 1, 12, 1, 1, .27), ("barrilX", 5, 3, 12, 1, 1, .27), ("banco", 5, 4, 12, 2, 1, .28), ("fardo", 5, 8, 14, 2, 1, .32), ("sacoA", 4, 6, 0, 1, 1, .24), ("sacoB", 4, 7, 1, 1, 1, .24), ("pas", 1, 7, 14, 1, 1, .2), ("lanterna", 4, 15, 6, 1, 2, .16), ("varalC", 1, 14, 0, 2, 1.2, .5)): peca(n, A(t, x, y, w, h, k, 2 if n in ("tenda1", "tenda2", "estandarte") else 1))
for i, x in enumerate((2, 4, 6)): peca(f"tapume{i}", B(5, x, 8, 2, 2, .9), .7, (.72, .68, .72))
# ── cenário ──
O, SOL, LUZ = [], [], []
FUNDO = {"poste": (.0, 7), "braseiro": (.7, 9), "moita1": None, "moita2": None, "moita3": None, "rato": None, "rato2": None, "corda": None, "arvoreS": (.24, 9), "arv1": (.24, 10), "arv2": (.24, 10), "arv3": (.24, 10), "arv4": (.24, 10), "arvC": (.24, 8), "tenda1": (.94, 26), "tenda2": (.94, 26), "poco": (.8, 24), "pocoT": (.6, 22), "estandarte": (.16, 7), "pas": None, "lixo1": None, "lixo2": None, "galho1": None}
def poe(n, x, y, f=0, s=1, some=None):
    im = IMG[n]; O.append([n, round(x * G), round(y * G), f, some if some is not None else int(im.height > 62)])
    if not s or n.startswith("seca"): return
    if n[:3] in ("cas", "tor", "cap", "sol", "bot", "arm", "loj"): SOL.append([round(x * G - im.width / 2) + 6, round(y * G - min(im.height * .55, 118)), im.width - 12, round(min(im.height * .55, 118))]); return
    if n.startswith("poste"): SOL.append([round(x * G) - 7, round(y * G) - 8, 14, 8]); return
    if n.startswith("banca"): SOL.append([round(x * G - im.width * .45), round(y * G - 26), round(im.width * .9), 24]); return
    c = FUNDO.get(n, (.84, 12)); 
    if c: w = max(10, round(im.width * c[0])); SOL.append([round(x * G - w / 2), round(y * G) - c[1], w, c[1]])
def luz(x, y, r, c=0xffa050): LUZ.append([round(x * G), round(y * G), r, c])
def poste(x, y, n="poste"): poe(n, x, y); luz(x, y - 1.62, 210, 0xffb468)
def fogo(x, y): poe("braseiro", x, y); luz(x, y - .5, 220, 0xff8a40)
YM = 8.2; RX = 17.0                                                             # muralha ao norte; o eixo da rua do portão
pw = IMG["portao"].width
for i in range(9):
    for s in (-1, 1):
        x = RX * G + s * (pw / 2 + 164 + i * 328 - 2)
        if -190 < x < PW + 330: O.append(["muro", round(x), round(YM * G), int(i % 2), 0])
O.append(["portao", round(RX * G), round(YM * G), 0, 0]); SOL.append([0, 0, PW, round(YM * G) - 8])
# 1 · Portão da Quarentena
for n, x, y, f in (("barricada", 14.9, 10.3, 0), ("barricada", 19.2, 10.5, 1), ("tenda1", 4.2, 12.2, 0), ("tenda2", 8.0, 12.0, 0), ("estandarte", 11.0, 10.6, 0), ("maca", 3.4, 13.6, 0), ("maca", 5.6, 13.9, 1), ("macaV", 9.3, 13.4, 0), ("lencois", 1.5, 11.3, 0), ("barrilA", 10.0, 11.9, 0), ("barrilX", 10.6, 12.3, 0), ("carrocaT", 22.6, 11.4, 0), ("cx_caixao", 26.2, 11.2, 0), ("caixao1", 24.6, 13.2, 0), ("caixao2", 27.0, 13.5, 0), ("caixaoP", 29.0, 8.62, 0), ("caixaoP", 29.9, 8.62, 0), ("caixas2", 30.9, 11.5, 0), ("feno", 1.8, 15.4, 0), ("carroca", 5.0, 16.3, 1), ("sacoA", 7.0, 15.9, 0), ("sacoB", 7.6, 16.1, 0), ("placa", 20.9, 13.8, 0), ("entulho", 31.8, 14.3, 0)): poe(n, x, y, f)
fogo(13.3, 11.4); fogo(20.8, 11.3); poste(12.6, 15.6, "poste"); poste(21.6, 16.6, "poste2")
# 2 · Rua das Portas Marcadas
F1 = 22.4
for n, x in (("casaP1", 2.1), ("casaE1", 5.9), ("casaP7", 9.6), ("casaL1", 13.3), ("casaP4", 21.2), ("casaP2", 25.0), ("casaE2", 28.7)): poe(n, x, F1)
poe("torre", 34.4, 24.2, some=1)
for n, x, y, f in (("caixaoA", 7.9, 23.3, 0), ("maca", 11.4, 23.1, 0), ("lixo1", 4.0, 22.9, 0), ("caixao1", 23.2, 23.2, 0), ("barrilB", 27.0, 22.8, 0), ("barrilX", 15.3, 22.7, 0), ("carrocaP", 2.6, 26.9, 0), ("cx_caixao2", 12.6, 27.1, 0), ("carrinho", 24.3, 27.0, 0), ("banco", 30.9, 23.4, 0), ("lixo2", 20.0, 26.9, 0), ("sacosM", 6.4, 27.0, 0), ("estandarte", 37.3, 24.5, 0)): poe(n, x, y, f)
for x, y, n in ((3.9, 24.0, "poste"), (11.6, 24.2, "posteA"), (19.3, 24.0, "poste2"), (26.8, 24.1, "poste"), (9.2, 27.3, "poste2"), (30.6, 27.1, "poste")): poste(x, y, n) if n != "posteA" else poe(n, x, y)
# 3 · Cemitério da Colina
for n, x, y, f in (("capela", 45.6, 14.0, 0), ("casebre", 52.6, 13.6, 0), ("arv1", 40.0, 11.8, 0), ("arv2", 49.2, 11.0, 1), ("arvC", 54.6, 17.2, 0), ("arv3", 38.4, 20.2, 0), ("arv4", 50.6, 23.8, 1), ("arvoreS", 42.0, 24.6, 0), ("carrinho", 50.6, 14.9, 1), ("pas", 49.9, 14.6, 0), ("caixao2", 48.4, 15.4, 0), ("caixaoP", 54.6, 13.5, 0), ("coluna", 39.2, 25.0, 0), ("coluna", 41.1, 25.9, 0) if 0 else ("ruina1", 54.2, 25.6, 0)): poe(n, x, y, f)
r = np.random.RandomState(8); LAP = ["lap1", "lap2", "lap3", "lap4", "lap5", "lap6", "cruz1", "cruz2", "cruz3", "cruz4"]; COVAS = []
for j, y in enumerate((17.2, 19.4, 21.6, 23.8)):
    for i in range(9):
        x = 40.2 + i * 1.72 + (.5 if j % 2 else 0)
        if abs(x - 45.6) < 1.05 or x > 54.4 or (x > 48.9 and j == 3) or (x < 42.9 and j == 3) or (x < 39.6 and j == 1): continue
        if r.rand() < .24 and y > 18: COVAS.append([x, y + .1]); continue
        poe(LAP[r.randint(10)], x + r.uniform(-.1, .1), y + r.uniform(-.12, .12), r.randint(2))
fogo(43.4, 15.2); fogo(47.8, 15.0); poste(38.6, 15.4, "poste2"); luz(45.6, 13.3, 190, 0x9ad8ff)
for i in range(11):                                                             # cerca entre a colina e a rua, com a passagem ao centro
    x = 38.4 + i * 1.62
    if abs(x - 45.6) > 1.3: poe("cercaA" if i % 3 else "cercaQ", x, 26.9, i % 2)
# 4 · Mercado Fechado
F2 = 33.0
for n, x in (("casaN1", 2.2), ("casaP9", 5.9), ("casaN5", 9.6), ("casaN7", 13.2), ("botica", 24.2), ("loja1", 29.6), ("casaN3", 33.3)): poe(n, x, F2)
poe("solar", 43.4, 33.9); poe("casaN2", 49.4, 33.1); poe("casaP6", 53.2, 33.1)
for n, x, y, f in (("poco", 28.0, 38.6, 0), ("bancaQ1", 22.2, 37.6, 0), ("bancaQ2", 22.4, 41.0, 0), ("bancaQ3", 33.6, 37.2, 0), ("bancaQ4", 34.0, 40.8, 0), ("bancaV1", 38.0, 38.2, 0), ("bancaV2", 38.4, 41.2, 0), ("mesaQ", 30.9, 41.6, 0), ("carrocaQ", 26.0, 42.2, 0), ("caixas", 36.0, 34.6, 0), ("barrilA", 27.5, 33.5, 0), ("barrilB", 31.5, 33.5, 0), ("sacosM", 20.8, 34.0, 0), ("bomba", 46.8, 36.2, 0), ("banco", 30.6, 36.4, 0), ("carrocaC", 47.6, 41.3, 0), ("caixaG", 50.2, 34.0, 0), ("caixaC", 50.9, 34.4, 0), ("carroca", 4.6, 41.2, 0), ("bancaV3", 9.6, 37.4, 0), ("lixo1", 11.6, 40.9, 0), ("feno", 13.6, 41.3, 0), ("maca", 2.4, 34.3, 0), ("caixao1", 7.6, 34.0, 0), ("arv4", 52.6, 39.9, 0), ("arv2", 1.6, 39.4, 1), ("entulho", 54.0, 42.1, 0)): poe(n, x, y, f)
for x, y, n in ((19.4, 36.2, "poste"), (31.2, 38.4, "poste2"), (25.2, 38.6, "poste"), (40.4, 35.2, "poste"), (46.2, 39.9, "poste2"), (11.8, 35.0, "poste2"), (5.6, 37.7, "posteA"), (36.4, 42.3, "poste")): poste(x, y, n) if n != "posteA" else poe(n, x, y)
luz(24.2, 31.6, 250, 0xffb060); luz(21.6, 31.9, 150, 0xb0e090); luz(43.4, 32.5, 170, 0xffb060)
# 5 · casas do cais
F3 = 47.6
for n, x in (("armazem1", 2.3), ("casaE3", 6.0), ("casaN4", 9.7), ("casaP3", 13.3), ("casaE4", 22.4), ("casaP8", 26.1), ("casaN6", 29.8), ("armazem2", 39.2), ("casaP10", 42.9), ("casaL2", 46.8), ("armazem1", 50.7), ("casaP5", 54.3)): poe(n, x, F3)
# 6 · Cais Velho
YA = 54.2                                                                       # linha da água; o navio encosta à direita
for n, x, y, f in (("caixas", 3.0, 49.7, 0), ("caixas2", 5.8, 49.5, 0), ("barrilA", 7.4, 48.9, 0), ("barrilB", 8.0, 49.2, 0), ("corda", 8.8, 49.4, 0), ("carrocaP", 15.6, 50.0, 0), ("carrinho", 19.6, 51.8, 1), ("caixaC", 29.4, 49.0, 0), ("caixaG", 30.2, 49.4, 0), ("barrilD", 31.4, 49.1, 0), ("carrocaC", 36.6, 49.9, 0), ("caixas2", 47.4, 49.6, 0), ("caixaC", 49.2, 49.3, 0), ("caixas", 53.6, 50.0, 0), ("corda", 33.6, 53.4, 0), ("corda", 50.6, 53.3, 0), ("corda", 23.0, 53.3, 0), ("sacosM", 26.0, 49.6, 0), ("lixo1", 21.0, 49.0, 0), ("barrilX", 44.6, 48.8, 0)): poe(n, x, y, f)
for x, y, n in ((1.4, 52.9, "poste2"), (17.2, 49.2, "poste"), (24.9, 53.2, "poste"), (33.2, 50.2, "poste2"), (41.0, 50.0, "poste"), (52.0, 52.9, "poste")): poste(x, y, n)
fogo(6.6, 52.6); fogo(13.6, 52.6)
BECO = {F1: (.3, 4.0, 7.75, 11.4, 23.1, 26.9), F2: (.35, 4.1, 7.75, 11.45, 27.7, 31.6, 47.5, 51.3, 55.2), F3: (.3, 4.15, 7.85, 11.5, 24.25, 27.95, 41.05, 44.8, 48.75, 52.5)}
for F_, L_ in BECO.items():
    for i, x in enumerate(L_): poe(f"tapume{i % 3}", x, F_ - .16, i % 2, s=0, some=0)
for n, x, y, f in (("cercaB", 6.2, 18.4, 0), ("cercaB", 7.8, 18.4, 1), ("cercaQ", 9.4, 18.4, 0), ("varalC", 3.0, 18.6, 0), ("arv3", 12.4, 19.2, 0), ("galho1", 24.0, 17.6, 0), ("caixas", 24.8, 18.8, 0), ("arv1", 29.4, 18.2, 1), ("cercaA", 31.8, 17.2, 0), ("cercaA", 33.4, 17.2, 1), ("carrocaP", 34.9, 11.4, 1), ("caixaG", 33.6, 10.0, 0), ("caixao1", 33.2, 12.6, 0), ("cercaB", 2.0, 29.2, 0), ("cercaB", 3.6, 29.2, 1), ("moita2", 4.9, 29.4, 0), ("arvoreS", 11.6, 29.5, 0), ("lenha", 0, 0, 0) if 0 else ("sacosM", 8.2, 29.4, 0), ("cercaA", 22.0, 29.2, 0), ("moita1", 30.9, 29.4, 0), ("cercaA", 29.6, 29.3, 1), ("arvoreS", 48.8, 30.4, 1), ("cercaB", 52.0, 29.6, 0), ("cercaB", 53.6, 29.6, 1), ("moita2", 50.6, 29.8, 0), ("cercaQ", 7.4, 39.6, 0), ("cercaB", 9.0, 39.6, 0), ("caixas2", 6.8, 42.6, 0), ("moita1", 3.0, 42.6, 0), ("barrilX", 10.6, 42.3, 0), ("tabuas", 45.2, 42.3, 0), ("cercaA", 50.0, 38.0, 0), ("cercaQ", 51.6, 38.0, 1), ("moita2", 42.6, 42.8, 0), ("arvoreS", 25.0, 43.6, 0) if 0 else ("moita1", 54.8, 37.0, 0), ("ruina1", 40.6, 29.7, 0)): poe(n, x, y, f)
r = np.random.RandomState(23); SECA = ["seca1", "seca2", "seca3", "seca4"]
for _ in range(900):
    x, y = r.uniform(.5, 55.5), r.uniform(9.0, 45.6); col = x > 37.4 and y < 26.6
    if not col and (abs(x - 17) < 2.9 or 21.9 < y < 27.4 or 32.4 < y < 37.4 or (19 < x < 42.8 and 32 < y < 43.6) or (abs(x - 35.2) < 2.6 and y > 25) or y > 45 or (43.9 < x < 47.3 and y > 26)) or col and abs(x - 45.6) < 1.5: continue
    if any(abs(o[1] / G - x) < .9 and -.3 < o[2] / G - y < 1.0 for o in O) or any(abs(c_[0] - x + .3) < 1.2 and abs(c_[1] - y) < 1.1 for c_ in COVAS) or sum(o[0].startswith("seca") for o in O) > 190: continue
    poe(SECA[r.randint(4)], x, y, r.randint(2), s=0, some=0)
# ── chão ──
yy, xx = np.mgrid[0:PH, 0:PW]; rng = np.random.default_rng(17); X_, Y_ = xx / G, yy / G
def ru(s, h=PH, w=PW): return nd.zoom(rng.random((h // s + 3, w // s + 3)), s, order=3)[:h, :w] - .5
n1, n2, n3 = ru(12), ru(40), ru(128); on = n1 * 1.1 + n2 * .9
def costura(src, h, w, t=64, o=16, sem=3):                                      # tecido novo a partir do piso do pacote: remendos costurados pelo caminho de menor diferença, sem ladrilho repetido à vista
    src = src.astype(np.float32); rs = np.random.RandomState(sem); st = t - o; R_ = np.zeros((h + t, w + t, 3), np.float32); sh, sw = src.shape[:2]; C_ = [(rs.randint(0, sh - t + 1), rs.randint(0, sw - t + 1)) for _ in range(420)]; BL = np.stack([src[a:a + t, b:b + t] for a, b in C_]); FL = np.concatenate([BL, BL[:, :, ::-1]]); m0 = FL[:, ::3, ::3]
    def corte(e):                                                               # caminho mínimo de cima para baixo
        d = e.copy()
        for i in range(1, d.shape[0]): a = np.pad(d[i - 1], 1, constant_values=1e18); d[i] += np.minimum(np.minimum(a[:-2], a[1:-1]), a[2:])
        k = int(d[-1].argmin()); m = np.zeros(d.shape, bool); 
        for i in range(d.shape[0] - 1, -1, -1):
            m[i, k:] = True
            if i: lo = max(0, k - 1); k = lo + int(d[i - 1][lo:k + 2].argmin())
        return m
    for y in range(0, h, st):
        for x in range(0, w, st):
            v = R_[y:y + t, x:x + t]
            if x or y:
                mk = np.zeros((t, t), np.float32); 
                if x: mk[:, :o] = 1
                if y: mk[:o] = 1
                e = (((m0 - v[None, ::3, ::3]) ** 2).sum(3) * mk[None, ::3, ::3]).sum((1, 2)); k = rs.choice(np.argsort(e)[:3]); b = FL[k]; M_ = np.ones((t, t), bool)
                if x: M_[:, :o] &= corte(((b[:, :o] - v[:, :o]) ** 2).sum(2))
                if y: M_[:o] &= corte(((b[:o] - v[:o]) ** 2).sum(2).T).T
                v[M_] = b[M_]
            else: v[:] = FL[rs.randint(len(FL))]
    return R_[:h, :w]
def liso(a, s=40): a = a.astype(np.float32); return a - nd.gaussian_filter(a, (s, s, 0)) + a.mean((0, 1))
c3 = np.array(abre(PB + "tile-B-03.png").convert("RGB")); a2 = np.array(Image.open(PA + "Tile_A2 (2).png").convert("RGB")); a21 = np.array(Image.open(PA + "Tile_A2-1 (2).png").convert("RGB")); a5 = np.array(abre(PA + "2048-tile-B-05.png").convert("RGB").resize((768, 768), Image.LANCZOS))
def tile(a, n=3): return np.tile(a, (n, n, 1))
def tx(src, sat, mul, sem, t=64, o=16, y0=None, y1=None):
    if y0 is not None: q = np.zeros((PH, PW, 3), np.float32); q[y0:y1] = costura(src, y1 - y0, PW, t, o, sem); g = q.mean(2, keepdims=True); return (g + (q - g) * sat) * np.array(mul)      # faixa inteira, sem espelhar
    q = costura(src, 1152, 1152, t, o, sem); q = np.concatenate([q, q[:, ::-1]], 1); q = np.concatenate([q, q[::-1]], 0)[:PH, :PW] if PH <= 2304 else np.concatenate([q, q[::-1], q], 0)[:PH]; q = np.concatenate([q, q[:, ::-1]], 1)[:, 90:90 + PW] if q.shape[1] < PW + 90 else q[:, :PW]; g = q.mean(2, keepdims=True); return (g + (q - g) * sat) * np.array(mul)
CAL = tx(liso(c3[0:192, 0:192]), .55, (.80, .80, .90), 3, 64, 16, 384, 2450); PRA = tx(liso(c3[500:690, 98:190]), .5, (.78, .79, .90), 5, 60, 16, 1580, 2100); laj = np.array(abre(PA + "2048-tile-B-05.png").convert("RGB").crop((26, 1306, 232, 1510)).resize((134, 132), Image.LANCZOS)); LAJ = tx(liso(laj, 30), .35, (.74, .78, .88), 7, 56, 18, 2300, 2620); TER = tx(liso(a5[486:572, 102:284]), .55, (.62, .62, .68), 9, 60); GRA = tx(liso(a21[52:140, 4:92]), .30, (.56, .60, .60), 11, 40, 14)
LU = (1 + n3 * .22 + n2 * .10)[..., None]
def junta(Ab, Bb, m):                                                           # calçamento termina pedra por pedra
    g = Bb.mean(2); loc = nd.gaussian_filter(g, 9); pe = nd.binary_opening(g > loc * .9, np.ones((3, 3))); l, k = nd.label(pe); ix = np.arange(1, k + 1); fr = nd.mean(m.astype(float), l, ix); ar = nd.sum(pe, l, ix); ok = np.zeros(k + 1, bool); ok[1:] = (fr > .55) & (ar > 10)
    q = ok[l]; c = nd.binary_closing(q, np.ones((3, 3)), iterations=3) | q; c = nd.binary_fill_holes(c) & (nd.binary_dilation(q, iterations=2) | nd.binary_erosion(m, iterations=14)); b = nd.binary_dilation(c) & ~c; o = np.where(c[..., None], Bb, Ab); o[b] *= .6; s = nd.shift(c, (2, 2), order=0, cval=0) & ~c & ~b; o[s] *= .84; return o, c
def faixa(y, a): return np.abs(Y_ - y) + on * .8 < a
def eixo(x, a): return np.abs(X_ - x) + on * .8 < a
mor = (X_ > 36.6 + on * 1.6) & (Y_ < 27.4 + on * .7); M = np.where(mor[..., None], GRA, TER); gt = (n2 + n3 * .8 + n1 * .35 + (rng.random((PH, PW)) - .5) * .05 > .27) & ~mor; M = np.where((gt & (n1 > -.25))[..., None], GRA, M)
rua = (eixo(RX, 2.1) & (Y_ > 8) & (Y_ < 49)) | (faixa(24.7, 2.1) & (X_ < 37.2)) | (np.hypot((X_ - 17) / 1.5, Y_ - 11.6) + on < 3.3) | (faixa(35.1, 1.9) & (X_ < 41)) | (faixa(49.9, 2.6)) | (eixo(35.2, 1.9) & (Y_ > 26) & (Y_ < 50)) | (faixa(35.3, 1.7) & (X_ > 38)) | (np.abs(X_ - 45.6) + on * .7 < .95) & (Y_ > 14) & (Y_ < 34)
M, C1 = junta(M, CAL, rua); pr = (X_ > 19.2 + on) & (X_ < 42.2 + on) & (Y_ > 33.4) & (Y_ < 43.0 + on); M, C2 = junta(M, PRA, pr); ca = (Y_ > 48.7 + on * .9) & (Y_ < YA); M, C3 = junta(M, LAJ, ca); PV = C1 | C2 | C3
f = np.clip((n2 + .04) * 1.5 + n1 * .25, 0, .42) * PV * (Y_ < 52.5); M = M * (1 - f[..., None]) + TER * f[..., None]; M *= LU
# trilhas de terra pisada na colina, covas abertas e montes
tr = (np.abs(X_ - 45.6) + n1 * .7 < .8) & (Y_ > 13.6) & (Y_ < 27.6) | (np.abs(Y_ - 15.8) + n1 * .7 < .6) & (X_ > 38) & (X_ < 53.6); k_ = nd.gaussian_filter((tr & mor).astype(float), 3)[..., None] * (1 - C1[..., None]); M = M * (1 - k_ * .85) + TER * LU * .95 * k_ * .85
for x, y in COVAS:
    cx, cy = round(x * G), round(y * G); ry, rx = np.ogrid[-30:32, -26:27]; S = np.s_[cy - 30:cy + 32, cx - 26:cx + 27]; n = n1[S] * 5; bor = (np.abs(rx) < 19 + n) & (ry > -25 + n) & (ry < 27 + n); bur = (np.abs(rx) < 12 + n * .3) & (ry > -19) & (ry < 20); M[S][bor] = (TER[S] * .86)[bor]; M[S][bur] = (TER[S] * np.clip(.12 + (ry + 19) / 39 * .26, 0, .5)[:, :, None] if 0 else TER[S] * np.broadcast_to((.10 + (ry + 19) / 39 * .25)[..., None], TER[S].shape))[bur]; bb = bur & (ry < -12); M[S][bb] = (TER[S] * .46)[bb]; M[S][nd.binary_dilation(bur) & ~bur] *= .55; SOL.append([cx - 11, cy - 17, 22, 34])
    mx = cx + 30; mm = np.hypot((xx[cy - 20:cy + 24, mx - 14:mx + 16] - mx) / 12, (yy[cy - 20:cy + 24, mx - 14:mx + 16] - cy) / 19) + n1[cy - 20:cy + 24, mx - 14:mx + 16] * .5 < 1; sm = np.linspace(1.35, .72, 44)[:, None, None]; z = M[cy - 20:cy + 24, mx - 14:mx + 16]; z[mm] = (TER[cy - 20:cy + 24, mx - 14:mx + 16] * sm)[mm]; z[nd.binary_dilation(mm) & ~mm] *= .62
# cruzes de cal e manchas de água: poças com espelho vivo
pc = np.zeros((PH, PW), bool); rs = np.random.RandomState(4)
for _ in range(120):
    x, y = rs.uniform(1, W - 1), rs.uniform(9.4, 52.6)
    if (X_[0, int(x * G)] > 37 and y < 27): continue
    w_, h_ = rs.uniform(22, 52), rs.uniform(8, 17); x0, y0 = int(x * G), int(y * G); S = np.s_[max(0, y0 - 26):y0 + 26, max(0, x0 - 64):x0 + 64]; pc[S] |= np.hypot((xx[S] - x0) / w_, (yy[S] - y0) / h_) + n1[S] * .9 < .92
solt = np.zeros((PH, PW), bool)
for x, y, w, h in SOL: solt[max(0, y - 4):y + h + 6, max(0, x - 6):x + w + 6] = True
pc &= ~solt & (Y_ > 8.8) & (Y_ < 53.2); pc = nd.binary_opening(pc, iterations=2); ceu = np.array((58, 72, 96)); M = np.where(pc[..., None], M * .42 + ceu * .42, M); bp = nd.binary_dilation(pc, iterations=2) & ~pc; M[bp] *= .74; br = pc & ~nd.shift(pc, (1, 0), order=0, cval=0); M[br] = M[br] * .5 + np.array((150, 168, 196)) * .5
# água do porto, muro do cais com pedras, limo e escadas de ferro
mar = np.concatenate([np.array(Image.open(f"{NAV}/sea{i}.png").convert("RGB")) for i in range(4)], 1); mar = np.concatenate([mar, np.roll(mar, 47, 1), np.roll(mar[:, ::-1], 71, 1)], 0).astype(float); ya = round(YA * G); MA = np.tile(mar, (PH // 96 + 1, PW // 128 + 1, 1))[:PH, :PW]; g = MA.mean(2, keepdims=True); MA = (g + (MA - g) * .42) * np.array((.40, .50, .60)); MA *= (1 + n3 * .35 + n2 * .1)[..., None]; AG = yy >= ya + 34; M[AG] = MA[AG]
mc = np.array(Image.open(PA + "Auto-tile-A4-walls-2.png").convert("RGB"))[144:240, 288:384].astype(float); mc = np.concatenate([mc, mc[:, ::-1]], 1); mc = np.tile(mc, (1, PW // 192 + 1, 1))[26:60, :PW]; g = mc.mean(2, keepdims=True); M[ya:ya + 34] = (g + (mc - g) * .5) * np.array((.52, .56, .62)) * np.linspace(1.0, .55, 34)[:, None, None]
M[ya - 9:ya] = M[ya - 9:ya] * .55 + np.array((150, 152, 164)) * .5; M[ya - 9:ya, ::58] *= .55; M[ya - 10:ya - 9] *= .5; M[ya:ya + 2] *= .4; M[ya + 34:ya + 40] *= np.linspace(.5, .95, 6)[:, None, None]; es = (n1[ya + 34:ya + 40] > .02); M[ya + 34:ya + 40][es & (np.arange(6)[:, None] < 3)] = (150, 168, 180)
def pier(x0, x1, y1):                                                           # píer de madeira: tábuas atravessadas, estacas e sombra na água
    pl = np.array(Image.open(PA + "Auto-tile-A4-Walls-1.png").convert("RGB"))[48:144, 192:288].astype(float); w = x1 - x0; h = y1 - ya + 9; p = np.tile(pl, (h // 96 + 1, w // 96 + 1, 1))[:h, :w] * np.array((.62, .58, .62)); M[y1:y1 + 14, x0:x1] = (38, 28, 34); M[ya - 9:y1, x0:x1] = p; M[ya - 9:y1, x0:x0 + 5] *= 1.25; M[ya - 9:y1, x1 - 5:x1] *= .7; M[ya + 30:y1 + 26, x1:x1 + 16] *= .55; M[y1 + 14:y1 + 30, x0 + 4:x1 + 12] *= .6; AG[ya:y1 + 14, x0:x1] = False
pier(round(24.9 * G), round(27.5 * G), round(60.2 * G)); pier(round(19.6 * G), round(32.8 * G), round(57.4 * G)) if 0 else None
for x, y in ((25.0, 56.6), (27.4, 56.6), (25.0, 60.3), (27.4, 60.3)):
    cx, cy = round(x * G), round(y * G); e = np.zeros((34, 12, 4), np.uint8); e[:, 1:11] = (92, 68, 58, 255); e[:, 1:4] = (122, 92, 74, 255); e[:, 9:11] = (60, 42, 42, 255); e[0:5, 1:11] = (146, 116, 92, 255); e[:, 0] = e[:, 11] = (28, 20, 26, 255); e[0, :] = e[-1, :] = (28, 20, 26, 255); IMG["estaca"] = Image.fromarray(e); O.append(["estaca", cx, cy, 0, 0])
# navio sem bandeira: convés que se pisa, casco, mastros sem bandeira e cabine; peças da missão do Capitão Scarps, escurecidas
NT = lambda n: np.array(Image.open(f"{NAV}/{n}.png").convert("RGBA")); nx0, nx1, ny0, ny1 = round(34.2 * G), round(52.6 * G), ya + 52, ya + 228; lar = nx1 - nx0
def esq(x): u = np.clip((x - nx0) / lar, 0, 1); pop = np.clip((.07 - u) / .07, 0, 1) ** 2; pro = np.clip((u - .70) / .30, 0, 1) ** 1.9; return ny0 + 20 * pop + 84 * pro, ny1 - 24 * pop - 84 * pro
ub = np.arange(nx0, nx1); e0, e1 = esq(ub); E0 = np.zeros(PW); E1 = np.zeros(PW); E0[nx0:nx1], E1[nx0:nx1] = e0, e1; conv = (xx >= nx0) & (xx < nx1) & (yy >= E0) & (yy < E1); casco = (xx >= nx0) & (xx < nx1) & (yy >= E1) & (yy < E1 + 62 - 30 * np.clip((X_ * G - nx0) / lar - .8, 0, 1) * 2)
ton = lambda a, s, m: (lambda q: (q.mean(2, keepdims=True) + (q - q.mean(2, keepdims=True)) * s) * np.array(m))(a[..., :3].astype(float)); dk = np.tile(ton(NT("deck"), .55, (.50, .46, .52)), (PH // 32 + 1, PW // 32 + 1, 1))[:PH, :PW]; hu = np.tile(ton(NT("hull"), .5, (.36, .32, .40)), (PH // 32 + 1, PW // 64 + 1, 1))[:PH, :PW]
sb = nd.shift(conv | casco, (20, 14), order=0, cval=0) & AG; M[sb] *= .55; M[conv] = (dk * (1 + n2 * .3)[..., None])[conv]; M[casco] = hu[casco]; AG &= ~(conv | casco); d_ = E1[None, :]; M[casco & (yy < d_ + 5)] = (38, 28, 34); M[casco & (yy > d_ + 30) & (yy < d_ + 34)] = (88, 70, 62); nv = conv | casco; M[nd.binary_dilation(nv, iterations=2) & ~nv] = (16, 12, 20); 
for i in range(7): px, py = nx0 + 74 + i * 84, 0; pt = NT("port"); py = int(E1[px]) + 8; z = M[py:py + 28, px:px + 28]; q = np.array(Image.fromarray(pt).resize((28, 28), 0)); q = q[..., :3] * np.array((.45, .42, .5)); z[:] = q if py < PH - 30 else z
for x in range(nx0 + 4, nx1 - 6, 2):                                            # amurada de trás: altura de peito, com balaústres
    y = int(E0[x]); M[y - 26:y + 2, x:x + 2] = (54, 40, 42); M[y - 26:y - 20, x:x + 2] = (110, 84, 70); M[y - 20:y - 18, x:x + 2] = (30, 22, 28)
    if (x - nx0) // 2 % 16 == 0: M[y - 20:y + 2, x:x + 2] = (92, 70, 62)
M[conv & (yy < E0[None, :] + 12)] *= .62
bm = np.zeros((40, lar, 4), np.uint8); am = Image.new("RGBA", (lar, 118)); q = np.zeros((118, lar, 4), np.uint8)
for x in range(4, lar - 4): y = int(E1[nx0 + x]) - (ny1 - 90) - 30; q[y:y + 30, x] = (62, 46, 46, 255); q[y:y + 6, x] = (118, 92, 76, 255); q[y + 6:y + 8, x] = (30, 22, 28, 255); q[y + 29:y + 31, x] = (20, 14, 22, 255); q[y, x] = (24, 18, 24, 255); (x // 2 % 20 == 0) and q.__setitem__((slice(y + 8, y + 29), x), (92, 70, 62, 255))
IMG["amurada"] = Image.fromarray(q); O.append(["amurada", nx0 + lar // 2, ny1 - 90 + 118, 0, 0])
ms = Image.fromarray(NT("mastside")); ms = tom(ms, .5, (.58, .54, .60)); IMG["mastro"] = ms.crop((0, 90, 72, 600)).resize((58, 410), Image.LANCZOS); IMG["mastro"] = dura(IMG["mastro"])
for x in (nx0 + 300, nx0 + 560): O.append(["mastro", x, ny0 + 92, 0, 1]); SOL.append([x - 2, ny0 + 78, 26, 14])
for n, k in (("cabinfront", 1.0), ("hatchopen", .9), ("barrels", .62), ("crates", .8), ("coil", .7), ("cannon", .8), ("wheel", .72)): IMG["nv_" + n] = tom(esc(Image.fromarray(NT(n)), k), .55, (.66, .60, .66))
cb = IMG["nv_cabinfront"]; cab = Image.new("RGBA", (192, 150)); te = np.tile(ton(NT("wall")[20:84, 10:140], .5, (.40, .36, .44)), (2, 2, 1))[:92, :192].astype(np.uint8); cab.paste(Image.fromarray(te).convert("RGBA"), (0, 0)); a = np.array(cab); a[88:92] = (24, 18, 24, 255); a[0:2, :192] = (24, 18, 24, 255); a[:92, :2] = a[:92, 190:] = (24, 18, 24, 255); a[2:6, 2:190] = (112, 88, 74, 255); a[82:88, 2:190] = (100, 78, 68, 255); cab = Image.fromarray(a); cab = cab.crop((0, 0, 192, 92)); c_ = Image.new("RGBA", (192, 156)); c_.paste(cab, (0, 0)); c_.paste(cb, (0, 92), cb); IMG["nv_cabine"] = dura(c_)
O.append(["nv_cabine", nx0 + 118, ny0 + 92, 0, 1]); SOL.append([nx0 + 22, ny0 + 2, 192, 90])
for n, x, y in (("nv_barrels", 440, 46), ("nv_crates", 480, 42), ("nv_coil", 690, 118), ("nv_wheel", 250, 120), ("nv_cannon", 500, 152), ("nv_cannon", 640, 138)): X = nx0 + x; Yv = ny0 + y; O.append([n, X, Yv, 0, 0]); w = IMG[n].width; SOL.append([round(X - w * .42), Yv - 12, round(w * .84), 12])
ESC = [nx0 + 380, ny0 + 118]; hp = IMG["nv_hatchopen"]; z = np.array(hp); M[ESC[1] - 28:ESC[1] - 28 + z.shape[0], ESC[0] - 28:ESC[0] - 28 + z.shape[1]][z[..., 3] > 0] = z[..., :3][z[..., 3] > 0]
gp0, gp1 = nx0 + 330, nx0 + 392; gy0, gy1 = ya - 14, ny0 + 8; gw = np.tile(np.array(Image.open(PA + "Auto-tile-A4-Walls-1.png").convert("RGB"))[48:144, 96:192], (2, 1, 1))[:gy1 - gy0, :gp1 - gp0] * np.array((.68, .60, .60)); M[gy0:gy1, gp1:gp1 + 8] *= .6; M[gy0:gy1, gp0:gp1] = gw; M[gy0:gy1:14, gp0:gp1] = (58, 42, 42); M[gy0:gy1, gp0:gp0 + 3] = M[gy0:gy1, gp1 - 3:gp1] = (40, 28, 32); AG[gy0:gy1, gp0:gp1] = False
luz((nx0 + 200) / G, (ny0 + 60) / G, 190, 0xffb060); luz((nx0 + 660) / G, (ny0 + 96) / G, 170, 0xffb060); IMG["nv_lanterna"] = tom(Image.fromarray(NT("lantern")), .8, (.9, .85, .85)); O.append(["nv_lanterna", nx0 + 664, ny0 + 112, 0, 0])
# portal em construção no cais: pilhas de pedra e andaime (o arco é peça do PixelLab)
if os.path.exists("scripts/art-src/praga/portal.png"): po = np.array(dura(Image.open("scripts/art-src/praga/portal.png"))); r_ = po[..., :3].astype(int); m = (r_[..., 0] > r_[..., 2] + 40) & (np.arange(po.shape[0])[:, None] < 60); po[m, :3] = (r_[m].mean(1, keepdims=True) * np.array((.9, .98, 1.02)) + 14).astype(np.uint8); IMG["portal"] = tom(Image.fromarray(po), .7, (.86, .84, .90)); O.append(["portal", round(10.2 * G), round(52.6 * G), 0, 1]); p_ = IMG["portal"].width; SOL += [[round(10.2 * G - p_ * .46), round(52.6 * G) - 20, round(p_ * .25), 20], [round(10.2 * G + p_ * .21), round(52.6 * G) - 20, round(p_ * .25), 20]]
pb = IMG["placa"].copy(); mb = A(4, 8, 14, 1, 1, .27); pb.alpha_composite(mb, (pb.width // 2 - mb.width // 2, 2)); IMG["placaB"] = pb
[poe("placaB", x, y, f) for x, y, f in ((20.6, 27.4, 0), (18.9, 29.8, 0), (39.0, 34.3, 0), (14.6, 48.9, 0))]
# ── limites: água, atrás das casas, beira do mapa ──
gx = [(0, ya - 4, round(24.95 * G)), (round(27.45 * G), ya - 4, gp0), (gp1, ya - 4, PW)]
for a, y, b in gx: SOL.append([a, y, b - a, 40])
SOL += [[round(24.95 * G) - 20, ya + 30, 20, 320], [round(27.45 * G), ya + 30, 20, 320], [round(24.9 * G), round(60.2 * G) - 4, round(2.7 * G), 20], [gp0 - 20, ya + 30, 20, ny0 - ya - 32], [gp1, ya + 30, 20, ny0 - ya - 32]]
for x in range(nx0, nx1, 24):
    a, b = E0[min(nx1 - 1, x + 12)], E1[min(nx1 - 1, x + 12)]
    if not (gp0 - 12 < x < gp1 - 12): SOL.append([x, round(a) - 22, 24, 26])
    SOL.append([x, round(b) - 14, 24, 26])
SOL += [[nx0 - 14, ny0 - 10, 18, 250], [nx1 - 8, ny0, 20, 220], [-20, 0, 24, PH], [PW - 4, 0, 24, PH]]
def vao(y, xs):                                                                 # entre uma casa e outra não se passa: muro baixo com entulho fecha o beco
    for a, b in xs: SOL.append([round(a * G), round(y * G) - 30, round((b - a) * G), 30])
vao(F1, [(0, 15.0), (19.6, 30.3)]); vao(F2, [(0, 14.8), (21.4, 34.6), (46.5, 56)]); vao(F3, [(0, 14.9), (20.8, 31.3), (37.6, 56)])
# sombras na forma do objeto e escurecimento junto às paredes
SO = np.zeros((PH, PW), np.uint8)
for n, X, Y, fp, sm, *_ in O:
    if n in ("amurada", "muro", "portao"): continue
    al = IMG[n].split()[3]; al = fl(al) if fp else al; w, h = al.size; hb = max(2, round(h * (.34 if h < 260 else .22))); al = al.resize((w, hb), 0); t = np.array(al.transform((w + round(hb * .9) + 2, hb), Image.AFFINE, (1, .9, -hb * .9, 0, 1, 0), 0)); x, y = round(X - w / 2), round(Y - hb); x0, y0, x1, y1 = max(0, x), max(0, y), min(PW, x + t.shape[1]), min(PH, y + hb)
    if x1 > x0 and y1 > y0: SO[y0:y1, x0:x1] = np.maximum(SO[y0:y1, x0:x1], t[y0 - y:y1 - y, x0 - x:x1 - x])
ao = np.zeros((PH, PW), np.float32)
for n, X, Y, fp, sm, *_ in O:
    if IMG[n].width > 110 and IMG[n].height > 100: w = IMG[n].width; ao[max(0, Y - 40):Y + 5, max(0, X - w // 2):X + w // 2] = 1
M *= (1 - nd.gaussian_filter(ao, 6) * .42)[..., None]; s = nd.uniform_filter(SO.astype(np.float32), 3) / 255; M = M * (1 - s * .38)[..., None] + np.array((18, 16, 34)) * (s * .12)[..., None]
yw = round(YM * G); M[yw:yw + 20] *= np.linspace(.5, 1, 20)[:, None, None]; M[:yw - 150] = (12, 12, 18)
# ── interiores e telhados, à direita da cidade ──
exec(open("scripts/build_severin_dentro.py", encoding="utf-8").read()) if os.path.exists("scripts/build_severin_dentro.py") else None
O.append(["escadaR", round(12.2 * G), round(47.55 * G), 0, 0, round(47.62 * G)])      # a escada que leva aos telhados, encostada na casa da rua de trás do cais
M = np.clip(M, 0, 255).astype(np.uint8)
# ── colisão conferida: tudo ligado e nada bloqueando sem desenho ──
bl = np.zeros((PH // Q, PW // Q), bool)
for x, y, w, h in SOL:
    if x < PW: bl[max(0, y // Q):max(0, -(-(y + h) // Q)), max(0, x // Q):max(0, -(-(x + w) // Q))] = True
gr = nd.binary_dilation(bl, np.ones((2, 3))); l, k = nd.label(~gr); a_ = l[round(12 * 6), 17 * 6]; POI = {"portão": (17, 12), "rua": (10, 25), "torre": (34.4, 25), "colina": (45.6, 20), "capela": (45.6, 14.4), "bastien": (51.9, 14.3), "mercado": (30, 40), "botica": (24.4, 33.5), "solar": (43.4, 34.2), "cais": (20, 51), "pier": (26.2, 59), "convés": ((ESC[0] + 60) / G, (ESC[1] + 20) / G), "portal": (10.2, 53.2)}
for nm, (x, y) in POI.items(): print(nm, "ligado" if l[round(y * 6), round(x * 6)] == a_ else "SEPARADO")
V = AG.copy()
for n, X, Y, fp, sm, *_ in O:
    if X > PW: continue
    al = np.array(IMG[n])[..., 3] > 0; h, w = al.shape; x, y = round(X - w / 2), Y - h; x0, y0, x1, y1 = max(0, x), max(0, y), min(PW, x + w), min(PH, y + h)
    if x1 > x0 and y1 > y0: V[y0:y1, x0:x1] |= (al[:, ::-1] if fp else al)[y0 - y:y1 - y, x0 - x:x1 - x]
c = nd.maximum_filter(V.astype(np.uint8), 17).reshape(PH // Q, Q, PW // Q, Q).max((1, 3)) > 0; per = nd.binary_dilation(l == a_, np.ones((3, 3)), iterations=2); inv = bl & per & ~c; inv[:, :1] = inv[:, -1:] = False; li, ki = nd.label(inv); print("paredes invisíveis (blocos, x, y):", [(int((li == i).sum()), *[round(float(v), 1) for v in np.argwhere(li == i).mean(0)[::-1] / 6]) for i in range(1, ki + 1) if (li == i).sum() >= 3])
# ── gente parada e caminhos dos moradores ── [nome, x, y, opções] em células; ponto = [x, y, pausa, para onde olha]
GE = [["bastien", 50.3, 16.1, {"sp": 30, "rota": [[50.3, 16.1, 6, 48.4], [46.6, 16.3, 0], [46.6, 20.4, 5, 44], [46.6, 16.3, 0]]}], ["colette", 26.0, 36.0, {"sp": 62, "rota": [[26.0, 36.0, 4, 28], [20.4, 36.0, 0], [20.4, 39.3, 3], [20.4, 36.0, 0]]}]]
for n, x, y, o in GE:
    R_ = o.get("rota") or [[x, y]]
    for a, b in zip(R_, R_[1:] + R_[:1]):
        for t in np.linspace(0, 1, 60):
            X, Y = (a[0] + (b[0] - a[0]) * t) * G, (a[1] + (b[1] - a[1]) * t) * G; q = [s_ for s_ in SOL if s_[0] - 8 < X < s_[0] + s_[2] + 8 and s_[1] - 1 < Y < s_[1] + s_[3] + 5]
            if q: print("CAMINHO BLOQUEADO", n, round(X / G, 1), round(Y / G, 1), [round(v / G, 1) for v in q[0]]); break
# ── gravação ──
def grava():
    for f in os.listdir(OUT):
        if f.startswith("sv-"): os.remove(f"{OUT}/{f}")
    CH = []
    for Mx, ox in ((M, 0), (MI, XI)):
        for y in range(0, Mx.shape[0], 512):
            for x in range(0, Mx.shape[1], 512):
                t = np.zeros((512, 512, 3), np.uint8); t[:] = (12, 12, 18); q = Mx[y:y + 512, x:x + 512]; t[:q.shape[0], :q.shape[1]] = q
                if t.max() > 24: Image.fromarray(t).quantize(256, method=Image.MEDIANCUT, dither=Image.NONE).save(f"{OUT}/sv-{(ox + x) // 512}-{y // 512}.png", optimize=True); CH.append([(ox + x) // 512, y // 512])
    IMG["portaoA"] = portao(M[640:816, 700:932])   # o chão que se vê pelo portão aberto é a própria rua, com sol
    us = {o[0] for o in O} | {"portaoA"}; F = sorted((n for n in IMG if n in us), key=lambda n: -IMG[n].height); PG = {}; pag = [0]; st = {"x": 0, "y": 0, "lh": 0, "cur": {}, "at": Image.new("RGBA", (2048, 2048))}
    def fecha(): i = pag[0]; b = st["at"].getbbox(); im = st["at"].crop((0, 0, 2048, min(2048, b[3] + 2))); im.quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(f"{OUT}/sv-p{i}.png", optimize=True); json.dump({"frames": st["cur"], "meta": {"scale": "1", "size": {"w": im.width, "h": im.height}}}, open(f"{OUT}/sv-p{i}.json", "w"), separators=(",", ":")); pag[0] += 1
    for n in F:
        im = IMG[n]
        if st["x"] + im.width + 2 > 2048: st["x"] = 0; st["y"] += st["lh"] + 2; st["lh"] = 0
        if st["y"] + im.height + 2 > 2048: fecha(); st.update(x=0, y=0, lh=0, cur={}, at=Image.new("RGBA", (2048, 2048)))
        st["at"].paste(im, (st["x"], st["y"])); st["cur"][n] = {"frame": {"x": st["x"], "y": st["y"], "w": im.width, "h": im.height}, "rotated": False, "trimmed": False, "spriteSourceSize": {"x": 0, "y": 0, "w": im.width, "h": im.height}, "sourceSize": {"w": im.width, "h": im.height}}; PG[n] = pag[0]; st["x"] += im.width + 2; st["lh"] = max(st["lh"], im.height)
    fecha()
    def mask(n, a): Image.fromarray((a[::2, ::2] * 255).astype(np.uint8)).save(f"assets/pixel-art/agua/{n}-m.png", optimize=True); Image.new("RGBA", (a.shape[1] // 2, a.shape[0] // 2), (0, 0, 0, 0)).save(f"assets/pixel-art/agua/{n}-r.webp", quality=74)
    y0 = ya // 2 * 2; mask("severin-mar", AG[y0:]); y1 = round(8 * G); mask("severin-poca", pc[y1:y0])
    DA = {"G": G, "world": {"cols": (XI + LW) // 32, "rows": PH // 32}, "cy": yw - 168, "hc": PH, "wc": PW, "salas": SALA, "ch": CH, "pg": PG, "o": [[int(v) if not isinstance(v, str) else v for v in o] for o in O], "sol": [[int(v) for v in q] for q in SOL], "luz": LUZ, "gente": GE, "poi": {"escotilha": ESC, "portal": [round(10.2 * G), round(52.6 * G)], "arena": [round(9 * G), round(51 * G)]},
          "agua": [["severin-mar", 0, y0, PW, PH - y0, "mar"], ["severin-poca", 0, y1, PW, y0 - y1, "poca"]], "set": {"portao": ["Portão da Quarentena", 0, 384, 1776, 624], "rua": ["Rua das Portas Marcadas", 0, 1008, 1776, 320], "colina": ["Cemitério da Colina", 1776, 384, 912, 944], "mercado": ["Mercado Fechado", 0, 1328, PW, 800], "cais": ["Cais Velho", 0, 2128, PW, PH - 2128]}}
    open("scripts/source/severin-data.js", "w").write("/* gerado por scripts/build_severin.py — não editar à mão */\nconst __SVD = " + json.dumps(DA, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print("páginas", pag[0], "KB", sum(os.path.getsize(f"{OUT}/{f}") for f in os.listdir(OUT)) // 1024)
if __name__ == "__main__":
    grava()
    P_ = Image.fromarray(M).convert("RGBA")
    for n, X, Y, fp, sm, *_ in sorted(O, key=lambda o: o[2]): im = IMG[n]; im = fl(im) if fp else im; x, y = round(X - im.width / 2), Y - im.height; (x < PW and y < PH) and P_.alpha_composite(im.crop((max(0, -x), max(0, -y), im.width, im.height)), (max(0, x), max(0, y)))
    P_.convert("RGB").save(PREV + "/mapa.png"); I_ = Image.fromarray(MI).convert("RGBA"); [I_.alpha_composite((fl(IMG[o[0]]) if o[3] else IMG[o[0]]), (round(o[1] - XI - IMG[o[0]].width / 2), o[2] - IMG[o[0]].height)) for o in sorted([o for o in O if o[1] >= XI], key=lambda o: o[5] + .1 if len(o) > 5 else o[2])]; I_.convert("RGB").save(PREV + "/dentro.png"); print("mapa", P_.size, len(O), "peças", len(SOL), "sólidos")
    mm = Image.fromarray((np.array(P_.convert("RGB").resize((W * 2, H * 2), Image.BOX)) * .95).astype(np.uint8)); mm.save(f"{OUT}/sv-mapa.png", optimize=True)
