#!/usr/bin/env python3
"""Reforma das fases de pedra (Catacumbas, Fortaleza do Dragão, Ruínas) com a arte já composta de Port-Séverin, Irkal e Dunmere.
Só aparência: salas, sólidos, portas, enigmas, baús e inimigos continuam onde estavam (scripts/source/reforma.js).
Entrada: scripts/reforma-fases.json (retângulos das salas e corredores). Saída: assets/pixel-art/reforma/<fase>-{<sala>,cor,face,pecas}.png
Uso: python3 -I scripts/build_reforma.py [fase...]"""
import json, os, sys
import numpy as np
from PIL import Image, ImageFilter
import scipy.ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); B = "assets/pixel-art/"; O = B + "reforma/"; os.makedirs(O, exist_ok=True); FA = json.load(open("scripts/reforma-fases.json")); AT = {}
for d, p in (("severin", "sv"), ("irkal", "ik"), ("dunmere", "up")):
    i = 0
    while os.path.exists(f"{B}{d}/{p}-p{i}.json"):
        A = Image.open(f"{B}{d}/{p}-p{i}.png").convert("RGBA")
        for n, f in json.load(open(f"{B}{d}/{p}-p{i}.json"))["frames"].items(): f = f["frame"]; AT[p + ":" + n] = A.crop((f["x"], f["y"], f["x"] + f["w"], f["y"] + f["h"]))
        i += 1
