# terceira parte de build_dunmere.py: sombras, desgaste, colisão, minimapa e gravação
s = cv2.blur(SOMB, (3, 3)).astype(np.float32) / 255; s = np.round(s * 4) / 4; s[AGV] *= .6; M = (M * (1 - s[..., None] * .36)).astype(np.uint8); k = (CONT > 0) & (s < .9); M[k] = (M[k] * .66).astype(np.uint8)
r = np.random.RandomState(9); verde = (M[..., 1].astype(int) > M[..., 0].astype(int) + 2) & (M[..., 1].astype(int) > M[..., 2].astype(int) + 8); livre = cv2.erode((verde & ~AGP).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0; livre[HC * G:] = False; livre[:, :12] = livre[:, -14:] = False; livre[:12] = False
for _ in range(26000):
    x, y = r.randint(12, PW - 14), r.randint(12, HC * G - 12)
    if not livre[y, x]: continue
    t = r.randint(10)
    if t < 6:                                                                   # tufos de capim da charneca
        cor = ((104, 116, 72), (84, 100, 62), (132, 124, 82))[t % 3]
        for dx, hh_ in ((-3, 3), (-1, 6), (1, 7), (3, 4)): M[y - hh_:y, x + dx] = cor
        M[y, x - 4:x + 5] = (M[y, x - 4:x + 5] * .7).astype(np.uint8)
    elif t < 9:                                                                 # pé de urze
        for dx, hh_ in ((-4, 4), (-2, 7), (0, 8), (2, 6), (4, 4)): M[y - hh_:y, x + dx] = (66, 78, 54); M[y - hh_ - 2:y - hh_ + 2, x + dx] = ((150, 100, 146), (126, 80, 124), (172, 124, 164))[(dx + t) % 3]
        M[y, x - 5:x + 6] = (M[y, x - 5:x + 6] * .66).astype(np.uint8)
    else: M[y - 2:y + 1, x:x + 4] = (118, 118, 116); M[y - 2, x:x + 3] = (152, 152, 148); M[y + 1, x:x + 5] = (M[y + 1, x:x + 5] * .6).astype(np.uint8)
for _ in range(1300):                                                          # conchas, pedrinhas e algas na areia
    x, y = r.randint(64 * G, 85 * G), r.randint(49 * G, 93 * G)
    if AR[y, x] and not AGP[y, x + 3]: c_ = ((206, 196, 178), (118, 112, 108), (76, 88, 62))[r.randint(3)]; M[y:y + 2, x:x + 3] = c_; M[y + 2, x:x + 3] = (M[y + 2, x:x + 3] * .7).astype(np.uint8)
# luz nos interiores (p216.436): canto escuro, poça quente em volta de cada fogo e faixa fria embaixo das janelas, em degraus
for id_, (nm_, x, y, w, h, am) in SALAS.items():
    X, Y, X1, Y1 = x * G, y * G + 96, (x + w) * G, (y + h) * G; yy, xx = np.mgrid[Y:Y1, X:X1].astype(np.float32); bd = np.minimum(np.minimum(xx - X, X1 - xx), np.minimum((yy - Y) * 1.6, (Y1 - yy) * 1.4)); k = .80 + .20 * np.clip(bd / 70, 0, 1); qn = np.zeros_like(k)
    for lx, ly, lr, lc, *_ in LUZ:
        if X - 20 < lx < X1 + 20 and Y - 110 < ly < Y1 + 20: d = np.hypot(xx - lx, (yy - ly - 26) * 1.35) / (lr * 1.05); qn = np.maximum(qn, np.clip(1 - d, 0, 1))
    qn = np.round((qn + (N3[Y:Y1, X:X1] - .5) * .05) * 7) / 7; fr = np.zeros_like(k)
    for jx in JAN.get(id_, ()): u = np.abs(xx - (jx * G + (yy - Y) * .34)) < 13 + (yy - Y) * .05; fr[u & (yy - Y < 150)] = 1; fr[u & (yy - Y >= 150) & (yy - Y < 185)] = .5; fr[(np.abs(xx - (jx * G + (yy - Y) * .34)) < 2)] = 0
    z = M[Y:Y1, X:X1].astype(np.float32) * (np.round(k * 14) / 14)[..., None]; z *= 1 + qn[..., None] * np.array((.34, .2, .04)); z = z * (1 + fr[..., None] * np.array((.12, .17, .24))); M[Y:Y1, X:X1] = np.clip(z, 0, 255).astype(np.uint8)
Q = 8; qw, qh = PW // Q, PH // Q; liv = ~AGP; liv[HC * G:] = False
for x0, y0, x1, y1 in LIVRE: liv[y0:y1, x0:x1] = True
bl = (~liv).reshape(qh, Q, qw, Q).mean((1, 3)) > .5
def marca(bl, L):
    for x, y, w, h in L: x0, y0, x1, y1 = max(0, round(x / Q)), max(0, round(y / Q)), min(qw, max(round(x / Q) + 1, round((x + w) / Q))), min(qh, max(round(y / Q) + 1, round((y + h) / Q))); bl[y0:y1, x0:x1] = True
marca(bl, SOL); ab_ = cv2.morphologyEx((~bl).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0; bl |= ~ab_
co = cv2.dilate(bl.astype(np.uint8), np.ones((2, 2), np.uint8), anchor=(1, 1)) > 0; k, l = cv2.connectedComponents((~co).astype(np.uint8), connectivity=4); SP = (9.6, 88.4); a = l[int(SP[1] * G / Q), int(SP[0] * G / Q)]; bons = {a} | {l[(v_[1] - 8) // Q, v_[0] // Q] for v_ in INT.values()}
for nm, x, y in (("patio", 38, 38), ("adarve O", 20, 43.9), ("adarve L", 50, 43.9), ("falesia", 72, 30), ("praia", 73, 56), ("charneca", 38, 60), ("farol", 77, 13.6), ("jaula", 68, 87)): v_ = l[int(y * G / Q), int(x * G / Q)]; print(nm, "ligado" if v_ in bons else f"SEPARADO ({v_})")
ok = np.isin(l, list(bons)) & ~co; ok = cv2.dilate(ok.astype(np.uint8), np.ones((2, 2), np.uint8), anchor=(0, 0)) > 0; bolso = ~bl & ~ok; bl |= bolso; print("bolsões:", int(bolso.sum()), "· livres:", int((~bl).sum()))
perto = cv2.dilate((~bl).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0; RET = []; use = bl & perto; feito = np.zeros_like(bl)
for y in range(qh):
    x = 0
    while x < qw:
        if use[y, x] and not feito[y, x]:
            x1 = x
            while x1 < qw and use[y, x1] and not feito[y, x1] and x1 - x < 120: x1 += 1
            y1 = y + 1
            while y1 < qh and use[y1, x:x1].all() and not feito[y1, x:x1].any(): y1 += 1
            feito[y:y1, x:x1] = True; RET.append([x * Q, y * Q, (x1 - x) * Q, (y1 - y) * Q]); x = x1
        else: x += 1
print("retângulos:", len(RET), "· objetos:", len(O))
VIAS = [[17, 17, 5, 46], [93, 8, 10, 55], [1, 72, 17, 2]]                                        # chão do mapa de base (células de 32 px: x, y, l, a) fora dos retângulos das áreas: sem isto, parede invisível nas muralhas oeste e leste
def base32():                                                                  # conferência: todo lugar livre do cenário precisa ter chão no mapa de base
    F = np.zeros((HC * G // 32, PW // 32), bool)
    for v_ in SET.values(): x, y, w, h = [int(q * G / 32 + .5) for q in v_[1:5]]; F[y:y + h, x:x + w] = True
    for x, y, w, h in VIAS: F[y:y + h, x:x + w] = True
    f = ~bl[:HC * G // Q, :]; n = np.repeat(np.repeat(~F, 32 // Q, 0), 32 // Q, 1); q = f[:n.shape[0], :n.shape[1]] & n[:f.shape[0]]; yy, xx = np.nonzero(q); k, l, st, ce = cv2.connectedComponentsWithStats(q.astype(np.uint8), connectivity=8); print("parede do mapa de base em lugar livre (blocos, x, y, l, a):", [(int(a[4]), *[round(float(v) * Q / G, 1) for v in a[:4]]) for a in st[1:]])
base32()
def invisiveis():                                                              # conferência: bloqueio ao lado do caminho sem nada desenhado em cima (parede invisível)
    V_ = np.zeros((PH, PW), bool)
    for n, X, Y, fl, f, dp, e, g in O:
        im = im_(n); im = im.resize((max(1, round(im.width * e)), max(1, round(im.height * e))), Image.BOX) if e != 1 else im; m = np.array(im)[..., 3] > 0; m = m[:, ::-1] if fl else m; x, y = X - im.width // 2, Y - im.height; xa, ya, xb, yb = max(0, x), max(0, y), min(PW, x + im.width), min(PH, y + im.height)
        if xb > xa and yb > ya: V_[ya:yb, xa:xb] |= m[ya - y:yb - y, xa - x:xb - x]
    for v_ in (4, 6, 7): q = np.repeat(np.repeat(PISO == v_, G, 0), G, 1); V_ |= q[:PH, :PW]
    for x0, y0, x1, y1 in ESCS: V_[y0:y1, x0:x1] = True
    V_ = V_ | AGP; c_ = cv2.dilate(V_.astype(np.uint8), np.ones((17, 17), np.uint8)).reshape(qh, Q, qw, Q).max((1, 3)) > 0; r_ = bl & perto & ~c_; r_[HC * G // Q:] = False; r_[:, :2] = False
    k, l, st, ce = cv2.connectedComponentsWithStats(r_.astype(np.uint8), connectivity=8); L = sorted([(int(st[i, 4]), round(ce[i][0] * Q / G, 1), round(ce[i][1] * Q / G, 1)) for i in range(1, k)], reverse=True); print("paredes invisíveis (blocos de 8 px, x, y):", [q for q in L if q[0] >= 3][:14])
invisiveis()
def compoe(fora=()):
    comp = Image.fromarray(M).convert("RGBA")
    for n, X, Y, fl, f, dp, e, g in sorted(O, key=lambda q: q[5]):
        if g in fora: continue
        im = im_(n); im = im.resize((round(im.width * e), round(im.height * e)), Image.BOX) if e != 1 else im; im = im.transpose(Image.FLIP_LEFT_RIGHT) if fl else im; x, y = X - im.width // 2, Y - im.height; comp.alpha_composite(im, (max(0, x), max(0, y)), (max(0, -x), max(0, -y))) if x < PW and y < PH and x + im.width > 0 and y + im.height > 0 else None
    return comp.convert("RGB")
os.makedirs(PREV, exist_ok=True); cp = compoe(("vila",)); cp.save(f"{PREV}/mapa.png"); C_ = np.array(cp); Image.fromarray(np.where(np.repeat(np.repeat(bl, Q, 0), Q, 1)[..., None], (C_ * .55 + np.array((110, 0, 0))).astype(np.uint8), C_)).save(f"{PREV}/col.png")
AD = "assets/pixel-art/agua"; X, Y, X1, Y1 = 81 * G, 0, W * G, HC * G; m = AGV[Y:Y1, X:X1]; Image.fromarray((m[::2, ::2] * 255).astype(np.uint8)).save(f"{AD}/dunmere-m.png", optimize=True); Image.new("RGBA", (8, 8)).save(f"{AD}/dunmere-r.webp"); REG = [["dunmere", X, Y, X1 - X, Y1 - Y, "mar"]]
E = 2; cor = {0: (92, 108, 78), 1: (150, 148, 150), 2: (136, 110, 84), 3: (118, 84, 60), 4: (56, 90, 112), 5: (186, 172, 140), 6: (98, 94, 108), 7: (84, 84, 92)}
def mapinha(fora):
    mp = np.zeros((HC * E, W * E, 3), np.uint8)
    for v_, q in cor.items(): mp[np.repeat(np.repeat(PISO[:HC] == v_, E, 0), E, 1)] = q
    for n, X, Y, fl, f, dp, e, g in sorted(O, key=lambda q: q[2]):
        if Y > HC * G or g in fora: continue
        im = im_(n); wd = im.width * e; a, b = max(0, round((X - wd / 2) * E / G)), round((X + wd / 2) * E / G); y = round(Y * E / G)
        if n == "torreF": mp[y - 14:y, a:b] = (64, 60, 76); mp[y - 14:y - 12, a:b] = (112, 108, 122)
        elif n == "portaria": mp[y - 6:y, a:b] = (70, 66, 82); mp[y - 5:y, a + 5:b - 5] = (150, 148, 150)
        elif n in CASAS: mp[y - 4:y, a:b] = (70, 62, 70) if n != "tendaJ" else (110, 44, 40)
        elif n == "torreR": mp[y - 5:y, a:b] = (64, 60, 76)
        elif n[:5] == "tenda": mp[y - 2:y, a:b] = (196, 186, 160) if g == "campo" else (132, 100, 72)
        elif n[:7] == "drakkar" or n[:6] == "barcoL": mp[y - 2:y, a:b] = (44, 34, 34)
        elif n[:3] in ("pin", "car"): mp[max(0, y - 2):y, max(0, a + 1):b] = (58, 78, 56)
        elif n[:3] in ("roc", "run"): mp[max(0, y - 1):y, a:b] = (112, 114, 118)
    return Image.fromarray(mp)
for f in os.listdir(OUT):
    if f.startswith(("up-p", "up-mapa")) or f[:4] in {f"up-{i}" for i in range(10)}: os.remove(f"{OUT}/{f}")
mapinha(("vila",)).save(f"{OUT}/up-mapa.png", optimize=True); mapinha(("campo", "campoA", "frota", "barco0", "barco1", "barco2", "jaula")).save(f"{OUT}/up-mapa-fim.png", optimize=True)
CH = []
for y in range(0, PH, 512):
    for x in range(0, PW, 512):
        t = M[y:y + 512, x:x + 512]
        if t.max() < 14 or (y >= HC * G and not any(x < (q[1] + q[3]) * G + 16 and x + 512 > q[1] * G - 16 and y < (q[2] + q[4]) * G + 30 and y + 512 > q[2] * G - 16 for q in SALAS.values())): continue
        Image.fromarray(t).quantize(256, method=Image.MEDIANCUT, dither=Image.NONE).save(f"{OUT}/up-{x // 512}-{y // 512}.png", optimize=True); CH.append([x // 512, y // 512])
# ── a brecha do cerco (p216.440) ── um trecho da muralha oeste desabado de verdade: o adarve termina em lajes quebradas, a face cortada mostra o miolo de pedra e
#    o entulho escorre para os dois lados. É um remendo do próprio chão, posto por cima só durante o ataque ao pátio. BR = começo e fim do trecho caído (células)
BR = (27.3, 32.9)
def pedregulho(o, cx, cy, q, tons=((150, 146, 149), (134, 130, 135), (118, 115, 121), (142, 136, 130)), r=np.random.RandomState(41)):      # um bloco de alvenaria quebrado: tampo claro, frente média, base escura, contorno
    n = r.randint(7, 11); an = np.sort(r.rand(n) * 6.283); ra = q * (.88 + .24 * r.rand(n)); P = np.stack([cx + np.cos(an) * ra * 1.12, cy + np.sin(an) * ra * .8], 1).round().astype(np.int32); h, w = o.shape[:2]; m = np.zeros((h, w), np.uint8); cv2.fillConvexPoly(m, cv2.convexHull(P), 1); m = m > 0
    if not m.any(): return
    y0, x0 = max(0, int(cy - q * 1.6)), max(0, int(cx - q * 1.9)); y1, x1 = min(h, int(cy + q * 1.9) + 3), min(w, int(cx + q * 2.1) + 4); S = np.s_[y0:y1, x0:x1]; m = m[S]; z = o[S]; t = np.array(tons[r.randint(len(tons))], np.float32) * (.9 + .18 * r.rand()); yy, xx = np.mgrid[y0:y1, x0:x1]; d = (yy - cy) / q * .9 + (xx - cx) / q * .34 + (N3[y0:y1, x0:x1] - .5) * .34; c = t[None, None] * np.select([d < -.34, d < .22], [1.24, 1.], .72)[..., None]
    so = np.roll(np.roll(m, 3, 0), 2, 1) & ~m; z[so & (z[..., 3] > 0), :3] = (z[so & (z[..., 3] > 0), :3] * .6).astype(np.uint8); z[m, :3] = np.clip(c, 0, 255)[m].astype(np.uint8); z[m, 3] = 255; b = m & ~(cv2.erode(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0); z[b, :3] = (50, 46, 58)
def monte(o, cx, cy, lx, ly, n, a=5, b=15, seed=1, topo=0):                     # pilha: miúdas em volta, grandes no meio, de trás para a frente; topo = quanto a pilha sobe no centro
    r = np.random.RandomState(seed); L = []
    for _ in range(n): u, v = r.normal(0, .42), r.normal(0, .42); k = max(0, 1 - math.hypot(u, v)); L.append((cy + v * ly, cx + u * lx, a + (b - a) * k * (.55 + .45 * r.rand()), k))
    for y, x, q, k in sorted(L): pedregulho(o, x, y - topo * k, q)
def brecha():
    X, L = round(XO * G), round(LV * G); yN, yS = round(BR[0] * G), round(BR[1] * G); x0, x1, y0, y1 = X - 88, X + L + 104, yN - 44, yS + 56; h, w = y1 - y0, x1 - x0; r = np.random.RandomState(12); C = np.dstack([M[y0:y1, x0:x1], np.full((h, w), 255, np.uint8)]); ori = C.copy(); a, b = X - x0, X - x0 + L; N, Z_ = yN - y0, yS - y0; nn = lambda n, c, k: np.repeat(np.cumsum(r.randint(-k, k + 1, n // c + 2)).clip(-13, 13), c)[:n]; lab = lambda n: (9 * np.sin(np.arange(n) * .043 + r.rand() * 6) + 5 * np.sin(np.arange(n) * .13 + r.rand() * 6)).astype(int) + np.repeat(r.randint(-4, 5, n // 6 + 2), 6)[:n]
    s = M[y0:y1, x0 + b:x0 + b + 46].astype(np.float32); q = np.s_[N + 175:Z_ - 4, b:b + 46]; C[q][..., :3] = np.clip(s[N + 175:Z_ - 4] / .68, 0, 255).astype(np.uint8)        # sem muralha, a luz da manhã entra no pátio
    te = tx("terra")[y0:y1, x0:x1].astype(np.float32); gr_ = (N2[y0:y1, x0:x1] * .6 + N3[y0:y1, x0:x1] * .4); yy, xx = np.mgrid[0:h, 0:w]; dx = np.maximum(np.maximum(a - xx, xx - b), 0); dy = np.maximum(np.maximum(N + 150 - yy, yy - Z_), 0); ds = np.hypot(dx, dy * 1.3); ch = (ds < 6 + 58 * gr_) & (yy > N + 60); ch |= (xx >= a) & (xx < b) & (yy >= N) & (yy < Z_); C[ch, :3] = np.clip(te * .86, 0, 255)[ch].astype(np.uint8)
    pó = ch & (gr_ > .5) & (dx < 40); C[pó, :3] = (C[pó, :3] * .55 + np.array((132, 126, 124)) * .45).astype(np.uint8)
    # face cortada do trecho norte: cascas de tijolo dos dois lados, miolo de pedra bruta no meio, mais escura embaixo
    lip = N + lab(L); ro = tx("rocha")[y0:y1, x0:x1].astype(np.float32); tj = tijoloM(200, L).astype(np.float32); ca, cb = 24 + nn(150, 11, 4), 24 + nn(150, 11, 4); nt = (N1 + N3 * .4)[y0:y1, x0:x1]
    for i in range(L):
        t = lip[i]; hh = N + 150 - t + int(5 * math.sin(i * .11)); f = ro[t:t + hh, a + i] * 1.16; ys = np.arange(hh); casca = (i < ca[np.clip(ys, 0, 149)]) | (i > L - cb[np.clip(ys, 0, 149)]); f = np.where(casca[:, None], tj[np.clip(ys + t - N + 30, 0, 199), i], f); C[N - 40:t, a + i] = ori[N - 40:t, a + i]; C[t:t + hh, a + i, :3] = np.clip(f * np.linspace(1.02, .56, hh)[:, None], 0, 255); C[t - 3:t, a + i, :3] = (170, 166, 166); C[t:t + 2, a + i, :3] = (48, 44, 56)
    C[N - 16:N + 150, a:a + 2, :3] = np.where(C[N - 16:N + 150, a:a + 2, 3:] > 0, (46, 42, 56), 0); C[N:N + 150, b - 2:b, :3] = (46, 42, 56)
    for _ in range(3):                                                          # rachaduras que sobem pelas lajes do adarve
        x = a + r.randint(30, L - 30); y = int(lip[x - a]) - 3
        for _k in range(r.randint(10, 26)): C[y:y + 2, x:x + 1, :3] = (72, 68, 78); y -= r.randint(1, 3); x += r.randint(-2, 3); x = min(max(x, a + 28), b - 30); y = max(y, 2)
    m = (a + b) // 2; base = N + 150
    monte(C, a + 34, base + 2, 66, 26, 40, 5, 20, 3, 28); monte(C, b - 30, base + 4, 70, 26, 40, 5, 20, 4, 28); monte(C, m, base - 8, 80, 12, 24, 4, 13, 5, 14)                        # entulho ao pé da face, mais alto nos cantos
    monte(C, a - 26, base + 44, 60, 40, 24, 3, 12, 6, 6); monte(C, b + 34, base + 50, 66, 40, 26, 3, 13, 7, 6)                                                        # escorrido para fora e para o pátio
    for i, (ix, iy, k) in enumerate(((a + 6, base + 34, .9), (b + 22, base + 30, 1.))):                                                                               # vigas do caminho de ronda
        for t in range(int(58 * k)): px, py = int(ix + t * (.93 if i else -.6)), int(iy + t * (.34 if i else .5)); C[py - 3:py + 4, px:px + 2, :3] = ((44, 36, 40), (118, 88, 66), (104, 76, 58), (92, 68, 52), (84, 62, 50), (62, 46, 42), (44, 36, 40)) and np.repeat(np.array(((44, 36, 40), (118, 88, 66), (104, 76, 58), (92, 68, 52), (84, 62, 50), (62, 46, 42), (44, 36, 40)), np.uint8)[:, None], C[py - 3:py + 4, px:px + 2].shape[1], 1)
    # lábio do trecho sul: o adarve volta em lajes quebradas, mais alto que o entulho, e esconde o que fica atrás dele
    ls = Z_ + lab(L)
    for i in range(L): t = ls[i]; C[t:, a + i] = ori[t:, a + i]; C[t:t + 3, a + i, :3] = (178, 174, 174); C[t - 2:t, a + i, :3] = (46, 42, 56)
    for x in (a + 40, a + 72, a + 100): pedregulho(C, x + r.randint(-8, 8), int(ls[min(L - 1, x - a)]) + 14 + r.randint(0, 12), 5 + r.randint(0, 4))
    dif = (np.abs(C[..., :3].astype(int) - ori[..., :3].astype(int)).sum(2) > 0); C[..., 3] = np.where(cv2.dilate(dif.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0, 255, 0); par = np.zeros((h, w), bool); par[:, a:a + 26] = par[:, b - 26:b] = True; C[par, 3] = 255; C[C[..., 3] == 0] = 0; IMG["brecha"] = Image.fromarray(C); ESC.setdefault("brecha", 1)
    for k in range(3):                                                         # as pedras que o jogador empurra: três cargas, cada uma mais alta, fecham a passagem
        o = np.zeros((104, 132, 4), np.uint8); r2 = np.random.RandomState(60 + k); rr = pedregulho.__defaults__; [monte(o, 66, 80 - k * 4, 74, 15, 26, 7, 21 + k, 70 + k, 24 + 10 * k)]; IMG[f"entB{k + 1}"] = limpa(Image.fromarray(o)); IMG[f"entB{k + 1}"] = IMG[f"entB{k + 1}"].crop(IMG[f"entB{k + 1}"].getbbox())
    return [x0, y0, x1, y1, X, L, yN, yS]
BRE = brecha(); IMG["brecha"].save(f"{PREV}/brecha.png")
us = {n for n, *_ in O} | {"brecha", "entB1", "entB2", "entB3", "machado", "arieteN", "grade", "estabuloQ", "drakkarQ", "balistaF", "balistaQ", "ariete", "escada", "catap", "corda", "cordaG", "engren", "madeiras", "toras", "entul1", "entul0", "muroR1", "fogo0", "queimado", "rolo1", "cestoP", "caixA", "caixQ", "sacoA", "escudoP", "palicB", "blocos", "pedras", "barrisW", "tochaR", "madeiras", "racE", "bauP", "corvoA", "corvoB", "flechas", "lenhaP", "sino", "guincho", "carneiro", "elmos", "espet"}
FR = sorted([n for n in IMG if n.split("#")[0] in us], key=lambda n: -IMG[n].height); pg, PGS, x, y, lh = {}, [], 0, 0, 0; S_ = 1024
for n in FR:
    im = IMG[n]; w, h = im.width + 2, im.height + 2
    if not PGS or x + w > S_: x, y, lh = 0, y + lh if PGS else 0, 0
    if not PGS or y + h > S_: PGS.append((Image.new("RGBA", (S_, S_)), {})); x = y = lh = 0
    PGS[-1][0].paste(im, (x + 1, y + 1)); PGS[-1][1][n] = {"frame": {"x": x + 1, "y": y + 1, "w": im.width, "h": im.height}, "rotated": False, "trimmed": False, "sourceSize": {"w": im.width, "h": im.height}, "spriteSourceSize": {"x": 0, "y": 0, "w": im.width, "h": im.height}}; pg[n] = len(PGS) - 1; x += w; lh = max(lh, h)
for i, (im, fr) in enumerate(PGS): im = im.crop((0, 0, S_, im.getbbox()[3] + 1)); im.quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(f"{OUT}/up-p{i}.png", optimize=True) if 0 else im.save(f"{OUT}/up-p{i}.png", optimize=True); json.dump({"frames": fr, "meta": {"image": f"up-p{i}.png", "size": {"w": im.width, "h": im.height}, "scale": "1"}}, open(f"{OUT}/up-p{i}.json", "w"), separators=(",", ":"))
px_ = lambda L: [[round(x * G), round(y * G)] for x, y in L]
D = {"G": G, "world": {"cols": PW // 32, "rows": PH // 32}, "hc": HC * G, "ch": CH, "pg": pg, "o": O, "sol": RET, "gs": GSOL, "luz": LUZ, "fogo": FOGO, "bal": sorted(BAL), "portas": PORTAS, "casas": REFUGIO, "esc": ESC, "int": INT, "set": {k_: [v_[0], *[q * G for q in v_[1:]]] for k_, v_ in SET.items()}, "salas": {k_: [v_[0], *[q * G for q in v_[1:5]], v_[5]] for k_, v_ in SALAS.items()}, "agua": REG, "piso": ["".join(map(str, l_)) for l_ in PISO[:HC]],
     "vias": VIAS, "bre": BRE, "alto": ALTO, "vao": VAO, "poi": {"fogueiras": px_(FOGC), "barcos": px_(BARCOS), "runas": px_([RUNAS])[0], "ringue": px_([RINGUE])[0], "bras": BRAS, "trono": px_([TRONO])[0], "circulo": px_([[9.6, 69.6]])[0]}}
open("scripts/source/dunmere-data.js", "w").write("/* gerado por scripts/build_dunmere.py — não editar à mão */\nconst __UPD = " + json.dumps(D, ensure_ascii=False, separators=(",", ":"), default=int) + ";\n")
print("áreas", len(SET), "interiores", len(SALAS), "chão", len(CH), "páginas", len(PGS), PORTAS, "MB", round(sum(os.path.getsize(f"{OUT}/{f}") for f in os.listdir(OUT)) / 1e6, 1))
