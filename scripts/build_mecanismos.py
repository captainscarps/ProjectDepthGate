#!/usr/bin/env python3
"""Mecanismos do cenário (p216.464): alavanca, caveira que se examina e placas de armadilha, legíveis de longe e na proporção do herói.
Pedestais e caveira vêm do pacote comprado "Catacombs Tileset" (CATACUMBAS_PACOTE aponta a pasta; ele não entra no repositório); ferro, latão e
gemas são pintados aqui. Saída: assets/pixel-art/puzzles/mec-<textura>.png, trocadas dentro das texturas antigas por scripts/source/mecanismos.js.
Uso: python3 -I scripts/build_mecanismos.py [--previa]"""
import os, sys
import numpy as np
from PIL import Image
import scipy.ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); O = "assets/pixel-art/puzzles/"
PK = os.environ.get("CATACUMBAS_PACOTE", "/tmp/catpack/49b11706-Catacombs_Tileset"); TB = lambda n: Image.open(f"{PK}/tile-B-0{n}.png").convert("RGBA")
def peca(n, x, y, w, h, k, s=.75, m=(1., 1., 1.)):
    im = TB(n).crop((x, y, x + w, y + h)); im = im.crop(im.getbbox()); a = np.array(im).astype(float); a[..., :3] *= a[..., 3:] / 255; W, H = round(im.width * k), round(im.height * k)
    z = np.stack([np.array(Image.fromarray(a[..., i].astype(np.float32)).resize((W, H), Image.LANCZOS)) for i in range(4)], -1); al = z[..., 3:]; z[..., :3] = np.clip(z[..., :3] / np.maximum(al, 1) * 255, 0, 255)
    g = z[..., :3].mean(2, keepdims=True); z[..., :3] = np.clip((g + (z[..., :3] - g) * s) * m, 0, 255); q = z[..., 3] > 118; z[..., 3] = q * 255; b = q & ~nd.binary_erosion(q); z[b, :3] *= .5; return z
def cola(T, a, x, y): h, w = a.shape[:2]; z = T[y:y + h, x:x + w]; e = a[..., 3] > 0; z[e] = a[e]
def tela(w, h): return np.zeros((h, w, 4))
def grade(T): return np.mgrid[:T.shape[0], :T.shape[1]].astype(float) + .5
def pinta(T, m, c): T[m, :3] = c; T[m, 3] = 255
def barra(T, p, q, r, cor, borda=(20, 17, 20)):                                       # cilindro: luz em cima e à esquerda
    yy, xx = grade(T); dx, dy = q[0] - p[0], q[1] - p[1]; L = np.hypot(dx, dy); t = np.clip(((xx - p[0]) * dx + (yy - p[1]) * dy) / L / L, 0, 1); ox, oy = xx - p[0] - t * dx, yy - p[1] - t * dy; d = np.hypot(ox, oy); pinta(T, d < r + 1, borda)
    f = (-ox * .8 - oy * .6) / r; m = d < r; T[m, :3] = np.clip(np.array(cor)[None] * (1 + .55 * np.round(f[m] * 2) / 2)[:, None], 0, 255)
def bola(T, x, y, r, cor, borda=(20, 14, 18), brilho=1):
    yy, xx = grade(T); d = np.hypot(xx - x, yy - y); pinta(T, d < r + 1, borda); m = d < r; f = 1 - np.hypot(xx - x + r * .35, yy - y + r * .4) / r; T[m, :3] = np.clip(np.array(cor)[None] * (1.0 + .75 * np.round(f[m] * 3) / 3)[:, None], 0, 255)
    if brilho: T[int(y - r * .45), int(x - r * .45)] = (255, 255, 255, 255)
def caixa(T, x, y, w, h, cor, luz=1.35, sombra=.55, borda=(18, 16, 20)):
    pinta(T, np.s_[y - 1:y + h + 1, x - 1:x + w + 1] if 0 else np.pad(np.ones((h + 2, w + 2), bool), ((y - 1, T.shape[0] - y - h - 1), (x - 1, T.shape[1] - x - w - 1))), borda); c = np.array(cor, float); T[y:y + h, x:x + w, :3] = c; T[y, x:x + w, :3] = c * luz; T[y:y + h, x, :3] = c * (luz * .9); T[y + h - 1, x:x + w, :3] = c * sombra; T[y:y + h, x + w - 1, :3] = c * sombra
FE, LA, PED = (104, 108, 120), (206, 154, 62), (98, 97, 106)
base = peca(3, 576, 288, 96, 96, .38, .8, (.74, .73, .76)); S = {}
def alavanca(on):
    W, H = 48, 60; T = tela(W, H); h, w = base.shape[:2]; X, Y = (W - w) // 2, H - 5 - h; cola(T, base, X, Y); cx, cy = W // 2, Y + 7
    caixa(T, cx - 11, cy - 3, 22, 6, FE); caixa(T, cx - 9, cy - 1, 18, 2, (24, 22, 28), 1, 1); [bola(T, cx + d, cy, 1.3, LA, brilho=0) for d in (-12.5, 12.5)]       # chapa de ferro com o rasgo
    lado = 1 if on else -1; q = (cx + lado * 13, cy - 19); barra(T, (cx + lado * 2, cy), q, 2.1, FE); barra(T, (cx + lado * 9, cy - 12.6), (cx + lado * 10.6, cy - 15), 3.0, LA); bola(T, q[0], q[1], 4.6, (52, 196, 130) if on else (214, 46, 40)); return T