def mapa(d, p, x, y, w, h):
    o = Image.new("RGB", (w, h))
    for cy in range(y // 512, (y + h - 1) // 512 + 1):
        for cx in range(x // 512, (x + w - 1) // 512 + 1): o.paste(Image.open(f"{B}{d}/{p}-{cx}-{cy}.png").convert("RGB"), (cx * 512 - x, cy * 512 - y))
    return np.array(o).astype(float)
def tom(a, s, m):
    g = a[..., :3].mean(2, keepdims=True); r = a.copy(); r[..., :3] = np.clip((g + (a[..., :3] - g) * s) * np.array(m), 0, 255); return r
def espelho(a): a = np.concatenate([a, a[:, ::-1]], 1); return np.concatenate([a, a[::-1]], 0)
def costura(src, ruim, W, H, p=96, ov=32, seed=3):                              # remonta um piso grande com recortes limpos, unidos pelo corte de menor diferença
    R = np.random.RandomState(seed); h, w = src.shape[:2]; I = np.pad(ruim.astype(np.int64).cumsum(0).cumsum(1), ((1, 0), (1, 0))); ok = [(y, x) for y in range(0, h - p, 4) for x in range(0, w - p, 4) if I[y + p, x + p] - I[y, x + p] - I[y + p, x] + I[y, x] == 0]; o = np.zeros((H + p, W + p, 3)); st = p - ov
    for Y in range(0, H, st):
        for X in range(0, W, st):
            C = [ok[R.randint(len(ok))] for _ in range(60)]; al = o[Y:Y + p, X:X + p]; best = min(C, key=lambda c: (((src[c[0]:c[0] + p, c[1]:c[1] + ov] - al[:, :ov]) ** 2).sum() if X else 0) + (((src[c[0]:c[0] + ov, c[1]:c[1] + p] - al[:ov]) ** 2).sum() if Y else 0)); b = src[best[0]:best[0] + p, best[1]:best[1] + p]; m = np.ones((p, p), bool)
            for lado in ((1,) if X else ()) + ((0,) if Y else ()):
                e = ((b - al) ** 2).sum(2); e = e[:, :ov] if lado else e[:ov].T; c = e.copy()
                for i in range(1, p): c[i] += np.minimum(np.minimum(np.r_[1e12, c[i - 1, :-1]], c[i - 1]), np.r_[c[i - 1, 1:], 1e12])
                k = int(c[-1].argmin())
                for i in range(p - 1, -1, -1):
                    if lado: m[i, :k] = 0
                    else: m[:k, i] = 0
                    if i: a = max(0, k - 1); k = a + int(c[i - 1, a:k + 2].argmin())
            al[m] = b[m]
    return o[:H, :W]
def ruido(h, w, e, seed): r = np.random.RandomState(seed).rand(h // e + 3, w // e + 3); return nd.zoom(r, e, order=3)[:h, :w]
def limpa(a): return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
# ── materiais ──
def mat(f):
    if f == "catacombs": p = tom(mapa("severin", "sv", 3950, 700, 1060, 480), .9, (1.08, .98, .84)); q = tom(mapa("severin", "sv", 4250, 632, 256, 48), .9, (1.05, .95, .82)); g = p.mean(2); l = nd.uniform_filter(g, 13); return costura(p, l < np.median(l) * .72, 1216, 960, 96, 32, 5), q
    if f == "fortress":
        a = mapa("irkal", "ik", 2892, 3552, 1368, 400); a = np.maximum(np.maximum(a[:, :576], a[:, 576:1152]), np.pad(a[:, 1152:], ((0, 0), (0, 576 - 216), (0, 0)))); p = tom(a, .55, (1.0, .74, .66)) * .86; q = tom(mapa("dunmere", "up", 2402, 4696, 256, 48), .5, (1.02, .82, .76)) * .86; return np.concatenate([p, p[::-1]], 0), q
    if f == "glacial":                                                          # lajes de Dunmere sem o musgo, azuladas; parede escura de Dunmere com gelo
        a = mapa("dunmere", "up", 1924, 4790, 760, 334); g = a.mean(2); ruim = nd.binary_dilation(a[..., 1] > a[..., 2] + 16, iterations=1) & False; ruim[:40] = 1; ruim[290:, :500] = 1; ruim[290:, 650:] = 1; return tom(costura(a, ruim, 1216, 960), .12, (.90, 1.06, 1.34)), tom(mapa("dunmere", "up", 2402, 4696, 256, 48), .2, (.98, 1.18, 1.50))
    a = mapa("dunmere", "up", 1924, 4790, 760, 334); g = a.mean(2); ruim = np.zeros(g.shape, bool)
    for x, y, w, h in ((80, 50, 120, 20), (320, 50, 120, 20), (560, 50, 200, 20), (40, 122, 110, 30), (690, 130, 70, 60), (70, 196, 150, 20), (555, 196, 130, 20), (0, 290, 110, 44), (120, 300, 120, 34), (310, 300, 180, 34), (660, 290, 100, 44), (0, 0, 760, 40)): ruim[y:y + h, x:x + w] = 1
    p = tom(costura(a, ruim, 1216, 960), .8, (.68, .76, .60)); s = mapa("irkal", "ik", 2880, 3390, 1400, 150); seg = [s[80:128, x:x + w] for x, w in ((128, 92), (600, 72), (752, 92))]; q = np.concatenate(seg, 1); l = nd.gaussian_filter1d(q.mean((0, 2)), 30, mode="wrap"); q = q * (78 / l)[None, :, None]; return p, tom(q, .25, (.90, 1.02, .76))
def face(q, piso, musgo):                                                       # 8 quadros de 32×64 no lugar do quadro único que se repetia
    q = q[:48, :256]; cap = piso[40:56, 60:316] * 1.25; cap[0] *= 1.4; cap[-2:] *= .35; q = q.copy(); q[:5] *= np.linspace(.5, 1, 5)[:, None, None]; q[-4:] *= np.linspace(1, .5, 4)[:, None, None]; a = np.concatenate([cap, q], 0)
    if musgo is not None:
        n = ruido(64, 256, 9, 5); y = np.arange(64)[:, None]; m = n > .40 + np.where(y < 18, .0, (y - 18) / 46); a[m] = musgo[:64, :256][m] * .9; b = nd.binary_dilation(m, iterations=1) & ~m; a[b] *= .6
    return a
P_ = {"catacombs": {k: "sv:" + k for k in ("caixaoP", "velaM", "candel", "ossos", "ossos2", "entulho", "coluna", "lap3", "lap4", "lap6", "cruz1", "jarro1", "caixaC", "barrilA", "caixE")} | {"estatua": "up:antepassado", "caixF": "sv:caixF", "caixG": "sv:caixG", "braseiro": "ik:braseiro0"},
 "fortress": {"dragao": "ik:mushussu", "estand": "up:aguiaP#0", "braseiro": "ik:braseiro0", "caixa": "up:caixA", "barril": "up:barrA", "entulho": "up:entB1", "entulho2": "up:entB3", "rocha": "up:rocB", "velaM": "sv:velaM", "coluna": "ik:pilarN", "toco": "ik:toco", "armas": "up:racM", "racE": "up:racE", "racS": "up:racS", "ossos": "sv:ossos", "ossos2": "sv:ossos2", "correntes": "ik:correntes", "elmos": "up:elmos", "bigorna": "up:bigorna", "armaA": "up:armC", "juiz": "ik:juiz", "barris": "up:barris"},
 "ruins": {"coluna": "sv:coluna", "colunaQ": "ik:coluna", "estatua": "up:antepassado", "fonte": "ik:fonteV", "velaM": "sv:velaM", "runaA": "up:runaA", "runaB": "up:runaB", "runaC": "up:runaC", "runaD": "up:runaD", "muro0": "up:muroP0", "muro1": "up:muroP1", "pedras": "up:pedras", "blocos": "up:entul1", "rocha": "up:entB1", "moita": "up:moi0", "moita2": "up:moi1", "samambaia": "up:sam0", "jarro": "ik:pithos", "cruz": "up:cruz", "estela": "ik:estela", "braseiro": "ik:braseiro0", "ruina": "sv:ruina1"},
 "glacial": {"estatua": "up:antepassado", "coluna": "sv:coluna", "ossos2": "sv:ossos2", "arvore": "sv:arvoreS", "estela": "up:runaB", "estand": "up:aguiaP#0", "cruz": "up:cruz", "muro0": "up:ruiA", "pedras": "up:rocB", "ruina": "sv:ruina1", "entulho": "up:entB1", "caixF": "sv:caixF", "caixG": "sv:caixG", "lap4": "sv:lap4", "lap6": "sv:lap6", "racE": "up:racE"}}
TOM = {"catacombs": (.9, (.88, .80, .69)), "fortress": (.6, (.84, .66, .60)), "ruins": (.75, (.72, .80, .62)), "glacial": (.35, (.88, 1.02, 1.24))}; VIVO = {"estand": (.9, (.95, .85, .85)), "moita": (1, (.9, .95, .8)), "moita2": (1, (.9, .95, .8)), "samambaia": (1, (.95, 1, .85)), "fonte": (1, (.85, .92, .8)), "velaM": (.9, (.9, .8, .7)), "ossos": (.9, (.85, .78, .7)), "ossos2": (.9, (.85, .78, .7))}
ESC = {("fortress", "rocha"): .5, ("fortress", "entulho"): .62, ("fortress", "entulho2"): .7, ("ruins", "rocha"): .5, ("catacombs", "caixF"): .74, ("catacombs", "caixG"): .74, ("ruins", "runaA"): .72, ("ruins", "runaB"): .72, ("ruins", "runaC"): .72, ("ruins", "runaD"): .72, ("ruins", "estatua"): .72, ("catacombs", "estatua"): .72, ("fortress", "juiz"): .8, ("ruins", "ruina"): .8, ("glacial", "estatua"): .72, ("glacial", "estela"): .72, ("glacial", "pedras"): .5, ("glacial", "entulho"): .62, ("glacial", "ossos2"): .6, ("glacial", "ruina"): .8, ("glacial", "arvore"): .8, ("glacial", "muro0"): .62}
def esc(im, k):
    a = np.array(im).astype(float); a[..., :3] *= a[..., 3:] / 255; f = lambda c: np.array(Image.fromarray(c.astype(np.float32)).resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)); z = np.stack([f(a[..., i]) for i in range(4)], -1); al = z[..., 3:]; z[..., :3] = z[..., :3] / np.maximum(al, 1) * 255; z[..., 3] = np.where(al[..., 0] > 127, 255, 0); return limpa(z)
# ── neve e gelo ──
NV = np.array(((118, 142, 186), (160, 184, 220), (198, 216, 240), (232, 242, 252)), float)
def neve(a, esp, seed):                                                         # neve pousada em tudo que aponta para cima, com a borda de baixo sombreada
    R = np.random.RandomState(seed); al = a[..., 3] > 0; o = a.copy(); h, w = al.shape; l = nd.gaussian_filter1d(R.rand(w), 1.6, mode="wrap"); l = (l - l.min()) / (np.ptp(l) + 1e-6)
    for x in range(w):
        topo = np.flatnonzero(al[:, x] & ~np.r_[False, al[:-1, x]])
        for k, y in enumerate(topo):
            fim = y
            while fim < h and al[fim, x]: fim += 1
            e = int(round(esp * (.45 + l[x]) * (1 if k == 0 else .6))); e = min(e, (fim - y) // 2)
            for i in range(e): o[y + i, x, :3] = NV[3] if i < e - 2 else NV[2] if i < e - 1 else NV[1]
    return o
def monte(w, h, seed):                                                          # monte de neve com luz vinda de cima
    R = np.random.RandomState(seed); x = np.linspace(-1, 1, w); perfil = np.clip(1 - np.abs(x) ** 2.4, 0, 1) ** .7 * (.72 + .28 * nd.gaussian_filter1d(R.rand(w), w / 9)[None][0] * 2); perfil = np.clip(perfil, 0, 1); o = np.zeros((h, w, 4)); n = ruido(h, w, 5, seed) - .5
    for c in range(w):
        t = h - perfil[c] * (h - 1)
        for y in range(h):
            if y < t or y > h - 1 - max(0, abs(x[c]) * 3 - 1.4) * 2: continue
            v = (y - t) / max(1, h - t) + n[y, c] * .5 + x[c] * .18; o[y, c, :3] = NV[3 if v < .30 else 2 if v < .66 else 1]; o[y, c, 3] = 255
    return o
def cristal(n):                                                                 # o cristal verde das cavernas em azul-gelo
    im = Image.open(B + "props-extra/" + n + ".png").convert("RGBA"); im = im.crop(im.getbbox()); a = np.array(im).astype(float); g = a[..., :3].max(2) / 255; v = a[..., 1] > a[..., 0] + 12; r = np.stack([np.interp(g, (0, .35, .7, .95), c) for c in ((14, 44, 118, 226), (24, 84, 184, 248), (52, 150, 236, 255))], -1); a[..., :3] = np.where(v[..., None], r, a[..., :3] * (.55, .7, 1.0)); a[~v & (a[..., 3] < 140), 3] = 0; return a
def preso():                                                                    # guerreiro antigo dentro do bloco de gelo
    W_, H_ = 46, 84; o = np.zeros((H_, W_, 4)); yy, xx = np.mgrid[:H_, :W_]; m = (xx >= 3 + np.maximum(0, 9 - yy) * .9) & (xx <= W_ - 4 - np.maximum(0, 14 - yy) * .8) & (yy >= 2) & (yy <= H_ - 2 - np.maximum(0, np.abs(xx - W_ / 2) - 17)); g = np.linspace(0, 1, H_)[:, None]; o[..., :3] = np.array((150, 200, 240)) * (1 - g[..., None]) + np.array((62, 104, 168)) * g[..., None]; s = np.array(esc(AT["up:antepassado"], .66)).astype(float); sh, sw = s.shape[:2]; y0, x0 = H_ - 6 - sh, (W_ - sw) // 2; z = o[y0:y0 + sh, x0:x0 + sw]; k = (s[..., 3:] > 0) * .62; z[..., :3] = z[..., :3] * (1 - k) + s[..., :3] * np.array((.45, .62, .9)) * k
    for a, b, t in ((8, 40, .55), (13, 46, .3), (31, 70, .28), (35, 74, .45)): f = np.abs(xx - (a + (yy - 8) * .10)) < 1.1; f &= (yy > 8) & (yy < b); o[f, :3] = o[f, :3] * (1 - t) + np.array((236, 248, 255)) * t
    o[..., 3] = m * 255.; b = m & ~nd.binary_erosion(m); o[b, :3] = (30, 54, 98); b2 = nd.binary_erosion(m) & ~nd.binary_erosion(m, iterations=2); o[b2, :3] = o[b2, :3] * .4 + np.array((190, 226, 250)) * .6; return neve(o, 6, 4)
# proporção com o herói (uns 46 px de altura): caixão de gente, castiçal na cintura, pilhas até o joelho
ESC |= {(f, n): k for f in FA for n, k in (("velaM", .56), ("ossos", .66), ("ossos2", .5), ("entulho", .56), ("entulho2", .56), ("braseiro", .78), ("estand", .84), ("correntes", .84), ("racE", .78), ("racS", .78), ("rocha", .42), ("ruina", .68), ("muro0", .5), ("muro1", .78), ("blocos", .66), ("cruz", .78), ("estela", .6), ("runaB", .6), ("runaD", .6), ("toco", .84))}
ESC |= {("catacombs", "caixF"): .58, ("catacombs", "caixG"): .58, ("catacombs", "caixaoP"): .86, ("catacombs", "caixaC"): .54, ("catacombs", "lap3"): .9, ("catacombs", "lap4"): .9, ("catacombs", "lap6"): .9, ("fortress", "caixa"): .76, ("fortress", "barril"): .8, ("ruins", "fonte"): .84, ("ruins", "colunaQ"): .84, ("glacial", "pedras"): .4, ("glacial", "arvore"): .7, ("glacial", "caixF"): .58, ("glacial", "caixG"): .58}
for f in sys.argv[1:] or [k for k in FA if k != "catacombs"]:                     # Catacumbas: scripts/build_catacumbas.py
    piso, q = mat(f); H, W = piso.shape[:2]; L = FA[f]; mus = None
    if f == "ruins": mus = tom(costura(mapa("dunmere", "up", 300, 3350, 620, 300), np.zeros((300, 620), bool), 512, 512, 64, 20, 8), 1.0, (.62, .78, .56))
    if f == "glacial":
        a = np.array(Image.open(B + "valdrak/map/ground-snow-full.png").convert("RGB").crop((1700, 1000, 2200, 1600))).astype(float); mus = tom(costura(a, nd.binary_dilation((a[..., 2] - a[..., 0] > 26) | (a[..., 0] < 200), iterations=3), 512, 512, 64, 20, 8), 1.1, (.74, .82, .93))
    def bake(x, y, w, h, seed, sala=1):
        yy, xx = np.mgrid[y:y + h, x:x + w]; t = piso[yy % H, xx % W].copy()
        d = np.minimum(np.minimum(np.arange(w), np.arange(w)[::-1])[None], np.minimum(np.arange(h), np.arange(h)[::-1])[:, None]).astype(float)
        t *= (1 + (ruido(h, w, 40, seed) - .5) * .28)[..., None]
        if mus is not None:
            n = ruido(h, w, 22, seed + 9) * .62 + ruido(h, w, 7, seed + 4) * .38 if f != "glacial" else ruido(h, w, 46, seed + 9) * .74 + ruido(h, w, 15, seed + 4) * .26; m = n > (.50 + np.clip(d / 210, 0, .20) if f != "glacial" else .40 + np.clip(d / 150, 0, .26)) + (0 if sala else .03); b = nd.binary_dilation(m, iterations=2) & ~m; 
            if f == "glacial": t[b] = t[b] * .45 + np.array((70, 96, 146)) * .55; t[m] = mus[yy % 512, xx % 512][m]; c = m & ~nd.binary_erosion(m, iterations=2); t[c] *= (.84, .88, .95)
            else: t[b] *= .62; t[m] = mus[yy % 512, xx % 512][m]
        if sala: t *= (np.clip(.60 + d / 46, 0, 1) * np.clip(.48 + np.arange(h) / 30, 0, 1)[:, None])[..., None]
        else: e = (np.arange(w), np.arange(w)[::-1]) if w <= 64 else (np.arange(h) , np.arange(h)[::-1]); k = np.clip(.55 + np.minimum(*e) / 22, 0, 1); t *= (k[None, :] if w <= 64 else k[:, None])[..., None]
        return limpa(t)
    sal = lambda im, n: im.quantize(160, dither=0).save(f"{O}{f}-{n}.png", optimize=True)
    for i, s in enumerate(L["salas"]): x, y, w, h = [v * 32 for v in s["r"]]; sal(bake(x, y, w, h, i + 1), s["id"])
    cw = max(c[2] for c in L["cor"]) * 32; C = Image.new("RGB", (cw, sum(c[3] for c in L["cor"]) * 32)); Y = 0
    for i, c in enumerate(L["cor"]): x, y, w, h = [v * 32 for v in c]; C.paste(bake(x, y, w, h, 50 + i, 0), (0, Y)); Y += h
    sal(C, "cor"); F8 = face(q, piso, mus if f != "glacial" else None)
    if f == "glacial":                                                          # beiral de neve com pingentes de gelo e neve acumulada no pé
        R = np.random.RandomState(6); F8[:13] = mus[40:53, :256]; F8[0:2] *= .82; l = 13 + np.round(nd.gaussian_filter1d(R.rand(256), 2, mode="wrap") * 6).astype(int)
        for x in range(256): F8[13:l[x], x] = NV[3]; F8[l[x], x] = NV[1]; F8[l[x] + 1:l[x] + 4, x] *= .5
        x = 3
        while x < 250:
            c, w_ = R.randint(5, 19), R.randint(2, 4)
            for i in range(c): k = max(1, int(round(w_ * (1 - i / c)))); F8[l[x] + i, x:x + k] = (206, 232, 250) if i < c * .6 else (150, 196, 236); F8[l[x] + i, x + k - 1] = (104, 150, 206)
            x += R.randint(5, 17)
        pe = 64 - np.round(np.clip(nd.gaussian_filter1d(R.rand(256), 9, mode="wrap") - .44, 0, 1) * 60).astype(int)
        for x in range(256): F8[pe[x]:, x] = NV[2]; F8[pe[x]:pe[x] + 1, x] = NV[3]
        T_ = piso[300:556, 300:556] * .36; n = ruido(256, 256, 32, 3) * .7 + ruido(256, 256, 9, 4) * .3; m = n > .56; T_[nd.binary_dilation(m, iterations=2)] *= .7; T_[m] = mus[:256, :256][m] * (.30, .35, .44); sal(limpa(T_), "teto")
    sal(limpa(F8), "face")
    P = {}
    for n, k in P_[f].items():
        im = AT[k]; im = esc(im, ESC[f, n]) if (f, n) in ESC else im; s, m = (.95, (.86, .94, 1.1)) if f == "glacial" and n == "estand" else TOM[f] if f == "glacial" else VIVO.get(n, TOM[f]); a = tom(np.array(im).astype(float), s, m)
        if n == "estand" and f != "glacial": z = (a[..., 2] > a[..., 0] * 1.05) & (a[..., 3] > 0); a[z, :3] = a[z][:, :3].mean(1, keepdims=True) * np.array((2.3, .62, .55))      # o pano azul vira vermelho; o brasão alado fica dourado
        if f == "ruins" and n in ("coluna", "colunaQ", "estatua", "estela", "cruz", "jarro", "braseiro"):       # limo que escorre de cima
            hh, ww = a.shape[:2]; z = (ruido(hh, ww, 6, 3) > .52 + np.arange(hh)[:, None] / hh * .25) & (a[..., 3] > 0) & (a[..., :3].mean(2) > 34); g = a[..., :3].mean(2, keepdims=True) * np.array((.74, 1.0, .46)); a[z, :3] = g[z]
        if f == "glacial": a = neve(a, {"ossos2": 2, "estand": 2, "racE": 3, "arvore": 3, "caixF": 4, "caixG": 4, "pedras": 7, "entulho": 6, "muro0": 7, "ruina": 6}.get(n, 5), len(n))
        P[n] = limpa(a)
    # tampo dos blocos de parede que ficam no meio das salas
    t = piso[100:132, 200:232] * 1.22; t[0] *= 1.35; t[-1] *= .5; P["tampo"] = limpa(np.dstack([t, np.full((32, 32), 255.)]))
    if f == "glacial":
        t[...] = mus[100:132, 200:232] * 1.02; t[-2:] *= .75; P["tampo"] = limpa(np.dstack([t, np.full((32, 32), 255.)])); P["monte"] = limpa(monte(34, 17, 2)); P["monte2"] = limpa(monte(24, 12, 5)); P["monteG"] = limpa(monte(46, 20, 9)); P["preso"] = esc(limpa(preso()), .84)
        for n, k, e in (("cristalG", "dx-crystal1-1", .95), ("cristal", "dx-crystal1-2", .84), ("cristal2", "dx-crystal1-3", 1)): P[n] = esc(limpa(cristal(k)), e)
    if f == "catacombs":
        for n, cx in (("tumA", "sv:caixao2"), ("tumB", "sv:caixaoA")):
            o = np.zeros((92, 72, 4)); o[24:58, 4:68, :3] = piso[300:334, 200:264] * 1.2; o[58:92, 4:68, :3] = q[14:48, 20:84] * 1.1; o[24:92, 4:68, 3] = 255; o[24:26, 4:68, :3] *= 1.35; o[56:60, 4:68, :3] *= 1.3; o[60:62, 4:68, :3] *= .35; o[23:92, 3] = o[23:92, 68] = (20, 15, 14, 255); o[23, 3:69] = o[91, 3:69] = (20, 15, 14, 255); o = limpa(o); c = limpa(tom(np.array(AT[cx]).astype(float), .9, (.92, .84, .72))); c = esc(c, min(1, 62 / c.width)); o.alpha_composite(c, (36 - c.width // 2, 54 - c.height)); P[n] = o
    x = y = lin = 0; F = {}; S = Image.new("RGBA", (512, 1024))
    for n, im in sorted(P.items(), key=lambda v: -v[1].height):
        if x + im.width + 2 > 512: x = 0; y += lin + 2; lin = 0
        S.paste(im, (x, y)); F[n] = {"frame": {"x": x, "y": y, "w": im.width, "h": im.height}}; x += im.width + 2; lin = max(lin, im.height)
    S.crop((0, 0, 512, y + lin)).save(f"{O}{f}-pecas.png", optimize=True); json.dump({"frames": F, "meta": {"size": {"w": 512, "h": y + lin}}}, open(f"{O}{f}-pecas.json", "w"), separators=(",", ":")); print(f, len(P), {n: i.size for n, i in P.items()})
