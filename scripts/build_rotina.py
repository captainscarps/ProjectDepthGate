#!/usr/bin/env python3
"""Rotina dos moradores (p216.447): monta assets/pixel-art/rotina/ a partir de art-src/rotina, das folhas do jogo e das direções já prontas.
g-<id>.png = 9 colunas × 3 linhas de 128 px: 0 lado (sempre olhando para a ESQUERDA) · 1 costas · 2 frente; quadro 0 parado, 1–8 andando.
casa-<id>.png, dorme-<bicho>.png, bigorna, barraca fechada e a placa. As medidas vão para scripts/source/rotina-dados.js (bloco GENTE)."""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D, A = "scripts/art-src/rotina/", "assets/pixel-art/"; O = A + "rotina/"; os.makedirs(O, exist_ok=True); C = 128
def dura(im, mn=10):
    a = np.array(im.convert("RGBA")); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); l, n = nd.label(a[..., 3] > 0, np.ones((3, 3)))
    if n > 1: s = nd.sum(a[..., 3] > 0, l, range(1, n + 1)); a[~np.isin(l, [i + 1 for i, v in enumerate(s) if v >= mn])] = 0
    a[a[..., 3] == 0] = 0; return a
def medida(a): ys, xs = np.nonzero(a[..., 3]); t = ys.min(); h = np.ptp(ys) + 1; c = ys <= t + h * .45; return xs[c].mean() * .5 + xs.mean() * .5, ys.max(), h
def grava(im, f): im.quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(f, optimize=True)
def quadros(im, w, h, L): n = im.width // w; return [im.crop((i % n * w, i // n * h, i % n * w + w, i // n * h + h)) for i in L]
def folha(n, linhas, alt=None):      # cada linha é posta na mesma altura, com o pé na linha 121 e o corpo no centro
    o = Image.new("RGBA", (C * 9, C * 3)); H = None
    for r, Q in enumerate(linhas):
        Q = [Image.fromarray(dura(q)) for q in Q]; x0, y0, h0 = medida(np.array(Q[0])); H = H or min(alt or h0, 104); s = H / h0
        for c, q in enumerate(Q):
            if abs(s - 1) > .01: q = Image.fromarray(dura(q.resize((round(q.width * s), round(q.height * s)), Image.LANCZOS)))
            a = np.array(q); x, y, _ = medida(a); x = x0 * s * .35 + x * .65; k = nd.shift(np.pad(a, ((0, max(0, C - a.shape[0])), (0, max(0, C - a.shape[1])), (0, 0))), (round(121 - y), round(64 - x), 0), order=0, cval=0)[:C, :C]; o.paste(Image.fromarray(k), (c * C, r * C))
    grava(o, O + f"g-{n}.png"); return round(H)
def fita(f): im = Image.open(f).convert("RGBA"); w = im.height; return [im.crop((i * w, 0, i * w + w, w)) for i in range(9)]
es = lambda L: [q.transpose(Image.FLIP_LEFT_RIGHT) for q in L]
def oito(a, n): return [a + round(i * n / 8) % n for i in range(8)]
GENTE = {}
for n in ("ferreiro", "farias", "sarah", "mercador", "scarps", "ziel", "esposa", "rapaz", "moca", "lavrador", "elfa"):
    if os.path.exists(D + n + "/walk-s.png"): GENTE[n] = folha(n, [fita(f"{D}{n}/{k}.png") for k in ("walk", "walk-n", "walk-s")])
def pinta(im, de, para):             # variação de roupa: troca as cores da folha original pelas da variação (mesmo quadro, mesmo pixel)
    a, b = np.array(de.convert("RGBA")), np.array(para.convert("RGBA")); m = (a[..., 3] > 200) & (b[..., 3] > 200); P, V = a[m][:, :3].astype(int), b[m][:, :3]
    q = np.array(im.convert("RGBA")); v = q[..., 3] > 0; c = q[v][:, :3].astype(int); u, inv = np.unique(c, axis=0, return_inverse=True); i = np.array([((P - k) ** 2).sum(1).argmin() for k in u]); k = P[i]; q[v, :3] = np.clip(V[i].astype(int) + (u - k), 0, 255)[inv.ravel()]; return Image.fromarray(q.astype(np.uint8))
