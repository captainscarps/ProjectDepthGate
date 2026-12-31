#!/usr/bin/env python3
"""Os Sete Portões: mapa de Irkal (cidade). Área 1 = estrada do deserto, Portão Azul e Mercado.
Uso: python3 -I scripts/build_irkal.py   (IRKAL_PACOTES=/tmp/irk: pacotes comprados, fora do repositório)
Saída: assets/pixel-art/irkal/ (chão em blocos de 512, atlas, gente) e scripts/source/irkal-data.js. Medida: 28 px = 1 m, morador = 48 px."""
import os, json, math
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D, OUT, PK, PREV = "scripts/art-src/irkal", "assets/pixel-art/irkal", os.environ.get("IRKAL_PACOTES", "/tmp/irk"), "/tmp/irk/previa"; os.makedirs(OUT, exist_ok=True); os.makedirs(PREV, exist_ok=True)
G, W, H, Y0 = 48, 44, 84, 48; PW, PH = W * G, H * G; T0 = Y0 * G                     # a área 1 ocupa as linhas 48 a 84; o norte (canal e zigurate) vem depois
# ── peças ──
def dura(im, mn=12):
    a = np.array(im.convert("RGBA")); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); l, n = nd.label(a[..., 3] > 0, np.ones((3, 3)))
    if n > 1: s = nd.sum(a[..., 3] > 0, l, range(1, n + 1)); a[~np.isin(l, [i + 1 for i, v in enumerate(s) if v >= mn])] = 0
    a[a[..., 3] == 0] = 0; return Image.fromarray(a)
def P(n): im = dura(Image.open(f"{D}/{n}.png")); return im.crop(im.getbbox())
def tom(im, sat=1, mul=(1, 1, 1)): a = np.array(im).astype(float); g = a[..., :3].mean(2, keepdims=True); a[..., :3] = np.clip((g + (a[..., :3] - g) * sat) * np.array(mul), 0, 255); return Image.fromarray(a.astype(np.uint8))
def esc(im, k): return dura(im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS), 4)
fl = lambda im: im.transpose(Image.FLIP_LEFT_RIGHT)
IMG, ANI = {}, {}
def peca(n, im, k=1, **t): im = esc(im, k) if k != 1 else im; IMG[n] = tom(im, **t) if t else im
def anima(n, f, k=1, **t):                                                      # quadros 1 a 8 com a mesma moldura; o pé fica parado
    A = Image.open(f"{D}/anim-{f}.png").convert("RGBA"); h = A.height; w = A.width // 9; q = [dura(A.crop((i * w, 0, i * w + w, h))) for i in range(1, 9)]; u = np.max([np.array(x)[..., 3] for x in q], 0); b = Image.fromarray(u).getbbox(); q = [x.crop(b) for x in q]
    for i, x in enumerate(q): peca(f"{n}#{i}", x, k, **t)
    ANI[n] = 8; IMG[n] = IMG[f"{n}#0"]
peca("portao", P("portao-0"), sat=.80, mul=(1.02, .98, .90)); peca("muro", P("muro-0"))
c1, c2, c3, c4 = P("casa1p-0"), P("casa2-0"), P("casa3p-0"), P("casa4p-0")
def cobre(im, L):                                                               # objetos de uso no telhado: (peça, x, y do pé, escala)
    im = im.copy()
    for n, x, y, k in L: q = P(n); q = esc(q, k) if k != 1 else q; im.alpha_composite(q, (round(x - q.width / 2), round(y - q.height)))
    return im
