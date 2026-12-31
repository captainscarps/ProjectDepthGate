#!/usr/bin/env python3
"""Bichos que são a mesma folha em outra cor: a vista de costas e de frente também sai da mesma, trocando a paleta pixel a pixel.
Uso: python3 -I scripts/direcoes_cores.py /tmp/audi/anims.json"""
import base64, io, json, os, sys
import numpy as np
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art-src/direcoes/"); DB = json.load(open(sys.argv[1]))
F = {"pet-lobo": ["pet-lobo-branco", "pet-lobo-cinza", "pet-lobo-rubro"], "pet-cao": ["pet-cao-dourado", "pet-cao-preto", "pet-cao-branco"], "pet-gato-laranja": ["pet-gato-branco", "pet-gato-preto", "gato-g"], "pet-porco": ["pet-porco-preto"]}
g = lambda t: np.array(Image.open(io.BytesIO(base64.b64decode(DB[t + "-walk"]["png"].split(",")[1]))).convert("RGBA")).astype(int)
for b, L in F.items():
    A = g(b)
    for t in L:
        B = g(t); m = (A[..., 3] > 60) & (B[..., 3] > 60); P, inv = np.unique(A[m][:, :3], axis=0, return_inverse=True); inv = inv.ravel(); C = np.array([np.median(B[m][:, :3][inv == i], axis=0) for i in range(len(P))])
        for v in ("costas", "frente"):
            f = f"{D}{b}-{v}.png"
            if not os.path.exists(f): continue
            X = np.array(Image.open(f).convert("RGBA")); k = X[..., 3] > 0; q = X[k][:, :3].astype(float); d = ((q[:, None] - P[None]) ** 2).sum(-1); n = np.argsort(d, 1)[:, :3]; w = 1 / (np.take_along_axis(d, n, 1) + 12); w /= w.sum(1, keepdims=True); X[k, :3] = np.clip((C[n] * w[..., None]).sum(1), 0, 255); Image.fromarray(X).save(f"{D}{t}-{v}.png"); 
        print(t, "ok")
# os gatos de outra moldura (100 px): o preto e o siamês usam a mesma vista do gato preto e do branco, este com o tom creme do dono
import shutil
for v in ("costas", "frente"):
    shutil.copy(f"{D}pet-gato-preto-{v}.png", f"{D}gato-d-{v}.png")
    X = np.array(Image.open(f"{D}pet-gato-branco-{v}.png").convert("RGBA")).astype(float); X[..., :3] *= np.array((.99, .92, .80)); X = Image.fromarray(X.astype(np.uint8)); [X.save(f"{D}{t}-{v}.png") for t in ("gato-a", "pet-gato-siames")]
    shutil.copy(f"{D}pet-gato-laranja-{v}.png", f"{D}gato-o-{v}.png")
