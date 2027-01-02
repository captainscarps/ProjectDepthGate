#!/usr/bin/env python3
"""Cemitério dos Esquecidos (fase "cripta", refeito e três vezes maior) e Floresta Morta (fase "morta", mesma grade de paredes), no mesmo padrão:
chão pintado em blocos de 512 px + peças soltas com profundidade, corpo na base e sombra do próprio jogo (cenario-vivo.js).
Arte: Port-Séverin e Dunmere (já compostas) + scripts/art-src/terror (PixelLab, scripts/gerar_terror.py).
Pacote comprado "Dark Horror Forest" (não entra no repositório): TERROR_PACOTE=<pasta com tile-B-01..07.png>; as peças saem recortadas, sem o resto
de fundo claro, na escala do herói e no tom da fase.
Saída: assets/pixel-art/terror/{cm,fm}-X-Y.png, tm-<atlas>.png/json e scripts/source/terror-dados.js.  Uso: python3 -I scripts/build_terror.py"""
import json, os, re, sys
import numpy as np
from PIL import Image, ImageDraw
import scipy.ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); B = "assets/pixel-art/"; O = B + "terror/"; os.makedirs(O, exist_ok=True); T = 32
AT = {}
for d, p in (("severin", "sv"), ("dunmere", "up")):
    i = 0
    while os.path.exists(f"{B}{d}/{p}-p{i}.json"):
        A = Image.open(f"{B}{d}/{p}-p{i}.png").convert("RGBA")
        for n, f in json.load(open(f"{B}{d}/{p}-p{i}.json"))["frames"].items(): f = f["frame"]; AT[p + ":" + n] = A.crop((f["x"], f["y"], f["x"] + f["w"], f["y"] + f["h"]))
        i += 1
