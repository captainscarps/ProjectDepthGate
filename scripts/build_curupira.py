#!/usr/bin/env python3
"""Curupira (p216.196) — monta a folha do chefe a partir das tiras do PixelLab (scripts/gerar_curupira.py).
Quadros 128×128, 8 colunas, espelhado para olhar à direita (pés virados para trás já no desenho base, scripts/gerar_curupira.py):
  linha 0 correndo (0–7) · 1 parado (8–15) · 2 golpe (16–19 preparo, 20–23 bola de fogo) · 3 dano (24–27) · 4 morte (32–39) ·
  5 especial (40–47: o cabelo vira labareda e ele crava o cajado no chão)."""
import os
import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "scripts/art-src"); O = os.path.join(ROOT, "assets/pixel-art/bosses"); F = 128
def fr(k, a):
    im = Image.open(os.path.join(S, k, a + ".png")).convert("RGBA")
    return [im.crop((i * F, 0, i * F + F, F)) for i in range(im.width // F)]
def hard(f):
    a = np.array(f); a[..., 3] = np.where(a[..., 3] > 110, 255, 0)
    al = a[..., 3] > 0; lab, n = ndimage.label(al)   # pontinhos soltos longe do corpo saem
    if n > 1:
        sz = ndimage.sum(al, lab, range(1, n + 1)); a[~np.isin(lab, [i + 1 for i, s in enumerate(sz) if s >= 6])] = 0
    return a
def anchor(a):   # centro horizontal da metade de baixo do desenho e linha dos pés
    ys, xs = np.nonzero(a[..., 3]); cut = ys.min() + (ys.max() - ys.min()) * .55
    return xs[ys >= cut].mean(), ys.max()
def lock(frames, ref, fly):
    rx, rb = ref; out = []
    for a in frames:
        if not a[..., 3].any(): out.append(a); continue
        cx, b = anchor(a); dx, dy = int(round(rx - cx)), 0 if fly else int(rb - b)
        out.append(np.roll(np.roll(a, dy, 0), dx, 1))
    return out
import sys

def olha_igual(frames, ref):
    """O PixelLab às vezes vira o Curupira de costas no preparo do golpe. Compara o tronco de cada quadro com o parado e
    com o parado espelhado; quem bate melhor com o espelhado é espelhado de volta (os pés continuam virados para trás,
    porque o espelho vira o corpo inteiro junto)."""
    def tronco(a):
        m = a[..., 3] > 0; ys, xs = np.nonzero(m)
        if not len(ys): return None
        top = ys.min(); m = m[top:top + 60]; cx = int(xs[ys < top + 60].mean())
        out = np.zeros((60, 80), bool); sl = m[:, max(0, cx - 40):cx + 40]; out[:sl.shape[0], :sl.shape[1]] = sl; return out
    r, rm = tronco(ref), tronco(ref[:, ::-1])
    out = []
    for a in frames:
        t = tronco(a)
        if t is not None and (t & rm).sum() / (t | rm).sum() > (t & r).sum() / (t | r).sum() + .04: a = a[:, ::-1].copy()
        out.append(a)
    return out
k = "curupira"
ref = anchor(hard(Image.open(os.path.join(S, k, "src.png")).convert("RGBA")))
ref0 = hard(Image.open(os.path.join(S, k, "src.png")).convert("RGBA"))
rows = [lock([hard(f) for f in fr(k, "walk")[1:9]], ref, False), lock([hard(f) for f in fr(k, "idle")[1:9]], ref, False),
        olha_igual([hard(f) for f in fr(k, "attack")[1:9]], ref0), [hard(f) for f in fr(k, "hurt")[1:5]], [hard(f) for f in fr(k, "death")[1:9]],
        olha_igual([hard(f) for f in fr(k, "special")[1:9]], ref0)]
sheet = Image.new("RGBA", (F * 8, F * 6))
for r, L in enumerate(rows):
    for c, a in enumerate(L[:8]): sheet.alpha_composite(ImageOps.mirror(Image.fromarray(a)), (c * F, r * F))
sheet.save(os.path.join(O, "boss-curupira.png"), optimize=True)
hs = [np.nonzero(a[..., 3])[0] for a in rows[1]]; print("curupira", [len(L) for L in rows], "altura parado:", float(np.median([h.max() - h.min() + 1 for h in hs])))
