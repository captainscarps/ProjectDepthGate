#!/usr/bin/env python3
"""Kagoshima (p216.422): monta as folhas dos moradores, os rostos das falas e os dois inimigos a partir de scripts/art-src/kagoshima (gerar_kagoshima.py).
Moradores: kagoshima/gente-<n>.png, 8 colunas de 128 px (linha 0 andando, 1 parado, 2 falando, 3 golpe do guarda), todos olhando para a ESQUERDA, pés na mesma linha.
Rostos: rosto-<n>-<k>.png (até 4 expressões). Inimigos: enemies/v2/enemy-<n>.png, 8×5 como os outros, olhando para a DIREITA."""
import json, os
import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D, O, F = "scripts/art-src/kagoshima", "assets/pixel-art/kagoshima", 128
PICK = json.load(open(f"{D}/escolhas.json"))
def dura(im):
    a = np.array(im.convert("RGBA")); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); l, n = nd.label(a[..., 3] > 0, np.ones((3, 3)))
    if n > 1: s = nd.sum(a[..., 3] > 0, l, range(1, n + 1)); a[~np.isin(l, [i + 1 for i, v in enumerate(s) if v >= 6])] = 0
    a[a[..., 3] == 0] = 0; return a
def tira(n, k): im = Image.open(f"{D}/{n}/{k}.png"); return [dura(im.crop((i * F, 0, i * F + F, F))) for i in range(im.width // F)]
def ancora(a): ys, xs = np.nonzero(a[..., 3]); c = ys.min() + (ys.max() - ys.min()) * .55; return xs[ys >= c].mean(), ys.max()
def prende(L, ref, pe, trava=True):                                            # mesma linha de pés e corpo no meio do quadro
    o = []
    for a in L:
        if not a[..., 3].any(): o.append(a); continue
        x, b = ancora(a); dx = round(64 - x) if trava else round(64 - ref[0]); dy = pe - (b if trava else ref[1]); q = np.zeros_like(a); s = nd.shift(a, (dy, dx, 0), order=0, mode="constant", cval=0); o.append(s)
    return o
DIREITA = {"genzo", "taro", "morador"}                                         # desenhados virados para a direita: a folha sai espelhada para todos olharem para o mesmo lado (p216.424)
for n in sorted(os.listdir(D)):
    if not os.path.exists(f"{D}/{n}/walk.png"): continue
    ref = ancora(dura(Image.open(f"{D}/{n}/opcoes-{PICK.get(n, 0)}.png")))
    if os.path.exists(f"{D}/{n}/talk.png"):
        L = [prende(tira(n, "walk")[1:9], ref, 121), prende(tira(n, "idle")[1:9], ref, 121, False), prende(tira(n, "talk")[1:9], ref, 121, False)]; os.path.exists(f"{D}/{n}/golpe.png") and L.append(prende(tira(n, "golpe")[1:9], ref, 121, False)); o = Image.new("RGBA", (F * 8, F * len(L)))
        [o.paste(ImageOps.mirror(Image.fromarray(a)) if n in DIREITA else Image.fromarray(a), (c * F, r * F)) for r, q in enumerate(L) for c, a in enumerate(q)]; o.quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(f"{O}/gente-{n}.png", optimize=True); print(n, "pés", ref[1], "altura", np.ptp(np.nonzero(L[1][0][..., 3])[0]) + 1)
    else:
        voa = n == "karasu"; L = [prende(tira(n, "walk")[1:9], ref, ref[1], not voa), *[prende(tira(n, k)[1:q], ref, ref[1], False) for k, q in (("idle", 9), ("attack", 9), ("hurt", 5), ("death", 9))]]; o = Image.new("RGBA", (F * 8, F * 5))
        [o.paste(ImageOps.mirror(Image.fromarray(a)), (c * F, r * F)) for r, q in enumerate(L) for c, a in enumerate(q)]; o.save(f"assets/pixel-art/enemies/v2/enemy-{n}.png", optimize=True); print(n, "inimigo")
EX = {"kiku": dict(talk=0, smile=2, calm=1, sadness=3, special=1, aggression=3), "jin": dict(talk=2, smile=1, calm=3, sadness=0, special=3, aggression=2), "enku": dict(talk=3, smile=2, calm=2, sadness=0, special=3, aggression=1), "taro": dict(talk=3, smile=2, calm=0, sadness=1, special=3, aggression=1), "sayo": dict(talk=2, smile=3, calm=0, sadness=1, special=2, aggression=2), "ren": dict(talk=3, smile=2, calm=1, sadness=1, special=2, aggression=1), "genzo": dict(talk=0, smile=1, calm=2, sadness=3, special=1, aggression=3), "ume": dict(talk=0, smile=1, calm=2, sadness=3, special=1, aggression=3)}
for n, e in EX.items():
    if not os.path.exists(f"{D}/{n}/rosto-0.png"): continue
    for k in range(4): Image.fromarray(dura(Image.open(f"{D}/{n}/rosto-{k}.png"))).quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(f"{O}/rosto-{n}-{k}.png", optimize=True)
print("const __KG_FACE = " + json.dumps({n: [e[k] for k in ("talk", "calm", "smile", "sadness", "aggression", "special")] for n, e in EX.items()}, separators=(",", ":")).replace('"', "") + ";")