peca("casaA", cobre(c1, [("jarrinhos-19", 28, 46, .8), ("jarrinhos-36", 48, 48, .8), ("lote1-7", 132, 50, .7)]))
peca("casaB", fl(cobre(c1, [("lote1-9", 40, 56, .75), ("jarrinhos-10", 136, 50, .8), ("jarrinhos-29", 122, 52, .8)])), sat=.8, mul=(1.05, 1.0, .98))
peca("casaC", cobre(c1, [("lote1-14", 30, 50, .8), ("lote1-14", 140, 50, .8), ("lote1-1", 84, 50, .7)]), sat=.9, mul=(.93, .86, .82))
peca("casaD", c2); peca("casaE", fl(c2), sat=.85, mul=(.97, .90, .86)); peca("casaF", c3); peca("casaH", tom(c4, .9, (.95, .90, .83))); peca("casaI", fl(c4), sat=.7, mul=(1.0, .93, .84))
q = np.array(tom(fl(c3), .9, (1.08, 1.02, .96))); r_ = q[..., :3].astype(int); m = (r_[..., 0] > 200) & (r_[..., 2] < 95) & (np.arange(q.shape[0])[:, None] > 60); q[m, :3] = (np.array((34, 24, 30)) + (r_[m].mean(1, keepdims=True) - 120) * .10).astype(np.uint8); IMG["casaG"] = Image.fromarray(q)          # a irmã da cervejaria, com as luzes apagadas
for n, f in (("bancaV", "banca1-1"), ("bancaF", "banca2-1"), ("bancaT", "banca3-1"), ("fogareiro", "fogareiro-3"), ("camelo", "camelo-0"), ("camelop", "camelop-0"), ("tenda", "lote2-0"), ("figueira", "lote2-2"), ("tamareira", "lote2-3"), ("palma", "lote2-4"), ("varal", "lote2-9")): anima(n, f, **({"sat": .85} if n[:3] == "cam" else {}))
peca("lamL", P("lamassu-0")); peca("lamR", P("lamassu-1")); peca("poste", P("poste-12")); peca("tenda2", P("lote2-1")); peca("tamarga", P("lote2-5")); peca("carroca", P("lote2-6")); peca("carga", P("lote2-7"), .8); peca("esteira", P("lote2-8")); peca("estela", P("lote2-10")); peca("coluna", P("lote2-11")); peca("pithos", P("lote2-12"), .62); peca("sela", P("lote2-13"), .66); peca("poco", P("lote2-14"), .82); peca("oca", P("lote2-15"))
for n, i, k in (("mesa", 0, 1), ("banco", 1, .55), ("tijolos", 2, .8), ("cocho", 3, 1), ("altar", 4, 1), ("forno", 5, .9), ("tear", 6, 1), ("lenha", 7, .8), ("sacos", 8, .8), ("tapetes", 9, 1), ("romas", 10, .65), ("peixes", 11, 1), ("caldeirao", 12, .8), ("roda", 13, .8), ("papiro", 14, .8), ("gaiola", 15, .55)): peca(n, P(f"lote1-{i}"), k)
peca("escada", P("casa5-0")); peca("loja", P("casa6-0")); peca("nobre", P("casa7-0"), sat=.92, mul=(.97, .93, .88)); peca("torre", P("casa8-0")); peca("nobre2", fl(P("casa7-0")), sat=.75, mul=(.90, .78, .66)); peca("escada2", P("casa5-0"), sat=.85, mul=(1.02, .96, .92))
for n, i, k in (("jarrosT", 0, 1), ("cobres", 1, 1), ("temperos", 2, .8), ("paes", 3, .8), ("peixe", 4, .7), ("tabuleiro", 5, .7), ("lira", 6, .85), ("almofadas", 11, 1), ("escadote", 12, 1), ("tabuas", 13, .75), ("canico", 14, .8)): peca(n, P(f"lote3-{i}"), k)
for n, i, k in (("bancoP", 3, .9), ("romazeira", 4, 1), ("vasoP", 5, .85), ("floreira", 6, .8), ("tinas", 7, .85), ("estatua", 8, 1), ("anforas", 10, .85), ("cambio", 11, .9), ("melancia", 13, .95), ("cerca", 15, 1)): peca(n, P(f"lote4-{i}"), k)
for n, f, k in (("cao", "lote3-7", .7), ("gato", "lote3-8", .6), ("galinhas", "lote3-9", .6), ("pombos", "lote3-10", .45), ("incenso", "lote3-15", .7), ("azulB", "lote4-0", 1), ("rubroB", "lote4-1", 1), ("sombra", "lote4-2", 1), ("fonte", "lote4-9", 1), ("pilar", "lote4-12", 1), ("lampadas", "lote4-14", 1)): anima(n, f, k)
for i in range(64): peca(f"j{i}", P(f"jarrinhos-{i}"), .8)
def pk(f, x, y, w, h): return dura(Image.open(f"{PK}/{f}").convert("RGBA").crop((x * 48, y * 48, (x + w) * 48, (y + h) * 48)))
def seco(im, t=150): a = np.array(im); r = a[..., :3].astype(int); a[(r.min(2) > t) & (r[..., 0] > 205)] = 0; return dura(Image.fromarray(a))
for i in range(4): im = seco(pk("d/tile-B-02.png", i, 11, 1, 1)); peca(f"capim{i}", im.crop(im.getbbox()), sat=.8, mul=(.95, .9, .82))
for i, (x, w) in enumerate(((0, 2), (2, 2), (4, 2))): im = pk("d/tile-B-02.png", x, 8, w, 2); peca(f"rocha{i}", im.crop(im.getbbox()), sat=.72, mul=(1.0, .95, .84))
# ── cenário: O = [nome, x, y (células, pé), espelho, colisão (largura, fundo) ou None, some quando o herói passa atrás] ──
O, SOL, LUZ = [], [], []
COL = {"camelo": (.8, 16), "camelop": (.5, 12), "tenda": (.86, 34), "tenda2": (.8, 30), "figueira": (.22, 10), "tamareira": (.2, 9), "palma": (.2, 8), "poste": (.0, 8), "carroca": (.8, 14), "tapetes": (.9, 8), "varal": (.96, 6), "peixes": (.9, 7), "tear": (.9, 8), "esteira": None, "pombos": None, "sombra": (.98, 5), "lampadas": (.96, 5), "azulB": (.3, 8), "rubroB": (.3, 8), "pilar": (.8, 18), "romazeira": (.5, 18), "fonte": (.95, 26), "jarrosT": (.9, 22), "cobres": (.9, 22), "lamL": (.98, 22), "lamR": (.98, 22), "oca": (.9, 34), "cocho": (1, 16), "poco": (.86, 24), "tamarga": (.4, 10)}
SOBE = 1.0                                                                      # tudo o que fica dentro da cidade sobe uma célula: folga entre o pátio e a muralha
def poe(n, x, y, f=0, s=1, some=None):
    y = y - SOBE if y < 68 else y
    im = IMG[n]; O.append([n, round(x * G), round(y * G), f, some if some is not None else int(im.height > 62)])
    if not s: return
    if n in ("sombra", "lampadas"):                                             # só os postes bloqueiam: passa-se por baixo
        SOL.extend([[round(x * G + sg * (im.width / 2 - 5)) - 5, round(y * G) - 7, 10, 7] for sg in (-1, 1)]); return
    c = COL.get(n, (.84, 11))
    if n.startswith("casa") or n in ("escada", "loja", "nobre", "torre", "nobre2", "escada2"): SOL.append([round(x * G - im.width / 2) + 4, round(y * G - im.height * .62), im.width - 8, round(im.height * .62)]); return
    if n.startswith("banca"): SOL.append([round(x * G - im.width * .45), round(y * G - 40), round(im.width * .9), 38]); return
    if n == "poste": SOL.append([round(x * G + (5 if f else -15)), round(y * G - 8), 10, 8]); return
    if c: w = max(10, round(im.width * c[0])); SOL.append([round(x * G - w / 2), round(y * G) - c[1], w, c[1]])
