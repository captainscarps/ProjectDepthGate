"""p216.428 — monta nas folhas dos heróis as direções refeitas na auditoria (fontes de gerar_direcoes_auditoria.py em scripts/art-src/direcoes-audit).
1) linhas novas (parado + 8 quadros) no lugar das que usavam o desenho de lado, perdiam a arma ou trocavam de roupa no meio do passo;
2) berserker-nh: corrida de frente, de costas e na diagonal de costas = corpo de berserker-pack (mesma armadura do resto da folha) com a cabeça descoberta;
3) cores que piscavam: escudo do Guerreiro visto por trás (vermelho → couro), calça do Druida na corrida (verde-limão → verde da roupa),
   coroa de folhas que só aparecia em 3 quadros do urso;
4) linha 8 nova em todas as folhas: respiração parada (2 quadros por direção: frente, costas, diagonais).
Sempre parte de scripts/art-src/direcoes-audit/orig (cópia de antes), então pode rodar de novo."""
import glob, os, shutil, sys
import numpy as np
from PIL import Image
C, A = "assets/pixel-art/characters/", "scripts/art-src/direcoes-audit/"; O = A + "orig/"; os.makedirs(O, exist_ok=True)
def le(n):
    if not os.path.exists(O + n): shutil.copy(C + n, O + n)
    return np.array(Image.open(O + n).convert("RGBA"))
cel = lambda a, r, c: a[r * 128:r * 128 + 128, c * 128:c * 128 + 128]
def pe(q): m = q[..., 3] > 60; ys, xs = np.nonzero(m); return ys.max(), float(np.median(np.nonzero(m[max(0, ys.min()):ys.min() + 30])[1])), ys.max() - ys.min()
def move(q, dx, dy):
    o = np.zeros_like(q); o[max(0, dy):128 + min(0, dy), max(0, dx):128 + min(0, dx)] = q[max(0, -dy):128 + min(0, -dy), max(0, -dx):128 + min(0, -dx)]; return o
PEGA = {"shaman-pack": {0: 11, 3: 11, 4: 23, 7: 11}, "necromancer-nh": {0: 23, 1: 11, 3: 23, 4: 11, 5: 23, 7: 11}, "necromancer-ossos": {0: 11, 1: 11, 3: 11, 4: 11, 5: 11, 7: 11},
 "archer-nh": {3: 11, 7: 11}, "druid-nh": {3: 11, 5: 11, 7: 11}, "druid-pack": {3: 11, 7: 11}, "druid-corvo": {3: 11, 7: 11}, "berserker-ronin": {0: 11, 2: 11, 4: 11, 6: 11},
 "berserker-oni": {0: 11, 2: 11, 4: 23, 6: 23}, "mage-nh": {4: 11, 6: 11, 7: 11}, "mage-vendaval": {4: 11, 6: 11, 7: 11}, "shaman-penas": {5: 11, 7: 11}, "dan-exo": {4: 37, 5: 51, 6: 23, 7: 37}}
