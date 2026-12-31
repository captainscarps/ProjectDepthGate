#!/usr/bin/env python3
"""Babilônia, norte: canal e oleiros (linhas 24 a 48), zigurate e jardins (0 a 24). Usa as peças e o chão de build_irkal.py e guarda tudo em /tmp/irk/norte.pkl,
que o build_irkal.py junta com o mercado. Uso: python3 -I scripts/build_irkal_norte.py && python3 -I scripts/build_irkal.py"""
import os, pickle, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F0 = os.path.join(R, "scripts/build_irkal.py"); src = open(F0, encoding="utf-8").read(); __file__ = F0
def trecho(a, b): return src[src.index(a) if a else 0:src.index(b)]
exec(trecho(None, "# ── cenário").replace("48, 44, 84, 48", "48, 44, 48, 0")); exec(trecho("# ── cenário", "# muralha e portão")); SOBE = 0
A = lambda n: P(n + "-0")
# ── peças do norte ──
zm, ze, zt = A("zigmuro"), A("escadaria"), A("zigtemplo"); peca("oficina", P("casa9-0")); peca("fornoG", P("forno9-2"), .92); peca("fornoG2", P("forno9-0"), .85); peca("descida", A("descportao"), .92)
for n, i, k in (("bote", 0, 1), ("boteV", 1, 1), ("barco", 2, 1.15), ("mourao", 3, .72), ("redes", 4, 1), ("cestos", 5, .8), ("secador", 7, 1), ("cegonha", 10, 1.1), ("juncos", 11, 1), ("lotus", 12, .8), ("farol0", 13, 1), ("farol1", 14, 1)): peca(n, P(f"lote5-{i}"), k)
for n, i, k in (("cipreste", 2, 1.2), ("roseira", 3, 1), ("parreira", 4, 1.1), ("oferendas", 7, .85), ("astros", 8, 1.15), ("armilar", 9, .8), ("colunaA", 11, 1.25), ("mushussu", 13, .95), ("incensoA", 14, .7), ("tabuleta", 15, .9), ("canteiro", 1, 1), ("hera", 0, 1)): peca(n, P(f"lote6-{i}"), k)
for n, i, k in (("esteiraT", 13, .8), ("azuis", 10, .9), ("pigmentos", 11, .95), ("barro", 12, 1), ("ervas", 14, 1.05), ("candelabro", 4, 1)): peca(n, P(f"lote9-{i}"), k)   # peças de frente, na mesma vista das casas
COL.update({"candelabro": (.35, 8), "bote": None, "boteV": None, "barco": None, "lotus": None, "cipreste": (.5, 14), "parreira": (.95, 8), "ervas": (.9, 24), "redes": (.95, 7), "cegonha": (.3, 10), "juncos": (.7, 12), "farol0": (.75, 22), "farol1": (.75, 22), "astros": (.9, 16), "colunaA": (.9, 14), "canteiro": (.9, 30), "hera": (.9, 30), "fornoG": (.92, 40), "fornoG2": (.92, 38), "mourao": (.5, 8)})
CAN = (29.0, 34.0)                                                              # canal: linhas da margem norte e da margem sul
ZIG = 16.0                                                                      # pé do zigurate
AVX = (19.95, 24.6)
_poe = poe
def poe(n, x, y, f=0, s=1, some=None):
    _poe(n, x, y, f, s, some)
    if n in ("oficina",): SOL.pop(); im = IMG[n]; SOL.append([round(x * G - im.width / 2) + 8, round(y * G - im.height * .62), im.width - 16, round(im.height * .62) - 4])
