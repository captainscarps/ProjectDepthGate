#!/usr/bin/env python3
"""Mundo de baixo e interiores da Babilônia: três interiores, sete salas da descida e o salão da Rainha, todos com as mesmas paredes, piso e pilares,
mudando cor, luz e desafio. Fica à direita da cidade no mesmo mapa (x a partir de 2560). Guarda em /tmp/irk/fundo.pkl para o build_irkal.py."""
import os, pickle
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F0 = os.path.join(R, "scripts/build_irkal.py"); src = open(F0, encoding="utf-8").read(); __file__ = F0
exec(src[:src.index("# ── cenário")])
XI, LW, LH, ALT = 2560, 2048, 4032, 672; IMG, ANI, O, SOL, LUZ, SALA, AGUA = {}, {}, [], [], [], {}, []
rng = np.random.default_rng(21); M = np.zeros((LH, LW, 3)); M[:] = (7, 6, 12)
r = lambda s, h=LH, w=LW: nd.zoom(rng.random((h // s + 3, w // s + 3)), s, order=3)[:h, :w] - .5
A = lambda n: P(n + "-0"); parede = np.array(A("descmuro")); ph = parede.shape[0]; bs = np.array(Image.open(f"{D}/pisosalao-0.png").convert("RGB").resize((288, 288), Image.LANCZOS)).astype(float); bs = np.clip(bs - nd.gaussian_filter(bs, (40, 40, 0)) + bs.mean((0, 1)), 0, 255); bs = np.concatenate([bs, bs[:, ::-1]], 1); bs = np.concatenate([bs, bs[::-1]], 0)
peca("portaoN", A("descportao"), .92); peca("cela", A("cela")); peca("balanca", A("balanca"), .85)
for n, i, k in (("pilarN", 0, 1.15), ("toco", 1, 1), ("espelho", 2, 1), ("braseiroA", 3, 1), ("braseiro0", 4, 1), ("fonteV", 5, 1), ("estrela0", 6, .9), ("estrela1", 7, .9), ("roupas", 8, .85), ("ossos", 9, .8), ("juiz", 10, 1.15), ("almas", 11, .8), ("correntes", 12, 1.1), ("bauN", 13, .8), ("touroN", 14, 1), ("lapide", 15, .8)): peca(n, P(f"lote8-{i}"), k)
for n, i, k in (("balcao", 0, 1.1), ("tonel", 1, .9), ("estante", 2, 1), ("mesaR", 3, 1), ("fornoB", 4, .9), ("barris", 5, 1), ("cama", 6, 1), ("tornoG", 7, .85), ("estanteP", 8, 1), ("bancada", 9, 1), ("lamparinas", 10, 1.05), ("lamparinas0", 11, 1.05), ("estelaN", 12, 1), ("bacia", 13, .95), ("arca", 14, .75), ("biombo", 15, .9)): peca(n, P(f"lote7-{i}"), k)
for n, a, i, k in (("astros", 6, 8, 1.1), ("armilar", 6, 9, .8), ("candelabro", 6, 10, 1), ("colunaA", 6, 11, 1.25), ("incensoA", 6, 14, .7), ("tabuleta", 6, 15, .9), ("oferendas", 6, 7, .85), ("azuis", 5, 8, .8), ("pigmentos", 5, 9, .85), ("secador", 5, 7, .95), ("barro", 5, 15, .8)): peca(n, P(f"lote{a}-{i}"), k)
CO = {"pilarN": (.9, 20), "toco": (.9, 18), "espelho": (.85, 10), "braseiroA": (.6, 10), "braseiro0": (.6, 10), "fonteV": (.95, 34), "estrela0": (.8, 18), "estrela1": (.8, 18), "almas": None, "roupas": None, "juiz": (.9, 22), "correntes": None, "touroN": (.9, 26), "ossos": (.8, 14), "balcao": (.96, 34), "mesaR": (.6, 26), "cama": (.95, 34), "bacia": (.95, 26), "fornoB": (.9, 34), "balanca": (.62, 16)}
for n, i, k in (("balcaoF", 0, 1), ("baciaF", 1, 1), ("prat1", 2, .8), ("prat0", 3, .8), ("candeF", 4, 1), ("estelaF", 5, 1), ("tabulaF", 6, 1), ("tornoF", 7, 1), ("estanteF", 8, 1), ("mesaTrab", 9, 1), ("azuisF", 10, 1), ("pigmF", 11, 1), ("barroF", 12, 1), ("jarrasF", 15, 1)): peca(n, P(f"lote9-{i}"), k)
CO.update({"balcaoF": (.96, 24), "baciaF": (.95, 20), "prat1": None, "prat0": None, "candeF": (.35, 8), "mesaTrab": (.95, 18), "azuisF": (.95, 18), "pigmF": (.95, 18)})
def poe(n, x, y, f=0, s=1):                                                     # x, y em píxeis do bloco
    im = IMG[n]; O.append([n, round(XI + x), round(y), f, int(im.height > 62)]); c = CO.get(n, (.9, 14))
    if s and c: w = im.width * c[0]; SOL.append([round(XI + x - w / 2), round(y - c[1]), round(w), c[1]])
def luz(x, y, r_, c): LUZ.append([round(XI + x), round(y), r_, c])
def chao(x0, y0, w, h, mul, mask):                                              # laje escura com borda gasta e espessura visível; fora dela, o vazio
    t = np.tile(bs, (h // 576 + 1, w // 576 + 2, 1))[:h, (x0 // 7 + y0 // 5) % 400:][:, :w]; s = M[y0:y0 + h, x0:x0 + w]; g = nd.gaussian_filter(mask.astype(float), 26); t = t * np.array(mul) * (.55 + .55 * g)[..., None] * 1.25
    frente = nd.shift(mask, (26, 0), order=0, cval=False) & ~mask; pr = np.array((34, 30, 44)) * np.array(mul)
    s[frente] = pr * .9; gr = np.zeros(mask.shape); gr[:, ::46] = 1; s[frente & (gr > 0)] = pr * .5; s[mask] = t[mask]; b = mask & ~nd.binary_erosion(mask, iterations=2); s[b] = t[b] * 1.55; b2 = nd.binary_dilation(mask) & ~mask & ~frente; s[b2] = (3, 3, 7)
def muralha(x0, y1, w, mul=(1, 1, 1), abre=()):
    t = np.concatenate([parede, parede[:, ::-1]], 1); t = np.tile(t, (1, w // t.shape[1] + 1, 1))[:, :w]; m = t[..., 3] > 0; s = M[y1 - ph:y1, x0:x0 + w]; s[m] = (t[..., :3] * np.array(mul))[m]; M[y1:y1 + 16, x0:x0 + w] *= np.linspace(.45, .95, 16)[:, None, None]
def bordas(x0, y0, w, h, esp=40): SOL.extend([[XI + x0 - esp, y0, esp, h], [XI + x0 + w, y0, esp, h]])
C = 512                                                                         # centro de cada sala de 1024
TOM = [((.80, .95, 1.25), 0x7ab0ff), ((1.0, .82, 1.25), 0xb890ff), ((.78, 1.10, 1.05), 0x7affd0), ((1.25, 1.02, .78), 0xffc070), ((.78, .84, 1.35), 0x90a8ff), ((.95, .70, .66), 0xff8a5a), ((.92, 1.02, 1.12), 0xc0e8ff)]
def sala(i, col, lin):
    ox, oy = col * 1024, lin * ALT; mul, cor = TOM[i - 1]; h = ALT; yy, xx = np.mgrid[0:h, 0:1024]; n = r(24, h, 1024) * 16; m = (xx > 58 + n) & (xx < 966 + n) & (yy > 150) & (yy < 604 + n * .7); m |= (np.abs(xx - C) < 62 + n * .3) & (yy > 560) & (yy < 648)
    if i == 2: m &= (yy < 262 + n * .6) | (yy > 520 + n * .6)
    if i == 7: m &= (yy < 236 + n * .6) | (yy > 560 + n * .5) | ((np.abs(xx - C) < 52) & (yy < 600))
    chao(ox, oy, 1024, h, mul, m); muralha(ox + 64, oy + 172, 896, tuple(.55 + .5 * v for v in mul)); bordas(ox + 66, oy + 60, 892, 560); SOL.extend([[XI + ox, oy + 40, 1024, 132], [XI + ox, oy + 606, C - 62, 40], [XI + ox + C + 62, oy + 606, C - 62, 40], [XI + ox + C - 100, oy + 650, 200, 20]])
    SALA[f"s{i}"] = {"r": [XI + ox, oy, 1024, h], "ent": [XI + ox + C, oy + 620], "sai": [XI + ox + C, oy + 196]}
    def pt(x, y, k=1): poe("portaoN", ox + x, oy + y, s=0); SALA[f"s{i}"].setdefault("portas", []).append([XI + ox + x, oy + y]); luz(ox + x, oy + y - 60, 150, cor)
    if i == 1: [pt(x, 186) for x in (212, C, 812)]
    else: pt(C, 186)
    for x in (92, 932):                                                         # fila de pilares na beira do vazio
        for y in (300, 420, 540) if i not in (2, 7) else (226, 566): poe("pilarN" if (x + y) % 3 else "toco", ox + x, oy + y)
    p = lambda n, x, y, f=0, s=1: poe(n, ox + x, oy + y, f, s); L = lambda x, y, r_=170: luz(ox + x, oy + y, r_, cor); reg = SALA[f"s{i}"]; g = lambda k, *q: reg.__setitem__(k, [[XI + ox + a, oy + b] for a, b in q])
    if i == 1: [p("almas", x, y) or L(x, y - 10, 130) for x, y in ((250, 330), (780, 330), (C, 470), (180, 520), (850, 520))]; p("juiz", 362, 230); p("juiz", 662, 230, 1); p("roupas", 300, 470); p("ossos", 720, 520); p("lapide", 640, 400); p("lapide", 390, 400)
    if i == 2: g("ilha", (C, 580)); [L(x, y, 190) for x, y in ((C, 560), (C, 230), (260, 230), (770, 230))]; p("almas", 250, 586, s=0); p("almas", 780, 586, s=0); p("roupas", 330, 566); p("roupas", 700, 250, s=0)
    if i == 3: g("fontes", (232, 330), (792, 330), (C, 470)); [p("pilarN", x, y) for x, y in ((362, 300), (662, 300), (362, 520), (662, 520))]; [p("fonteV", x, y) or L(x, y - 16, 200) for x, y in ((232, 330), (792, 330), (C, 470))]; p("ossos", 180, 540); p("ossos", 860, 460)
    if i == 4: g("espelhos", (300, 380), (724, 380), (300, 540), (724, 540)); g("extra", (C, 330)); [p("espelho", x, y) or L(x, y - 40, 120) for x, y in ((300, 380), (724, 380), (300, 540), (724, 540))]; g("pilares", (420, 300), (604, 300), (420, 480), (604, 480)); p("touroN", 170, 300); p("touroN", 856, 300, 1); L(C, 420, 220)
    if i == 5: g("estrelas", (270, 440), (C, 330), (754, 440)); g("alvo", (C, 520)); L(C, 420, 260); p("astros", 170, 250); p("tabuleta", 850, 250); p("almas", 200, 560, s=0); p("almas", 830, 560, s=0)
    if i == 6: g("brasas", (210, 300), (400, 290), (624, 290), (814, 300), (250, 520), (774, 520)); g("poca", (C, 440)); p("ossos", 160, 420); p("roupas", 870, 430)
    if i == 7: p("almas", 250, 250, s=0); p("almas", 780, 250, s=0); [L(C, y, 110) for y in (260, 330, 400, 470, 540)]; p("juiz", 300, 240); p("juiz", 724, 240, 1)
    return ox, oy, m
for i, (c, l) in enumerate(((0, 1), (1, 1), (0, 2), (1, 2), (0, 3), (1, 3), (0, 4)), 1):
    ox, oy, m = sala(i, c, l)
    if i == 2:                                                                  # vão das pontes: quem pisa fora cai (o jogo desenha as lajes)
        reg = SALA["s2"]; reg["vao"] = [XI + ox + 60, oy + 268, 904, 246]
    if i == 5: im = np.array(Image.open(f"{D}/inttemplo-0.png").convert("RGBA"))[262:326, 128:210]
    if i == 6:                                                                  # poça parada, que mostra o Reflexo
        yy, xx = np.mgrid[0:ALT, 0:1024]; w = np.hypot((xx - C) / 78, (yy - 440) / 30) + r(20, ALT, 1024) * .25 < 1; s = M[oy:oy + ALT, ox:ox + 1024]; s[w] = np.array((18, 34, 52)); e = nd.binary_dilation(w, iterations=2) & ~w; s[e] *= 1.7; AGUA.append(["irkal-poca", XI + ox + C - 100, oy + 400, 200, 80]); mk = w[400:480, C - 100:C + 100]
        SOL.append([XI + ox + C - 62, oy + 424, 124, 30])
    if i == 7:                                                                  # ponte negra entre os mortos
        pn = np.array(A("pontenegra")); y0, y1 = oy + 232, oy + 566; t = pn[4:4 + y1 - y0]; w = t.shape[1]; q = t[..., 3] > 0; M[y0:y0 + t.shape[0], ox + C - w // 2:ox + C - w // 2 + w][q] = t[..., :3][q]; SOL += [[XI + ox + 60, oy + 246, C - 60 - 42, 306], [XI + ox + C + 42, oy + 246, C - 60 - 42, 306]]
# ── salão da Rainha: 1400 px, a cela vazia no fundo e a balança no meio ──
ox, oy, W8 = 324, 5 * ALT, 1400; yy, xx = np.mgrid[0:ALT, 0:LW]; n = r(24, ALT, LW) * 16; m = (xx > ox + n) & (xx < ox + W8 + n) & (yy > 160) & (yy < 610 + n * .7) | (np.abs(xx - 1024) < 80) & (yy > 560) & (yy < 654); chao(0, oy, LW, ALT, (1.06, .92, 1.16), m); muralha(ox + 20, oy + 182, W8 - 40, (1.0, .9, 1.05))
SOL += [[XI, oy + 40, LW, 142], [XI + ox - 40, oy, 44, ALT], [XI + ox + W8 - 4, oy, 44, ALT], [XI + ox, oy + 612, 1024 - 80 - ox, 40], [XI + 1024 + 80, oy + 612, 620, 40], [XI + 900, oy + 656, 250, 16]]
poe("cela", 1024, oy + 214, s=0); SOL.append([XI + 1024 - 116, oy + 150, 232, 62]); luz(1024, oy + 130, 260, 0xa060ff); poe("balanca", 1024, oy + 372); luz(1024, oy + 300, 210, 0xffd890)
for x in (420, 620, 1428, 1628): poe("pilarN", x, oy + 236)
for x, y in ((400, 420), (400, 590), (1648, 420), (1648, 590)): poe("pilarN" if y < 500 else "toco", x, oy + y)
for x, f in ((800, 0), (1248, 1)): poe("juiz", x, oy + 232, f)
for x in (520, 1528): poe("correntes", x, oy + 214, s=0)
poe("roupas", 500, oy + 330, s=0); poe("ossos", 1560, oy + 330); poe("almas", 470, oy + 520, s=0); poe("almas", 1580, oy + 520, s=0); luz(470, oy + 500, 130, 0x90c8ff); luz(1580, oy + 500, 130, 0x90c8ff)
Q4 = lambda *q: [[XI + a, oy + b] for a, b in q]
SALA["rainha"] = {"r": [XI + ox - 40, oy, W8 + 80, ALT], "ent": [XI + 1024, oy + 626], "sai": [XI + 1024, oy + 240], "brasas": Q4((640, 340), (1408, 340), (640, 560), (1408, 560)), "espelhos": Q4((520, 440), (1528, 440), (840, 580), (1208, 580)), "balanca": [XI + 1024, oy + 372], "cela": [XI + 1024, oy + 214], "arena": [XI + 1024, oy + 470]}
# ── interiores ──
def inter(k, arq, x0, chao_, porta, sai):
    im = Image.open(f"{D}/{arq}-0.png").convert("RGBA"); a = np.array(dura(im, 200)); h, w = a.shape[:2]; y0 = 150; q = a[..., 3] > 0; M[y0:y0 + h, x0:x0 + w][q] = a[..., :3][q]; cx0, cy0, cx1, cy1 = chao_; X = XI + x0
    SOL.extend([[X, y0, w, cy0], [X, y0, cx0, h], [X + cx1, y0, w - cx1, h], [X, y0 + cy1, porta - 24, h - cy1], [X + porta + 24, y0 + cy1, w - porta - 24, h - cy1], [X + porta - 40, y0 + sai + 14, 80, 20]]); SALA[k] = {"r": [X - 20, y0 - 60, w + 40, h + 120], "ent": [X + porta, y0 + sai - 8]}; return x0, y0
x, y = inter("cerv", "intcerv", 120, (84, 136, 316, 252), 200, 300); p = lambda n, a, b, f=0, s=1: poe(n, x + a, y + b, f, s)
p("balcaoF", 270, 178); p("estante", 118, 146); p("tonel", 172, 144); p("tonel", 210, 146); p("mesaR", 124, 236); p("barris", 282, 240); [luz(x + a, y + b, c, 0xffb060) for a, b, c in ((178, 60, 230), (120, 200, 160), (270, 160, 170))]; SALA["cerv"]["kuba"] = [XI + x + 270, y + 153]
x, y = inter("ofic", "intofic3", 820, (48, 118, 352, 270), 200, 304); p("jarrasF", 78, 134); p("mesaTrab", 138, 134); p("azuisF", 268, 136); p("estanteF", 322, 134); p("tornoF", 112, 206); p("pigmF", 292, 204); p("barroF", 84, 256); [luz(x + a, y + b, c, 0xffb060) for a, b, c in ((90, 74, 260), (270, 160, 200), (200, 260, 120))]
x, y = inter("templo", "inttemplo", 1500, (66, 160, 334, 262), 200, 280); p("prat1", 105, 154, s=0); p("prat0", 296, 154, s=0); p("candeF", 150, 180); p("candeF", 250, 180); p("baciaF", 200, 188); p("estelaF", 94, 232); p("tabulaF", 306, 232); [luz(x + a, y + b, c, 0xffc070) for a, b, c in ((107, 130, 170), (200, 130, 240), (150, 130, 130), (250, 130, 130), (200, 230, 170))]
# sombras das peças
SO = np.zeros((LH, LW), np.uint8)
for n, X, Y, fp, sm in O:
    al = IMG[n].split()[3]; al = fl(al) if fp else al; w, h = al.size; hb = max(2, round(h * .30)); al = al.resize((w, hb), 0); t = np.array(al.transform((w + round(hb * .9) + 2, hb), Image.AFFINE, (1, .9, -hb * .9, 0, 1, 0), 0)); x, y = round(X - XI - w / 2), round(Y - hb); x0, y0, x1, y1 = max(0, x), max(0, y), min(LW, x + t.shape[1]), min(LH, y + hb); SO[y0:y1, x0:x1] = np.maximum(SO[y0:y1, x0:x1], t[y0 - y:y1 - y, x0 - x:x1 - x])
s = nd.uniform_filter(SO.astype(np.float32), 3) / 255; M = np.clip(M * (1 - s * .42)[..., None], 0, 255).astype(np.uint8)
# peças que o jogo põe e tira (braseiros, estrelas, espelhos, lajes)
lj = np.zeros((54, 74, 4), np.uint8); t = bs[200:248, 300:370] * np.array((1.1, .95, 1.3)) * 1.25; lj[:48, 2:72, :3] = np.clip(t, 0, 255); lj[48:, 2:72, :3] = (40, 34, 54); lj[:, 2:72, 3] = 255; lj[0:2, 2:72, :3] = np.clip(lj[0:2, 2:72, :3] * 1.6, 0, 255); lj[:, 2:4, :3] = (20, 16, 28); lj[:, 70:72, :3] = (20, 16, 28); IMG["laje"] = Image.fromarray(lj)
SOLTAS = ["laje", "braseiroA", "braseiro0", "estrela0", "estrela1", "espelho", "lamparinas", "lamparinas0", "bauN", "almas", "fonteV", "pilarN", "toco"]
pickle.dump({"M": M, "O": O, "SOL": SOL, "LUZ": LUZ, "IMG": IMG, "SALA": SALA, "AGUA": AGUA, "poca": mk, "SOLTAS": SOLTAS, "XI": XI}, open("/tmp/irk/fundo.pkl", "wb"), 4)
cp = Image.fromarray(M).convert("RGBA")
for n, X, Y, fp, sm in sorted(O, key=lambda q: q[2]): im = fl(IMG[n]) if fp else IMG[n]; cp.alpha_composite(im, (round(X - XI - im.width / 2), Y - im.height))
c = np.array(cp.convert("RGB")); cp.convert("RGB").save(f"{PREV}/fundo.png")
for x, y, w, h in SOL: x = max(0, x - XI); c[max(0, y):y + h, x:x + w] = c[max(0, y):y + h, x:x + w] * .6 + np.array((90, 0, 0))
Image.fromarray(c.astype(np.uint8)).save(f"{PREV}/fundo-col.png")
