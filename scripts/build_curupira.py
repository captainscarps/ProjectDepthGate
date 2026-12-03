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
    """O PixelLab às vezes desenha quadros do golpe virados para o outro lado. Compara as PERNAS de cada quadro (terço de
    baixo, alinhado pelo centro) com as do parado e com as do parado espelhado; quem bate melhor com o espelhado é
    espelhado de volta. Espelhar o quadro inteiro mantém os pés virados para trás."""
    def pernas(a):
        m = a[..., 3] > 0; ys, xs = np.nonzero(m)
        if not len(ys): return None
        y0 = ys.max() - int((ys.max() - ys.min()) * .33); sel = ys >= y0; cx = int(round(xs[sel].mean()))
        out = np.zeros((48, 96), bool); sub = m[y0:y0 + 48, max(0, cx - 48):cx + 48]; out[:sub.shape[0], :sub.shape[1]] = sub; return out
    r, rm = pernas(ref), pernas(ref[:, ::-1])
    out = []
    for a in frames:
        t = pernas(a)
        if t is not None and (t & rm).sum() / max(1, (t | rm).sum()) > (t & r).sum() / max(1, (t | r).sum()): a = a[:, ::-1].copy()
        out.append(a)
    return out
k = "curupira"
ref = anchor(hard(Image.open(os.path.join(S, k, "src.png")).convert("RGBA")))
ref0 = hard(Image.open(os.path.join(S, k, "src.png")).convert("RGBA"))
rows = [lock([hard(f) for f in fr(k, "walk")[1:9]], ref, False), lock([hard(f) for f in fr(k, "idle")[1:9]], ref, False),
        None, [hard(f) for f in fr(k, "hurt")[1:5]], [hard(f) for f in fr(k, "death")[1:9]],
        olha_igual([hard(f) for f in fr(k, "special")[1:9]], ref0)]
# golpe: o PixelLab virava o corpo no meio do arremesso; o golpe é montado com o começo/fim do arremesso (que olham certo)
# e o giro do cajado por cima da cabeça do especial — a bola de fogo em si é o efeito do jogo
A = olha_igual([hard(f) for f in fr(k, "attack")[1:9]], ref0); SP = rows[5]
rows[2] = [A[0], A[1], SP[2], SP[2], SP[3], SP[4], SP[5], A[7]]
sheet = Image.new("RGBA", (F * 8, F * 6))
for r, L in enumerate(rows):
    for c, a in enumerate(L[:8]): sheet.alpha_composite(ImageOps.mirror(Image.fromarray(a)), (c * F, r * F))
sheet.save(os.path.join(O, "boss-curupira.png"), optimize=True)
hs = [np.nonzero(a[..., 3])[0] for a in rows[1]]; print("curupira", [len(L) for L in rows], "altura parado:", float(np.median([h.max() - h.min() + 1 for h in hs])))