# ── margem norte: casas e rua do canal ──
FN = 26.5; YP = 99.0
for n, x in (("casaD", 2.6), ("casaA", 7.0), ("nobre2", 11.7), ("casaI", 15.1), ("casaB", 17.6), ("casaH", 26.9), ("escada", 30.3), ("casaC", 34.6), ("nobre", 39.2), ("casaE", 42.9)): poe(n, x, FN)
for x, y, r_ in ((2.6, 26.0, 120), (30, 26.1, 160), (39.2, 23.9, 95), (11.7, 23.9, 95)): luz(x, y, r_, 0xffa050)
for n, x, y in (("vasoP", 5.0, 26.9), ("banco", 8.6, 26.95), ("anforas", 9.5, 27.0), ("papiro", 13.5, 26.85), ("cestos", 16.4, 27.05), ("tapetes", 25.5, 27.05), ("sacos", 32.6, 26.95), ("peixes", 36.7, 27.1), ("j30", 37.7, 27.0), ("vasoP", 41.2, 26.9), ("j12", 0.6, 26.9), ("gato", 14.1, 27.2)): poe(n, x, y)
for x, f in ((4.2, 0), (13.2, 1), (31.4, 0), (40.6, 1)): poste(x, 28.45, f)
# ── canal: faróis, barcos e juncos ──
FAROL = [(9.0, 28.6), (35.4, 28.6), (28.3, 35.25)]
for x, y in FAROL: poe("farol0", x, y)
for n, x, y, f in (("bote", 12.6, 31.6, 0), ("barco", 5.3, 33.2, 0), ("boteV", 31.0, 33.0, 1), ("barco", 39.4, 31.8, 1), ("bote", 26.9, 31.7, 1), ("lotus", 1.6, 32.7, 0), ("lotus", 17.6, 33.3, 1), ("lotus", 34.6, 32.4, 0), ("lotus", 43.0, 33.4, 0), ("lotus", 15.2, 31.5, 0)): poe(n, x, y, f, s=0)
for x, y in ((0.7, 34.2), (18.4, 34.15), (25.8, 34.2), (43.4, 34.15)): poe("juncos", x, y, s=0)
for x, y in ((6.7, 34.5), (30.0, 34.55), (14.1, 28.75), (37.9, 28.75)): poe("mourao", x, y)
# ── margem sul: oleiros a oeste, cais do Zamir a leste ──
FS = 40.4
for n, x in (("oficina", 4.1), ("casaH", 14.0), ("casaA", 17.35)): poe(n, x, FS)
poe("fornoG", 8.9, 40.1); luz(8.9, 39.5, 220, 0xff8a3a); poe("fornoG2", 11.3, 40.2, 1); luz(11.3, 39.7, 200, 0xff8a3a); luz(5.0, 39.6, 190, 0xffa050)
for n, x, y in (("secador", 7.45, 41.75), ("roda", 9.7, 42.1), ("barro", 11.4, 42.3), ("azuis", 14.9, 42.6), ("lenha", 10.1, 40.75), ("pigmentos", 13.0, 41.95), ("tijolos", 15.6, 41.3), ("cestos", 0.8, 41.2), ("carroca", 17.2, 43.3), ("cegonha", 3.0, 35.0), ("cocho", 4.6, 35.3), ("figueira", 16.0, 35.75), ("bancoP", 11.6, 35.35), ("escadote", 6.35, 40.55), ("caldeirao", 6.0, 43.3)): poe(n, x, y)
for n, x, y, f in (("oca", 40.6, 37.7, 0), ("redes", 36.4, 36.2, 0), ("redes", 33.6, 40.9, 0), ("cestos", 38.6, 36.4, 0), ("mesa", 31.4, 37.6, 0), ("banco", 30.3, 37.75, 0), ("banco", 32.5, 37.7, 0), ("carga", 42.6, 40.6, 0), ("anforas", 39.0, 38.0, 0), ("peixes", 35.6, 38.7, 0), ("caldeirao", 37.4, 40.3, 0), ("tamareira", 26.7, 41.4, 0), ("palma", 28.0, 41.0, 1), ("tamareira", 42.6, 36.0, 1), ("figueira", 31.5, 43.0, 0), ("bancoP", 29.7, 41.2, 0), ("romazeira", 35.8, 43.4, 0), ("cao", 39.2, 40.6, 0), ("pombos", 28.6, 38.6, 0), ("tamargaN", 0, 0, 0)):
    if n in IMG: poe(n, x, y, f)
luz(37.4, 40.0, 170); luz(40.6, 37.1, 130, 0xffa050)
for x, y, f in ((8.0, 35.4, 0), (18.7, 38.2, 1), (26.0, 38.0, 0), (34.5, 35.3, 1), (1.3, 42.2, 0), (40.9, 41.0, 1)): poste(x, y, f)
for y in (37.0, 42.0):
    for x in (19.45, 25.1): poe("azulB" if y < 40 else "rubroB", x, y)
