# Interiores e telhados de Port-Séverin (executado por build_severin.py, com as mesmas funções e peças). Fica à direita da cidade, x a partir de 3072.
XI, LW, LH = 3072, 2048, 3072; MI = np.zeros((LH, LW, 3)); MI[:] = (9, 8, 13); SALA = {}; OI, SI, LI = [], [], []
w1, w2, w3, w5 = [np.array(Image.open(PA + f).convert("RGB")).astype(float) for f in ("Auto-tile-A4-Walls-1.png", "Auto-tile-A4-walls-2.png", "Auto-tile-A4-walls-3.png", "Auto-tile-A4-walls-5.png")]
cor = lambda a, s, m: (a.mean(2, keepdims=True) + (a - a.mean(2, keepdims=True)) * s) * np.array(m)
PAR = {"reboco": cor(np.concatenate([w2[144:240, 582:630], w2[144:240, 582:630][:, ::-1]], 1), .8, (.78, .72, .66)), "pedra": cor(w5[624:720, 672:768] if 0 else w2[144:240, 288:384], .45, (.72, .74, .80)), "painel": cor(w3[624:720, 672:768], .8, (.72, .62, .58)), "tabua": cor(w1[48:144, 192:288], .7, (.52, .47, .50)), "ocre": cor(w3[624:720, 576:672], .8, (.80, .70, .60))}
a2f = a2.astype(float); mi = lambda a, n=2: np.tile(a[24:72, 24:72], (n, n, 1))      # só o miolo do ladrilho: as bordas escuras do conjunto marcavam uma grade
LJ2 = costura(liso(laj, 30), 1152, 1152, 56, 18, 31); g_ = LJ2.mean(2, keepdims=True); LJ2 = g_ + (LJ2 - g_) * .3
CHAO = {"tabua": cor(mi(a2f[48:144, 0:96]), .55, (.60, .52, .50)), "tabua2": cor(mi(a2f[48:144, 96:192]), .45, (.50, .42, .38)), "parque": cor(mi(a2f[48:144, 384:480]), .7, (1.0, .88, .84)), "laje": LJ2 * np.array((.52, .54, .64)), "pedra": LJ2 * np.array((.60, .63, .72)), "porao": cor(mi(w1[48:144, 192:288]), .5, (.62, .54, .56))}
# móveis e objetos de dentro
for n, t, x, y, w, h, k in (("cama1", 2, 0, 0, 2, 2, .34), ("camaF", 2, 2, 0, 2, 2, .34), ("camaV", 2, 8, 0, 2, 2, .34), ("camaQ", 2, 4, 2, 2, 2, .33), ("mesa1", 2, 0, 4, 2, 2, .33), ("mesaV", 2, 2, 4, 2, 2, .33), ("mesa2", 2, 2, 12, 2, 2, .36), ("potes", 2, 6, 4, 2, 2, .40), ("toneis", 2, 0, 6, 2, 2, .36), ("lareiraA", 2, 8, 10, 2, 2, .46), ("lareira0", 2, 12, 10, 2, 2, .46), ("caldA", 2, 9, 14, 1, 1, .40), ("cald0", 2, 11, 12, 1, 1, .38), ("cad1", 2, 7, 12, 1, 1, .36), ("cad2", 2, 8, 12, 1, 1, .36), ("cad3", 2, 6, 14, 1, 1, .36), ("banq", 2, 7, 14, 1, 1, .32), ("candel", 2, 4, 8, 1, 2, .32), ("velaM", 2, 6, 12, 1, 2, .32), ("biombo", 2, 6, 6, 2, 2, .36), ("baul", 2, 13, 15, 1, 1, .42), ("sacoE", 2, 14, 13, 1, 1, .32),
 ("prat1", 1, 6, 4, 2, 2, .46), ("prat2", 1, 8, 4, 2, 2, .46), ("prat3", 1, 10, 2, 2, 2, .46), ("prat4", 1, 6, 6, 2, 2, .46), ("prat5", 1, 8, 6, 2, 2, .46), ("ervas", 3, 3, 0, 1, 1, .26), ("ervas2", 3, 3, 1, 1, 1, .26), ("ossos", 1, 10, 12, 2, 2, .40), ("ossos2", 1, 4, 8, 2, 2, .40), ("caixC", 3, 6, 4, 2, 1, .44), ("caixD", 3, 2, 6, 2, 1, .44), ("caixE", 3, 10, 5, 2, 1, .44), ("caixF", 3, 4, 6, 1, 2, .44), ("caixG", 3, 10, 6, 1, 2, .44), ("escriv", 3, 10, 14, 2, 2, .36), ("arquivo", 4, 8, 10, 2, 2, .30), ("balan", 4, 10, 8, 2, 2, .20), ("sinoM", 3, 14, 11.0, 2, 1, .5), ("incens", 3, 6, 2, 1, 2, .30), ("barG", 4, 2, 0, 2, 2, .27), ("barS", 4, 4, 0, 2, 2, .27), ("jarro1", 4, 7, 2, 1, 1, .26), ("jarro2", 4, 10, 1, 1, 1, .26), ("cxR", 4, 12, 10, 2, 2, .28), ("cxS", 4, 8, 14, 1, 1, .0) if 0 else ("sacE", 4, 6, 1, 1, 1, .26)): peca(n, A(t, x, y, w, h, k))
