# Lugares da Floresta Oculta: vilas, santuário, mata adoecida, domínio da Caipora e interiores. Executado dentro de build_mata.py (usa pos, casa, fogo…).
# posições em células de 48 px; portas = [x, y] da soleira
SOLTAS = ["utensilio-0", "pessoal-14", "pessoal-1", "pessoal-6", "pessoal-22", "utensilio-15", "raiz-olho-0", "nat-vitoria0", "nat-vitoria1", "nat-vitoria3", "movel-5", "pessoal-5", "pessoal-20", "utensilio-3", "flores-14", "flores-1", "cogumelo-15", "utensilio-9", "raiz-3", "pessoal-4", "movel-8", "utensilio-17", "cerimonia-3", "totem-2", "pessoal-9"]
# penhasco e cachoeira: oito quadros recortados só na água
_p = np.array(Image.open(f"{D}/penhasco-0.png").convert("RGBA")); _p[_p[..., 3] < 118] = 0; _mv = Image.open(f"{D}/mov-cachoeira.png").convert("RGBA"); _fr = [np.array(_mv.crop((k * 256, 0, k * 256 + 256, 256))) for k in range(1, 9)]
_x0, _y0, _x1, _y1 = 274, 80, 420, 324; _ag = (_p[..., 2].astype(int) > _p[..., 0].astype(int) + 26) & (_p[..., 3] > 0); _ag[:, :274] = 0; _ag[:, 420:] = 0
_fz = np.repeat(np.random.RandomState(3).randint(0, 88, 240), 3)
for k, q in enumerate(_fr):
    t = _p.copy(); s = q.copy(); s[s[..., 3] < 118] = 0; r = np.zeros_like(_p); r[128:384, 216:472] = s; w = np.zeros(_ag.shape, bool); w[128:] = True; m = w & (r[..., 3] > 0); t[m] = r[m]; 
    yy, xx = np.nonzero(_ag[:184]); q_ = yy > 93; yy, xx = yy[q_], xx[q_]; sy = 94 + (yy - 94 - k * 11 + _fz[xx]) % 88; ok = _ag[sy, xx]; t[yy, xx] = np.where(ok[:, None], _p[sy, xx], _p[yy, xx])      # queda de cima: cada filete desce no seu passo, sem emenda deitada
    IMG[f"cachoeira#{k}"] = Image.fromarray(t[_y0:_y1, _x0:_x1])
BAL["cachoeira"] = 8; _b = Image.fromarray(_p).getbbox(); _pe, _pd = _p[_b[1]:_b[3], _b[0]:272], _p[_b[1]:_b[3], 426:_b[2]]
def _emenda(a, b, v):                                                          # p216.434: junta dois paredões por um corte irregular que segue as frestas escuras da pedra (sem linha reta)
    h, wa, wb = a.shape[0], a.shape[1], b.shape[1]; A, B = a[:, wa - v:].astype(np.float32), b[:, :v].astype(np.float32)
    c = np.abs(A[..., :3] - B[..., :3]).sum(2) + (A[..., :3].sum(2) + B[..., :3].sum(2)) * .35 + (A[..., 3] != B[..., 3]) * 90; t = c.copy()
    for y in range(1, h): e = np.pad(t[y - 1], 1, constant_values=1e9); t[y] += np.minimum(np.minimum(e[:-2] + 12, e[1:-1]), e[2:] + 12)
    o = np.zeros((h, wa + wb - v, 4), np.uint8); o[:, :wa - v] = a[:, :wa - v]; o[:, wa:] = b[:, v:]; x = int(t[-1, 3:-3].argmin()) + 3
    for y in range(h - 1, -1, -1):
        o[y, wa - v:wa - v + x] = a[y, wa - v:wa - v + x]; o[y, wa - v + x:wa] = b[y, x:v]
        if y: q = [k for k in (x - 1, x, x + 1) if 2 < k < v - 3]; x = min(q, key=lambda k: t[y - 1, k] + (k != x) * 12)
    return Image.fromarray(o)
