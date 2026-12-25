#!/usr/bin/env python3
"""Repinta o chão do Deserto Esquecido a partir dos blocos originais (scripts/art-src/desert-orig/dsb-*.png).
Cada sala ganha identidade própria: cor, textura (dunas, rachaduras, lajotas, pasto, cinzas...).
Só mexe em pixels de areia (não pinta sobre paredes, estrada, lago ou pirâmide). Idempotente."""
import os, json
import numpy as np, cv2
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/desert-orig")
OUT = os.path.join(ROOT, "assets/pixel-art/newmaps")
LV = json.load(open(os.path.join(ROOT, "scripts/desert_level.json"), encoding="utf-8"))
META = json.load(open(os.path.join(OUT, "dsb-meta.json")))
CH, T = META["chunk"], 32
W, H = META["cols"] * CH, META["rows"] * CH
rng = np.random.default_rng(216345)

full = np.zeros((H, W, 3), np.uint8)
for y in range(META["rows"]):
    for x in range(META["cols"]):
        full[y * CH:(y + 1) * CH, x * CH:(x + 1) * CH] = np.array(Image.open(f"{SRC}/dsb-{x}-{y}.png").convert("RGB"))
orig = full.copy()
f32 = full.astype(np.float32)

# --- máscara de areia (só ela é repintada) ---
r, g, b = [orig[..., i].astype(np.int16) for i in range(3)]
sand = (r > 160) & (r < 208) & (g > 105) & (g < 156) & (b > 34) & (b < 94) & ((g - b) >= 40) & ((r - g) >= 34) & ((r - g) <= 80)
sand = cv2.morphologyEx(sand.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)).astype(bool)

# --- 0) praça da pirâmide (p216.395): a pedra some aos poucos debaixo da areia soprada, sem a borda oval recortada, e fica no tom do deserto ---
_yy, _xx = np.mgrid[0:H, 0:W]
_e = np.sqrt(((_xx - 1328) / 291.0) ** 2 + ((_yy - 320) / 119.0) ** 2)
_r2 = np.random.default_rng(216395)
def _nz(s):
    n = cv2.GaussianBlur(_r2.random((H, W)).astype(np.float32), (0, 0), s); return (n - n.mean()) / n.std()
_rim = (orig[..., 0] < 100) & (orig[..., 0].astype(int) - orig[..., 2] >= 54) & (orig[..., 1] < 56)      # contorno do barranco: nunca pintar nele nem abaixo dele
_low = np.zeros((H, W), bool)
for _cx in range(1328 - 291, 1328 + 292):
    _k = np.where(_rim[395:470, _cx])[0]
    if _k.size: _low[395 + _k.min() - 1:, _cx] = True