for f in sorted(os.listdir("scripts/art-src/terror")): AT["t:" + f[:-4]] = Image.open("scripts/art-src/terror/" + f).convert("RGBA")
src = open("scripts/build_reforma.py").read(); ns = {"np": np, "nd": nd}; i = src.index("def costura("); exec(src[i:src.index("def ruido(", i)], ns); costura = ns["costura"]
def ruido(h, w, e, s, o=3): r = np.random.RandomState(s).rand(h // e + 4, w // e + 4).astype(np.float32); return nd.zoom(r, e, order=o)[:h, :w]
def esc(im, k=1., tela=None):
    a = np.array(im).astype(float); a[a[..., 3] < 40] = 0; im = Image.fromarray(a.astype(np.uint8)); bb = im.getbbox() if tela is None else tela; im = im.crop(bb); a = np.array(im).astype(float); a[..., :3] *= a[..., 3:] / 255; w, h = max(1, round(im.width * k)), max(1, round(im.height * k))
    z = np.stack([np.array(Image.fromarray(a[..., i].astype(np.float32)).resize((w, h), Image.LANCZOS)) for i in range(4)], -1); al = z[..., 3:]; z[..., :3] = np.clip(z[..., :3] / np.maximum(al, 1) * 255, 0, 255); z[..., 3] = np.where(al[..., 0] > 118, 255, 0); return z
def tom(a, m, s=1.): o = a.copy(); g = o[..., :3].mean(2, keepdims=True); o[..., :3] = np.clip((g + (o[..., :3] - g) * s) * np.array(m), 0, 255); return o
im8 = lambda a: Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def mapa(x, y, w, h):
    o = Image.new("RGB", (w, h))
    for cy in range(y // 512, (y + h - 1) // 512 + 1):
        for cx in range(x // 512, (x + w - 1) // 512 + 1): o.paste(Image.open(f"{B}severin/sv-{cx}-{cy}.png").convert("RGB"), (cx * 512 - x, cy * 512 - y))
    return np.array(o).astype(np.float32)
def limpo(a, k): l = nd.uniform_filter(a.mean(2), 3); return nd.binary_dilation(nd.binary_opening(l < np.median(l) * k, iterations=3), iterations=4)
g = mapa(1850, 700, 250, 240), mapa(2250, 260, 420, 220); GR = costura(np.concatenate([np.pad(g[0], ((0, 0), (0, 170), (0, 0))), g[1]], 0), np.concatenate([np.pad(limpo(g[0], .78), ((0, 0), (0, 170)), constant_values=True), limpo(g[1], .78)], 0), 900, 760, 72, 26, 3)
b = mapa(920, 1300, 620, 230); BA = costura(b, limpo(b, .74), 900, 760, 56, 22, 5); c = mapa(920, 1110, 660, 190); PE = costura(c, limpo(c, .74), 900, 380, 56, 22, 7)
esp = lambda v, n: np.where(v % (2 * n) < n, v % n, n - 1 - v % n)
# ── pacote ──
PK = [None] + [Image.open(f"{os.environ.get('TERROR_PACOTE', '/tmp/dhf')}/tile-B-0{i}.png").convert("RGBA") for i in range(1, 8)]
def pk(n, x, y, w=2, h=2, claro=1, soltos=0):
    """recorte do pacote; claro=1 tira o fundo quase branco que ficou entre as raízes; soltos=0 guarda só o corpo principal (sem riscos da grade)"""
    a = np.array(PK[n].crop((round(x * 48), round(y * 48), round((x + w) * 48), round((y + h) * 48)))).astype(float); c = a[..., :3]; mx, mn = c.max(2), c.min(2)
    if claro: f = (mx > 118) & (mx - mn < .17 * mx) & (a[..., 3] > 0); f |= nd.binary_dilation(f & (mx > 150), iterations=1) & (mx > 88) & (mx - mn < .2 * mx); a[f] = 0
    m = a[..., 3] > 118; lb, k = nd.label(m, np.ones((3, 3))); t = nd.sum(m, lb, range(1, k + 1)); a[~np.isin(lb, 1 + np.flatnonzero(t >= (12 if soltos else t.max() * .2)))] = 0
    return Image.fromarray(a.astype(np.uint8))
def recua(a, k=.82): z = a.copy(); m = z[..., 3] > 0; b = m & ~nd.binary_erosion(m); z[b, :3] *= k; return z                                    # contorno firme depois de reduzir ou ampliar
def caminho(n, cx, k=1.):                                                           # amostra do chão do pacote e o que não é caminho nela
    q = PK[n].crop([round(v * 48) for v in cx]).convert("RGB"); q = q.resize((round(q.width * k), round(q.height * k)), Image.LANCZOS); a = np.array(q).astype(np.float32); m = np.stack([nd.median_filter(a[..., i], 13) for i in range(3)], -1); m[m[..., 0] > m[..., 2] * 1.15] = np.median(a.reshape(-1, 3), 0); e = ((a.mean(2) > m.mean(2) + 9) | (a.mean(2) < m.mean(2) - 7) | (a[..., 0] > a[..., 2] * 1.22)) if n == 6 else np.zeros(a.shape[:2], bool); e = nd.binary_dilation(e); a[e] = (m + (np.random.RandomState(4).rand(*a.shape[:2], 1) - .5) * 5)[e]; return a        # terra sem as folhas claras, que se repetiriam
def junta(L, ruim):                                                                 # várias amostras lado a lado; o que for verde (mato) fica de fora
    H = max(a.shape[0] for a in L); A = np.concatenate([np.pad(a, ((0, H - a.shape[0]), (0, 0), (0, 0))) for a in L], 1); M = np.concatenate([np.pad(nd.binary_dilation(nd.binary_opening(ruim(nd.uniform_filter(a, (5, 5, 1))), iterations=2), iterations=3), ((0, H - a.shape[0]), (0, 0)), constant_values=True) for a in L], 1); return A, M
verde = lambda a: a[..., 1] > a[..., 0] * 1.06
TR = costura(*junta([caminho(6, (3.4, 4.35, 7.7, 5.9), 1.25), caminho(6, (4.5, 5.6, 7.6, 7.9), 1.25), caminho(6, (4.3, 12.8, 7.7, 15.7), 1.25)], lambda a: verde(a) | (a.mean(2) < 27) | (a[..., 0] > a[..., 2] * 1.55)), 900, 380, 60, 22, 9)      # terra batida
PEG = np.array([[c == "#" for c in l] for l in (".#.#....", "#.#.#...", "#....#..", ".####.#.", ".######.", ".######.", "..#####.", "..####..", "...###..", "...###..", "...####.", "...####.", "...####.", "....##..")])      # pé direito, dedos para cima
CA = costura(*junta([caminho(7, (0, 9.1, 8, 10.55), 1.3), caminho(7, (5.25, 8.2, 6.75, 15.9), 1.3)], lambda a: a[..., 1] > a[..., 0] * 1.10), 900, 380, 60, 22, 11)                    # calçamento rachado
# ── peças (atlas: o nome da textura decide o tipo de sombra no jogo) ──
FR, TM = (.66, .74, .86), (.70, .78, .90)
ARV = {f"a{i}": tom(esc(AT["sv:" + n], k), (.44, .47, .60), .6) for i, (n, k) in enumerate((("arv1", 1.0), ("arv2", 1.0), ("arv3", 1.0), ("arv4", 1.0), ("arvoreS", 1.0), ("arvC", 1.0), ("arv1", .8), ("arv3", 1.18), ("arv4", .8)))}
SEC, FRI, ROX = (.57, .58, .70), (.80, .86, 1.0), (.80, .78, .98)
ARV |= {f"a{9 + i}": recua(tom(esc(pk(*c), k), SEC if i < 12 else (1.12, 1.14, 1.42), .42)) for i, (c, k) in enumerate([((3, x, y), 1.28) for x, y in ((0, 0), (4, 0), (2, 2), (4, 2), (6, 2), (8, 2), (6, 4), (8, 4), (6, 6), (8, 6), (4, 12), (2, 14))] + [((7, 8, y), 1.32) for y in (0, 4, 6, 8)] + [((7, 14, 10), 1.3), ((6, 14, 7, 2, 3), 1.12)])}      # a9..a20 floresta, a21..a26 cemitério
ARV |= {"gig": recua(tom(esc(pk(3, 10, 2, 4, 4), 1.14), (.64, .64, .78), .36))} | {f"toca{i}": recua(tom(esc(pk(5, x, y), 1.1), (.60, .60, .72), .35)) for i, (x, y) in enumerate(((10, 12), (2, 14)))}
ARV |= {f"g{i}": tom(esc(AT["sv:" + n], 1.5), (.40, .43, .55), .55) for i, n in enumerate(("arv2", "arv4", "arv1"))}
TOMB = {f"l{i}": tom(esc(AT[f"t:lapide-{i}"], .54), (.80, .84, .92)) for i in range(9)} | {"anjo-base": None}
TOMB.pop("anjo-base"); cx = (16, 4, 112, 168); TOMB |= {f"anjo{i}": tom(esc(AT[f"t:anjo-{i}"], .52, cx), (.80, .85, .94)) for i in range(4)}
TOMB |= {"maus": tom(esc(AT["t:mausoleu-0"], .86), (.92, .95, 1.0)), "pilar": tom(esc(AT["t:grade-2"], .72), (.9, .94, 1)), "cruzG": tom(esc(AT["up:cruz"], .66), FR), "rocha": tom(esc(AT["up:rocA"], .5), FR, .7), "ruinA": tom(esc(AT["up:ruiB"], .8), FR, .5), "ruinB": tom(esc(AT["up:muroP1"], .9), FR, .5), "obel": tom(esc(AT["sv:coluna"], .9), TM, .6)}
TOMB |= {f"l{9 + i}": recua(tom(esc(pk(7, x, y, 1, h, 0), k), FRI, .8)) for i, (x, y, h, k) in enumerate(((10, 1, 1, .92), (8, 3, 1, .92), (9, 3, 1, .92), (10, 2, 1, .92), (11, 2, 1, .92), (10, 3, 1, .92)))} | {"obl": recua(tom(esc(pk(7, 11, 0, 1, 2, 0), .98), FRI, .8))}
TOMB |= {n: recua(tom(esc(pk(7, x, y, 2, 2, 0), k), (.94, .98, 1.1), .9)) for n, x, y, k in (("mausA", 12, 0, 1.38), ("mausB", 14, 2, 1.38), ("mausC", 14, 8, 1.38), ("est0", 12, 10, .98), ("est1", 10, 12, .98), ("san0", 14, 0, .86), ("san1", 10, 8, .9), ("altF", 8, 10, 1.0), ("altS", 10, 10, 1.0), ("azul", 14, 6, .9), ("trono", 12, 6, 1.0))}
TOMB |= {"mao9": recua(tom(esc(pk(4, 14, 0, 1, 2, 0), .9), (.62, .68, .80), .5)), "torso": recua(tom(esc(pk(4, 10, 14, 2, 2, 0), .84), (.62, .68, .80), .5)), "ser": recua(tom(esc(pk(4, 10, 10, 2, 2, 0), .8), (.62, .68, .80), .5)), "runa0": recua(tom(esc(pk(1, 15, 5, 1, 1), 1.16), (.86, .9, 1))), "runa1": recua(tom(esc(pk(1, 11, 14, 1, 1), 1.1), (.86, .9, 1)))}
TOMB |= {f"ped{i}": recua(tom(esc(pk(4, x, y, 2, 2, 0), .72), (.58, .60, .74), .5)) for i, (x, y) in enumerate(((0, 6), (4, 12), (6, 12)))}
def reta(im):                                                                   # a grade atravessa a tela inteira: tira as pontas para emendar
    a = np.array(im); x = np.flatnonzero((a[..., 3] > 60).any(0)); return im.crop((x[0] + 3, 0, x[0] + 3 + 96 if x[-1] - x[0] > 100 else x[-1], im.height))
OBJ = {"gr0": tom(esc(reta(AT["t:grade-0"]), .62), (.95, .98, 1.05)), "gr1": tom(esc(reta(AT["t:grade-1"]), .62), (.95, .98, 1.05)), "gate": tom(esc(AT["t:grade-3"], .82), (.80, .80, .90), .7)}
OBJ |= {f"gai{i}": tom(esc(AT[f"t:gaiola-{i}"], .52, (0, 0, 96, 150)), (.78, .82, .92), .8) for i in range(4)} | {f"mao{i}": tom(esc(AT[f"t:mao-{i}"], .40, (0, 0, 96, 96)), (.72, .78, .86), .7) for i in range(4)}
OBJ |= {f"men{i}": tom(esc(AT[f"t:menina-{i}"], .38, (0, 0, 96, 128)), (.95, .98, 1.05)) for i in range(4)} | {f"mul{i}": esc(AT[f"t:mulher-{i}"], .29, (0, 0, 128, 168)) for i in range(4)} | {f"vul{i}": tom(esc(AT[f"t:vulto-{i}"], .38, (0, 0, 128, 168)), (.5, .5, .62)) for i in range(4)}
OBJ |= {"ossos": tom(esc(AT["sv:ossos"], .72), TM, .7), "ossos2": tom(esc(AT["sv:ossos2"], .6), TM, .7), "caixV": tom(esc(AT["sv:caixF"], .58), TM, .7), "caixA": tom(esc(AT["sv:caixG"], .58), TM, .7), "caixD": tom(esc(AT["sv:caixE"], .62), TM, .7), "caixT": tom(esc(AT["sv:cx_caixao2"], .7), TM, .7), "carro": tom(esc(AT["sv:cx_caixao"], .8), TM, .7), "sino": tom(esc(AT["up:sino"], .86), TM, .7), "capela": tom(esc(AT["sv:capela"], 1.16), (.66, .72, .86), .8), "toco": tom(esc(AT["up:toco"], .8), FR, .5), "poco": tom(esc(AT["sv:poco"], .8), TM, .7), "espant": tom(esc(AT["up:boneco"], 1.1), FR, .6), "galho": tom(esc(AT["sv:galho1"], .9), FR, .5), "vela": tom(esc(AT["sv:velaM"], .5), (1, .95, .9)), "barri": tom(esc(AT["sv:barricada"], .7), FR, .6), "poste": tom(esc(AT["sv:poste"], .84), (.85, .85, .9), .8)}
OBJ |= {f"tro{i}": recua(tom(esc(pk(3, x, y), .9), (.58, .58, .72), .42)) for i, (x, y) in enumerate(((10, 0), (12, 0), (6, 8)))} | {f"tco{i}": recua(tom(esc(pk(3, x, y), .84), (.58, .58, .72), .42)) for i, (x, y) in enumerate(((8, 0), (8, 8), (4, 6)))}
OBJ |= {f"arb{i}": recua(tom(esc(pk(3, x, y), .74), (.66, .68, .86), .7)) for i, (x, y) in enumerate(((0, 6), (2, 6), (0, 8), (0, 10), (4, 10), (4, 14)))} | {f"esp{i}": recua(tom(esc(pk(7, x, y), k), (.72, .70, .86), .7)) for i, (x, y, k) in enumerate(((8, 12, .8), (12, 12, .76), (8, 14, .8), (12, 14, .74)))}
OBJ |= {"cogA": recua(tom(esc(pk(7, 14, 12, 2, 2, 0), .62), (.92, .96, 1.0))), "cogC": tom(esc(pk(1, 15, 3, 1, 1), .8), (.9, .95, 1)), "cerM": recua(tom(esc(pk(3, 12, 6), .8), (.70, .70, .84), .6)), "flor0": recua(tom(esc(pk(5, 4, 8, 2, 2, 0), .6), (.70, .72, .84), .8)), "flor1": recua(tom(esc(pk(5, 2, 10, 2, 2, 0), .6), (.70, .72, .84), .8))}
OBJ |= {"osB0": tom(esc(pk(1, 12, 2, 1, 1), .84), (.74, .78, .88), .7)}
LAG = {"lag0": tom(esc(pk(1, 13, 6, 3, 2, 0), .92), (.62, .62, .78), .8), "lag1": tom(esc(pk(1, 13, 6, 3, 2, 0), .68), (.62, .62, .78), .8)}
COV = {f"cova{i}": tom(esc(AT[f"t:cova-{i}"], .82), (.86, .92, 1.0), .9) for i in range(4)}
SOL = {"maus": (.92, 46), "capela": (.9, 50), "pilar": (.8, 13), "gate": 0, "gr0": (1, 9), "gr1": (1, 9), "ossos": (.84, 26), "ossos2": (.8, 20), "caixV": (.9, 46), "caixA": (.9, 46), "caixD": (.9, 20), "caixT": (.9, 26), "carro": (.84, 24), "sino": (.8, 18), "poco": (.84, 24), "ruinA": (.96, 22), "ruinB": (.96, 18), "obel": (.9, 14), "rocha": (.86, 20), "toco": (.8, 13), "barri": (.9, 15), "espant": (.4, 9), "galho": 0, "vela": (.6, 7), "poste": (.5, 8), "cruzG": (.6, 11)} | {f"l{i}": (.86, 11) for i in range(15)} | {"obl": (.9, 13), "mausA": (.94, 42), "mausB": (.94, 42), "mausC": (.94, 42), "est0": (.9, 22), "est1": (.9, 22), "san0": (.94, 22), "san1": (.66, 20), "altF": (.94, 50), "altS": (.94, 52), "azul": (.94, 22), "trono": (.94, 24), "mao9": (.84, 14), "torso": (.92, 18), "ser": (.84, 22), "runa0": (.84, 12), "runa1": (.84, 12), "cogA": (.74, 14), "cogC": 0, "cerM": (.94, 8), "flor0": 0, "flor1": 0, "osB0": (.8, 12), "gig": (.34, 24), "toca0": (.62, 22), "toca1": (.62, 22)} | {f"ped{i}": (.86, 26) for i in range(3)} | {f"tro{i}": (.84, 22) for i in range(3)} | {f"tco{i}": (.62, 16) for i in range(3)} | {f"arb{i}": (.7, 16) for i in range(6)} | {f"esp{i}": (.74, 16) for i in range(4)} | {f"anjo{i}": (.66, 17) for i in range(4)} | {f"a{i}": (.2, 11) for i in range(27)} | {f"g{i}": (.17, 15) for i in range(3)}
ATL = {"arv": ARV, "tomb": TOMB, "obj": OBJ}; ONDE = {n: k for k, d in ATL.items() for n in d}; TUD = {n: a for d in ATL.values() for n, a in d.items()}
def atlas():
    for k, d in ATL.items():
        x = y = lin = 0; F = {}; S = Image.new("RGBA", (1024, 2048))
        for n, a in sorted(d.items(), key=lambda v: -v[1].shape[0]):
            h, w = a.shape[:2]
            if x + w + 2 > 1024: x = 0; y += lin + 2; lin = 0
            S.paste(im8(a), (x, y)); F[n] = {"frame": {"x": x, "y": y, "w": w, "h": h}}; x += w + 2; lin = max(lin, h)
        S.crop((0, 0, 1024, y + lin)).save(f"{O}tm-{k}.png", optimize=True); json.dump({"frames": F, "meta": {"size": {"w": 1024, "h": y + lin}}}, open(f"{O}tm-{k}.json", "w"), separators=(",", ":"))
    for n in ("rosto-0", "rosto2-0"): AT["t:" + n].convert("RGB").quantize(96, dither=0).save(f"{O}{n[:-2]}.png", optimize=True)
class Fase:
    def __init__(s, pre, G, seed, cor):
        s.pre, s.G, s.R, s.cor = pre, G, np.random.RandomState(seed), cor; s.rows, s.cols = G.shape; s.H, s.W = s.rows * T, s.cols * T; s.P = []; s.covas = []; s.pt = {}; s.sol = []; s.livre = []; s.seed = seed; s.tumulos = 0; s.pz = []; s.lag = []; s.trilha = []; s.PEd = PE; s.arvs = list(range(9)); s.mato = []; s.miu = []; s.pega = 0; s.gig = []
    def nota(s, t, *a): s.pt.setdefault(t, []).append([round(v) if isinstance(v, (float, np.floating)) else v for v in a])
    def tapa(s, n, x, y): a = TUD[n]; h, w = a.shape[:2]; return h > 30 and any(abs(px - x) < w * .5 + 8 and y - h - 6 < py + 8 and py + 10 < y for px, py in s.pz)   # o desenho encobriria um enigma
    def poe(s, n, x, y, flip=0, sol=1, mg=6):
        """peça com o pé em (x, y); recusa se encostar em outra, em parede (a não ser árvore) ou num lugar reservado"""
        a = TUD[n]; h, w = a.shape[:2]; c = SOL.get(n); bw, bh = (w * c[0], c[1]) if c else (w * .6, 8)
        if s.tapa(n, x, y): return 0
        if sol and c:
            r = (x - bw / 2 - mg, y - bh - mg, bw + mg * 2, bh + mg * 2)
            if any(r[0] < q[0] + q[2] and r[0] + r[2] > q[0] and r[1] < q[1] + q[3] and r[1] + r[3] > q[1] for q in s.sol + s.livre): return 0
            s.sol.append((x - bw / 2, y - bh, bw, bh))
        s.P.append([ONDE[n], n, round(x), round(y), int(flip)] + ([round(bw), bh] if sol and c else [])); return 1
    def cova(s, i, x, y, mao=1):
        a = COV[f"cova{i}"]; h, w = a.shape[:2]; r = (x - w * .42, y - h * .74, w * .84, h * .66)
        if any(r[0] < q[0] + q[2] and r[0] + r[2] > q[0] and r[1] < q[1] + q[3] and r[1] + r[3] > q[1] for q in s.sol + s.livre): return
        s.covas.append((i, x, y)); s.sol.append(r); s.P.append(["sol", "", round(x), round(y - h * .08), 0, round(w * .74), round(h * .56)]) if i != 3 else None; mao and s.nota("mao", x + s.R.randint(-8, 9), y + 20)
    def acha(s, rc, n, nota=None, *e, longe=46, mg=26, lado=None):
        """procura na sala um lugar com folga em volta e fora da trilha: o mais encostado na beira que couber"""
        a, b, c, d = rc; w = TUD[n].shape[1]; h = (SOL.get(n) or (0, 10))[1]; L = []
        if not hasattr(s, "dt"): I = Image.new("L", (s.W, s.H)); D = ImageDraw.Draw(I); [D.line([(x * T, y * T) for x, y in l], fill=255, width=6) for l in s.trilha]; s.dt = nd.distance_transform_edt(np.array(I) == 0)
        for v in np.arange(2.2, d - .4, .5):
            for u in np.arange(1.2, c - 1, .5):
                x, y = (a + u) * T, (b + v) * T; ix, iy = int(x), int(y)
                if s.G[int((y - 4) // T), int(x // T)] or s.G[int((y - h) // T), int((x - w * .42) // T)] or s.G[int((y - 4) // T), int((x + w * .42) // T)] or s.dt[min(s.H - 1, iy), ix] < longe + w * .32: continue
                if lado and not lado(u / c, v / d): continue
                L.append((min(u, c - u, v * .8, (d - v) * 1.7) + s.R.rand() * 1.6, x, y))
        H_, vis = TUD[n].shape[0], [(p[2] - TUD[p[1]].shape[1] / 2, p[3] - TUD[p[1]].shape[0], *TUD[p[1]].shape[1::-1], p[1]) for p in s.P if p[0] != "sol" and TUD[p[1]].shape[0] > 24]      # nem na imagem uma peça cobre a outra
        for _, x, y in sorted(L):
            if any((min(x + w / 2, a_ + c_) - max(x - w / 2, a_)) > 5 and (min(y, b_ + d_) - max(y - H_, b_)) > 5 for a_, b_, c_, d_, _n in vis): continue
            if s.poe(n, x, y, s.R.rand() < .5 if re.match("(a|ped|tro|tco|arb|esp|flor|os|cog|toca|gig)", n) else 0, mg=mg): nota and s.nota(nota, x + (e[0] if e else 0), y + (e[1] if len(e) > 1 else 0), *e[2:]); return 1
        print("sem lugar", n, rc); return 0
    def lagoa(s, n, x, y): a = LAG[n]; h, w = a.shape[:2]; r = (x - w / 2 - 14, y - h - 12, w + 28, h + 24); ok = not any(r[0] < q[0] + q[2] and r[0] + r[2] > q[0] and r[1] < q[1] + q[3] and r[1] + r[3] > q[1] for q in s.sol + s.livre) and not s.G[int((y - h) // T):int(y // T) + 1, int((x - w / 2) // T):int((x + w / 2) // T) + 1].any(); ok and (s.lag.append((n, x, y)), s.sol.append((x - w / 2, y - h, w, h)), s.P.append(["sol", "", round(x), round(y - h * .30), 0, round(w * .80), round(h * .40)])); return ok
    def piso(s, chao, trilha, larg, mistura, orla):
        H, W, G = s.H, s.W, s.G; yy, xx = np.mgrid[:H, :W].astype(np.int32); sd = s.seed
        P = np.kron(G, np.ones((T, T), np.float32)); c = nd.gaussian_filter(P, 9) + (ruido(H, W, 20, sd) - .5) * .30 + (ruido(H, W, 6, sd + 1) - .5) * .10; PAR = c > .5
        lb, n = nd.label(~PAR); PAR = ~np.isin(lb, 1 + np.flatnonzero(nd.sum(~PAR, lb, range(1, n + 1)) > 5000)); lb, n = nd.label(PAR); PAR = np.isin(lb, 1 + np.flatnonzero(nd.sum(PAR, lb, range(1, n + 1)) > 3000)); d = nd.distance_transform_edt(~PAR).astype(np.float32); dp = nd.distance_transform_edt(PAR).astype(np.float32); s.PAR, s.dp = PAR, dp
        gr, ba = GR[esp(yy, 760), esp(xx, 900)] * s.cor[0], BA[esp(yy, 760), esp(xx, 900)] * s.cor[1]; m = np.clip((ruido(H, W, 70, sd + 2) * .7 + ruido(H, W, 17, sd + 3) * .3 - mistura) * 5 + .5, 0, 1)[..., None]; M = gr * (1 - m) + ba * m
        I = Image.new("L", (W, H)); D = ImageDraw.Draw(I); [D.line([(x * T, y * T) for x, y in l], fill=255, width=larg, joint="curve") for l in trilha]; ca = nd.gaussian_filter(np.array(I).astype(np.float32) / 255, 8) + (ruido(H, W, 24, sd + 4) - .5) * .75 + (ruido(H, W, 8, sd + 5) - .5) * .4; pe = s.PEd[esp(yy, 380), esp(xx, 900)] * s.cor[2]; t = (ca > .56) & ~PAR; bd = nd.binary_dilation(t, iterations=2) & ~t & ~PAR; M[t] = pe[t]; M[bd] *= .74; s.tri = ca
        M *= (.80 + .34 * ruido(H, W, 90, sd + 6))[..., None]; M *= np.clip(.52 + d / 62, 0, 1)[..., None]                                                  # beirada da clareira mais escura
        mata = np.array(Image.open(B + "endless/gyp-mata-t.png").convert("RGB")).astype(np.float32); F = mata[yy % 512, xx % 512] * .42 * orla + gr * .30; F *= np.clip(1 - dp / 190, .10, 1)[..., None]; k = np.clip(dp / 10, 0, 1)[..., None]; M = np.where(PAR[..., None], gr * .46 * (1 - k) + F * k, M); s.M = M; s.yy, s.xx = yy, xx
        for i, x, y in s.covas:                                                 # covas: assadas no chão (ficam abaixo dos pés)
            a = COV[f"cova{i}"]; h, w = a.shape[:2]; X, Y = int(x - w // 2), int(y - h); ya, yb, xa, xb = max(0, Y - 10), Y + h + 10, max(0, X - 14), X + w + 14; e = ((xx[ya:yb, xa:xb] - x) / (w * .62)) ** 2 + ((yy[ya:yb, xa:xb] - y + h * .45) / (h * .66)) ** 2; M[ya:yb, xa:xb] *= np.clip(.66 + e * .3, 0, 1)[..., None]; z = M[Y:Y + h, X:X + w]; e = a[..., 3] > 0; z[e] = a[e][:, :3] * .92
        for n, x, y in s.lag:                                                   # poças: assadas no chão, com a beirada escura
            a = LAG[n]; h, w = a.shape[:2]; X, Y = int(x - w // 2), int(y - h); z = M[Y:Y + h, X:X + w]; e = a[..., 3] > 0; z[e] = a[e][:, :3]
        R = s.R
        if s.pega:                                                              # pegadas descalças que seguem a trilha
            for l in s.trilha:
                for (x0, y0), (x1, y1) in zip(l, l[1:]):
                    L_ = np.hypot(x1 - x0, y1 - y0) * T; n = int(L_ / 21); ux, uy = (x1 - x0) * T / L_, (y1 - y0) * T / L_; hor = abs(ux) > abs(uy); ida = R.rand() < .5; sg = 1 if ida else -1; cl = R.randint(-9, 10)
                    for i in range(1, n):
                        if ((i + 7) // 9) % 3 == 0: continue                    # some e volta
                        ld = 1 if i % 2 else -1; x, y = x0 * T + ux * 21 * i - uy * (ld * 5 * sg + cl), y0 * T + uy * 21 * i + ux * (ld * 5 * sg + cl); q = PEG if ld > 0 else PEG[:, ::-1]; q = np.rot90(q, (3 if ux * sg > 0 else 1) if hor else (2 if uy * sg > 0 else 0)); h, w = q.shape; X, Y = int(x - w / 2), int(y - h / 2)
                        if X < 0 or Y < 1 or X + w > W or Y + h + 1 > H or not t[Y:Y + h, X:X + w].all(): continue
                        z = M[Y:Y + h + 1, X:X + w]; qq = np.pad(q, ((0, 1), (0, 0))); b = np.roll(qq, 1, 0) & ~qq; z[qq] *= .5; z[b] *= 1.3
        for _ in range(int((~PAR).sum() / 9000) if s.miu else 0):               # miudezas do pacote: ossos, cogumelos e mato, sem corpo
            n = s.miu[R.randint(len(s.miu))]; a = MIU[n]; h, w = a.shape[:2]; x, y = R.randint(4, W - 60), R.randint(60, H - 4)
            if PAR[y, x] or PAR[y, x + w] or d[y, x] < 12 or t[y - 3, x + w // 2] or any(q[0] - w - 4 < x < q[0] + q[2] + 4 and q[1] - 4 < y < q[1] + q[3] + h for q in s.sol): continue
            z = M[y - h:y, x:x + w]; e = a[..., 3] > 0; z[e] = a[e][:, :3]; M[y - 1:y + 1, x + w // 4:x + w - w // 4][~e[-2:, w // 4:w - w // 4]] *= .72
        for _ in range(int((~PAR).sum() / 5200)):                               # folhas, ossinhos, tufos e seixos miúdos
            x, y = R.randint(4, W - 30), R.randint(20, H - 4)
            if PAR[y, x] or d[y, x] < 10: continue
            n, kk = [("sv:seca1", .8), ("sv:seca2", .8), ("sv:seca3", .8), ("sv:seca4", .8), ("sv:moita2", .7), ("up:pedras", .32), ("sv:galho1", .5)][R.randint(7)]; a = MI.setdefault(n, tom(esc(AT[n], kk), (.56, .62, .74), .55)); h, w = a.shape[:2]
            if y - h > 0 and x + w < W: z = M[y - h:y, x:x + w]; e = a[..., 3] > 0; z[e] = a[e][:, :3]; M[y - 1:y + 1, x + w // 4:x + w - w // 4][~e[-2:, w // 4:w - w // 4]] *= .72
    def bosque(s, dens=1.):
        """árvores secas: assadas no fundo da mata e soltas (com profundidade) na beira"""
        R = s.R; L = []
        for y in range(10, s.H + 40, 34):
            for x in range(0, s.W, 40):
                X, Y = x + R.randint(-15, 16), y + R.randint(-12, 13); px, py = min(s.W - 1, max(0, X)), min(s.H - 1, max(0, Y))
                if s.PAR[py, px] and s.dp[py, px] > 9 and s.dp[py, px] < 230: L.append((Y, X, s.dp[py, px]))
        H = s.H
        for Y, X, D in sorted(L):
            n = f"a{s.arvs[R.randint(len(s.arvs))]}"; a = ARV[n]; h, w = a.shape[:2]; sul = s.PAR[min(H - 1, max(0, Y)) :min(H, Y + 64), min(s.W - 1, max(0, X))].all() if Y < H - 1 else True; acima = Y - 60 > 0 and not s.PAR[max(0, Y - 60):max(1, Y - 20), min(s.W - 1, max(0, X))].all()
            if D < 62:
                if s.tapa(n, X, Y) or any(abs(X - x) < 120 and y - 130 < Y < y + 60 for x, y in s.gig): continue
                if s.mato and D < 34 and R.rand() < .26: m = s.mato[R.randint(len(s.mato))]; s.tapa(m, X, Y) or any(abs(q[0] + q[2] / 2 - X) < 30 + q[2] / 2 and Y - 66 < q[1] + q[3] < Y for q in s.sol) or s.P.append([ONDE[m], m, X, Y, int(R.rand() < .5)]); continue
                if s.tumulos and D < 40 and R.rand() < s.tumulos: s.P.append(["tomb", f"l{R.randint(9)}", X, Y, int(R.rand() < .5)]); continue
                if acima and any(abs(q[0] + q[2] / 2 - X) < w * .5 + q[2] * .3 and Y - h < q[1] + q[3] < Y for q in s.sol): continue      # copa que taparia um túmulo da clareira
                if R.rand() < (.62 if not acima else .34) * dens: s.P.append(["arv", n, X, Y, int(R.rand() < .5)])
            elif R.rand() < .86:
                lz = max(.16, .74 - D / 300); x0, y0 = X - w // 2, Y - h; aa, bb, cc, ee = max(0, -x0), max(0, -y0), min(w, s.W - x0), min(h, H - y0)
                if cc > aa and ee > bb: z = s.M[y0 + bb:y0 + ee, x0 + aa:x0 + cc]; q = a[bb:ee, aa:cc]; e = q[..., 3] > 0; z[e] = q[e][:, :3] * lz
    def grava(s):
        for y in range(0, s.H, 512):
            for x in range(0, s.W, 512): im8(s.M[y:y + 512, x:x + 512]).quantize(200, dither=0).save(f"{O}{s.pre}-{x // 512}-{y // 512}.png", optimize=True)
        return {"cols": s.cols, "rows": s.rows, "p": sorted(s.P, key=lambda p: p[3]), "pt": s.pt}
MI = {}; MIU = {f"c{i}": tom(esc(pk(3, x, y, 1, 1), .6), (.56, .58, .74), .7) for i, (x, y) in enumerate(((15, 2), (15, 3), (14, 6), (15, 6), (14, 14), (15, 14)))} | {f"o{i}": tom(esc(pk(3, x, y, 1, 1), .62), (.62, .64, .76), .6) for i, (x, y) in enumerate(((14, 4), (15, 4), (14, 5), (14, 13), (15, 12)))} | {f"h{i}": tom(esc(pk(6, x, y, 1, 1), .8), (.66, .70, .86), .7) for i, (x, y) in enumerate(((13, 2), (12, 7), (12, 8), (13, 8), (15, 6), (12, 15)))}
# ════ CEMITÉRIO ════
SA = {"cr-00": (4, 36, 18, 14), "cr-05": (28, 37, 26, 11), "cr-01": (28, 56, 26, 17), "cr-02": (28, 10, 22, 16), "cr-07": (56, 6, 22, 17), "cr-03": (60, 35, 22, 17), "cr-06": (60, 60, 24, 17), "cr-08": (90, 62, 22, 17), "cr-09": (86, 7, 24, 16), "cr-04": (94, 30, 28, 24), "cr-int": (4, 80, 10, 7)}
CO = [(22, 41, 6, 3), (54, 41, 6, 3), (82, 42, 12, 3), (38, 26, 3, 11), (38, 48, 3, 8), (50, 14, 6, 3), (68, 23, 3, 12), (54, 66, 6, 3), (70, 52, 3, 8), (84, 68, 6, 3), (78, 13, 8, 3), (100, 23, 3, 7), (102, 54, 3, 8)]
def pendura(s, i, x, y, q): dx, h = ((-58, 128), (-73, 104), (50, 99))[i % 3]; s.nota("gaiola", x + (-dx if i % 2 else dx), y + 4, q, h)      # gaiola presa no galho: pé no chão, quadro, altura do galho
def cemiterio():
    C, L = 128, 92; G = np.ones((L, C), bool); R = np.random.RandomState(8); mu = {k: [] for k in SA}
    for x, y, w, h in [*SA.values(), *CO]: G[y:y + h, x:x + w] = 0
    cor = np.zeros_like(G); [cor.__setitem__((slice(y - 1, y + h + 1), slice(x - 1, x + w + 1)), 1) for x, y, w, h in CO]
    for k, (x, y, w, h) in SA.items():                                          # clareiras arredondadas e tortas: nada de canto reto
        if k == "cr-int": continue
        f = R.rand(8) * 6.3
        for r in range(h):
            for c in range(w):
                u, v = (c + .5) / w * 2 - 1, (r + .5) / h * 2 - 1; an = np.arctan2(v, u); lim = 1.02 + .07 * np.sin(an * 3 + f[0]) + .06 * np.sin(an * 5 + f[1])
                if (abs(u) ** 3.2 + abs(v) ** 3.2) ** (1 / 3.2) > lim and not cor[y + r, x + c] and not (k == "cr-02" and r < 8 and 3 < c < w - 4): G[y + r, x + c] = 1; mu[k].append([x + c, y + r, 1, 1])
    fund = G.copy(); x, y, w, h = SA["cr-int"]; fund[y - 3:y + h + 3, x - 3:x + w + 3] = 1
    s = Fase("cm", fund, 21, (np.array((.84, .98, 1.08)), np.array((.72, .74, .86)), np.array((.68, .74, .92)))); RR = s.R
    for a, b, c, d in CO: s.livre.append((a * T - 20, b * T - 20, c * T + 40, d * T + 40))
    for k, (a, b, c, d) in SA.items(): s.livre.append(((a + c / 2) * T - 44, (b + d / 2) * T - 40, 88, 80))                                          # o centro da sala é onde o herói volta ao carregar
    X = lambda k, u: (SA[k][0] + u) * T; Y = lambda k, v: (SA[k][1] + v) * T; lp = lambda: f"l{RR.randint(15)}"
    def fila(k, v, us, cov=0.):
        for u in us: (RR.rand() < cov and s.cova(RR.randint(4), X(k, u), Y(k, v) + 30)) or s.poe(lp(), X(k, u) + RR.randint(-5, 6), Y(k, v) + RR.randint(-5, 6), RR.rand() < .5)
    def cerca(k, u, v, n, falha=.25):
        w = OBJ["gr0"].shape[1] - 2; x = X(k, u); s.poe("pilar", x - 12, Y(k, v) + 3, mg=0)
        for i in range(n): s.poe("gr1" if RR.rand() < falha else "gr0", x + w / 2 + i * w, Y(k, v), mg=-4)
        s.poe("pilar", x + n * w + 12, Y(k, v) + 3, mg=0)
    for k in SA: (k in ("cr-01", "cr-09")) and [(s.pz.append((X(k, u), Y(k, v))), s.livre.append((X(k, u) - 24, Y(k, v) - 26, 48, 50))) for u, v in ((4.5, 4.5), (SA[k][2] - 4.5, 4.5), (SA[k][2] / 2 + .5, SA[k][3] - 2.5))]      # braseiros do desafio da sala
    s.PEd = CA; s.arvs = [*range(9), *range(21, 27)]; s.mato = ["esp0", "esp1", "esp2", "l10", "l12"]; s.miu = ["o0", "o1", "o2", "o3", "h3", "h4", "c0"]
    c = lambda k: (SA[k][0] + SA[k][2] / 2, SA[k][1] + SA[k][3] / 2); h = 42.5
    s.trilha = [[(12, h), (41, h), (71, h), (108, h + 1)], [(39.5, h), (39.5, 19)], [(39.5, h), (39.5, 64), (57, 67.5), (72, 67.5), (101, 69.5), (103.5, 56), (108, 46)], [(39.5, 17), (52, 15.5), (67, 14.5), (82, 14.5), (98, 15), (101.5, 26), (106, 40)], [(69.5, 15), (69.5, h), (71.5, 56), (71.5, 67)]]
    k = "cr-00"; s.poe("anjo0", X(k, 3.4), Y(k, 3.4)); fila(k, 2.9, (5.4, 7.4, 12, 14)); fila(k, 11.6, (3.6, 5.6, 7.6, 12.2, 14.2)); s.poe("poste", X(k, 15.9), Y(k, 4.6)); s.nota("luz", X(k, 15.9), Y(k, 4.6) - 62); s.nota("corvo", X(k, 9), Y(k, 2.6)); s.livre.append((8.5 * T, 40.5 * T, 7 * T, 5 * T))
    k = "cr-05"
    for u in (3.5, 9, 17, 22.5): (s.poe("anjo0", X(k, u), Y(k, 2.7)) and s.nota("anjo", X(k, u), Y(k, 2.7))); (s.poe("anjo0", X(k, u), Y(k, 10.1)) and s.nota("anjo", X(k, u), Y(k, 10.1)))
    fila(k, 2.4, (6.2, 19.8)); fila(k, 9.9, (6.2, 19.8)); s.nota("mulher", X(k, 24), Y(k, 5.4)); s.nota("vulto", X(k, 13), Y(k, 1))
    k = "cr-01"
    for v, us in ((3, (4, 6, 8, 15, 17, 19, 21)), (5.2, (7, 16, 18)), (13.8, (4.4, 6.4, 8.4, 15.6, 17.6, 19.6, 21.6))): fila(k, v, us, .22)
    for i, (u, v) in enumerate(((5, 7.4), (20.6, 7.6), (8.4, 11), (19.6, 13.4))): s.cova(i % 4, X(k, u), Y(k, v))
    s.poe("caixA", X(k, 23.2), Y(k, 13.4)); s.poe("carro", X(k, 3.2), Y(k, 11.4)); s.nota("menina", X(k, 11.6), Y(k, 14.4)); s.poe("l7", X(k, 11.6), Y(k, 13.6)); s.poe("toco", X(k, 14.6), Y(k, 15.2))
    k = "cr-02"; s.livre.append((X(k, 5), Y(k, 0), 12 * T, 7.4 * T)); fila(k, 9.2, (3.2, 18.6)); s.poe("poco", X(k, 4.6), Y(k, 12.6)); s.poe("espant", X(k, 17.2), Y(k, 12.4)); s.poe("g1", X(k, 19.4), Y(k, 7.2)); s.nota("vulto", X(k, 20), Y(k, 9)); s.nota("menina", X(k, 16), Y(k, 13.6)); s.poe("poste", X(k, 7), Y(k, 9.2)); s.nota("luz", X(k, 7), Y(k, 9.2) - 62)
    k = "cr-07"; s.poe("capela", X(k, 11), Y(k, 5.1)); s.nota("luz", X(k, 11), Y(k, 3.2)); s.poe("sino", X(k, 16), Y(k, 5.2)); s.nota("sino", X(k, 16), Y(k, 5.2)); s.poe("caixT", X(k, 6), Y(k, 5)); s.poe("carro", X(k, 18.8), Y(k, 8)); [s.poe("vela", X(k, u), Y(k, 6.1)) and s.nota("vela", X(k, u), Y(k, 6.1)) for u in (8.3, 13.7)]
    cerca(k, 2.2, 13.9, 2); cerca(k, 14.6, 13.9, 2); fila(k, 11.4, (3.4, 18.4)); s.nota("mulher", X(k, 11), Y(k, 6.4)); 
    k = "cr-03"; cerca(k, 2.6, 5.2, 3); cerca(k, 13.2, 5.2, 2); s.poe("gate", X(k, 10.6), Y(k, 5.4), sol=0); fila(k, 2.8, (4.4, 6.4, 8.4, 13.4, 15.4, 17.4)); fila(k, 14.6, (4, 6, 8, 14.4, 16.4, 18.4)); fila(k, 12.6, (7.2, 15.2)); s.cova(1, X(k, 4.4), Y(k, 11)); s.cova(2, X(k, 17.8), Y(k, 11.2)); s.nota("portao", X(k, 10.6), Y(k, 5.4)); s.nota("vulto", X(k, 20), Y(k, 3)); s.poe("anjo0", X(k, 19.4), Y(k, 8.2)) and s.nota("anjo", X(k, 19.4), Y(k, 8.2))
    k = "cr-06"
    for i, (u, v) in enumerate(((4.4, 5), (9.6, 4.4), (18.8, 4.8), (5, 11.6), (14.8, 14.4), (20, 11.4))): s.cova((1, 2, 2, 0, 2, 1)[i], X(k, u), Y(k, v))
    for u, v, n in ((14.2, 4, "ossos"), (2.9, 8.4, "ossos2"), (21.6, 8, "ossos"), (9, 14.8, "ossos2"), (18, 15.3, "caixD")): s.poe(n, X(k, u), Y(k, v))
    s.poe("carro", X(k, 6.6), Y(k, 15)); s.nota("mulher", X(k, 20), Y(k, 14)); s.nota("corvo", X(k, 14), Y(k, 4))
    k = "cr-08"
    for i, (u, v) in enumerate(((4.4, 5.6), (11, 4.6), (17.8, 5.8), (5.4, 13.6), (17.2, 13.8))): s.poe(f"g{i % 3}", X(k, u), Y(k, v), i % 2) and pendura(s, i, X(k, u), Y(k, v), (0, 1, 2, 0, 1)[i])
    s.poe("toco", X(k, 8), Y(k, 15)); s.poe("barri", X(k, 20), Y(k, 9.6)); s.nota("vulto", X(k, 2), Y(k, 9)); s.nota("menina", X(k, 11), Y(k, 13))
    k = "cr-09"
    for u, v, n in ((7.3, 5.4, "mausB"), (12, 4.8, "maus"), (16.7, 5.4, "mausC"), (5.4, 13.8, "mausA")): s.poe(n, X(k, u), Y(k, v)) and s.nota("mausoleu", X(k, u), Y(k, v))
    s.poe("mausB", X(k, 19), Y(k, 14)) and s.nota("mausoleu", X(k, 19), Y(k, 14)); [s.poe("anjo0", X(k, u), Y(k, v)) and s.nota("anjo", X(k, u), Y(k, v)) for u, v in ((9.65, 6.5), (14.35, 6.5))]; s.nota("vulto", X(k, 22), Y(k, 8)); s.poe("poste", X(k, 9.4), Y(k, 14)); s.nota("luz", X(k, 9.4), Y(k, 14) - 62)
    k = "cr-04"
    for u, v, n in ((4.4, 4.4, "ossos"), (9, 3.3, "ossos2"), (18, 3.2, "ossos"), (23.6, 4.6, "ossos2"), (3.6, 18.6, "ossos2"), (24.4, 18.4, "ossos"), (14, 21.8, "ossos2"), (20.4, 21, "caixD")): s.poe(n, X(k, u), Y(k, v))
    for u, v in ((6.6, 5.6), (21, 5.4), (6.4, 20.4)): s.poe("cruzG", X(k, u), Y(k, v))
    # peças do pacote: poucas por clareira, na beira, longe da trilha e dos enigmas
    for k, n, *e in (("cr-00", "obl"), ("cr-01", "san1"), ("cr-01", "est1"), ("cr-02", "tco0"), ("cr-02", "azul", "luzA", 0, -44), ("cr-07", "altF", "luzV", 0, -66), ("cr-07", "san0"), ("cr-03", "est0"), ("cr-03", "obl"), ("cr-06", "altS"), ("cr-06", "mao9"), ("cr-08", "toca0"), ("cr-08", "san1"), ("cr-09", "est0"), ("cr-09", "azul", "luzA", 0, -44), ("cr-04", "trono"), ("cr-04", "est1"), ("cr-04", "torso")): s.acha(SA[k], n, *e)
    s.piso(None, s.trilha, 58, .60, np.array((.62, .78, .96)))
    s.tumulos = .30; s.bosque(); return s, G, mu
# ════ FLORESTA MORTA ════
def morta():
    G = np.array([[c == "#" for c in l] for l in json.load(open("scripts/refloresta-grades.json"))["morta"]]); s = Fase("fm", G, 47, (np.array((.80, .80, .98)), np.array((.74, .68, .84)), np.array((1.62, 1.52, 1.72)))); R = s.R; r = {"00": (8, 6, 12, 12), "10": (29, 7, 14, 10), "20": (50, 5, 16, 12), "01": (6, 25, 16, 10), "11": (30, 24, 12, 12), "21": (51, 25, 14, 10), "02": (6, 45, 16, 11), "12": (29, 44, 14, 12), "22": (50, 45, 16, 11)}
    co = [(42, 29, 9, 3), (35, 17, 3, 7), (13, 18, 3, 7), (57, 17, 2, 8), (22, 29, 8, 3), (20, 11, 9, 3), (13, 35, 3, 10), (35, 36, 3, 8), (57, 35, 3, 10), (22, 49, 7, 3), (43, 49, 7, 3)]
    for a, b, c, d in co: s.livre.append((a * T - 14, b * T - 14, c * T + 28, d * T + 28))
    for a, b, c, d in r.values(): s.livre.append(((a + c / 2) * T - 40, (b + d / 2) * T - 36, 80, 72))
    for x, y in json.load(open("scripts/terror-enigmas.json")): s.livre.append((x * T - 34, y * T - 38, 68, 72)); s.pz.append((x * T, y * T))                                    # enigmas, baús e altares ficam livres
    s.livre.append((12.5 * T, 30 * T, 3.5 * T, 4 * T)); X = lambda k, u: (r[k][0] + u) * T; Y = lambda k, v: (r[k][1] + v) * T; lp = lambda: f"l{R.randint(15)}"
    s.PEd = TR; s.pega = 1; s.arvs = [*range(9, 21), *range(9, 21), 26, 0, 2, 5, 7]; s.mato = ["arb0", "arb1", "arb2", "arb3", "arb4", "arb5", "esp2", "esp3", "tco2"]; s.miu = ["c0", "c1", "c2", "c3", "c4", "c5", "o1", "o3", "h0", "h1", "h2", "h3", "h5"]
    s.trilha = [[(14.5, 31), (14.5, 12), (30, 12.5), (36.5, 12.5), (36.5, 52)], [(14.5, 30.5), (58, 30.5)], [(58, 12), (58, 50.5)], [(14.5, 30), (14.5, 50.5), (58, 50.5)]]
    def t(k, n, u, v, nota=None, *e): return s.poe(n, X(k, u), Y(k, v), R.rand() < .5 if n[0] in "alg" and not n.startswith("anjo") else 0) and nota and s.nota(nota, X(k, u), Y(k, v), *e)
    k = "00"; t(k, "g0", 2.2, 3.4); t(k, "espant", 9.9, 3); t(k, "a5", 10.2, 9.4); t(k, "l6", 1.8, 9.6); s.nota("corvo", X(k, 6), Y(k, 2)); s.nota("vulto", X(k, 11), Y(k, 4)); s.nota("mulher", X(k, 6), Y(k, 3))
    k = "10"; t(k, "maus", 11, 3.4, "mausoleu"); t(k, "caixV", 2.2, 7.4); t(k, "ossos2", 12, 8.6); s.cova(2, X(k, 2.6), Y(k, 9.4)); t(k, "a3", 12.9, 6)
    k = "20"; [t(k, n, u, v) for n, u, v in (("ossos", 2.2, 3.6), ("ossos2", 13.8, 3.4), ("cruzG", 1.8, 9.6), ("cruzG", 14.3, 9.4), ("ossos2", 2.4, 11.3))]; [t(k, "vela", u, v, "vela") for u, v in ((5.4, 3), (10.6, 3))]
    k = "01"; [t(k, lp(), u, v) for u, v in ((11.4, 2.3), (13.6, 2.5), (11.6, 4.4), (14, 4.6), (1.6, 2.6), (1.5, 6))]; t(k, "anjo0", 15, 7.9, "anjo"); s.cova(0, X(k, 13.4), Y(k, 9.5)); t(k, "gr0", 3.4, 1.5); t(k, "gr1", 12.6, 1.4)
    k = "11"; t(k, "ruinA", 9.6, 2.6); t(k, "obel", 1.4, 4.9); t(k, "obel", 10.7, 6.2); t(k, "caixD", 9.8, 10.9); t(k, "ruinB", 2.4, 11.5); s.nota("sino", X(k, 9), Y(k, 3)); s.nota("mulher", X(k, 9.4), Y(k, 9))
    k = "21"; t(k, "ossos", 11.6, 2.6); t(k, "ossos2", 12.4, 8.6); t(k, "ossos2", 9.9, 9.4); t(k, "a4", 12.9, 5.6); s.nota("vulto", X(k, 13), Y(k, 2))
    k = "02"
    for i, (u, v) in enumerate(((3, 4.2), (12.8, 3.8), (13.2, 9.8), (3.2, 10.2))): s.poe(f"g{i % 3}", X(k, u), Y(k, v), i % 2) and pendura(s, i, X(k, u), Y(k, v), (0, 2, 1, 0)[i])
    s.nota("menina", X(k, 9.6), Y(k, 9)); t(k, "toco", 6.3, 2.7)
    k = "12"; [t(k, n, u, v) for n, u, v in (("ossos", 1.9, 3.3), ("ossos", 12.1, 3.4), ("ossos2", 1.7, 10.6), ("ossos2", 12.4, 10.5), ("caixA", 1.4, 7.9), ("caixT", 11.9, 7.6))]; s.cova(1, X(k, 4.6), Y(k, 11.3)); s.cova(2, X(k, 10.4), Y(k, 11.4))
    k = "22"; t(k, "anjo0", 2.3, 3.4, "anjo"); t(k, "anjo0", 13.6, 3.4, "anjo"); t(k, "a5", 2, 9.6); t(k, "cruzG", 7.3, 2.3); t(k, "l8", 4.6, 9.9); t(k, "l3", 10.4, 9.9); s.nota("corvo", X(k, 7.3), Y(k, 2.3)); s.nota("menina", X(k, 11), Y(k, 8)); s.nota("vulto", X(k, 15), Y(k, 6))
    # peças grandes que perderam o lugar para os enigmas: procuram outro canto da própria sala, longe da trilha
    tr = lambda x, y: any(abs(x - a * T) < 78 for a in (14.5, 36.5, 58)) or any(-60 < y - b * T < 40 for b in (12.3, 30.5, 50.5)); tem = lambda n: sum(p[1] == n for p in s.P)
    def busca(k, n, nota, v0, v1, *e):
        A, B, C, D = r[k]; c = [(u / 2, v / 2) for v in range(int(v0 * 2), int(v1 * 2)) for u in range(3, C * 2 - 2)]; R.shuffle(c)
        for u, v in c:
            if not tr(X(k, u), Y(k, v)) and s.poe(n, X(k, u), Y(k, v)): (nota == "gaiola" and pendura(s, int(n[1]) + 3 * (int(n[1]) % 2), X(k, u), Y(k, v), e[0])) or (nota != "gaiola" and s.nota(nota, X(k, u), Y(k, v))); return 1
    print("extra", [busca(*q) for q in (("10", "maus", "mausoleu", 3, 5), ("22", "maus", "mausoleu", 3, 5), ("00", "maus", "mausoleu", 3, 5), ("21", "maus", "mausoleu", 3, 5), ("22", "anjo0", "anjo", 2, 10), ("22", "anjo0", "anjo", 2, 10), ("01", "anjo0", "anjo", 2, 10), ("11", "anjo0", "anjo", 2, 11), ("20", "anjo0", "anjo", 2, 10), ("00", "g0", "gaiola", 3, 9, 0), ("02", "g2", "gaiola", 4, 10, 0), ("21", "g0", "gaiola", 4, 9, 1))])
    for q, n in (("12", "lag1"), ("21", "lag1")): print("lagoa", q, any(not tr(X(q, u), Y(q, v)) and s.lagoa(n, X(q, u), Y(q, v)) for v in np.arange(3.5, r[q][3] - .5, .5) for u in np.arange(2.5, r[q][2] - 2, .5)))
    for u, v in ((54.5, 4.9), (19.6, 44.9), (53.6, 24.9)): s.P.append(["arv", "gig", round(u * T), round(v * T), 0]); s.gig.append((u * T, v * T))                         # árvore ancestral: dentro da mata, debruçada sobre a clareira
    for k, n, *e in (("00", "tro1"), ("00", "cogA", "luzA", 0, -24), ("10", "runa0", "luzA", 0, -24), ("10", "tro2"), ("20", "flor0"), ("01", "toca1"), ("01", "cogA", "luzA", 0, -24), ("10", "mao9"), ("22", "torso"), ("11", "runa1", "luzA", 0, -24), ("21", "ser"), ("21", "cogA", "luzA", 0, -24), ("02", "tro0"), ("02", "toca0"), ("02", "runa0", "luzA", 0, -24), ("12", "tco1"), ("12", "flor1"), ("22", "cogA", "luzA", 0, -24), ("22", "ped1")): s.acha(r[k], n, *e)
    s.piso(None, s.trilha, 50, .56, np.array((.86, .74, .96))); s.bosque(1.05); return s
if __name__ == "__main__":
    a, G, mu = cemiterio(); b = morta(); atlas(); D = {"cripta": a.grava(), "morta": b.grava()}
    L = {"salas": {k: {"r": v, "w": mu[k]} for k, v in SA.items()}, "cor": CO}
    open("scripts/source/terror-dados.js", "w").write("/* gerado por scripts/build_terror.py: peças [atlas, quadro, x, y do pé, virada, corpo (larg, alt)], pontos de susto e planta do cemitério */\nconst __TM = " + json.dumps(D, separators=(",", ":")) + ", __CM_PL = " + json.dumps(L, separators=(",", ":")) + ";\n")
    json.dump(["".join("#" if c else "." for c in l) for l in G], open("/tmp/cm_grade.json", "w"))
    for s, n in ((a, "cm"), (b, "fm")):
        I = im8(s.M).convert("RGBA")
        for p in sorted(s.P, key=lambda p: p[3]):
            if p[0] == "sol": continue
            q = im8(TUD[p[1]]); q = q.transpose(0) if p[4] else q; x, y = p[2] - q.width // 2, p[3] - q.height; I.alpha_composite(q.crop((max(0, -x), max(0, -y), q.width, q.height)), (max(0, x), max(0, y))) if x < I.width and y < I.height else 0
        I.convert("RGB").save(f"/tmp/{n}.png")
    print({k: (len(v["p"]), {t: len(q) for t, q in v["pt"].items()}) for k, v in D.items()})