IMG["pen-a"] = _emenda(_pe, _pd, 70); IMG["pen-b"] = _emenda(_pd[:, ::-1], _pd, 62); IMG["pen-c"] = _emenda(_pe, _pe[:, ::-1], 78)     # blocos com a borda natural da pedra dos dois lados
CX, CY = 24, 18.5
def _pesomb(n, X, Y, fl):                                                      # sombra do paredão: acompanha o pé da pedra e some aos poucos (a silhueta deitada acabava numa linha reta em cima da água)
    a = np.array(im_(n).getchannel("A")) > 0; a = a[:, ::-1] if fl else a; h, w = a.shape; b = h - np.argmax(a[::-1], 0); c = np.array([b[max(0, x - 5):x + 6].mean() for x in range(w)]).astype(int)
    for x in range(w): L = 34 + int(N2[min(PC - 1, Y), X - w // 2 + x] * 10); y0 = Y - h + c[x] - 8; q = SOMB[y0:y0 + L, X - w // 2 + x + 4]; np.maximum(q, (255 * (1 - np.arange(L) / L) ** 1.1).astype(np.uint8), out=q)
for n, x, y, fl in (("pen-a", 17.7, 18.95, 0), ("pen-b", 14, 19.45, 0), ("pen-c", 10.2, 20, 0), ("pen-a", 30.4, 18.95, 1), ("pen-c", 34.1, 19.45, 0), ("pen-b", 37.8, 20, 0)): X, Y, w, h = pos(n, x, y, s=False, fl=fl, f=0, sm=0); _pesomb(n, X, Y, fl); SOL.append(("ret", (X - w // 2 + 4, Y - 130, w - 8, 126)))
X, Y, w, h = pos("penhasco-0", CX, CY, s=False, f=0, sm=0); _pesomb("penhasco-0", X, Y, 0); SOL.append(("ret", (X - w // 2 + 4, Y - 150, w - 8, 142))); O.append(["cachoeira", X + round((_x0 + _x1) / 2 - (_b[0] + _b[2]) / 2), Y + (_y1 - _b[3]), 0, 0, Y + 1]); POI["cachoeira"] = [X, Y]
SOL.append(("ret", (8 * G, 13 * G, 31 * G, 4 * G)))
# ── Aldeia do Silêncio ──
casa("maloca-0", 15.6, 54.6, 91, 252, "i_maloca", [(6, 222), (156, 284), (380, 178), (380, 140), (206, 150), (6, 190)]); casa("oca-familia-0", 29.2, 53.6, 172, 196, "i_familia"); casa("oca-mediaa-0", 33.2, 61, 90, 164, "i_potira"); casa("oca-media2-0", 27.6, 66.4, 98, 190, "i_pesca"); casa("oca-pequena-0", 17, 65.4, 63, 116, "i_pequena", e=1.12); casa("deposito-1", 35.6, 55.6, 26, 132, "i_deposito", [(14, 112), (60, 134), (122, 104), (110, 84), (40, 92)])
casa("oca-ruina-0", 11.4, 61.4, 0, 0); casa("oca-ruina-2", 22.4, 51.4, 0, 0)
lista([("movel-5", 23, 58.4), ("movel-1", 20.8, 58.9), ("movel-1", 25.4, 58.7, {"fl": 1}), ("utensilio-11", 22, 60.2), ("utensilio-11", 24.4, 60.3), ("utensilio-5", 21.6, 59.6, {"s": False}), ("utensilio-6", 23.7, 59.7, {"s": False}), ("utensilio-8", 24.9, 59.6, {"s": False}), ("utensilio-18", 22.2, 57.7, {"s": False}), ("totem-0", 20.2, 55.6), ("totem-3", 26, 55.6),
       ("jirau", 31.2, 57.2), ("movel-6", 18, 60.6), ("rede", 29.2, 62.4), ("utensilio-1", 30.6, 57.8), ("utensilio-0", 32.2, 57.7), ("utensilio-7", 25.6, 62.9), ("utensilio-10", 25, 63.2, {"s": False}), ("utensilio-20", 26.3, 63.3, {"s": False}), ("utensilio-9", 13.4, 58.2), ("utensilio-9", 13.9, 58.4), ("movel2-6", 11.8, 56.6), ("utensilio-15", 19.4, 66.2), ("utensilio-12", 20, 65.6, {"s": False}), ("pessoal-13", 21.4, 53.6, {"s": False}), ("pessoal-14", 21.9, 54.4, {"s": False}), ("pessoal-12", 23.6, 53.2, {"s": False}), ("pessoal-20", 24.3, 54.1, {"s": False}), ("utensilio-3", 18.8, 57, {"s": False}), ("utensilio-24", 30.2, 65.8, {"s": False}),
       ("cerca-0", 9.4, 57.6), ("cerca-1", 9.8, 66.2), ("cerca-2", 13, 68), ("cerca-0", 36.8, 60.6), ("cerca-3", 37, 53.6), ("cerca-1", 18.4, 49.8), ("cerca-2", 25.6, 49.4), ("canoa", 32.6, 71), ("canoa", 29, 70.9, {"fl": 1}), ("utensilio-0", 30.8, 69.8, {"s": False}), ("pessoal-22", 34, 69.6, {"s": False}), ("tronco-0", 34.8, 65.8), ("nat-bananeira0", 9.6, 53.4), ("nat-bananeira2", 38, 63.4), ("nat-palmeira1", 24.8, 67.9), ("arv-ipe-0", 20.4, 70.4)])
for i, (a, b) in enumerate(curva([(23.6, 57), (22.6, 54.4), (21.4, 51.6), (20, 47.6), (19.4, 45), (21, 42), (23, 39)])[::3]):      # pegadas de gente fugindo para o norte
    for dx in (-3, 4): X, Y = round(a * G) + dx + rnd.randint(-5, 5), round(b * G) + (6 if dx > 0 else 0); M[Y - 4:Y, X:X + 3] = (M[Y - 4:Y, X:X + 3] * .52).astype(np.uint8)
# ── Boca da Mata e Encruzilhada ──
tronco_("gigantea-0", 44.6, 79.6); tronco_("gigante2-0", 60, 80.6); tronco_("gigantea-0", 53.4, 53.4, fl=1); tronco_("arv-ipe-2", 47.4, 63.6); tronco_("nat-sumauma1", 59, 64)
lista([("tronco-1", 57.4, 83), ("tronco-3", 47.2, 68), ("rocha-0", 58.8, 85), ("rocha-1", 45, 84.8), ("raiz-0", 57, 66.4, {"s": False}), ("raiz-2", 47.6, 54.6, {"s": False}), ("totem-1", 49.6, 70.2), ("totem-2", 55, 70.2), ("utensilio-15", 50, 80.4, {"s": False}), ("utensilio-13", 50.6, 80.8, {"s": False}), ("pessoal-5", 53.6, 75.4, {"s": False}), ("pessoal-13", 54.2, 79.2, {"s": False}), ("pessoal-9", 49.4, 66, {"s": False}), ("rocha-2", 60.4, 55.6), ("rocha-3", 46.6, 58.9), ("cerimonia-0", 56.6, 60.4), ("nat-margem0", 49.2, 74.3, {"s": False}), ("nat-margem2", 55.4, 74.4, {"s": False}), ("rocha-1", 47.4, 71.4, {"e": .5}), ("rocha-3", 58, 71.8, {"e": .5})])
for x, dy in ((57, 66.4), (47.6, 54.6)): ELI.extend([[round(x * G) - 52, round(dy * G) - 6, 14, 7], [round(x * G) + 52, round(dy * G) - 6, 14, 7]])
lista([("cerimonia-2", 28, 81.6), ("flores-1", 26.4, 82.6), ("flores-1", 29.6, 82.4), ("flores-8", 25.6, 84.6), ("flores-1", 30.4, 85), ("flores-12", 27, 85.4), ("nat-bananeira1", 24.2, 81.2), ("rocha-2", 12, 71.2), ("tronco-2", 10.8, 73.8)])
# ── Aldeia das Cinzas ──
casa("oca-fogo-0", 89.4, 58.2, 116, 214, "i_fogo"); casa("oca-queimada-0", 77.2, 57, 0, 0, e=1.1); casa("oca-queimada-1", 94.6, 64, 0, 0, e=1.15); casa("oca-queimada-2", 76, 66.6, 0, 0, e=1.15); casa("oca-queimada-3", 86.4, 69.6, 0, 0, e=1.1); casa("oca-mediaa-0", 82.6, 55.2, 0, 0); casa("oca-ruina-1", 95.4, 55.6, 0, 0); casa("oca-ruina-3", 72, 63.4, 0, 0)
lista([("totem-1", 79.6, 61.4), ("movel-5", 83.2, 61.2), ("movel-1", 81.4, 62.2), ("movel2-6", 90.6, 66.6), ("utensilio-3", 87.2, 62.8, {"s": False}), ("utensilio-15", 86, 64.2, {"s": False}), ("pessoal-20", 79.6, 64.4, {"s": False}), ("pessoal-12", 81.4, 65.2, {"s": False}), ("pessoal-12", 91.8, 60.2, {"s": False}), ("pessoal-10", 84.8, 66.4, {"s": False}), ("utensilio-22", 77.6, 60, {"s": False}), ("cerca-0", 71, 57.2), ("cerca-2", 73.6, 56.4), ("cerca-1", 98, 60), ("cerca-3", 97, 67.4), ("movel2-5", 93.4, 58.6), ("canoa", 80.4, 69.2), ("utensilio-9", 88, 66.2)])
for q in ((75.4, 60.9), (92.4, 68), (80.2, 67.6), (96.6, 58)): tronco_(f"arv-queimada-{rnd.randint(0, 3)}", *q)
for q in ((81, 54.6, 1.5), (84.4, 54.9, 1.3), (82.7, 53.2, 1.6), (77.4, 55.6, 1.2), (94.8, 62.6, 1.3), (76.4, 65.2, 1.1), (92.8, 63.9, .9), (87, 68.4, 1), (98.4, 63.2, 1.2), (72.6, 67.4, 1), (90.6, 70, 1.1)): fogo(*q)
POI["barreira"] = [[round(x * G), round(y * G), e] for x, y, e in ((82.8, 50.8, 1.3), (83.7, 50.6, 1.5), (84.6, 50.7, 1.35), (85.5, 50.9, 1.25), (82, 51.2, 1.1), (86.3, 51.3, 1.1))]; POI["portaFogo"] = [[round(x * G), round(y * G), e] for x, y, e in ((88.6, 58.9, 1.1), (89.4, 59.1, 1.25), (90.2, 58.9, 1.1))]
# ── Santuário das Águas ──
casa("oca-paje-0", 36.6, 36.4, 104, 231, "i_paje"); casa("gruta-0", 37, 24.2, 106, 150, "i_gruta")
tronco_("gigantea-0", 9.6, 33.4); tronco_("gigante2-0", 40, 32.6); tronco_("gigantea-0", 13, 40.4, fl=1); tronco_("arv-ipe-3", 30.4, 41); tronco_("arv-ipe-0", 7.8, 25.6)
lista([("cerimonia-3", 15.6, 34.6), ("cerimonia-1", 12, 26.8), ("cerimonia-0", 33.6, 32.4), ("cerimonia-2", 20.4, 37.6), ("totem-2", 17.8, 35.4), ("totem-2", 13.4, 35.4), ("totem-0", 34.2, 38.4), ("movel-6", 39.2, 38), ("utensilio-14", 34, 36.9), ("utensilio-9", 39.8, 36.4), ("rocha-0", 14, 22.8), ("rocha-1", 34.2, 27), ("rocha-2", 11.4, 29.6, {"e": .6}), ("rocha-3", 28.6, 36.4, {"e": .6}), ("tronco-3", 24.4, 40.4), ("raiz-1", 18.6, 41, {"s": False}), ("cerimonia-3", 24, 29.7, {"e": .62}), ("flores-1", 22.6, 30.1), ("flores-14", 25.4, 30.2), ("movel-1", 37.6, 38.8)])
for n, x, y in (("nat-vitoria0", 18.6, 22.6), ("nat-vitoria1", 16.2, 27.6), ("nat-vitoria2", 29.4, 24.6), ("nat-vitoria3", 31.4, 27.4), ("nat-vitoria1", 20.4, 28.6), ("nat-vitoria0", 27.6, 28), ("nat-vitoria2", 14.8, 24), ("nat-vitoria3", 22, 21.8)): pos(n, x, y, s=False, sm=0, f=0, dp=.9)
for n, x, y, e in (("rocha-0", 20.2, 20, .62), ("rocha-1", 27.4, 19.9, .6), ("rocha-3", 33, 29.2, .5), ("rocha-2", 36.6, 31.9, .45), ("rocha-0", 41.6, 47.6, .5), ("rocha-1", 42.9, 60, .5), ("rocha-2", 63.4, 73.4, .5), ("rocha-3", 74.4, 76.7, .55), ("rocha-0", 89.6, 78.4, .5)): pos(n, x, y, s=False, e=e, f=0)
for x, y in ((19.4, 20.6), (31.6, 21.6), (13.6, 28.6), (35, 29.2), (17, 31.6), (28.8, 31.9)): pos(rnd.choice(["nat-margem0", "nat-margem2", "nat-margem1"]), x, y, s=False, f=0)
PONTE[round(30.4 * G):round(34 * G), round(23.4 * G):round(24.6 * G)] = True; POI["regias"] = [[round(24 * G), round(y * G)] for y in (31.6, 32.4, 33.2, 34)]
# ── Mata Adoecida ──
casa("oca-olho-0", 89.4, 32.6, 122, 212, "i_olho"); casa("gruta-0", 59, 29.6, 106, 150, "i_gruta2")
for i, (x, y) in enumerate(((66.4, 29.6), (76.4, 29.4), (81.4, 33), (64.8, 37.6), (74.4, 40.6), (93.4, 38), (84, 39.4), (95.6, 31))): tronco_(f"retorcida-{i % 4}", x, y, s=(15, 7), fl=i % 2)
lista([("raiz-3", 72, 39.6, {"s": False}), ("raiz-0", 86.6, 28.6, {"s": False}), ("tronco-0", 69.6, 38.2), ("rocha-1", 80.4, 28.8), ("rocha-3", 63.6, 33.6), ("morta-4", 67.4, 35.2), ("morta-6", 75, 31), ("morta-6", 83.4, 36.6), ("morta-4", 91.4, 35.4), ("morta-12", 71, 28.6), ("totem-3", 86.6, 34.2), ("totem-3", 92.2, 34.2), ("utensilio-0", 70.2, 34.6, {"s": False}), ("pessoal-6", 87.6, 36, {"s": False}), ("canoa", 74.6, 38.9)])
for x, y in ((72, 39.6), (86.6, 28.6)): ELI.extend([[round(x * G) - 52, round(y * G) - 6, 14, 7], [round(x * G) + 52, round(y * G) - 6, 14, 7]])
POI["olhos"] = [[round(x * G), round(y * G)] for x, y in ((66.6, 33.4), (78, 30.6), (95.8, 34))]
lista([("cogumelo-15", 98.8, 46.2), ("cogumelo-16", 97.2, 47.2), ("cogumelo-15", 99.6, 47.4), ("flores-1", 97, 45.6), ("flores-12", 99.4, 45.4), ("cerimonia-0", 98.4, 45), ("cogumelo-17", 100, 46.6)])
# ── Domínio da Caipora ──
X, Y, w, h = pos("ancestral-0", 74, 10.6, s=False, f=0); SOL.append(("pol", [(X - 190, Y - 64), (X - 96, Y - 22), (X - 40, Y - 12), (X + 40, Y - 12), (X + 96, Y - 22), (X + 190, Y - 64), (X + 150, Y - 120), (X - 150, Y - 120)])); POI["arvore"] = [X, Y]
SOL.append(("ret", (58 * G, 3 * G, 32 * G, round(5.2 * G)))); lista([("raiz-3", 73.2, 22.4, {"s": False, "e": 1.1, "f": 0})]); ELI.extend([[round(73.2 * G) - 58, round(22.4 * G) - 6, 14, 8], [round(73.2 * G) + 58, round(22.4 * G) - 6, 14, 8]])
for n, x, y in (("raiz-0", 62.4, 12.6), ("raiz-2", 86, 12.4), ("raiz-1", 63.6, 18.4), ("raiz-1", 84.8, 18.6)): pos(n, x, y, s=False, f=0); ELI.extend([[round(x * G) - 52, round(y * G) - 6, 14, 7], [round(x * G) + 52, round(y * G) - 6, 14, 7]])
for i, (x, y) in enumerate(((60.8, 15), (87.8, 15.4), (66.4, 21), (80.8, 21.2), (61.6, 9.8), (86.6, 9.6))): tronco_(f"retorcida-{i % 4}", x, y, s=(15, 7), fl=i % 2)
lista([("rocha-1", 65.6, 11), ("rocha-3", 83, 11.2), ("morta-4", 68.4, 19.8), ("morta-6", 79, 19.6), ("morta-11", 62.6, 16.4), ("morta-13", 86, 16.8)])
# ── cipós sobre as passagens e luzes naturais ──
for x, y in ((43.6, 36.2), (44.8, 36.4), (41, 81.6), (33.2, 83), (95, 50.6), (20.4, 79.6)): pos("cipo-0", x, y, s=False, sm=0, f=1)
for n, X, Y, *_ in list(O):
    if n in ("cogumelo-15", "cogumelo-16", "cogumelo-17"): LUZ.append([X, Y - 8, 60, 0x6ad8ff])
    elif n in ("morta-4", "morta-6"): LUZ.append([X, Y - 14, 66, 0xa060ff])
    elif n.startswith("cerimonia") and Y < PC: LUZ.append([X, Y - 40, 90, 0x9ce6a0])
# pontes (p216.428): tábuas com corrimão de corda e quatro mourões, só sobre a água; as deitadas têm o corrimão da frente por cima de quem passa
def _le(n, k=1.): q = np.array(Image.open(f"{D}/{n}.png").convert("RGBA")); q[q[..., 3] < 118] = 0; q[q[..., 3] > 0, 3] = 255; q[..., :3] = np.clip(q[..., :3] * np.array((k, k * .97, k * .93)), 0, 255).astype(np.uint8); return q
_h = _le("ponteh-0", .86); _f = np.zeros_like(_h); _f[68:123, :19] = _h[68:123, :19]; _f[68:123, 238:] = _h[68:123, 238:]
for x in (45, 76, 107, 148, 180, 212): _f[83:112, x - 3:x + 4] = _h[83:112, x - 3:x + 4]
_yc = np.interp(np.arange(256), (18, 45, 60, 76, 92, 107, 128, 148, 164, 180, 196, 212, 238), (84, 90, 93, 91, 94, 91, 94, 91, 94, 91, 93, 90, 84)).round().astype(int)
for x in range(16, 241): _f[_yc[x] - 2:_yc[x] + 3, x] = _h[_yc[x] - 2:_yc[x] + 3, x]
_corta = lambda q, a, b: np.concatenate([q[:, :a], q[:, b:]], 1); _h, _f = _corta(_h, 105, 176), _corta(_f, 105, 176); IMG["pontefrente-0"] = Image.fromarray(_f)
_o = _le("pontev-0", 1.12); _v = np.zeros_like(_o)
for y in range(_o.shape[0]):                                                  # o desenho abria embaixo: cada linha volta à mesma largura
    k = np.interp(y, (50, 205), (65, 77)) / 71; xs = np.arange(_o.shape[1]); s_ = np.round(72 + (xs - 72) * k).astype(int); ok = (s_ >= 0) & (s_ < _o.shape[1]); _v[y, xs[ok]] = _o[y, s_[ok]]
_v = np.concatenate([_v[:84], _v[154:]], 0)
for x, y, v in PT:
    X, Y = round(x * G), round(y * G); t = _v if v else _h; y0, x0 = (Y - t.shape[0] // 2, X - 72) if v else (Y - 85, X - t.shape[1] // 2); m = t[..., 3] > 0; h_, w_ = m.shape
    sb = np.zeros((h_ + 12, w_ + 12), bool); [np.logical_or(sb[k:k + h_, k // 2:k // 2 + w_], m, out=sb[k:k + h_, k // 2:k // 2 + w_]) for k in range(2, 12, 2)]; ag = AGV[y0:y0 + h_ + 12, x0:x0 + w_ + 12]; z = M[y0:y0 + h_ + 12, x0:x0 + w_ + 12]; q = sb & ag; z[q] = (z[q] * .58).astype(np.uint8)
    q = sb & ~ag; z[q] = (z[q] * .8).astype(np.uint8); M[y0:y0 + h_, x0:x0 + w_][m] = t[..., :3][m]; AGV[y0:y0 + h_, x0:x0 + w_][m] = False
    if not v: O.append(["pontefrente-0", X, Y + 59, 0, 0, Y + 34, 1])
for x, y, v in PT:                                                            # copa de árvore não cobre a ponte nem as cabeceiras
    for k in range(1, 8): reserva(x, y + (2 if v else .4) + k * .62, 1.7 if v else 2.9, .7)
    v and [reserva(x, y + k * .7, 2.2, .7) for k in range(-3, 4)]
# ── interiores ──
INT, SALAS, SALA_PISO = {}, {}, []; M[PC:] = (9, 11, 9); _yy, _xx = np.mgrid[0:PH - PC, 0:PW]; NP = low(5, 21, PH - PC); NG = low(34, 22, PH - PC)
PAR = {k: np.array(Image.open(f"{D}/parede-{k}.png").convert("RGB").crop((10, 10, 158, 110))) for k in range(4)}; PAR["rocha"] = _p[180:288, 134:270, :3].copy(); _r = PAR["rocha"]; _r[_r.sum(2) < 20] = (34, 28, 34)
PAR["queima"] = np.clip(PAR[1].mean(2, keepdims=True) * np.array((.5, .42, .4)), 0, 255).astype(np.uint8); PAR["olho"] = np.clip(PAR[0].mean(2, keepdims=True) * np.array((.62, .48, .76)), 0, 255).astype(np.uint8)
CHAO = {"terra": ((96, 68, 48), (116, 84, 58), (134, 100, 68)), "clara": ((118, 90, 62), (138, 108, 74), (156, 124, 86)), "cinza": ((44, 38, 38), (58, 50, 48), (76, 64, 58)), "podre": ((40, 30, 50), (54, 40, 66), (70, 52, 84)), "rocha": ((44, 46, 54), (58, 62, 70), (74, 80, 86))}
def sala(id_, nome, x, y, w, h, n=2.2, par=2, chao="terra", amb=.55, saida=True):  # planta arredondada: parede de palha acompanha a curva; piso começa 2 células abaixo de y
    SALAS[id_] = [nome, x, y, w, h, amb]; cx, rx, y0, y1 = (x + w / 2) * G, w * G / 2, (y + 2) * G, (y + h) * G; cy, ry = (y0 + y1) / 2, (y1 - y0) / 2; T = PAR[par]; th, tw = T.shape[:2]; arc = 0; Lm = []; ant = None
    for X in range(int(cx - rx) + 1, int(cx + rx)):
        s = max(0, 1 - (abs(X + .5 - cx) / rx) ** n) ** (1 / n); a, b = round(cy - ry * s), round(cy + ry * s); arc += 1 if ant is None else min(3.2, math.hypot(1, (a - ant) * .5)); ant = a; k = .46 + .54 * s; Hw = 92; c_ = T[np.linspace(0, th - 1, Hw).astype(int), int(arc) % tw].astype(np.float32); gr = np.linspace(.62, 1.02, Hw)[:, None]
        M[a - Hw:a, X] = np.clip(c_ * k * gr, 0, 255); M[a - Hw - 6:a - Hw, X] = (36, 26, 22); M[a - 3:a, X] = (38, 28, 24); yy = np.arange(a, b); t = CHAO[chao]; v = NG[yy - PC, X] * 1.8 + NP[yy - PC, X] * 1.1; M[a:b, X] = np.array(t)[np.clip(v, 0, 2.99).astype(int)]; M[a:a + 16, X] = (M[a:a + 16, X] * .66).astype(np.uint8)
        q = (74, 56, 38) if chao not in ("cinza", "podre", "rocha") else tuple(int(v * .7) for v in t[0]); M[b:b + 15, X] = q; M[b, X] = [min(255, int(v * 1.7)) for v in q]; M[b + 1:b + 13, X] = np.array(q) * (.78 + .5 * ((X * 7) % 5 == 0)); M[b + 13:b + 15, X] = (24, 18, 16); Lm.append((X, a, b))
    X0 = round(cx); yb = round(cy + ry)
    if saida: M[yb - 8:yb + 15, X0 - 26:X0 + 26] = np.array(CHAO["clara" if chao in ("terra", "clara") else chao][1]); M[yb - 26:yb - 4, X0 - 24:X0 + 24] = (150, 112, 66); M[yb - 24:yb - 6, X0 - 21:X0 + 21] = (178, 138, 84); M[yb - 24:yb - 6:4, X0 - 21:X0 + 21] = (150, 112, 66)
    def liv_(m, L=Lm, X0=X0, yb=yb):
        for X, a, b in L: m[a + 9:b - 3, X] = 1
        if saida: m[yb - 10:yb + 26, X0 - 24:X0 + 24] = 1
    SALA_PISO.append(liv_); INT[id_] = [X0, yb - 34, X0, yb - 2]; return lambda n_, a, b, **k: pos(n_, x + a, y + b, **k)
def esteira(x, y, w, h, c1=(172, 130, 78), c2=(146, 106, 62)):
    X, Y, X1, Y1 = (round(v * G) for v in (x, y, x + w, y + h)); q = ((_xx[Y - PC:Y1 - PC, X:X1] // 4 + _yy[Y - PC:Y1 - PC, X:X1] // 4) % 2)[..., None]; M[Y:Y1, X:X1] = np.where(q, np.array(c1), np.array(c2)); M[Y:Y + 2, X:X1] = np.array(c1) * 1.18; M[Y1 - 3:Y1, X:X1] = np.array(c2) * .6; M[Y:Y1, X:X + 2] = np.array(c2) * .8; M[Y:Y1, X1 - 2:X1] = np.array(c2) * .8; M[Y + 6:Y + 9, X + 5:X1 - 5] = (138, 52, 40); M[Y1 - 11:Y1 - 8, X + 5:X1 - 5] = (138, 52, 40)
def brasa(x, y): LUZ.append([round(x * G), round(y * G) - 10, 120, 0xffa050])
p = sala("i_pequena", "Oca da Rede", 2, 93, 8, 7, 2.2, 1); p("movel-0", 2, 3.8, e=1.05); esteira(5, 95.8, 2, 1); p("movel-5", 4.1, 5.4); p("utensilio-15", 6.6, 4.2); p("utensilio-3", 6.9, 5, s=False); p("pessoal-14", 5.4, 3.3, s=False); p("movel-3", 5, 2.8); p("utensilio-11", 2.4, 5.6); p("pessoal-9", 1.3, 4.9, s=False); p("utensilio-12", 6.2, 5.9, s=False); p("pessoal-2", 3.4, 2.8, s=False)
p = sala("i_familia", "Oca da Família", 13, 93, 12, 9, 2.4, 2); esteira(17.3, 97.7, 3.4, 1.8); p("movel-5", 6, 5.6); p("movel-0", 2.2, 4.4, e=1.05); p("movel-0", 2, 6.8, e=1.05); p("movel-0", 10, 4.4, e=1.05); p("movel-7", 9.8, 6.9); p("movel-2", 4.4, 2.9); p("movel2-6", 7.4, 2.8); p("movel-3", 6, 2.7); p("movel2-7", 8.6, 3.3); p("movel-1", 4.4, 7.3); p("pessoal-4", 7.7, 6.2, s=False); p("utensilio-5", 5, 6.6, s=False); p("utensilio-6", 6.9, 6.7, s=False); p("utensilio-17", 3.3, 3.3); p("utensilio-1", 8.8, 7.9); p("pessoal-13", 7.2, 8, s=False)
p = sala("i_maloca", "Maloca Grande", 28, 93, 18, 12, 3.6, 0); esteira(33, 97.4, 8, 1.4); esteira(33, 100.4, 8, 1.4)
for x in (4.6, 9, 13.4): p("movel2-3", x, 4.4, s=(12, 7)); p("movel2-3", x, 9.4, s=(12, 7)) if x != 9 else None
for y in (4.4, 6.6, 8.8, 10.6): p("movel-0", 1.9 if y < 10 else 2.6, y, e=1.05); p("movel-0", 16.1 if y < 10 else 15.4, y, e=1.05)
p("movel-5", 7, 7); p("movel-5", 11, 7); p("movel2-2", 9, 5.3); p("movel2-1", 6.6, 2.9); p("movel2-5", 11.6, 2.9); p("movel2-4", 8, 2.8); p("movel-2", 9.9, 2.8); p("movel-8", 5.2, 2.6); p("movel2-6", 12.9, 2.8); p("movel-1", 5.4, 7.2); p("movel2-8", 12.8, 7.2, fl=1); p("movel-1", 7.6, 10.4); p("movel-1", 10.8, 10.4, fl=1); p("movel2-0", 14, 10.9); p("utensilio-10", 6.4, 8.4, s=False); p("utensilio-16", 11.6, 8.5, s=False); p("utensilio-8", 8.4, 8.2, s=False); p("pessoal-8", 10, 5.8); p("pessoal-7", 8, 5.9, s=False); p("pessoal-0", 9, 3.4, s=False); p("utensilio-1", 4, 10.9); p("utensilio-2", 4.7, 11.1)
p = sala("i_paje", "Oca do Velho Pajé", 49, 93, 11, 9, 2, 3, "clara"); esteira(53, 98, 3, 1.8, (160, 84, 58), (128, 62, 46)); p("movel2-0", 5.5, 3.3); p("movel2-1", 3.1, 3.5); p("movel2-4", 7.8, 3.5); p("movel-6", 2, 5.2); p("movel2-3", 9.3, 5.2); p("movel-5", 5.5, 5.6); p("movel2-8", 2.6, 7.2); p("movel2-2", 8.4, 7.2); p("movel-8", 9.6, 6.4); p("utensilio-14", 4.3, 3.2); p("utensilio-23", 6.7, 3.2); p("pessoal-1", 5, 6.6, s=False); p("pessoal-6", 6.4, 6.8, s=False); p("pessoal-0", 5.5, 2.6, s=False); p("utensilio-21", 1.6, 6.2); p("cerimonia-0", 1.9, 4.2, e=.42)
p = sala("i_deposito", "Casa de Mantimentos", 63, 93, 9, 7, 5, 2, "clara"); [p(*q) for q in (("movel-2", 1.2, 2.9), ("movel-2", 2.7, 2.9), ("movel2-6", 4.1, 2.8), ("movel-3", 5.2, 2.7), ("movel-3", 5.8, 2.75), ("movel-3", 7.8, 2.8), ("movel2-6", 6.8, 2.8), ("utensilio-1", .9, 4.4), ("utensilio-1", 1.5, 4.5), ("utensilio-2", 1, 5.2), ("utensilio-0", 1.6, 5.3), ("utensilio-9", 7.9, 4.5), ("utensilio-9", 7.3, 4.7), ("utensilio-9", 7.7, 5.2), ("utensilio-13", 6.4, 5.9), ("utensilio-12", 2.7, 6), ("movel-8", 8, 6.1), ("utensilio-7", 5.6, 4.6), ("utensilio-10", 3.6, 4.2))]
p = sala("i_fogo", "Oca da Jaci", 75, 93, 11, 8, 2.3, "queima", "cinza"); p("movel-0", 2.2, 4.6, e=1.05); p("movel-7", 8.6, 3.5); p("movel2-7", 6, 2.9); p("entulho-0", 8.7, 6.7, s=(60, 12)); p("entulho-1", 3.6, 3.4, e=.8, s=(44, 10)); p("utensilio-3", 4.6, 5.4, s=False); p("pessoal-4", 5.2, 6.6, s=False); p("pessoal-20", 7.2, 6, s=False); p("utensilio-15", 1.8, 5.7); p("movel2-6", 7.3, 3); FOGO.append([round(78.6 * G), round(96.4 * G), .6]); FOGO.append([round(84.4 * G), round(98.6 * G), .8]); LUZ.append([round(84.4 * G), round(98 * G), 150, 0xff8a3a]); LUZ.append([round(78.6 * G), round(96 * G), 110, 0xff8a3a])
p = sala("i_potira", "Oca da Avó Potira", 89, 93, 10, 8, 2, 3); esteira(92.6, 97.4, 2.8, 1.5, (166, 92, 70), (132, 70, 54)); p("movel-0", 2, 4.7, e=1.05); p("movel-7", 7.9, 4.4); p("movel-6", 5, 2.9); p("movel-3", 3.4, 3.1); p("movel-8", 6.6, 3.1); p("movel-5", 5, 5.3); p("movel-4", 7.6, 6.2, s=False); p("utensilio-23", 2.4, 6.2); p("pessoal-5", 6.4, 5.8, s=False); p("pessoal-11", 3.6, 6.5, s=False)
p = sala("i_olho", "Oca do Olho", 2, 108, 13, 10, 2, "olho", "podre", .7); p("raiz-olho-0", 6.5, 3.8, e=1.15, s=(38, 14)); p("raiz-olho-2", 2.4, 5.6, s=(24, 9)); p("raiz-olho-2", 10.6, 5.6, s=(24, 9), fl=1); p("retorcida-1", 4.2, 3.7, e=.62, s=(12, 6)); p("retorcida-2", 9, 3.7, e=.62, s=(12, 6)); [p(n, x, y) for n, x, y in (("morta-4", 3.2, 7.4), ("morta-6", 9.8, 7.6), ("morta-15", 5.2, 3.2), ("morta-9", 7.9, 3.2), ("movel2-1", 2.9, 4.2), ("pessoal-6", 6, 6.4), ("movel-5", 6.5, 6.6))]; LUZ.append([round(8.5 * G), round(111 * G), 170, 0xa050ff])
p = sala("i_gruta", "Gruta das Águas", 19, 107, 17, 11, 2.3, "rocha", "rocha", .75); p("rocha-0", 3, 4.6); p("rocha-1", 14.2, 5); p("rocha-2", 6.4, 3.3, e=.7); p("rocha-3", 11.4, 3.3, e=.7); p("cerimonia-1", 8.5, 4.2); [p(n, x, y, s=False) for n, x, y in (("cogumelo-15", 4.4, 4.9), ("cogumelo-16", 5, 8.4), ("cogumelo-17", 12.6, 5.4), ("cogumelo-15", 13.4, 8.2), ("cogumelo-16", 7.2, 4.4), ("cogumelo-15", 10, 4.5), ("cogumelo-17", 2.6, 6.8), ("cogumelo-15", 14.8, 7))]; p("gruta-0", 14.6, 4.2, e=.62, s=(44, 14)); POI["grutaL"] = [round(33.6 * G), round(111.5 * G)]
INT["i_gruta2"] = [round(33.6 * G), round(112.1 * G), round(33.6 * G), round(130 * G)]
p = sala("i_pesca", "Oca dos Pescadores", 40, 108, 10, 8, 2.4, 1); p("movel-0", 2, 4.7, e=1.05); p("movel-0", 8, 4.7, e=1.05); p("jirau", 5, 3.2); p("canoa", 5.2, 6.2, e=.9); p("pessoal-22", 3.4, 3.1, s=False); p("movel2-5", 6.8, 3.3); p("utensilio-0", 3.6, 6.3); p("utensilio-15", 7.6, 6.2); p("pessoal-10", 6.4, 6.8, s=False); p("movel-3", 3, 3.6)
for n, X, Y, *_ in list(O):
    if n == "movel-5" and Y > PC and not (X < 15 * G and Y > 106 * G): LUZ.append([X, Y - 10, 130, 0xffa050])
    elif n in ("cogumelo-15", "cogumelo-16", "cogumelo-17") and Y > PC: LUZ.append([X, Y - 8, 84, 0x6ad8ff])