S["cx-lever-off"], S["cx-lever-on"] = alavanca(0), alavanca(1)
def caveira(on):
    b = peca(3, 576, 672, 96, 96, .34, .8, (.74, .73, .77)); c = peca(4, 48, 0, 48, 48, .66, .7, (1, .97, .9)); W, H = 40, 60; T = tela(W, H); h, w = b.shape[:2]; cola(T, b, (W - w) // 2, H - 5 - h); hc, wc = c.shape[:2]; x0, y0 = (W - wc) // 2, H - 5 - h + 8 - hc; cola(T, c, x0, y0)
    z = T[y0:y0 + hc, x0:x0 + wc]; lum = z[..., :3].mean(2); esc = (lum < 78) & (z[..., 3] > 0); mi = nd.binary_erosion(z[..., 3] > 0, iterations=2); lb, n = nd.label(esc & mi); t = sorted(range(1, n + 1), key=lambda i: -(lb == i).sum())[:2]
    for i in t: yy, xx = nd.center_of_mass(lb == i); bola(T, x0 + xx + .5, y0 + yy + .5, 1.6, (90, 255, 226) if on else (255, 150, 48), brilho=0)
    return T
S["cx-hidden-off"], S["cx-hidden-on"] = caveira(0), caveira(1)
def espinhos(e):                                                                     # 0 recolhido · 1 avisando · 2 fora
    T = tela(34, 34); caixa(T, 2, 2, 30, 30, FE if e < 1 else (128, 92, 84)); caixa(T, 5, 5, 24, 24, (62, 60, 68), .8, 1.3); [bola(T, x, y, 1.2, LA, brilho=0) for x in (3.6, 30.4) for y in (3.6, 30.4)]
    for y in (10, 18, 26):
        for x in (10, 17, 24):
            bola(T, x, y, 2.1, (16, 13, 17), (30, 28, 34), 0)
            if e == 1: T[y - 2:y + 1, x - 1:x + 1, :3] = (214, 218, 228); T[y - 2, x - 1:x + 1, :3] = (255, 120, 90)
            if e == 2:
                for i in range(11): r = max(0, (i - 1) // 4); T[y - 10 + i, x - r - 1:x + r + 1] = (150, 156, 170, 255); T[y - 10 + i, x - r - 1] = (238, 242, 250, 255); T[y - 10 + i, x + r] = (92, 96, 112, 255)
                T[y - 10:y - 7, x - 1:x + 1, :3] = (176, 30, 30)
    return T
for e, k in enumerate(("trap-spikes", "trap-spikes-arm", "trap-spikes-out")): S[k] = espinhos(e)
T = tela(32, 32); yy, xx = grade(T); d = np.hypot(xx - 16, yy - 16); pinta(T, d < 15.5, (18, 16, 20)); pinta(T, d < 14.5, FE); T[(d < 14.5) & (xx + yy < 27), :3] = np.array(FE) * 1.3; pinta(T, d < 11, (26, 18, 18)); m = d < 9.5; T[m, :3] = np.stack([214 - d[m] * 10, 104 - d[m] * 9, 30 - d[m] * 2], -1).clip(0, 255)
for x in (9, 13, 18, 22): T[(d < 11) & (np.abs(xx - x - .5) < 1), :3] = (44, 40, 46)
T[(d < 11) & (np.abs(yy - 16) < 1), :3] = (58, 54, 60); [bola(T, 16 + np.cos(a) * 12.8, 16 + np.sin(a) * 12.8, 1.2, LA, brilho=0) for a in np.arange(8) * np.pi / 4]; S["trap-fire"] = T
T = tela(28, 28); caixa(T, 2, 2, 24, 24, PED); caixa(T, 5, 5, 18, 18, (72, 71, 80), .8, 1.25); bola(T, 14, 13, 6.2, LA, brilho=0); bola(T, 14, 13, 4.2, (20, 16, 20), (70, 46, 20), 0); caixa(T, 11, 20, 6, 5, (40, 36, 42), 1, 1); [bola(T, x, y, 1.1, LA, brilho=0) for x in (4.2, 23.8) for y in (4.2, 23.8)]; S["trap-dart"] = T
if __name__ == "__main__":
    for k, a in S.items(): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(f"{O}mec-{k}.png", optimize=True)
    if "--previa" in sys.argv:
        W = Image.new("RGB", (1500, 620), (70, 68, 70)); x = 10
        for k, a in S.items():
            im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); im = im.resize((im.width * 5, im.height * 5), 0); y = 20 if x < 1240 else 20
            if x + im.width > 1490: x = 10
            W.paste(im, (x, 20 if list(S).index(k) < 6 else 330), im); x = x + im.width + 12 if list(S).index(k) != 5 else 10
        W.save("/tmp/o.png")
