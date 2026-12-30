#!/usr/bin/env python3
"""O Lado Oculto da Floresta (p216.426): folhas dos habitantes (gente-<n>.png, 8×3 de 128 px: andando, parado, falando, olhando para a esquerda), rostos,
e a Caipora (bosses/boss-caipora.png, 256 px, 8 colunas: 0 andando · 1 parada · 2 preparo+golpe · 3 dano · 4 queda · 5 magia · 6 corrida · 7 grito · 8 giro), olhando para a direita."""
import os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D, O = "scripts/art-src/mata", "assets/pixel-art/mata"; os.makedirs(O, exist_ok=True)
def dura(im):
    a = np.array(im.convert("RGBA")); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); l, n = nd.label(a[..., 3] > 0, np.ones((3, 3)))
    if n > 1: s = nd.sum(a[..., 3] > 0, l, range(1, n + 1)); a[~np.isin(l, [i + 1 for i, v in enumerate(s) if v >= 5])] = 0
    a[a[..., 3] == 0] = 0; return a
def tira(f, F): im = Image.open(f); return [dura(im.crop((i * F, 0, i * F + F, F))) for i in range(im.width // F)]
def desloca(a, dx, dy): return nd.shift(a, (dy, dx, 0), order=0, mode="constant", cval=0)
def pes(a): ys, xs = np.nonzero(a[..., 3]); c = ys.min() + np.ptp(ys) * .55; return xs[ys >= c].mean(), ys.max()
for n in ("ubira", "jaci", "potira", "taina", "caua"):
    L = []
    for k in ("walk", "idle", "talk"):
        q = tira(f"{D}/{n}/{k}.png", 128); x0, y0 = pes(q[0]); q = q[1:9]
        L.append([desloca(a, round(64 - pes(a)[0]) if k == "walk" else round(64 - x0), 121 - (pes(a)[1] if k == "walk" else y0)) for a in q])
    o = Image.new("RGBA", (1024, 384)); [o.paste(Image.fromarray(a), (c * 128, r * 128)) for r, q in enumerate(L) for c, a in enumerate(q)]; o.quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(f"{O}/gente-{n}.png", optimize=True)
    Image.fromarray(dura(Image.open(f"{D}/{n}/rosto-0.png"))).save(f"{O}/rosto-{n}.png", optimize=True)
for k, f in (("furia", "base"), ("possessa", "possessa"), ("calma", "calma"), ("sorriso", "sorriso"), ("triste", "triste")): Image.fromarray(dura(Image.open(f"{D}/caipora/rosto-{f}.png"))).save(f"{O}/rosto-caipora-{k}.png", optimize=True)
C = {k: tira(f"{D}/caipora/{k}.png", 256) for k in ("walk", "idle", "preparo", "ataque", "dano", "morte", "especial", "run", "grito", "giro")}; g = lambda k, *i: [C[k][j] for j in i]
def limpa_golpe(a):                                                            # tira o clarão branco que o gerador pôs por cima do corpo no grito
    b = a.astype(int); m = (b[..., :3].min(2) > 214) & (a[..., 3] > 0); l, n = nd.label(m); s = nd.sum(m, l, range(1, n + 1)) if n else []; m = np.isin(l, [i + 1 for i, v in enumerate(s) if v > 26]); a = a.copy(); a[nd.binary_dilation(m)] = 0; return a
L = [g("walk", 1, 2, 3, 4, 5, 6, 7, 8), g("idle", 1, 2, 3, 4, 5, 6, 7, 8), g("preparo", 1, 2, 3, 4) + g("ataque", 4, 5, 6, 8), g("dano", 2, 3, 4, 4), g("morte", 1, 2, 3, 4, 5, 6, 8, 12), g("especial", 1, 2, 3, 4, 5, 6, 7, 8), g("run", 1, 2, 3, 4, 5, 6, 7, 8), g("grito", 1, 3, 4, 5, 6, 5, 4, 8), g("giro", 1, 2, 3, 4, 5, 6, 7, 8)]
o = Image.new("RGBA", (2048, 256 * len(L)))
for r, q in enumerate(L):
    for c, a in enumerate(q):
        x, y = pes(a); a = desloca(a, 0, 250 - y if r in (0, 1, 3, 4, 7) else 0); o.paste(Image.fromarray(a), (c * 256, r * 256))
o.quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save("assets/pixel-art/bosses/boss-caipora.png", optimize=True); print("ok", os.path.getsize("assets/pixel-art/bosses/boss-caipora.png"))
im = Image.open(f"{D}/pessoal-0.png").convert("RGBA").resize((32, 32), Image.LANCZOS); im.save(f"{O}/icon-cocar.png")