F = {}
def folha(k, fixa=0): F.setdefault(k, (np.array(Image.open(C + k + "-dirs.png").convert("RGBA")) if fixa else le(k + "-dirs.png"))[:1024].copy()); return F[k]
def tira(k, r, s):
    st = np.array(Image.open(f"{A}{k}-{r}-s{s}.png").convert("RGBA")); st[st[..., 3] < 110] = 0; st[..., 3][st[..., 3] > 0] = 255; return [st[:, i * 128:i * 128 + 128].copy() for i in range(st.shape[1] // 128)]
for k, L in PEGA.items():
    a = folha(k); y0 = pe(cel(a, 2, 0))[0]
    for r, s in L.items():
        q = tira(k, r, s); xo = pe(cel(le(k + "-dirs.png"), r % 4, 0))[1]; y1, x1, h1 = pe(q[0]); dx, dy = int(round(xo - x1)), y0 - y1
        q = [move(z, dx, dy) for z in q]
        if k == "dan-exo" and r == 4:                       # o canhão só pula para o ombro na 2ª metade: usa a 1ª e o espelho dela
            cx = int(round(pe(q[0])[1])); esp = lambda z: move(z[:, ::-1], 2 * cx - 127, 0); 
            for z in q: v = z[..., :3].astype(int); m = (z[..., 3] > 60) & (v[..., 0] > 165) & (v[..., 1] < 95); m[:, :cx - 16] = m[:, cx + 17:] = False; m[70:] = m[:30] = False; z[..., :3][m] = (v[m].max(1)[:, None] * np.array([.86, .6, .22])).astype(np.uint8)   # emblema do peito acendia vermelho
            q = q[:5] + [esp(z) for z in q[1:5]]
        for c in range(9): a[r * 128:r * 128 + 128, c * 128:c * 128 + 128] = q[c]
        print(k, r, "desloca", dx, dy, "altura", h1, "antes", pe(cel(le(k + "-dirs.png"), 2, 0))[2])
    for r in range(4): a[(r + 4) * 128:(r + 5) * 128, :128] = cel(a, r, 0)
# ── 2) samurai sem elmo
N, P = folha("berserker-nh"), le("berserker-pack-dirs.png")
def elmo(q): m = q[..., 3] > 40; y = next(y for y in range(128) if m[y].sum() >= 4); return y, int(round(np.nonzero(m[y + 5])[0].mean()))
for r, (hr, y1, base, meia) in {4: (0, 36, 16, 9), 5: (1, 33, 16, 12), 7: (3, 32, 16, 11)}.items():
    z = cel(N, hr, 0); cx = int(round(np.nonzero(z[y1 - 10, :, 3] > 40)[0].mean())); H = z[:y1, cx - 13:cx + 14].copy()
    for c in range(1, 9):
        q = cel(P, r, c).copy(); top, cx = elmo(q); yb = top + base; q[:yb, max(0, cx - meia):cx + meia + 1] = 0; q[:top + 9] = 0
        h, w = H.shape[:2]; y0, x0 = yb + 1 - h, cx - w // 2; s = H[max(0, -y0):]; y0 = max(0, y0); m = s[..., 3] > 40; q[y0:y0 + s.shape[0], x0:x0 + w][m] = s[m]; N[r * 128:r * 128 + 128, c * 128:c * 128 + 128] = q
# ── 3) cores que piscavam
for t in range(5):
    a = folha(f"warrior-pack-t{t}")
    for r in (1, 5):
        b = a[r * 128:r * 128 + 128]; v = b[..., :3].astype(int); m = (b[..., 3] > 60) & (v[..., 0] > 95) & (v[..., 0] > v[..., 1] * 1.9) & (v[..., 0] > v[..., 2] * 1.7); l = v.max(2); l = l[m][:, None] / 255
        b[..., :3][m] = np.clip(l * np.array([118, 84, 58]) + 14, 0, 255).astype(np.uint8)
a = folha("druid-pack")
for r in (4, 6):
    b = a[r * 128:r * 128 + 128]; v = b[..., :3].astype(int); m = (b[..., 3] > 60) & (v[..., 1] > 118) & (v[..., 1] > v[..., 0] + 14) & (v[..., 2] < 105); m[:52] = False; b[..., :3][m] = (v[m] * np.array([.52, .6, .62])).astype(np.uint8)
a = folha("druid-urso")
for r in (5, 7):
    b = a[r * 128:r * 128 + 128]; v = b[..., :3].astype(int); m = (b[..., 3] > 60) & ((v[..., 1] > v[..., 0] + 2) | (v.min(2) > 88)); m[34:] = False; l = v.mean(2)[m][:, None]; b[..., :3][m] = np.clip(np.minimum(l, 120) * np.array([.95, .56, .3]) + 8, 0, 255).astype(np.uint8)
# ── 4) respiração parada: a parte de cima desce 1 px (some a linha da cintura) e volta
def respira(q):
    m = q[..., 3] > 60; ys = np.nonzero(m)[0]; t, b = ys.min(), ys.max(); w = int(t + (b - t) * .56); o = q.copy(); o[1:w + 1] = q[:w]; o[0] = 0; return o
for p in sorted(glob.glob(C + "*-dirs.png")): folha(os.path.basename(p)[:-9], 1)
for k, a in F.items():
    L = np.zeros((128, a.shape[1], 4), np.uint8)
    for r in range(4): L[:, r * 256:r * 256 + 128] = cel(a, r, 0); L[:, r * 256 + 128:r * 256 + 256] = respira(cel(a, r, 0))
    im = np.concatenate([a, L]); im[im[..., 3] == 0] = 0; Image.fromarray(im).save(C + k + "-dirs.png", optimize=True)
    if os.path.exists(C + k + "-dirs-glow.png"):             # brilho: mesmas cores que brilhavam antes
        g0, a0 = le(k + "-dirs-glow.png"), le(k + "-dirs.png"); cor = lambda z: (z[..., 0].astype(int) << 16) | (z[..., 1].astype(int) << 8) | z[..., 2]
        on = np.unique(cor(g0)[g0[..., 3] > 60]); off = np.unique(cor(a0)[(a0[..., 3] > 60) & (np.pad(g0, ((0, max(0, a0.shape[0] - g0.shape[0])), (0, 0), (0, 0)))[:a0.shape[0], :, 3] < 60) & (np.arange(a0.shape[0])[:, None] < g0.shape[0])]); rgb = lambda u: np.stack([u >> 16, u >> 8 & 255, u & 255], 1).astype(np.int32)
        im2 = im; u, inv = np.unique(cor(im2), return_inverse=True); R, X, Y = rgb(u), rgb(on), rgb(off); d = lambda Q: np.array([((Q - c) ** 2).sum(1).min() for c in R]); br = d(X) < d(Y); br &= d(X) < 300
        g = im2.copy(); g[~(br[inv.reshape(im2.shape[:2])] & (im2[..., 3] > 60))] = 0; Image.fromarray(g).save(C + k + "-dirs-glow.png", optimize=True); print("brilho", k, int((g0[..., 3] > 60).sum()), int((g[..., 3] > 60).sum()))
# ── corridas de perfil: exoesqueleto do Dan (não corria) e Maga do Vendaval (perdia o orbe)
def corpo(k, s, cols, dest):
    a = le(k + "-body.png").copy(); W = a.shape[1] // 128; pegar = lambda i: a[i // W * 128:i // W * 128 + 128, i % W * 128:i % W * 128 + 128]
    q = tira(k, 8, s); y0, x0, _ = pe(pegar(0)); y1, x1, _ = pe(q[0]); dx, dy = int(round(x0 - x1)), y0 - y1
    for c, d in zip(cols, dest): pegar(d)[:] = move(q[c], dx, dy)
    Image.fromarray(a).save(C + k + "-body.png", optimize=True); print(k, "perfil", dx, dy); return a, W
corpo("dan-exo", 23, range(1, 9), range(47, 55)); v, W = corpo("mage-vendaval", 11, (1, 2, 4, 5, 6, 8), range(12, 18))
g = le("mage-vendaval-glow.png").copy(); a0 = le("mage-vendaval-body.png"); m0 = (g[..., 3] > 60); S = set(map(tuple, a0[m0][:, :3])); X = np.array(sorted(S), np.int32); Y = np.unique(a0[(a0[..., 3] > 60) & ~m0][:, :3], axis=0).astype(np.int32)
for i in range(12, 18):
    y, x = i // W * 128, i % W * 128; z = v[y:y + 128, x:x + 128]; o = np.zeros_like(z)
    for yy, xx in zip(*np.nonzero(z[..., 3] > 60)):
        c = z[yy, xx, :3].astype(np.int32); dx = ((X - c) ** 2).sum(1).min()
        if dx < 300 and dx < ((Y - c) ** 2).sum(1).min(): o[yy, xx] = z[yy, xx]
    g[y:y + 128, x:x + 128] = o
Image.fromarray(g).save(C + "mage-vendaval-glow.png", optimize=True)
