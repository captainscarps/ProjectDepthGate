# segunda metade de build_dunmere.py (executada por ele): coloca tudo no mapa, monta os sete interiores e grava os arquivos
O, LUZ, SOMB, CONT, PORTAS, FOGO, GSOL = [], [], np.zeros((PH, PW), np.uint8), np.zeros((PH, PW), np.uint8), {}, [], {}
im_ = lambda n: IMG.get(n) or IMG[n + "#0"]
def sombra(im, X, Y, k=1., n="", cat=None): SC.aplica(SOMB, CONT, np.array(im.getchannel("A")) > 100, X, Y, cat or SC.categoria(n), k)
# medida certa (28 px = 1 m): móveis e louça do pacote viking são desenhados ~1,9x maiores que a gente do jogo
ESC = {**{n: .5 for n in P if P[n][0] in ("v5", "v6")}, **{n: .62 for n in P if P[n][0] == "v3"}, "tochaV": .62, "lampT": .5, "barrV": .8, "caixV": .8, "tendaW": .74, "tendaT": .74, "tendaX": .8, "tendaY": .8, "tendaZ": .8, "fardosV": .56, "sacosV": .56, "sacosW": .56, "barrisV": .7, "barrisW": .7, "camaPa": .56, "camaPb": .56, "camaPc": .56, "canecA": .3, "canecB": .3, "calice": .3, "tigela": .32, "jarro": .4, "vela": .4, "mesaG": .6, "mesaV": .52, "mesaV2": .52, "bancoL": .56, "bancoM": .56, "bancoP": .56, "camaG": .52, "camaU": .52, "camaA": .54, "camaB": .54, "camaC": .54, "tapG": .8, "tapP": .7, "pele": .7, "peleU": .7, "biombo": .6, "armario": .74, "espeto": .7, "caldG": .66, "runaA": .72, "runaB": .72, "runaC": .72, "runaD": .72, "runaE": .72, "choupA": 1, "poco": 1.0, "comida": .62, "bau": .7}
IMGQ = {}
def pos(n, x, y, fl=0, s=None, f=None, dp=None, sm=1, sobe=0, e=None, g=None):        # base no chão em (x, y) células; s = pé sólido (largura, profundidade); g = grupo que some/aparece com a história
    im = im_(n); X, Y = round(x * G), round(y * G); e = e or ESC.get(n, 1); im = im if e == 1 else im.resize((max(2, round(im.width * e)), max(2, round(im.height * e))), Image.BOX); w, h = im.size
    if s is None: s = (w - 8, 54) if n in CASAS else (22, 12) if n in BAL and h > 60 else (12, 8) if n in BAL else (max(10, round(w * .82)), 10 if w < 34 else 12 if w < 60 else 18)
    if g == "campo" and 29.4 * G < X < 46.8 * G and Y < 60.4 * G: g = "campoA"
    O.append([n, X, Y - sobe, fl, 1 if (f if f is not None else (w > 64 and h > 74)) else 0, dp if dp is not None else Y, e, g or ""]); q = [X - s[0] // 2, Y - s[1], s[0], s[1]] if s else None
    if q: (GSOL.setdefault(g, []) if g else SOL).append(q)
    sm and not g and sombra(im.transpose(Image.FLIP_LEFT_RIGHT) if fl else im, X, Y, 1., n, "movel" if y > HC else None); return X, Y, im
REFUGIO = []
def casa(n, x, y, porta=None, prof=56, **k):
    X, Y, im = pos(n, x, y, s=(round(im_(n).width * .7) if n == "tendaJ" else im_(n).width - 6, prof), **k)
    if PX.get(n) is not None:
        px = X - im.width // 2 + PX[n]; n not in ("torreF", "farol", "tendaJ") and REFUGIO.append([px, Y])
        if porta: PORTAS[porta] = [px, Y]
    return X, Y
def varios(L, **k0): [pos(q[0], q[1], q[2], **{**k0, **(q[3] if len(q) > 3 else {})}) for q in L]
def tocha(x, y, n="tochaR"): X, Y, im = pos(n, x, y, s=(10, 8), f=False); LUZ.append([X, Y - im.height + 6, 120, 0xffa050])
def fogo(n, x, y, r=150, g=None): X, Y, im = pos(n, x, y, f=False, g=g); LUZ.append([X, Y - 24, r, 0xff9a4a] if not g else [X, Y - 24, r, 0xff9a4a, g]); return X, Y
# ── castelo ──
casa("torreF", 38, 18.6, "i_salao", 62); X, Y, im = pos("portaria", 38, 48.3, s=False, f=True, sm=0); lt = (PORT["w"] - PORT["vao"]) // 2; pw = PORT["w"]
for a, b in ((X - pw // 2, X - pw // 2 + lt + 9), (X - pw // 2 + pw - lt - 9, X + pw // 2)): SOL.append([a, Y - 250, b - a, 248])       # +9: ninguém fica com o corpo dentro da ombreira
def soleira(xa, xb, ya, yb, som, sobra=34, lado=0, mudo=7):                    # calçada que termina pedra por pedra (p216.440): cada laje entra inteira ou não entra; na ponta, lajes soltas, terra por cima e mato nas juntas
    x0, x1, y1 = xa - 40, xb + 40, yb + sobra + 40; T = tx("laje")[ya:y1, x0:x1].astype(np.float32); base = M[ya:y1, x0:x1].copy(); lum = T.mean(2); r = np.random.RandomState(mudo); k, l, st, ce = cv2.connectedComponentsWithStats((lum > 97).astype(np.uint8), connectivity=4); fica = np.zeros(k, bool)
    for i in range(1, k):
        cx, cy = ce[i]; cx += x0; cy += ya; lim = yb - 8 + sobra * (.35 + .5 * math.sin(cx * .021 + mudo) ** 2 + .35 * r.rand()) - (abs(cx - (xa + xb) / 2) / (xb - xa) * 2) ** 3 * 26; fica[i] = st[i][4] > 30 and cy < lim and (xa - lado < cx < xb + lado or cy < yb - 30)
    m = fica[l]; m = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; yy, xx = np.mgrid[ya:y1, x0:x1]; m |= (yy < yb - 60); m &= ((xx >= xa) & (xx < xb)) | (yy > yb); s_ = np.interp(yy, [ya, yb], som)
    n = N2[ya:y1, x0:x1] * .65 + N3[ya:y1, x0:x1] * .35; f = np.clip((yy - (yb - 46)) / 90, 0, 1); suj = m & (n < f * .62); t = tx("terra")[ya:y1, x0:x1].astype(np.float32); o = T * s_[..., None]; o[suj] = o[suj] * .3 + t[suj] * .7
    so = (cv2.dilate(m.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & ~m & (yy > yb - 60); so[:4] = False; b = base.astype(np.float32); fora = ~m & (yy > yb - 60) & (xx >= xa) & (xx < xb) & ((yy < yb - 34) | (n + (yy - yb + 34) / 70 < .86)); b[fora] = t[fora] * .92; b[so] *= .56; b[m] = o[m]; lu = m & ~(np.roll(m, 1, 0)) & (yy > yb); b[lu] = np.clip(b[lu] * 1.14, 0, 255); M[ya:y1, x0:x1] = np.clip(b, 0, 255).astype(np.uint8)
soleira(X - PORT["vao"] // 2, X + PORT["vao"] // 2, Y - 250, Y - 2, (.62, .9)); piso(1, 35.6, 43, 5, 5.4)
VAO = [X - PORT["vao"] // 2, Y - 250, PORT["vao"], 250]
for x, y, w in TRAS: O.append([f"parF{w}", x + w // 2, y, 0, 0, y - 2, 1, ""])                       # parapeito do lado de lá: esconde quem está atrás e no chão, fica atrás de quem está em cima
for i, (x, a, b) in enumerate(LATER):                                         # parapeitos laterais e mureta da escada: recorte do próprio desenho; o jogo troca a camada conforme o herói esteja em cima ou embaixo
    for k, y in enumerate(range(a, b, 440)): h = min(440, b - y); l = 26 if i < len(LATER) - 2 else 16; IMG[f"parV{i}_{k}"] = Image.fromarray(np.dstack([M[y:y + h, x:x + l], np.full((h, l), 255, np.uint8)])); O.append([f"parV{i}_{k}", x + l // 2, y + h, 0, 0, 2, 1, ""])
for x, y, w in AMEIAS: O.append([f"parF{w}", x + w // 2, y + 1, 0, 0, y + 1, 1, ""])        # parapeitos da frente, na ordem de profundidade
for x, y in ((31.6, 18.2), (45.4, 18.2), (11.5, 48.7), (65.2, 48.7)): casa("torreR", x, y, prof=46)
casa("taverna", 22.6, 27.4, "i_taverna"); casa("forja", 55.3, 27.2, "i_forja"); casa("estabulo", 22.4, 37, g="est0"); casa("casaA", 30.6, 25.4); casa("casaB", 46, 25.4); casa("casaC", 52.6, 41); casa("galpao", 46.4, 39.6)
for q in GSOL.pop("est0"): GSOL["est0"] = [q]
pos("poco", 32, 32.6, s=(38, 20)); pos("bigorna", 54.0, 27.86, e=.84, s=(28, 10)); FOGO.append([round(51.4 * G), round(26.6 * G), .5])
varios([("barris", 18.2, 28.2), ("barris2", 27.6, 28), ("bancaA", 33.4, 26.9), ("bancaB", 43.6, 26.9), ("legume", 35.2, 27), ("caixA", 41.9, 27), ("caixC", 49.8, 28), ("carvao", 58.8, 28.4), ("lenha", 60, 28.2), ("lenhaP", 60, 30, {"s": (50, 14)}), ("feno0", 28.4, 37.2), ("feno1", 19.8, 39), ("fardo", 27.6, 38.4), ("baldeA", 31, 32.9), ("balde", 32.9, 33), ("cestoP", 45, 40.2), ("cestoV", 46, 40.4), ("sacoA", 47.2, 40.3), ("sacoB", 48.1, 40.2), ("caixV", 43.8, 40.2), ("barrA", 49, 41), ("carroA", 42.8, 37.6, {"s": (54, 14)}), ("carroB", 28.6, 40.6, {"s": (80, 16)}), ("bancaC", 34.2, 30.6), ("banqA", 31.4, 29.6, {"e": .5}), ("rochaC", 60.3, 20.2), ("aguiaV", 36, 20.4), ("aguiaV", 40, 20.4), ("lenhaE", 19, 23.8), ("caixB", 48.6, 23), ("barrB", 59.6, 24)])
varios([("boneco", 49.6, 33.4), ("boneco2", 51.2, 33.5), ("boneco", 52.8, 33.4), ("alvo", 55, 33), ("alvo", 56.6, 33), ("racE", 58.6, 33.2), ("racL", 59.8, 33.2), ("armC", 58.6, 35.2), ("armA", 57.4, 36), ("racM", 20.4, 41.4), ("cercaA", 27.6, 42.2), ("cercaA", 24, 41.4)])
varios([("cavA", 19, 37.7, {"s": (46, 10)}), ("cavC", 24.8, 37.9, {"s": (46, 10)}), ("cavD", 26.6, 40.2, {"s": (46, 10), "fl": 1})])
varios([("carC", 16.4, 20.6), ("pinA", 18.4, 19.4), ("carA", 60, 21.4), ("pinB", 57.8, 20), ("carB", 29.4, 20.6), ("hortaA", 24.6, 21.6), ("hortaC", 26, 21.6), ("hortaB", 24.6, 22.9), ("hortaA", 26, 22.9), ("cercaV", 25.3, 20.4, {"s": (86, 8)}), ("carC", 48.4, 20.4)])
for x, y in ((34.8, 21.6), (41.2, 21.6), (34.8, 27.4), (41.2, 27.4), (34.8, 35.4), (41.2, 35.4), (34.6, 41.8), (41.4, 41.8), (27.6, 32), (48, 32), (16.2, 32.2), (60.4, 34.6 - 1)): tocha(x, y)
# muralha: balista (consertada na história), sino, guincho, flechas, braseiros
pos("sino", 23.6, 44.35, s=(34, 12), f=False); LUZ.append([round(27.6 * G), round(43.6 * G), 90, 0xffa050])
varios([("guincho", 42.6, 41.6, {"s": (40, 14)}), ("flechas", 55.6, 44), ("aljava", 57.4, 44), ("pedras", 46.4, 44), ("flechas", 18, 44), ("aljava", 28.8, 44), ("caixQ", 59, 44), ("armD", 30.4, 44)], sm=0)
for x in (45.4, 53.6, 60.6, 20.6, 27.6, 14.9): X, Y, im = pos("tochaR", x, 43.75, s=(8, 6), f=False, sm=0); LUZ.append([X, Y - 40, 110, 0xffa050])
for x, y in ((17, 47.6), (27, 47.6), (48.6, 47.6), (58, 47.6)): O.append(["aguiaP" if x > 40 else "torreV", round(x * G), round(y * G) - 30, 0, 0, round(48 * G) + 1, 1, ""])
# ── campo dos refugiados (grupo "campo": some depois do cerco) ──
varios([("tendaA", 27.4, 54.6), ("tendaB", 31.4, 53.4), ("tendaX", 24.4, 57.6), ("tendaZ", 29, 58.6), ("tendaF", 21.6, 54), ("tendaD", 46.6, 54), ("tendaY", 50.6, 53.6), ("tendaW", 45.8, 58.6), ("tendaG", 50.6, 58.6), ("tendaA", 54.4, 58), ("tendaX", 42.8, 53.4), ("tendaT", 32.6, 62.4), ("tendaZ", 27.6, 63), ("tendaB", 55, 53.2)], g="campo")
varios([("carroA", 33.4, 56.6, {"s": (54, 14)}), ("carroB", 48.6, 61.6, {"s": (80, 16)}), ("carroC", 23.4, 60.6, {"s": (80, 16)}), ("fardosV", 30, 55.3), ("sacosV", 44.6, 55.2), ("rolo0", 28.4, 55.4), ("rolo1", 25.6, 58.3), ("rolo2", 30.4, 59), ("rolo1", 48, 54.9), ("caldG", 31.6, 57.2), ("espeto", 47.6, 57.2), ("camaPa", 34.8, 53.4), ("camaPb", 41.6, 56.4), ("camaPa", 52.6, 55), ("sacoA", 49, 59.6), ("cestoP", 45.6, 60), ("balde", 32.6, 57.4), ("baldeA", 43.6, 59.4), ("trouxa", 52.6, 61.4, {"e": .6}), ("jarro", 47.2, 59.4), ("caixQ", 26, 60.4), ("barrD", 42.4, 61)], g="campo")
FOGC = [[26.4, 56.3], [49, 56], [38.4, 65.4]]                                            # as três fogueiras do Ato 1 (acesas na história)
varios([("cavB", 57.6, 56.6, {"s": (46, 10)}), ("cavE", 58.8, 60, {"s": (40, 10)}), ("lenhaP", 24.4, 51.4), ("lenhaG", 53.4, 50.9), ("cercaQ", 20.4, 50.6), ("cercaA", 18.4, 50.6), ("ripas", 57, 50.6, {"s": (86, 8)})])
# depois da vitória: pasto cercado, horta e casinhas dos que ficaram do lado de fora por escolha
varios([("choupA", 27, 55.6), ("choupB", 50.6, 55.4), ("choupC", 25, 62.2)], g="vila"); varios([("hortaA", 30.4, 55.4), ("hortaB", 31.8, 55.4), ("hortaC", 30.4, 56.8), ("hortaA", 31.8, 56.8), ("hortaB", 46.6, 55.2), ("hortaC", 48, 55.2), ("cercaV", 30.4, 53.9, {"s": (86, 8)}), ("cercaV", 46.8, 53.8, {"s": (86, 8)}), ("feno0", 53.4, 56), ("palha2", 28.6, 62.4), ("bancaA", 34, 60), ("bancaB", 42.4, 60), ("legume", 44.4, 60.2), ("lenhaP", 23, 57)], g="vila")
# ── charneca ──
cx, cy = 9.6, 69.6
for i, n in enumerate(("runaB", "runaC", "runaD", "runaE", "runaB", "runaA", "runaC")): a = i / 7 * math.tau - math.pi / 2; pos(n, cx + 3.5 * math.cos(a), cy + 2.7 * math.sin(a) + .6, s=(40, 14))
varios([("toras", 51.6, 84, {"s": (56, 22)}), ("tronco", 54, 85.6, {"s": (74, 12)}), ("cepo", 49.6, 85.6), ("abrigo2", 54.6, 82.4, {"s": (84, 40)}), ("lenhaG", 57, 84.6), ("choupB", 22.4, 86.4, {"s": (90, 46)}), ("cercaV", 19.4, 88, {"s": (86, 8)}), ("cercaV", 25.4, 88, {"s": (86, 8)}), ("porteira", 22.4, 88.6, {"s": (86, 8)}), ("palheiro", 26.8, 86, {"s": (50, 18)}), ("carroA", 18.6, 86.4, {"s": (54, 14)}), ("placaD", 14.4, 82.8, {"s": (10, 8)}), ("placaE", 19.8, 77, {"s": (10, 8)}), ("placaD", 33.8, 66.8, {"s": (10, 8)}), ("rocA", 5.4, 85.6), ("rocB", 28.6, 78), ("rocA", 34.4, 74), ("rocB", 44.6, 72.6), ("rocA", 47.6, 80.6), ("rocB", 14, 75.4), ("rocA", 4.4, 77.4), ("rochaC", 32.6, 86.6), ("rochaA", 41.4, 88), ("rochaE", 57.2, 77.6), ("rochaD", 20.6, 69.8), ("ruiA", 45.4, 67.8), ("muroP0", 42.6, 71.6), ("muroP0", 40.8, 71.8), ("muroP1", 48, 76), ("muroP1", 49.8, 76.2), ("cercaV", 13.8, 63.4, {"s": (86, 8)}), ("cercaV", 15.8, 63.4, {"s": (86, 8)}), ("cercaQ", 17.8, 63.5), ("cercaV2", 11.8, 63.4, {"s": (86, 8)}), ("queimado", 6.6, 57.6, {"s": (70, 30)}), ("ruiC", 4.6, 54), ("rochaC", 9.2, 60.4)])
varios([(n, x, y) for n, x, y in (("pinA", 3.4, 72), ("pinB", 4.4, 65), ("carA", 6, 81), ("pinA", 16, 71.6), ("carB", 24.6, 70.4), ("pinB", 14.6, 66.6), ("carC", 30, 83.4 - 6), ("carA", 36.6, 79.4), ("pinA", 45, 87.6), ("pinB", 35.6, 88.6), ("carB", 51, 71.4), ("pinA", 57.4, 72), ("carA", 57, 88), ("pinB", 30.6, 90), ("carC", 20.4, 90.6), ("pinA", 3.4, 89.6), ("carB", 47, 90.6), ("pinB", 54.6, 66.6), ("pinA", 17.6, 57.6), ("carA", 14, 54), ("pinB", 8, 51.6), ("carC", 21, 65.8), ("carB", 49.6, 65.4), ("pinA", 10.8, 57.4), ("pinB", 40.6, 81.8 - .4))])
# ── crista de pedra entre a charneca e a praia; barricada na brecha ──
solido(60.4, 48.2, 1.9, 45)
for i, y in enumerate(np.arange(49.8, 93.6, 1.55)): n = ("rocB", "rochaA", "rocA", "rochaE", "rochaB", "rocB", "rochaD")[i % 7]; pos(n, 61.4 + .55 * math.sin(i * 2.1), y, s=False, f=False)
for y in np.arange(52, 93, 5.2): pos("pinB" if int(y) % 2 else "pinA", 60 + (y % 1.3) * .5, y + .4 * math.sin(y), s=(22, 12), f=False)
# ── falésia ──
casa("farol", 77, 12.6, "i_farol", 60); varios([("rocB", 73.4, 12.8), ("rocA", 80.8, 12.4), ("rochaC", 83.8, 9.4), ("rocB", 85, 15.4), ("rocA", 86, 27.4), ("rocB", 84.6, 33.6), ("rochaA", 82.6, 38), ("rocA", 78.6, 43.6), ("rocB", 67.2, 43.4), ("rochaE", 67.6, 22.4), ("rocA", 69.4, 14.6), ("pinA", 68, 27), ("pinB", 66.6, 38.6), ("pinA", 69.8, 9.4), ("carB", 73, 34.6), ("pinB", 80.4, 31.4), ("pinA", 76, 38.4), ("carA", 79, 25.6), ("rochaC", 74.8, 29.8), ("ruiB", 70.4, 20.4), ("lenhaP", 74.4, 14.6), ("caixA", 79.6, 14), ("barrA", 80.4, 14.4), ("botinho", 82.6, 43.4, {"s": (100, 22)}), ("runaC", 83.6, 26.8, {"s": (40, 14)}), ("cercaV", 69.4, 33, {"s": (86, 8), "f": False}), ("cercaV", 74.4, 40.4, {"s": (86, 8), "f": False}), ("cercaV", 76.4, 40.4, {"s": (86, 8), "f": False}), ("rochaD", 86, 41.6)])
tocha(66.6, 30); tocha(66.6, 32.8); tocha(70.4, 45.4); tocha(73.6, 45.4); tocha(75.6, 13.6); tocha(78.6, 13.6)
pos("palicB", 64.9, 29.6, s=(90, 14), f=False, sm=0) if 0 else None
# ── praia: acampamento dos Corvos ──
casa("tendaJ", 68.4, 79.4, "i_tenda", 40); varios([("corvoA", 65.2, 79.6), ("corvoB", 71.8, 79.6), ("corvoA", 70, 52.6), ("corvoB", 74.2, 52.6), ("corvoA", 79.6, 70), ("corvoB", 79.8, 84)])
varios([("tendaV", 66.2, 57), ("tendaV3", 69.6, 56.4), ("tendaV4", 77.4, 57.4), ("tendaV2", 66, 63.6), ("tendaV4", 70.4, 66.6), ("tendaV", 76.6, 66), ("tendaV3", 65.8, 70.4), ("tendaV2", 76.4, 77.4), ("tendaV", 74.6, 86.8), ("tendaV4", 78.4, 90.4)])
varios([("caixW", 79.4, 61.4), ("caixV", 73.8, 58), ("barrV", 74.8, 58.2), ("redeV", 80.4, 65, {"s": (70, 10)}), ("ancora", 81.4, 57), ("remos", 79.8, 74.6, {"s": (60, 8)}), ("cordaV", 81.6, 69.4), ("racE", 68.4, 60.4), ("racS", 78.6, 80.4), ("racL", 72.4, 72.2), ("espeto", 71.6, 61.4), ("caldG", 75, 81.6), ("sacosW", 67.4, 66.4), ("caixW", 73, 90), ("barrV", 74.4, 90.4), ("botinho2", 80.6, 78.2, {"s": (100, 18)}), ("vigiaA", 65, 53.8, {"s": (52, 24)}), ("vigiaB", 80, 53.8, {"s": (52, 24)}), ("vigiaA", 79.4, 87.4, {"s": (52, 24)}), ("espet", 68, 50.6, {"s": (84, 14)}), ("espet2", 75.6, 50.6, {"s": (84, 14)}), ("rochaE", 63.6, 74), ("rochaB", 64.2, 84.6), ("rocB", 64, 91.6), ("rocA", 81, 92.6), ("lenhaP", 70.6, 63.6), ("barrisW", 69.4, 74), ("fardosV", 76, 70.4), ("escV", 73.4, 66.8, {"s": False})])
for x in (66, 68, 70): pos("palic", x, 82.8, s=(96, 14))
for x in (66, 70): pos("palic", x, 88, s=(96, 14))
solido(64.9, 82.4, .3, 5.6); solido(70.9, 82.4, .3, 5.6); pos("jaula", 68, 88, s=False, f=False, g="jaula"); GSOL["jaula"] = [[round(67 * G), round(87.7 * G), 96, 14]]
for y in (84, 85.6, 87.2): O.append(["estacaF", round(65.1 * G), round(y * G), 0, 0, round(y * G), 1, ""]); O.append(["estacaF", round(70.9 * G), round(y * G), 0, 0, round(y * G), 1, ""])
FOGP = [fogo("fogo0", 72.6, 62.6, 190), fogo("fogo1", 74.6, 74.6, 190), fogo("fogo0", 72, 85.6, 190)]; [FOGO.append([x, y - 12, .7]) for x, y in FOGP]
BARCOS = [[88.4, 60.6], [89, 73.4], [88, 86.8]]
for i, (x, y) in enumerate(BARCOS): pos("drakkar", x, y, s=False, f=False, g=f"barco{i}", dp=round(y * G) - 60); SOL.append([round(83.5 * G), round((y - 1.9) * G), 5 * G, round(1.3 * G)])
for n, x, y in (("barcoL1", 101.4, 56.4), ("barcoL0", 106, 66.6), ("barcoL2", 102.6, 78), ("barcoL1", 107.4, 88.6), ("barcoL0", 100.6, 92.6), ("barcoL2", 105.6, 48.8), ("barcoL1", 99.4, 40), ("barcoL0", 107, 31), ("barcoL2", 101.4, 22)): pos(n, x, y, s=False, f=False, sm=0, g="frota")
# ── contorno: mata fechada e irregular (as fileiras retas saíram); arbustos e samambaias na barra dela ──
def bosque(zonas, dist, tipos, sem, moita=.5):
    q = np.random.RandomState(sem); P_ = []
    for x0, y0, x1, y1 in zonas:
        for _ in range(int((x1 - x0) * (y1 - y0) * 9)):
            x, y = q.uniform(x0, x1), q.uniform(y0, y1)
            if 6 < x < 17 and 86 < y < 92.4: continue                              # chegada do portal: clareira aberta
            d = dist * (.85 + .4 * N1[min(PH - 1, int(y * G)), min(PW - 1, int(x * G))])
            if all(math.hypot(x - a, (y - b) * 1.25) > d for a, b in P_): P_.append((x, y))
    for x, y in sorted(P_, key=lambda t: t[1]):
        n = tipos[q.randint(len(tipos))]; pos(n, x, y, s=False, f=False, fl=int(q.rand() < .5), e=(1, 1, .92, .86)[q.randint(4)])
        if q.rand() < moita: pos(("moi0", "moi1", "moi2", "sam0", "sam1", "sam2")[q.randint(6)], x + q.uniform(-1.2, 1.2), y + q.uniform(.1, .7), s=False, f=False)
PINH = ("pinA", "pinB", "pinA", "pinB", "carC", "carA", "pinB")
bosque([(.4, 1.2, 83.5, 5.4), (.4, 5.4, 32, 11), (45.5, 5.4, 63.5, 11)], 1.75, PINH, 41); bosque([(.4, 11, 11.2, 48.4)], 1.7, PINH, 42); bosque([(.2, 48.6, 1.7, 93)], 1.25, PINH, 43, .9); bosque([(1.5, 91.2, 60, 93.9)], 1.8, PINH + ("carB",), 44)
for i, (x, n) in enumerate([(65 + k * 1.75, ("rocB", "rochaA", "rocA", "rochaE", "rochaD")[k * 3 % 5]) for k in range(11)]): pos(n, x + .3 * math.sin(i * 2.3), 92.5 + .35 * math.sin(i * 1.7), s=False, f=False, fl=i % 2)
# toda borda do mapa tem algo que explica por que não se passa
for i, x in enumerate(np.arange(5.2, 18.4, 1.62)): pos(("muroP0", "muroP1", "blocos", "muroP0", "moi1")[i % 5], x, 91.5 + .12 * math.sin(i * 2), s=False, f=False)
for i, x in enumerate(np.arange(64.6, 87.4, 1.55)): (abs(x - 77) > 2.6) and pos(("rocB", "moi2", "rochaC", "rocA", "moi0", "rochaE")[i % 6], x, 5.95 + .3 * math.sin(i * 1.9), s=False, f=False, fl=i % 2)
for i, x in enumerate(np.arange(2, 60, 1.9)): 6 < x < 17 or pos(("moi0", "moi1", "sam1", "moi2", "sam2", "blocos")[i * 5 % 6], x, 91.35 + .25 * math.sin(i * 2.4), s=False, f=False)
varios([("rocA", 4.9, 48.6, {"s": False}), ("moi1", 79.2, 5.9, {"s": False}), ("rocB", 87.2, 49.4, {"s": False}), ("rocA", 86.2, 49.8, {"s": False}), ("rochaE", 87.6, 47.6, {"s": False})])
solido(0, 0, 1.6, HC); solido(0, 0, 90, 5.6); solido(0, 90.8, W, 3.2); solido(0, 5, 12.2, 43); solido(12, 5, 50, 7.4); solido(31, 12, 14, 6)
q_ = np.random.RandomState(12); vd = (M[..., 1].astype(int) > M[..., 0].astype(int) + 4) & (M[..., 1].astype(int) > M[..., 2].astype(int) + 10) & ~AGP; vd[HC * G:] = False; oc = np.zeros((PH // 8 + 2, PW // 8 + 2), bool); usados = [(o[1], o[2]) for o in O]
for x, y, w, h in SOL + [q for L in GSOL.values() for q in L]: oc[max(0, y // 8 - 2):(y + h) // 8 + 3, max(0, x // 8 - 2):(x + w) // 8 + 3] = True
# ── o que conta a história de cada lugar (p216.436) ──
# muralha e portão: mantas de cerco, estacas, escoras, flechas cravadas e marcas de batalha
varios([("mantelete", 33.4, 50.2, {"s": (56, 14)}), ("mantelete", 42.8, 50.3, {"s": (56, 14), "fl": 1}), ("espet", 27, 50.4, {"s": (90, 14)}), ("espet2", 49.6, 50.2, {"s": (90, 14)}), ("entul0", 58.4, 49.4), ("entul1", 14.6, 49.6, {"s": (70, 10)}), ("madeiras", 45.8, 49.6, {"s": (40, 12)})])
# charneca: cruz antiga na encruzilhada, muro de pedra solta em volta do pasto, roda quebrada
varios([("cruz", 16.4, 76.6, {"s": (34, 12)}), ("cruz", 5.6, 66.4, {"s": (34, 12), "fl": 1}), ("muroP0", 29.4, 87.2), ("muroP1", 31, 87.4), ("varal", 17.4, 84.6, {"s": False}), ("varal", 57.4, 81.6, {"s": False}), ("carroC", 27.6, 76.4, {"s": (80, 16)})])
for x, y in ((17.4, 84.6), (57.4, 81.6)): SOL.extend([[round(x * G) - 52, round(y * G) - 8, 12, 8], [round(x * G) + 40, round(y * G) - 8, 12, 8]])
varios([("varal", 34.4, 60.8, {"s": False}), ("varal", 52.6, 56.2, {"s": False}), ("peleU", 25.4, 55.6, {"s": False}), ("camaPc", 44.2, 57.4), ("rolo2", 53.2, 59.6), ("cestoV", 29.6, 57), ("vasoA", 32.8, 58.2), ("sacoB", 24.8, 59.6), ("caixB", 40.8, 60.2), ("trouxa", 31, 64.2, {"e": .6})], g="campo")
# pátio e torre: antepassados guardando a porta, lenha, mantas prontas para subir
varios([("antepassado", 34.4, 20.4, {"s": (36, 14)}), ("antepassado", 41.6, 20.4, {"s": (36, 14), "fl": 1}), ("mantelete", 57.6, 38.6, {"s": (56, 14)}), ("pedras", 56, 38.8), ("flechas", 59, 37.4), ("varal", 32, 23.6, {"s": False})])
# praia: secador de peixe, redes, remos, escudos
varios([("secador", 81, 67.6, {"s": (74, 12)}), ("secador", 79.6, 56.2, {"s": (74, 12)}), ("redeV", 78, 72.6, {"s": (70, 10)}), ("barrV", 81.4, 71.6), ("escudoP", 73.4, 57.2), ("caixV", 67.6, 62.6), ("mantelete", 70, 54.4, {"s": (56, 14)}), ("mantelete", 74.6, 54.4, {"s": (56, 14), "fl": 1}), ("ancora", 80.8, 82.6)])
# falésia: cemitério dos que ficaram de fora, junto do penhasco
varios([("cruz", 81.6, 28.8, {"s": (34, 12)}), ("runaA", 80, 29.4, {"s": (38, 12)}), ("runaD", 82.4, 31.2, {"s": (38, 12)}), ("cruz", 79.2, 32, {"s": (34, 12), "fl": 1}), ("cercaV", 81, 33.2, {"s": (86, 8)})])
def cravada(x, y, q):                                                          # flecha fincada na pedra, com lasca clara em volta
    X, Y = round(x * G), round(y * G); M[Y - 2:Y + 4, X - 3:X + 4] = (M[Y - 2:Y + 4, X - 3:X + 4] * .6).astype(np.uint8); d = 1 if q else -1
    for i in range(13): M[Y - i:Y - i + 2, X + d * (i // 2)] = (126, 96, 66) if i < 9 else (186, 178, 166)
    M[Y, X] = (30, 28, 34)
def fendas(x, y, sem):                                                         # tijolos lascados e uma rachadura que segue as juntas
    q = np.random.RandomState(sem)
    for _ in range(q.randint(3, 6)):
        X, Y = round(x * G) + q.randint(-26, 26), round(y * G) + q.randint(-16, 16); w, h = q.randint(5, 13), q.randint(4, 8); z = M[Y:Y + h, X:X + w]; m = N3[Y:Y + h, X:X + w] > .34; z[m] = (z[m] * .8).astype(np.uint8); M[Y, X:X + w] = (M[Y, X:X + w] * .72).astype(np.uint8); M[Y + h, X:X + w] = np.clip(M[Y + h, X:X + w] * 1.14, 0, 255).astype(np.uint8)
    u, v_ = round(x * G), round(y * G) - 18
    for k in range(q.randint(4, 7)):
        for _ in range(q.randint(4, 10)): M[v_, u] = (92, 88, 100); M[v_, u + 1] = np.clip(M[v_, u + 1] * 1.08, 0, 255); v_ += 1; u += q.randint(-1, 2) if q.rand() < .4 else 0
        d = 1 if q.rand() < .5 else -1
        for _ in range(q.randint(3, 9)): M[v_, u] = (92, 88, 100); u += d
for i, (x, y) in enumerate(((18.4, 46.6), (24, 47), (30.4, 46.4), (46.6, 46.8), (51.4, 46.5), (56, 47.1), (61, 46.6))): fendas(x, y, i)
for i, (x, y) in enumerate(((16, 46.4), (20.2, 46.9), (22, 46.1), (28.6, 46.8), (31, 47), (45, 46.2), (49.8, 46.9), (53.6, 46.1), (59.4, 46.8), (62.4, 46.3))): cravada(x, y, i % 2)
for x in (35.8, 40.2): X = round(x * G); [M.__setitem__((slice(47 * G - 170 + k * 9, 47 * G - 164 + k * 9), slice(X - 2 + (k % 2), X + 3 - (k % 2))), (92, 90, 98)) for k in range(0)]
def degrau(n, X, Y):                                                            # laje de soleira na frente de cada porta, com o mato pisado
    M[Y - 2:Y + 8, X - 30:X + 30] = np.clip(np.array((142, 138, 140)) * (.94 + .12 * N3[Y - 2:Y + 8, X - 30:X + 30, None]), 0, 255).astype(np.uint8); M[Y - 2, X - 30:X + 30] = (176, 172, 172); M[Y + 8:Y + 12, X - 30:X + 30] = (84, 80, 88); M[Y + 11, X - 30:X + 30] = (46, 42, 56); M[Y - 2:Y + 12, [X - 30, X + 29]] = (46, 42, 56); M[Y + 12:Y + 16, X - 28:X + 34] = (M[Y + 12:Y + 16, X - 28:X + 34] * .66).astype(np.uint8)
DEG = [degrau("", x, y) for x, y in REFUGIO]
for _ in range(2600):
    x, y = q_.randint(60, PW - 60), q_.randint(48 * G, HC * G - 60)
    if 27 * G < x < 49 * G and y < 66 * G: continue
    if not vd[y - 14:y + 10, x - 20:x + 20].all() or oc[y // 8, x // 8] or any(abs(x - a) < 64 and -34 < y - b < 58 for a, b in usados): continue
    n = ["blocos", "toco", "pedras", "pinA", "carB", "pinB"][q_.randint(6)] if q_.rand() < .32 else None
    if n: usados.append((x, y)); pos(n, x / G, y / G, f=False)
for _ in range(1500):
    x, y = q_.randint(60, 88 * G), q_.randint(6 * G, HC * G - 60)
    if (12 * G < x < 65 * G and 6 * G < y < 49.4 * G) or (27 * G < x < 49 * G and 49 * G < y < 58 * G): continue
    if not vd[y - 10:y + 6, x - 16:x + 16].all() or any(abs(x - a) < 34 and -22 < y - b < 30 for a, b in usados): continue
    if low(170, 77)[y, x] < .46 if 0 else N1[y, x] < .44: continue
    usados.append((x, y)); pos(("sam0", "sam1", "sam2", "moi0", "moi1", "moi2", "sam1", "sam2")[q_.randint(8)], x / G, y / G, s=False, f=False)
for x, y, n in ((16.3, 19.3, "moi1"), (17.6, 21.6, "sam1"), (30.6, 19.4, "moi0"), (45.8, 19.4, "sam2"), (50.4, 19.4, "moi2"), (59, 19.6, "moi1"), (60.4, 26, "sam0"), (16.4, 42.4, "moi0"), (22.4, 42.7, "sam1"), (26.6, 42.6, "moi2"), (31.6, 42.4, "sam0"), (45.6, 42.6, "moi1"), (49.6, 42.7, "sam2"), (56, 42.4, "moi0"), (58.6, 42.5, "sam1"), (33.8, 23, "moi2"), (42.4, 23.2, "sam1")): pos(n, x, y, s=False, f=False)
varios([("barrB", 17, 26.6), ("sacosW", 28.6, 31.4, {"s": (44, 12)}), ("caixV", 49, 24.6), ("rolo0", 26.8, 36.4), ("lenhaE", 48.8, 41.6), ("cestoV", 36, 27.2), ("pedras", 58.4, 41.4), ("madeiras", 17.2, 34.8, {"s": (40, 12)}), ("feno0", 21.4, 38.8), ("cercaV", 51, 36.6, {"s": (86, 8)}), ("cercaV", 53, 36.6, {"s": (86, 8)})])
# ── interiores ──
M[HC * G:] = (6, 5, 8); PISO[HC:] = 0
INT, SALAS, LIVRE, JAN = {}, {}, [], {}
P5 = lambda r, k: par4(3, r, k); PEDRA = tom(par4(3, 2, 7), (104, 102, 108), 1.); PVELHA = tom(par4(0, 0, 7), (82, 82, 90), 1.); PMAD = tom(par4(0, 0, 0), (104, 78, 58), 1.); PLONA = tom(par4(2, 1, 1) if 0 else par4(0, 0, 4), (72, 40, 38), .8); PREB = tom(P5(1, 4), (150, 134, 112), .9)
def lona(w):                                                                   # parede de lona da tenda: dobras em pé e barra escura
    x = np.arange(w); d = np.sin(x * .19) * .5 + np.sin(x * .071 + 1) * .5; q = np.array((78, 40, 38), np.float32)[None, None] * (1 + .28 * np.round(d * 3) / 3)[None, :, None] * np.linspace(1.1, .74, 96)[:, None, None]; q[:, np.abs(d) < .03] *= .6; q[14:22] = np.array((132, 104, 62)); q[14] = q[21] = (60, 40, 30); q[18, ::9] = (60, 40, 30); return np.clip(q, 0, 255).astype(np.uint8)
def janelaP(x, y, noite=(56, 74, 104)):                                       # janela estreita em arco, com o vão claro no chão
    X, Y = round(x * G), round(y * G); M[Y - 2:Y + 42, X - 13:X + 13] = (64, 60, 70); M[Y:Y + 40, X - 10:X + 10] = noite; M[Y:Y + 40, X - 1:X + 1] = (50, 46, 56); M[Y + 18:Y + 20, X - 10:X + 10] = (50, 46, 56); M[Y:Y + 3, X - 10:X - 6] = M[Y:Y + 3, X + 6:X + 10] = (64, 60, 70); M[Y + 42:Y + 47, X - 16:X + 16] = (150, 146, 150); M[Y + 46, X - 16:X + 16] = (60, 56, 66)
def pilar(X, Y, mad=0):                                                         # pilastra na parede do fundo
    c0 = np.array((104, 74, 54) if mad else (134, 130, 136)); M[Y + 4:Y + 104, X - 9:X + 9] = c0; M[Y + 4:Y + 104, X - 9:X - 6] = np.minimum(255, c0 * 1.24); M[Y + 4:Y + 104, X + 5:X + 9] = c0 * .74; M[Y + 4:Y + 104, X - 10] = M[Y + 4:Y + 104, X + 9] = (30, 26, 34); M[Y + 4:Y + 14, X - 12:X + 12] = c0 * 1.12; M[Y + 14, X - 12:X + 12] = (40, 36, 44); M[Y + 94:Y + 106, X - 12:X + 12] = c0 * 1.06; M[Y + 94, X - 12:X + 12] = (40, 36, 44); M[Y + 105, X - 12:X + 12] = (30, 26, 34)
    if not mad: [M.__setitem__((yy, slice(X - 8, X + 8)), c0 * .72) for yy in range(Y + 32, Y + 94, 20)]
def sala(id_, nome, x, y, w, h, par, chao, amb=.5, moldura=(86, 82, 90), pil=(), mad=0, jan=()):
    mo = np.array(moldura); SALAS[id_] = [nome, x, y, w, h, amb]; p = np.array(par.convert("RGB")); X, Y, X1, Y1 = x * G, y * G, (x + w) * G, (y + h) * G; M[Y - 14:Y1 + 14, X - 12:X1 + 12] = (12, 10, 14); f = np.tile(p, (1, w // 2 + 1, 1))[:, :w * G]; M[Y:Y + 96, X:X1] = lona(w * G) if id_ == "i_tenda" else f; M[Y:Y + 8, X:X1] = mo * .62; M[Y + 8, X:X1] = (24, 18, 22); M[Y + 92:Y + 96, X:X1] = mo * .5
    s = (slice(Y + 96, Y1), slice(X, X1)); M[s] = tx(chao)[s]; M[Y + 96:Y + 118, X:X1] = (M[Y + 96:Y + 118, X:X1] * .66).astype(np.uint8)
    [pilar(X + round(q_ * G), Y, mad) for q_ in pil]; [janelaP(x + q_, y + .62) for q_ in jan]; JAN[id_] = [x + q_ for q_ in jan]
    for a, b in ((X - 10, X + 2), (X1 - 2, X1 + 10)): M[Y - 10:Y1 + 10, a:b] = mo; M[Y - 10:Y1 + 10, a:a + 2] = mo * 1.4; M[Y - 10:Y1 + 10, b - 2:b] = mo * .5
    M[Y1:Y1 + 12, X - 10:X1 + 10] = mo; M[Y1:Y1 + 2, X - 10:X1 + 10] = mo * 1.4; M[Y1 + 10:Y1 + 12, X - 10:X1 + 10] = mo * .5; M[Y + 96:Y1, X1 - 12:X1 - 2] = (M[Y + 96:Y1, X1 - 12:X1 - 2] * .8).astype(np.uint8)
    cx = x + w // 2 + .5; a, b = round((cx - .8) * G), round((cx + .8) * G); M[Y1 - 2:Y1 + 12, a:b] = (134, 104, 74); M[Y1 - 2:Y1, a:b] = (178, 144, 102); M[Y1 + 5, a:b] = (96, 72, 52); INT[id_] = [round(cx * G), Y1 - 30, round(cx * G), Y1 - 2]; piso(3, x, y, w, h); LIVRE.append((X + 2, Y + 100, X1 - 2, Y1)); LIVRE.append((a, Y1 - 4, b, Y1 + 26)); return lambda n, cx_, cy_, **k: pos(n, x + cx_, y + cy_, **k)
def tapete(x, y, w, h, cor):
    X, Y, X1, Y1 = (round(v_ * G) for v_ in (x, y, x + w, y + h)); q = np.array(cor); M[Y:Y1, X:X1] = (q * (.92 + .14 * N3[Y:Y1, X:X1, None])).astype(np.uint8)
    for o_ in (4, 9): M[Y + o_, X + o_:X1 - o_] = M[Y1 - o_ - 1, X + o_:X1 - o_] = np.clip(q * 1.5, 0, 255); M[Y + o_:Y1 - o_, X + o_] = M[Y + o_:Y1 - o_, X1 - o_ - 1] = np.clip(q * 1.5, 0, 255)
    M[Y1:Y1 + 2, X:X1] = q * .45
def chaoP(n, x, y, e=None): im = im_(n); e = e or ESC.get(n, 1); im = im.resize((round(im.width * e), round(im.height * e)), Image.LANCZOS); a = np.array(im); X, Y = round(x * G) - im.width // 2, round(y * G) - im.height; m = a[..., 3] > 120; M[Y:Y + im.height, X:X + im.width][m] = a[..., :3][m]
def mesa(p, t, x, y, *em, **k):
    X, Y, im = p(t, x, y, **k)
    for q, dx, dy in em: p(q, x + dx / G, y, s=False, sm=0, dp=Y + 1, sobe=round(im.height * dy))
def quadro(n, X, Y, dp=None): O.append([n, round(X * G), round(Y * G), 0, 0, dp or round(Y * G), 1, ""])
def vela_(p, x, y): X, Y, im = p("tochaV", x, y, s=False, sm=0, f=False); LUZ.append([X, Y - 40, 130, 0xffa050])
def lareira(p, x, y): X, Y, im = p("lareira", x, y, s=(74, 34)); FOGO.append([X, Y - 22, .55]); LUZ.append([X, Y - 24, 190, 0xff9a4a])
YI = 97
# salão do avô
p = sala("i_salao", "Salão de Dunmere", 2, YI, 17, 10, PEDRA, "laje", pil=(.25, 5.05, 11.95, 16.75), jan=(3.5, 13.3)); tapete(2 + 7.4, YI + 3.2, 2.2, 6.7, (46, 78, 58)); quadro("torreV", 2 + 6.2, YI + 2.06); quadro("aguiaV", 2 + 10.8, YI + 2.06); quadro("torreV", 2 + 2.2, YI + 2.06); quadro("aguiaV", 2 + 14.8, YI + 2.06)
p("armario", 1, 2.6); mesa(p, "mesaG", 3.6, 6.2, ("canecA", -34, .52), ("tigela", -8, .5), ("jarro", 20, .52), ("canecB", 38, .5)); p("bancoL", 3.6, 5); p("bancoL", 3.6, 7.1); mesa(p, "mesaG", 13.4, 6.2, ("calice", -30, .52), ("canecA", 6, .5), ("tigela", 34, .5)); p("bancoL", 13.4, 5); p("bancoL", 13.4, 7.1); lareira(p, 13.4, 3.4); p("bauV", 16, 2.7); p("racM", 4.2, 2.7); p("barrisV", 1.2, 9.4); p("bauP", 15.8, 9.6); p("peleU", 13.4, 4.6, s=False, dp=0) if 0 else chaoP("peleU", 13.4 + 2, YI + 4.6)
quadro("tapecaria", 2 + 8.5, YI + 1.5); quadro("antepassado", 2 + 4.6, YI + 2.9) if 0 else None; p("antepassado", 5.05, 3, s=(36, 14)); p("antepassado", 11.95, 3, s=(36, 14), fl=1); TRONO = [2 + 8.5, YI + 3.1]; tr_ = Image.new("RGBA", (52, 74)); q = np.array(tijolo(52, 74))[..., :3].copy(); q[:, :4] = q[:, -4:] = (60, 56, 70); q[:4] = (176, 170, 168); q[44:48] = (176, 170, 168); q[48:] = (q[48:] * .8).astype(np.uint8); q[8:44, 12:40] = (46, 74, 56); q[8:10, 12:40] = q[42:44, 12:40] = (150, 132, 74); IMG["trono"] = limpa(Image.fromarray(np.dstack([q[..., :3], np.full((74, 52), 255, np.uint8)]))); p("trono", 8.5, 3.1, s=(48, 20), sm=1)
for x in (.7, 5.4, 11.6, 16.4): vela_(p, x, 2.2)
PORTAS["i_runas"] = [round((2 + 6.95) * G), round((YI + 2) * G) + 6]; PORTAS["i_cripta"] = [round((2 + 10.1) * G), round((YI + 2) * G) + 6]
def portal(x, y): im = limpa(S2[1].crop((90, 1216, 166, 1280)).resize((62, 52), Image.LANCZOS)) if 0 else None; X, Y = round(x), round(y); M[Y - 78:Y - 8, X - 25:X + 25] = (70, 66, 78); M[Y - 74:Y - 8, X - 20:X + 20] = (20, 17, 26); M[Y - 80:Y - 76, X - 27:X + 27] = (150, 146, 150); M[Y - 78:Y - 8, X - 27:X - 24] = (140, 136, 142); M[Y - 78:Y - 8, X + 24:X + 27] = (140, 136, 142)
portal(*PORTAS["i_runas"]); portal(*PORTAS["i_cripta"])
p("racE", 6, 2.8) if 0 else None; p("barrV", 2.6, 9.5); p("sacosV", 14.4, 9.6); p("caixW", 1.1, 4.4, e=.7); p("lenhaP", 11.6, 2.9, s=(40, 12), e=.56); p("banqA", 15.9, 6.2); p("vasoB", 9.9, 3.2); p("vasoA", 7.1, 3.2); chaoP("tapP", 2 + 3.6, YI + 8.5)
# sala das runas
p = sala("i_runas", "Sala das Runas", 23, YI, 13, 10, PVELHA, "negra", .7, pil=(.25, 3, 10, 12.75)); RUNAS = [23 + 6.5, YI + 6]
dd = np.hypot((XX - RUNAS[0] * G) / 1.0, (YY - RUNAS[1] * G) / .78) / G
for a, b, k in ((2.5, 2.62, 1.9), (2.2, 2.26, 1.6), (1.0, 1.08, 1.7)): m = (dd > a) & (dd < b); M[m] = np.clip(M[m] * k + 26, 0, 255).astype(np.uint8)
for i, n in enumerate(("runaB", "runaC", "runaD", "runaE", "runaA", "runaC", "runaB", "runaD")): a = (i + .5) / 8 * math.tau - math.pi / 2; p(n, 6.5 + 4 * math.cos(a), 6.2 + 2.9 * math.sin(a), s=(38, 14))
quadro("torreV", 23 + 6.5, YI + 2.06); [vela_(p, x, 2.2) for x in (1, 4, 9, 12)]
p("vasoA", .7, 3.2); p("vasoB", 12.3, 3.2); p("blocos", .9, 9.4, e=.8); p("entul0", 12.2, 9.5); p("escudoG", 3, 2.3, s=False) if 0 else p("bauP", 12, 6.4)
# cripta
p = sala("i_cripta", "Cripta dos Valdrak", 40, YI, 16, 10, PVELHA, "pedra", .74, pil=(.25, 6.6, 9.4, 15.75))
def sarcofago(x, y, t):
    X, Y = round(x * G), round(y * G); im = np.array(tijolo(96, 50))[..., :3].astype(np.float32); im = np.dstack([im, np.full((50, 96), 255.)]); im[:26, :, :3] = np.array((150, 146, 148)) * (.94 + .1 * np.random.RandomState(t).rand(26, 96, 1)); im[:2, :, :3] = (196, 192, 188); im[24:27, :, :3] = (66, 62, 74); im[[0, -1], :, :3] = (40, 36, 48); im[:, [0, -1], :3] = (40, 36, 48); im[6:20, 22:26, :3] = (96, 92, 98); im[11:14, 14:74, :3] = (96, 92, 98); k = f"sarc{t}"; IMG[k] = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)); pos(k, x, y, s=(92, 40))
for t, (x, y) in enumerate(((43, YI + 4.2), (48, YI + 4.2), (53, YI + 4.2), (43, YI + 7.2), (53, YI + 7.2))): sarcofago(x, y, t)
p("runaA", 8, 2.9); [vela_(p, x, 2.2) for x in (1.4, 5.4, 10.6, 14.6)]; p("vasoA", .6, 4); p("vasoB", 15.4, 4); p("entul0", 1, 9.4); p("blocos", 14.8, 9.5); p("escudoP", 5.4, 2.3, s=False); p("bauV", 15, 6.4); p("elmos", 1.2, 6, s=(60, 12)); quadro("aguiaP", 40 + 3.4, YI + 2.06); quadro("aguiaP", 40 + 12.6, YI + 2.06)
p("entul2", 8, 9.6) if 0 else p("vasoB", 7, 9.6); p("racS", 2.8, 2.8); p("vasoA", 12.8, 2.8); p("bauP", 3.2, 9.6)
# forja
p = sala("i_forja", "Forja do Duncan", 60, YI, 11, 8, PEDRA, "seixo", pil=(.25, 3.6, 10.75), jan=(5,)); X, Y, im = p("forno", 2.2, 3.4, e=1.6, s=(66, 30)); FOGO.append([X, Y - 24, .42]); LUZ.append([X, Y - 26, 220, 0xff8a3a]); p("bigorna", 4.4, 5, e=.84); p("carvao", 1, 4.6); p("ferrP", 4.6, 2.2, s=False, sm=0); p("racE", 6.4, 2.9); p("racM", 8.2, 2.8); p("armD", 9.8, 2.8); p("armC", 10.5, 2.9); p("baldeA", 3.2, 4.4); p("bancada", 9.4, 5.4); p("bancada2", 9.4, 6.6); p("lenha", .7, 6.8); p("lenhaE", 1.6, 7.2); p("engren", 7.8, 7.4, e=.7); p("caixC", 10.4, 7.5); vela_(p, 5.6, 2.2)
p("barrB", .7, 5.8); p("caixB", 9.6, 3.9); p("sacoA", 3.6, 7.4); p("balde", 5.6, 5.1); p("barrA", 10.4, 4.1); p("pedras", 5.6, 7.5, e=.8)
# taverna
p = sala("i_taverna", "Taverna do Corno Partido", 75, YI, 16, 10, PREB, "assoa", moldura=(92, 64, 48), pil=(.25, 4.1, 7.6, 10.9, 15.75), mad=1, jan=(2.2, 5.8, 13.6)); p("barrisV", 1.4, 3); p("barrisV", 3.1, 3); p("pratA", 5, 2.5); p("pratB", 6.7, 2.5); p("armario", 8.5, 2.7); [mesa(p, "mesaG", x, 4.5, *em) for x, em in ((2.4, (("canecA", -30, .52), ("canecB", 20, .5))), (4.7, (("jarro", -10, .52), ("canecA", 26, .5))))]; lareira(p, 12.4, 3.5); chaoP("pele", 75 + 12.4, YI + 5)
for x, y in ((3, 7.6), (12.8, 7.4)): mesa(p, "mesaG", x, y, ("canecA", -32, .52), ("tigela", 0, .5), ("canecB", 30, .5)); p("bancoL", x, y - 1.1); p("bancoL", x, y + .8)
p("mesaV2", 14.8, 5, s=(34, 40)); p("banqA", 14, 5); p("banqB", 15.5, 5); p("barrisW", 14.8, 9.6); p("banqA", 1, 5.2); p("sacosV", 10, 2.7); p("espeto", 14.8, 2.9) if 0 else p("tina", 14.9, 2.9); [vela_(p, x, 2.2) for x in (.6, 7.6, 10.4, 15.4)]; tapete(75 + 6.4, YI + 5.4, 3.4, 3.2, (92, 56, 44)); RINGUE = [75 + 8.1, YI + 7]
p("barrV", 9.4, 2.8); p("caixV", .8, 9.5); p("sacosW", 2, 9.6); p("vasoB", 15.4, 7); p("lenhaP", 13.7, 3, s=(40, 12), e=.5); p("banqB", 6.4, 5.4); p("banqA", 3.4, 5.4); chaoP("tapP", 75 + 3, YI + 8.9)
# farol
p = sala("i_farol", "Interior do Farol", 95, YI, 9, 9, PVELHA, "tabua", .7, pil=(.25, 8.75), jan=(1.6, 7.4)); p("lenhaP", 1.2, 3); p("lenhaG", 7.8, 3.2); p("caixA", .8, 5.6); p("barrA", 8.3, 5.4); p("cordaG", 1, 8); p("camaB", 7.9, 8.2, s=(40, 60)); p("bauP", 1.6, 4.2); X, Y, im = p("braseiro", 4.5, 5.4, s=(50, 24)); BRAS = [X, Y]; p("escada", 4.5, 2.55, s=(20, 10), sm=0); vela_(p, 3, 2.2); vela_(p, 6, 2.2)
p("sacosV", 6, 8.6); p("caixQ", 2, 8.4); p("balde", 3, 3.2); p("caixV", 8.4, 6.4); p("remos", 2.6, 6.4, s=False) if 0 else None
# tenda do Jarl
p = sala("i_tenda", "Tenda do Jarl", 2, 110, 12, 8, PLONA, "assoa", .62, (70, 42, 34)); tapete(2 + 3.6, 113.4, 4.8, 3.2, (84, 34, 32)); chaoP("peleU", 2 + 6, 115.6); mesa(p, "mesaG", 6, 4.9, ("vela", -34, .52), ("calice", 4, .5), ("calice", 28, .5)); p("banqA", 4.6, 4.9); p("banqA", 7.4, 4.9); p("camaU", 10.4, 4.4, s=(70, 60)); p("racE", 1, 2.8); p("racM", 2.4, 2.8); quadro("corvoB", 2 + 6, 112.1); quadro("corvoA", 2 + 4.2, 112.1); quadro("corvoA", 2 + 7.8, 112.1); p("bauV", 1.2, 5.4); p("escudoP", 3.4, 2.3, s=False); X, Y, im = p("braseiro", 1.4, 7.4, s=(50, 20)); FOGO.append([X, Y - 24, .45]); LUZ.append([X, Y - 26, 170, 0xff8a3a]); X, Y, im = p("braseiro", 10.6, 7.4, s=(50, 20)); FOGO.append([X, Y - 24, .45]); LUZ.append([X, Y - 26, 170, 0xff8a3a]); p("biombo", 9, 2.8, s=(100, 14)) if 0 else None; p("caldA", 3, 7.5)
p("barrV", 11.4, 5.6); p("caixQ", .8, 4); p("sacosV", 8.9, 2.8); p("racS", 11.3, 2.8) if 0 else None; p("lampT", 5, 2.7); p("lampT", 7.6, 2.7)
exec(open("scripts/build_dunmere_grava.py", encoding="utf-8").read())