def luz(x, y, r, c=0xff9a4a): y = y - SOBE if y < 68 else y; LUZ.append([round(x * G), round(y * G), r, c])
def fogo(x, y): poe("fogareiro", x, y); luz(x, y - .4, 235)
def poste(x, y, f=0): poe("poste", x, y, f); luz(x + (-.18 if f else .18), y - .62, 185, 0xffb060)
# muralha e portão
YP = 70.0; poe("portao", 22, YP, s=0); py = round(YP * G); pw, ph = IMG["portao"].size; mw, mh = IMG["muro"].size; ym = YP - .46
SOL += [[round(22 * G - pw / 2), py - 150, round(pw / 2 - 33), 150], [22 * G + 33, py - 150, round(pw / 2 - 33), 150]]
for i in range(4):
    for s in (-1, 1): x = 22 * G + s * (pw / 2 + mw / 2 - 8 + i * (mw - 6)); O.append(["muro", round(x), round(ym * G), int(s > 0), 0]); SOL.append([round(x - mw / 2), round(ym * G) - mh, mw, mh])
# deserto: estrada, lamassu, acampamento a oeste, oásis a leste
poe("lamL", 17.9, 71.7); poe("lamR", 26.1, 71.7); fogo(19.9, 71.5); fogo(24.1, 71.5); fogo(19.6, 75.4); fogo(24.4, 75.4)
poe("tenda", 6.2, 76.2); poe("tenda2", 9.6, 75.2); poe("tenda", 3.0, 78.6, 1); poe("camelo", 11.2, 78.2); poe("camelop", 13.0, 76.4, 1); poe("carga", 8.0, 76.9); poe("caldeirao", 7.0, 79.2); luz(7.0, 78.9, 210); poe("banco", 5.9, 79.5); poe("banco", 8.1, 79.6); poe("sela", 12.7, 78.9); poe("lenha", 5.5, 80.4); poe("j19", 4.5, 78.7); poe("j24", 4.9, 78.9); poe("cocho", 11.6, 80.2)
poe("estatua", 16.6, 75.6); poe("estela", 28.6, 74.4); poe("coluna", 31.0, 73.6); poe("coluna", 16.0, 81.6); poe("j53", 28.0, 74.75, s=0); poe("j36", 29.2, 74.75, s=0)
fogo(35.6, 82.3); fogo(31.9, 75.3); poste(39.8, 75.6); poste(20.0, 79.4, 0); poste(24.2, 81.4, 1); OA = (33.4, 76.0)                                                               # oásis: água do pacote do deserto
for n, x, y, f in (("tamareira", 32.9, 76.4, 0), ("palma", 34.3, 75.9, 1), ("tamareira", 40.9, 75.8, 1), ("palma", 42.2, 77.3, 0), ("tamareira", 41.9, 80.6, 1), ("palma", 33.0, 80.9, 0), ("tamarga", 38.6, 81.3, 0), ("tamarga", 31.6, 78.6, 1), ("tamareira", 2.2, 73.3, 0), ("palma", 3.6, 73.0, 1), ("tamareira", 15.2, 73.0, 1), ("palma", 1.4, 81.4, 0), ("tamarga", 13.9, 82.4, 0), ("tamarga", 29.6, 82.3, 1), ("palma", 28.5, 72.0, 0), ("tamareira", 37.0, 72.7, 0), ("palma", 38.4, 72.4, 1)): poe(n, x, y, f)
for i, (n, x, y, f) in enumerate((("rocha0", 1.2, 76.0, 0), ("rocha2", 42.8, 73.6, 1), ("rocha1", 1.0, 83.8, 1), ("rocha0", 11.0, 83.9, 0), ("rocha2", 33.0, 83.9, 0), ("rocha1", 42.7, 83.8, 0), ("rocha2", 5.4, 83.9, 0), ("rocha0", 37.6, 83.9, 1))): poe(n, x, y, f)
r = np.random.RandomState(5)
for _ in range(90):
    x, y = r.uniform(.8, 43.2), r.uniform(71.4, 83.4)
    if abs(x - 22) < 3.6 or (32 < x < 42.4 and 75.2 < y < 80.6) or any(abs(o[1] / G - x) < 1.5 and abs(o[2] / G - y) < 1.1 for o in O): continue
    poe(f"capim{r.randint(4)}", x, y, r.randint(2), s=0)
# mercado: fileira de casas, bancas dos dois lados da rua, pátio das caravanas a oeste e praça do poço a leste
F1 = 58.2
for n, x in (("casaB", 1.75), ("casaF", 5.85), ("loja", 10.55), ("casaH", 13.95), ("nobre", 17.4), ("torre", 26.3), ("casaA", 29.6), ("escada", 33.65), ("casaG", 38.2), ("casaE", 42.4)): poe(n, x, F1 + (.1 if n in "casaH" else 0))
for n, x, y in (("casaE", 2.4, 53.3), ("casaA", 6.3, 53.4), ("casaI", 9.1, 53.2), ("nobre2", 12.6, 53.4), ("casaB", 17.3, 53.3), ("casaD", 26.9, 53.3), ("casaC", 30.7, 53.4), ("escada2", 34.9, 53.4), ("casaH", 38.3, 53.2), ("casaE", 41.4, 53.4), ("casaC", 4.0, 49.4), ("casaD", 10.4, 49.5), ("casaA", 16.6, 49.4), ("casaE", 27.6, 49.5), ("casaB", 33.0, 49.4), ("casaA", 39.6, 49.4)): poe(n, x, y)
for x, y, r_ in ((4.85, 57.9, 210), (6.5, 57.0, 95), (7.35, 57.0, 95), (9.75, 57.9, 230), (16.1, 55.6, 85), (17.4, 55.6, 85), (18.7, 55.6, 85), (32.7, 57.8, 160), (33.6, 56.6, 70), (26.3, 55.4, 70)): luz(x, y, r_, 0xffa050)
# lado norte da rua: cada casa com o seu comércio na porta
for n, x, y in (("escadote", .45, 58.45), ("anforas", 3.45, 58.85), ("lira", .95, 60.2), ("almofadas", 2.3, 60.5), ("mesa", 7.0, 59.6), ("banco", 6.05, 59.85), ("pithos", 7.9, 58.75), ("gato", 7.95, 59.35), ("temperos", 8.75, 59.35), ("temperos", 10.95, 59.3), ("romas", 11.65, 58.85), ("bancaV", 12.95, 60.6), ("bancaT", 15.5, 60.6), ("vasoP", 16.15, 58.8), ("bancoP", 19.0, 59.0),
 ("bancaF", 28.0, 60.6), ("papiro", 28.3, 58.55), ("papiro", 30.95, 58.55), ("sacos", 30.75, 60.55), ("bancaV", 34.7, 60.6), ("j45", 36.0, 60.6), ("cambio", 37.55, 60.4), ("tear", 40.75, 58.9), ("pithos", 43.7, 59.0), ("lampadas", 40.7, 60.75), ("j10", 14.15, 60.75), ("tabuas", 25.2, 58.9)): poe(n, x, y)