for n, t, x, y, w, h, k in (("camaR", 5, 4, 6, 2, 2, .74), ("camaS", 5, 0, 14, 2, 2, .72), ("dossel", 5, 2, 0, 2, 3, .86), ("estLiv", 5, 2, 6, 2, 2, .92), ("estVas", 5, 0, 6, 2, 2, .92), ("armario", 5, 0, 4, 2, 2, .92), ("tapR", 5, 6, 12, 2, 2, 1.1), ("tapO", 5, 8, 12, 2, 2, 1.0), ("tapV", 5, 6, 14, 2, 2, 1.0), ("mesaB", 5, 10, 4, 2, 2, .85), ("trapos", 5, 12, 13, 1, 1, .6), ("saco5", 5, 4, 10, 2, 2, .66), ("rato3", 7, 10, 15, 1, 1, .45), ("lencB", 6, 12, 5, 1, 1, .6), ("bandeja", 6, 10, 8, 2, 1, .6), ("queijo", 6, 12, 9, 1, 1, .55), ("garrafas", 6, 6, 9, 2, 1, .45), ("lampP", 6, 10, 0, 1, 1.4, .8), ("palhaC", 6, 8, 14, 2, 2, .8), ("macaD", 6, 10, 5, 2, 1, .78)): IMG[n] = tom(B(t, x, y, w, h, k, 0), .86, (.97, .95, .97))
CHAM = {"lareiraA": (36, 200), "candel": (64, 150), "velaM": (42, 110), "mesaV": (46, 120), "caldA": (10, 110), "lampP": (20, 150)}
def sala(id_, x, y, w, h, par, chao, nome, luzes=1, porta=1, alt=96):
    t = np.tile(CHAO[chao], (h // CHAO[chao].shape[0] + 2, w // CHAO[chao].shape[1] + 2, 1)); px0, px1, py0, py1 = x + 16, x + w - 16, y + 24 + alt, y + h - 30; f = t[:py1 - py0, :px1 - px0].copy(); n = ru(30, *f.shape[:2]) * .22 + ru(9, *f.shape[:2]) * .10; f *= (1 + n)[..., None]; d = np.minimum(np.arange(f.shape[1]), np.arange(f.shape[1])[::-1]); f *= np.clip(.62 + d / 60, 0, 1)[None, :, None]; f[:26] *= np.linspace(.45, 1, 26)[:, None, None]; f[-16:] *= np.linspace(1, .7, 16)[:, None, None]; MI[py0:py1, px0:px1] = f
    p = np.tile(PAR[par], (1, w // PAR[par].shape[1] + 2, 1))[96 - alt if alt < 96 else 0:, :px1 - px0]; MI[py0 - alt:py0, px0:px1] = p[:alt]; MI[py0 - 3:py0, px0:px1] *= .4; MI[py0 - alt:py0 - alt + 12, px0:px1] *= np.linspace(.45, 1, 12)[:, None, None]
    cp = np.array((74, 58, 60) if par != "pedra" else (62, 64, 76), float)
    for a, b, c, e in ((y + 12, y + 24, x + 4, x + w - 4), (y + 12, y + h - 18, x + 4, x + 16), (y + 12, y + h - 18, x + w - 16, x + w - 4), (y + h - 30, y + h - 18, x + 4, x + w - 4)): MI[a:b, c:e] = cp; MI[a:a + 2, c:e] = cp * 1.45; MI[b - 2:b, c:e] = cp * .5; MI[a:b, c:c + 2] *= .7
    c = x + w // 2
    if porta: MI[y + h - 30:y + h - 4, c - 34:c + 34] = CHAO[chao][:26, :68] * np.linspace(.95, .35, 26)[:, None, None]; MI[y + h - 30:y + h - 4, c - 38:c - 34] = MI[y + h - 30:y + h - 4, c + 34:c + 38] = cp * 1.2
    SI.extend([[x, y, w, py0 - y + 2], [x, y, 18, h], [x + w - 18, y, 18, h], [x, y + h - 30, c - 34 - x, 40], [c + 34, y + h - 30, x + w - c - 34, 40], [c - 50, y + h - 2, 100, 20]] if porta else [[x, y, w, py0 - y + 2], [x, y, 18, h], [x + w - 18, y, 18, h], [x, y + h - 30, w, 40]])
    SALA[id_] = {"r": [XI + x, y, w, h], "ent": [XI + c, y + h - 34], "n": nome}; return x, y, py0
CI = {"tapR": None, "tapO": None, "tapV": None, "rato3": None, "trapos": None, "lencB": None, "ervas": None, "ervas2": None, "queijo": None, "garrafas": None, "balan": None, "bandeja": None, "lampP": None, "candel": (.6, 8), "velaM": (.6, 9)}
def pi(n, x, y, f=0, s=1):                                                      # posição do pé, em píxeis do bloco
    im = IMG[n]; OI.append([n, XI + round(x), round(y), f, 0]); c = CI.get(n, (.92, max(12, min(30, im.height // 4)))) 
    if s and c: w = im.width * c[0]; SI.append([round(x - w / 2), round(y - c[1]), round(w), round(c[1])])
    if n in CHAM: LI.append([XI + round(x), round(y - CHAM[n][0]), CHAM[n][1], 0xffa050])
def sobre(n, x, y, alvo): OI.append([n, XI + round(x), round(y), 0, 0]); OI[-1].append(alvo)        # objeto em cima de mesa: desenhado na profundidade da mesa
def chapa(n, x, y):                                                             # tapete e manchas: direto no piso
    im = np.array(IMG[n]); h, w = im.shape[:2]; x, y = round(x - w / 2), round(y - h); z = MI[y:y + h, x:x + w]; m = im[..., 3] > 0; z[m] = im[..., :3][m] * .9
# botica da Odile
x, y, p = sala("botica", 0, 0, 720, 500, "reboco", "tabua", ["Botica da Odile", "Odile's Apothecary"]); chapa("tapV", x + 360, y + 400)
for n, X in (("prat1", 90), ("prat3", 200), ("prat2", 310), ("lareiraA", 430), ("prat4", 545), ("prat5", 655 - 20)): pi(n, x + X, p + 26)
for n, X, Y in (("mesa2", 210, 290), ("mesaV", 400, 300), ("caldA", 500, 252), ("camaS", 80, 360), ("camaS", 80, 460), ("camaR", 630, 330), ("camaR", 630, 430), ("biombo", 180, 390), ("cad1", 150, 305), ("banq", 470, 310), ("velaM", 540, 420), ("barG", 40, 215), ("sacoE", 290, 440), ("jarro1", 320, 452)): pi(n, x + X, y + Y)
for n, X, Y, a in (("bandeja", 205, 262, 290), ("garrafas", 245, 250, 290)): sobre(n, x + X, y + Y, y + a)
# casa do padeiro: a família atrás do biombo
x, y, p = sala("padeiro", 768, 0, 600, 460, "reboco", "tabua2", ["Casa do Padeiro", "The Baker's House"]); chapa("tapO", x + 300, y + 360)
for n, X in (("lareira0", 120), ("potes", 240), ("estVas", 350), ("armario", 480)): pi(n, x + X, p + 24)
for n, X, Y in (("mesa1", 220, 300), ("sacosM", 60, 270), ("barS", 54, 330), ("barG", 54, 400), ("cad1", 160, 300), ("cad2", 285, 302), ("biombo", 430, 270), ("biombo", 520, 270), ("cama1", 540, 390), ("camaF", 460, 390), ("saco5", 120, 420)): pi(n, x + X, y + Y)
sobre("queijo", x + 210, y + 268, y + 300); LI.append([XI + x + 480, y + 300, 150, 0xffb060])
# casa da Colette
x, y, p = sala("colette", 1400, 0, 600, 460, "ocre", "tabua", ["Casa da Colette", "Colette's House"]); chapa("tapR", x + 300, y + 370)
for n, X in (("estLiv", 90), ("lareiraA", 250), ("potes", 390), ("estVas", 510)): pi(n, x + X, p + 24)
for n, X, Y in (("camaV", 70, 330), ("camaQ", 70, 430), ("mesa1", 430, 320), ("cad3", 370, 322), ("banq", 490, 326), ("baul", 150, 420), ("velaM", 540, 430), ("barrilB", 560, 250)): pi(n, x + X, y + Y)
sobre("trapos", x + 440, y + 290, y + 320)
# casa do Vasseur
x, y, p = sala("solar", 0, 560, 760, 500, "painel", "parque", ["Casa do Vasseur", "Vasseur's House"]); chapa("tapR", x + 380, y + 400); chapa("tapR", x + 180, y + 420)
for n, X in (("armario", 80), ("estLiv", 190), ("estLiv", 300), ("lareiraA", 430), ("estVas", 560)): pi(n, x + X, p + 24)
for n, X, Y in (("dossel", 680, 290), ("escriv", 220, 330), ("cad1", 220, 352), ("candel", 130, 330), ("candel", 500, 330), ("mesa2", 420, 340), ("cad2", 360, 342), ("baul", 700, 420), ("cxR", 60, 420), ("arquivo", 620, 440), ("velaM", 320, 440)): pi(n, x + X, y + Y)
sobre("balan", x + 245, y + 302, y + 330); sobre("garrafas", x + 420, y + 302, y + 340)
# cripta
x, y, p = sala("cripta", 832, 560, 1180, 680, "pedra", "laje", ["Cripta da Colina", "The Hill Crypt"])
for i in range(6): pi("caixF" if i % 3 else "caixG", x + 110 + i * 192, p + 30)
for j, Y in enumerate((300, 430, 560)):
    for i, X in enumerate((170, 400, 780, 1010)): pi(("caixC", "caixD", "caixE", "caixC")[(i + j) % 4], x + X, y + Y, i % 2)
for X, Y in ((90, 210), (1090, 210), (590, 210), (290, 480), (890, 480)): pi("candel", x + X, y + Y)
for n, X, Y in (("ossos", 80, 350), ("ossos2", 1090, 400), ("ossos", 1090, 620), ("coluna", 290, 350), ("coluna", 890, 350), ("ossos2", 90, 620)): pi(n, x + X, y + Y)
# porão do navio
x, y, p = sala("porao", 0, 1120 + 160, 1000, 520, "tabua", "porao", ["Porão do Navio", "The Ship's Hold"])
for X in (70, 260, 740, 930): MI[p - 96:p + 2, x + X - 9:x + X + 9] = np.array((84, 64, 60)); MI[p - 96:p + 2, x + X - 9:x + X - 7] = MI[p - 96:p + 2, x + X + 7:x + X + 9] = (26, 18, 24); MI[p - 96:p + 2, x + X - 7:x + X - 3] *= 1.3
for n, X, Y in (("caixas", 90, 220), ("caixas2", 200, 216), ("nv_barrels", 320, 200), ("toneis", 430, 214), ("toneis", 520, 214), ("cxR", 620, 206), ("caixaG", 690, 210), ("caixas", 860, 222), ("nv_crates", 940, 220), ("caixao1", 130, 330), ("caixao1", 130, 380), ("caixao2", 130, 430), ("sacosM", 260, 430), ("caixas2", 840, 420), ("barG", 930, 350), ("barS", 930, 410), ("palhaC", 620, 350), ("nv_cannon", 380, 440), ("corda", 740, 300)): pi(n, x + X, y + Y)
for X in (260, 740): pi("lampP", x + X, p - 20, 0, 0)
LI += [[XI + x + 620, y + 320, 210, 0xffb060]]
# torre do sino: o alto, com o sino negro
x, y, p = sala("torre", 1088, 1280, 760, 600, "pedra", "pedra", ["Torre do Sino", "The Bell Tower"]); im = tom(IMG["sinoM"].resize((IMG["sinoM"].width, IMG["sinoM"].height), 0), .1, (.42, .42, .52)); s_ = A(3, 15, 11, 1, 1, 1.0); s_ = tom(epx(s_), .15, (.44, .44, .54)); IMG["sino"] = esc(s_, .46)
for X in (250, 510): pi("coluna", x + X, y + 330)
OI.append(["sino", XI + x + 380, y + 326, 0, 0]); SI.append([x + 330, y + 316, 100, 16]); tr_ = np.zeros((26, 320, 4), np.uint8); tr_[1:25] = (84, 64, 58, 255); tr_[1:6] = (116, 90, 76, 255); tr_[20:25] = (52, 38, 40, 255); tr_[0] = tr_[25] = (22, 16, 22, 255); tr_[:, 0:2] = tr_[:, -2:] = (22, 16, 22, 255); IMG["trave"] = Image.fromarray(tr_); OI.append(["trave", XI + x + 380, y + 236, 0, 0, y + 331])
for X, Y in ((90, 240), (670, 240), (90, 500), (670, 500)): pi("candel", x + X, y + Y)
for n, X, Y in (("cxR", 120, 330), ("corda", 200, 470), ("caixaC", 650, 360), ("barrilX", 60, 420), ("rato3", 560, 480)): pi(n, x + X, y + Y)
LI.append([XI + x + 380, y + 440, 210, 0x6a80c0])
# telhados: três fileiras de telhados ligadas por tábuas, com a rua lá embaixo
TX, TY = 0, 1920; rua_ = CAL[500:500 + 1152, 300:300 + 2048] * .17; MI[TY:TY + 1152] = rua_ * np.array((.8, .9, 1.25)); c3f = c3.astype(float); CASC = {"r": cor(costura(c3f[262:300, 302:346], 480, 700, 34, 10, 5), .62, (.66, .60, .66)), "a": cor(costura(c3f[262:300, 302:346], 480, 700, 34, 10, 9), .06, (.62, .70, .90)), "m": cor(costura(c3f[262:300, 302:346], 480, 700, 34, 10, 13), .30, (.66, .64, .62))}
TEL = [("r", 60, 90, 560, 250), ("a", 740, 60, 520, 270), ("m", 1380, 100, 600, 240), ("m", 120, 470, 480, 250), ("r", 730, 450, 600, 260), ("a", 1450, 480, 520, 240), ("a", 60, 840, 620, 230), ("m", 800, 830, 500, 240), ("r", 1420, 840, 560, 230)]; liv = np.zeros((1152, LW), bool)
for c, x, y, w, h in TEL:
    Y = TY + y; fa = np.tile(PAR["reboco"][:54], (1, w // PAR["reboco"].shape[1] + 2, 1))[:, :w - 24] * np.linspace(.62, .22, 54)[:, None, None]; MI[Y + h:Y + h + 54, x + 12:x + w - 12] = fa; MI[Y + h:Y + h + 8, x + 12:x + w - 12] *= .4
    for k in range(1, w // 110): a = x + k * 110 - 12; MI[Y + h + 16:Y + h + 42, a:a + 22] = (255 * .55, 190 * .5, 90 * .5) if (k * 7 + x) % 3 == 0 else (16, 14, 24); MI[Y + h + 16:Y + h + 42, a + 10:a + 12] = (40, 28, 30)
    t = CASC[c][40:40 + h, :w].copy(); m_ = h * .42; yy_ = np.arange(h); sh = np.where(yy_ < m_, .74 + .18 * yy_ / m_, 1.12 - .30 * (yy_ - m_) / (h - m_)); t *= sh[:, None, None]; MI[Y:Y + h, x:x + w] = t; r_ = Y + round(m_); MI[r_ - 6:r_ + 6, x:x + w] = t[20:32] * .9; MI[r_ - 7, x:x + w] = (28, 20, 28); MI[r_ + 6, x:x + w] = (28, 20, 28); MI[r_ - 5:r_ - 3, x:x + w] *= 1.5; MI[r_ - 6:r_ + 6, x::22] *= .55
    MI[Y + h - 7:Y + h, x:x + w] *= .6; MI[Y + h - 1:Y + h + 1, x:x + w] = (18, 13, 20); MI[Y:Y + 2, x:x + w] = (18, 13, 20); MI[Y:Y + h, x:x + 2] = MI[Y:Y + h, x + w - 2:x + w] = (18, 13, 20); MI[Y + 2:Y + 5, x + 2:x + w - 2] *= 1.3; liv[y + 6:y + h - 8, x + 8:x + w - 8] = True
ta = np.array(Image.open(PA + "Auto-tile-A4-Walls-1.png").convert("RGB")).astype(float)
def tabuao(x, y, w, h, v):                                                      # prancha entre telhados
    Y = TY + y; t = np.tile(cor(ta[48:144, 96:192] if v else ta[48:144, 0:96], .6, (.66, .58, .58)), (h // 96 + 2, w // 96 + 2, 1))[:h, :w]; MI[Y + 10:Y + h + 10, x + 8:x + w + 8] *= .5; MI[Y:Y + h, x:x + w] = t; MI[Y:Y + 2, x:x + w] = MI[Y + h - 2:Y + h, x:x + w] = (24, 17, 22); MI[Y:Y + h, x:x + 2] = MI[Y:Y + h, x + w - 2:x + w] = (24, 17, 22); liv[max(0, y - 6):y + h + 6, x - 6 if not v else x + 3:x + w + 6 if not v else x + w - 3] = True
for q in ((606, 190, 148, 46, 0), (1246, 210, 148, 46, 0), (330, 326, 52, 158, 1), (1020, 318, 52, 146, 1), (1660, 326, 52, 168, 1), (586, 590, 158, 46, 0), (1316, 600, 148, 46, 0), (300, 706, 52, 148, 1), (1060, 698, 52, 146, 1), (1700, 706, 52, 148, 1), (666, 940, 148, 46, 0), (1286, 950, 148, 46, 0)): tabuao(*q)
ch = tom(epx(rec(abre(PB + "tile-B-01.png").crop((261, 125, 275, 153)), 0)), .7, (.84, .82, .90)); IMG["chamine"] = esc(ch, 1.0)
ja = np.zeros((44, 36, 4), np.uint8); ja[...] = (26, 19, 24, 255); ja[1:43, 1:35, :3] = (84, 62, 54); ja[1:3, 1:35, :3] = (116, 88, 72); ja[41:43, 1:35, :3] = (52, 38, 38); ja[4:40, 4:32, :3] = (26, 19, 24)   # claraboia pequena, de telhado: a janela de casa deitada parecia gigante
for a_, b_ in ((5, 5), (5, 19), (23, 5), (23, 19)):
    for i in range(16):
        for k_ in range(12): ja[a_ + i, b_ + k_, :3] = (150, 102, 56) if (i + k_) % 13 < 2 else tuple(round(v * (1 - i * .022)) for v in (126, 82, 46))
IMG["claraboia"] = Image.fromarray(ja)
for X, Y in ((150, 170), (540, 150), (820, 150), (1180, 160), (1450, 170), (190, 560), (1250, 540), (1540, 570), (1900, 560), (140, 920), (880, 910), (1500, 920), (1900, 910)): pi("chamine", X, TY + Y)
for X, Y in ((400, 300), (930, 290), (1750, 300), (460, 680), (900, 670), (1650, 690), (440, 1040), (1100, 1040), (1640, 1040)): chapa("claraboia", X, TY + Y); LI.append([XI + X, TY + Y - 20, 74, 0xe09848])
vr = Image.new("RGBA", (220, 74)); va = np.array(vr)
for px in (2, 212): va[4:74, px:px + 6] = (96, 72, 60, 255); va[4:74, px + 4:px + 6] = (58, 42, 42, 255); va[4:74, px - 1 if px else px] = (24, 17, 22, 255); va[4:74, px + 6 if px < 212 else px + 5] = (24, 17, 22, 255)
for i in range(8, 212): va[round(10 + 9 * math.sin((i - 8) / 204 * math.pi)), i] = (150, 136, 120, 255)
for a, w, h, c in ((26, 34, 40, (150, 146, 150)), (70, 26, 34, (92, 110, 140)), (106, 38, 44, (146, 92, 88)), (154, 30, 36, (128, 134, 110))):
    for i in range(w): y0 = round(10 + 9 * math.sin((a + i - 8) / 204 * math.pi)) + 1; o_ = round(2 * math.sin(i * .5)); va[y0:y0 + h + o_, a + i] = (*[int(v * (.82 + .18 * math.cos(i * .55))) for v in c], 255); va[y0 + h + o_ - 1, a + i] = (26, 20, 28, 255); (i in (0, w - 1)) and va.__setitem__((slice(y0, y0 + h + o_), a + i), (26, 20, 28, 255))
IMG["varal"] = Image.fromarray(va)
for X, Y in ((320, 150), (1010, 140), (1680, 160), (380, 540), (1060, 520), (1750, 540), (330, 900), (1140, 890), (1700, 900)): OI.append(["varal", XI + X, TY + Y, 0, 1]); SI.extend([[X - 108, TY + Y - 7, 9, 7], [X + 100, TY + Y - 7, 9, 7]])
pi("lanterna", 1310, TY + 640)                                                 # em cima do telhado só o que é de telhado: chaminé, varal e lampião
def escada_(h, apoio=1):                                                       # escada de mão encostada: dois varões e degraus, com luz da esquerda
    e = np.zeros((h, 34, 4), np.uint8)
    for y in range(9, h - 4, 11): e[y:y + 5, 5:29] = (122, 90, 66, 255); e[y, 5:29] = (154, 118, 86, 255); e[y + 4, 5:29] = (30, 21, 26, 255)
    for x in (1, 26): e[0:h, x:x + 7] = (30, 21, 26, 255); e[1:h - 1, x + 1:x + 6] = (106, 78, 60, 255); e[1:h - 1, x + 1:x + 3] = (146, 110, 80, 255)
    return Image.fromarray(e)
IMG["escadaT"] = escada_(122); IMG["escadaR"] = escada_(136); EX, EY = 130, 1070
MI[TY + EY - 34:TY + EY - 8, EX - 34:EX + 34] *= .55; t_ = np.tile(cor(ta[48:144, 0:96], .6, (.74, .64, .60)), (1, 1, 1))[:24, :64]; MI[TY + EY - 36:TY + EY - 12, EX - 32:EX + 32] = t_; MI[TY + EY - 36:TY + EY - 35, EX - 32:EX + 32] = MI[TY + EY - 13:TY + EY - 12, EX - 32:EX + 32] = (24, 17, 22)   # estrado de tábuas no alto da escada
OI.append(["escadaT", XI + EX, TY + EY + 76, 0, 0, 1.2]); pi("lanterna", EX - 46, TY + EY - 14); LI.append([XI + EX - 46, TY + EY - 30, 190, 0xffc070])
IMG["torreB"] = tom(IMG["torre"].crop((34, 184, 122, 357)), .9, (.92, .92, .98)); pi("torreB", 1890, TY + 176)                        # a torre do sino encosta no último telhado: a porta é a saída
for X in (1832, 1948): pi("lanterna", X, TY + 190); LI.append([XI + X, TY + 172, 150, 0xffc070])
q8 = ~liv.reshape(144, 8, LW // 8, 8).any((1, 3)); q8 = ~nd.binary_closing(~q8, np.ones((1, 1)))
for j in range(144):                                                            # o vão entre telhados não se pisa: retângulos juntados por linha
    l_, k_ = nd.label(q8[j])
    for i in range(1, k_ + 1): a = np.nonzero(l_ == i)[0]; SI.append([int(a[0]) * 8, TY + j * 8, len(a) * 8, 8])
U = {}                                                                          # junta linhas iguais em blocos altos
for s_ in SI[:]:
    if s_[3] == 8 and s_[1] >= TY and s_[0] % 8 == 0 and s_[2] % 8 == 0: k = (s_[0], s_[2]); U.setdefault(k, []).append(s_); SI.remove(s_)
for (a, w), L_ in U.items():
    L_.sort(key=lambda s_: s_[1]); c = None
    for s_ in L_:
        if c and s_[1] == c[1] + c[3]: c[3] += 8
        else: c = [a, s_[1], w, 8]; SI.append(c)
SALA["telhados"] = {"r": [XI, TY, 2048, 1152], "ent": [XI + 130, TY + 1020], "sai": [XI + 1890, TY + 196], "n": ["Telhados", "The Rooftops"]}
so = np.zeros((LH, LW), np.uint8)
for o in OI:
    n, X, Y = o[0], o[1] - XI, o[2]
    if len(o) > 5 or n in ("lampP", "varal"): continue
    al = IMG[n].split()[3]; w, h = al.size; hb = max(2, round(h * .28)); al = al.resize((w, hb), 0); t = np.array(al.transform((w + round(hb * .8) + 2, hb), Image.AFFINE, (1, .8, -hb * .8, 0, 1, 0), 0)); x, y = round(X - w / 2), Y - hb; x0, y0, x1, y1 = max(0, x), max(0, y), min(LW, x + t.shape[1]), min(LH, y + hb); so[y0:y1, x0:x1] = np.maximum(so[y0:y1, x0:x1], t[y0 - y:y1 - y, x0 - x:x1 - x])
MI = np.clip(MI * (1 - nd.uniform_filter(so.astype(np.float32), 3) / 255 * .42)[..., None], 0, 255).astype(np.uint8)
bi = np.zeros((LH // 8, LW // 8), bool)
for x, y, w, h in SI: bi[max(0, y // 8):max(0, -(-(y + h) // 8)), max(0, x // 8):max(0, -(-(x + w) // 8))] = True
gi = nd.binary_dilation(bi, np.ones((2, 3))); li_, _ = nd.label(~gi)
for k, v in SALA.items(): x, y, w, h = v["r"]; z = li_[y // 8:(y + h) // 8, (x - XI) // 8:(x - XI + w) // 8]; e = li_[v["ent"][1] // 8 - 3, (v["ent"][0] - XI) // 8]; viz = np.unique(z[z > 0]); print("sala", k, "livre ligado:", int((z == e).sum()), "ilhas:", [int((z == i).sum()) for i in viz if i != e and (z == i).sum() > 12])
O += OI; SOL += [[x + XI, y, w, h] for x, y, w, h in SI]; LUZ += LI
