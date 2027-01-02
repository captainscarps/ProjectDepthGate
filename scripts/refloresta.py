#!/usr/bin/env python3
"""Árvores novas na Floresta de Eldervale (com o lago e a fazenda) e nas Profundezas Amazônicas.
As árvores com profundidade (frt-*, am-tree*) mudam de desenho com o mesmo nome; as que estão pintadas no chão (frb-*, fazenda/chao-*, bqb-*) são replantadas:
o chão por baixo é refeito com o próprio padrão do mapa e a mata volta a cobrir só as células de parede. Nada de colisão muda.
Os mapas originais são lidos do commit ORIG, então pode rodar de novo à vontade. Grade de paredes: scripts/refloresta-grades.json.
Uso: python3 -I scripts/refloresta.py forest|bosque"""
import io, json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
import scipy.ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); B = "assets/pixel-art/"; ORIG = "819e6856"; GR = json.load(open("scripts/refloresta-grades.json"))
def velho(p): return Image.open(io.BytesIO(subprocess.run(["git", "show", f"{ORIG}:{B}{p}"], capture_output=True, check=True).stdout))
AT = {}
for d, p in (("dunmere", "up"), ("mata", "mt"), ("kagoshima", "kg")):
    i = 0
    while os.path.exists(f"{B}{d}/{p}-p{i}.json"):
        A = Image.open(f"{B}{d}/{p}-p{i}.png").convert("RGBA")
        for n, f in json.load(open(f"{B}{d}/{p}-p{i}.json"))["frames"].items(): f = f["frame"]; AT[p + ":" + n] = A.crop((f["x"], f["y"], f["x"] + f["w"], f["y"] + f["h"]))
        i += 1
def esc(im, k, flip=0):
    im = im.crop(im.getbbox()); a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; w, h = round(im.width * k), round(im.height * k)
    z = np.stack([np.array(Image.fromarray(a[..., i].astype(np.float32)).resize((w, h), Image.LANCZOS)) for i in range(4)], -1); al = z[..., 3:]; z[..., :3] = np.clip(z[..., :3] / np.maximum(al, 1) * 255, 0, 255); z[..., 3] = np.where(al[..., 0] > 120, 255, 0); return z[:, ::-1] if flip else z
def folha(a, cor, forca):                                                       # muda só a copa (o tronco fica); cor = tom da folha na luz
    g = a[..., :3].max(2) / 255; v = (a[..., 1] >= a[..., 0] * .96) & (a[..., 1] > a[..., 2] * 1.02); alt_ = np.arange(a.shape[0])[:, None] < a.shape[0] * .76; v |= alt_ & (a[..., 0] < a[..., 1] * 1.32) & (a[..., 2] < a[..., 1] * 1.05); v = nd.binary_closing(v, iterations=2) & (a[..., 3] > 0); m = np.array(cor, float); r = np.stack([np.interp(g, (0, .2, .45, .75), (c0, c1, c2, c3)) for c0, c1, c2, c3 in zip(m * .10 + (4, 8, 10), m * .38 + (0, 4, 12), m * .78, np.minimum(255, m * 1.3))], -1); o = a.copy(); o[v, :3] = a[v, :3] * (1 - forca) + r[v] * forca; return o
