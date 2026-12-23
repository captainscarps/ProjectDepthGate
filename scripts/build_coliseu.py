#!/usr/bin/env python3
"""Coliseu de treino (p216.386): cenário por mapa de alturas (arena oval, mureta, 5 fileiras de arquibancada em curva, muralha com arcos, céu
estrelado em volta), heróis e Guardiã sentados, quadro de batalha e retratos dos chefes.
Fontes: scripts/art-src/coliseu (gerar_coliseu.py) e as folhas dos chefes. Saída: assets/pixel-art/coliseu/* e scripts/source/coliseu.json;
junta scripts/source/coliseu.tpl.js + dados → coliseu.js.   Uso: python3 scripts/build_coliseu.py [--so-dados]"""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); S = "scripts/art-src/coliseu/"; O = "assets/pixel-art/coliseu/"; os.makedirs(O, exist_ok=True)
CO, RO = 60, 44; W, H = CO * 32, RO * 32; CX, CY, A, B = 960, 730, 544, 304; R = np.random.RandomState(7)
PAR, TD, TH, NT, OUT = 12, 28, 17, 5, 20; D0 = PAR + 18; DE = D0 + TD * NT; HW = 78        # mureta, fileira (fundo, altura, quantas), muralha
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32); dx, dy = XX - CX, YY - CY; rho = np.sqrt((dx / A) ** 2 + (dy / B) ** 2) + 1e-6
gr = np.sqrt((dx / A ** 2) ** 2 + (dy / B ** 2) ** 2) / rho; D = (rho - 1) / gr; TT = np.arctan2(dy / B, dx / A)
u = np.linspace(-np.pi, np.pi, 8193); ln = np.concatenate([[0], np.cumsum(np.hypot(np.diff(A * 1.2 * np.cos(u)), np.diff(B * 1.35 * np.sin(u))))]); ARC = np.interp(TT, u, ln).astype(np.float32)   # comprimento de arco
sul = np.clip((np.sin(TT) + .15) / .75, 0, 1); K = 1 - .74 * sul * sul * (3 - 2 * sul)                      # lado sul baixo, para não tapar a luta
def smooth(n, s): a = nd.gaussian_filter(R.rand(H // n + 2, W // n + 2), s); a = (a - a.min()) / (a.max() - a.min()); return np.kron(a, np.ones((n, n)))[:H, :W].astype(np.float32)
N1, N2, N3 = smooth(2, 1.2), smooth(4, 5), smooth(2, .5)
tier = np.clip(np.floor((D - D0) / TD), -1, NT - 1).astype(int); ft = (D - D0) - tier * TD
esc = np.zeros((H, W), bool); ESC = [-2.62, -2.02, -1.12, -.52, .0, 3.14159, .62, 2.52, 1.57]                     # escadas
for t in ESC: s0 = np.interp((t + np.pi) % (2 * np.pi) - np.pi, u, ln); d = np.abs(ARC - s0); d = np.minimum(d, ln[-1] - d); esc |= d < 15
h = np.zeros((H, W), np.float32); m = np.zeros((H, W), np.uint8)                                                # material: 0 areia 1 mureta 2 corredor 3 fileira 4 topo da muralha 5 rocha 9 vazio
def sel(q, v, k): h[q] = v[q] if isinstance(v, np.ndarray) else v; m[q] = k
sel((D >= 0) & (D < PAR), 58 * K, 1); sel((D >= PAR) & (D < D0), 44 * K, 2); q = (D >= D0) & (D < DE); sel(q, (52 + TH * tier) * K, 3)
es = q & esc; h[es] = ((52 + TH * tier - TH * .5 * (ft < TD * .5)) * K)[es]
sel((D >= DE) & (D < DE + OUT), (52 + TH * NT + HW) * K, 4); rim = DE + OUT + 16 + 26 * N2; sel((D >= DE + OUT) & (D < rim), 0, 5); sel(D >= rim, -400, 9)
ST = np.array([[92, 82, 84], [126, 114, 108], [160, 147, 134], [190, 177, 158], [214, 203, 182]], float)          # pedra, do escuro ao claro
def pedra(v): v = np.clip(v, 0, 3.999); i = v.astype(int); f = (v - i)[..., None]; return ST[i] * (1 - f) + ST[np.minimum(i + 1, 4)] * f
lum = 2.1 + .55 * np.cos(TT + 2.2)                                                                              # luz vinda do alto à esquerda
top = np.zeros((H, W, 3), np.float32)
# areia
a = np.array([198, 166, 116]) + (N1[..., None] - .5) * 26 + (N2[..., None] - .5) * 38; a *= (1 - .42 * np.exp(-np.clip(-D, 0, None) / 26))[..., None]
sp = R.rand(H, W); a[sp > .9965] *= 1.16; a[sp < .0035] *= .74; r2 = np.sqrt((dx / 1) ** 2 + (dy / .6) ** 2)
def anel(r0, r1): return (r2 > r0) & (r2 < r1)
an = np.arctan2(dy / .6, dx); lj = pedra(2.5 + (np.sin(np.floor((an + np.pi) / (2 * np.pi) * 36) * 7.7) * .35) + (N1 - .5) * .8); q = anel(150, 182); a[q] = lj[q]
q2 = q & (np.abs((an + np.pi) / (2 * np.pi) * 36 % 1 - .5) > .46); a[q2] *= .62
for r0 in (148, 182): a[anel(r0, r0 + 3)] = [104, 82, 66]
a[anel(163, 168) & ((an * 180 / np.pi) % 15 < 9)] = [206, 168, 84]
v1 = np.abs(dx) / 46 + np.abs(dy / .6) / 74; a[(v1 > .93) & (v1 < 1.05)] = [206, 168, 84]; a[(v1 > .5) & (v1 < .58)] = [150, 116, 74]; a[anel(96, 99)] = [168, 132, 86]
for k in range(8): t = k * np.pi / 4; px, py = 122 * np.cos(t), 122 * np.sin(t) * .6; a[(np.abs(dx - px) / 9 + np.abs(dy - py) / 6) < 1] = [206, 168, 84]
top[m == 0] = a[m == 0]
# pedra vista de cima
sl = np.floor(ARC / 42); br = np.abs(ARC / 42 % 1 - .5) > .478; v = lum + .9 + (np.sin(sl * 12.9 + tier * 3.1) * .22) + (N1 - .5) * .7
q = m == 1; c = pedra(v + .35); c[br] *= .72; top[q] = c[q]; q = m == 2; c = pedra(v - 1.1); top[q] = c[q]
seat = ft < 13; c = pedra(v + np.where(seat, .25, -.95)); c[br & seat] *= .7; c[(ft >= 13) & (ft < 15)] *= .74; c[ft < 1.6] *= 1.1; q = m == 3; top[q] = c[q]
c = pedra(v - .1); c[(ft % (TD * .5)) < 1.6] *= 1.12; top[es] = c[es]; q = m == 4; c = pedra(v + .1); c[br] *= .72; f = D - DE; c[(f < 3) | (f > OUT - 3)] *= .8; top[q] = c[q]
q = m == 5; top[q] = (np.array([74, 66, 74]) + (N1[..., None] - .5) * 44 + (N2[..., None] - .5) * 30)[q]
# faces verticais: cor por (arco, altura a partir do topo, material)
def face(x, y, k, z, HF):
    s = ARC[y, x]; l = lum[y, x] - .75
    if k == 0: return None
    row = z // 14; bl = (s + (row % 2) * 15) / 30; c = pedra(l + np.sin(np.floor(bl) * 5.3 + row * 9.1) * .3 + (N1[y, x] - .5) * .7)
    e = ((z % 14 == 0) | (np.abs(bl % 1 - .5) > .475)) & (np.abs(np.sin(TT[y, x])) > .4); c[e] *= .66; return c
img = np.zeros((H, W, 3), np.float32); ok = np.zeros((H, W), bool); xs = np.arange(W); hi = np.round(h).astype(int)
AR = 66                                                                                                         # arcos da muralha, vistos por dentro (norte)
for y in range(H):
    k = m[y]; sy = y - hi[y]; g = (k != 9) & (sy >= 0); img[sy[g], xs[g]] = top[y, g]; ok[sy[g], xs[g]] = 1
    if y + 1 >= H: break
    dh = np.where(m[y + 1] == 9, np.minimum(hi[y] + 40, 400), hi[y] - hi[y + 1]); dh = np.where(k == 9, 0, dh); mx = dh.max()
    for z in range(1, int(mx) + 1):
        w = np.nonzero(dh >= z)[0]; yy = y - hi[y, w] + z; g = (yy >= 0) & (yy < H); w, yy = w[g], yy[g]
        if not len(w): continue
        c = face(w, np.full(len(w), y), 1, np.full(len(w), z - 1), dh[w]); km = k[w]
        q = (km == 4) | (km == 1)
        if q.any():
            s = ARC[y, w]; per = np.where(km == 4, AR, 44); p = (s % per) - per / 2; kk = K[y, w]; zz = (z - 1) / np.maximum(kk, .3); norte = q & (np.sin(TT[y, w]) < -.42)
            a1 = np.where(km == 4, 17, 11); y1 = np.where(km == 4, 20, 20); r1 = np.where(km == 4, 14, 11); alt = np.where(km == 4, HW, 58)
            arc = norte & (np.abs(p) < a1) & (zz > y1 + r1 * (1 - np.sqrt(np.clip(1 - (p / a1) ** 2, 0, 1)))) & (zz < alt - 3); b1 = a1 + 3
            bor = norte & ~arc & (np.abs(p) < b1) & (zz > y1 - 4 + (r1 + 2) * (1 - np.sqrt(np.clip(1 - (p / b1) ** 2, 0, 1)))) & (zz < alt - 1)
            c[bor] = pedra(lum[y, w][bor] + .9); c[arc] = np.array([30, 26, 48]) + np.clip(zz[arc] - 30, 0, 60)[:, None] * np.array([.35, .45, .9])
            g = arc & (km == 1); c[g] = np.array([24, 18, 26]); g &= (np.abs(p) % 5 < 1.6) | (np.abs(zz - 36) < 1); c[g] = [70, 66, 82]
            g = q & (zz < 5); c[g] = pedra(lum[y, w] + 1.2)[g]; c[q & (zz >= 5) & (zz < 8)] = [178, 140, 66]
        g = (km == 3) & (z >= 4) & (z < 6); c[g] = [164, 128, 66]
        if (km == 5).any(): q = km == 5; c[q] = (np.array([58, 50, 62]) * (1 - .8 * z / 44) + (N1[y, w][q][:, None] - .5) * 26)
        if (km == 0).any(): c[km == 0] = img[yy[km == 0], w[km == 0]]
        c = c * np.clip(1.04 - .3 * (z / np.maximum(dh[w], 1)), .6, 1.1)[:, None]; img[yy, w] = c; ok[yy, w] = 1
# céu
sky = np.stack([22 + 26 * N2, 20 + 22 * N2, 46 + 44 * N2], -1); st = R.rand(H, W); sky[st > .9992] = [206, 214, 244]; sky[(st > .998) & (st <= .9992)] = [112, 120, 170]
img = np.where(ok[..., None], img, sky)
# luz dos braseiros (posições na tela)
def tela(t, d):                                                                                                 # ponto na tela do ângulo t à distância d da arena
    k = 1 + d / np.hypot(A * np.cos(t), B * np.sin(t)); gx, gy = CX + A * np.cos(t) * k, CY + B * np.sin(t) * k
    for _ in range(8): e = D[int(np.clip(gy, 0, H - 1)), int(np.clip(gx, 0, W - 1))] - d; k -= e / np.hypot(A * np.cos(t), B * np.sin(t)); gx, gy = CX + A * np.cos(t) * k, CY + B * np.sin(t) * k
    return gx, gy, h[int(np.clip(gy, 0, H - 1)), int(np.clip(gx, 0, W - 1))]
BR = [tela(t, PAR / 2) for t in (-2.45, -1.9, -1.24, -.69, -.22, -2.92)]; L = np.full((H, W), .80, np.float32)
for gx, gy, z in BR: L += .3 * np.exp(-((XX - gx) ** 2 + ((YY - gy + z) * 1.1) ** 2) / 120 ** 2)
L += .12 * np.exp(-(dx ** 2 / 420 ** 2 + dy ** 2 / 250 ** 2)); q = ok; w = np.clip(L - .8, 0, .5)[..., None]; img[q] = (img * (L[..., None] + w * np.array([.18, .02, -.2])))[q]
im = Image.fromarray((np.round(img.clip(0, 255) / 6) * 6).clip(0, 255).astype("uint8")).convert("RGBA")
trim = lambda a: a.crop(a.getbbox())
def pc(n, k=1.0, br=1.0):
    a = trim(Image.open(S + n + ".png").convert("RGBA")); a = a.convert("RGBa").resize((round(a.width * k), round(a.height * k)), Image.LANCZOS if k != 1 else 0).convert("RGBA") if k != 1 else a
    b = np.array(a).astype(float); b[..., 3] = np.where(b[..., 3] > 120, 255, 0); b[..., :3] *= br; return Image.fromarray(b.clip(0, 255).astype("uint8"))
def por(a, x, y): im.alpha_composite(a, (int(x - a.width / 2), int(y - a.height)))
gate = pc("portao-2", .86, .95); por(gate, CX, CY - B + 5)                                                       # portão dos chefes
bn = pc("estandarte-2", .62, .92)
for t in (-2.75, -2.32, -1.87, -1.27, -.82, -.39): gx, gy, z = tela(t, DE); z = (52 + TH * NT + HW) * 1; por(bn, gx, gy - z + 14 + bn.height)
sta = pc("estatua-1", .62, .9)
for t in (-2.2, -.94): gx, gy, z = tela(t, D0 - 9); por(sta, gx, gy - z + 3)
bz = pc("braseiro-1", .6)
for gx, gy, z in BR: por(bz, gx, gy - z + 5)
im.convert("RGB").save(O + "arena.png"); print("arena", im.size)
# plateia: assentos nas fileiras do norte, tronos ao centro
ORD = ["berserker", "mage", "warrior", "rogue", "guardia", "archer", "druid", "hunter", "shaman", "necromancer"]
SEAT = {}; pos = [(-2.36, 1), (-2.17, 2), (-1.95, 1), (-1.79, 2), None, (-1.35, 2), (-1.19, 1), (-.97, 2), (-.78, 1), (-2.52, 2)]
for n, p in zip(ORD, pos):
    if n == "guardia": gx, gy, z = tela(-np.pi / 2, D0 + TD * 1 + 8); SEAT[n] = [round(CX), round(gy - z)]; continue
    gx, gy, z = tela(p[0], D0 + TD * p[1] + 3); SEAT[n] = [round(gx), round(gy - z + 15)]
F = 128; sh = Image.new("RGBA", (64 * 9, 64 * 10)); names = sorted(SEAT)
for r, n in enumerate(names):
    a = Image.open(S + n + "-cheer.png").convert("RGBA"); bb = a.crop((0, 0, F, F)).getbbox(); oy = bb[3]
    for i in range(9):
        f = a.crop((i * F, 0, i * F + F, F)).convert("RGBa"); g = Image.new("RGBa", (F, F)); g.paste(f, (0, F - 2 - oy)); g = np.array(g.resize((64, 64), Image.LANCZOS).convert("RGBA")).astype(float); g[..., 3] = np.where(g[..., 3] > 110, 255, 0); g[..., :3] *= .95
        sh.paste(Image.fromarray(g.clip(0, 255).astype("uint8")), (i * 64, r * 64))
BO = "assets/pixel-art/bosses/boss-"; hd = lambda n: (BO + n + "-hd.png", 256, 12, 12); rt = lambda n: (BO + n + "-ret.png", 256, 8, 0); nv = lambda n, f=8: (BO + n + ".png", 256, 8, f)
RET = {"ABYSS_GUARDIAN": (BO + "minotaur.png", 128, 35, 0), "ANUBIS": ("assets/pixel-art/enemies/v2/nf-anubis.png", 128, 8, 8), "ANCIENT_COLOSSUS": hd("gorgon"), "FROST_WARDEN": hd("icegolem"), "DRAGON_ANCIENT": rt("dragon3"),
    "ANHANGA": hd("anhanga"), "BOIUNA": nv("boiuna", 0), "WILD_ENT": hd("gorgon-forest"), "RIVER_TENGU": hd("tengu"), "CTHULHU": nv("cthulhu"), "FOX_WITCH": hd("necro-queen"), "PALE_DRAGON": rt("pale-dragon"), "CERBERUS_ROT": hd("cerberus"), "WITCH_CRONE": ("assets/pixel-art/npc/velha.png", 48, 12, 0), "SEREIA_A": (BO + "sereia-a.png", 128, 9, 0), "SEREIA_B": (BO + "sereia-b.png", 128, 9, 0),
    "FRANKY": nv("franky"), "GASPAR_CORVO": ("assets/pixel-art/npc/gaspar.png", 128, 9, 0), "BISPO_CAIDO": ("assets/pixel-art/npc/bispo.png", 128, 12, 0), "ESPIRITO_LAMINA": hd("reaper"), "BEHOLDER": hd("beholder"), "CERBERUS": hd("cerberus"), "SATYR_SISTERS": hd("satyr-sister1"), "LAVA_GOLEM": hd("lava-golem"), "MAGMA_TITAN": hd("magma-titan"), "IRON_GOLEM": nv("iron-golem"),
    "REAPER": hd("reaper"), "DG_ESMERALDA": rt("dg-esmeralda"), "DG_ABISSAL": rt("dg-abissal"), "DG_SAFIRA": rt("dg-safira"), "DG_DOURADO": rt("dg-dourado"), "CASTLE_LORD": hd("observer"), "GUARDIAN_FALLEN": hd("guardian-fallen")}
rs = Image.new("RGBA", (96 * 8, 96 * 5))
for i, (k, v) in enumerate(RET.items()):
    a = Image.open(v[0]).convert("RGBA"); fz = v[1] or a.height; n = v[3]; c = v[2] or max(1, a.width // fz); a = trim(a.crop((n % c * fz, n // c * fz, n % c * fz + fz, n // c * fz + (68 if k == "WITCH_CRONE" else fz))))
    q = min(88 / a.width, 88 / a.height, 1.6); a = a.convert("RGBa").resize((max(1, round(a.width * q)), max(1, round(a.height * q))), Image.LANCZOS if q < 1 else 0).convert("RGBA"); b = np.array(a); b[..., 3] = np.where(b[..., 3] > 110, 255, 0)
    if k == "CERBERUS_ROT": b[..., :3] = (b[..., :3] * [.66, .91, .54]).astype("uint8")
    if k == "ESPIRITO_LAMINA": b[..., :3] = (b[..., :3] * [.75, .4, 1]).astype("uint8")
    rs.paste(Image.fromarray(b), (i % 8 * 96 + 48 - a.width // 2, i // 8 * 96 + 92 - a.height))
rs.save(O + "retratos.png"); sh.save(O + "plateia.png"); pc("trono-3", .62).save(O + "trono.png"); pc("quadro-2").save(O + "quadro.png")
# paredes por ladrilho (o herói anda no oval, com folga ao sul para não ficar atrás da mureta)
D_ = lambda x, y: ((x - CX) / (A - 14)) ** 2 + ((y - CY) / (B - 14)) ** 2; wl = []
for r in range(RO):
    c0 = None; row = [not all(D_(c * 32 + a, r * 32 + b) < 1 for a in (6, 26) for b in (6, 26)) for c in range(CO)] + [False]
    for c, s in enumerate(row):
        if s and c0 is None: c0 = c
        if not s and c0 is not None: wl.append([c0, r, c - c0, 1]); c0 = None
D_ = {"walls": wl, "c": [CX, CY, A, B], "size": [CO, RO], "seat": SEAT, "ord": names, "fire": [[round(gx), round(gy - z - bz.height + 14)] for gx, gy, z in BR], "gate": [CX, round(CY - B + 5)], "ret": list(RET)}
json.dump(D_, open("scripts/source/coliseu.json", "w"), separators=(",", ":"))
if os.path.exists("scripts/source/coliseu.tpl.js"): open("scripts/source/coliseu.js", "w", encoding="utf-8").write(open("scripts/source/coliseu.tpl.js", encoding="utf-8").read().replace("/*DADOS*/null", json.dumps(D_, separators=(",", ":"))).replace("/*FALAS*/null", json.dumps(json.load(open("scripts/source/coliseu-falas.json", encoding="utf-8")), ensure_ascii=False)))
