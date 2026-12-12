#!/usr/bin/env python3
"""Capitão Scarps em alta (p216.313): as folhas do jogo em quadros de 192×192 (1,5× a resolução dos outros heróis),
no mesmo mapa e no mesmo lugar do Samurai — o jogo desenha com 2/3 da escala (scarps.js), então ele fica do mesmo
tamanho na tela, só que bem mais nítido. Também um pouco mais baixo que antes (ALT = altura do Samurai × 0,96).
Entrada: scripts/art-src/armaduras/scarps-<anim>.png (quadros 192, gerar_scarps.py).
Saída: assets/pixel-art/characters/berserker-scarps-body.png (39 quadros), -dirs.png (8 linhas × 9; a corrida repete
a caminhada) e -sk.png (as linhas da folha "sk" do Samurai).
Uso: python3 scripts/build_scarps_hd.py"""
import json, os
import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/armaduras"); OUT = os.path.join(ROOT, "assets/pixel-art/characters")
F, K = 192, 1.5                     # quadro de entrada · quadro de saída (192) = 1,5 × o quadro do jogo (128)
S = round(128 * K); ALT = .96
E8 = [2, 3, 4, 5, 6, 7, 8, 8]
meta = json.load(open(os.path.join(OUT, "berserker-pack.json")))
FOOT, MAP = round(meta["footY"] * K), meta["map"]


def frames(key):
    im = Image.open(os.path.join(SRC, f"scarps-{key}.png")).convert("RGBA")
    return [im.crop((i * F, 0, i * F + F, F)) for i in range(im.width // F)]


def clean(im):
    a = np.array(im); a[..., 3] = np.where(a[..., 3] >= 110, 255, 0)
    op = a[..., 3] > 0; lab, n = ndimage.label(op, structure=np.ones((3, 3)))
    if n > 1:
        sz = ndimage.sum(op, lab, range(1, n + 1)); a[np.isin(lab, [i + 1 for i, s in enumerate(sz) if s < 30])] = 0
    a[a[..., 3] == 0] = 0
    return Image.fromarray(a, "RGBA")


def resize(fr, k):
    if abs(k - 1) < 1e-3: return clean(fr)
    return clean(fr.resize((round(F * k), round(F * k)), Image.LANCZOS, reducing_gap=None))


def bbox(im):
    ys, xs = np.nonzero(np.array(im)[..., 3] > 0); return xs, ys


def mean_col(im):
    a = np.array(im).astype(float); m = a[..., 3] > 0
    return a[..., :3][m].mean(axis=0) if m.any() else np.zeros(3)


hero0 = Image.open(os.path.join(OUT, "berserker-pack-t0-body.png")).convert("RGBA").crop((0, 0, 128, 128))
hx, hy = bbox(hero0); HH, OX = (hy.max() - hy.min()) * K * ALT, hx.mean() * K
ref = frames("idle")[0]; rx, ry = bbox(clean(ref))
k = HH / (ry.max() - ry.min())                                   # escala da arte de 192 para o tamanho no quadro de saída
base = mean_col(resize(ref, k))


def prep(fr, prev):
    f = resize(fr, k)
    if prev is not None and np.abs(mean_col(f) - base).max() > 40: return prev
    return f


def place(f, dx, dy):
    c = Image.new("RGBA", (S, S)); c.alpha_composite(f, (max(0, dx), max(0, dy)), (max(0, -dx), max(0, -dy))); return c


p0 = prep(ref, None); px_, py_ = bbox(p0)
DX, DY = round(OX - px_.mean()), FOOT - py_.max()
I, W, R, A, C, H, D = (frames(n) for n in ("idle", "walk", "run", "attack", "cast", "hurt", "death"))
EV = lambda X: [X[2], X[4], X[6], X[8], X[10], X[12]] if len(X) >= 13 else [X[1], X[2], X[3], X[5], X[6], X[7]]   # p216.317: ciclo de 12 → um sim um não (como o Samurai)
pick = {"idle": [I[1], I[3], I[5], I[7]], "idlevar": [I[2], I[6]], "walk": EV(W),
        "run": EV(R), "windupA": A[2], "windup": A[3], "hitA": A[4], "hit": A[5], "recovery": A[7],
        "guardStart": A[2], "guard": A[2], "hurt": H[3], "hurtB": H[4], "stunA": H[3], "stunB": H[4], "dashA": R[4], "dash": R[5],
        "castA": C[3], "cast": C[5], "castC": C[7], "deathA": D[4], "deathB": D[7], "deathC": D[8], "upA": I[1], "upB": I[1]}
n = max(max(v) if isinstance(v, list) else v for v in MAP.values()) + 1
body = Image.new("RGBA", (S * n, S)); prev = None
for key, idx in MAP.items():
    src = pick.get(key); idx = idx if isinstance(idx, list) else [idx]
    src = src if isinstance(src, list) else [src] * len(idx)
    for i, fr in zip(idx, src):
        prev = prep(fr, prev); body.alpha_composite(place(prev, DX, DY), (i * S, 0))
body.save(os.path.join(OUT, "berserker-scarps-body.png"), optimize=True)
# direções: frente, costas, diagonal de frente, diagonal de costas (andando); a corrida (linhas 4–7) repete
dirs = Image.new("RGBA", (S * 9, S * 8))
DIRS2 = os.path.exists(os.path.join(SRC, "scarps-dirs2-ne-run.png"))   # p216.317: andar e correr próprios
for r, d in enumerate(("south", "north", "se", "ne")):
  for row, kind in ((r, "walk"), (r + 4, "run")):
    fr = frames(f"dirs2-{d}-{kind}" if DIRS2 else f"dirs-{d}")[:9]; prev = None
    f0 = prep(fr[0], None); fx, fy = bbox(f0)
    top = fy.min(); band = fx[(fy >= top + (fy.max() - top) * .25) & (fy <= top + (fy.max() - top) * .55)]; band.sort()
    mid = (band[len(band) // 10] + band[-len(band) // 10 - 1]) / 2
    dx, dy = round(S / 2 - mid), FOOT - fy.max()
    for kk, f in enumerate(fr):
        prev = prep(f, prev); c = place(prev, dx, dy)
        dirs.alpha_composite(c, (kk * S, row * S))
dirs.save(os.path.join(OUT, "berserker-scarps-dirs.png"), optimize=True)
rows = meta["sk"]["rows"]; skrows = {"atk": "attack", "cast": "cast"}
sk = Image.new("RGBA", (S * 8, S * len(rows)))
for key, r in rows.items():
    src = skrows.get(key) or (f"sk-{key}" if os.path.exists(os.path.join(SRC, f"scarps-sk-{key}.png")) else "cast")
    fr = frames(src); prev = p0
    for kk, i in enumerate(E8):
        prev = prep(fr[min(i, len(fr) - 1)], prev); sk.alpha_composite(place(prev, DX, DY), (kk * S, r * S))
sk.save(os.path.join(OUT, "berserker-scarps-sk.png"), optimize=True)
print("scarps HD: quadro", S, "escala da arte", round(k, 3), "pé", FOOT, "dx,dy", DX, DY)
