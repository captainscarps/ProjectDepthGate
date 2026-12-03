#!/usr/bin/env python3
"""Profundezas Amazônicas ampliadas (p216.196 → p216.204) — o chão desenhado (bqb-*) vai de 72 para 112 colunas.
O mapa original (5×3 pedaços de 512 px; o pedaço 4 tinha só 256 de largura) vem de assets/pixel-art/newmaps/bqb-0..3-*
e scripts/art-src/bqb-orig/bqb-4-*. A área nova é pintada assim:
  · mata fechada de verdade: centenas de árvores carimbadas (am-tree*, sumaúmas, palmeiras de açaí e bananeiras da
    aldeia, scripts/gerar_aldeia_natureza.py) em ordem de profundidade, com sombra no chão;
  · clareiras de cantos arredondados e borda irregular (Trilha das Ocas e Aldeia da Mata), com a sombra das árvores
    entrando na grama e o terreiro de terra batida em volta da fogueira;
  · o rio da Boiúna na lateral leste, de cima a baixo, serpenteando: água escura em faixas de pixel art, reflexos,
    espuma na margem e barrancos de lama molhada;
  · as árvores e touceiras que encostam nas clareiras ou na margem do rio vão para a lista "front" (desenhadas por
    cima do herói quando ele passa atrás delas).
Saída: bqb-4..6-0..2, bqb-meta.json (cols 7) e scripts/art-src/aldeia-mapa-rio.json (curva do rio para o jogo)."""
import os, json
import numpy as np
from PIL import Image
from scipy import ndimage
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NM = os.path.join(ROOT, "assets/pixel-art/newmaps"); ORIG = os.path.join(ROOT, "scripts/art-src/bqb-orig")
ALD = os.path.join(ROOT, "assets/pixel-art/aldeia")
T = 32; Z = 512; W0, H = 72 * T, 42 * T; W = 112 * T; X0 = 2112   # X0: onde começa a área nova
rng = np.random.default_rng(204)
base = np.zeros((H, W0, 3), np.uint8)
for x in range(5):
    for y in range(3):
        p = os.path.join(ORIG if x == 4 else NM, f"bqb-{x}-{y}.png"); im = np.array(Image.open(p).convert("RGB")); base[y * Z:y * Z + im.shape[0], x * Z:x * Z + im.shape[1]] = im
def tile(src, h, w):   # textura repetida com espelhamentos e deslocamento aleatório (sem costura visível)
    sh, sw = src.shape[:2]; out = np.zeros((h, w, 3), np.uint8)
    for yy in range(0, h, sh):
        for xx in range(0, w, sw):
            t = src[:, ::-1] if rng.random() < .5 else src; t = t[::-1] if rng.random() < .3 else t
            out[yy:yy + sh, xx:xx + sw] = t[:min(sh, h - yy), :min(sw, w - xx)]
    return out
