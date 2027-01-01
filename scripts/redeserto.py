#!/usr/bin/env python3
"""Deserto Esquecido com a arte de Irkal: areia de dunas, terra rachada, encostas de arenito, calçada antiga, lago e rochas. Troca só o desenho:
paredes, objetos, portas e enigmas ficam onde estavam (grade em scripts/refloresta-grades.json, chave temple).
Saída: newmaps/dsb-X-Y.png, ds-topo.png e as peças ds-* redesenhadas (mesma tela e mesmo pé). Originais: commit ORIG.
Uso: python3 -I scripts/redeserto.py"""
import io, json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
import scipy.ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, "scripts"); B = "assets/pixel-art/"; ORIG = "1f68bae4"; R = np.random.RandomState(12)
def velho(p): return Image.open(io.BytesIO(subprocess.run(["git", "show", f"{ORIG}:{B}{p}"], capture_output=True, check=True).stdout)).convert("RGBA")
AT = {}
for d, p in (("irkal", "ik"), ("severin", "sv"), ("dunmere", "up")):
    i = 0
    while os.path.exists(f"{B}{d}/{p}-p{i}.json"):
        A = Image.open(f"{B}{d}/{p}-p{i}.png").convert("RGBA")
        for n, f in json.load(open(f"{B}{d}/{p}-p{i}.json"))["frames"].items(): f = f["frame"]; AT[p + ":" + n] = A.crop((f["x"], f["y"], f["x"] + f["w"], f["y"] + f["h"]))
        i += 1
