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
def hard(f, pes=True):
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
def pes_virados(a, face_left=True, look=26):
    """Garante os pés do Curupira virados para trás em cada quadro: acha cada pé (perna que chega ao chão), o tornozelo
    (ponto mais fino logo acima do pé) e, se os dedos estiverem apontando para a frente, espelha só o pé em volta do
    tornozelo. Com o desenho virado para a esquerda, dedos para trás = para a direita."""
    a = a.copy(); al = a[..., 3] > 0
    if not al.any(): return a
    ys, xs = np.nonzero(al); yb = ys.max(); band = al.copy(); band[:yb - look] = False
    lab, n = ndimage.label(band)
    for i in range(1, n + 1):
        c = lab == i; cy, cx = np.nonzero(c)
        if len(cy) < 30 or cy.max() < yb - 16: continue   # pé apoiado ou levantado no passo
        rows = range(cy.min(), cy.max() + 1); w = {y: np.nonzero(c[y])[0] for y in rows}
        cand = [y for y in rows if len(w[y]) and y < cy.max() - 4]
        if not cand: continue
        ya = min(cand, key=lambda y: (w[y].max() - w[y].min(), -y)); ax = (w[ya].min() + w[ya].max()) / 2
        foot = c.copy(); foot[:ya + 1] = False; fy, fx = np.nonzero(foot)
        if not len(fx): continue
        frente = (ax - fx.min()) > (fx.max() - ax) + 2 if face_left else (fx.max() - ax) > (ax - fx.min()) + 2
        if not frente: continue
        px = a[fy, fx].copy(); a[fy, fx] = 0; nx = np.round(2 * ax - fx).astype(int); ok = (nx >= 0) & (nx < a.shape[1])
        a[fy[ok], nx[ok]] = px[ok]
    return a
k = "curupira"
ref = anchor(hard(Image.open(os.path.join(S, k, "src.png")).convert("RGBA")))
ref0 = hard(Image.open(os.path.join(S, k, "src.png")).convert("RGBA"))
P = lambda L: [pes_virados(x) for x in L]
rows = [lock(P([hard(f) for f in fr(k, "walk")[1:9]]), ref, False), lock(P([hard(f) for f in fr(k, "idle")[1:9]]), ref, False),
        P(olha_igual([hard(f) for f in fr(k, "attack")[1:9]], ref0)), P([hard(f) for f in fr(k, "hurt")[1:5]]),
        P([hard(f) for f in fr(k, "death")[1:5]]) + [hard(f) for f in fr(k, "death")[5:9]],   # caído no chão: sem pés para virar
        P(olha_igual([hard(f) for f in fr(k, "special")[1:9]], ref0))]
sheet = Image.new("RGBA", (F * 8, F * 6))
for r, L in enumerate(rows):
    for c, a in enumerate(L[:8]): sheet.alpha_composite(ImageOps.mirror(Image.fromarray(a)), (c * F, r * F))
sheet.save(os.path.join(O, "boss-curupira.png"), optimize=True)
hs = [np.nonzero(a[..., 3])[0] for a in rows[1]]; print("curupira", [len(L) for L in rows], "altura parado:", float(np.median([h.max() - h.min() + 1 for h in hs])))
