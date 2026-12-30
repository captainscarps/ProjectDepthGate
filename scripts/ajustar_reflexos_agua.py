#!/usr/bin/env python3
"""Reflexos de margem (assets/pixel-art/agua): quando dois recortes de água se cruzam, cada pixel fica só no primeiro — agora todos são desenhados juntos
(cenario-vivo.js) — e some a faixa reta que nascia no topo de um recorte aberto no meio da água. Uso: python3 scripts/ajustar_reflexos_agua.py [só ver: -n]"""
import json, os, re, sys
import numpy as np
from PIL import Image
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); AD = "assets/pixel-art/agua"; ver = "-n" in sys.argv
R = json.loads(re.search(r"const __CV_AGUA = (\{.*?\});", open("scripts/source/cenario-vivo.js").read()).group(1))
for r in ("kagoshima", "dunmere", "mata"): R[r] = json.loads(re.search(r'"agua":(\[\[.*?\]\])', open(f"scripts/source/{r}-data.js").read()).group(1))
for m, L in R.items():
    D = []
    for n, x, y, w, h, t in L:
        if not os.path.exists(f"{AD}/{n}-r.webp"): print("sem margem", n); continue
        im = np.array(Image.open(f"{AD}/{n}-m.png").convert("RGBA")); a = (im[..., 0] > 120) & (im[..., 3] > 40); rf = np.array(Image.open(f"{AD}/{n}-r.webp").convert("RGBA")); a0 = a.copy()
        if rf.shape[:2] != a.shape: print("sem margem", n); continue
        r0 = rf[..., 3].copy(); hh, ww = a.shape; x2, y2 = x // 2, y // 2
        for X, Y, A in D:
            xa, ya, xb, yb = max(x2, X), max(y2, Y), min(x2 + ww, X + A.shape[1]), min(y2 + hh, Y + A.shape[0])
            if xb > xa and yb > ya: a[ya - y2:yb - y2, xa - x2:xb - x2] &= ~A[ya - Y:yb - Y, xa - X:xb - X]
        topo = np.cumprod(a0, 0).astype(bool) if y > 0 else np.zeros_like(a); rf[..., 3][(~a & a0) | topo] = 0; D.append((x2, y2, a0))
        d1, d2 = int((a0 & ~a).sum()), int(((r0 > 0) & (rf[..., 3] == 0)).sum()); print(n, "repetidos", d1, "margem limpa", d2)
        if ver or not (d1 or d2): continue
        im[..., :3][~a] = 0; (Image.fromarray(im[..., 0]) if im[..., 3].min() == 255 else Image.fromarray(im)).save(f"{AD}/{n}-m.png", optimize=True); Image.fromarray(rf).save(f"{AD}/{n}-r.webp", quality=74, method=6)
