#!/usr/bin/env python3
"""Converte as tiras animadas do PixelLab (scripts/art-src/agua/*.png) nas folhas usadas pela Maré e grava os pontos de costa em rmb-meta.json.
Rodar DEPOIS de build_mare.py (que reescreve o meta): python3 scripts/build_agua_art.py"""
import os, json, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = os.path.join(ROOT, "scripts/art-src/agua"); OUT = os.path.join(ROOT, "assets/pixel-art/newmaps")
def frames(n, k=9): im = Image.open(os.path.join(SRC, n + ".png")).convert("RGBA"); return [im.crop((i * 256, 0, i * 256 + 256, 256)) for i in range(k)]
# 1) mar bravo: cada quadro vira um ladrilho contínuo (mistura com ele mesmo deslocado meia tela)
H = 252; u = np.arange(H); w1 = np.sin(np.pi * (u + .5) / H) ** 2; W = np.outer(w1, w1)[..., None]
for i, f in enumerate(frames("mar-b")):
    a = np.array(f.crop((2, 2, 254, 254)).convert("RGB")).astype(np.float32); s = np.roll(a, (H // 2, H // 2), (0, 1))
    Image.fromarray((((a * W + s * (1 - W)).clip(0, 255) / 255) ** 1.5 * 255 * .85).astype(np.uint8)).save(os.path.join(OUT, f"rmb-mar-{i}.png"))
# 2) redemoinho da poça
Image.fromarray(np.concatenate([np.array(f) for f in frames("redemoinho")], 1), "RGBA").save(os.path.join(OUT, "rmb-vort.png"))
# 3) arrebentação: só a espuma clara vira imagem (rochas e água escura ficam transparentes → nada "colado" por cima do mapa)
def foam(f):
    a = np.array(f).astype(np.float32); lum = a[..., :3].mean(2); al = np.clip((lum - 125) / 70, 0, 1) * (a[..., 3] / 255)
    a[..., 3] = al * 255; return a.astype(np.uint8)
Image.fromarray(np.concatenate([foam(f) for f in frames("arrebentacao")], 1), "RGBA").save(os.path.join(OUT, "rmb-surf.png"))
# 4) cachoeira: só a coluna d'água (sem o penhasco do quadro) e a névoa clara do pé
FA = frames("cachoeira-a"); FX, FY, FW, FH = 115, 44, 26, 80
Image.fromarray(np.concatenate([np.array(f.crop((FX, FY, FX + FW, FY + FH))) for f in FA], 1), "RGBA").save(os.path.join(OUT, "rmb-fall.png"))
def mist(f):
    a = np.array(f.crop((78, 160, 182, 212))).astype(np.float32); lum = a[..., :3].mean(2); a[..., 3] *= np.clip((lum - 150) / 60, 0, 1); return a.astype(np.uint8)
Image.fromarray(np.concatenate([mist(f) for f in FA], 1), "RGBA").save(os.path.join(OUT, "rmb-mist.png"))
# 5) pontos de costa: mar (cover transparente) junto da terra; ângulo = direção da terra. No quadro a terra fica embaixo à direita (45°).
cov = np.array(Image.open(os.path.join(OUT, "rmb-cover.png")))[..., 3] > 0; mp = os.path.join(OUT, "rmb-meta.json"); M = json.load(open(mp))
land = gaussian_filter(cov.astype(np.float32), 22); gy, gx = np.gradient(land); rng = np.random.RandomState(5); pts = []
cand = [(x, y) for y in range(40, cov.shape[0] - 40, 12) for x in range(40, cov.shape[1] - 40, 12) if not cov[y, x] and .28 < land[y, x] < .5 and np.hypot(gx[y, x], gy[y, x]) > .004]
rng.shuffle(cand); px, py, pr = M["pool"][0] / 2, M["pool"][1] / 2, M["pool"][2] / 2 + 60
for x, y in cand:
    if np.hypot(x - px, y - py) < pr or any(np.hypot(x - a, y - b) < 120 for a, b, _ in pts): continue
    ang = np.degrees(np.arctan2(gy[y, x], gx[y, x])); pts.append((x, y, ang - 45))
    if len(pts) >= 70: break
M["surf"] = [[int(x * 2), int(y * 2), round(float(a), 1)] for x, y, a in pts]; M["agua"] = 3
json.dump(M, open(mp, "w"), separators=(",", ":")); print("surf", len(pts))
