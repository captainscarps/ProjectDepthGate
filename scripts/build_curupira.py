#!/usr/bin/env python3
"""Curupira (p216.196) — monta a folha do chefe a partir das tiras do PixelLab (scripts/gerar_curupira.py).
Quadros 128×128, 8 colunas, espelhado para olhar à direita (e com os pés sempre virados para trás):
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

def pes_para_tras(a, face=1):   # Curupira: pés virados. Olhando à direita, os dedos têm de apontar para a esquerda;
    # cada pé (base de cada perna) que aponte para a frente é espelhado em volta do tornozelo
    a=a.copy(); al=a[...,3]>0
    if not al.any(): return a,0
    ys,xs=np.nonzero(al); yb=ys.max(); n=0
    band=np.zeros_like(al); band[max(0,yb-22):yb+1]=al[max(0,yb-22):yb+1]
    lab,k=ndimage.label(band)
    for i in range(1,k+1):
        c=lab==i; cy,cx=np.nonzero(c)
        if cx.max()-cx.min()<6 or len(cx)<25: continue          # cajado / restos
        b=cy.max(); foot=c&(np.arange(a.shape[0])[:,None]>=b-6)
        shin=c&(np.arange(a.shape[0])[:,None]>=b-14)&(np.arange(a.shape[0])[:,None]<b-8)
        if shin.sum()<4: continue
        ax=np.nonzero(shin)[1].mean(); fy,fx=np.nonzero(foot)
        if (fx.mean()-ax)*face<=1: continue                     # já aponta para trás
        px=a[fy,fx].copy(); a[fy,fx]=0
        nx=np.round(2*ax-fx).astype(int); ok=(nx>=0)&(nx<a.shape[1])
        a[fy[ok],nx[ok]]=px[ok]; n+=1
    return a,n
k = "curupira"
ref = anchor(hard(Image.open(os.path.join(S, k, "src.png")).convert("RGBA")))
rows = [lock([hard(f) for f in fr(k, "walk")[1:9]], ref, False), lock([hard(f) for f in fr(k, "idle")[1:9]], ref, False),
        [hard(f) for f in fr(k, "attack")[1:9]], [hard(f) for f in fr(k, "hurt")[1:5]], [hard(f) for f in fr(k, "death")[1:9]],
        [hard(f) for f in fr(k, "special")[1:9]]]
sheet = Image.new("RGBA", (F * 8, F * 6))
for r, L in enumerate(rows):
    for c, a in enumerate(L[:8]): sheet.alpha_composite(Image.fromarray(pes_para_tras(np.array(ImageOps.mirror(Image.fromarray(a))))[0]), (c * F, r * F))
sheet.save(os.path.join(O, "boss-curupira.png"), optimize=True)
hs = [np.nonzero(a[..., 3])[0] for a in rows[1]]; print("curupira", [len(L) for L in rows], "altura parado:", float(np.median([h.max() - h.min() + 1 for h in hs])))
