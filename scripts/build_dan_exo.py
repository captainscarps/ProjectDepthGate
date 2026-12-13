#!/usr/bin/env python3
"""Exoesqueleto do Dan (p216.325): monta characters/dan-exo-{body,dirs,sk}.png (quadros de 128, mapa do dan-pack.json)
a partir das animações novas (gerar_dan_exo2.py: exo2-<pose>-<ação>.png, quadros de 192), com o Dan careca de barba
preta no cockpit. Perfil: parado, andar (também a corrida) e soco; direções: andar de frente, de costas e diagonais.
Tira o contorno vermelho que a IA deixa na borda. Uso: python3 scripts/build_dan_exo.py"""
import json, os
import numpy as np
from PIL import Image
from scipy import ndimage
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/dan"); OUT = os.path.join(ROOT, "assets/pixel-art/characters")
F, S, FOOT, CX, HT = 192, 128, 177, 96, 168          # quadro de origem, de saída, pé, centro e altura do exo (no de 192)


def strip(n):
    im = Image.open(os.path.join(SRC, f"exo2-{n}.png")).convert("RGBA"); return [im.crop((i * F, 0, i * F + F, F)) for i in range(im.width // F)]


def one(n):
    return Image.open(os.path.join(SRC, f"exo2-{n}.png")).convert("RGBA").resize((F, F))


def clean(im):
    a = np.array(im.convert("RGBA")); a[..., 3] = np.where(a[..., 3] >= 110, 255, 0)
    for _ in range(2):   # contorno vermelho da IA: pixel avermelhado encostado no fundo
        op = a[..., 3] > 0; edge = op & ndimage.binary_dilation(~op)
        r, g, b = [a[..., i].astype(int) for i in range(3)]; red = (r > g * 1.7) & (r > b * 1.7) & (r > 90)
        a[edge & red, 3] = 0
    a[a[..., 3] == 0] = 0; return Image.fromarray(a, "RGBA")


def bbox(im):
    ys, xs = np.nonzero(np.array(im)[..., 3] > 0); return xs.min(), ys.min(), xs.max(), ys.max()


def fit(seq):
    b = bbox(clean(seq[0])); k = HT / (b[3] - b[1]); out = []
    for fr in seq:
        c = clean(fr.resize((round(F * k), round(F * k)), Image.LANCZOS)); o = Image.new("RGBA", (F, F))
        o.paste(c, (round(CX - (b[0] + b[2]) / 2 * k), round(FOOT - b[3] * k)), c); out.append(o)
    return out


def down(im):
    a = np.array(im.convert("RGBA")).astype(np.float32); al = a[..., 3:4] / 255
    pm = np.concatenate([a[..., :3] * al, a[..., 3:4]], -1)
    r = np.stack([np.array(Image.fromarray(np.clip(pm[..., c], 0, 255).astype(np.uint8), "L").resize((S, S), Image.LANCZOS)).astype(np.float32) for c in range(4)], -1)
    A = r[..., 3:4]; rgb = np.where(A > 0, r[..., :3] / np.maximum(A, 1) * 255, 0)
    o = np.concatenate([np.clip(rgb, 0, 255), np.where(A >= 120, 255, 0)], -1).astype(np.uint8); o[o[..., 3] == 0] = 0
    return Image.fromarray(o, "RGBA")


def sheet(rows, cols):
    o = Image.new("RGBA", (cols * S, len(rows) * S))
    for y, r in enumerate(rows):
        for x, fr in enumerate(r): o.alpha_composite(down(fr), (x * S, y * S))
    return o


idle, walk, punch = fit(strip("side-idle")), fit(strip("side-walk")), fit(strip("side-punch"))
L = json.load(open(os.path.join(OUT, "dan-pack.json"))); M = L["map"]
body = [None] * 55
def put(ix, frs):
    for i, f in zip(ix if isinstance(ix, list) else [ix], frs if isinstance(frs, list) else [frs]): body[i] = f
put(M["idle"], [idle[i % len(idle)] for i in range(len(M["idle"]))]); put(M["idlevar"], [idle[0], idle[2 % len(idle)]])
put(list(range(6, 12)), walk[::2] + walk[1:2] * 2); put(list(range(12, 18)), walk[1::2] + walk[:2])
put(M["walk"], walk); put(M["run"], walk)
for k, i in zip(("windupA", "windup", "hitA", "hit", "recovery"), (1, 2, 3, 4, 6)): put(M[k], punch[min(i, len(punch) - 1)])
for k, i in zip(("castA", "cast", "castC"), (2, 4, 6)): put(M[k], punch[min(i, len(punch) - 1)])
for k in ("guardStart", "guard", "hurt", "hurtB", "stunA", "stunB", "deathA", "deathB", "deathC", "upA", "upB"): put(M[k], idle[0])
put(M["dashA"], walk[2]); put(M["dash"], walk[4])
body = [f or idle[0] for f in body]
sheet([body], 55).save(os.path.join(OUT, "dan-exo-body.png"))
dirs = []
for kind in ("walk", "run"):
    for d in ("south", "north", "se", "ne"):
        seq = fit([one(d)] + strip(f"{d}-walk")); dirs.append(seq)
sheet(dirs, 9).save(os.path.join(OUT, "dan-exo-dirs.png"))
sheet([punch[:8]] * 7, 8).save(os.path.join(OUT, "dan-exo-sk.png"))
print("exo ok")
