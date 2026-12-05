#!/usr/bin/env python3
"""Templo tomado pela floresta (p216.237) → assets/pixel-art/ruins-temple/rt-<peça>.png
Pega a opção escolhida de cada peça (scripts/art-src/ruinas-templo/<peça>/opcoes-<n>.png), recorta, reduz para o
tamanho final no jogo (já em pixels do jogo, sem escala em tempo real) e endurece o alfa. Nos decalques de musgo,
rachadura e hera o PixelLab desenhou um pedaço de chão/parede atrás — isso é retirado (fica só o que é planta, raiz ou
fenda), para a peça se misturar ao chão do jogo sem formar um quadrado.
Uso: python3 scripts/build_ruinas_templo.py"""
import os
import numpy as np
from PIL import Image, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/ruinas-templo"); OUT = os.path.join(ROOT, "assets/pixel-art/ruins-temple")
os.makedirs(OUT, exist_ok=True)
# peça: (opção, tamanho final (lado maior em px), limpeza)
ESC = {
 "coluna": (0, 62, None), "estatua": (1, 84, None), "altar": (0, 54, None), "pedra": (1, 46, None),
 "fonte": (1, 54, None), "fragmento": (1, 52, None), "arvore": (2, 150, None), "escombros": (1, 104, None),
 "musgo": (1, 64, "planta"), "rachadura": (0, 60, "fenda"), "raizes": (0, 72, "planta"), "folhas": (0, 44, None),
 "mosaico": (2, 112, None), "hera": (2, 64, "verde"),
}
def limpa(im, modo):
    a = np.array(im).astype(float) / 255; c = a[..., :3]
    mx, mn = c.max(-1), c.min(-1); s = (mx - mn) / np.maximum(mx, 1e-3)
    keep = (s > .28) & (mx > .08)
    if modo == "fenda": keep |= mx < .14
    if modo == "verde":   # só folhas: matiz verde
        r, g, b = c[..., 0], c[..., 1], c[..., 2]; keep &= (g >= r * .95) & (g >= b)
    m = np.array(Image.fromarray((keep * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(3))) > 127
    o = np.array(im); o[..., 3] = np.where(m & (a[..., 3] > .4), 255, 0); return Image.fromarray(o)
def hard(im):
    a = np.array(im); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); return Image.fromarray(a)
for k, (n, lado, modo) in ESC.items():
    im = Image.open(os.path.join(SRC, k, f"opcoes-{n}.png")).convert("RGBA")
    if modo: im = limpa(im, modo)
    im = im.crop(im.getbbox()); s = lado / max(im.size)
    im = hard(im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS))
    if k == "mosaico":   # meio apagado: o chão do jogo aparece através
        a = np.array(im); a[..., 3] = (a[..., 3] * .8).astype(np.uint8); im = Image.fromarray(a)
    im.save(os.path.join(OUT, f"rt-{k}.png"), optimize=True); print(k, im.size)
