#!/usr/bin/env python3
"""REGRA DO JOGO: todo adulto tem a proporção dos heróis (cabeça ≈ 8 px e altura 44 a 50 px na escala do jogo). Quem nasce do PixelLab com a cabeça
grande passa por aqui: só a cabeça encolhe, com transição suave no pescoço, em TODOS os quadros da folha; quem fica ao lado (lança, jarro, mochila) não deforma.
TAB: folha → [queixo (px a partir do topo do quadro parado), meia largura da cabeça, centro x da cabeça, fator]. Lido pelos construtores de gente.
Uso: python3 -I scripts/proporcao.py <região>   aplica nas folhas prontas (uma vez: marca em scripts/proporcao.json)   |   --mede confere tudo e falha se alguém fugir."""
import json, os, sys, hashlib
import numpy as np
from PIL import Image
from scipy import ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); MARCA = "scripts/proporcao.json"; TAB = json.load(open("scripts/proporcao-tabela.json"))
def cabeca(a, queixo, cx, w, k, dy=0):
    """a: quadro RGBA; queixo: linha absoluta; k: fator da cabeça. Mapa inverso contínuo."""
    h, W = a.shape[:2]; y, x = np.mgrid[0:h, 0:W].astype(float); m = a[max(0, queixo - 16):queixo - 3, max(0, int(cx - w - 5)):int(cx + w + 6), 3] > 0
    if m.sum() > 30: cx = .5 * cx + .5 * (max(0, int(cx - w - 5)) + np.nonzero(m)[1].mean())
    d = np.abs(x - cx); W2 = w + 12; sx = np.where(d <= k * w, d / k, np.where(d < W2, w + (d - k * w) * (W2 - w) / (W2 - k * w), d)); f = np.clip((queixo + 7 - y) / 7, 0, 1); f = f * f * (3 - 2 * f); X = cx + np.sign(x - cx) * (d + (sx - d) * f)
    g = np.clip((W2 - d) / (W2 - k * w), 0, 1); ky = 1 / k; Y = np.where(y < queixo, queixo - (queixo - y) * (1 + (ky - 1) * g), y)
    p = a.astype(float); p[..., :3] *= p[..., 3:] / 255; o = np.stack([nd.map_coordinates(p[..., c], [Y, X], order=1, cval=0) for c in range(4)], -1); al = o[..., 3]; o[..., :3] = np.where(al[..., None] > 1, o[..., :3] * 255 / np.maximum(al[..., None], 1), 0); o[..., 3] = np.where(al > 127, 255, 0); o[o[..., 3] == 0] = 0; return np.clip(o, 0, 255).astype(np.uint8)
def topo(a): return int(np.nonzero(a[..., 3].any(1))[0][0])
def folha(im, chave, q=128):
    ch, w, cx, k = TAB[chave][:4]; A = np.array(im.convert("RGBA")); par = A[q:2 * q, :q]; qx = topo(par[:, max(0, int(cx - w - 2)):int(cx + w + 3)]) + ch; pe = q - np.nonzero(par[..., 3].any(1))[0][-1]
    for r in range(A.shape[0] // q):
        for c in range(A.shape[1] // q):
            f = A[r * q:(r + 1) * q, c * q:(c + 1) * q]
            if f[..., 3].any(): A[r * q:(r + 1) * q, c * q:(c + 1) * q] = cabeca(f, qx, cx, w, k)
    return Image.fromarray(A)
def aplica(f, chave):
    M = json.load(open(MARCA)) if os.path.exists(MARCA) else {}; s = hashlib.md5(open(f, "rb").read()).hexdigest()
    if M.get(f) == s: return "já feito"
    folha(Image.open(f), chave).quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(f, optimize=True); M[f] = hashlib.md5(open(f, "rb").read()).hexdigest(); json.dump(M, open(MARCA, "w"), indent=1); return "ok"
if __name__ == "__main__":
    for r in sys.argv[1:]:
        for k in TAB:
            a, n = k.split("/"); f = f"assets/pixel-art/{a}/gente-{n}.png"
            if a == r and os.path.exists(f): print(k, aplica(f, k))
