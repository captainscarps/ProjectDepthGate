#!/usr/bin/env python3
"""Capitão Scarps em alta (p216.327): monta as matrizes de 192 (scripts/art-src/hd/scarps-pack-*.png) a partir da
arte nova do PixelLab (scripts/art-src/scarps2, gerar_scarps2.py) — o desenho antigo vinha da roupa do Samurai
transferida e ficava borrado no jogo. Depois rode build_herois_128.py (folhas do jogo) e build_skins_herois.py.
• body: 39 quadros no mapa do pacote + andar (39–46) e correr (47–54) de 8 quadros no fim;
• dirs: andar/correr de frente, costas e diagonais (8 linhas × 9);
• sk: atk (ataque), cast (arremesso do barril), golpe, giro, impacto (salto da Abordagem), bloqueio, grito.
Uso: python3 scripts/build_scarps2.py"""
import json, os
import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/scarps2"); HDO = os.path.join(ROOT, "scripts/art-src/hd")
OUT = os.path.join(ROOT, "assets/pixel-art/characters")
S, FOOT, CX, H = 192, 177, 96, 146          # quadro, pé, centro e altura do capitão no quadro de 192


def strip(n):
    im = Image.open(os.path.join(SRC, n + ".png")).convert("RGBA"); f = im.height
    return [im.crop((i * f, 0, i * f + f, f)) for i in range(im.width // f)]


def clean(im):
    a = np.array(im); a[..., 3] = np.where(a[..., 3] >= 110, 255, 0)
    op = a[..., 3] > 0; lab, n = ndimage.label(op, structure=np.ones((3, 3)))
    if n > 1:
        sz = ndimage.sum(op, lab, range(1, n + 1)); a[np.isin(lab, [i + 1 for i, s in enumerate(sz) if s < 25])] = 0
    a[a[..., 3] == 0] = 0
    return Image.fromarray(a, "RGBA")


def bb(im):
    ys, xs = np.nonzero(np.array(im)[..., 3] > 100); return xs.min(), ys.min(), xs.max(), ys.max()


def seq(fr, k=None):
    """a sequência inteira com a escala e o deslocamento do 1º quadro (a pose parada): nada treme entre quadros"""
    x0, y0, x1, y1 = bb(fr[0]); k = k or H / (y1 - y0)
    dx, dy = round(CX - (x0 + x1) / 2 * k), round(FOOT - y1 * k); out = []
    for f in fr:
        g = clean(f.resize((round(f.width * k), round(f.height * k)), Image.LANCZOS))
        t = bb(g)[1] + dy; yy = dy - min(0, t - 1)                     # salto alto: encosta no topo em vez de cortar a cabeça
        c = Image.new("RGBA", (S, S)); c.alpha_composite(g, (max(0, dx), max(0, yy)), (max(0, -dx), max(0, -yy))); out.append(c)
    return out, k


I, K = seq(strip("idle")); W = seq(strip("walk"), K)[0]; R = seq(strip("run"), K)[0]; A = seq(strip("attack"), K)[0]
Hu = seq(strip("hurt"), K)[0]; D = seq(strip("death"), K)[0]
SK = {r: seq(strip(n), K)[0] for r, n in (("atk", "attack"), ("cast", "sk-arremesso"), ("golpe", "sk-golpe"), ("giro", "sk-giro"),
                                          ("impacto", "sk-impacto"), ("bloqueio", "sk-bloqueio"), ("grito", "sk-grito"))}
B = SK["bloqueio"]; C = SK["cast"]
pick = {"idle": [I[1], I[3], I[5], I[7]], "idlevar": [I[2], I[6]], "walk": [W[i] for i in (1, 2, 3, 5, 6, 7)], "run": [R[i] for i in (1, 2, 3, 5, 6, 7)],
        "windupA": A[2], "windup": A[3], "hitA": A[5], "hit": A[6], "recovery": A[7], "guardStart": B[2], "guard": B[3],
        "hurt": Hu[2], "hurtB": Hu[3], "stunA": Hu[3], "stunB": Hu[4], "dashA": R[3], "dash": R[4], "castA": C[2], "cast": C[4], "castC": C[6],
        "deathA": D[3], "deathB": D[6], "deathC": D[8], "upA": I[0], "upB": I[0]}
MAP = json.load(open(os.path.join(OUT, "scarps-pack.json")))["map"]
body = Image.new("RGBA", (S * 55, S))
for key, idx in MAP.items():
    if key in ("walk", "run") and idx and idx[0] >= 39: idx = list(range(6, 12)) if key == "walk" else list(range(12, 18))
    src = pick[key]; idx = idx if isinstance(idx, list) else [idx]; src = src if isinstance(src, list) else [src] * len(idx)
    for i, f in zip(idx, src): body.alpha_composite(f, (i * S, 0))
for j in range(8): body.alpha_composite(W[1 + j], ((39 + j) * S, 0)); body.alpha_composite(R[1 + j], ((47 + j) * S, 0))
body.save(os.path.join(HDO, "scarps-pack-body.png"))
dirs = Image.new("RGBA", (S * 9, S * 8))
for r, d in enumerate(("south", "north", "se", "ne")):
    for row, kind in ((r, "walk"), (r + 4, "run")):
        fr = seq(strip(f"dirs-{d}-{kind}"))[0][:9]
        for j, f in enumerate(fr): dirs.alpha_composite(f, (j * S, row * S))
dirs.save(os.path.join(HDO, "scarps-pack-dirs.png"))
ROWS = ("atk", "cast", "golpe", "giro", "impacto", "bloqueio", "grito"); sk = Image.new("RGBA", (S * 8, S * len(ROWS)))
for r, key in enumerate(ROWS):
    fr = SK[key]; n = len(fr)
    for j in range(8): sk.alpha_composite(fr[min(n - 1, round(1 + j * (n - 2) / 7))], (j * S, r * S))
sk.save(os.path.join(HDO, "scarps-pack-sk.png"))
print("ok escala", round(K, 3))
