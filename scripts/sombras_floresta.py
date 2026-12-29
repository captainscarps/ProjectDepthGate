"""p216.421 — Floresta de Eldervale: as sombras seguem o formato das árvores.
O chão assado (forest-open/frb-*.png) trazia uma elipse escura embaixo de cada árvore. Este script:
  1. acha as elipses (escurecimento fixo ×0,605/0,622/0,627), devolve a cor do chão e descobre a árvore dona de cada uma;
  2. deita no chão a silhueta de cada árvore (luz de cima, à esquerda — a mesma do lago e da cabana);
  3. fecha o corte reto da trilha na Clareira e tira os quadradinhos de terra soltos na grama.
Lê o original guardado em scripts/art-src/floresta-chao/ (re-executável). Colunas 0–5 do mapa; o lago já tinha sombras no formato."""
import json, os, shutil
import numpy as np
from PIL import Image
from scipy import ndimage as nd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(R, "assets/pixel-art/forest-open/"); O = os.path.join(R, "scripts/art-src/floresta-chao/"); os.makedirs(O, exist_ok=True)
NC, NR, C = 6, 5, 512; W = np.zeros((NR * C, NC * C, 3)); tam = {}
for c in range(NC):
    for r in range(NR):
        n = f"frb-{c}-{r}.png"
        if not os.path.exists(D + n): continue
        if not os.path.exists(O + n): shutil.copy(D + n, O + n)
        a = np.array(Image.open(O + n).convert("RGB")); tam[c, r] = a.shape; W[r * C:r * C + a.shape[0], c * C:c * C + a.shape[1]] = a
H_, W_ = W.shape[:2]; K = np.array([.605, .622, .627]); lum = W.sum(-1) + 1; r_, g_, b_ = W[..., 0], W[..., 1], W[..., 2]; cr, cb = r_ / lum, b_ / lum
grass = (cr > .30) & (cr < .385) & (cb > .17) & (cb < .285) & (g_ > r_ * .98); dirt = (cr > .40) & (cr < .56) & (cb < .28) & (r_ > g_ * 1.15); solo = nd.binary_opening(grass | dirt)
Tg = np.zeros((32, 32))
for a in range(32):
    for c in range(32): v = lum[a::32, c::32][grass[a::32, c::32]]; Tg[a, c] = np.percentile(v, 70)
