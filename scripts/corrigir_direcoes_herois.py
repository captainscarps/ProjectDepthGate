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
