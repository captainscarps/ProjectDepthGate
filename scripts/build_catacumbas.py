#!/usr/bin/env python3
"""Catacumbas (p216.462): pisos, paredes e peças do pacote comprado "Catacombs Tileset" (CATACUMBAS_PACOTE=/tmp/catpack/…, fora do repositório; só a arte composta entra no jogo).
Só aparência: salas, portas, enigmas, baús e inimigos não mudam. Quem coloca as peças e dá os corpos é scripts/source/reforma.js. Uso: python3 -I scripts/build_catacumbas.py
Escala: herói com 48 px. Caixão ~58, coluna ~80, lápide até o peito, esqueleto no chão ~50, castiçal ~34."""
import glob, json, os, sys
import numpy as np
import scipy.ndimage as nd
from PIL import Image
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PK = os.environ.get("CATACUMBAS_PACOTE") or glob.glob("/tmp/catpack/*/")[0]; O = "assets/pixel-art/reforma/catacombs-"; C = 48
TB = {i: Image.open(f"{PK}/tile-B-0{i}.png").convert("RGBA") for i in range(1, 6)}
L = json.load(open("scripts/reforma-fases.json"))["catacombs"]; R = np.random.RandomState(4)
def corte(t, x, y, w, h, solo=1):                                                # recorte em células; solo = só o desenho principal, sem sobra do vizinho
    a = np.array(TB[t].crop(tuple(round(v * C) for v in (x, y, x + w, y + h)))); a[a[..., 3] < 90] = 0
    if solo:
        l, k = nd.label(nd.binary_dilation(a[..., 3] > 0, iterations=2)); s = nd.sum(a[..., 3] > 0, l, range(1, k + 1)); a[~np.isin(l, [i + 1 for i in range(k) if s[i] > s.max() * (.5 if solo == 1 else .02)])] = 0
    im = Image.fromarray(a); return im.crop(im.getbbox())
def tom(a, s, m): a = a.astype(float); g = a[..., :3].mean(2, keepdims=True); a[..., :3] = np.clip((g + (a[..., :3] - g) * s) * np.array(m), 0, 255); return a
limpa = lambda a: Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def esc(im, k):                                                                  # reduz sem borrar a borda: cor pré-multiplicada, contorno firme e escurecido
    a = np.array(im).astype(float); a[..., :3] *= a[..., 3:] / 255; f = lambda c: np.array(Image.fromarray(c.astype(np.float32)).resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)); z = np.stack([f(a[..., i]) for i in range(4)], -1); al = z[..., 3:]; z[..., :3] = z[..., :3] / np.maximum(al, 1) * 255
    m = al[..., 0] > 118; z[..., 3] = m * 255.; b = m & ~nd.binary_erosion(m, border_value=0); z[b, :3] *= .62; return limpa(z)