# lado sul: tapetes no chão, bancas e o pequeno altar
for n, x, y in (("cobres", 2.5, 63.75), ("lampadas", 5.3, 64.8), ("bancaF", 9.9, 64.6), ("camelop", 13.2, 64.4), ("jarrosT", 15.75, 64.45), ("sombra", 15.75, 64.55), ("altar", 18.3, 64.1), ("tabuas", 17.35, 64.15), ("incenso", 18.95, 64.2),
 ("floreira", 26.0, 64.2), ("tinas", 28.3, 64.35), ("bancaT", 31.6, 64.6), ("melancia", 34.3, 64.5), ("peixe", 40.55, 63.8), ("peixes", 41.7, 63.75)): poe(n, x, y)
for x, y, f in ((3.6, 61.0, 0), (11.3, 60.6, 0), (31.9, 60.7, 1), (38.8, 60.7, 0), (7.3, 64.7, 0), (33.0, 64.9, 1)): poste(x, y, f)
luz(5.3, 64.2, 190, 0xffb060); luz(40.7, 60.1, 190, 0xffb060)
# avenida: pilares de fogo, estandartes e vasos em pares
for x in (19.45, 24.55): poe("pilar", x, 63.4); luz(x, 62.2, 245)
fogo(20.0, 57.5); fogo(24.4, 57.5)
for x in (19.4, 24.6): poe("azulB", x, 60.3); poe("vasoP", x, 65.2)
for x in (19.55, 24.45): poe("rubroB", x, 73.6)
# pátio das caravanas (oeste) e largo da fonte e do poço (leste)
for n, x, y in (("cerca", .95, 66.95), ("tenda", 3.4, 66.7), ("cao", 5.1, 67.05), ("camelo", 7.0, 66.9), ("cocho", 9.2, 67.05), ("galinhas", 10.7, 66.3), ("j21", 4.6, 66.0), ("sela", 1.0, 64.4), ("sacos", 11.5, 67.0), ("carga", 12.7, 66.8), ("carroca", 14.6, 66.8), ("canico", 15.9, 66.6), ("romazeira", 17.4, 67.0),
 ("romazeira", 26.4, 67.0), ("fonte", 28.6, 66.6), ("pombos", 27.6, 65.5), ("bancoP", 30.5, 67.0), ("figueira", 32.3, 67.05), ("forno", 33.9, 66.9), ("paes", 35.0, 67.0), ("mesa", 36.3, 67.05), ("banco", 37.3, 67.1), ("poco", 37.6, 65.4), ("j28", 38.6, 65.5), ("j30", 38.95, 65.65), ("j59", 38.3, 66.0), ("figueira", 42.7, 65.4), ("varal", 40.2, 66.9), ("tinas", 42.0, 67.05), ("cerca", 43.4, 67.0)): poe(n, x, y)