for x in (19.5, 25.05): poe("pilar", x, 45.6); luz(x, 44.4, 245)
SOL += [[0, round((FN - 2.6) * G), round(19.3 * G), round(2.4 * G)], [round(25.3 * G), round((FN - 2.6) * G), PW - round(25.3 * G), round(2.4 * G)]]
SOL += [[0, round(CAN[0] * G) - 4, round(20.35 * G), round((CAN[1] - CAN[0]) * G) + 6], [round(24.2 * G), round(CAN[0] * G) - 4, PW - round(24.2 * G), round((CAN[1] - CAN[0]) * G) + 6]]
# ── praça do zigurate ──
for x in (18.2, 25.9): poe("colunaA", x, 21.9); poe("candelabro", x, 18.4); luz(x, 17.0, 210)
for x, f in ((17.3, 0), (26.7, 1)): poe("mushussu", x, 20.9, f)
fogo(18.9, 16.95); fogo(25.2, 16.95)
poe("descida", 13.4, 17.0); SOL.pop(); q = IMG["descida"]; SOL += [[round(13.4 * G - q.width / 2) + 4, round(17 * G) - 90, round(q.width / 2) - 38, 90], [round(13.4 * G) + 34, round(17 * G) - 90, round(q.width / 2) - 38, 90], [round(13.4 * G) - 34, round(17 * G) - 90, 68, 58]]
fogo(10.6, 17.5); fogo(16.2, 17.5)
poe("astros", 30.6, 16.9); poe("oferendas", 33.0, 17.0); poe("incensoA", 28.9, 16.9); luz(28.9, 16.4, 120)
# ── jardins: canteiros, ciprestes e roseiras dos dois lados ──
for lado in (0, 1):
    X = (lambda x: 44 - x) if lado else (lambda x: x)
    for n, x, y in (("cipreste", 1.0, 21.4), ("cipreste", 3.2, 20.2), ("roseira", 4.8, 19.6), ("roseira", 1.9, 18.6), ("ervas", 3.4, 18.3), ("parreira", 6.0, 17.4), ("romazeira", 8.0, 19.4), ("figueira", 6.4, 21.6), ("floreira", 9.4, 20.9), ("vasoP", 10.2, 18.8), ("tamareira", 1.1, 16.5), ("palma", 3.7, 15.4), ("ervas", 7.6, 16.4), ("roseira", 9.6, 15.9), ("cipreste", 5.4, 14.6), ("parreira", 2.4, 13.5), ("tamareira", 7.4, 13.6), ("roseira", 9.0, 12.9), ("figueira", 1.2, 11.6), ("palma", 4.3, 11.2), ("cipreste", 6.6, 10.8), ("romazeira", 8.9, 10.4), ("tamareira", 2.9, 9.0), ("cipreste", 5.2, 8.4), ("roseira", 7.5, 8.2), ("palma", 0.9, 7.6)): poe(n, X(x), y, lado)
    poste(X(4.6), 21.7, lado); poste(X(8.9), 17.6, 1 - lado); poste(X(3.0), 16.7, lado); poe("bancoP", X(8.0), 21.6)
