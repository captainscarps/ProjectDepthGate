#!/usr/bin/env python3
"""Os Sete Portões: folhas da gente de Irkal. gente-<n>.png = 8 colunas × 5 linhas de 128 px, tudo olhando para a esquerda:
0 andando · 1 parado · 2 falando · 3 andando de costas · 4 andando de frente. Os espelhamentos já foram feitos em gerar_irkal.py."""
import os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D, O = "scripts/art-src/irkal", "assets/pixel-art/irkal"; os.makedirs(O, exist_ok=True)
def dura(im, mn=8):
    a = np.array(im.convert("RGBA")); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); l, n = nd.label(a[..., 3] > 0, np.ones((3, 3)))
    if n > 1: s = nd.sum(a[..., 3] > 0, l, range(1, n + 1)); a[~np.isin(l, [i + 1 for i, v in enumerate(s) if v >= mn])] = 0
    a[a[..., 3] == 0] = 0; return a
def pes(a): ys, xs = np.nonzero(a[..., 3]); c = ys.min() + np.ptp(ys) * .55; return xs[ys >= c].mean(), ys.max()
def linha(q, cada):
    o = []; x0, y0 = pes(q[0])
    for a in q: x, y = pes(a) if cada else (x0, y0); o.append(nd.shift(a, (round(121 - y), round(64 - x), 0), order=0, cval=0))
    return o
import sys
NOVOS = sys.argv[1:]                                                            # sem argumentos refaz todos; depois sempre: python3 -I scripts/proporcao.py irkal
for n in ("kuba", "mercador", "aguadeira", "velho", "carregador", "gordo", "azulia", "jovem", "anciana", "nadira", "sabit", "iltani", "zamir", "arad", "ashan", "neti", "belit"):
    o = Image.new("RGBA", (1024, 640))
    for r, k in enumerate(("walk", "idle", "talk", "walk-n", "walk-s")):
        f = f"{D}/{n}/{k}.png"; f = f if os.path.exists(f) else f"{D}/{n}/idle.png"; im = Image.open(f); q = [dura(im.crop((i * 128, 0, i * 128 + 128, 128))) for i in range(1, 9)]
        for c, a in enumerate(linha(q, k.startswith("walk"))): o.paste(Image.fromarray(a), (c * 128, r * 128))
    if NOVOS and n not in NOVOS: continue
    o.quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(f"{O}/gente-{n}.png", optimize=True); print(n, pes(dura(Image.open(f"{D}/{n}/idle.png").crop((0, 0, 128, 128)))))
# O Reflexo: a própria Arthelia vista na água (folha de direções da heroína, virada e azulada)
if not NOVOS or "reflexo" in NOVOS:
    M = Image.open("assets/pixel-art/characters/mage-pack-dirs.png").convert("RGBA"); c = lambda r, i: M.crop((i * 128, r * 128, i * 128 + 128, r * 128 + 128)); es = lambda im: im.transpose(Image.FLIP_LEFT_RIGHT); o = Image.new("RGBA", (1024, 640))
    for i in range(8):
        for r, q in enumerate((es(c(2, i + 1)), es(c(2, 0)), es(c(2, 0)), c(1, i + 1), c(0, i + 1))): o.paste(q, (i * 128, r * 128))
    a = np.array(o).astype(float); l = a[..., :3].mean(2, keepdims=True); a[..., :3] = np.clip((l * .55 + a[..., :3] * .45) * np.array((.66, 1.05, 1.3)) + 14, 0, 255); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); a[a[..., 3] == 0] = 0; Image.fromarray(a.astype(np.uint8)).quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(f"{O}/gente-reflexo.png", optimize=True)