luz(33.9, 66.6, 150); luz(18.3, 63.6, 150)
SOL += [[0, T0, round(19.85 * G), round((F1 - 2.6 - Y0) * G)], [round(24.74 * G), T0, PW, round((F1 - 2.6 - Y0) * G)]]        # atrás das casas não se anda; a avenida segue até o canal (build_irkal_norte.py)
SOL += [[-20, T0, 24, PH], [PW - 6, T0, 24, PH], [0, PH - 26, PW, 26]]
# ── chão ──
hh = PH - T0; yy, xx = np.mgrid[0:hh, 0:PW]; rng = np.random.default_rng(7)
def ru(s): return nd.zoom(rng.random((hh // s + 3, PW // s + 3)), s, order=3)[:hh, :PW] - .5
n1, n2, n3 = ru(12), ru(40), ru(120)
B1 = np.array(Image.open(f"{PK}/d/tile-B-01.png").convert("RGB")).astype(float); B2 = np.array(Image.open(f"{PK}/d/tile-B-02.png").convert("RGB")).astype(float)
def liso(a, s=26): return a - nd.gaussian_filter(a, (s, s, 0)) + a.mean((0, 1))
a = liso(B1[160:284, 0:190]); a = np.concatenate([a, a[:, ::-1]], 1); a = np.concatenate([a, a[::-1]], 0); AR = np.tile(a, (hh // a.shape[0] + 1, PW // a.shape[1] + 1, 1))[:hh, :PW].copy()
AR *= np.array((.93, .86, .80)); AR *= (1 + n3 * .16 + n2 * .06)[..., None]
OND = [B1[0:96, 96:288], B1[0:96, 480:576], B2[288:384, 384:480], B2[384:480, 384:576]]; r = np.random.RandomState(11)
def onda(cx, cy):                                                               # marcas de vento e dunas do pacote, só o relevo, com borda macia
    p = OND[r.randint(len(OND))]; p = p[:, ::-1] if r.randint(2) else p; d = p - nd.gaussian_filter(p, (40, 40, 0)); h, w = p.shape[:2]; y, x = np.mgrid[0:h, 0:w]; m = np.clip(1.25 - np.hypot((x - w / 2) / (w / 2), (y - h / 2) / (h / 2)) * 1.25, 0, 1)[..., None]; X, Y = int(cx - w / 2), int(cy - h / 2); x0, y0, x1, y1 = max(0, X), max(0, Y), min(PW, X + w), min(hh, Y + h)
    if x1 > x0 and y1 > y0: AR[y0:y1, x0:x1] += (d * m)[y0 - Y:y1 - Y, x0 - X:x1 - X] * .9
for _ in range(110): onda(r.randint(0, PW), r.randint(round(22.2 * G), hh))
te = np.array(Image.open(f"{D}/terra-0.png").convert("RGB").resize((330, 330), Image.LANCZOS)).astype(float); te = (te - nd.gaussian_filter(te, (16, 16, 0))) * .6; te = np.concatenate([te, te[:, ::-1]], 1); te = np.concatenate([te, te[::-1]], 0); te = np.tile(te, (hh // 660 + 2, PW // 660 + 2, 1))[70:70 + hh, 210:210 + PW]
TE = nd.gaussian_filter(AR, (5, 5, 0)) * np.array((.88, .81, .76)) * (1 + n1 * .08 + n2 * .10)[..., None] + te                    # terra batida da cidade: mais escura e pisada
cid = yy + T0 < (YP - 1.4) * G; base = np.where(cid[..., None], TE, AR)
p = np.array(Image.open(f"{D}/piso-0.png").convert("RGB")).astype(float); p = np.clip(p - nd.gaussian_filter(p, (60, 60, 0)) + p.mean((0, 1)), 0, 255)
def calca(): # quatro posições do mesmo piso, trocadas por junta escura: a repetição não aparece
    o = np.zeros((hh + 1024, PW + 1024, 3)); 
    for j, y in enumerate(range(0, hh + 512, 512)):
        for i, x in enumerate(range(0, PW + 512, 512)): q = p[:, ::-1] if (i + j) % 2 else p; q = q[::-1] if (i * 3 + j) % 4 > 1 else q; o[y:y + 512, x:x + 512] = np.roll(q, (j * 137 + i * 61) % 512, 0) if 0 else q
    return o[90:90 + hh, 140:140 + PW]
PI = calca(); X_, Y_ = xx / G, yy / G + Y0; on = n1 * 1.1 + n2 * .9
rua = (np.abs(Y_ - 60.2 + n2 * .5) + on < 2.75) | ((np.abs(X_ - 22) + on * .8 < 2.0) & (Y_ < 70.4)) | ((np.abs(X_ - 22 + n3 * 1.2) + on < 1.75) & (Y_ >= 70) & (Y_ < 83.2 + on * 2)) | (np.hypot(X_ - 37.6, (Y_ - 64.2) * 1.3) + on < 2.1) | (np.hypot(X_ - 22, (Y_ - 66.6) * 1.2) + on < 2.9)
rua &= ~((np.hypot(X_ - 18.3, (Y_ - 65.6) * 1.3) + on * .6 < .8) | (np.hypot(X_ - 25.6, (Y_ - 63.4) * 1.3) + on * .6 < .8))
av = np.array(Image.open(f"{D}/avenida-0.png").convert("RGB").resize((384, 384), Image.LANCZOS)).astype(float); av = av - nd.gaussian_filter(av, (70, 70, 0)) * .7 + av.mean((0, 1)) * .7; av = av * np.array((.90, .86, .82)) * .93; av = np.roll(av, -42, 1); av = np.concatenate([av, np.roll(av[::-1], 24, 0)], 0); AV = np.tile(np.roll(av, 22 * G - 97, 1), (hh // 768 + 1, PW // 384 + 2, 1))[:hh, :PW]      # avenida processional: quatro lajes de largura, alinhadas ao eixo do portão
def junta(A, B, m):                                                             # calçamento termina pedra por pedra
    g = B.mean(2); loc = nd.gaussian_filter(g, 9); pe = nd.binary_opening(g > loc * .86, np.ones((3, 3))); l, k = nd.label(pe); ix = np.arange(1, k + 1); fr = nd.mean(m.astype(float), l, ix); ar = nd.sum(pe, l, ix); ok = np.zeros(k + 1, bool); ok[1:] = (fr > .55) & (ar > 14)
    q = ok[l]; c = nd.binary_closing(q, np.ones((3, 3)), iterations=3) | q; c = nd.binary_fill_holes(c) & (nd.binary_dilation(q, iterations=2) | nd.binary_erosion(m, iterations=16)); b = nd.binary_dilation(c) & ~c; o = np.where(c[..., None], B, A); o[b] *= .62; s = nd.shift(c, (2, 2), order=0, cval=0) & ~c & ~b; o[s] *= .86; return o, c
M, PV = junta(base, PI, rua); ma = (np.abs(xx - 22 * G) < 95) & (Y_ + on * 1.6 < 75.6) & ~((np.abs(xx - 22 * G) > 50) & (n1 + n3 > .42)); M, P2 = junta(M, AV, ma); PV = PV | P2; f = np.clip((n2 + .02) * 1.7 + n1 * .3, 0, .5) * PV; M = M * (1 - f[..., None]) + base * f[..., None]
# oásis: a poça do pacote, encaixada na areia com borda macia; máscara da água para o reflexo vivo
oa = np.array(Image.open(f"{PK}/d/tile-B-01.png").convert("RGB").crop((384, 96, 768, 288))).astype(float); ox, oy = round(OA[0] * G), round((OA[1] - Y0) * G); agu = (oa[..., 2] > oa[..., 0] + 18); agu = nd.binary_fill_holes(nd.binary_opening(agu, iterations=1)); areia = (np.abs(oa - np.array((232, 190, 116))).sum(2) < 90)
ds = nd.distance_transform_edt(~agu); mk = np.clip(1.25 - ds / 26, 0, 1); z = oa.copy(); pedra = (oa.max(2) - oa.min(2) < 60) & ~agu; z[~agu & ~pedra] *= np.array((.93, .86, .80)); mk = np.maximum(mk, nd.gaussian_filter(nd.binary_opening(pedra, iterations=2).astype(float), .6) * (ds < 70)); mk[:2] = mk[-2:] = 0; mk[:, :2] = mk[:, -2:] = 0
S = np.s_[oy:oy + 192, ox:ox + 384]; M[S] = M[S] * (1 - mk[..., None]) + z * mk[..., None]; AG = np.zeros((hh, PW), bool); AG[S] = agu
for y in range(0, 192, 12):                                                     # a água bloqueia, seguindo a margem
    xs = np.nonzero(agu[y:y + 12].any(0))[0]
    if len(xs): l, k = nd.label(nd.binary_closing(agu[y:y + 12].any(0), iterations=6)); [SOL.append([ox + int(np.nonzero(l == i)[0][0]) + 6, T0 + oy + y, int((l == i).sum()) - 12, 12]) for i in range(1, k + 1) if (l == i).sum() > 24]
# detalhes de uso: palha perto dos animais, cacos, grãos, pegadas e trilho de carroça
def salpica(cx, cy, rx, ry, n, cores, w=2, h=1):
    cy = cy - SOBE if cy < 68 and cy != 60 else cy
    for _ in range(n):
        x, y = round((cx + r.normal(0, rx)) * G), round((cy - Y0 + r.normal(0, ry)) * G)
        if 2 < x < PW - 8 and 2 < y < hh - 6 and not AG[y, x]: M[y:y + h, x:x + w] = cores[r.randint(len(cores))]; M[y + h, x:x + w] *= .75
palha = ((206, 172, 98), (186, 150, 84), (222, 192, 124))
for x, y in ((6, 67), (13.3, 64.3), (11.4, 78.2), (13, 76.6), (8.3, 67.3), (3, 79)): salpica(x, y, .9, .35, 130, palha, 4, 1)
for x, y in ((9, 60.8), (34.6, 60.9), (31.5, 67.2), (2.8, 59)): salpica(x, y, .8, .2, 26, ((160, 92, 62), (184, 112, 76), (128, 72, 52)), 3, 2)
for x, y in ((27.7, 60.9), (11.7, 66.9)): salpica(x, y, .5, .15, 50, ((224, 186, 92), (204, 162, 74)), 1, 1)
salpica(22, 72, 11, 4, 800, ((150, 118, 84), (128, 100, 76), (196, 160, 116)), 2, 2); salpica(22, 60, 12, 2.4, 420, ((150, 118, 84), (110, 86, 70)), 2, 1)
for t in np.arange(71, 82.6, .02):                                             # duas marcas de roda ao lado da estrada
    for dx in (0, .62): x = round((25.6 + dx + .5 * math.sin(t * .7)) * G); y = round((t - Y0) * G); M[y, x:x + 4] *= .90
for i in range(70): t = 71 + i * .165; x = round((19 - .4 * math.sin(t) + (.16 if i % 2 else -.1)) * G); y = round((t - Y0) * G); M[y:y + 5, x:x + 3] *= .88
# ── sombras com a forma do objeto, assadas no chão ──
SO = np.zeros((hh, PW), np.uint8)
for n, X, Y, fp, sm in O:
    al = IMG[n].split()[3]; al = fl(al) if fp else al; w, h = al.size; hb = max(2, round(h * .34)); al = al.resize((w, hb), 0); t = al.transform((w + round(hb * .9) + 2, hb), Image.AFFINE, (1, .9, -hb * .9, 0, 1, 0), 0); t = np.array(t); x, y = round(X - w / 2), round(Y - hb - T0); x0, y0, x1, y1 = max(0, x), max(0, y), min(PW, x + t.shape[1]), min(hh, y + hb)
    if x1 > x0 and y1 > y0: SO[y0:y1, x0:x1] = np.maximum(SO[y0:y1, x0:x1], t[y0 - y:y1 - y, x0 - x:x1 - x])
ao = np.zeros((hh, PW), np.float32)
for x, y, w, h in SOL:
    if w * h > 9000 and T0 + 60 < y < PH - 40: ao[max(0, y - T0):max(0, y + h - T0 + 6), max(0, x - 5):max(0, x + w + 5)] = 1
M *= (1 - nd.gaussian_filter(ao, 7) * .30)[..., None]
s = nd.uniform_filter(SO.astype(np.float32), 3) / 255; M = M * (1 - s * .36)[..., None] + np.array((38, 20, 40)) * (s * .10)[..., None]; M = np.clip(M, 0, 255).astype(np.uint8)
# ── colisão: bolsões fechados e bloqueio sem nada desenhado em cima ──
Q = 8; bl = np.zeros((hh // Q, PW // Q), bool)
for x, y, w, h in SOL: bl[max(0, (y - T0) // Q):max(0, -(-(y + h - T0) // Q)), max(0, x // Q):max(0, -(-(x + w) // Q))] = True
gr = nd.binary_dilation(bl, np.ones((2, 3))); l, k = nd.label(~gr); a_ = l[round((81 - Y0) * 6), 22 * 6]
for nm, x, y in (("arco do portão", 22, 69), ("rua", 22, 60.5), ("pátio", 9.5, 62.2), ("poço", 37.6, 65.2), ("cervejaria", 4.95, 57.8), ("acampamento", 8, 78), ("oásis", 37, 80.9), ("rua leste", 42, 60), ("rua oeste", 1.5, 60)): print(nm, "ligado" if l[round((y - Y0) * 6), round(x * 6)] == a_ else "SEPARADO")
V = np.zeros((hh, PW), bool); V |= AG
for n, X, Y, fp, sm in O:
    al = np.array(IMG[n])[..., 3] > 0; h, w = al.shape; x, y = round(X - w / 2), Y - h - T0; x0, y0, x1, y1 = max(0, x), max(0, y), min(PW, x + w), min(hh, y + h)
    if x1 > x0 and y1 > y0: V[y0:y1, x0:x1] |= (al[:, ::-1] if fp else al)[y0 - y:y1 - y, x0 - x:x1 - x]
c = nd.maximum_filter(V.astype(np.uint8), 17)[::1, ::1][:hh // Q * Q, :PW // Q * Q].reshape(hh // Q, Q, PW // Q, Q).max((1, 3)) > 0; per = nd.binary_dilation(l == a_, np.ones((3, 3)), iterations=2); inv = bl & per & ~c; inv[-5:] = False; inv[:, :1] = inv[:, -1:] = False; li, ki = nd.label(inv); print("paredes invisíveis (blocos, x, y):", [(int((li == i).sum()), *[round(float(v), 1) for v in (np.argwhere(li == i).mean(0)[::-1] / 6 + (0, Y0))]) for i in range(1, ki + 1) if (li == i).sum() >= 3])
# ── gente: [nome, x, y, opções]; caminhos em células, conferidos contra a colisão. Ponto = [x, y, pausa, para onde olha] ──
GE = [["kuba", 5.95, 57.75, {"fala": 1}], ["gordo", 11.35, 63.55, {"fala": 1}], ["anciana", 3.75, 62.85, {"fala": 1, "dir": 0}], ["azulia", 30.1, 63.6, {"fala": 1, "dir": 1}], ["jovem", 38.35, 59.3, {"fala": 1, "dir": 0}],
 ["mercador", 14.2, 60.5, {"sp": 40, "rota": [[14.2, 60.5, 5, 15.2], [20.4, 60.5, 0], [28.4, 60.5, 6, 27.4], [20.4, 61.2, 0]]}], ["aguadeira", 36.6, 65.2, {"sp": 48, "rota": [[36.6, 65.2, 5, 38], [36.2, 63.2, 0], [36.2, 61.0, 0], [22.6, 61.0, 3], [36.2, 61.0, 0], [36.2, 63.2, 0]]}],
 ["velho", 40.4, 60.6, {"sp": 26, "rota": [[40.4, 60.6, 7, 41.4], [30.5, 60.6, 5, 30], [30.5, 61.7, 0], [40.4, 61.7, 0]]}], ["carregador", 22.7, 73, {"sp": 56, "rota": [[22.4, 78, 3], [22.4, 57.2, 2], [21.6, 57.2, 0], [21.6, 78, 0]]}]]
for n, x, y, o in GE:
    R = o.get("rota") or [[x, y]]
    for a, b in zip(R, R[1:] + R[:1]):
        for t in np.linspace(0, 1, 60):
            X, Y = (a[0] + (b[0] - a[0]) * t) * G, (a[1] + (b[1] - a[1]) * t) * G; q = [s_ for s_ in SOL if s_[0] - 8 < X < s_[0] + s_[2] + 8 and s_[1] - 1 < Y < s_[1] + s_[3] + 5]
            if q: print("CAMINHO BLOQUEADO", n, round(X / G, 1), round(Y / G, 1), [round(v / G, 1) for v in q[0]]); break
# ── junta o norte (canal, oleiros, zigurate, jardins) ──
import pickle
MM_, AGM = np.array(M), AG
N = pickle.load(open("/tmp/irk/norte.pkl", "rb")); M = np.concatenate([N["M"], M], 0); bl = np.concatenate([np.zeros((T0 // Q, PW // Q), bool), bl], 0); O = N["O"] + O; SOL = N["SOL"] + SOL; LUZ = N["LUZ"] + LUZ; GE = N["GE"] + GE; [IMG.setdefault(k, v) for k, v in N["IMG"].items()]; ANI = {**N["ANI"], **ANI}; T1, T0, Y1, Y0 = T0, 0, Y0, 0; hh = PH; POI = N["POI"]
CN = N["AG"]; cy = np.nonzero(CN.any(1))[0]; cy0, cy1 = int(cy[0]) // 2 * 2, (int(cy[-1]) + 2) // 2 * 2; Image.fromarray((CN[cy0:cy1:2, ::2] * 255).astype(np.uint8)).save("assets/pixel-art/agua/irkal-canal-m.png", optimize=True)
# ── mundo de baixo e interiores (build_irkal_fundo.py), à direita da cidade ──
FU = pickle.load(open("/tmp/irk/fundo.pkl", "rb")); XI = FU["XI"]; O = O + FU["O"]; SOL = SOL + FU["SOL"]; LUZ = LUZ + FU["LUZ"]; [IMG.__setitem__(k, v) for k, v in FU["IMG"].items() if k not in IMG or k in FU["SOLTAS"]]; Image.fromarray((FU["poca"][::2, ::2] * 255).astype(np.uint8)).save("assets/pixel-art/agua/irkal-poca-m.png", optimize=True)
[Image.new('RGBA', Image.open(f'assets/pixel-art/agua/{n}-m.png').size, (0, 0, 0, 0)).save(f'assets/pixel-art/agua/{n}-r.webp', quality=74) for n in ('irkal-canal', 'irkal-poca')]
# ── gravação ──
for f in os.listdir(OUT):
    if f.startswith("ik-"): os.remove(f"{OUT}/{f}")
CH = []
for y in range(T0 // 512 * 512, PH, 512):
    for x in range(0, PW, 512):
        t = np.zeros((512, 512, 3), np.uint8); y0 = max(y, T0); q = M[y0 - T0:y + 512 - T0, x:x + 512]; t[y0 - y:y0 - y + q.shape[0], :q.shape[1]] = q
        Image.fromarray(t).quantize(256, method=Image.MEDIANCUT, dither=Image.NONE).save(f"{OUT}/ik-{x // 512}-{y // 512}.png", optimize=True); CH.append([x // 512, y // 512])
for y in range(0, FU["M"].shape[0], 512):
    for x in range(0, FU["M"].shape[1], 512):
        t = np.zeros((512, 512, 3), np.uint8); q = FU["M"][y:y + 512, x:x + 512]; t[:q.shape[0], :q.shape[1]] = q
        if t.max() > 40: Image.fromarray(t).quantize(256, method=Image.MEDIANCUT, dither=Image.NONE).save(f"{OUT}/ik-{(XI + x) // 512}-{y // 512}.png", optimize=True); CH.append([(XI + x) // 512, y // 512])
us = {o[0] for o in O} | set(FU["SOLTAS"]) | {"farol1", "canteiro", "bote", "boteV"}; F = [n for n in IMG if n.split("#")[0] in us and ("#" in n or n not in ANI)]; F.sort(key=lambda n: -IMG[n].height); pag, cur, x, y, lh, PG = [], {}, 0, 0, 0, {}; at = Image.new("RGBA", (2048, 2048))
def fecha():
    i = len(pag); b = at.getbbox(); im = at.crop((0, 0, 2048, min(2048, b[3] + 2))); im.quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(f"{OUT}/ik-p{i}.png", optimize=True); json.dump({"frames": cur, "meta": {"scale": "1", "size": {"w": im.width, "h": im.height}}}, open(f"{OUT}/ik-p{i}.json", "w"), separators=(",", ":")); pag.append(len(cur))
for n in F:
    im = IMG[n]
    if x + im.width + 2 > 2048: x, y, lh = 0, y + lh + 2, 0
    if y + im.height + 2 > 2048: fecha(); at = Image.new("RGBA", (2048, 2048)); cur = {}; x = y = lh = 0
    at.paste(im, (x, y)); cur[n] = {"frame": {"x": x, "y": y, "w": im.width, "h": im.height}, "rotated": False, "trimmed": False, "spriteSourceSize": {"x": 0, "y": 0, "w": im.width, "h": im.height}, "sourceSize": {"w": im.width, "h": im.height}}; PG[n] = len(pag); x += im.width + 2; lh = max(lh, im.height)
fecha()
Image.fromarray((AG[S][::2, ::2] * 255).astype(np.uint8)).save("assets/pixel-art/agua/irkal-m.png", optimize=True)
DA = {"G": G, "world": {"cols": -(-(XI + FU["M"].shape[1]) // 32), "rows": -(-PH // 32)}, "y0": T0, "hc": PH, "portas": {}, "salas": FU["SALA"], "int": {}, "casas": [], "ch": CH, "pg": PG, "ani": ANI, "o": O, "sol": [[int(v) for v in q] for q in SOL], "luz": LUZ, "gente": GE, "poi": POI, "agua": [["irkal", ox, oy + T1, 384, 192, "agua"], ["irkal-canal", 0, cy0, PW, cy1 - cy0, "agua"], *[[*q, "agua"] for q in FU["AGUA"]]], "set": {"deserto": ["Estrada da Babilônia", 0, 3264, PW, PH - 3264], "mercado": ["Mercado da Babilônia", 0, 2300, PW, 964], "canal": ["Canal dos Oleiros", 0, 1160, PW, 1140], "zigurate": ["Zigurate das Lamparinas", 0, 0, PW, 1160]}}
open("scripts/source/irkal-data.js", "w").write("/* gerado por scripts/build_irkal.py — não editar à mão */\nconst __IKD = " + json.dumps(DA, ensure_ascii=False, separators=(",", ":")) + ";\n")
cp = Image.fromarray(M).convert("RGBA")
for n, X, Y, fp, sm in sorted([q for q in O if q[1] < PW + 60], key=lambda q: q[2]):
    im = fl(IMG[n]) if fp else IMG[n]; x, y = round(X - im.width / 2), Y - im.height - T0; cp.alpha_composite(im, (max(0, x), max(0, y)), (max(0, -x), max(0, -y))) if x < PW and y < hh and y + im.height > 0 else None
cp.convert("RGB").save(f"{PREV}/mapa.png"); C_ = np.array(cp.convert("RGB")); C_[np.repeat(np.repeat(bl, Q, 0), Q, 1)[:hh, :PW]] = (C_[np.repeat(np.repeat(bl, Q, 0), Q, 1)[:hh, :PW]] * .55 + np.array((110, 0, 0))).astype(np.uint8); Image.fromarray(C_).save(f"{PREV}/col.png")
mm = Image.new("RGB", (W * 2, H * 2), (26, 22, 30)); mm.paste(Image.fromarray((np.array(cp.convert("RGB").resize((W * 2, (H - Y0) * 2), Image.BOX)) * .9).astype(np.uint8)), (0, Y0 * 2)); mm.save(f"{OUT}/ik-mapa.png", optimize=True)
print("objetos", len(O), "colisões", len(SOL), "páginas", pag, "KB", sum(os.path.getsize(f"{OUT}/{f}") for f in os.listdir(OUT)) // 1024)
