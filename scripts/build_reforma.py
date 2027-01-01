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
 "ruins": {"coluna": "sv:coluna", "colunaQ": "ik:coluna", "estatua": "up:antepassado", "fonte": "ik:fonteV", "velaM": "sv:velaM", "runaA": "up:runaA", "runaB": "up:runaB", "runaC": "up:runaC", "runaD": "up:runaD", "muro0": "up:muroP0", "muro1": "up:muroP1", "pedras": "up:pedras", "blocos": "up:entul1", "rocha": "up:entB1", "moita": "up:moi0", "moita2": "up:moi1", "samambaia": "up:sam0", "jarro": "ik:pithos", "cruz": "up:cruz", "estela": "ik:estela", "braseiro": "ik:braseiro0", "ruina": "sv:ruina1"}}
TOM = {"catacombs": (.9, (.88, .80, .69)), "fortress": (.6, (.84, .66, .60)), "ruins": (.75, (.72, .80, .62))}; VIVO = {"estand": (.9, (.95, .85, .85)), "moita": (1, (.9, .95, .8)), "moita2": (1, (.9, .95, .8)), "samambaia": (1, (.95, 1, .85)), "fonte": (1, (.85, .92, .8)), "velaM": (.9, (.9, .8, .7)), "ossos": (.9, (.85, .78, .7)), "ossos2": (.9, (.85, .78, .7))}
ESC = {("fortress", "rocha"): .5, ("fortress", "entulho"): .62, ("fortress", "entulho2"): .7, ("ruins", "rocha"): .5, ("catacombs", "caixF"): .74, ("catacombs", "caixG"): .74, ("ruins", "runaA"): .72, ("ruins", "runaB"): .72, ("ruins", "runaC"): .72, ("ruins", "runaD"): .72, ("ruins", "estatua"): .72, ("catacombs", "estatua"): .72, ("fortress", "juiz"): .8, ("ruins", "ruina"): .8}
def esc(im, k):
    a = np.array(im).astype(float); a[..., :3] *= a[..., 3:] / 255; f = lambda c: np.array(Image.fromarray(c.astype(np.float32)).resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)); z = np.stack([f(a[..., i]) for i in range(4)], -1); al = z[..., 3:]; z[..., :3] = z[..., :3] / np.maximum(al, 1) * 255; z[..., 3] = np.where(al[..., 0] > 127, 255, 0); return limpa(z)
