#!/usr/bin/env python3
"""Cemitério dos Esquecidos com a arte da Floresta Morta (p216.257) — sem gastar créditos: recorta da Floresta Morta
pintada (scripts/art-src/morta/cena.png) pedaços limpos de chão (terra cinza com capim seco e folhas), de mata (muralha
de árvores mortas) e de trilha (lajes no barro), longe de objetos e de colisões pintadas, e monta texturas
contínuas de 512 px (assets/pixel-art/endless/gyp-chao-t.png, gyp-mata-t.png) e a tira de trilha (gyp-trilha.png). O cemitério do
Infinito (graveyard.js) monta o chão de cada andar com esses pedaços.
Uso: python3 scripts/build_gy_pintado.py"""
import os, json, re, importlib.util
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets/pixel-art/endless"); RAW = os.path.join(ROOT, "scripts/art-src/morta"); P = 128; T = 32
sp = importlib.util.spec_from_file_location("g", os.path.join(ROOT, "scripts/gerar_morta_cena.py")); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
m = g.piso(); R, C = m.shape
cena = np.array(Image.open(os.path.join(ROOT, "scripts/art-src/morta/cena.png")).convert("RGB")).astype(np.float32)
SOL = json.loads(re.search(r"__MC_SOL = (\[.*\]);", open(os.path.join(ROOT, "scripts/source/morta-cena-dados.js")).read()).group(1))
busy = np.zeros(cena.shape[:2], bool)
for x, y, w, h in SOL: busy[max(0, int(y - h / 2 - 40)):int(y + h / 2 + 24), max(0, int(x - w / 2 - 24)):int(x + w / 2 + 24)] = True
def dist(mask):
    from scipy import ndimage
    return ndimage.distance_transform_edt(mask)
dchao = dist(m); dmata = dist(~m)
def tira(nome, ok, n, passo=32):
    cand = []
    for y in range(0, cena.shape[0] - P, passo):
        for x in range(0, cena.shape[1] - P, passo):
            if not ok(x, y): continue
            b = cena[y:y + P, x:x + P]; lum = b.mean(-1)
            # menos "coisas": pouco contraste forte (ossos, lápides) e tom perto da média
            cand.append((float((np.abs(lum - np.median(lum)) > 45).mean() + (lum < 38).mean() * 2 + ((b[..., 0] - b[..., 2]) > 14).mean() * 3), x, y))
    cand.sort(); pick = []
    for s, x, y in cand:
        if all(abs(x - a) >= P or abs(y - b) >= P for _, a, b in pick): pick.append((s, x, y))
        if len(pick) >= n: break
    im = Image.new("RGB", (P * len(pick), P))
    for i, (_, x, y) in enumerate(pick): im.paste(Image.fromarray(cena[y:y + P, x:x + P].astype(np.uint8)), (i * P, 0))
    im.save(os.path.join(RAW, f"gyp-{nome}.png"), optimize=True); print(nome, len(pick), [p[1:] for p in pick])
tc = lambda x, y: (y // T, x // T)
def chao(x, y):
    r0, c0 = y // T, x // T; r1, c1 = (y + P - 1) // T, (x + P - 1) // T
    if not m[r0:r1 + 1, c0:c1 + 1].all(): return False
    if busy[y:y + P, x:x + P].any(): return False
    return dchao[r0:r1 + 1, c0:c1 + 1].min() >= 2
def mata(x, y):
    r0, c0 = y // T, x // T; r1, c1 = (y + P - 1) // T, (x + P - 1) // T
    return (~m[r0:r1 + 1, c0:c1 + 1]).all() and dmata[r0:r1 + 1, c0:c1 + 1].min() >= 2
tira("chao", chao, 8, 16)
tira("mata", mata, 8, 32)
# trilha: corredores verticais e horizontais novos (lajes no barro) — tiras de 64 px de largura, repetidas
tr = []
for (x, y, w, h) in [(13, 36, 3, 8), (13, 40, 3, 4)]:
    tr.append(cena[y * T:y * T + P, x * T + 16:x * T + 16 + 64])
im = Image.new("RGB", (64 * len(tr), P))
for i, a in enumerate(tr): im.paste(Image.fromarray(a.astype(np.uint8)), (i * 64, 0))
im.save(os.path.join(OUT, "gyp-trilha.png"), optimize=True); print("trilha", len(tr))

# ── texturas contínuas (repetem sem emenda): pedaços espalhados num quadro de 512 px que "dá a volta" nas bordas,
#    cada um com borda suave; onde se sobrepõem, vale mais o miolo de cada pedaço (sem borrar)
def costura(nome, idx, N=512, n=110, seed=3, ex=3):
    src = np.array(Image.open(os.path.join(RAW, f"gyp-{nome}.png")).convert("RGB")).astype(np.float32)
    rng = np.random.default_rng(seed); acc = np.zeros((N, N, 3), np.float32); wsum = np.zeros((N, N, 1), np.float32)
    yy, xx = np.mgrid[0:P, 0:P]; d = np.minimum(np.minimum(xx, P - 1 - xx), np.minimum(yy, P - 1 - yy)) / (P / 2)
    w0 = (np.clip(d / .55, 0, 1) ** 2)[..., None] ** ex + 1e-4
    for k in range(n):
        i = idx[rng.integers(len(idx))]; p = src[:, i * P:(i + 1) * P]
        if rng.random() < .5: p = p[:, ::-1]
        if k < n // 2: x, y = rng.integers(N), rng.integers(N)
        else:   # depois, sempre onde ainda falta cobrir
            cov = wsum[..., 0]; yy0, xx0 = np.unravel_index(np.argmin(cov + rng.random(cov.shape) * 1e-3), cov.shape); x, y = (xx0 - P // 2) % N, (yy0 - P // 2) % N
        tile = np.zeros((N, N, 3), np.float32); wt = np.zeros((N, N, 1), np.float32)
        tile[:P, :P] = p * w0; wt[:P, :P] = w0
        acc += np.roll(tile, (y, x), (0, 1)); wsum += np.roll(wt, (y, x), (0, 1))
    out = acc / np.maximum(wsum, 1e-6)
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(os.path.join(OUT, f"gyp-{nome}-t.png"), optimize=True); print("contínua", nome)
costura("chao", [0, 1, 2, 3, 5, 6, 7]); costura("mata", [0, 1, 2, 3, 4, 5, 6], seed=5, ex=9)