def ruido(h, w, e, s): r = np.random.RandomState(s).rand(h // e + 3, w // e + 3); return nd.zoom(r, e, order=3)[:h, :w]
T32 = lambda t, x, y, w, h: np.array(TB[t].crop((x * C, y * C, (x + w) * C, (y + h) * C)).resize((w * 32, h * 32), Image.LANCZOS).convert("RGB")).astype(float)
# ── pisos ──
def quilt(src, W, H, p=64, ov=20, seed=3):                                       # remonta o calçamento com recortes unidos pelo corte de menor diferença: não se vê repetição
    rs = np.random.RandomState(seed); h, w = src.shape[:2]; ok = [(y, x) for y in range(0, h - p + 1, 2) for x in range(0, w - p + 1, 2)]; o = np.zeros((H + p, W + p, 3)); st = p - ov
    for Y in range(0, H, st):
        for X in range(0, W, st):
            al = o[Y:Y + p, X:X + p]; cand = [ok[rs.randint(len(ok))] for _ in range(90)]; best = min(cand, key=lambda c: (((src[c[0]:c[0] + p, c[1]:c[1] + ov] - al[:, :ov]) ** 2).sum() if X else 0) + (((src[c[0]:c[0] + ov, c[1]:c[1] + p] - al[:ov]) ** 2).sum() if Y else 0)); b = src[best[0]:best[0] + p, best[1]:best[1] + p]; m = np.ones((p, p), bool)
            for lado in ((1,) if X else ()) + ((0,) if Y else ()):
                e = ((b - al) ** 2).sum(2); e = e[:, :ov] if lado else e[:ov].T; c = e.copy()
                for i in range(1, p): c[i] += np.minimum(np.minimum(np.r_[1e12, c[i - 1, :-1]], c[i - 1]), np.r_[c[i - 1, 1:], 1e12])
                k = int(c[-1].argmin())
                for i in range(p - 1, -1, -1):
                    if lado: m[i, :k] = 0
                    else: m[:k, i] = 0
                    if i: a = max(0, k - 1); k = a + int(c[i - 1, a:k + 2].argmin())
            al[m] = b[m]
    return o[:H, :W]
rep = lambda a: np.tile(a, (2, 2, 1))
LJ = T32(2, 0, 4, 4, 4); IR = T32(2, 4, 4, 2, 4); QB = T32(2, 6, 4, 2, 4); TE = T32(2, 12, 4, 4, 4); N_ = 704
lisa = np.zeros((N_, N_, 3))
for y in range(0, N_, 32):
    for x in range(0, N_, 32): i, j = R.randint(4, size=2); c = LJ[i * 32:i * 32 + 32, j * 32:j * 32 + 32]; lisa[y:y + 32, x:x + 32] = c * R.uniform(.92, 1.06)
PISO = {"lisa": lisa, "irreg": quilt(rep(IR), N_, N_, seed=3), "quebrado": quilt(np.concatenate([rep(QB)[:, :128], rep(IR)[:, :128]], 1), N_, N_, seed=5), "terra": quilt(TE, N_, N_, 72, 24, seed=7)}
COR = {"lisa": (.42, (.60, .60, .62)), "irreg": (.42, (.56, .555, .58)), "quebrado": (.42, (.54, .53, .555)), "terra": (.55, (.66, .64, .61))}
PISO = {k: tom(v, *COR[k]) for k, v in PISO.items()}
SALA = {"entrada": "irreg", "salao": "irreg", "ruinas": "quebrado", "santuario": "lisa", "arena": "quebrado", "trono": "lisa", "ossuario": "terra", "galeria": "irreg", "cripta": "lisa", "capela": "lisa"}
MOS = {"az": T32(2, 8, 6, 2, 2), "lar": T32(2, 10, 6, 2, 2)}; LAJE = [T32(2, 8 + i, 4, 1, 2) for i in range(4)]
def embute(t, im, x, y, s=.72, mul=(.64, .61, .58), k=1):                         # peça assentada no piso: junta escura em volta
    im = np.array(limpa(im).resize((round(im.shape[1] * k), round(im.shape[0] * k)), Image.LANCZOS)).astype(float); h, w = im.shape[:2]; x, y = round(x - w / 2), round(y - h / 2); t[y - 1:y + h + 1, x - 1:x + w + 1] *= .5; t[y:y + h, x:x + w] = tom(im, s, mul); t[y:y + 1, x:x + w] *= .6; t[y + h - 1:y + h, x:x + w] *= .7
def bake(n, piso, w, h, seed, sala=1):
    oy, ox = np.random.RandomState(seed).randint(0, (N_ - h) // 32 + 1 or 1) * 32, np.random.RandomState(seed + 9).randint(0, max(1, (N_ - w) // 32 + 1)) * 32; t = PISO[piso][oy:oy + h, ox:ox + w].copy()
    if n in ("santuario", "capela"): embute(t, MOS["az" if n == "santuario" else "lar"], w / 2, h / 2 + (0 if n == "santuario" else 22), k=1.5)
    if n == "trono":
        for yy in (170, 266, 362): embute(t, MOS["lar"], w / 2, yy, k=1.34)
    if n == "cripta": [embute(t, LAJE[i % 2 + 2 * (i in (1, 4))], x, y, .5, (.56, .555, .58)) for i, (x, y) in enumerate(((180, 48), (300, 48), (64, 64), (416, 64), (180, 284), (300, 284)))]
    if n == "salao": [embute(t, LAJE[i % 2], x, y, .4, (.56, .55, .57)) for i, (x, y) in enumerate(((48, 130), (432, 180), (240, 250)))]
    d = np.minimum(np.minimum(np.arange(w), np.arange(w)[::-1])[None], np.minimum(np.arange(h), np.arange(h)[::-1])[:, None]).astype(float)
    t *= (1 + (ruido(h, w, 44, seed) - .5) * .30 + (ruido(h, w, 13, seed + 3) - .5) * .10)[..., None]      # umidade e sujeira
    if sala: t *= (np.clip(.58 + d / 46, 0, 1) * np.clip(.46 + np.arange(h) / 30, 0, 1)[:, None])[..., None]
    else: v = w <= 64; e = np.arange(w if v else h); k = np.clip(.55 + np.minimum(e, e[::-1]) / 22, 0, 1); t *= (k[None, :] if v else k[:, None])[..., None]
    return limpa(t)
sal = lambda im, n, q=176: im.quantize(q, dither=0).save(f"{O}{n}.png", optimize=True)
for i, s in enumerate(L["salas"]): sal(bake(s["id"], SALA[s["id"]], s["r"][2] * 32, s["r"][3] * 32, i + 1), s["id"])
cw = max(c[2] for c in L["cor"]) * 32; K = Image.new("RGB", (cw, sum(c[3] for c in L["cor"]) * 32)); Y = 0
for i, c in enumerate(L["cor"]): K.paste(bake("", "terra" if i in (8, 3) else "irreg", c[2] * 32, c[3] * 32, 50 + i, 0), (0, Y)); Y += c[3] * 32
sal(K, "cor")
# ── paredes: quadros de 32×64, aos pares ──  0-3 lisas · 4-7 rachadas · 8-15 nichos com caveira · 16-27 lóculos com ossos
pain = [(2, 6, 2), (2, 6, 0), (2, 4, 0), (2, 4, 2), (2, 8, 0), (2, 10, 0), (2, 8, 2), (2, 10, 2), (1, 12, 0), (1, 14, 0), (1, 12, 2), (1, 14, 2), (1, 12, 4), (1, 14, 4)]; FC = np.zeros((64, 64 * len(pain), 3))
base = T32(2, 6, 2, 2, 2)
for i, (t, x, y) in enumerate(pain):
    src = TB[t].crop((x * C, y * C, (x + 2) * C, (y + 2) * C)); z = np.array(src.resize((64, 64), Image.LANCZOS)).astype(float); a = z[..., 3:] / 255; p = z[..., :3] * a + (base * .25) * (1 - a); p = tom(p, .42 if t == 2 else .30, (.64, .63, .64) if t == 2 else (.74, .725, .73))
    p[:, 0] = p[:, 2]; p[:, 1] = p[:, 2]; p[:, -1] = p[:, -3]; p[:, -2] = p[:, -3]                          # sem a risca escura na emenda dos quadros
    p[-5:] *= np.linspace(1, .5, 5)[:, None, None]; FC[:, i * 64:i * 64 + 64] = p
sal(limpa(FC), "face", 200)
# ── peças ──
P = {}; PD, MD, OS, CO, BA = (.55, (.80, .81, .86)), (.90, (.84, .78, .72)), (.80, (.92, .88, .81)), (.62, (.80, .80, .80)), (.85, (.80, .76, .70))
def pc(n, t, x, y, w, h, k, c=PD, solo=1): P[n] = limpa(tom(np.array(esc(corte(t, x, y, w, h, solo), k)), *c))
for n, x, y, c in (("cxA", 0, 0, MD), ("cxB", 1, 4, MD), ("cxC", 0, 2, MD), ("cxD", 3, 4, MD), ("cxE", 2, 2, PD), ("cxF", 1, 6, MD), ("cxG", 8, 0, CO), ("cxH", 9, 0, CO), ("cxI", 2, 8, PD), ("cxJ", 3, 6, MD)): pc(n, 1, x, y, 1, 2, .64, c)      # caixões
for n, x, y in (("saA", 4, 0), ("saB", 5, 0), ("saC", 4, 2), ("saD", 5, 2)): pc(n, 1, x, y, 1, 2, .72)                                                                                       # sarcófagos de pedra
pc("saV", 2, 7, 8, 1, 2, .72, BA); pc("saO", 2, 6, 8, 1, 2, .72, BA)
for n, x in (("tumA", 6), ("tumB", 8), ("tumC", 10)): pc(n, 2, x, 8, 2, 2, .70, BA, 2)
for n, x, y in (("colA", 12, 2), ("colB", 13, 2), ("colC", 14, 2), ("colD", 15, 2)): pc(n, 2, x, y, 1, 2, .86)
pc("candG", 2, 12, 8, 2, 3, .36, (.7, (.86, .78, .70)), 2); pc("gargula", 2, 12, 14, 1, 2, .84)
for n, x, y in (("vela", 2, 10), ("velaB", 3, 11)): pc(n, 2, x, y, 1, 1, .78, (.8, (.95, .88, .78)))
pc("altar", 2, 4, 8, 2, 2, .52, BA); pc("tumQ", 2, 0, 8, 2, 2, .52); pc("tumM", 2, 2, 8, 2, 2, .52)
for n, x, y in (("jarA", 8, 10), ("jarB", 9, 10), ("jarC", 8, 12), ("jarD", 9, 12), ("jarE", 8, 11)): pc(n, 2, x, y, 1, 1, .74, BA)
for n, x, y in (("pedA", 10, 11), ("pedB", 11, 11), ("pedC", 14, 12), ("pedD", 12, 12)): pc(n, 2, x, y, 1, 1, .72, PD, 2)
for n, x, y in (("cavA", 4, 12), ("cavB", 5, 13), ("cavC", 6, 12), ("cavD", 7, 13)): pc(n, 2, x, y, 1, 1, .47, OS, 2)
for n, x, y in (("pilA", 2, 0), ("pilB", 4, 0), ("pilC", 6, 0), ("pilD", 0, 6), ("pilE", 2, 12)): pc(n, 4, x, y, 2, 2, .42, OS, 2)
for n, x, y in (("ossA", 2, 2), ("ossB", 4, 2), ("ossC", 6, 2), ("ossD", 2, 6), ("ossE", 0, 10)): pc(n, 4, x, y, 2, 2, .44, OS, 2)
for n, x, y, w in (("esqA", 4, 4, 4), ("esqB", 4, 6, 4), ("esqC", 0, 8, 4), ("esqD", 4, 10, 4)): pc(n, 4, x, y, w, 2, .31, OS, 2)
for n, x, y in (("encA", 8, 6), ("encB", 10, 6)): pc(n, 4, x, y, 2, 2, .36, OS, 2)
for n, x, y in (("crA", 1, 0), ("crB", 1, 1), ("crC", 0, 2)): pc(n, 4, x, y, 1, 1, .32, OS)
for n, x, y in (("esA", 0, 0), ("esB", 2, 0), ("esC", 6, 4), ("esD", 8, 4), ("esR", 2, 8), ("esV", 0, 8), ("esL", 4, 8), ("obA", 2, 12), ("obB", 4, 12)): pc(n, 3, x, y, 2, 4, .34, (.62 if n in ("esR", "esV", "esL", "obA", "obB") else .42, (.92, .87, .82)))      # estelas; as com runas mantêm a cor
pc("obQ", 3, 6, 12, 2, 4, .34); pc("bloA", 3, 8, 8, 2, 2, .40, PD, 2); pc("bloB", 3, 10, 12, 2, 2, .40, PD, 2)
U = C / 48; u5 = lambda n, x0, y0, x1, y1, k, c=PD, s=2: P.__setitem__(n, limpa(tom(np.array(esc((lambda a: a.crop(a.getbbox()))(limpa(np.array(TB[5])[y0:y1, x0:x1].astype(float))), k)), *c)))
u5("lapA", 196, 0, 236, 48, .72); u5("lapB", 292, 0, 332, 48, .72); u5("lapC", 48, 96, 96, 144, .72); u5("lapD", 388, 48, 428, 96, .72); u5("lapE", 244, 48, 284, 96, .72); u5("crzA", 400, 192, 464, 288, .56); u5("crzB", 304, 288, 368, 384, .56); u5("crzC", 212, 388, 268, 480, .56)
t = LJ[32:64, 64:96].copy(); t = tom(t, .2, (.92, .88, .86)); t[0] *= 1.3; t[-1] *= .5; P["tampo"] = limpa(np.dstack([t, np.full((32, 32), 255.)]))                     # topo dos muros baixos
A = Image.open("assets/pixel-art/irkal/ik-p0.png"); i = 0
while "braseiro" not in P:                                                       # braseiro dos enigmas: o mesmo de antes (Irkal), para a chama continuar na boca dele
    f = json.load(open(f"assets/pixel-art/irkal/ik-p{i}.json"))["frames"].get("braseiro0")
    if f: f = f["frame"]; P["braseiro"] = limpa(tom(np.array(esc(Image.open(f"assets/pixel-art/irkal/ik-p{i}.png").convert("RGBA").crop((f["x"], f["y"], f["x"] + f["w"], f["y"] + f["h"])), .78)), .9, (.88, .80, .69)))
    i += 1
# ── folha ──
x = y = lin = 0; F = {}; S = Image.new("RGBA", (512, 1400))
for n, im in sorted(P.items(), key=lambda v: -v[1].height):
    if x + im.width + 2 > 512: x = 0; y += lin + 2; lin = 0
    S.paste(im, (x, y)); F[n] = {"frame": {"x": x, "y": y, "w": im.width, "h": im.height}}; x += im.width + 2; lin = max(lin, im.height)
S = S.crop((0, 0, 512, y + lin)); S.quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(O + "pecas.png", optimize=True); json.dump({"frames": F, "meta": {"size": {"w": 512, "h": y + lin}}}, open(O + "pecas.json", "w"), separators=(",", ":"))
print(len(P), {n: i.size for n, i in P.items()}); print({os.path.basename(f): os.path.getsize(f) // 1024 for f in glob.glob(O + "*")})
if "--previa" in sys.argv:
    V = Image.new("RGBA", (1000, 760), (78, 70, 64, 255)); he = Image.open("assets/pixel-art/rotina/heroi-warrior.png").convert("RGBA").crop((0, 0, 128, 128)); he = he.resize((62, 62), Image.LANCZOS); X, Y, mx = 4, 90, 0; V.alpha_composite(he, (0, 34)); X = 60
    from PIL import ImageDraw; dr = ImageDraw.Draw(V)
    for n, im in sorted(P.items(), key=lambda v: v[0]):
        if X + im.width > 990: X = 60; Y += 104; V.alpha_composite(he, (0, Y - 56))
        V.alpha_composite(im, (X, Y - im.height)); dr.text((X, Y + 1), n, fill=(255, 230, 120)); X += max(im.width, 28) + 6
    V.convert("RGB").resize((1800, 1368), Image.NEAREST).save("/tmp/o.png"); limpa(FC).resize((FC.shape[1] * 2, 128), 0).save("/tmp/o2.png")
