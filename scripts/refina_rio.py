"""
p216.420 — acabamento do Rio da Floresta (prólogo e volta de barco). Re-executável; roda depois de build_river_prologue.py.
  1. tira do chão pintado (rpb-*.png) os riscos de espuma que tinham caído em cima da margem e das moitas;
  2. rp-pier2.png: píer novo, na escala do cenário (1 px = 1 px), que nasce na trilha de terra e entra na água;
  3. rp-rochas.png/json: pedras soltas da corredeira, cada uma com a espuma em volta (4 quadros), sem corte reto;
  4. rp-ponte.png: a ponte em ruínas sem o recorte quadrado (a base some na terra e no musgo);
  5. rp-meta.json: posições novas (pedras DENTRO da água, ponte avançando sobre o rio, píer no fim da trilha).
"""
import base64, json, math, os, random
import numpy as np
from PIL import Image
from scipy import ndimage as nd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "assets/pixel-art/river-prologue/"); X = os.path.join(ROOT, "assets/pixel-art/props-extra/")
M = json.load(open(D + "rp-meta.json")); C, GW, GH = M["cell"], M["gw"], M["gh"]
G = np.frombuffer(base64.b64decode(M["grid"]), np.uint8).reshape(GH, GW)
rnd = random.Random(420)

# 1. espuma fora da água
agua = nd.binary_dilation(G == 2, iterations=1); agua = np.kron(agua, np.ones((C, C), bool)); n = 0
for c in M["chunks"]:
    k, x, y = c[:3]; f = D + k + ".png"; im = Image.open(f); a = np.array(im.convert("RGB")); h, w = a.shape[:2]
    ag = np.zeros((h, w), bool); s = agua[y:y + h, x:x + w]; ag[:s.shape[0], :s.shape[1]] = s
    b = a.astype(int); branco = (b.min(2) > 188) & (b[..., 1] >= b[..., 0] - 2) & (b[..., 2] >= b[..., 0] - 8)
    lb, m = nd.label(branco & ~ag, np.ones((3, 3)))
    if not m: continue
    larg = [(sl[1].stop - sl[1].start) >= 6 and (sl[0].stop - sl[0].start) <= 12 for sl in nd.find_objects(lb)]
    alvo = np.isin(lb, [i + 1 for i, v in enumerate(larg) if v])
    if not alvo.any(): continue
    alvo = alvo | (nd.binary_dilation(alvo, iterations=1) & (b.min(2) > 130) & ~ag); n += int(alvo.sum())
    # cada pixel recebe o pixel limpo mais perto na vertical (o traço tem 1–2 px de altura)
    ys, xs = np.nonzero(alvo)
    for yy, xx in zip(ys, xs):
        for d in range(1, 9):
            q = [t for t in (yy - d, yy + d) if 0 <= t < h and not alvo[t, xx]]
            if q: a[yy, xx] = a[rnd.choice(q), xx]; break
    Image.fromarray(a).save(f, optimize=True)
print("espuma na margem apagada:", n, "px")

# 2. píer
P = [(30, 25, 21), (50, 40, 32), (68, 55, 43), (86, 70, 54), (103, 85, 66), (122, 102, 80), (142, 121, 96)]   # madeira velha e úmida, no tom da mata
W, H = 56, 112; pier = np.zeros((H, W, 4), np.uint8)
def px(x, y, c, a=255):
    if 0 <= x < W and 0 <= y < H: pier[y, x] = (*c, a)
def bl(x0, y0, x1, y1, c, a=255):
    for y in range(y0, y1):
        for x in range(x0, x1): px(x, y, c, a)