def mapa(x, y, w, h):
    o = Image.new("RGB", (w, h))
    for cy in range(y // 512, (y + h - 1) // 512 + 1):
        for cx in range(x // 512, (x + w - 1) // 512 + 1): o.paste(Image.open(f"{B}irkal/ik-{cx}-{cy}.png").convert("RGB"), (cx * 512 - x, cy * 512 - y))
    return np.array(o).astype(np.float32)
src = open("scripts/build_reforma.py").read(); ns = {"np": np, "nd": nd}; i = src.index("def costura("); exec(src[i:src.index("def ruido(", i)], ns); costura = ns["costura"]
def ruido(h, w, e, s, o=3): r = np.random.RandomState(s).rand(h // e + 4, w // e + 4).astype(np.float32); return nd.zoom(r, e, order=o)[:h, :w]
def esc(im, k, flip=0):
    im = im.crop(im.getbbox()); a = np.array(im).astype(float); a[..., :3] *= a[..., 3:] / 255; w, h = max(1, round(im.width * k)), max(1, round(im.height * k)); z = np.stack([np.array(Image.fromarray(a[..., i].astype(np.float32)).resize((w, h), Image.LANCZOS)) for i in range(4)], -1); al = z[..., 3:]; z[..., :3] = np.clip(z[..., :3] / np.maximum(al, 1) * 255, 0, 255); z[..., 3] = np.where(al[..., 0] > 120, 255, 0); return z[:, ::-1] if flip else z
def tom(a, m): o = a.copy(); o[..., :3] = np.clip(o[..., :3] * np.array(m), 0, 255); return o
im8 = lambda a: Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
T = 32; G = np.array([[c == "#" for c in l] for l in json.load(open("scripts/refloresta-grades.json"))["temple"]]); ROWS, COLS = G.shape; EX = 256; H, W = ROWS * T + EX, COLS * T
# ── materiais ──
def limpo(a, k): l = nd.uniform_filter(a.mean(2), 3); return nd.binary_dilation(nd.binary_opening(l < np.median(l) * k, iterations=3), iterations=5)   # só as sombras de objetos, não as rachaduras
a = mapa(0, 3362, 850, 650); DUNA = costura(a, limpo(a, .76), 1100, 900, 84, 30, 4); b = mapa(20, 2112, 920, 190); TERRA = costura(b, limpo(b, .62), 1100, 900, 84, 30, 9)
p = mapa(0, 1960, 940, 90); CALC = mapa(0, 2760, 940, 200)
yy, xx = np.mgrid[:H, :W]; tr = lambda v, n: np.where(v % (2 * n) < n, v % n, n - 1 - v % n); du = DUNA[tr(yy, 900), tr(xx, 1100)] * (.95, .93, .90); te = TERRA[tr(yy, 900), tr(xx, 1100)] * (.90, .84, .80); del DUNA, TERRA
# ── forma das clareiras: a grade com a borda suavizada ──
g = np.pad(G, ((EX // T, 0), (0, 0)), constant_values=True); P = np.kron(g, np.ones((T, T), np.float32)); agua = np.zeros((H, W), bool)
lx, ly, lw, lh = 30 * T, 22 * T + EX, 7 * T, 4 * T; P[ly:ly + lh, lx:lx + lw] = 0                                    # o lago é parede, mas não é encosta
for cx, cy, w, h in ((38, 2, 8, 1),): pass
c = nd.gaussian_filter(P, 9) + (ruido(H, W, 18, 3) - .5) * .30 + (ruido(H, W, 6, 5) - .5) * .10; PAR = c > .5; lb, n = nd.label(~PAR); t = nd.sum(~PAR, lb, range(1, n + 1)); PAR = ~np.isin(lb, 1 + np.flatnonzero(t > 4000))
lb, n = nd.label(PAR); t = nd.sum(PAR, lb, range(1, n + 1)); PAR = np.isin(lb, 1 + np.flatnonzero(t > 5200)); d = nd.distance_transform_edt(~PAR); dp = nd.distance_transform_edt(PAR)
mix = np.clip((ruido(H, W, 120, 7) - .5) * 3.2 + .5, 0, 1)[..., None]; M = du * (1 - mix * .75) + te * mix * .75                              # dentro: areia clara com trechos de terra rachada
# ── calçada antiga ligando as portas ──
lin = [[(41, 58), (41, 49), (40.5, 42), (40, 35), (40, 28)], [(40, 28), (32, 27.4), (24, 27), (12, 27)], [(12, 27), (12, 17), (12, 10), (17, 7), (30, 7), (41, 8)], [(12, 27), (12, 39), (11.5, 48)], [(40, 28), (48, 27.4), (56, 27), (68, 27.5)], [(68, 27.5), (68, 17), (67.5, 10), (63, 7), (50, 7), (41, 8)], [(68, 27.5), (68.5, 39), (68, 48)]]
c = Image.new("L", (W, H)); D = ImageDraw.Draw(c); [D.line([(x * T, y * T + EX) for x, y in l], fill=255, width=46, joint="curve") for l in lin]; [D.ellipse((x * T - 78, y * T + EX - 52, x * T + 78, y * T + EX + 52), fill=255) for x, y in ((40, 28), (12, 27), (68, 27.5))]; D.ellipse((41 * T - 190, 8.6 * T + EX - 92, 41 * T + 190, 8.6 * T + EX + 92), fill=255)
ca = nd.gaussian_filter(np.array(c).astype(np.float32) / 255, 9) + (ruido(H, W, 22, 11) - .5) * .62 + (ruido(H, W, 8, 12) - .5) * .34; cz = CALC[:, 60:380]; cz = np.concatenate([cz, cz[:, ::-1]], 1); cz = np.concatenate([cz, cz[::-1]], 0); cal = cz[yy % cz.shape[0], xx % cz.shape[1]] * (.98, .86, .74); eh = np.abs(cal[..., 0] / .98 - cal[..., 2] / .74) < 92; m = (ca > .58) & ~PAR & nd.binary_opening(eh, iterations=1); lb, n = nd.label(m); m = np.isin(lb, 1 + np.flatnonzero(nd.sum(m, lb, range(1, n + 1)) > 260)); b_ = nd.binary_dilation(m, iterations=2) & ~m & ~PAR; M[m] = cal[m] * .80 + M[m] * .20; M[b_] *= .84
# ── grama e lago do oásis ──
gr = mapa(20, 420, 420, 560); gz = np.concatenate([gr, gr[:, ::-1]], 1); gz = np.concatenate([gz, gz[::-1]], 0); gv = gz[yy % gz.shape[0], xx % gz.shape[1]] * (.92, .95, .9); e = lambda x, y, rx, ry: np.sqrt(((xx - x * T) / (rx * T)) ** 2 + ((yy - y * T - EX) / (ry * T)) ** 2)
v = np.minimum(e(33.6, 24, 6.6, 4.6), e(44.5, 22.2, 4.2, 2.6)) + (ruido(H, W, 30, 21) - .5) * .7 + (ruido(H, W, 9, 22) - .5) * .35; m = (v < .92) & ~PAR & (gv[..., 1] > gv[..., 0] * .98); M[m] = gv[m]
q = e(33.5, 24, 3.15, 1.72) + (ruido(H, W, 34, 31) - .5) * .22 + (ruido(H, W, 11, 32) - .5) * .07; agua = q < 1; m = (q < 1.13) & ~agua; M[m] = M[m] * (.66, .62, .58); dw = nd.distance_transform_edt(agua)
w = np.clip(dw / 30, 0, 1)[..., None]; A = np.array((94, 176, 186), np.float32) * (1 - w) + np.array((34, 102, 138), np.float32) * w; on = np.sin(yy * .42 + np.sin(xx * .05) * 2 + ruido(H, W, 16, 33) * 9) > .93; A[on & (dw > 3)] += 26; A[(dw > 0) & (dw < 2.5)] = (206, 232, 226); M[agua] = A[agua]
# ── fora das clareiras: planalto de areia mais escura ──
F = te * (.84, .76, .72) * (1 - mix * .35) + du * (.80, .70, .64) * mix * .35; F *= (.86 + .26 * ruido(H, W, 60, 41))[..., None]
sm = nd.gaussian_filter((~PAR).astype(np.float32), 10); M *= (1 - .0 * sm)[..., None]
M *= np.clip(.70 + d / 46, 0, 1)[..., None]; M = np.where(PAR[..., None], F, M)
# encosta: onde a parede está ao norte da clareira aparece o corte do arenito
AL = 34; prox = np.zeros((H, W), np.int32); k = np.full(W, 9999)
for y in range(H - 1, -1, -1): k = np.where(~PAR[y], 0, k + 1); prox[y] = k
fc = PAR & (prox <= AL + (ruido(H, W, 26, 51) - .5) * 9); t = prox / AL; es = (np.sin((prox + ruido(H, W, 40, 52) * 14) * .62) * .5 + .5) * .5 + ruido(H, W, 7, 53) * .5; ra = ruido(H, W, 11, 54, 1) * .6 + np.tile(np.random.RandomState(6).rand(W // 9 + 2).repeat(9)[:W], (H, 1)) * .4
v = .34 + .5 * t + (es - .5) * .30 + (ra - .5) * .34; PL = np.array([(66, 40, 30), (96, 60, 40), (130, 84, 54), (164, 110, 70), (196, 140, 92), (226, 176, 120)], np.float32); f = PL[np.clip((v * 6).astype(int), 0, 5)]
fis = np.abs(ra - .5) < .035; f[fis] *= .62; M[fc] = f[fc]; topo = PAR & ~fc & nd.binary_dilation(fc, np.array([[0, 1, 0], [0, 1, 0], [0, 0, 0]], bool).T[::1] if 0 else np.ones((5, 3), bool)); M[topo] = (232, 190, 132)
lado = PAR & ~fc & (dp < 5); M[lado] *= .58; lado = PAR & ~fc & (dp >= 5) & (dp < 8); M[lado] = np.minimum(M[lado] * 1.28, 255)
z = ~PAR & (np.roll(fc, 1, 0) | np.roll(fc, 6, 0) | np.roll(fc, 12, 0)); M[z] *= .72
# ── rochas, arbustos e capim pintados no planalto (longe da borda) ──
def cola(t, x, y, luz=1.):
    h, w = t.shape[:2]; X, Y = int(x - w // 2), int(y - h); a, b, c_, e_ = max(0, -X), max(0, -Y), min(w, W - X), min(h, H - Y)
    if c_ <= a or e_ <= b: return
    xa, xb, ya, yb = max(0, X - 2), min(W, X + w + w // 3), max(0, int(y - w * .16)), min(H, int(y + w * .14))
    if xb > xa and yb > ya: q = ((xx[ya:yb, xa:xb] - x - w * .12) / (w * .62)) ** 2 + ((yy[ya:yb, xa:xb] - y + 2) / (w * .14)) ** 2 < 1; M[ya:yb, xa:xb][q] *= .70
    s = t[b:e_, a:c_]; m = s[..., 3] > 0; M[Y + b:Y + e_, X + a:X + c_][m] = s[m][:, :3] * luz
roc = [tom(esc(AT[f"ik:rocha{i}"], k, f), (.90, .80, .74)) for i in range(3) for k, f in ((1.25, 0), (1.0, 1), (.72, 0), (.5, 1), (.36, 0))]; mato = [tom(esc(AT[n], k), (.86, .78, .62)) for n, k in (("ik:tamarga", .8), ("ik:capim0", .8), ("ik:capim1", .8), ("ik:capim2", .7), ("ik:tamarga", .55), ("ik:capim3", .8))]
L = []
for y in range(20, H + 30, 46):
    for x in range(10, W, 58):
        X, Y = x + R.randint(-26, 27), y + R.randint(-20, 21); py, px = min(H - 1, Y), min(W - 1, max(0, X))
        if PAR[py, px] and dp[py, px] > 20 and not fc[py, px]: L.append((Y, X, dp[py, px]))
for Y, X, D_ in sorted(L):
    r = R.rand()
    if r < .30: gde = D_ > 74 and R.rand() < .34; k = R.randint(3) * 5 + (R.randint(2) if gde else 2 + R.randint(3)); t = roc[k]; (prox[min(H - 1, max(0, Y)), min(W - 1, max(0, X))] > t.shape[0] * 0 + 6) and cola(t, X, Y, .96)
    elif r < .52: cola(mato[R.randint(len(mato))], X, Y, .9)
# ── grava ──
def corta(y, x, h, w): return im8(M[y:y + h, x:x + w])
for x in range(5):
    for y in range(4): corta(EX + y * 512, x * 512, 512, 512).quantize(256, dither=0).save(f"{B}newmaps/dsb-{x}-{y}.png", optimize=True)
corta(0, 0, EX, W).quantize(256, dither=0).save(B + "newmaps/ds-topo.png", optimize=True)
# ── peças soltas: mesma tela, mesmo pé ──
def peca(n, t, sombra=1):
    v = np.array(velho(f"newmaps/ds-{n}.png")).astype(float); q = np.argwhere(v[..., 3] > 235); pe, cx = q[:, 0].max() + 1, (q[:, 1].min() + q[:, 1].max() + 1) // 2; h, w = t.shape[:2]; k = min(1, (pe - 1) / h, (v.shape[1] - 1) / w)
    if k < 1: t = esc(im8(t), k); h, w = t.shape[:2]
    o = np.zeros_like(v); Y, X = np.mgrid[:v.shape[0], :v.shape[1]]
    if sombra: o[((X - cx - w * .08) / (w * .54)) ** 2 + ((Y - pe + 2) / max(3, w * .11)) ** 2 < 1] = (40, 24, 14, 84)
    x0 = min(max(0, cx - w // 2), v.shape[1] - w); z = o[pe - h:pe, x0:x0 + w]; m = t[..., 3] > 0; z[m] = t[m]; im8(o).save(f"{B}newmaps/ds-{n}.png", optimize=True); return t.shape[:2]
TR = (.94, .86, .80); rk = lambda i, k, f=0: tom(esc(AT[f"ik:rocha{i}"], k, f), TR); cac = velho("newmaps/ds-cactos.png"); cw = np.array(cac)
res = {"house": peca("house", esc(AT["ik:casaC"], .80)), "tower": peca("tower", esc(AT["ik:casaH"], .72)), "house2": peca("house2", esc(AT["ik:casaA"], .8)), "boulder": peca("boulder", rk(0, .46)), "boulder2": peca("boulder2", rk(1, .5)), "boulder3": peca("boulder3", rk(2, .34)), "boulder4": peca("boulder4", rk(1, .36, 1)), "boulder5": peca("boulder5", rk(2, .38, 1)), "rockpile": peca("rockpile", rk(1, .64)), "deadtree": peca("deadtree", tom(esc(AT["sv:arv3"], .66), (1.25, .98, .74))), "deadtree2": peca("deadtree2", tom(esc(AT["sv:arv4"], .55), (1.2, .94, .72))), "deadtree3": peca("deadtree3", tom(esc(AT["sv:arvoreS"], .62), (1.2, .94, .72)))}
for n, t in (("thorn-h", ((-20, .30, 2), (2, .36, 0), (22, .26, 1))),):
    v = velho(f"newmaps/ds-{n}.png"); o = Image.new("RGBA", v.size)
    for dx, k, i in t: q = im8(rk(i, k)); o.alpha_composite(q, (max(0, min(v.width - q.width, v.width // 2 + dx - q.width // 2)), v.height - q.height - 2 if v.height > q.height else 0))
    o.save(f"{B}newmaps/ds-{n}.png", optimize=True)
v = velho("newmaps/ds-thorn-v.png"); o = Image.new("RGBA", v.size)
for j, (k, i) in enumerate(((.26, 2), (.3, 1), (.32, 0))): q = im8(rk(i, k)); o.alpha_composite(q, (max(0, (v.width - q.width) // 2 + (j - 1) * 3), max(0, min(v.height - q.height, 4 + j * (v.height // 3)))))
o.save(f"{B}newmaps/ds-thorn-v.png", optimize=True); print(res, cac.size)
if os.environ.get("PREVIA"): im8(M).save(os.environ["PREVIA"] + "/deserto.png")
