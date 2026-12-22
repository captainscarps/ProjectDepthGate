#!/usr/bin/env python3
"""Golem de Lava HD (piloto de chefes HD, p216.381) — monta a folha 12×7 de 256 px a partir das tiras do PixelLab (scripts/gerar_lava2.py):
linha 0 andar 0–11 · 1 parado 12–23 · 2 ataque 24–35 (preparo 24–29, golpe 30–35) · 3 dano 36–43 · 4 morte 48–59 · 5 fase/pancada 60–71 · 6 rugido de entrada 72–83.
Saída: assets/pixel-art/bosses/boss-lava-golem-hd.png (+ anim/boss-lava-golem-hd-windup.png e -strike.png). A folha antiga de 128 px continua para o elite do deserto."""
import os, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(ROOT, "scripts/art-src/lava2"); B = os.path.join(ROOT, "assets/pixel-art/bosses"); F = 256; C = 12
def strip(n): im = Image.open(os.path.join(S, n + ".png")).convert("RGBA"); return [im.crop((i * F, 0, i * F + F, F)) for i in range(im.width // F)]
def hard(f): a = np.array(f); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return Image.fromarray(a)
rows = [strip("walk")[1:13], strip("idle")[1:13], strip("attack")[1:13], strip("hurt")[1:9], strip("death")[1:13], strip("slam")[1:13], strip("intro")[1:13]]
rows = [r for r in rows]
sheet = Image.new("RGBA", (F * C, F * 7))
for y, r in enumerate(rows):
    for x, f in enumerate(r): sheet.alpha_composite(hard(f), (x * F, y * F))
# a linha de dano tem 8 quadros; a de morte começa no quadro 48 (linha 4) — a linha 3 (36–47) tem 8 usados
sheet.save(os.path.join(B, "boss-lava-golem-hd.png"), optimize=True); print(sheet.size)
def save_strip(fr, name):
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.alpha_composite(hard(f), (i * F, 0))
    st.save(os.path.join(B, "anim", name), optimize=True)
att = rows[2]; save_strip(att[:6], "boss-lava-golem-hd-windup.png"); save_strip(att[6:], "boss-lava-golem-hd-strike.png")
a = np.array(rows[1][0])[..., 3] > 0; ys = np.where(a.any(1))[0]; xs = np.where(a.any(0))[0]; print("idle bbox h", ys[-1] - ys[0] + 1, "w", xs[-1] - xs[0] + 1, "pé", ys[-1])