def ruido(h, w, e, s): r = np.random.RandomState(s).rand(h // e + 3, w // e + 3); return nd.zoom(r.astype(np.float32), e, order=1)[:h, :w]
def salva(a, p): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(B + p, optimize=True)
def cola(M, t, x, y, luz):                                                      # (x,y) = pé da árvore
    h, w = t.shape[:2]; X, Y = int(x - w // 2), int(y - h); a, b, c, d = max(0, -X), max(0, -Y), min(w, M.shape[1] - X), min(h, M.shape[0] - Y)
    if c <= a or d <= b: return
    s = t[b:d, a:c]; m = s[..., 3] > 0; M[Y + b:Y + d, X + a:X + c][m] = s[m][:, :3] * luz
ARV = {f[:-4]: Image.open("scripts/art-src/arvores/" + f).convert("RGBA") for f in sorted(os.listdir("scripts/art-src/arvores"))}
def nova(n, mul=(1, 1, 1), sat=1., flip=0):                                     # árvore nova no tamanho em que foi desenhada: nada de reduzir nem ampliar
    a = np.array(ARV[n].crop(ARV[n].getbbox())).astype(np.float32); h = a.shape[0]
    if not n.startswith(("betula", "nevado", "jovemN", "moita")): a[(a[..., :3].min(2) > 176) & (np.arange(h)[:, None] < h * .8)] = 0      # fundo branco que ficou nos vãos da copa
    a[..., 3] = np.where(a[..., 3] > 120, 255, 0); g = a[..., :3].mean(2, keepdims=True); a[..., :3] = np.clip((g + (a[..., :3] - g) * sat) * np.array(mul), 0, 255); a[a[..., 3] == 0] = 0; return a[:, ::-1] if flip else a
def cobre(t, x, y, livres):                                                     # a copa com o pé em (x, y) taparia algo importante?
    h, w = t.shape[:2]; return any(x - w / 2 < c and x + w / 2 > a and y - h < d and y > b for a, b, c, d in livres)
def replanta(M, G, tree, tile, especies, luz, esp, alt, semente, mato, agua=None, grama=None, frente=(), terra=None, azul=None, campo=None, livres=(), clareiras=(), relva=None, barro=None, guarda=False):
    """M mapa · G grade de paredes · tree máscara de pixels de árvore antiga · tile padrão do chão 32×32 · luz(d) tom pela distância da clareira"""
    R = np.random.RandomState(semente); H, W = M.shape[:2]; rows, cols = H // 32, W // 32; G = G[:rows, :cols]
    fr = tree[:rows * 32, :cols * 32].reshape(rows, 32, cols, 32).mean((1, 3)); F = G & (fr > .30); F = nd.binary_closing(np.pad(F, 1, mode="edge"), np.ones((3, 3)))[1:-1, 1:-1] & G & (fr > .08)
    if agua is not None: F &= ~nd.binary_dilation(agua[:rows * 32, :cols * 32].reshape(rows, 32, cols, 32).mean((1, 3)) > .04, np.ones((3, 3)))
    P = np.kron(F, np.ones((32, 32), bool)); P = np.pad(P, ((0, H - P.shape[0]), (0, W - P.shape[1])), mode="edge"); yy, xx = np.mgrid[:H, :W].astype(np.int32); T = tile.astype(np.float32)[yy % tile.shape[0], xx % tile.shape[1]]
    for x, y, rx, ry in clareiras: e = ((xx - x) / rx) ** 2 + ((yy - y) / ry) ** 2 + .22 * (ruido(H, W, 18, 5) - .5) < 1; P &= ~e; tree = tree & ~e | e & tree          # em volta dos portais é campo aberto
    lim = ~P & ~tree; br = M.mean(2) / np.maximum(T.mean(2), 1); s = nd.gaussian_filter(np.where(lim, br, 0), 9) / np.maximum(nd.gaussian_filter(lim.astype(np.float32), 9), 1e-3); s = np.where(nd.gaussian_filter(lim.astype(np.float32), 9) > .02, np.clip(s, .45, 1.1), .6).astype(np.float32); del lim
    d, (iy, ix) = nd.distance_transform_edt(P, return_indices=True); d = d.astype(np.float32); iy = iy.astype(np.int32); ix = ix.astype(np.int32); perto = nd.distance_transform_edt(~P) < 105
    if grama is not None:                                                       # copa e sombra velhas que invadiam a clareira: volta o padrão do chão
        t2 = nd.binary_dilation(tree | azul | (grama & (br < s * .80)), iterations=3) & ~P & perto; t2 &= ~nd.binary_dilation(agua, iterations=4) & ~nd.binary_dilation(terra, iterations=3); t2[:, 4608:] &= (nd.binary_dilation(azul, iterations=3) & (nd.distance_transform_edt(~P) < 60))[:, 4608:]
        o = (grama & ~tree & ~terra).astype(np.float32); w = nd.gaussian_filter(o, 12); fz = np.stack([nd.gaussian_filter(M[..., i] * o, 12) / np.maximum(w, 1e-3) for i in range(3)], -1); novo = T * s[..., None]; novo[:, 4608:] = fz[:, 4608:]; M[t2] = novo[t2]; del fz, novo, o, w
    if relva is not None:                                                       # clareira inteira com grama nova e luz lisa: nenhuma sombra de árvore que já saiu
        dp = nd.distance_transform_edt(~P).astype(np.float32); lz_ = (.80 + .18 * np.clip(dp / 90, 0, 1)) * (.95 + .10 * ruido(H, W, 150, 9)); e_ = relva.shape[0]; tri = lambda v: np.where(v % (2 * e_) < e_, v % e_, e_ - 1 - v % e_); T = relva[tri(yy), tri(xx)]; tom_ = ruido(H, W, 210, 12)[..., None]; T = T * (1 + (tom_ - .5) * np.array((.22, .05, -.06)))
        tr_ = nd.binary_opening(nd.binary_closing(terra, iterations=5), iterations=4) & ~P & ~guarda; tr_[:, 4608:] = False; M[tr_] = (barro[tri(yy), tri(xx)] * (.90 + .16 * ruido(H, W, 60, 3))[..., None])[tr_]
        v = ~P & ~tr_ & ~guarda; v[:, 4608:] = False; M[v] = (T * lz_[..., None])[v]; s = np.where(np.arange(W)[None] < 4608, .80, s).astype(np.float32)
        b_ = nd.binary_dilation(tr_, iterations=2) & v; M[b_] *= .80; b_ = tr_ & ~nd.binary_erosion(tr_, iterations=2); M[b_] *= .86; del dp, lz_, tom_, v, b_, tr_
    lumi = nd.uniform_filter(M.mean(2), 5); ruim = P | (perto & (nd.distance_transform_edt(~P) < 26) & (lumi < .62 * np.median(lumi[~P])) & (True if agua is None else ~agua))
    if grama is None:                                                           # chão limpo de uma clareira, espelhado, no lugar da beirada preta antiga
        ruim |= perto & (nd.distance_transform_edt(~P) < 70) & (lumi < .45 * np.median(lumi[~P])); ruim = nd.binary_dilation(ruim, iterations=3); n_ = campo.shape[0]; tri = lambda v: np.where(v % (2 * n_) < n_, v % n_, n_ - 1 - v % n_); ext = campo[tri(yy), tri(xx)] * .9; f = ruim & ~P; M[f] = ext[f]
    else: q = np.clip(d / 34, 0, 1); ext = T * (s[iy, ix] * (1 - q) + .8 * q)[..., None]; del q
    lz = luz(d)                                                                 # o chão entra um pouco na mata, com borda irregular
    k = np.clip((d - 8 - 30 * ruido(H, W, 22, semente + 1)) / 16, 0, 1)[..., None]; esc_ = T * mato * np.clip(lz * .62 * (.75 + .5 * ruido(H, W, 26, semente)), .1, 1)[..., None]; M[P] = ((ext * (1 - .012 * np.minimum(d, 30))[..., None]) * (1 - k) + esc_ * k)[P]; del ext, esc_, k, T
    SB = np.zeros((H, W), bool)
    def sombra(x, y, w):
        a, b, c, e = max(0, int(x - w * .5)), min(W, int(x + w * .8)), max(0, int(y - w * .14)), min(H, int(y + w * .14))
        if b > a and e > c: SB[c:e, a:b] |= ((xx[c:e, a:b] - x - w * .14) / (w * .5)) ** 2 + ((yy[c:e, a:b] - y) / (w * .13)) ** 2 < 1
    for x, y, w in frente:
        if 0 <= y < H and 0 <= x < W and perto[y, x]: sombra(x, y, w)
    chao = ~P; base = np.pad(chao.cumsum(0), ((1, 0), (0, 0)))                                                                                                # soma por coluna: quanto de clareira a copa cobriria
    L = []
    for y in range(6, H + 60, esp[1]):
        for x in range((y // esp[1] % 2) * esp[0] // 2 - 20, W + 20, esp[0]):
            X, Y = x + R.randint(-esp[0] // 3, esp[0] // 3 + 1), y + R.randint(-5, 6)
            px, py = min(max(X, 0), W - 1), min(max(Y, 0), H - 1)
            if P[py, px] and (py + 3 >= H or P[min(H - 1, py + 3), px]): L.append((Y, X))
    n = 0
    FILA = []
    for Y, X in sorted(L):
        px, py = min(max(X, 0), W - 1), min(max(Y, 0), H - 1); k = especies(R, d[py, px], X, Y)
        for t in k:
            if cobre(t, X, Y, livres): continue
            h, w = t.shape[:2]; a, b = max(0, X - w // 2 + 6), min(W, X + w // 2 - 6); c, e = max(0, Y - h + 6), max(0, min(H, Y - 20))
            if b <= a or e <= c or (base[e, a:b] - base[c, a:b]).sum() <= (b - a) * alt: (d[py, px] < 46 and sombra(X, Y - 2, w * .8)); FILA.append((t, X, Y, float(luz(np.array(d[py, px]))) * R.uniform(.9, 1.08))); n += 1; break
    M *= (1 - .30 * nd.gaussian_filter(SB.astype(np.float32), .8))[..., None]
    for q in FILA: cola(M, *q)
    print("árvores pintadas:", n); return M
def grama_nova():                                                               # grama de Dunmere sem manchas nem trilhas, remontada sem repetir e no verde de Eldervale
    src = open("scripts/build_reforma.py").read(); i = src.index("def costura("); ns = {"np": np, "nd": nd}; exec(src[i:src.index("def ruido(", i)], ns); I = Image.new("RGB", (1024, 1536))
    for x in range(2):
        for y in range(3): I.paste(Image.open(f"{B}dunmere/up-{x + 6}-{y + 1}.png").convert("RGB"), (x * 512, y * 512))
    a = np.array(I.crop((178, 438, 1024, 1536))).astype(np.float32); L = a.mean(2); r, g, b = [a[..., i] for i in range(3)]; md = nd.zoom(nd.median_filter(nd.uniform_filter(L, 3)[::4, ::4], 25), 4, order=1)[:L.shape[0], :L.shape[1]]; md = np.pad(md, ((0, L.shape[0] - md.shape[0]), (0, L.shape[1] - md.shape[1])), mode="edge")
    ruim = nd.binary_opening(nd.uniform_filter(L, 3) < md * .70, iterations=1) | nd.binary_opening(r > g * 1.06, iterations=3) | nd.binary_opening(b > g, iterations=3); ruim = nd.binary_dilation(ruim, iterations=2); ok = (~ruim).astype(np.float32); w = np.maximum(nd.gaussian_filter(ok, 22), 1e-3)
    return_ = lambda a, ruim, w, ok, c, f: (1 + (ns["costura"](np.stack([a[..., i] / np.maximum(nd.gaussian_filter(a[..., i] * ok, 22) / w, 1) for i in range(3)], -1) * 100, ruim, 1152, 1152, 60, 20, 5) / 100 - 1) * f) * np.array(c)
    bar = np.array(Image.open(f"{B}dunmere/up-1-2.png").convert("RGB").crop((300, 0, 512, 250))).astype(np.float32); bL = bar.mean(2); bR = nd.binary_dilation(nd.uniform_filter(bL, 3) < np.median(bL) * .6, iterations=2); bO = (~bR).astype(np.float32); barro = return_(bar, bR, np.maximum(nd.gaussian_filter(bO, 22), 1e-3), bO, (152, 112, 76), .9)
    n = np.stack([a[..., i] / np.maximum(nd.gaussian_filter(a[..., i] * ok, 22) / w, 1) for i in range(3)], -1); q = ns["costura"](n * 100, ruim, 1152, 1152, 60, 20, 5) / 100; return (1 + (q - 1) * .85) * np.array((112, 146, 86)), barro
def junta(ps, W, H):
    M = np.zeros((H, W, 3), np.float32); M[:] = (76, 105, 113)
    for p, x, y in ps: a = np.array(velho(p).convert("RGB")).astype(np.float32); M[y:y + a.shape[0], x:x + a.shape[1]] = a
    return M
def corta(M, ps, n=200):
    for p, x, y in ps: o = velho(p); im = Image.fromarray(np.clip(M[y:y + o.height, x:x + o.width], 0, 255).astype(np.uint8)); im.quantize(256, kmeans=4, dither=0).save(B + p, optimize=True)
def padrao(M, ok):
    H, W = M.shape[0] // 32 * 32, M.shape[1] // 32 * 32; Q = M[:H, :W].reshape(H // 32, 32, W // 32, 32, 3).transpose(0, 2, 1, 3, 4).reshape(-1, 32, 32, 3); K = ok[:H, :W].reshape(H // 32, 32, W // 32, 32).transpose(0, 2, 1, 3).reshape(-1, 32, 32); Q = Q[K.mean((1, 2)) > .97]; br = Q.mean((1, 2, 3)); Q = Q[(br > np.percentile(br, 60)) & (br < np.percentile(br, 95))]; return np.median(Q, 0)
def forest():
    G = np.array([[c == "#" for c in l] for l in GR["forest"]]); G = np.pad(G, ((0, 8), (0, 0)), constant_values=True); G[5:7, 37:54] = False      # campo aberto atrás dos portais (eldervale.js)
    ps = [(f"forest-open/frb-{x}-{y}.png", x * 512, y * 512) for x in range(9) for y in range(5) if os.path.exists(f"{B}forest-open/frb-{x}-{y}.png")] + [(f"fazenda/chao-{x}-{y}.png", 4608 + x * 512, y * 512) for x in range(5) for y in range(4) if os.path.exists(f"{B}fazenda/chao-{x}-{y}.png")]
    M = junta(ps, 7168, 2560); r, g, b = [M[..., i] for i in range(3)]; g1 = np.maximum(g, 1); R_, B_ = r / g1, b / g1
    grama = (abs(R_ - .82) < .14) & (abs(B_ - .63) < .09) | (R_ > .95) & (B_ > .40) & (B_ < .75) & (r > 50); agua = nd.binary_opening((b > g * 1.2) & (b > 45) & (r < g * .8), iterations=6); lg = Image.new("1", (7168, 2560)); ImageDraw.Draw(lg).polygon([(3100 + x, y) for x, y in ((118, 480), (135, 320), (172, 238), (240, 192), (350, 160), (610, 155), (790, 185), (815, 260), (760, 312), (565, 345), (550, 440), (522, 525), (400, 592), (250, 605), (165, 580), (118, 522))], fill=1); agua = np.array(lg); agua[1985:2170, 1410:1660] = 1       # o lago e o poço do Despertar ficam como estão
    tree = ~grama & ~agua
    tree = nd.binary_opening(nd.median_filter(tree, 5), iterations=1); tile = padrao(M, grama & (R_ < .95) | (R_ > .95) & grama & (r < g * 1.1)); print("padrão", tile.mean((0, 1)))
    V, D, O = (92, 150, 74), (54, 112, 76), (168, 158, 58); N1, N2, N3, NF = (.80, .88, .84), (.74, .84, .86), (.86, .86, .78), (.86, .98, .88)      # tons que assentam as árvores na luz do mapa
    lv = [("carvalho", i, N1, .86) for i in range(4)] + [("olmo", i, N2, .84) for i in (0, 1, 3)]; pn = [("pinheiro", i, NF, .9) for i in range(4)]; bt = [("betula", i, (.74, .84, .72), .8) for i in (0, 2, 3)]; ot = [("outono", i, (.78, .74, .62), .78) for i in range(4)]; f_ = lambda q, f=0: nova(f"{q[0]}-{q[1]}", q[2], q[3], f)
    jv = [nova("jovem-1", (.70, .86, .74), .9), nova("jovem-2", N1, .9), nova("jovem-3", (.62, .78, .66), .62), nova("jovem-2", N1, .9, 1), nova("jovem-1", (.70, .86, .74), .9, 1)]; mo = [nova(f"moita-{i}", (.86, .96, .86), .95) for i in range(4)]
    NV = {0: {0: f_(lv[4]), 422: f_(pn[1]), 835: f_(lv[6])}, 1: {0: f_(lv[0]), 422: f_(lv[2]), 835: f_(ot[3])}, 2: {0: f_(lv[5]), 422: f_(pn[2]), 835: f_(bt[0])}, 3: {0: jv[0], 422: jv[1], 835: jv[2]}, 4: {0: jv[4], 422: jv[3], 835: mo[1]}, 5: {0: f_(lv[1]), 422: f_(pn[0]), 835: f_(bt[1])}}
    for k, d in NV.items():
        for v, a in d.items(): salva(a, f"forest-open/frt-{k}-{v}.png")
    for k in (0, 1, 2, 5): m = NV[k][0]; q = np.zeros(m.shape); q[m[..., 3] > 0] = (20, 28, 18, 255); salva(q, f"forest-open/lago-sombra-{k}.png")
    L_, A1, A2, A3 = (104, 158, 70), (196, 104, 44), (206, 140, 46), (196, 170, 60); sg = AT["kg:salg0#0"]
    for n, t in {"tree1-v2": f_(lv[1]), "tree2-v2": f_(pn[0]), "tree3-v2": f_(bt[1]), "autumn1-v2": f_(ot[0]), "autumn2-v2": f_(ot[2]), "autumn3-v2": f_(ot[1]), "willow1": folha(esc(AT["kg:salg0#0"], .95), (124, 160, 78), .5)}.items():     # as grandes, soltas nas clareiras: mesma tela e mesmo pé
        v = np.array(velho(f"forest/fp-{n}.png").convert("RGBA")).astype(float); q = np.argwhere(v[..., 3] > 250); pe, cx = q[:, 0].max() + 1, int(q[q[:, 0] > q[:, 0].max() - 6][:, 1].mean()); o = np.zeros_like(v); yy, xx = np.mgrid[:v.shape[0], :v.shape[1]]; w = t.shape[1] * .42; o[((xx - cx) / w) ** 2 + ((yy - pe + 4) / (w * .24)) ** 2 < 1] = (12, 22, 14, 84)
        if t.shape[0] > pe - 2 or t.shape[1] > v.shape[1] - 2: t = esc(Image.fromarray(t.astype(np.uint8)), min((pe - 2) / t.shape[0], (v.shape[1] - 2) / t.shape[1]))
        h, l = t.shape[:2]; X, Y = cx - l // 2, pe - h; c0, c1, r0 = max(0, -X), min(l, v.shape[1] - X), max(0, -Y); z = t[r0:, c0:c1]; m = z[..., 3] > 0; o[Y + r0:pe, X + c0:X + c1][m] = z[m]; salva(o, f"forest/fp-{n}.png")
    lum = [f_(q, f) for q in lv for f in (0, 1)]; our = [f_(q, f) for q in bt for f in (0, 1)]; our2 = [f_(q) for q in ot]; pin = [f_(q, f) for q in pn for f in (0, 1)]; baixa = jv + mo
    OB = json.load(open("scripts/floresta-livres.json")); livres = OB["livres"]; clar = [(x, y - 14, 62, 62) for x, y in OB["portais"]]
    fre = [(x, y, NV[int(t[4])][int(t[6:])].shape[1] * .8) for x, y, t, *_ in json.load(open(B + "forest-open/frb-meta.json"))["front"] if t.startswith("frt-")]; z = ruido(2560, 7168, 190, 4)
    def especies(R, d, X, Y):
        q = z[min(2559, max(0, Y)), min(7167, max(0, X))]; u = R.rand(); f = our2 if u < .025 and d < 110 else our if u < .13 else pin if R.rand() < (.72 if q > .58 else .14) else lum; return [f[R.randint(len(f))], baixa[R.randint(len(baixa))], mo[R.randint(4)]]
    gr_ = grama_nova(); pecas_ = nd.binary_dilation(nd.binary_opening(~grama & ~agua & (M.mean(2) > 95), iterations=1) | (R_ > 1.05) & (M.mean(2) > 40), iterations=2); margem = None      # beira do lago: água, pedras e taboas ficam; a grama velha em volta sai
    real = nd.binary_closing((b > g * 1.10) & (b > 45) & (r < g * .9), iterations=4) & nd.binary_dilation(agua, iterations=10); lb_, n_l = nd.label(real); real = np.isin(lb_, [i + 1 for i, v in enumerate(nd.sum(real, lb_, range(1, n_l + 1))) if v > 4000]); real = nd.binary_fill_holes(nd.binary_closing(real, iterations=12)); pecas_ = nd.binary_dilation(nd.binary_opening(~grama & (M.mean(2) > 70), iterations=1), iterations=3) & nd.binary_dilation(real, iterations=34); guarda = nd.binary_dilation(real, iterations=7) | pecas_
    M = replanta(M, G, tree, tile, especies, lambda d: np.clip(1.02 - d / 210, .42, 1), (52, 31), 9, 7, np.array((.62, .74, .74)), agua, grama, fre, nd.binary_closing(nd.binary_opening((R_ > 1.15) & (B_ < .86) & (r > 60), iterations=2), iterations=6), (B_ > .70) & (g > r * 1.16) | (R_ > 1.05) & (B_ > .88) & (r < 150), livres=livres, clareiras=clar, relva=gr_[0], barro=gr_[1], guarda=guarda)
    mt_ = json.loads(subprocess.run(["git", "show", f"{ORIG}:{B}forest-open/frb-meta.json"], capture_output=True, check=True).stdout); gd = nd.distance_transform_edt(~np.kron(nd.binary_opening(G, np.ones((3, 3))), np.ones((8, 8), bool))) * 4
    fica, menos = [], {"tapava": 0, "apertada": 0}                              # as árvores soltas da frente: mesmo lugar, menos gente, nenhuma na frente de portal, placa, baú ou morador
    for t in sorted(mt_["front"], key=lambda t: t[1]):
        if t[2].startswith("frt-"):
            a = NV[int(t[2][4])][int(t[2][6:])]
            if cobre(a, t[0], t[1], livres): menos["tapava"] += 1; continue
            if any(q[2].startswith("frt-") and abs(q[0] - t[0]) < 40 and 0 <= t[1] - q[1] < 30 for q in fica[-60:]): menos["apertada"] += 1; continue
            del t[3:]
        fica.append(t)
    print("árvores soltas:", len(fica), menos); mt_["front"] = fica
    json.dump(mt_, open(B + "forest-open/frb-meta.json", "w"), separators=(",", ":"))
    M0 = junta(ps, 7168, 2560); M[1532:2304, 2940:4608] = M0[1532:2304, 2940:4608]      # interior da cabana: fica como estava
    M[2304:] = (76, 105, 113); M[2304:] = junta(ps, 7168, 2560)[2304:]; corta(M, ps); return M
def bosque():
    G = np.array([[c == "#" for c in l] for l in GR["bosque"]]); ps = [(f"newmaps/bqb-{x}-{y}.png", x * 512, y * 512) for x in range(7) for y in range(3)]; M = junta(ps, 3584, 1344); r, g, b = [M[..., i] for i in range(3)]
    M[900:1040, 2130:2250] = M[900:1040, 2262:2382]                             # copa velha em cima da trilha
    agua = nd.binary_opening((b > g * .98) & (b > 50), iterations=2); rio = nd.binary_dilation(nd.binary_closing(agua, iterations=6), iterations=22) & (np.arange(3584)[None] > 3160); pal = {}
    fl = np.kron(~G, np.ones((32, 32), bool)); tree = ~fl & ~rio; tile = np.ones((32, 32, 3)) * np.array((34, 66, 38)); rs = np.random.RandomState(2); tile *= (1 + (rs.rand(32, 32) - .5) * .25)[..., None]
    nomes = {0: ("arv-copa-0", .74), 1: ("arv-copa-2", .72), 2: ("nat-sumauma1", .78), 3: ("arv-copa-3", .52), 4: ("arv-copa-1", .46), 5: ("nat-sumauma3", .74), 6: ("arv-escura-3", .74), 7: ("arv-copa-1", .78)}
    for k, (n, e) in nomes.items(): salva(esc(AT[f"mt:{n}#0"], e, k in (4,)), f"newmaps/am-tree{k}.png")
    for i, (n, e) in enumerate((("nat-palmeira2", .62), ("nat-bananeira1", .7), ("nat-sumauma1", .56), ("nat-bananeira3", .62)), 1):      # pinheiro não combina com a mata: palmeiras e bananeiras
        for f in (0, 1): salva(esc(AT[f"mt:{n}#0"], e, f), f"newmaps/nb-pine{i}{'-m' * f}.png")
    g_ = [esc(AT[f"mt:{n}#0"], e, f) for n, e in (("arv-copa-0", .9), ("arv-copa-1", .9), ("arv-copa-2", .92), ("arv-copa-3", .9), ("nat-sumauma0", .9), ("nat-sumauma2", .9), ("nat-sumauma3", .92)) for f in (0, 1)]; es = [esc(AT[f"mt:arv-escura-{i}#0"], .9) for i in range(4)]; ipe = [esc(AT[f"mt:arv-ipe-{i}#0"], .85) for i in (0, 2)]; pl = [esc(AT[f"mt:nat-{n}#0"], .8) for n in ("palmeira0", "palmeira1", "palmeira2", "palmeira3", "bananeira0", "bananeira2")]; bx = [esc(AT[f"mt:folhagem-{i}#0"], .7) for i in (0, 1, 4, 5, 6, 7)]
    def especies(R, d, X, Y):
        q = R.rand(); f = ipe if q < .03 and d < 130 else pl if q < .17 else es if q < .30 and d > 60 else g_; return [f[R.randint(len(f))], bx[R.randint(len(bx))]]
    O = M.copy(); M = replanta(M, G, tree, tile, especies, lambda d: np.clip(1.16 - d / 150, .27, 1.16), (56, 30), 9, 11, np.array((.8, .9, .85)), campo=O[180:380, 2290:2490])
    m = nd.gaussian_filter(rio.astype(np.float32), 3)[..., None]; M = np.where(rio[..., None], O, M); corta(M, ps); return M
if __name__ == "__main__":
    for n in sys.argv[1:] or ("forest", "bosque"): M = {"forest": forest, "bosque": bosque}[n](); os.environ.get("PREVIA") and Image.fromarray(np.clip(M, 0, 255).astype(np.uint8)).save(f"{os.environ['PREVIA']}/{n}.png")
