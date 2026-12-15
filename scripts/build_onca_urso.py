#!/usr/bin/env python3
"""Bichos novos do Caçador (p216.264) a partir de desenhos que já existem, só com cor nova:
  • Onça-pintada: a Pantera Negra do Druida (druid-pantera-body.png, 39 quadros no formato do herói) recolorida —
    pelagem dourada pelo brilho do desenho, barriga clara, rosetas pretas presas ao corpo de cada quadro — e remontada
    no formato de inimigo/companheiro (8 colunas: andar 0–7, parada 8–15, preparo 16–19, golpe 20–23, dano 24–27,
    morte 32–39) → assets/pixel-art/enemies/v2/hunter-onca.png.
  • Urso-pardo: o Urso Glacial (mk3e-frost-wolf.png, já no formato de inimigo) com pelo branco → marrom e as runas
    de gelo apagadas → assets/pixel-art/enemies/v2/hunter-urso.png.
Uso: python3 scripts/build_onca_urso.py"""
import os, json
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = os.path.join(ROOT, "assets/pixel-art/characters"); EN = os.path.join(ROOT, "assets/pixel-art/enemies/v2")
def pal_map(t, pal):
    x = t * (len(pal) - 1); i = np.clip(x.astype(int), 0, len(pal) - 2); f = (x - i)[..., None]; return pal[i] * (1 - f) + pal[i + 1] * f
# ── Onça ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
a = np.array(Image.open(os.path.join(CH, "druid-pantera-body.png")).convert("RGBA")).astype(np.float32)
al = a[..., 3] > 40; L = a[..., :3].mean(-1); lo, hi = np.percentile(L[al], [3, 99.5])
t = np.clip((L - lo) / (hi - lo), 0, 1) ** 1.0
eye = (a[..., 1] > a[..., 0] + 25) & (a[..., 1] > 90)
PAL = np.array([[44, 22, 8], [132, 66, 18], [198, 116, 34], [226, 156, 62], [242, 198, 124]], np.float32)
CREME = np.array([238, 222, 186], np.float32)
rng = np.random.default_rng(11); N = 42
pts = np.c_[rng.uniform(.08, .8, N), rng.uniform(.2, .75, N)]; rad = rng.uniform(.026, .036, N)
on = a.copy(); yy, xx = np.mgrid[0:128, 0:128]
for k in range(a.shape[1] // 128):
    sl = slice(k * 128, (k + 1) * 128); m = al[:, sl]; ys, xs = np.nonzero(m)
    if not len(ys): continue
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); u = (xx - x0) / max(1, x1 - x0); v = (yy - y0) / max(1, y1 - y0)
    c = pal_map(t[:, sl], PAL)
    bel = np.clip((v - .62) / .14, 0, 1)[..., None] * (t[:, sl] > .3)[..., None] * .4   # barriga e parte de baixo mais claras
    c = c * (1 - bel) + CREME * bel
    ring = np.zeros((128, 128), bool); fill = np.zeros((128, 128), bool)
    for (pu, pv), r in zip(pts, rad):
        d = np.hypot(u - pu, (v - pv) * 1.25); ring |= (d < r) & (d > r * .55); fill |= d < r * .55
    body = m & (v > .16) & (v < .78) & (t[:, sl] > .12)
    c[ring & body] = c[ring & body] * .32
    c[fill & body] = c[fill & body] * .82
    c[eye[:, sl]] = a[:, sl][eye[:, sl]][:, :3]
    on[:, sl, :3] = np.where(m[..., None], c, a[:, sl, :3])
J = json.load(open(os.path.join(CH, "druid-pack.json"))); M = J.get("map", J)
def fr(name):
    v = M.get(name); return v if isinstance(v, list) else [v] if v is not None else []
walk, run, idle = fr("walk"), fr("run"), fr("idle") + fr("idlevar")
# p216.341: andar = 6 quadros distintos em 0–5 (antes eram 8 slots com quadros repetidos → patas travando);
# correr = 6 quadros distintos em 40–45 (linha nova); parada = 6 quadros em 8–13.
seq = {0: walk[:6], 8: idle[:6], 16: [fr("windupA")[0], fr("windup")[0], fr("windup")[0], fr("windup")[0]], 20: [fr("hitA")[0], fr("hit")[0], fr("hit")[0], fr("recovery")[0]],
       24: [fr("hurt")[0], fr("hurtB")[0], fr("hurt")[0], fr("hurtB")[0]], 32: [fr("deathA")[0], fr("deathA")[0], fr("deathB")[0], fr("deathB")[0], fr("deathC")[0], fr("deathC")[0], fr("deathC")[0], fr("deathC")[0]],
       40: run[:6]}
sheet = np.zeros((6 * 128, 8 * 128, 4), np.uint8)
for s0, lst in seq.items():
    for j, f in enumerate(lst):
        i = s0 + j; sheet[(i // 8) * 128:(i // 8 + 1) * 128, (i % 8) * 128:(i % 8 + 1) * 128] = on[:, f * 128:(f + 1) * 128].astype(np.uint8)
Image.fromarray(sheet).save(os.path.join(EN, "hunter-onca.png"), optimize=True); print("onça", {k: v for k, v in seq.items()})
# ── Urso-pardo ───────────────────────────────────────────────────────────────────────────────────────────────────────
from scipy import ndimage
b = np.array(Image.open(os.path.join(EN, "mk3e-frost-wolf.png")).convert("RGBA")).astype(np.float32)
H, W = b.shape[:2]
for k in range((H // 128) * (W // 128)):   # tira os espinhos de gelo das costas: picos estreitos no contorno de cima
    r0, c0 = (k // (W // 128)) * 128, (k % (W // 128)) * 128; f = b[r0:r0 + 128, c0:c0 + 128]; m = f[..., 3] > 40
    if m.sum() < 50: continue
    top = np.where(m.any(0), m.argmax(0), 128).astype(float)
    sm = ndimage.minimum_filter1d(ndimage.maximum_filter1d(top, 19), 19)   # abertura: some o que é pico fino
    cut = np.arange(128)[:, None] < (sm[None, :] - 1); cut &= m
    f[cut] = 0
    m2 = f[..., 3] > 40; edge = m2 & ~ndimage.binary_erosion(m2) & (np.arange(128)[:, None] <= sm[None, :] + 2)
    f[edge, :3] = [26, 16, 10]
al = b[..., 3] > 40; L = b[..., :3].mean(-1)
lo, hi = np.percentile(L[al], [2, 99.5]); t = np.clip((L - lo) / (hi - lo), 0, 1) ** 1.15
PB = np.array([[22, 13, 8], [62, 36, 20], [104, 64, 34], [146, 98, 56], [184, 136, 88]], np.float32)
out = b.copy(); out[..., :3] = np.where(al[..., None], pal_map(t, PB), b[..., :3])
dente = al & (L > 225) & (b[..., 0] > 200)                     # dentes e garras claros continuam claros
out[dente, :3] = [226, 214, 190]
Image.fromarray(out.astype(np.uint8)).save(os.path.join(EN, "hunter-urso.png"), optimize=True); print("urso", out.shape)
