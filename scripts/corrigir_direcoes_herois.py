"""p216.407 — conserta folhas de direções dos heróis (revisão de todas as classes e skins). Sem PixelLab, só com arte que já existe.
1) berserker-nh-dirs: andar de frente, de costas e na diagonal de costas começava de perfil e girava no meio do passo. As linhas 0, 1 e 3
   passam a ser o corpo de berserker-pack-dirs (mesma armadura, passos certos) com a cabeça descoberta do próprio berserker-nh.
2) berserker-nh: vão branco entre o braço e o quadril vira transparente.
3) hunter-pack e berserker-pack: riscos claros soltos acima do chapéu/elmo saem.
4) druid-nh, necromancer-nh e necromancer-pack: pontos verdes, anéis cortados e rabiscos magenta em volta do cajado, que só existiam nas folhas
   de direções (sumiam ao virar de lado), saem; a gema e a orbe ficam.
Lê os originais de scripts/art-src/direcoes-orig (copiados na 1ª vez), então pode rodar de novo."""
import os, shutil
import numpy as np
from PIL import Image
from scipy import ndimage as nd
D, O = "assets/pixel-art/characters/", "scripts/art-src/direcoes-orig/"; os.makedirs(O, exist_ok=True)
def le(n):
    if not os.path.exists(O + n): shutil.copy(D + n, O + n)
    return np.array(Image.open(O + n).convert("RGBA"))
grava = lambda n, a: Image.fromarray(a).save(D + n)
cel = lambda a, r, c: a[r * 128:r * 128 + 128, c * 128:c * 128 + 128]
def claro(q, lim=125, sat=42): r = q[..., :3].astype(int); return (r.min(2) > lim) & (r.max(2) - r.min(2) < sat) & (q[..., 3] > 20)
def borda(q): m = q[..., 3] > 40; return m & nd.binary_dilation(~m, np.ones((3, 3)))
def limpa_samurai(q):
    """claros que encostam no transparente (fiapos do elmo, risco comprido, franja) somem; olhos ficam"""
    for _ in range(4):
        w = claro(q) & borda(q)
        if not w.any(): break
        q[w] = 0
    return q
def solta(q, cima=8):
    """componentes separados do corpo e acima dele"""
    L, k = nd.label(q[..., 3] > 20, np.ones((3, 3)))
    if k < 2: return 0
    s = nd.sum(L > 0, L, range(1, k + 1)); b = int(np.argmax(s)) + 1; top = np.nonzero(L == b)[0].min(); n = 0
    for i in range(1, k + 1):
        if i != b and np.nonzero(L == i)[0].max() < top + cima and s[i - 1] < 60: q[L == i] = 0; n += 1
    return n