L, R_, T0, B0 = 12, 44, 10, 92         # tábuas: x 12..44, y 10..92
bl(L + 1, 34, R_ + 5, B0 + 9, (9, 24, 38), 110)                          # sombra na água (a parte sobre a terra não faz)
for y in range(B0, B0 + 6): bl(L + 1, y, R_ - 1, y + 1, P[1] if y < B0 + 2 else P[0])   # testeira
y = T0; i = 0
while y < B0:
    h = rnd.choice([4, 5, 5, 6]); h = min(h, B0 - y); e = rnd.choice([0, 0, 1, 1, 2]); d = rnd.choice([0, 0, 1, 1, 2]); t = rnd.choice([2, 3, 3, 3, 4])
    for yy in range(y, y + h):
        r = yy - y; base = t + 1 if r == 0 else t - 2 if r == h - 1 else t
        for x in range(L + e - 1, R_ - d + 1):
            v = base + (1 if r and r < h - 1 and rnd.random() < .05 else 0); px(x, yy, P[max(0, min(6, v))])
    for _ in range(3):                                                    # veios da madeira
        a0 = rnd.randrange(L + 2, R_ - 10); q = y + 1 + rnd.randrange(max(1, h - 2))
        for x in range(a0, a0 + rnd.randrange(4, 10)): px(x, q, P[t - 1])
    for x in (L + 3, R_ - 4): px(x, y + 1, P[0]); px(x, y + 2, P[1])       # pregos
    if rnd.random() < .22: bl(rnd.randrange(L + 6, R_ - 8), y + h - 1, rnd.randrange(L + 12, R_ - 2), y + h, P[0])
    y += h; i += 1
for yy in range(T0, B0):                                                  # borda na sombra à direita, luz à esquerda
    for x in range(R_ - 2, R_ + 1):
        if pier[yy, x, 3] == 255: pier[yy, x, :3] = (pier[yy, x, :3] * .78).astype(np.uint8)
MUS = [(58, 78, 38), (78, 102, 48), (101, 128, 62)]
for _ in range(9):                                                        # musgo nas beiradas
    x0 = rnd.choice([L, L + 1, R_ - 5, R_ - 4]); y0 = rnd.randrange(30, B0 - 4)
    for _ in range(12):
        xx, yy = x0 + rnd.randrange(5), y0 + rnd.randrange(3)
        if pier[yy, xx, 3] == 255: px(xx, yy, rnd.choice(MUS))
def poste(x, y, alto=9, fundo=9):
    bl(x, y - alto, x + 5, y + fundo, P[2]); bl(x, y - alto, x + 1, y + fundo, P[4]); bl(x + 4, y - alto, x + 5, y + fundo, P[0]); bl(x, y - alto - 1, x + 5, y - alto + 1, P[5]); bl(x + 1, y - alto - 2, x + 4, y - alto - 1, P[6])
    for yy in range(y + 3, y + fundo):                                    # parte molhada
        for xx in range(x, x + 5): pier[yy, xx, :3] = (pier[yy, xx, :3] * np.array([.6, .68, .7])).astype(np.uint8)
    for xx in range(x, x + 5): px(xx, y - 1, P[1] if xx % 2 else P[5])    # corda amarrada
    for xx in range(x - 2, x + 7): px(xx, y + fundo, (178, 222, 210), 200 if 0 <= xx - x < 5 else 120)
for yy in (40, 66, 92):
    poste(L - 5, yy); poste(R_, yy)
# corda enrolada
for a in range(0, 360, 6):
    for r in (3.2, 5.2): px(int(25 + r * math.cos(math.radians(a)) * 1.2), int(78 + r * math.sin(math.radians(a)) * .8), (190, 160, 108) if a % 24 else (138, 106, 66))
# chegada: terra pisada e pedrinhas por cima das primeiras tábuas (a madeira nasce do chão)
TER = [(106, 94, 86), (112, 100, 91), (98, 86, 78)]
for x in range(L - 3, R_ + 4):
    lim = T0 + 3 + int(2.2 * math.sin(x * .55) + 1.8 * math.sin(x * .23 + 1)) + rnd.randrange(2)
    for yy in range(T0 - 1, lim): px(x, yy, rnd.choice(TER)) if pier[yy, x, 3] else None
    if L - 1 <= x <= R_: px(x, lim, P[0])
for x0, y0, r in ((L - 4, T0 + 6, 4), (R_ + 2, T0 + 5, 4), (L - 2, T0 + 1, 3), (R_ - 1, T0, 2)):
    for yy in range(-r, r + 1):
        for xx in range(-r - 1, r + 2):
            q = (xx / (r + 1)) ** 2 + (yy / r) ** 2
            if q <= 1.05: px(x0 + xx, y0 + yy, (38, 40, 38) if q > .74 else (138, 142, 134) if yy < -r * .2 else (98, 103, 98))
