#!/usr/bin/env python3
"""Corrida para baixo, para cima e nas diagonais das skins que só tinham o andar (p216.263) — barata: animate-pixminimax
(1 geração por direção) a partir da pose parada de cada linha da folha de direções. Folhas <classe>-<skin>-dirs.png com
4 linhas (0 frente, 1 costas, 2 diagonal de frente, 3 diagonal de costas) ganham as linhas 4–7 (as mesmas, correndo).
Fontes em scripts/art-src/corrida-skins/<folha>-<linha>.png (9 quadros 128×128). Uso:
  PIXELLAB_API_KEY=... python3 scripts/gerar_corrida_skins.py mage-vendaval-dirs [outra-dirs …]
Amostra antes de gastar: ROWS=0 gera só a linha 0 (frente) e não mexe na folha até as 4 linhas existirem."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
from pixellab_api import post, job, images_of, b64, balance
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(ROOT, "assets/pixel-art/characters"); A = os.path.join(ROOT, "scripts/art-src/corrida-skins"); os.makedirs(A, exist_ok=True)
DIR = {0: ("south", "front view, facing the viewer, running straight toward the camera"), 1: ("north", "back view, facing away, running straight away from the camera"),
       2: ("south-east", "three-quarter front view, running diagonally toward the camera"), 3: ("north-east", "three-quarter back view, running diagonally away from the camera")}
def bb(x):
    ys, xs = np.nonzero(x[..., 3] > 40); return xs.mean(), ys.max()
b0 = balance()["subscription"]["generations"]
ROWS = [int(r) for r in os.environ.get("ROWS", "0,1,2,3").split(",")]
# coluna da pose de partida por folha (a do Berserker sem capacete começa de perfil na coluna 0; a 8 está de frente)
SRC_COL = {"berserker-nh-dirs": 8}
for nome in sys.argv[1:]:
    p = os.path.join(C, nome + ".png"); a = np.array(Image.open(p).convert("RGBA"))
    if a.shape[0] >= 8 * 128: print(nome, "já tem corrida"); continue
    out = np.zeros((8 * 128, a.shape[1], 4), np.uint8); out[:4 * 128] = a; falta = 0
    for r in range(4):
        sc = SRC_COL.get(nome, 0); dst = os.path.join(A, f"{nome}-{r}.png"); src = a[r * 128:(r + 1) * 128, sc * 128:(sc + 1) * 128]
        if not os.path.exists(dst) and r not in ROWS: falta = 1; continue
        if not os.path.exists(dst):
            d, vv = DIR[r]
            fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(Image.fromarray(src)), "frame_count": 8, "no_background": True, "drift_threshold": 0,
                  "description": "running fast with quick alternating strides, knees lifting, arms pumping, body never turns sideways, " + vv,
                  "direction": d, "subject_description": "the same hero character exactly as in the image, same outfit and colors", "initial_pose": vv.split(",")[0] + ", standing", "seed": 9})))
            st = Image.new("RGBA", (128 * len(fr), 128))
            for i, f in enumerate(fr): st.paste(f.convert("RGBA").resize((128, 128), Image.NEAREST) if f.size != (128, 128) else f.convert("RGBA"), (i * 128, 0))
            st.save(dst); print(nome, r, len(fr), flush=True)
        s = np.array(Image.open(dst).convert("RGBA")); cx0, fy0 = bb(src); cx1, fy1 = bb(s[:, :128]); dx, dy = int(round(cx0 - cx1)), int(fy0 - fy1)
        out[(r + 4) * 128:(r + 5) * 128, 0:128] = src
        for i in range(1, min(9, s.shape[1] // 128)):
            f = s[:, i * 128:(i + 1) * 128]; o = np.zeros_like(f)
            o[max(0, dy):128 + min(0, dy), max(0, dx):128 + min(0, dx)] = f[max(0, -dy):128 + min(0, -dy), max(0, -dx):128 + min(0, -dx)]
            out[(r + 4) * 128:(r + 5) * 128, i * 128:(i + 1) * 128] = o
    if falta: print(nome, "amostra pronta (folha não alterada)"); continue
    Image.fromarray(out).save(p, optimize=True); print(nome, "ok")
print("gasto", b0 - balance()["subscription"]["generations"])
