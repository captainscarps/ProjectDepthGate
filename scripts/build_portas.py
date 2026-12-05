#!/usr/bin/env python3
"""Portas novas por região (p216.236) → assets/pixel-art/doors/door3-<estilo>-<h|v>.png
Quadros (5): 0 fechada · 1 e 2 abrindo · 3 aberta · 4 trancada (correntes com cadeado).
h (paredes de cima/baixo): 64×64, porta de frente dentro do arco (arte do PixelLab: fechada e aberta repintada); os
  quadros de abrir são as duas folhas da porta fechada encolhidas em direção às dobradiças, sobre a passagem aberta.
v (paredes laterais): 32×64, montada da mesma arte: batentes de pedra em cima e embaixo, folha de lado no meio que
  gira até encostar no batente de cima.
Fontes: scripts/art-src/portas/<estilo>/opcoes-<n>.png, aberta.png, escolhas.json; correntes/opcoes-1.png.
Uso: python3 scripts/build_portas.py"""
import os, json
import numpy as np
from PIL import Image, ImageOps
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/portas"); OUT = os.path.join(ROOT, "assets/pixel-art/doors")
ESC = json.load(open(os.path.join(SRC, "escolhas.json")))
def hard(im):
    a = np.array(im.convert("RGBA")); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return Image.fromarray(a)
