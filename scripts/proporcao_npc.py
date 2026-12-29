"""p216.421 — cabeça dos NPCs na proporção dos heróis. Alline e Sarah tinham cabeça de ~28% da altura (os heróis e o ferreiro, ~20%).
Encolhe a cabeça de cada quadro a partir do queixo, com uma faixa de transição nos cabelos e ombros para não aparecer emenda.
O original fica em scripts/art-src/npc-cabeca/ e o resultado sai sempre dele (re-executável)."""
import os, shutil
import numpy as np
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); N = os.path.join(R, "assets/pixel-art/npc/"); O = os.path.join(R, "scripts/art-src/npc-cabeca/"); os.makedirs(O, exist_ok=True)
# folha: largura, altura do quadro, queixo (fração da altura visível), escala da cabeça, faixa de transição
for n, w, h, qx, e, b in (("alline", 120, 180, .27, .78, 20), ("sarah", 128, 128, .255, .8, 16)):
    if not os.path.exists(O + n + ".png"): shutil.copy(N + n + ".png", O + n + ".png")
    A = np.array(Image.open(O + n + ".png").convert("RGBA")).astype(float); S = np.zeros_like(A); q = 4
    for fy in range(0, A.shape[0] - h + 1, h):
        for fx in range(0, A.shape[1] - w + 1, w):
            f = A[fy:fy + h, fx:fx + w]; m = f[..., 3] > 90
            if m.sum() < 50: continue
            ys = np.nonzero(m.sum(1) > 2)[0]; t, p = ys[0], ys[-1]; c = t + round((p - t) * qx); xs = np.nonzero(m[t + 4:t + 16].any(0))[0]; cx = (xs[0] + xs[-1]) / 2
            yo, xo = np.mgrid[0:h * q, 0:w * q]; yo = (yo + .5) / q; xo = (xo + .5) / q
            k = np.clip((yo - c) / b, 0, 1); k = k * k * (3 - 2 * k); sx = e + (1 - e) * k
            y = np.where(yo < c, c - (c - yo) / e, yo); x = cx + (xo - cx) / sx; ok = (y >= 0) & (x >= 0) & (x < w)
            g = np.zeros((h * q, w * q, 4)); g[ok] = f[y[ok].astype(int), x[ok].astype(int)]
            g[..., :3] *= g[..., 3:] / 255; g = g.reshape(h, q, w, q, 4).mean((1, 3)); a = g[..., 3]; o = np.zeros((h, w, 4)); v = a > 110
            o[v, :3] = g[v, :3] / (a[v, None] / 255); o[v, 3] = 255; keep = np.arange(h) >= c + b; o[keep] = f[keep]; S[fy:fy + h, fx:fx + w] = o
    Image.fromarray(np.clip(S, 0, 255).astype(np.uint8)).save(N + n + ".png", optimize=True)
