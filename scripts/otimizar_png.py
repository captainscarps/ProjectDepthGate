#!/usr/bin/env python3
"""Regrava os PNG de assets/ no menor tamanho possível SEM perda: cada imagem é comparada pixel a pixel com a original e só troca se for igual.
Uso: python3 scripts/otimizar_png.py [pasta…]   (precisa de pyoxipng; lembra o que já fez em /tmp/oxi.txt)"""
import os, sys, io, hashlib
from concurrent.futures import ProcessPoolExecutor
import oxipng
from PIL import Image
def um(f):
    try:
        d = open(f, "rb").read(); o = oxipng.optimize_from_memory(d, level=3 if len(d) < 1.2e6 else 2)
        if len(o) >= len(d) * .985: return f, len(d), len(d), 0
        a, b = Image.open(io.BytesIO(d)).convert("RGBA"), Image.open(io.BytesIO(o)).convert("RGBA")
        if a.size != b.size or a.tobytes() != b.tobytes(): return f, len(d), len(d), -1
        open(f, "wb").write(o); return f, len(d), len(o), 1
    except Exception as e: return f, 0, 0, -2
if __name__ == "__main__":
    R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); P = "scripts/proporcao.json"; H = lambda f: hashlib.md5(open(f, "rb").read()).hexdigest(); M = __import__("json").load(open(P)); em_dia = [f for f in M if os.path.exists(f) and H(f) == M[f]]; feito = set(open("/tmp/oxi.txt").read().split("\n")) if os.path.exists("/tmp/oxi.txt") else set()
    L = [os.path.join(d, f) for p in (sys.argv[1:] or ["assets", "icons"]) for d, _, fs in os.walk(p) for f in fs if f.endswith(".png")]; L = sorted((f for f in L if f not in feito), key=os.path.getsize); A = B = n = 0; ruim = []
    with ProcessPoolExecutor(2) as ex, open("/tmp/oxi.txt", "a") as log:
        for f, a, b, k in ex.map(um, L, chunksize=4):
            A += a; B += b; n += 1; k < 0 and ruim.append(f); log.write(f + "\n"); n % 200 == 0 and (log.flush(), print(n, len(L), round(A / 1e6, 1), round(B / 1e6, 1), flush=True))
    print("FIM", n, round(A / 1e6, 1), "→", round(B / 1e6, 1), "MB; não trocadas por diferença:", ruim[:10])
    M.update({f: H(f) for f in em_dia}); __import__("json").dump(M, open(P, "w"), indent=1)  # mesmos pixels: a marca de proporção conferida continua valendo