def fit(im, w, h):   # reduz mantendo proporção, encostado embaixo e centralizado
    bb = im.getbbox(); c = im.crop(bb); s = min(w / c.width, h / c.height)
    c = c.resize((max(1, round(c.width * s)), max(1, round(c.height * s))), Image.LANCZOS)
    o = Image.new("RGBA", (w, h)); o.alpha_composite(c, ((w - c.width) // 2, h - c.height)); return hard(o), bb, s
CH = Image.open(os.path.join(SRC, "correntes", "opcoes-1.png")).convert("RGBA")
for k, e in ESC.items():
    cl = Image.open(os.path.join(SRC, k, f"opcoes-{e['op']}.png")).convert("RGBA")
    op = Image.open(os.path.join(SRC, k, "aberta.png")).convert("RGBA")
    x0, y0, x1, y1 = e["folha"]
    # máscara da folha: o que mudou entre fechada e aberta dentro da caixa da folha
    A, B = np.array(cl).astype(int), np.array(op).astype(int)
    diff = (np.abs(A[..., :3] - B[..., :3]).sum(-1) > 40) | (A[..., 3] != B[..., 3])
    box = np.zeros_like(diff); box[y0:y1 + 1, x0:x1 + 1] = True; leaf = diff & box & (A[..., 3] > 0)
    cx = (x0 + x1) / 2
    frames = [cl]
    for f in (.6, .25):   # folhas girando: cada metade encolhe na direção da sua dobradiça e escurece
        fr = op.copy()
        for side in (0, 1):
            L = np.zeros_like(A); m = leaf.copy(); m[:, int(cx):] = False if side == 0 else m[:, int(cx):]
            if side == 1: m[:, :int(cx)] = False
            L[m] = A[m]; half = Image.fromarray(L.astype(np.uint8))
            hx0, hx1 = (x0, int(cx)) if side == 0 else (int(cx), x1 + 1); w = hx1 - hx0
            strip = half.crop((hx0, 0, hx1, 128)); nw = max(2, round(w * f))
            strip = strip.resize((nw, 128), Image.NEAREST)
            sa = np.array(strip).astype(float); sa[..., :3] *= .62 + .38 * f; strip = Image.fromarray(sa.astype(np.uint8))
            fr.alpha_composite(strip, (hx0 if side == 0 else hx1 - nw, 0))
        frames.append(fr)
    frames.append(op)
    lk = cl.copy(); ch = CH.resize((int((x1 - x0) * 1.05), int((x1 - x0) * 1.05)), Image.LANCZOS)
    lk.alpha_composite(ch, (int(cx - ch.width / 2), int((y0 + y1) / 2 - ch.height / 2 + 6))); frames.append(lk)
    bb = cl.getbbox()
    H = Image.new("RGBA", (64 * 5, 64))
    for i, fr in enumerate(frames):
        c = fr.crop(bb); s = 64 / c.width; c = c.resize((64, min(64, round(c.height * s))), Image.LANCZOS)
        cell = Image.new("RGBA", (64, 64)); cell.alpha_composite(c, (0, 64 - c.height)); H.alpha_composite(hard(cell), (i * 64, 0))
    H.save(os.path.join(OUT, f"door3-{k}-h.png"), optimize=True)
    # ── lateral (v): batentes de pedra + folha de lado ────────────────────────────────────────────────────────────────
    # batente: faixa de pedra do arco logo acima da folha (no portão, a parede de pedra embaixo, à esquerda)
    sb = (8, 86, 72, 110) if k == "portao" else (int(cx) - 32, max(0, y0 - 26), int(cx) + 32, max(24, y0 - 2))
    if k == "catacumbas":   # o topo do arco tem a caveira (fica esticada); usa o pilar esquerdo deitado
        stone = hard(cl.crop((8, 58, 32, 118)).rotate(90, expand=True).resize((32, 12), Image.LANCZOS))
    else: stone = hard(cl.crop(sb).resize((32, 12), Image.LANCZOS))
    leafimg = Image.fromarray(np.where(leaf[..., None], A, 0).astype(np.uint8)).crop((x0, y0, x1 + 1, y1 + 1))
    V = Image.new("RGBA", (32 * 5, 64))
    def vframe(hh, lock=False):
        c = Image.new("RGBA", (32, 64))
        if hh > 0:
            lf = leafimg.resize((18, hh), Image.LANCZOS); la = np.array(lf).astype(float)
            la[..., :3] *= .75 + .25 * hh / 40; lf = hard(Image.fromarray(la.astype(np.uint8)))
            sh = Image.new("RGBA", (18, hh), (0, 0, 0, 80)); c.alpha_composite(sh, (9, 13))   # sombra da folha no chão
            c.alpha_composite(lf, (7, 12))
        c.alpha_composite(stone, (0, 0)); c.alpha_composite(ImageOps.flip(stone), (0, 52))
        if lock:
            ch2 = hard(CH.resize((28, 28), Image.LANCZOS)); c.alpha_composite(ch2, (2, 18))
        return c
    for i, hh in enumerate((40, 26, 12, 0)): V.alpha_composite(vframe(hh), (i * 32, 0))
    V.alpha_composite(vframe(40, True), (4 * 32, 0))
    V.save(os.path.join(OUT, f"door3-{k}-v.png"), optimize=True)
    print(k, "ok")
prev = Image.new("RGBA", (64 * 5 * 3 + 20, len(ESC) * 3 * 64 + 40), (40, 40, 48, 255))
for r, k in enumerate(ESC):
    h = Image.open(os.path.join(OUT, f"door3-{k}-h.png")); v = Image.open(os.path.join(OUT, f"door3-{k}-v.png"))
    prev.alpha_composite(h.resize((h.width * 3, h.height * 3), Image.NEAREST), (0, r * 200)); prev.alpha_composite(v.resize((v.width * 3, v.height * 3), Image.NEAREST), (0, r * 200 + 0) if False else (0, r * 200))
prev2 = Image.new("RGBA", (64 * 5 * 3 + 32 * 5 * 3 + 30, len(ESC) * 200), (40, 40, 48, 255))
for r, k in enumerate(ESC):
    h = Image.open(os.path.join(OUT, f"door3-{k}-h.png")); v = Image.open(os.path.join(OUT, f"door3-{k}-v.png"))
    prev2.alpha_composite(h.resize((h.width * 3, h.height * 3), Image.NEAREST), (0, r * 200))
    prev2.alpha_composite(v.resize((v.width * 3, v.height * 3), Image.NEAREST), (64 * 15 + 30, r * 200))
prev2.save("/tmp/qa/portas_folhas.png")