plaza = (_e < 1.02) & ~sand & ~_low
_cov = plaza & ((_e + _nz(22) * .13 + _nz(5) * .045) > .74)          # montes grandes + franja miúda
_cov |= plaza & (_nz(15) > 1.55)                                       # algumas línguas de areia no meio
_src = orig[112:186, 1060:1400]; _src = np.vstack([_src, _src[::-1]]); _src = np.hstack([_src, _src[:, ::-1]])
_tile = np.tile(_src, (H // _src.shape[0] + 1, W // _src.shape[1] + 1, 1))[:H, :W]
f32[_cov] = _tile[_cov]
_mix = (np.clip((1.22 - _e) / .22, 0, 1) * (sand & ~_low & (_e > .9)))[..., None]   # emenda macia com a areia em volta
f32 = f32 * (1 - _mix) + _tile * _mix
_stone = plaza & ~_cov
_edge = _stone & cv2.dilate(_cov.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
for _a in (f32,):
    _a[_stone] = _a[_stone] * np.array([1.10, 1.0, .84], np.float32)
    _a[_edge] *= .72
orig = np.clip(f32, 0, 255).astype(np.uint8)
sand |= _cov

ROOMS = {r_["id"]: r_["rect"] for r_ in LV["rooms"]}
def rect_px(id_, pad=0):
    q = ROOMS[id_]
    return (max(0, (q["x"] - pad) * T), max(0, (q["y"] - pad) * T), min(W, (q["x"] + q["w"] + pad) * T), min(H, (q["y"] + q["h"] + pad) * T))
def room_mask(id_, pad=0):
    m = np.zeros((H, W), bool); x0, y0, x1, y1 = rect_px(id_, pad); m[y0:y1, x0:x1] = True; return m

# --- 1) grade de cor por sala (suave, com transição) ---
GRADE = {
    "deserto-acampamento": ((1.00, 0.96, 0.90), .55),
    "deserto-dunas": ((1.08, 1.05, 0.92), .70),
    "deserto-oasis": ((0.96, 1.04, 0.94), .6),
    "deserto-vila": ((0.94, 0.92, 0.94), .70),
    "deserto-poco": ((0.88, 0.86, 0.88), .70),
    "deserto-canion": ((1.04, 0.90, 0.85), .55),
    "deserto-mesa": ((1.05, 0.88, 0.82), .55),
    "deserto-piramide": ((0.95, 0.95, 1.05), .60),
}
acc = np.zeros((H, W, 3), np.float32); wsum = np.zeros((H, W), np.float32)
for id_, (mul, k) in GRADE.items():
    m = cv2.GaussianBlur(room_mask(id_, 1).astype(np.float32), (0, 0), 22) * k
    acc += m[..., None] * np.array(mul, np.float32); wsum += m
tot = np.maximum(wsum, 1.0)
mulmap = (acc + (1 - np.minimum(wsum, 1.0))[..., None] * 1.0) / np.maximum(wsum + (1 - np.minimum(wsum, 1.0)), 1e-6)[..., None]
f32 *= mulmap

def put(mask_xy, col, alpha=1.0, only_sand=True):
    """pinta pixels (lista de x,y) com cor, só onde há areia."""
    xs, ys = mask_xy
    ok = (xs >= 0) & (xs < W) & (ys >= 0) & (ys < H)
    xs, ys = xs[ok], ys[ok]
    if only_sand:
        k = sand[ys, xs]; xs, ys = xs[k], ys[k]
    c = np.array(col, np.float32)
    f32[ys, xs] = f32[ys, xs] * (1 - alpha) + c * alpha

def shade(xs, ys, mul):
    ok = (xs >= 0) & (xs < W) & (ys >= 0) & (ys < H); xs, ys = xs[ok], ys[ok]
    k = sand[ys, xs]; xs, ys = xs[k], ys[k]
    f32[ys, xs] *= mul

def floor_color(x, y):
    return f32[min(H - 1, max(0, y)), min(W - 1, max(0, x))]

# --- 2) dunas: faixas de sombra/luz e ondulações ---
def dune_bands(id_, n, rx=(70, 130), ry=(16, 30)):
    x0, y0, x1, y1 = rect_px(id_)
    for _ in range(n):
        cx, cy = rng.integers(x0 + 40, x1 - 40), rng.integers(y0 + 40, y1 - 40)
        a, bb = rng.integers(*rx), rng.integers(*ry)
        yy, xx = np.mgrid[cy - bb:cy + bb + 1, cx - a:cx + a + 1]
        e = ((xx - cx) / a) ** 2 + ((yy - cy) / bb) ** 2
        inside = e < 1
        lower = inside & (yy > cy - bb * 0.15 + (np.sin((xx - cx) / 17.0) * 3))
        upper = inside & ~lower
        shade(xx[lower], yy[lower], 0.90)   # lado da sombra
        shade(xx[upper], yy[upper], 1.07)   # crista iluminada

def ripples(id_, n, length=(14, 34), amp=1.2):
    x0, y0, x1, y1 = rect_px(id_)
    for _ in range(n):
        cx, cy = rng.integers(x0 + 20, x1 - 20), rng.integers(y0 + 20, y1 - 20)
        L = rng.integers(*length); ph = rng.random() * 6.28
        xs = np.arange(cx, cx + L); ys = (cy + np.round(np.sin(xs / 5.0 + ph) * amp)).astype(int)
        shade(xs, ys, 1.10); shade(xs, ys + 1, 0.86)

dune_bands("deserto-dunas", 26); ripples("deserto-dunas", 520)
dune_bands("deserto-acampamento", 6, (50, 90), (12, 20)); ripples("deserto-acampamento", 150)
dune_bands("deserto-oasis", 8, (50, 90), (12, 20)); ripples("deserto-oasis", 150)
dune_bands("deserto-piramide", 10, (60, 110), (14, 24)); ripples("deserto-piramide", 220)
ripples("deserto-canion", 120, (10, 24)); ripples("deserto-mesa", 120, (10, 24))

# --- 3) rachaduras (poço seco, mesa, cânion) ---
def cracks(id_, n, steps=(18, 60), col=0.60, branch=.12):
    x0, y0, x1, y1 = rect_px(id_)
    for _ in range(n):
        x, y = int(rng.integers(x0 + 20, x1 - 20)), int(rng.integers(y0 + 20, y1 - 20))
        ang = rng.random() * 6.28
        for _s in range(int(rng.integers(*steps))):
            ang += (rng.random() - .5) * .9
            x += int(round(np.cos(ang) * 1.6)); y += int(round(np.sin(ang) * 1.0))
            shade(np.array([x]), np.array([y]), col)
            shade(np.array([x]), np.array([y + 1]), 0.84)
            if rng.random() < branch:
                bx, by, ba = x, y, ang + (1.2 if rng.random() < .5 else -1.2)
                for _t in range(int(rng.integers(5, 16))):
                    ba += (rng.random() - .5) * .8
                    bx += int(round(np.cos(ba) * 1.6)); by += int(round(np.sin(ba)))
                    shade(np.array([bx]), np.array([by]), col)
cracks("deserto-poco", 46, col=0.55); cracks("deserto-mesa", 34, col=0.55); cracks("deserto-canion", 26, col=0.6)

# --- 4) lajotas (vila): praça + fundação de casa caída ---
def slabs(x0t, y0t, wt, ht, sw=24, sh=14, damage=.28):
    x0, y0 = x0t * T, y0t * T
    for j, yy in enumerate(range(y0, y0 + ht * T, sh)):
        off = (sw // 2) if j % 2 else 0
        for xx in range(x0 - off, x0 + wt * T, sw):
            if rng.random() < damage:   # lajota faltando/quebrada
                continue
            tone = 0.80 + rng.random() * .10
            xs, ys = np.meshgrid(np.arange(max(xx, x0), min(xx + sw, x0 + wt * T)), np.arange(yy, min(yy + sh, y0 + ht * T)))
            xs, ys = xs.ravel(), ys.ravel()
            # borda irregular
            k = rng.random(xs.size) > 0.02
            put((xs[k], ys[k]), (176 * tone, 160 * tone, 132 * tone), .85)
            # juntas escuras e brilho no topo
            jx = np.arange(max(xx, x0), min(xx + sw, x0 + wt * T)); put((jx, np.full_like(jx, yy + sh - 1)), (96, 80, 62), .9)
            put((jx, np.full_like(jx, yy)), (206, 190, 158), .6)
            jy = np.arange(yy, min(yy + sh, y0 + ht * T)); put((np.full_like(jy, xx + sw - 1), jy), (96, 80, 62), .9)
# p216.395: os retângulos de lajota da vila saíram (pareciam colados sobre a areia) — pedido do Rafael
# contorno de fundação (blocos) onde havia uma casa
def foundation(x0t, y0t, wt, ht):
    x0, y0, x1, y1 = x0t * T, y0t * T, (x0t + wt) * T, (y0t + ht) * T
    for xx in range(x0, x1, 10):
        if rng.random() < .25: continue
        for yy in (y0, y1 - 8):
            xs, ys = np.meshgrid(np.arange(xx, xx + 9), np.arange(yy, yy + 8)); xs, ys = xs.ravel(), ys.ravel()
            put((xs, ys), (150, 128, 100), .95); put((xs, np.full_like(xs, yy)), (196, 176, 140), .8); put((xs, np.full_like(xs, yy + 7)), (84, 68, 50), .9)
    for yy in range(y0, y1, 10):
        if rng.random() < .25: continue
        for xx in (x0, x1 - 8):
            xs, ys = np.meshgrid(np.arange(xx, xx + 8), np.arange(yy, yy + 9)); xs, ys = xs.ravel(), ys.ravel()
            put((xs, ys), (150, 128, 100), .95); put((xs, np.full_like(xs, yy + 8)), (84, 68, 50), .9)

# --- 5) acampamento: queimada em volta da fogueira + trilhas de roda ---
def burn(cx, cy, r):
    yy, xx = np.mgrid[cy - r:cy + r + 1, cx - r:cx + r + 1]
    d = np.sqrt((xx - cx) ** 2 + ((yy - cy) * 1.4) ** 2)
    ring = d < r
    k = ring & (rng.random(d.shape) < (1 - d / r) * 1.3)
    put((xx[k], yy[k]), (58, 46, 40), .7)
    k2 = ring & (d > r * .55) & (rng.random(d.shape) < .12)
    put((xx[k2], yy[k2]), (104, 84, 62), .8)
burn(43 * T + 16, 56 * T + 10, 56)
def trail(x0, y0, x1, y1, off=5):
    n = int(max(abs(x1 - x0), abs(y1 - y0)))
    t = np.linspace(0, 1, n); xs = (x0 + (x1 - x0) * t + np.sin(t * 9) * 5).astype(int); ys = (y0 + (y1 - y0) * t + np.sin(t * 7) * 3).astype(int)
    for o in (-off, off):
        shade(xs, ys + o, 0.80); shade(xs, ys + o + 1, 1.08)
trail(34 * T, 59 * T, 46 * T, 53 * T)

# --- 6) oásis: pasto, areia úmida e tufos em volta dos lagos ---
blue = (orig[..., 2].astype(np.int16) - orig[..., 0].astype(np.int16)) > 35
oas = room_mask("deserto-oasis", 1)
pond = blue & oas
def meadow(water, reach=84):
    dist = cv2.distanceTransform((~water).astype(np.uint8), cv2.DIST_L2, 5)
    wet = (dist > 0) & (dist < 12) & sand
    f32[wet] *= np.array([0.80, 0.82, 0.78], np.float32)
    grass = (dist >= 3) & (dist < reach) & sand
    prob = np.clip(1.15 - dist / reach, 0, 1) ** 1.3
    nz = cv2.GaussianBlur(rng.random((H, W)).astype(np.float32), (0, 0), 5); nz = (nz - nz.mean()) / nz.std()
    k = grass & (nz < (prob - 0.18) * 2.6)
    k = cv2.morphologyEx(k.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)).astype(bool) & grass
    t2 = cv2.GaussianBlur(rng.random((H, W)).astype(np.float32), (0, 0), 1.2); t2 = (t2 - t2.mean()) / t2.std()
    tone = t2[k]
    cols = np.where(tone[:, None] < -0.5, np.array([78, 118, 50], np.float32), np.where(tone[:, None] < 0.6, np.array([100, 138, 60], np.float32), np.array([124, 158, 74], np.float32)))
    f32[k] = f32[k] * .12 + cols * .88
    # borda escura do gramado (acabamento pixel-art)
    edge = k & ~cv2.erode(k.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    f32[edge] = np.array([66, 100, 44], np.float32)
    # tufos: pequenos tracinhos verticais mais claros
    ys, xs = np.nonzero(k & (rng.random((H, W)) < .012))
    for x, y in zip(xs, ys):
        for h in range(int(rng.integers(3, 6))):
            put((np.array([x]), np.array([y - h])), (148, 190, 88) if h else (96, 150, 60), 1.0, only_sand=False)
        put((np.array([x + 1]), np.array([y - 1])), (126, 172, 76), 1.0, only_sand=False)
        put((np.array([x - 1]), np.array([y - 1])), (126, 172, 76), 1.0, only_sand=False)
meadow(pond)
# segundo lago (sprite): elipse virtual
sec = np.zeros((H, W), np.uint8); cv2.ellipse(sec, (44 * T + 16, 22 * T - 18), (50, 26), 0, 0, 360, 1, -1)
meadow(sec.astype(bool), 46)
# gramado em volta do poço: raros, e pequenos tufos ao pé das palmeiras
for (c, rw) in [(38, 24), (35, 30), (50, 25), (29, 27)]:
    s_ = np.zeros((H, W), np.uint8); cv2.circle(s_, (c * T + 16, rw * T + 28), 8, 1, -1); meadow(s_.astype(bool), 17)

# --- 7) pirâmide: faixas de areia soprada contra as bordas da praça ---
ripples("deserto-piramide", 160, (20, 40), 1.6)

# --- granulado leve para quebrar a cor chapada ---
gr = (rng.random((H, W)) - .5) * 5.0
f32 += (gr * sand)[..., None]
out = np.clip(f32, 0, 255).astype(np.uint8)
# nunca mexer fora da areia nem em quem já não era areia (paredes, estrada, água, pirâmide)
keep = ~sand
# o tom por sala vale também nas bordas (muros/estrada) para não ficar um recorte
final = np.where(sand[..., None], out, np.clip(orig.astype(np.float32) * mulmap, 0, 255).astype(np.uint8))
# painéis pintados (pasto/lajotas/rachaduras) caem sobre a areia; o resto mantém o original com a grade de cor
# --- 8) p216.397: o planalto continua para CIMA do mapa (ds-topo.png, 256 px), para a pirâmide ficar ao fundo, atrás da arena, sem ser cortada ---
TP = 256; P_ = 128                                                      # a areia do planalto é um azulejo de 128 px: recupera pela mediana das cópias
_b = [full[y:y + P_, x:x + P_] for y in (0, 128, 256, 384) for x in list(range(0, 384, P_)) + list(range(2176, W, P_))] + [full[0:P_, x:x + P_] for x in list(range(384, 768, P_)) + list(range(1920, 2176, P_))]
_b = np.stack(_b).astype(np.float32)
_ok = _b.copy(); _top = [i for i in range(len(_b)) if i < 6 or i >= len(_b) - 5]  # as cópias da primeira linha têm a borda escura do mapa: não valem nas 4 primeiras linhas
_ok[_top, 0:4] = np.nan; tile = np.nanmedian(_ok, axis=0)
strip = np.tile(tile, (TP // P_, W // P_, 1)) * mulmap[6:7]
final[0:4] = np.clip(np.tile(tile, (1, W // P_, 1))[0:4] * mulmap[0:4], 0, 255).astype(np.uint8)   # some a linha escura que marcava o fim do mapa
topo = Image.fromarray(np.clip(strip, 0, 255).astype(np.uint8)).convert("RGBA")
def poe(tex, x, y, sc=1.0):                                              # (x, y) = pé do objeto; sombra macia para a direita, como no resto do mapa
    q = Image.open(f"{OUT}/{tex}.png").convert("RGBA"); q = q.resize((round(q.width * sc), round(q.height * sc)), Image.NEAREST)
    sh = np.zeros((TP, W), np.uint8); cv2.ellipse(sh, (x + q.width // 8, y - 4), (int(q.width * .5), max(5, q.height // 9)), 0, 0, 360, 95, -1)
    sh = cv2.GaussianBlur(sh, (0, 0), 3); k = np.zeros((TP, W, 4), np.uint8); k[..., :3] = (60, 30, 12); k[..., 3] = sh
    topo.alpha_composite(Image.fromarray(k)); topo.alpha_composite(q, (x - q.width // 2, y - q.height))
for o in sorted([("ds-mesa", 960, 150), ("ds-mesa2", 1720, 170), ("ds-mesa3", 700, 215), ("ds-mesa", 2010, 120), ("ds-mesa2", 420, 130), ("ds-boulder", 1090, 205), ("ds-boulder2", 1590, 90), ("ds-cactus", 1060, 110),
                 ("ds-cactus3", 1610, 215), ("ds-cactus2", 840, 85), ("ds-deadtree3", 1850, 225), ("ds-boulder4", 860, 235), ("ds-rockpile", 1500, 60), ("ds-boulder5", 1180, 70), ("ds-cactus4", 560, 215), ("ds-boulder3", 2160, 225)], key=lambda o: o[2]):
    poe(*o)
topo.convert("RGB").save(f"{OUT}/ds-topo.png")

for y in range(META["rows"]):
    for x in range(META["cols"]):
        Image.fromarray(final[y * CH:(y + 1) * CH, x * CH:(x + 1) * CH]).save(f"{OUT}/dsb-{x}-{y}.png")
print("OK — chão do deserto repintado")