for x0 in (L - 7, L - 3, R_ + 2, R_ + 5, L - 5, R_ + 4):                   # capim
    y0 = T0 + 9 + rnd.randrange(8)
    for b_ in range(-2, 3):
        for q in range(rnd.randrange(3, 7)): px(x0 + b_ + (b_ * q) // 5, y0 - q, rnd.choice([(72, 112, 58), (92, 132, 72), (60, 94, 50)]))
Image.fromarray(pier).save(D + "rp-pier2.png", optimize=True)

# 3. pedras da corredeira
src = np.array(Image.open(X + "dx-rp-pedras.png").convert("RGBA")); s = src.astype(int); op = s[..., 3] > 100
pedra = op & (s[..., 2] <= s[..., 1] + 3) & (s[..., 0] < 175) & ~((s[..., 2] > s[..., 0] + 14)); pedra = nd.binary_opening(pedra, iterations=2)
lb, m = nd.label(pedra); boas = []
for i, sl in enumerate(nd.find_objects(lb)):
    q = nd.binary_fill_holes(nd.binary_closing(np.pad(lb[sl] == i + 1, 3), iterations=2))[3:-3, 3:-3]; h, w = q.shape
    if q.sum() < 150 or sl[1].start < 2 and sl[0].stop > 60 or sl[0].stop >= src.shape[0] - 1 or sl[1].stop >= src.shape[1] - 1: continue
    o = np.zeros((h, w, 4), np.uint8); o[..., :3] = src[sl][..., :3]; o[..., 3] = q * 255
    ruim = q & ~pedra[sl]                                                 # furos de espuma dentro da pedra: cor da pedra vizinha
    if ruim.any() and (~ruim & q).any():
        ix = nd.distance_transform_edt(~(q & pedra[sl]), return_distances=False, return_indices=True); o[..., :3] = o[..., :3][ix[0], ix[1]]
    boas.append(o)
boas.sort(key=lambda o: -o.shape[1]); print("pedras:", [o.shape[:2] for o in boas])
CW, CH, F = 76, 60, 4; at = np.zeros((CH * F, CW * len(boas), 4), np.uint8); inf = []
ESP = [(230, 246, 240), (190, 226, 218), (142, 196, 190)]
for i, o in enumerate(boas):
    h, w = o.shape[:2]; ox, oy = (CW - w) // 2, 8
    for f in range(F):
        t = np.zeros((CH, CW, 4), np.uint8); r2 = random.Random(i * 31 + 7)
        wl = oy + int(h * .80); cx = CW / 2                               # linha d'água
        for yy in range(CH):                                              # sombra submersa
            for xx in range(CW):
                q = ((xx - cx) / (w * .56)) ** 2 + ((yy - wl - 2) / (h * .30)) ** 2
                if q < 1: t[yy, xx] = (12, 34, 46, int(120 * (1 - q * .6)))
        m_ = o[..., 3] > 0
        for yy in range(h):
            for xx in range(w):
                if not m_[yy, xx]: continue
                Y = oy + yy; c = o[yy, xx, :3].astype(float); dd = (abs(ox + xx - cx) / (w / 2)) ** 2; ln = wl + 3 - dd * h * .22
                if Y > ln + 3: continue
                if Y > ln: c = c * .45 + np.array([40, 84, 92]) * .55
                elif Y > ln - 3: c = c * .72
                t[Y, ox + xx] = (*c.astype(np.uint8), 255)
        corpo = np.zeros((CH, CW), bool); corpo[:, :] = t[..., 3] == 255; base_ = corpo.copy(); base_[:max(0, wl - int(h * .30))] = False
        larg = nd.binary_dilation(base_, iterations=1); viz = np.ones((3, 3), bool)
        for k, (d0, d1, lim) in enumerate(((1, 2, 40), (3, 4, 22), (6, 7, 10))):   # espuma que segue o contorno molhado da pedra
            g1 = nd.binary_dilation(base_, nd.generate_binary_structure(2, 1), iterations=d1); g0 = nd.binary_dilation(base_, nd.generate_binary_structure(2, 1), iterations=d0); an_ = g1 & ~g0 & ~corpo
            for yy, xx in zip(*np.nonzero(an_)):
                if yy < wl - h * (.16 - k * .05): continue
                an = math.degrees(math.atan2((yy - wl) * 2, xx - cx)) % 360; fase = (an + f * 14 + k * 19 + 7 * math.sin(xx * .9)) % 56
                if fase < lim: t[yy, xx] = (*ESP[k], (255, 215, 140)[k])
        at[f * CH:(f + 1) * CH, i * CW:(i + 1) * CW] = t
    inf.append({"w": w, "h": h, "wl": wl})
Image.fromarray(at).save(D + "rp-rochas.png", optimize=True)

# 4. ponte
b = np.array(Image.open(X + "dx-rp-ponte-meia.png").convert("RGBA")); h, w = b.shape[:2]
rx = np.random.default_rng(5); xx, yy = np.meshgrid(np.arange(w), np.arange(h))
onda = 3 * np.sin(yy * .5) + 2 * np.sin(yy * .21 + 2); ond2 = 3 * np.sin(xx * .35) + 2 * np.sin(xx * .13)
dist = np.minimum((xx - 5 - onda) / 9, (h - 5 - ond2 - yy) / 9)           # 0..1 nas duas bordas cortadas
b[..., 3] = np.where(rx.random((h, w)) < np.clip(dist, 0, 1), b[..., 3], 0)
Image.fromarray(b).save(D + "rp-ponte.png", optimize=True)

# 5. posições
def cel(x, y): return G[int(y) // C, int(x) // C] if 0 <= x < M["w"] and 0 <= y < M["h"] else 0
rio = [(p[0], p[1]) for p in M["path"]]
def margem(ponto, lado):
    """anda do meio do rio até a margem daquele lado; devolve o ponto e a direção de volta"""
    i = min(range(1, len(rio) - 1), key=lambda k: math.hypot(rio[k][0] - ponto[0], rio[k][1] - ponto[1])); a, c = rio[i - 1], rio[i + 1]; L_ = math.hypot(c[0] - a[0], c[1] - a[1]); nx, ny = -(c[1] - a[1]) / L_ * lado, (c[0] - a[0]) / L_ * lado
    x, y = rio[i]; d = 0
    while cel(x + nx * d, y + ny * d) == 2 and d < 120: d += 1
    return x + nx * d, y + ny * d, nx, ny
R2 = []
# (perto de, lado do rio, distância da margem, pedra)
for ponto, lado, rec, k in (((1340, 1560), 1, 17, 1), ((1400, 1520), -1, 15, 2), ((1450, 1465), 1, 17, 1), ((1474, 1421), -1, 22, 0), ((1493, 1370), 1, 15, 2), ((1497, 1330), -1, 20, 1), ((1490, 1290), 1, 15, 2), ((1474, 1225), 1, 22, 0), ((1440, 1185), 1, 16, 1), ((1410, 1140), -1, 15, 2)):
    k %= len(boas); x, y, nx, ny = margem(ponto, lado); rec = max(rec, inf[k]["w"] * .5 + 3); R2.append([k, round(x - nx * rec), round(y - ny * rec)])
M["rochas"] = {"cell": [CW, CH], "f": F, "info": inf, "at": R2}
M["deco"] = [d for d in M["deco"] if d[0] not in ("dx-rp-pedras", "dx-rp-ponte-meia")]
M["ponte"] = [[704, 842, 0], [932, 842, 1]]
M["dock"] = [2500, 1392]; M["land"] = [2500, 1334]
M["wobs"] = [[x, y, max(9, round(inf[k]["w"] * .36))] for k, x, y in R2] + [[2500, 1366, 13], [2500, 1392, 13]]
fim = [p for p in M["path"] if p[1] > 1360 and p[0] > 2430]
for p in M["path"]:
    if p in fim: p[0] = min(p[0], 2452)
json.dump(M, open(D + "rp-meta.json", "w"), separators=(",", ":")); print(R2)