poe("fonte", 8.6, 14.6); poe("fonte", 35.4, 14.6)
# muralha ao norte, atrás de tudo
mw, mh = IMG["muro"].size
SOL += [[0, 0, round(9.9 * G), round(6.5 * G)], [round(34.1 * G), 0, PW, round(6.5 * G)], [-20, 0, 24, PH], [PW - 6, 0, 24, PH]]
# ── chão ──
ch = trecho("# ── chão ──", "# oásis: a poça"); a_, b_ = ch.index("rua = "), ch.index("av = "); MASC = '''
rua = (np.abs(X_ - 22.27) + on * .8 < 2.6) | (np.abs(Y_ - 27.7 + n2 * .4) + on < 1.15) | (np.abs(Y_ - 35.1 + n2 * .3) + on < .95) | (np.abs(Y_ - 42.2 + n2 * .5) + on < 1.3) | ((np.abs(X_ - 22) + on < 9.6) & (Y_ > 16.4) & (Y_ < 23.6)) | (np.hypot(X_ - 33.5, (Y_ - 38.6) * 1.3) + on < 4.2) | ((np.abs(X_ - 6.6) + on * .7 < .9) & (Y_ > 11.5) & (Y_ < 22.5)) | ((np.abs(X_ - 37.4) + on * .7 < .9) & (Y_ > 11.5) & (Y_ < 22.5)) | ((np.abs(Y_ - 20.4) + on * .7 < .8) & (X_ < 43))
rua &= Y_ > 11
'''
ch = ch[:a_] + MASC.strip() + "\n" + ch[b_:]; ch = ch.replace('ma = (np.abs(xx - 22 * G) < 95) & (Y_ + on * 1.6 < 75.6)', 'ma = (((np.abs(xx - 22 * G) < 95) & (Y_ > 16.2)) | ((np.abs(X_ - 22) + on < 6.6) & (Y_ > 16.4) & (Y_ < 23.4)))').replace("& ~((np.abs(xx - 22 * G) > 50) & (n1 + n3 > .42))", "")
exec(ch)
# jardim: terra úmida e relva baixa do canteiro, com borda macia
jd = np.maximum(np.clip((10.9 - X_ + n2 * 1.2) * 1.4, 0, 1), np.clip((X_ - 33.1 + n2 * 1.2) * 1.4, 0, 1)) * np.clip((22.4 - Y_ + n1 * 1.2) * 1.6, 0, 1) * np.clip((Y_ - 6.2) * 2, 0, 1); gm = np.clip(.62 + n2 * 1.3 + n1 * .8, 0, 1) * jd * ~PV
r2 = np.random.default_rng(3); gr_ = nd.gaussian_filter(r2.random((hh, PW)), (.9, .5)); gr_ = (gr_ - gr_.min()) / np.ptp(gr_); verde = np.stack([58 + gr_ * 62, 84 + gr_ * 62, 40 + gr_ * 34], -1) * (1 + n3 * .35)[..., None]; M = M * (1 - gm[..., None] * .86) + verde * gm[..., None] * .86
for _ in range(520):                                                            # florzinhas e folhas
    x, y = r2.integers(4, PW - 6), r2.integers(6 * G, 22 * G)
    if gm[y, x] > .6: c = [(236, 214, 120), (232, 230, 220), (206, 92, 96), (150, 110, 190)][r2.integers(4)]; M[y:y + 2, x:x + 2] = c; M[y + 2, x:x + 2] *= .6
