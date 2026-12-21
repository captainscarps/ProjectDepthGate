#!/usr/bin/env python3
"""Primeiros quadros reais para o PixelLab animar a água (p216.379): recortes do próprio mar pintado da Maré (rmb-*.png).
Saída em scripts/art-src/agua/: base-mar-a/b.png (mar aberto), base-piscina.png (poça central), base-costa.png (beira de ilha), todos 256×256 (pixels 2×, como no jogo)."""
import os, json, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); N = os.path.join(ROOT, "assets/pixel-art/newmaps"); D = os.path.join(ROOT, "scripts/art-src/agua")
M = json.load(open(os.path.join(N, "rmb-meta.json"))); Z = M["chunk"]; mos = Image.new("RGB", (M["cols"] * Z, M["rows"] * Z))
for y in range(M["rows"]):
    for x in range(M["cols"]): mos.paste(Image.open(os.path.join(N, f"rmb-{x}-{y}.png")).convert("RGB"), (x * Z, y * Z))
cov = np.array(Image.open(os.path.join(N, "rmb-cover.png")))[..., 3] > 0; from scipy import ndimage
dist = ndimage.distance_transform_edt(~cov)       # meia resolução: distância da terra
def crop(cx, cy, half=128): return mos.crop((cx - half * 2, cy - half * 2, cx + half * 2, cy + half * 2)).resize((256, 256), Image.NEAREST)   # janela de 256 px reais → 256 (pixel 2× já embutido)
# mar aberto: janelas 128×128 (meia res.) todas de água funda, longe de terra
H, W = dist.shape; ok = ndimage.minimum_filter(dist, size=130) > 14
ys, xs = np.nonzero(ok); rs = np.random.RandomState(3); picks = [(int(xs[i]), int(ys[i])) for i in rs.choice(len(xs), 2, replace=False)]
for k, (x, y) in zip("ab", picks): crop(x * 2, y * 2, 64).save(os.path.join(D, f"base-mar-{k}.png")); print("mar", k, x * 2, y * 2)
cx, cy, r = M["pool"]; Image.fromarray(np.array(mos.crop((cx - 256, cy - 256, cx + 256, cy + 256)).resize((256, 256), Image.NEAREST))).save(os.path.join(D, "base-piscina.png"))
# beira de ilha voltada para o sul (cachoeiras e penhasco) : escolhe uma faixa de costa com água no terço de baixo
c0 = None
for y in range(100, H - 100, 4):
    for x in range(100, W - 100, 4):
        win = cov[y - 64:y + 64, x - 64:x + 64]
        if .35 < win[:60].mean() < .65 and win[70:].mean() < .02 and win[:, :8].mean() > .2 and win[:, -8:].mean() > .2: c0 = (x, y); break
    if c0: break
c0 and crop(c0[0] * 2, c0[1] * 2, 64).save(os.path.join(D, "base-costa.png")); print("costa", c0)
