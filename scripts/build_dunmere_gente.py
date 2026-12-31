#!/usr/bin/env python3
"""O Último Portão (p216.431): folhas da gente de Dunmere, dos Corvos de Ferro e do Jarl Hrafn, a partir de scripts/art-src/dunmere (gerar_dunmere.py).
 gente-<n>.png   8×6 de 128 px, olhando para a esquerda: 0 andando · 1 parado · 2 falando · 3 ofício · 4 andando de costas · 5 andando de frente
 enemies/v2/enemy-<n>.png  8×7 de 128 px, olhando para a direita: 0 andar · 1 parado · 2 preparo+golpe · 3 dano · 4 queda · 5 costas · 6 frente
 bosses/boss-hrafn.png  8×16 de 192 px, olhando para a direita (linhas em LINHAS)"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D, O, A = "scripts/art-src/dunmere", "assets/pixel-art/dunmere", "assets/pixel-art"
def dura(im, minimo=5):
    a = np.array(im.convert("RGBA")); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); l, n = nd.label(a[..., 3] > 0, np.ones((3, 3)))
    if n > 1: s = nd.sum(a[..., 3] > 0, l, range(1, n + 1)); a[~np.isin(l, [i + 1 for i, v in enumerate(s) if v >= minimo])] = 0
    a[a[..., 3] == 0] = 0; return a
def limpa(a):                                                                  # tira clarões brancos e jorros vermelhos que o gerador pôs por cima do corpo
    r = a[..., :3].astype(int); m = (a[..., 3] > 0) & ((r.min(2) > 226) | ((r[..., 0] > 150) & (r[..., 1] < 40) & (r[..., 2] < 40))); l, n = nd.label(m); s = nd.sum(m, l, range(1, n + 1)) if n else []; g = np.isin(l, [i + 1 for i, v in enumerate(s) if v > 24]); a = a.copy(); a[nd.binary_dilation(g)] = 0; return dura(Image.fromarray(a), 14)
def tira(n, k, lim=False):
    f = f"{D}/{n}/{k}.png"
    if not os.path.exists(f): print("  falta", n, k); return None
    im = Image.open(f); F = im.height; q = [dura(im.crop((i * F, 0, i * F + F, F))) for i in range(im.width // F)]; return [limpa(a) for a in q] if lim else q
def desloca(a, dx, dy): return nd.shift(a, (dy, dx, 0), order=0, mode="constant", cval=0) if dx or dy else a
def pes(a): ys, xs = np.nonzero(a[..., 3]); c = ys.min() + np.ptp(ys) * .55; return xs[ys >= c].mean(), ys.max()
def linha(q, F, chao, cada=False):                                             # centro dos pés no meio e sola no chão; cada=True acerta quadro a quadro
    if q is None: return None
    x0, y0 = pes(q[0]); return [desloca(a, round(F / 2 - (pes(a)[0] if cada else x0)), round(chao - (pes(a)[1] if cada else y0))) for a in q]
def grava(L, F, f, cor=256):
    o = Image.new("RGBA", (8 * F, F * len(L)))
    for r, q in enumerate(L):
        for c, a in enumerate((q or [])[:8]): o.paste(Image.fromarray(a), (c * F, r * F))
    o.quantize(cor, method=Image.FASTOCTREE, dither=Image.NONE).save(f, optimize=True)
vira = lambda q: q and [a[:, ::-1] for a in q]
GENTE = {n: 0 for n in "alasdair maud ishbel ewan duncan morag fergus eirik padeiro pastor refua refub refuc milicia".split()}; GENTE.update(arqueiro=1, ewan=1, ishbel=1, refub=1)   # (p216.440: Ewan, Ishbel e a mãe com o bebê estavam com 0 e andavam de costas) 1 = o desenho olha para a direita
ROSTO = {"alasdair": 1, "maud": 1, "ishbel": 0, "ewan": 1, "duncan": 0, "morag": 1, "fergus": 1, "eirik": 2, "hrafn": 2, "saqueador": 0}
for n, fl in GENTE.items():
    L = []
    for k in ("walk", "idle", "talk", "oficio", "walk-n", "walk-s"):
        q = tira(n, "idle" if n in ("padeiro", "pastor") and k != "oficio" else k, k == "oficio") if k[:4] != "walk" or k == "walk" or os.path.exists(f"{D}/{n}/{k}.png") else None
        if q is None and k == "oficio": q = None
        q = linha(q and q[1:9], 128, 121, k.startswith("walk")); L.append(vira(q) if fl and k[-2:] not in ("-n", "-s") else q)
    grava(L, 128, f"{O}/gente-{n}.png")
for n, i in ROSTO.items(): Image.fromarray(dura(Image.open(f"{D}/{n}/rosto-{i}.png"))).save(f"{O}/rosto-{n}.png", optimize=True)
for n, fl, hu in (("saqueador", 1, (1, 2, 3, 4)), ("escudeiro", 1, (1, 2, 3, 4)), ("arqfogo", 1, (3, 4, 5, 6)), ("furia", 0, (3, 4, 5, 6))):
    w, i, a, g, h, m = (tira(n, k, k in ("ataque", "golpe", "dano")) for k in ("walk", "idle", "ataque", "golpe", "dano", "morte")); g = g or a
    at = linha([a[k] for k in ((2, 4, 5, 6) if n != "arqfogo" else (1, 2, 3, 5))] , 128, 122); gp = linha([g[k] for k in ((2, 3, 4, 6) if n != "arqfogo" else (7, 7, 8, 8))], 128, 122)
    L = [linha(w[1:9], 128, 122, True), linha(i[1:9], 128, 122), at + gp, linha([h[k] for k in hu], 128, 122), linha(m[1:9], 128, 122)]; L = [vira(q) if fl else q for q in L] + [linha((tira(n, k) or w)[1:9], 128, 122, True) for k in ("walk-n", "walk-s")]
    grava(L, 128, f"{A}/enemies/v2/enemy-{n}.png")
T = lambda n, k, lim=False: tira(n, k, lim); F, C = 192, 186; h = lambda n, k, ix=range(1, 9), cada=False, lim=False: (lambda q: vira(linha([q[i] for i in ix], F, C, cada)) if q else None)(T(n, k, lim))
LINHAS = ["walk", "idle", "golpe (4 de preparo + 4)", "bloqueio", "arremesso", "grito", "2 walk", "2 idle", "2 combo", "2 salto", "2 impacto (4) + cansado (4)", "2 grito", "2 morte", "dano (4) + 2 dano", "costas", "frente"]
imp = h("hrafn2", "impacto", (3, 4, 5, 7)); can = h("hrafn2", "cansado", (2, 4, 6, 8))
sl = T("hrafn2", "salto"); sl = vira([desloca(a, round(F / 2 - pes(sl[0])[0]), C - pes(sl[0])[1]) for a in sl[1:9]])
L = [h("hrafn", "walk", cada=True), h("hrafn", "idle"), h("hrafn", "preparo", (3, 4, 5, 8)) + h("hrafn", "golpe", (2, 3, 4, 6)), h("hrafn", "bloqueio"), h("hrafn", "arremesso"), h("hrafn", "grito"), h("hrafn2", "walk", cada=True), h("hrafn2", "idle"), h("hrafn2", "combo"), sl, (imp or can) + can, h("hrafn2", "grito"), h("hrafn2", "morrer"), h("hrafn", "dano", (2, 3, 4, 8), lim=True) + h("hrafn2", "grito", (1, 2, 1, 2)), linha((T("hrafn", "walk-n") or T("hrafn", "walk"))[1:9], F, C, True), linha((T("hrafn", "walk-s") or T("hrafn", "walk"))[1:9], F, C, True)]
grava(L, F, f"{A}/bosses/boss-hrafn.png"); print("chefe", [bool(q) for q in L], os.path.getsize(f"{A}/bosses/boss-hrafn.png"))
b = f"{D}/broche-0.png"
if os.path.exists(b): im = Image.open(b).convert("RGBA"); im = im.crop(im.getbbox()); k = 30 / max(im.size); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); o = Image.new("RGBA", (32, 32)); o.paste(im, ((32 - im.width) // 2, (32 - im.height) // 2)); o.save(f"{O}/icon-broche.png")