canopy_src = base[470:770, 680:880]          # chão da mata entre as salas
grass_src = base[200:520, 1625:1790]         # chão do Coração da Sumaúma (sem trilha)
dirt_src = base[400:900, 1140:1186]          # trilha vertical
dirt_h = base[372:418, 560:1100]             # trilha horizontal
dirt_col = dirt_src.reshape(-1, 3).mean(0)
M = np.zeros((H, W, 3), np.uint8); M[:, :W0] = base
can = (tile(canopy_src, H, W - X0) * .62).astype(np.uint8)   # chão da mata, mais escuro (as árvores ficam por cima)
a = np.clip((np.arange(W - X0) - 20) / 150, 0, 1)[None, :, None]
M[:, X0:] = (M[:, X0:] * (1 - a) + can * a).astype(np.uint8)
yy, xx = np.mgrid[0:H, 0:W]
def noise(s, k=8):   # ruído suave com desvio 1 (s = suavidade em blocos de k px)
    g = ndimage.gaussian_filter(rng.standard_normal((H // k + 1, W // k + 1)), s); g = (g - g.mean()) / (g.std() + 1e-9)
    return np.kron(g, np.ones((k, k)))[:H, :W]
def grass_tex():   # grama no mesmo estilo do mapa original (manchas em 3 tons, tufinhos claros e pontinhos), sem repetição
    h2, w2 = H // 2 + 1, W // 2 + 1
    def nz(s): g = ndimage.gaussian_filter(rng.standard_normal((h2, w2)), s); return (g - g.mean()) / g.std()
    a, b = nz(4.5) + nz(1.8) * .35, nz(5.5) + nz(2) * .3
    c = np.zeros((h2, w2, 3)); c[:] = (67, 110, 55); c[a < -.55] = (54, 91, 46); c[(b > .75) & (a > -.3)] = (85, 133, 64)
    c = np.kron(c, np.ones((2, 2, 1)))[:H, :W]
    dots = rng.random((H, W)) < .012; c[dots] = c[dots] * .72
    G = np.array([[1, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 0]], bool)
    for _ in range(int(H * W / 900)):
        y_, x_ = int(rng.integers(0, H - 4)), int(rng.integers(0, W - 3)); sl = c[y_:y_ + 4, x_:x_ + 3]; sl[G] = sl[G] * .3 + np.array([176, 204, 156]) * .7
    return c.astype(np.uint8)

# ─── o rio (lateral leste) ───────────────────────────────────────────────────────────────────────────────────────────
RC = lambda y: 3392 + 38 * np.sin(y / 205 + .6) + 16 * np.sin(y / 71 + 2.1)    # centro do rio em cada altura
RW = lambda y: 78 + 10 * np.sin(y / 130 + 1.3)                                  # meia largura da água
rc, rw = RC(yy), RW(yy)
dx = np.abs(xx - rc) + noise(3, 4) * 3
water = dx < rw
bank = (dx < rw + 26) & ~water
# barranco de lama molhada (mais escuro e molhado perto da água)
t = np.clip((dx - rw) / 26, 0, 1)
mud = np.stack([70 + 40 * t, 50 + 30 * t, 34 + 18 * t], -1) * (.85 + .3 * ((noise(1.5, 2) > .3)))[..., None]
M[bank] = np.clip(mud[bank], 0, 255).astype(np.uint8)
# água: faixas de cor (pixel art) do fundo escuro ao raso perto da margem, com correnteza e reflexos
d = dx / rw                                   # 0 no meio, 1 na margem
band = np.clip((d + noise(4, 4) * .05) * 4, 0, 3.99).astype(int)
PAL = np.array([[20, 46, 52], [26, 60, 64], [36, 78, 78], [52, 100, 92]])
wc = PAL[band]
# correnteza: listras finas e onduladas descendo o rio (2 px de altura, a cada ~14 px)
st = ((yy + 7 * np.sin(xx / 23) + noise(4, 4) * 5) % 15 < 2) & (d < .85) & (noise(2, 4) > -.2)
wc[st] = wc[st] + [14, 20, 18]
# reflexos claros, curtos e horizontais
rf = ((noise(1, 2) > 2.4) & (d < .9))
rf = ndimage.binary_dilation(rf, structure=np.ones((1, 5)))
wc[rf] = [96, 150, 136]
# espuma na beira d'água
foam = (d > .9) & (d < 1.0) & ((xx // 2 + yy // 3) % 3 != 0)
wc[foam] = [168, 206, 188]
M[water] = np.clip(wc[water], 0, 255).astype(np.uint8)
# sombra da água junto ao barranco (o barranco "faz parede")
sh = water & (d > .78)
M[sh] = (M[sh] * .85).astype(np.uint8)

# ─── clareiras de cantos arredondados ────────────────────────────────────────────────────────────────────────────────
def clearing(x0, y0, x1, y1, r=80, amp=22):
    m = np.zeros((H, W), bool); m[y0 + r:y1 - r, x0 + r:x1 - r] = True
    dd = ndimage.distance_transform_edt(~m)                        # retângulo encolhido + raio = cantos redondos
    return (dd + noise(6, 4) * amp + noise(2, 4) * 5) < r
grass = grass_tex()
CL = []
for (x, y, w, h) in [(72, 25, 13, 10), (70, 4, 32, 14)]:
    x1 = (x + w) * T + 6 if x != 70 else 3420                   # a aldeia vai até o barranco do rio
    m = clearing(x * T - 6, y * T - 10, x1, (y + h) * T + 8) & ~water & ~bank & (xx < rc); CL.append(m)
    din = ndimage.distance_transform_edt(m)
    occ = np.clip(din / 46, 0, 1) * .45 + .55                     # sombra das árvores entrando na grama
    M[m] = (grass[m] * occ[m][:, None]).astype(np.uint8)
    rim = ndimage.binary_dilation(m, iterations=5) & ~m & ~water & ~bank
    M[rim] = (M[rim] * .55).astype(np.uint8)
VIL = CL[1]
# a aldeia desce até o barranco: a grama encosta na lama (sem mata entre os dois)

# terreiro de terra batida em volta da fogueira (85, 12)
cx, cy = 85 * T + 16, 12 * T + 8
n2 = ndimage.gaussian_filter(rng.standard_normal((H, W)), 6) * 60
terr = ((xx - cx) ** 2 + (yy - cy) ** 2 * 1.6 + n2 * 40) < 200 ** 2
terr = ndimage.gaussian_filter(terr.astype(float), 6)
lum = M.mean(2, keepdims=True) / 110
M = (M * (1 - terr[..., None] * .8) + (dirt_col[None, None] * lum * terr[..., None] * .8)).astype(np.uint8)
def seg(x0, y0, x1, y1, wpx=46):   # trilha reta: copia a trilha original na mesma direção (o grão da terra acompanha)
    m = np.zeros((H, W), bool); L = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for tt in np.linspace(0, 1, L):
        px, py = int(x0 + (x1 - x0) * tt), int(y0 + (y1 - y0) * tt); m[max(0, py - wpx // 2):py + wpx // 2, max(0, px - wpx // 2):px + wpx // 2] = True
    m = ndimage.binary_closing(m, iterations=3)
    e = ndimage.binary_dilation(m, iterations=3) & ~m; M[e] = (M[e] * .7).astype(np.uint8)
    tex = np.zeros((H, W, 3), np.uint8)
    if abs(y1 - y0) > abs(x1 - x0):
        sh_, sw = dirt_src.shape[:2]; c0 = (x0 + x1) // 2 - sw // 2
        for y_ in range(0, H, sh_): t_ = dirt_src[::-1] if (y_ // sh_) % 2 else dirt_src; tex[y_:y_ + sh_, c0:c0 + sw] = t_[:min(sh_, H - y_)]
        tex[:, c0 - wpx:c0] = tex[:, c0:c0 + 1]; tex[:, c0 + sw:c0 + sw + wpx] = tex[:, c0 + sw - 1:c0 + sw]
    else:
        sh_, sw = dirt_h.shape[:2]; c0 = (y0 + y1) // 2 - sh_ // 2
        for x_ in range(0, W, sw): t_ = dirt_h[:, ::-1] if (x_ // sw) % 2 else dirt_h; tex[c0:c0 + sh_, x_:x_ + sw] = t_[:, :min(sw, W - x_)]
        tex[c0 - wpx:c0] = tex[c0:c0 + 1]; tex[c0 + sh_:c0 + sh_ + wpx] = tex[c0 + sh_ - 1:c0 + sh_]
    M[m] = tex[m]
seg(1856, 976, 2512, 976); seg(2512, 976, 2512, 500)

# ─── mata: árvores carimbadas por profundidade ──────────────────────────────────────────────────────────────────────
def spr(name, s=1.0):
    im = Image.open(os.path.join(NM if name.startswith("am-") else ALD, name + ".png")).convert("RGBA")
    return im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.NEAREST) if s != 1 else im
AM = [f"am-tree{i}" for i in range(8)]
CANVAS = Image.fromarray(M).convert("RGBA")
forbid = water | bank | ndimage.binary_dilation(np.logical_or.reduce(CL) | VIL, iterations=8)
forbid[:, :X0 + 60] = True                                # a área antiga já tem a mata dela
# trilha: a mata não cobre o caminho entre as salas
forbid |= (xx > 2470) & (xx < 2556) & (yy > 18 * T - 20) & (yy < 25 * T + 20)
near = ndimage.distance_transform_edt(~(np.logical_or.reduce(CL) | VIL))
trees = []
for y in range(-40, H + 110, 34):
    for x in range(X0 + 40, W + 40, 40):
        px, py = x + int(rng.integers(-16, 17)), y + int(rng.integers(-12, 13))
        if 0 <= py < H and 0 <= px < W and forbid[py, px]: continue
        if px >= W or py >= H + 100: continue
        dn = near[min(H - 1, max(0, py)), min(W - 1, px)]
        r = rng.random()
        if dn < 130 and r < .22: k = (f"nat-palmeira{rng.integers(0, 4)}", 1.15)
        elif dn < 130 and r < .36: k = (f"nat-bananeira{rng.integers(0, 4)}", .85)
        elif r < .07: k = (f"nat-sumauma{rng.integers(0, 4)}", 1.45)
        elif r < .14: k = (f"nat-palmeira{rng.integers(0, 4)}", 1.05)
        else: k = (AM[rng.integers(0, 8)], 1.0 + rng.random() * .35)
        trees.append((py, px, k))
# margem do rio: touceiras de junco e algumas palmeiras/sumaúmas no barranco do outro lado
for y in range(10, H + 60, 46):
    for side in (-1, 1):
        if rng.random() < (.45 if side < 0 else .6): continue      # touceiras espaçadas (sem fileira)
        x = int(RC(y) + side * (RW(y) + 14 + rng.integers(0, 18)))
        trees.append((y + int(rng.integers(-10, 10)), x, (f"nat-margem{rng.integers(0, 4)}", .62)))
for y in range(40, H + 120, 120):
    x = int(RC(y) + RW(y) + 80 + rng.integers(0, 40))
    if x < W + 40: trees.append((y, x, (f"nat-sumauma{rng.integers(0, 4)}", 1.5) if rng.random() < .5 else (f"nat-palmeira{rng.integers(0, 4)}", 1.15)))
# sumaúmas gigantes nos cantos da aldeia e da trilha
for (x, y) in [(2210, 150), (2236, 610), (3170, 120), (2300, 860), (2716, 1150), (2236, 1130)]:
    trees.append((y, x, (f"nat-sumauma{rng.integers(0, 4)}", 1.75)))
trees.sort(key=lambda t_: t_[0])
front = []
ALLC = np.logical_or.reduce(CL) | VIL
for (py, px, (name, s)) in trees:
    im = spr(name, s); w, h = im.size; x0, y0 = px - w // 2, py - h
    # árvore que encosta na clareira (ou junco da margem) vai por cima do herói: lista "front"
    ys, xs = slice(max(0, y0), max(0, min(H, py + 4))), slice(max(0, x0), max(0, min(W, x0 + w)))
    touch = ALLC[ys, xs].any() if (ys.stop > ys.start and xs.stop > xs.start) else False
    if touch:   # quanto a copa invade a clareira: até ~2 tiles fica bonito (moldura); mais que isso tapa a aldeia
        rows = np.nonzero(ALLC[ys, xs].any(1))[0]
        if len(rows) and rows.max() - rows.min() > 64: continue
    if touch or name.startswith("nat-margem"):
        front.append([int(px), int(py), name, round(s, 3)]); continue
    sh_ = Image.new("RGBA", (int(w * .9), 14), (0, 0, 0, 0)); a_ = np.zeros((14, int(w * .9), 4), np.uint8)
    ey, ex = np.mgrid[0:14, 0:int(w * .9)]; inside = ((ex - w * .45) / (w * .45)) ** 2 + ((ey - 7) / 7) ** 2 < 1; a_[inside, 3] = 80
    CANVAS.alpha_composite(Image.fromarray(a_), (int(px - w * .45), int(py - 9)))
    CANVAS.alpha_composite(im, (x0, y0)) if x0 >= 0 and y0 >= 0 and x0 + w <= W and y0 + h <= H else CANVAS.paste(im, (x0, y0), im)
M = np.array(CANVAS.convert("RGB"))
dk = np.clip((near - 60) / 400, 0, 1) * .28; dk[:, :X0 + 60] = 0; dk[water | bank] = 0
M = (M * (1 - dk[..., None])).astype(np.uint8)
# vinheta suave em cima/embaixo da área nova
v = np.ones((H, W)); top = np.linspace(.35, 1, 120)
v[:120, X0:] *= top[:, None]; v[H - 120:, X0:] *= top[::-1][:, None]
M = (M * v[..., None]).astype(np.uint8)
meta = json.load(open(os.path.join(NM, "bqb-meta.json")))
meta["cols"] = 7
meta["front"] = [f for f in meta.get("front", []) if f[0] < X0 - 10] + front
json.dump(meta, open(os.path.join(NM, "bqb-meta.json"), "w"), separators=(",", ":"))
json.dump({"rio": [[int(y), round(float(RC(y)), 1), round(float(RW(y)), 1)] for y in range(0, H + 1, 32)]},
          open(os.path.join(ROOT, "scripts/art-src/aldeia-mapa-rio.json"), "w"), separators=(",", ":"))
for x in range(4, 7):
    for y in range(3):
        Image.fromarray(M[y * Z:min(H, (y + 1) * Z), x * Z:min(W, (x + 1) * Z)]).save(os.path.join(NM, f"bqb-{x}-{y}.png"), optimize=True)
Image.fromarray(M[:, 1900:]).save("/tmp/qa/bqb_novo.png")
print("ok", M.shape, "árvores", len(trees), "front", len(front))