PRONTAS = {   # id: (folha, w, h, parado, 1º andando, quantos, já olha para a esquerda, folha de direções, variação)
 "alline": ("npc/alline", 120, 180, 0, 24, 8, 0, "alline", None), "aprendiz": ("npc/aprendiz", 92, 66, 0, 10, 10, 0, "aprendiz", None), "carcereiro": ("npc/carcereiro", 86, 61, 0, 10, 10, 0, "carcereiro", None),
 "maria": ("npc/maria", 192, 192, 0, 32, 8, 1, "maria", None), "olivia": ("npc/olivia", 192, 192, 15, 0, 10, 0, "olivia", None), "paje": ("npc/paje", 47, 60, 24, 0, 8, 0, "paje", None), "menino": ("npc/menino", 64, 77, 0, 12, 12, 0, "menino", None),
 "elfo": ("valdrak/npc/elf-2-2", 128, 128, 0, 12, 12, 0, "elf-2", "npc/elf-2"), "feirante": ("valdrak/npc/peasant-3-3", 128, 128, 0, 12, 12, 0, "peasant-3", "npc/peasant-3"), "crianca": ("valdrak/npc/menino-1", 64, 77, 0, 12, 12, 0, "menino", "npc/menino"),
}
DR = json.loads(open("scripts/source/direcoes-data.js").read().split("=", 1)[1].strip().rstrip(";"))
for n, (f, w, h, p, a, q, e, d, v) in PRONTAS.items():
    im = Image.open(A + f + ".png").convert("RGBA"); L = quadros(im, w, h, [p] + oito(a, q)); L = L if e else es(L); dw, dh = DR[d][:2]; X = Image.open(f"{A}direcoes/{d}.png").convert("RGBA")
    if v: b = Image.open(A + v + ".png").convert("RGBA"); X = pinta(X, b.crop((0, 0, w * 6, h)), im.crop((0, 0, w * 6, h)))
    GENTE[n] = folha(n, [L, quadros(X, dw, dh, range(9)), quadros(X, dw, dh, range(9, 18))])
for n in ("ferreiro", "gatos", "mercador", "estalagem"):
    im = Image.fromarray(dura(Image.open(f"{D}portac-{n}-0.png"), 20)); im = im.crop(im.getbbox()); im.save(O + f"casa-{n}.png", optimize=True); print("casa", n, im.size)
for n, w, h, k in (("vacas", 112, 96, 3), ("porcos", 96, 72, 3), ("aves", 48, 48, 6)):
    o = Image.new("RGBA", (w * k, h)); [o.paste(Image.fromarray(dura(Image.open(f"{D}dorme-{n}-{i}.png"), 14)), (i * w, 0)) for i in range(k)]; grava(o, O + f"dorme-{n}.png")
for n in ("bigorna", "barraca-fechada"):
    if os.path.exists(f"{D}{n}-0.png"): Image.fromarray(dura(Image.open(f"{D}{n}-0.png"))).save(O + n + ".png", optimize=True)
if os.path.exists(D + "fechado-0.png"): Image.open(D + "fechado-0.png").save(O + "fechado.png", optimize=True)
f = "scripts/source/rotina-dados.js"; s = open(f).read() if os.path.exists(f) else "/*GENTE*/{}/*FIM*/"; i, k = s.index("/*GENTE*/") + 9, s.index("/*FIM*/"); open(f, "w").write(s[:i] + json.dumps(GENTE, separators=(",", ":"))[1:-1] + s[k:]); print(GENTE)
# ── chão do Refúgio: entrada de areia batida de cada porta nova até a praia (a partir da cópia guardada do chão de antes) ──
G0 = D + "ground-antes.png"; GR = A + "hub/village/ground.png"
if not os.path.exists(G0): Image.open(GR).save(G0)
im = Image.open(G0); modo = im.mode; a = np.array(im.convert("RGB")); b = a.copy(); rng = np.random.default_rng(7); verde = lambda p: int(p[1]) > int(p[0]) + 8
areia = a[812:838, 20:420]
for cx in (98, 221, 333, 480):
    for y in range(779, 822):
        m = 11 + round(2.2 * np.sin(y * .55 + cx) + (y - 779) * .12 + rng.integers(0, 2))
        for x in range(cx - m, cx + m + 1):
            if not verde(a[y, x]): continue
            b[y, x] = a[y, x] * .55 + np.array((52, 84, 30)) * .45 if x in (cx - m, cx + m) else areia[(y - 779) % 26, (x * 7 // 7 + cx) % 400]
Image.fromarray(b).save(GR, optimize=True); Image.fromarray(b[740:860, 30:560]).resize((1590, 360), 0).save("/tmp/dq/chao.png")
# ── heróis que moram no Refúgio: só as quatro direções andando (linhas 0–3 da folha deles), para não baixar a folha inteira ──
for c in ("warrior", "druid", "shaman", "mage", "archer", "necromancer", "rogue", "berserker", "hunter"):
    f = next(x for x in (f"{A}characters/{c}-pack-dirs.png", f"{A}characters/{c}-pack-t0-dirs.png") if os.path.exists(x)); im = Image.open(f).convert("RGBA"); grava(im.crop((0, 0, 1152, 512)), O + f"heroi-{c}.png"); print(c, im.size, os.path.getsize(O + f"heroi-{c}.png") // 1024, "KB")