Q = np.full(lum.shape, 0.); Q[grass] = (lum / np.tile(Tg, (H_ // 32 + 1, W_ // 32 + 1))[:H_, :W_])[grass]; Q[dirt] = lum[dirt] / np.percentile(lum[dirt], 70); Q[~solo] = 0
ref = np.repeat(np.repeat(nd.percentile_filter(Q[::2, ::2], 88, size=(20, 30)), 2, 0), 2, 1)[:H_, :W_]
M = (Q < ref * .77) & solo; M = nd.binary_closing(M) & (grass | dirt)
# só faixas verticais curtas e cuja cor devolvida bate com o chão logo acima ou logo abaixo (copas de árvore ficam de fora)
lim = W / K; ok = np.zeros_like(M)
for x in range(W_):
    d = np.diff(np.r_[0, M[:, x].astype(np.int8), 0]); s, e = np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]
    for a, b in zip(s, e):
        if b - a > 24: continue
        for y, z in ((a - 1, a), (b, b - 1)):
            if 0 <= y < H_ and solo[y, x] and not M[y, x] and abs(W[y, x].sum() - lim[z, x].sum()) < .2 * W[y, x].sum(): ok[a:b, x] = 1; break
ok = nd.binary_closing(ok, np.ones((1, 7))) & M; lb, n = nd.label(ok); t = nd.sum(ok, lb, range(n + 1)); ok = (t >= 30)[lb]
# ── donos: árvores da frente (conhecidas) e árvores pintadas no chão (achadas pela elipse + desenho do tronco)
S = {f"frt-{i}-{v}": np.array(Image.open(D + f"frt-{i}-{v}.png").convert("RGBA")) for i in range(6) for v in (0, 422, 835)}
front = [tuple(t[:3]) for t in json.load(open(D + "frb-meta.json"))["front"] if t[0] < NC * C + 40]
def elipse(w): rx = w * .4; ry = max(5, rx * .23); yy, xx = np.mgrid[-7:8, -30:31]; return (xx / rx) ** 2 + (yy / ry) ** 2 <= 1
E = {w: elipse(w) for w in (60, 56, 43, 38)}; falta = ok.copy(); arv = []
def tira(x, y, w):
    y0, x0 = y - 7, x - 30
    if y0 < 0 or x0 < 0 or y0 + 15 > H_ or x0 + 61 > W_: return
    falta[y0:y0 + 15, x0:x0 + 61] &= ~nd.binary_dilation(E[w])
for x, y, k in front: x, y = int(x), int(y); arv.append((x, y, k)); tira(x, y, S[k].shape[1])
print("elipses", int(ok.sum()), "px; sem dono depois das da frente", int(falta.sum()))
sc = {w: nd.correlate(falta.astype(np.float32), np.where(E[w], 1., 0).astype(np.float32), mode="constant") for w in E}
fora = {w: nd.correlate((solo & ~ok).astype(np.float32), np.where(E[w], 1., 0).astype(np.float32), mode="constant") for w in E}
achadas = 0
for _ in range(1500):
    best = max(((sc[w] - 1.6 * fora[w]).max() , w) for w in E)
    if best[0] < 70: break
    w = best[1]; y, x = np.unravel_index((sc[w] - 1.6 * fora[w]).argmax(), sc[w].shape)
    if y < 8 or x < 31 or y > H_ - 9 or x > W_ - 32: sc[w][y, x] = -99; continue
    # espécie: o tronco pintado no chão contra o pé de cada árvore da mesma largura
    cand = []
    for k, a in S.items():
        if a.shape[1] != w: continue
        h = a.shape[0]; q = min(26, h)
        for dy in range(-4, 5):
            y1 = y + dy; x1 = x - w // 2
            if y1 - q < 0 or x1 < 0 or x1 + w > W_: continue
            p = a[h - q:]; mm = p[..., 3] > 127; cand.append((np.abs(W[y1 - q:y1, x1:x1 + w][mm] - p[..., :3][mm]).mean(), k))
    k = min(cand)[1] if cand else next(k for k in S if S[k].shape[1] == w); arv.append((x, y, k)); achadas += 1; tira(x, y, w)
    y0, y2, x0, x2 = max(0, y - 16), y + 17, max(0, x - 62), x + 63
    for u in E:
        a, b, c, d = max(0, y0 - 8), y2 + 8, max(0, x0 - 31), x2 + 31; sc[u][y0:y2, x0:x2] = nd.correlate(falta[a:b, c:d].astype(np.float32), E[u].astype(np.float32), mode="constant")[y0 - a:y0 - a + (y2 - y0), x0 - c:x0 - c + (x2 - x0)]
print("árvores da frente", len(front), "pintadas no chão", achadas, "sobra", int(falta.sum()))
# ── chão limpo
N = W.copy(); N[ok] = np.clip(W[ok] / K, 0, 255)
# quadradinhos de terra soltos: grama do ladrilho vizinho (período 32)
d2 = (cr > .40) & (cr < .56) & (r_ > g_ * 1.1) & (cb < .28); lb, n = nd.label(nd.binary_dilation(d2)); t = nd.sum(d2, lb, range(n + 1)); peq = (t < 170)[lb] & (lb > 0)
gr = nd.uniform_filter(grass.astype(np.float32), 25) > .72; peq &= gr; peq[780:1080, 2470:2590] = False   # a margem do riacho do acampamento é uma linha fina de terra
for y, x in zip(*np.nonzero(peq)):
    for dx, dy in ((32, 0), (-32, 0), (0, 32), (0, -32), (64, 0), (-64, 0)):
        if 0 <= y + dy < H_ and 0 <= x + dx < W_ and grass[y + dy, x + dx] and not peq[y + dy, x + dx]: N[y, x] = N[y + dy, x + dx]; break
# trilhas com corte reto onde nasceram árvores (Clareira, Bosque e Alamedas): completa com a própria terra, na luz do lugar e com borda irregular
from PIL import ImageDraw
rg = np.random.default_rng(3); QQ = np.where(Q > 0, Q, np.nan); QQ[ok] /= .618; Lz = nd.percentile_filter(np.nan_to_num(QQ)[::4, ::4], 70, size=(9, 9)); Lz = np.clip(np.repeat(np.repeat(nd.gaussian_filter(Lz, 2), 4, 0), 4, 1)[:H_, :W_], .4, 1.1)
for pol in ([(1658, 1596), (1700, 1590), (1734, 1584), (1734, 1614), (1700, 1617), (1658, 1621)], [(474, 1524), (590, 1524), (560, 1536), (532, 1552), (512, 1574), (494, 1588), (474, 1593)],
            [(1338, 1014), (1462, 1012), (1466, 1040), (1452, 1072), (1446, 1108), (1408, 1104), (1384, 1090), (1338, 1080)]):
    im = Image.new("L", (W_, H_), 0); ImageDraw.Draw(im).polygon(pol, fill=255); m = np.array(im) > 0; rd = nd.gaussian_filter(rg.standard_normal((H_ // 4 + 1, W_ // 4 + 1)), 1.6); rd = np.repeat(np.repeat(rd, 4, 0), 4, 1)[:H_, :W_]
    di = nd.distance_transform_edt(m) - nd.distance_transform_edt(~m); m = (di + rd * 11 > 0) & (di > -6) & ~dirt & (grass | ok)
    for y, x in zip(*np.nonzero(m)):
        for k in range(1, 9):
            v = [(y + dy * 32, x + dx * 32) for dx, dy in ((-k, 0), (k, 0), (0, k), (0, -k)) if 0 <= y + dy * 32 < H_ and 0 <= x + dx * 32 < W_ and dirt[y + dy * 32, x + dx * 32] and not ok[y + dy * 32, x + dx * 32]]
            if v: N[y, x] = W[v[0]] * np.clip(Lz[y, x] / Lz[v[0]], .7, 1.25); break
# ── sombras no formato
def cast(a, kx=.42, ky=.24):
    m = a[..., 3] > 127; h, w = m.shape; base = np.nonzero(m.any(1))[0].max(); o = np.zeros((int(h + h * ky) + 3, int(w + h * kx) + 3), bool); yy, xx = np.nonzero(m)
    for up in (0, .5): u = base - yy + up; o[np.round(base + u * ky).astype(int), np.round(xx + u * kx).astype(int)] = True
    return nd.binary_closing(np.pad(o, 3), iterations=2)[3:-3, 3:-3]
TS = {k: cast(a) for k, a in S.items()}; SM = np.zeros((H_, W_), bool)
for x, y, k in arv:
    m = TS[k]; h, w = S[k].shape[:2]; x0, y0 = int(round(x - w / 2)), int(y - h); sx, sy = max(0, -x0), max(0, -y0); ex, ey = min(m.shape[1], W_ - x0), min(m.shape[0], H_ - y0)
    if ex > sx and ey > sy: SM[y0 + sy:y0 + ey, x0 + sx:x0 + ex] |= m[sy:ey, sx:ex]
chao = nd.binary_closing(solo | ok, iterations=2) & ~nd.binary_opening(~(solo | ok), iterations=3); SM &= chao
N[SM] *= .62
for (c, r), s in tam.items(): Image.fromarray(np.clip(N[r * C:r * C + s[0], c * C:c * C + s[1]], 0, 255).round().astype("uint8")).save(D + f"frb-{c}-{r}.png", optimize=True)
Image.fromarray(np.clip(N, 0, 255).astype("uint8")).save("/tmp/qa/novo.png") if os.path.isdir("/tmp/qa") else None