# ── caçador
def cacador(n):
    a = le(n); t = 0
    for r in range(a.shape[0] // 128):
        for c in range(a.shape[1] // 128):
            q = cel(a, r, c)
            if (q[..., 3] > 40).sum() < 200: continue
            cre = claro(q, 170, 70); cre[40:] = False           # risco creme (#fff0d8) fino encostado na ponta do chapéu
            L, k = nd.label(q[..., 3] > 20, np.ones((3, 3))); t += solta(q, 2)
            larg = ((q[..., 3] > 40) & ~claro(q, 170, 70)).sum(1); y0 = next(y for y in range(128) if larg[y] >= 6 and larg[y:y + 4].min() >= 6)
            m = cre.copy(); m[y0:] = False; t += int(m.any()); q[m] = 0; q[:y0 - 2] = 0
    grava(n, a); print(n, t)
# ── samurai
P = le("berserker-pack-dirs.png")
for r in range(8):
    for c in range(9): limpa_samurai(cel(P, r, c)); solta(cel(P, r, c))
grava("berserker-pack-dirs.png", P)
N = le("berserker-nh-dirs.png")
def tira_branco(q):
    w = claro(q, 150, 40); w[:40] = False; L, k = nd.label(w, np.ones((3, 3)))
    for i in range(1, k + 1):
        if (L == i).sum() >= 4: q[L == i] = 0
for r in range(8):
    for c in range(9): tira_branco(cel(N, r, c))
def cabeca(q, y1, meia):
    """recorta a cabeça (coque até a base do pescoço, linha y1); devolve recorte e centro x do crânio"""
    m = q[..., 3] > 40; xs = np.nonzero(m[y1 - 10])[0]; cx = int(round(xs.mean())); h = q[:y1, cx - meia:cx + meia + 1].copy(); return h
def elmo(q):
    m = q[..., 3] > 40; y = next(y for y in range(128) if m[y].sum() >= 4); xs = np.nonzero(m[y + 5])[0]; return y, int(round(xs.mean()))
#  linha do corpo: (linha/coluna da cabeça nova, y da base do pescoço nela, y da base do elmo a partir do topo, meia largura a apagar)
CAB = {0: (4, 0, 36, 16, 9), 1: (5, 1, 33, 16, 12), 3: (3, 8, 32, 16, 11)}
for r, (hr, hc, y1, base, meia) in CAB.items():
    H = cabeca(cel(N, hr, hc), y1, 13).copy()
    for c in range(9):
        q = cel(P, r, c).copy(); top, cx = elmo(q); yb = top + base
        q[:yb, max(0, cx - meia):cx + meia + 1] = 0; q[:top + 9] = 0
        h, w = H.shape[:2]; y0 = yb + 1 - h; x0 = cx - w // 2; s = H[max(0, -y0):]; y0 = max(0, y0)
        a = s[..., 3] > 40; alvo = q[y0:y0 + s.shape[0], x0:x0 + w]; alvo[a] = s[a]; N[r * 128:r * 128 + 128, c * 128:c * 128 + 128] = q
N[4 * 128:5 * 128, :128] = cel(N, 0, 0); N[5 * 128:6 * 128, :128] = cel(N, 1, 0); N[7 * 128:8 * 128, :128] = cel(N, 3, 0)   # parado das linhas de corrida
grava("berserker-nh-dirs.png", N)
cacador("hunter-pack-dirs.png")

# ── efeitos cortados em volta do cajado
def druida():
    a = le("druid-nh-dirs.png")
    for r in range(8):
        for c in range(9):
            q = cel(a, r, c); v = q.astype(int); m = q[..., 3] > 20; neon = m & (v[..., 1] > 170) & (v[..., 2] < 110) & (v[..., 1] - v[..., 0] > 60)
            L, k = nd.label(neon, np.ones((3, 3)))
            for i in range(1, k + 1):
                z = L == i; volta = nd.binary_dilation(z, np.ones((3, 3))) & ~z
                if z.sum() <= 14 and (m & ~neon)[volta].mean() > .8: continue        # gema dentro do cajado
                q[z] = 0
            solta(q, 40)
    grava("druid-nh-dirs.png", a)
def necro(n, linhas, cor):
    """o anel e os rabiscos têm cor chapada própria, diferente do vinho da orbe"""
    a = le(n)
    for r in linhas:
        for c in range(9):
            q = cel(a, r, c); v = q.astype(int); m = (q[..., 3] > 0) & cor(v[..., 0], v[..., 1], v[..., 2]); m[66:] = False
            q[m] = 0; solta(q, 60)
    grava(n, a)
druida()
necro("necromancer-nh-dirs.png", (0, 1, 3, 4, 5, 7), lambda R, G, B: (R > 118) & (R < 172) & (G > 50) & (G < 84) & (B > 82) & (B < 124))
necro("necromancer-pack-dirs.png", (1, 3, 5, 7), lambda R, G, B: (R > 135) & (G < 78) & (R > G * 2.1))

# ── p216.408: ciclos de costas que não fechavam (quadros novos de gerar_direcoes_faltantes.py)
NV = "scripts/art-src/direcoes-novas/"
def eixo(q):
    m = q[..., 3] > 40; y = np.nonzero(m)[0]; t = y.min(); f = m[t:t + 26]; return int(round(np.median(np.nonzero(f)[1]))), y.max()
def move(q, dx, dy):
    o = np.zeros_like(q); o[max(0, dy):128 + min(0, dy), max(0, dx):128 + min(0, dx)] = q[max(0, -dy):128 + min(0, -dy), max(0, -dx):128 + min(0, -dx)]; return o
def espelha(q, cx):
    o = np.zeros_like(q); xs = np.arange(128); s = 2 * cx - xs; ok = (s >= 0) & (s < 128); o[:, xs[ok]] = q[:, s[ok]]; return o
def fonte(k): return np.array(Image.open(NV + k + ".png").convert("RGBA"))
def poe(a, r, quadros, zero=None):
    if zero is not None: cel(a, r, 0)[:] = zero
    for i, q in enumerate(quadros): cel(a, r, i + 1)[:] = q
def serie(k, ordem, alvo):
    """quadros da fonte na mesma posição da pose parada (a fonte parte dela, então o deslocamento é único)"""
    s = fonte(k); x0, y0 = eixo(s[:, :128]); x1, y1 = eixo(alvo); return [move(s[:, i * 128:i * 128 + 128], x1 - x0, y1 - y0) for i in ordem]
a = le("rogue-esmeralda-dirs.png")
poe(a, 1, serie("rogue-esmeralda-1", range(1, 9), cel(a, 1, 0))); poe(a, 3, serie("rogue-esmeralda-3", range(1, 9), cel(a, 3, 0)))
poe(a, 5, serie("rogue-esmeralda-5", (4, 5, 6, 7, 8, 7, 6, 5), cel(a, 1, 0))); grava("rogue-esmeralda-dirs.png", a)
a = le("warrior-templario-dirs.png"); poe(a, 5, serie("warrior-templario-5", range(1, 9), cel(a, 1, 0)))
def verm(q): v = q.astype(int); return (q[..., 3] > 60) & (v[..., 0] > 150) & (v[..., 1] < 75) & (v[..., 2] < 75)
b = cel(a, 1, 4); L, k = nd.label(verm(b), np.ones((3, 3))); sz = nd.sum(L > 0, L, range(1, k + 1)); g = L == int(np.argmax(sz)) + 1; ys, xs = np.nonzero(g); V = b.astype(int); g = np.zeros_like(g); Q = (slice(ys.min() - 2, ys.max() + 3), slice(xs.min() - 1, xs.max() + 2)); g[Q] = ((V[..., 0] > 120) & (V[..., 0] - V[..., 1] > 70) & (V[..., 0] - V[..., 2] > 70))[Q]; ys, xs = np.nonzero(g); ty_ = 0; bx, by = eixo(b); ty = np.nonzero(b[..., 3] > 40)[0].min()
for r, cs in ((1, (0,)), (5, range(9))):                 # a cruz das costas, igual à da caminhada
    for c in cs:
        q = cel(a, r, c); qx, _ = eixo(q); t = np.nonzero(q[..., 3] > 40)[0].min(); Y, X = ys - ty + t, xs - bx + qx; v = q[Y, X].astype(int); ok = (v[:, 3] > 60) & (v[:, :3].min(1) > 120); q[Y[ok], X[ok]] = b[ys[ok], xs[ok]]
grava("warrior-templario-dirs.png", a)
# xamã: anda de costas com a lança; parada = perna de apoio espelhada
a = le("shaman-pack-dirs.png"); ref = cel(a, 5, 6).copy(); s = fonte("shaman-pack-1"); dy = 118 - max(eixo(s[:, i * 128:i * 128 + 128])[1] for i in range(1, 9)); f = [move(s[:, i * 128:i * 128 + 128], 0, dy) for i in range(9)]
q = f[1].copy(); cx = int(round(np.nonzero(q[52 + dy:58 + dy, 44:84, 3] > 40)[1].mean())) + 44; yc = 76 + dy
leg = q[yc:, :cx + 1].copy(); xs = np.nonzero((leg[14:, :, 3] > 40).any(0))[0]; l0, l1 = xs.min(), xs.max() + 1           # perna de apoio (esquerda)
m = q[yc:, :, 3] > 40; q[yc:, l1:cx + 13] = 0                                                                           # sai a perna erguida, fica a lança
per = leg[:, max(0, l0 - 2):l1][:, ::-1]; x0 = 2 * cx - l1 + 2; alvo = q[yc:, x0:x0 + per.shape[1]]; k = per[..., 3] > 40; alvo[k] = per[k]
poe(a, 1, f[1:9], q); cel(a, 5, 0)[:] = q; grava("shaman-pack-dirs.png", a)
# javali: quadros de costas certos e o espelho deles (a outra pata)
a = le("druid-javali-dirs.png"); b = [cel(a, 1, i).copy() for i in range(3)]; cx = int(round(np.mean(np.nonzero((b[0][..., 3] > 40).any(0))[0][[0, -1]])))
e1, e2 = espelha(b[1], cx), espelha(b[2], cx); poe(a, 1, [b[0], b[1], b[2], b[1], b[0], e1, e2, e1]); grava("druid-javali-dirs.png", a)
# necromante de ossos: tracinhos brancos soltos em volta do capuz
a = le("necromancer-ossos-dirs.png")
for r in range(8):
    for c in range(9):
        q = cel(a, r, c); L, k = nd.label(q[..., 3] > 20, np.ones((3, 3))); w = claro(q, 140, 70); sz = nd.sum(L > 0, L, range(1, k + 1)); g = int(np.argmax(sz)) + 1
        for i in range(1, k + 1):
            if i != g and sz[i - 1] < 40 and w[L == i].mean() > .4: q[L == i] = 0
        w = claro(q, 185, 60); w[40:] = False; L, k = nd.label(w, np.ones((3, 3)))
        for i in range(1, k + 1):
            z = L == i
            if z.sum() < 14 and (nd.binary_dilation(z, np.ones((3, 3))) & (q[..., 3] <= 20)).any(): q[z] = 0             # encosta no vazio: resto do tracinho
grava("necromancer-ossos-dirs.png", a)
a = le("mage-pack-dirs.png"); q = cel(a, 1, 5); w = claro(q, 95, 40); w[:90] = False; q[w] = 0; grava("mage-pack-dirs.png", a)
# guerreiros: diagonal de costas (borrão nas costas / escudo que virava capa)
for n in ("warrior-nh", "warrior-dh"):
    a = le(n + "-dirs.png"); z = cel(a, 1, 8).copy(); poe(a, 3, serie(n + "-3", range(1, 9), z), z); cel(a, 7, 0)[:] = z; grava(n + "-dirs.png", a)
# exoesqueleto do Dan: diagonal de frente só com os quadros nítidos, ida e volta
a = le("dan-exo-dirs.png")
for r in (2, 6): f = [cel(a, r, i).copy() for i in range(9)]; poe(a, r, [f[i] for i in (4, 5, 6, 7, 8, 7, 6, 5)])
grava("dan-exo-dirs.png", a)
