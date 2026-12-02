"""Folhas das Sereias das Profundezas (p216.180) → assets/pixel-art/bosses/boss-sereia-a.png (cores da arte original:
cabelo e cauda verde-água, barbatanas roxas) e boss-sereia-b.png (carmesim: cabelo e escamas vermelho-sangue,
barbatanas azul-escuras, pele cinza-azulada). Quadros 128×128, 9 colunas, uma linha por animação:
  0 idle (0–8) · 1 swim (9–17) · 2 claw (18–26) · 3 scream (27–35) · 4 hurt (36–40) · 5 death (45–53)
Fontes: scripts/art-src/sereias/<anim>.png (scripts/gerar_sereias.py)."""
import os, colorsys
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "scripts/art-src/sereias"); F = 128
ROWS = ["idle", "swim", "claw", "scream", "hurt", "death"]
sheet = Image.new("RGBA", (F * 9, F * len(ROWS)))
for r, n in enumerate(ROWS):
    im = Image.open(os.path.join(S, n + ".png")).convert("RGBA")
    for i in range(min(9, im.width // F)): sheet.alpha_composite(im.crop((i * F, 0, i * F + F, F)), (i * F, r * F))
out = os.path.join(ROOT, "assets/pixel-art/bosses"); sheet.save(os.path.join(out, "boss-sereia-a.png"), optimize=True)
# variação carmesim: troca de matiz por faixa (o dourado das joias e da coroa fica igual)
RULES = [(150, 215, .15, lambda H, S_, V: (352 / 360, S_ * 1.05, V * .95)),     # verde-água → vermelho-sangue
         (255, 335, .30, lambda H, S_, V: (225 / 360, S_ * .8, V * .75)),       # roxo → azul-escuro
         (215, 300, 0, lambda H, S_, V: (200 / 360, S_ * .6, V * 1.02))]        # pele lavanda → cinza-azulada
a = np.array(sheet).astype(float) / 255; ys, xs = np.nonzero(a[:, :, 3])
cache = {}
for y, x in zip(ys, xs):
    k = tuple((a[y, x, :3] * 255).astype(int))
    if k not in cache:
        H, S_, V = colorsys.rgb_to_hsv(*a[y, x, :3]); Hd = H * 360
        for lo, hi, smin, fn in RULES:
            if lo <= Hd < hi and S_ >= smin: H, S_, V = fn(H, S_, V); break
        cache[k] = colorsys.hsv_to_rgb(H % 1, min(1, S_), min(1, V))
    a[y, x, :3] = cache[k]
Image.fromarray((a * 255).round().astype(np.uint8), "RGBA").save(os.path.join(out, "boss-sereia-b.png"), optimize=True)
print("sereias", sheet.size)