for f in sys.argv[1:] or FA:
    piso, q = mat(f); H, W = piso.shape[:2]; L = FA[f]; mus = None
    if f == "ruins": mus = tom(costura(mapa("dunmere", "up", 300, 3350, 620, 300), np.zeros((300, 620), bool), 512, 512, 64, 20, 8), 1.0, (.62, .78, .56))
    def bake(x, y, w, h, seed, sala=1):
        yy, xx = np.mgrid[y:y + h, x:x + w]; t = piso[yy % H, xx % W].copy()
        d = np.minimum(np.minimum(np.arange(w), np.arange(w)[::-1])[None], np.minimum(np.arange(h), np.arange(h)[::-1])[:, None]).astype(float)
        t *= (1 + (ruido(h, w, 40, seed) - .5) * .28)[..., None]
        if mus is not None:
            n = ruido(h, w, 22, seed + 9) * .62 + ruido(h, w, 7, seed + 4) * .38; m = n > .50 + np.clip(d / 210, 0, .20) + (0 if sala else .03); b = nd.binary_dilation(m, iterations=2) & ~m; t[b] *= .62; t[m] = mus[yy % 512, xx % 512][m]
        if sala: t *= (np.clip(.60 + d / 46, 0, 1) * np.clip(.48 + np.arange(h) / 30, 0, 1)[:, None])[..., None]
        else: e = (np.arange(w), np.arange(w)[::-1]) if w <= 64 else (np.arange(h) , np.arange(h)[::-1]); k = np.clip(.55 + np.minimum(*e) / 22, 0, 1); t *= (k[None, :] if w <= 64 else k[:, None])[..., None]
        return limpa(t)
    sal = lambda im, n: im.quantize(160, dither=0).save(f"{O}{f}-{n}.png", optimize=True)
    for i, s in enumerate(L["salas"]): x, y, w, h = [v * 32 for v in s["r"]]; sal(bake(x, y, w, h, i + 1), s["id"])
    cw = max(c[2] for c in L["cor"]) * 32; C = Image.new("RGB", (cw, sum(c[3] for c in L["cor"]) * 32)); Y = 0
    for i, c in enumerate(L["cor"]): x, y, w, h = [v * 32 for v in c]; C.paste(bake(x, y, w, h, 50 + i, 0), (0, Y)); Y += h
    sal(C, "cor"); sal(limpa(face(q, piso, mus)), "face")
    P = {}
    for n, k in P_[f].items():
        im = AT[k]; im = esc(im, ESC[f, n]) if (f, n) in ESC else im; s, m = VIVO.get(n, TOM[f]); a = tom(np.array(im).astype(float), s, m)
        if n == "estand": z = (a[..., 2] > a[..., 0] * 1.05) & (a[..., 3] > 0); a[z, :3] = a[z][:, :3].mean(1, keepdims=True) * np.array((2.3, .62, .55))      # o pano azul vira vermelho; o brasão alado fica dourado
        if f == "ruins" and n in ("coluna", "colunaQ", "estatua", "estela", "cruz", "jarro", "braseiro"):       # limo que escorre de cima
            hh, ww = a.shape[:2]; z = (ruido(hh, ww, 6, 3) > .52 + np.arange(hh)[:, None] / hh * .25) & (a[..., 3] > 0) & (a[..., :3].mean(2) > 34); g = a[..., :3].mean(2, keepdims=True) * np.array((.74, 1.0, .46)); a[z, :3] = g[z]
        P[n] = limpa(a)
    # tampo dos blocos de parede que ficam no meio das salas
    t = piso[100:132, 200:232] * 1.22; t[0] *= 1.35; t[-1] *= .5; P["tampo"] = limpa(np.dstack([t, np.full((32, 32), 255.)]))
    if f == "catacombs":
        for n, cx in (("tumA", "sv:caixao2"), ("tumB", "sv:caixaoA")):
            o = np.zeros((92, 72, 4)); o[24:58, 4:68, :3] = piso[300:334, 200:264] * 1.2; o[58:92, 4:68, :3] = q[14:48, 20:84] * 1.1; o[24:92, 4:68, 3] = 255; o[24:26, 4:68, :3] *= 1.35; o[56:60, 4:68, :3] *= 1.3; o[60:62, 4:68, :3] *= .35; o[23:92, 3] = o[23:92, 68] = (20, 15, 14, 255); o[23, 3:69] = o[91, 3:69] = (20, 15, 14, 255); o = limpa(o); c = limpa(tom(np.array(AT[cx]).astype(float), .9, (.92, .84, .72))); c = esc(c, min(1, 62 / c.width)); o.alpha_composite(c, (36 - c.width // 2, 54 - c.height)); P[n] = o
    x = y = lin = 0; F = {}; S = Image.new("RGBA", (512, 1024))
    for n, im in sorted(P.items(), key=lambda v: -v[1].height):
        if x + im.width + 2 > 512: x = 0; y += lin + 2; lin = 0
        S.paste(im, (x, y)); F[n] = {"frame": {"x": x, "y": y, "w": im.width, "h": im.height}}; x += im.width + 2; lin = max(lin, im.height)
    S.crop((0, 0, 512, y + lin)).save(f"{O}{f}-pecas.png", optimize=True); json.dump({"frames": F, "meta": {"size": {"w": 512, "h": y + lin}}}, open(f"{O}{f}-pecas.json", "w"), separators=(",", ":")); print(f, len(P), {n: i.size for n, i in P.items()})