# ── canal ──
y0, y1 = round(CAN[0] * G), round(CAN[1] * G); cw = np.array(P("cais-0").convert("RGB")).astype(float); cw = np.concatenate([cw, cw[:, ::-1]], 1); cw = np.tile(cw, (1, PW // cw.shape[1] + 1, 1))[:, :PW]; ALT = 58
q = nd.zoom(r2.random(((y1 - y0) // 6 + 3, PW // 26 + 3)), (6, 26), order=3)[:y1 - y0, :PW]; q = (q - q.min()) / np.ptp(q); q2 = nd.zoom(r2.random(((y1 - y0) // 40 + 3, PW // 90 + 3)), (40, 90), order=3)[:y1 - y0, :PW]; prof = np.clip((np.arange(y1 - y0)[:, None] - ALT) / 60, 0, 1)
agua = np.stack([34 + q * 22 + q2 * 14 - prof * 8, 84 + q * 34 + q2 * 20 - prof * 14, 104 + q * 36 + q2 * 18 - prof * 10], -1); agua = np.where((q > .80)[..., None], agua * 1.22, agua)
M[y0:y1] = agua; M[y0:y0 + ALT] = cw[:ALT] * np.linspace(1, .62, ALT)[:, None, None]; M[y0 - 9:y0] = np.array((214, 190, 150)) * (1 + n1[y0 - 9:y0, :, None] * .2); M[y0 - 10] *= .6; M[y0 - 1] *= .62
for x in range(0, PW, 34): M[y0 - 9:y0 - 1, x + r2.integers(-5, 6)] *= .72
mol = round(ALT + 3); M[y0 + ALT - 12:y0 + ALT] *= np.array((.62, .78, .62)); M[y0 + ALT:y0 + mol] = (150, 176, 170); M[y1:y1 + 10] = np.array((220, 196, 156)) * (1 + n1[y1:y1 + 10, :, None] * .2); M[y1 - 1] *= .4; M[y1 - 5:y1 - 1] *= .7; M[y1 + 10] *= .62
for x in range(12, PW, 34): M[y1 + 1:y1 + 10, x + r2.integers(-5, 6)] *= .72
AG = np.zeros((hh, PW), bool); AG[y0 + mol:y1 - 1] = True
# ponte: dois vãos, tabuleiro da avenida e os parapeitos da peça
pt = np.array(A("ponte")); ph_, pw_ = pt.shape[:2]; par = 20; bx0, bx1 = round(22.27 * G) - 96, round(22.27 * G) + 96; by0, by1 = y0 - 14, y1 + 16; alt = by1 - by0
corpo = pt[:ph_ - 38]; fr = pt[ph_ - 38:]
def cola(img, x, y): h, w = img.shape[:2]; m = img[..., 3] > 0; M[y:y + h, x:x + w][m] = img[..., :3][m]; AG[y:y + h, x:x + w][m] = False
dk = corpo[:, par:pw_ - par]; dk = np.concatenate([dk, dk[:, ::-1], dk], 1); dk = np.concatenate([dk, dk[::-1]], 0)[:alt]; cola(dk[:, :bx1 - bx0], bx0, by0)
for x, b in ((bx0 - 10, corpo[:, :par]), (bx1 - 10, corpo[:, pw_ - par:])): b = np.concatenate([b[:-14], b[14:]], 0)[:alt - 24]; cola(b, x, by0)
f2 = np.concatenate([fr, fr], 1)[:, :bx1 - bx0 + 20]; cola(f2, bx0 - 10, by1 - 24); M[by1 + 14:by1 + 18, bx0 - 8:bx1 + 8] *= .7
SOL += [[bx0 - 12, by0, 20, alt], [bx1 - 8, by0, 20, alt]]
AG[y1 - 1:] = False
# ── zigurate assado no chão: três andares, escadaria e templo azul ──
zm_ = np.array(zm)
for i in range(6):                                                              # nichos rasos do mesmo tijolo: o desenho original parecia uma fila de portas
    x0 = round(11 + 57.3 * i); t = np.concatenate([zm_[90:111, 43:65, :3], zm_[46:, 43:65, :3]], 0)[:zm_.shape[0] - 47].astype(float); t = np.concatenate([t, t[:, ::-1]], 1)[:, :28] * .8; t[:, :4] *= .72; t[:, -1:] *= .8; t[:6] *= .8; zm_[42:42 + len(t), x0:x0 + 28, :3] = t; zm_[42:42 + len(t), x0:x0 + 28, 3] = 255
zw, zh = zm.width, zm.height
def muro(x0, x1, pe, k=1.0):
    n = x1 - x0; t = np.concatenate([zm_, zm_[:, ::-1]], 1); t = np.tile(t, (1, n // t.shape[1] + 2, 1)); c = (t.shape[1] - n) // 2 // (2 * zw) * 2 * zw; t = t[:, c:c + n]; m = t[..., 3] > 0; y = pe - zh; s = M[y:pe, x0:x1]; s[m] = (t[..., :3] * k)[m]
    M[y:pe, x0:x0 + 6] *= .7; M[y:pe, x1 - 6:x1] *= .7; M[y:pe, x0:x0 + 2] = (44, 26, 24); M[y:pe, x1 - 2:x1] = (44, 26, 24)
def deque(x0, x1, ya, yb):
    t = AR[ya:yb, x0:x1] * np.array((1.0, .95, .88)); M[ya:yb, x0:x1] = t
    for y in range(ya, yb, 20): M[y:y + 2, x0:x1] *= .86
    for j, y in enumerate(range(ya, yb, 20)):
        for x in range(x0 + (j % 2) * 26, x1, 52): M[y:y + 20, x:x + 2] *= .88
    M[ya:yb, x0:x0 + 5] *= .7; M[ya:yb, x1 - 5:x1] *= .7
def cola2(im, x, pe):  a = np.array(im); h, w = a.shape[:2]; y = pe - h; c = max(0, -y); a = a[c:]; m = a[..., 3] > 0; M[y + c:pe, x:x + w][m] = a[..., :3][m]
for i in range(9): cola3 = IMG['muro'] if i % 2 else fl(IMG['muro']); X0 = round(-1.0 * G + i * (mw - 6)); q = cola3.crop((max(0, -X0), 0, min(mw, PW - X0), mh)); q.width > 4 and cola2(q, max(0, X0), round(6.3 * G))
M[round(6.3 * G):round(6.3 * G) + 12] *= np.linspace(.6, .97, 12)[:, None, None]
CX = round(22 * G + 13); Z1, Z2, Z3 = round(ZIG * G), round(12.35 * G), round(7.75 * G); W1, W2, W3 = round(10.9 * G), round(7.6 * G), round(4.5 * G); a1 = Z1 - zh; a2 = Z2 - zh; a3 = Z3 - zh
muro(CX - W1, CX + W1, Z1); deque(CX - W1, CX + W1, Z2, a1); muro(CX - W2, CX + W2, Z2, .97); deque(CX - W2, CX + W2, Z3, a2); muro(CX - W3, CX + W3, Z3, .94); zt_ = np.array(zt); tw = zt.width; tp = a3 + 26; deque(CX - W3, CX + W3, tp - 30, a3)
cola2(zt, CX - tw // 2, Z3 + 23); q = np.array(ze); q[12:60, 18:154] = q[72:120, 18:154]; q[:, 18:154, :3] = np.clip(q[:, 18:154, :3] * np.array((1.04, .95, .82)), 0, 255); q[12:18, 18:154, :3] = (q[12:18, 18:154, :3] * 1.12).clip(0, 255); ze = Image.fromarray(q); cola2(ze, CX - ze.width // 2, Z1 + 26); ESC_T = Z1 + 26 - ze.height
for x in range(CX - W1, CX + W1): pass
M[Z1:Z1 + 10, CX - W1:CX + W1] *= np.linspace(.55, .95, 10)[:, None, None]
# colisão do zigurate: escadaria (entre os parapeitos) e terraço do segundo andar são livres
nz = len(SOL); ea, eb = CX - 66, CX + 66; T2a, T2b = a2 - 2, Z3 + 12
SOL += [[CX - W1, a1 - 10, W1 - 66, zh + 6], [eb, a1 - 10, W1 - 66, zh + 6], [CX - W1, a2 + 4, W1 - 66, a1 - a2 - 14], [eb, a2 + 4, W1 - 66, a1 - a2 - 14], [ea - 22, Z1 - 6, 22, 32], [eb, Z1 - 6, 22, 32], [CX - W1, 0, W1 - W2 + 8, a2 + 6], [CX + W2 - 8, 0, W1 - W2 + 8, a2 + 6], [CX - W2, 0, 2 * W2, Z3 + 8]]
SOL.append([round(9.9 * G), round(6.2 * G), CX - W1 - round(9.9 * G), 200]); SOL.append([CX + W1, round(6.2 * G), round(34.1 * G) - CX - W1, 200])
ZSOL = SOL[nz:]; del SOL[nz:]                                                     # sem sombra de colisão: só o pé de cada andar escurece
for z, w_ in ((Z2, W2), (Z3, W3)): M[z:z + 9, CX - w_:CX - 86] *= np.linspace(.62, .96, 9)[:, None, None]; M[z:z + 9, CX + 86:CX + w_] *= np.linspace(.62, .96, 9)[:, None, None]
for n, x, y in (("astros", 17.0, 8.75), ("armilar", 27.4, 9.15), ("tabuleta", 28.6, 8.95), ("candelabro", 19.6, 8.7), ("candelabro", 25.0, 8.7), ("incensoA", 16.0, 9.1)): poe(n, x, y, s=int(n != "incensoA"))
luz(19.6, 7.4, 170); luz(25.0, 7.4, 170); luz(22.27, 5.0, 260, 0xffb050)
for dx in (-77, 77):
    for y in (11.9, 14.3): luz((CX + dx) / G, y, 100, 0xffb060)
for i in range(6): im = IMG["esteiraT"]; cola2(im, round((1.75 + i % 3 * 1.18) * G), round((42.2 + i // 3 * .98) * G))   # tijolos secando: rentes ao chão, passa-se por cima
exec(trecho("# detalhes de uso", "for x, y in ((6, 67)").replace("cy = cy - SOBE if cy < 68 and cy != 60 else cy", "cy = cy")); palha = ((206, 172, 98), (186, 150, 84), (222, 192, 124))
for x, y in ((3, 42.6), (9, 41), (16, 42)): salpica(x, y, 1.2, .5, 120, palha, 4, 1)
salpica(8, 41.4, 3.5, .8, 260, ((168, 96, 66), (140, 78, 56), (190, 116, 82)), 3, 2); salpica(12.7, 41.4, .8, .3, 60, ((44, 86, 170), (180, 52, 48), (222, 170, 60)), 2, 2); salpica(34, 38.6, 3, 1.2, 160, ((120, 98, 74), (90, 110, 104)), 2, 1)
ch = trecho("# ── sombras", "# ── colisão"); exec(ch); SOL += ZSOL
# ── colisão ──
ch = trecho("# ── colisão", "V = np.zeros((hh, PW), bool)"); i0, i1 = ch.index("for nm, x, y in"), ch.index("print(nm"); ch = ch.replace("l[round((81 - Y0) * 6), 22 * 6]", "l[round(45 * 6), 22 * 6]"); i0, i1 = ch.index("for nm, x, y in"), ch.index("print(nm"); ch = ch[:i0] + 'for nm, x, y in (("ponte", 22.3, 31.5), ("rua do canal O", 2, 27.7), ("rua do canal L", 42, 27.7), ("oleiros", 10, 43), ("cais Zamir", 38, 39), ("cais O", 10, 35.3), ("praça", 22, 21), ("jardim O", 6.6, 16), ("jardim L", 37.4, 16), ("fundo jardim", 6.6, 12.2), ("escadaria", 22.3, 12), ("terraço", 25, 9.0), ("boca", 13.4, 17.4), ("jardim topo", 3.5, 7.6)): ' + ch[i1:]; exec(ch); exec(trecho("V = np.zeros((hh, PW), bool)", "# ── gente:").replace("V |= AG", "V |= AG; V[y0:y1] = True; V[:Z1 + 6, CX - W1 - 6:CX + W1 + 6] = True"))
GE = [["zamir", 33.2, 36.0, {"fala": 1}], ["ashan", 6.0, 41.9, {"fala": 1, "dir": 1}], ["arad", 26.3, 9.2, {"fala": 1, "dir": 1}]]
POI = {"porta_templo": [round(CX / G, 2), round((Z3 + 14) / G, 2)], "barqueiro": [33.2, 36.0], "farol": FAROL, "boca": [13.4, 17.35], "templo": [round(CX / G, 2), round((ESC_T + 40) / G, 2)], "terraco": [26.0, 9.2]}
pickle.dump({"O": O, "SOL": SOL, "LUZ": LUZ, "GE": GE, "POI": POI, "M": M, "AG": AG, "IMG": {k: v for k, v in IMG.items()}, "ANI": ANI, "H": H}, open("/tmp/irk/norte.pkl", "wb"), 4)
cp = Image.fromarray(M).convert("RGBA")
for n, X, Y, fp, sm in sorted(O, key=lambda q: q[2]): im = fl(IMG[n]) if fp else IMG[n]; x, y = round(X - im.width / 2), Y - im.height; cp.alpha_composite(im, (max(0, x), max(0, y)), (max(0, -x), max(0, -y))) if x < PW and y < hh and y + im.height > 0 else None
cp.convert("RGB").save(f"{PREV}/norte.png"); C_ = np.array(cp.convert("RGB")); bb = np.repeat(np.repeat(bl, Q, 0), Q, 1)[:hh, :PW]; C_[bb] = (C_[bb] * .55 + np.array((110, 0, 0))).astype(np.uint8); Image.fromarray(C_).save(f"{PREV}/norte-col.png")
