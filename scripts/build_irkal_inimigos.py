#!/usr/bin/env python3
"""Os Sete Portões: folhas dos inimigos (assets/pixel-art/enemies/v2/enemy-ik-*.png) e da Ammit (bosses/boss-ammit.png). 8 colunas; uma linha por animação, na ordem de LIN.
Pé sempre na mesma linha; tudo olhando para a direita. Galla = Sombra do Canal com outra cor (cinza de cinza com brasa nos olhos)."""
import os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = "scripts/art-src/irkal/ini-"
LIN = {"sombra": "walk idle attack hurt death costas frente", "argila": "walk idle attack hurt death costas frente", "escorpiao": "walk idle attack hurt death costas frente ferrao", "lamassu": "walk idle attack atordoada death",
 "ammit": "walk idle investida aviso mordida patada salto puxar engolir atordoada hurt fase death costas frente"}
def dura(im, mn=6):
    a = np.array(im.convert("RGBA")); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); l, n = nd.label(a[..., 3] > 0, np.ones((3, 3)))
    if n > 1: s = nd.sum(a[..., 3] > 0, l, range(1, n + 1)); a[~np.isin(l, [i + 1 for i, v in enumerate(s) if v >= mn])] = 0
    a[a[..., 3] == 0] = 0; return a
def alt(a): y = np.nonzero(a[..., 3].any(1))[0]; return int(y[0]), int(y[-1])
for n, L in LIN.items():
    L = L.split(); b = dura(Image.open(f"{D}{n}/base.png")); q = b.shape[0]; t0, p0 = alt(b); o = Image.new("RGBA", (q * 8, q * len(L)))
    for r, k in enumerate(L):
        im = Image.open(f"{D}{n}/{k}.png").convert("RGBA"); F = [dura(im.crop((i * q, 0, i * q + q, q))) for i in range(im.width // q)]; F = F[1:] if len(F) > 8 else F; s = 1; a0, a1 = alt(F[0])
        if k in ("costas", "frente"): s = (p0 - t0 + 1) / (alt(dura(im.crop((0, 0, q, q))))[1] - alt(dura(im.crop((0, 0, q, q))))[0] + 1)
        for c, a in enumerate(F[:8]):
            x = Image.fromarray(a); dy = p0 - a1 if k in ("costas", "frente") else 0
            if not .97 < s < 1.03: x = x.resize((round(q * s), round(q * s)), Image.LANCZOS); dy = p0 - round(a1 * s)
            f = Image.new("RGBA", (q, q)); f.paste(x, ((q - x.width) // 2, dy), x); o.paste(Image.fromarray(dura(f)), (c * q, r * q))
    dest = "assets/pixel-art/bosses/boss-ammit.png" if n == "ammit" else f"assets/pixel-art/enemies/v2/enemy-ik-{n}.png"; o.quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(dest, optimize=True); print(n, o.size, "pé", p0, "altura", p0 - t0 + 1, os.path.getsize(dest) // 1024, "KB")
    if n == "sombra":
        a = np.array(o).astype(float); g = a[..., :3].max(2); olho = (a[..., :3].min(2) > 150) & (a[..., 3] > 0); v = np.stack([g * .95 + 16, g * .62 + 8, g * .74 + 14], -1); a[..., :3] = np.where(a[..., 3:] > 0, v, 0); a[olho, :3] = (255, 196, 90); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save("assets/pixel-art/enemies/v2/enemy-ik-galla.png", optimize=True)
