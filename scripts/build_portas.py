#!/usr/bin/env python3
"""Portas novas por região (p216.236) → assets/pixel-art/doors/door3-<estilo>-<h|v>.png
Quadros (5): 0 fechada · 1 e 2 abrindo · 3 aberta · 4 trancada (correntes com cadeado).
h (paredes de cima/baixo): 64×64, porta de frente dentro do arco (arte do PixelLab). Aberta, o vão do arco fica
  transparente (vê-se o chão do jogo) e as duas folhas ficam recolhidas junto às dobradiças; os quadros de abrir são
  as folhas encolhendo até lá.
v (paredes laterais): 32×64, arte própria vista de cima (lado-*.png de scripts/gerar_portas_lado.py): batentes em
  cima e embaixo, folha comprida no meio que recolhe até o batente de cima.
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
LADO = {"ruinas": ("lado-0.png", None), "catacumbas": ("lado-2.png", None), "fortaleza": ("lado2-1.png", None),
        "glacial": ("lado2-3.png", None), "portao": ("lado-3.png", (64, 0, 128, 128))}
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
    # vão do arco: em cada linha, do primeiro ao último pixel da folha — fica transparente quando a porta abre, e o
    # chão do jogo aparece por ele (a porta abre para a sala, não para um túnel desenhado)
    hole = np.zeros_like(leaf)
    for yy in range(y0, y1 + 1):
        xs = np.nonzero(leaf[yy])[0]
        if len(xs) > 1: hole[yy, xs[0]:xs[-1] + 1] = True
    base = np.array(cl); base[hole] = 0; base = Image.fromarray(base)
    frames = [cl]
    for f in (.6, .28, .13):   # folhas girando para dentro: cada metade encolhe até a sua dobradiça e escurece
        fr = base.copy()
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
    lk = cl.copy(); ch = CH.resize((int((x1 - x0) * 1.05), int((x1 - x0) * 1.05)), Image.LANCZOS)
    lk.alpha_composite(ch, (int(cx - ch.width / 2), int((y0 + y1) / 2 - ch.height / 2 + 6))); frames.append(lk)
    bb = cl.getbbox()
    H = Image.new("RGBA", (64 * 5, 64))
    for i, fr in enumerate(frames):
        c = fr.crop(bb); s = 64 / c.width; c = c.resize((64, min(64, round(c.height * s))), Image.LANCZOS)
        cell = Image.new("RGBA", (64, 64)); cell.alpha_composite(c, (0, 64 - c.height)); H.alpha_composite(hard(cell), (i * 64, 0))
    H.save(os.path.join(OUT, f"door3-{k}-h.png"), optimize=True)
    # ── lateral (v): arte própria vista de cima (scripts/gerar_portas_lado.py) — batente de pedra em cima e embaixo,
    #    folha comprida no meio que gira e recolhe até o batente de cima; trancada = correntes sobre a folha.
    n, cr = LADO[k]; sv = Image.open(os.path.join(SRC, k, n)).convert("RGBA")
    if cr: sv = sv.crop(cr)
    sv = sv.crop(sv.getbbox()); sc = 64 / sv.height; vw = min(30, round(sv.width * sc))
    sv = hard(sv.resize((vw, 64), Image.LANCZOS)); ox = (32 - vw) // 2
    P0, P1 = 13, 51   # batentes: 0–13 e 51–64; folha no meio
    post = Image.new("RGBA", (vw, 64)); post.alpha_composite(sv.crop((0, 0, vw, P0)), (0, 0)); post.alpha_composite(sv.crop((0, P1, vw, 64)), (0, P1))
    leafv = sv.crop((0, P0, vw, P1))
    V = Image.new("RGBA", (32 * 5, 64))
    def vframe(f, lock=False):
        c = Image.new("RGBA", (32, 64))
        c.alpha_composite(Image.new("RGBA", (max(2, vw - 8), P1 - P0), (12, 10, 10, 90)), (ox + 4, P0))   # vão escuro
        if f > 0:
            hh = max(2, round((P1 - P0) * f)); lf = leafv.resize((vw, hh), Image.NEAREST); la = np.array(lf).astype(float)
            la[..., :3] *= .7 + .3 * f; c.alpha_composite(Image.fromarray(la.astype(np.uint8)), (ox, P0))
        c.alpha_composite(post, (ox, 0))
        if lock: ch2 = hard(CH.resize((26, 26), Image.LANCZOS)); c.alpha_composite(ch2, (3, 19))
        return c
    for i, f in enumerate((1, .62, .28, 0)): V.alpha_composite(vframe(f), (i * 32, 0))
    V.alpha_composite(vframe(1, True), (4 * 32, 0))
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
