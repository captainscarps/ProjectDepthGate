"""Síntese de textura por retalhos (image quilting, Efros & Freeman 2001) a partir do chão das próprias cenas:
o calçamento e a grama das áreas montadas saem com a mesma pedra, o mesmo tamanho e a mesma luz das cenas.
fontes(): janelas de chão limpo achadas por cor nas cenas; quilt(): retalhos com sobreposição e corte de menor erro."""
import os, random, numpy as np, cv2
from PIL import Image
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art-src", "engrenagem")


def _cls(a):
    hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV).astype(np.int32); h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    r, g, b = [a[..., i].astype(np.int32) for i in range(3)]
    cob = (((s < 115) & (v > 45) & ((h < 25) | (h > 150))) | ((v < 80) & (s < 130))) & ~((g > r + 6) & (g > b))
    gra = (g > r + 6) & (g > b + 4) & (v > 40)
    return cob, gra


ZONAS = {"cob": {"cidade.png": [(770, 190, 1010, 420), (430, 380, 760, 480), (580, 600, 900, 710)],
                 "fabrica-fora.png": [(760, 500, 990, 590), (760, 655, 1000, 730)]},
         "gra": {"cidade.png": [(0, 560, 120, 720), (640, 300, 760, 420), (1180, 860, 1536, 1024), (0, 880, 260, 1024)]}}


def fontes(kind, P=56, frac=.93, files=("cidade.png", "fabrica-fora.png")):
    out = []
    for f in files:
        Z = ZONAS.get(kind, {}).get(f)
        if not Z: continue
        a = np.asarray(Image.open(os.path.join(A, f)).convert("RGB"))
        m = _cls(a)[0 if kind != "gra" else 1].astype(np.uint8)
        ii = cv2.integral(m); H, W = m.shape
        for y in range(0, H - P, 6):
            for x in range(0, W - P, 6):
                if not any(a0 <= x and x + P <= a1 and b0 <= y and y + P <= b1 for a0, b0, a1, b1 in Z): continue
                if (ii[y + P, x + P] - ii[y, x + P] - ii[y + P, x] + ii[y, x]) / (P * P) > frac:
                    w = a[y:y + P, x:x + P].astype(np.float32); lum = w.mean(-1)
                    rows, cols = np.convolve(lum.mean(1), np.ones(6) / 6, "valid"), np.convolve(lum.mean(0), np.ones(6) / 6, "valid")
                    med = np.median(lum)
                    if kind != "gra" and (rows.min() < .72 * med or cols.min() < .72 * med or rows.max() > 1.3 * med): continue   # degrau, sombra ou poste
                    out.append(w)
    return out


def _mincut(err):
    """err: h×w (overlap vertical, corte de cima a baixo) → máscara (1 = usa o retalho novo)"""
    h, w = err.shape; E = err.copy()
    for i in range(1, h):
        p = np.pad(E[i - 1], 1, constant_values=1e9)
        E[i] += np.minimum(np.minimum(p[:-2], p[1:-1]), p[2:])
    m = np.zeros((h, w), np.float32); j = int(np.argmin(E[-1]))
    for i in range(h - 1, -1, -1):
        m[i, j:] = 1
        if i:
            lo, hi = max(0, j - 1), min(w, j + 2); j = lo + int(np.argmin(E[i - 1, lo:hi]))
    return m


def quilt(srcs, W, H, P=56, O=14, seed=1, cand=160):
    rnd = random.Random(seed); S = P - O
    ny, nx = (H - O) // S + 1, (W - O) // S + 1
    out = np.zeros((ny * S + O, nx * S + O, 3), np.float32)
    for iy in range(ny):
        for ix in range(nx):
            y, x = iy * S, ix * S
            if ix == 0 and iy == 0: out[y:y + P, x:x + P] = rnd.choice(srcs); continue
            best = []
            for c in rnd.sample(range(len(srcs)), min(cand, len(srcs))):
                p = srcs[c]; e = 0.
                if ix: e += ((p[:, :O] - out[y:y + P, x:x + O]) ** 2).sum()
                if iy: e += ((p[:O, :] - out[y:y + O, x:x + P]) ** 2).sum()
                best.append((e, c))
            best.sort(); p = srcs[rnd.choice(best[:3])[1]]
            m = np.ones((P, P), np.float32)
            if ix: m[:, :O] = np.minimum(m[:, :O], _mincut(((p[:, :O] - out[y:y + P, x:x + O]) ** 2).sum(-1)))
            if iy: m[:O, :] = np.minimum(m[:O, :], _mincut(((p[:O, :] - out[y:y + O, x:x + P]) ** 2).sum(-1).T).T)
            out[y:y + P, x:x + P] = out[y:y + P, x:x + P] * (1 - m[..., None]) + p * m[..., None]
    return out[:H, :W].clip(0, 255).astype(np.uint8)


if __name__ == "__main__":
    import sys
    c = fontes("cob"); g = fontes("gra", frac=.75); print(len(c), len(g))
    Image.fromarray(quilt(c, 600, 360, seed=2)).save("/tmp/sp/t/qc.png")
    if g: Image.fromarray(quilt(g, 600, 360, seed=3)).save("/tmp/sp/t/qg.png")
