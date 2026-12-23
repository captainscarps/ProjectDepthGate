#!/usr/bin/env python3
"""Interior da cabana do Lago Sereno (p216.384): quarto, cozinha, sala de armas e treino e sala de magia.
Fontes: móveis de scripts/art-src/cabana (gerar_cabana_interior.py), armas de items-hd, peças do castelo e do Refúgio, toras da própria cabana e as
ilustrações dos destinos (assets/images/codex_maps) para o portal. A luz (lareira, velas, portal) já vem pintada no chão e em cada móvel.
Saída: forest-open/cab-int.png (chão e paredes), cab-moveis.png/json (atlas), cab-destinos.png (6 destinos lado a lado) e scripts/source/cabana.json;
junta scripts/source/cabana.tpl.js + dados → cabana.js.     Uso: python3 scripts/build_cabana_interior.py"""
import json, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); A = "assets/pixel-art/"; FO = A + "forest-open/"
op = lambda p: Image.open(A + p).convert("RGBA"); cx = lambda n: op(f"castle/cx-{n}.png"); mv = lambda n: Image.open(f"scripts/art-src/cabana/{n}.png").convert("RGBA")
trim = lambda a: a.crop(a.getbbox())
IJ = json.load(open(A + "items-hd/items.json"))["frames"]; IT = op("items-hd/items.png"); VJ = json.load(open(A + "hub/village/props.json"))["frames"]; VT = op("hub/village/props.png")
def vh(n): q = VJ[n]["frame"]; return VT.crop((q["x"], q["y"], q["x"] + q["w"], q["y"] + q["h"]))
def item(n, s=40, rot=0, flip=0):
    q = IJ[n]["frame"]; a = IT.crop((q["x"], q["y"], q["x"] + q["w"], q["y"] + q["h"]))
    if flip: a = a.transpose(0)
    if rot: a = a.rotate(rot, Image.BICUBIC, expand=True)
    a = trim(a); k = s / max(a.size); a = a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.LANCZOS); b = np.array(a).astype(float)
    b[..., 3] = np.where(b[..., 3] > 120, 255, 0); b[..., :3] *= .9; return Image.fromarray(b.clip(0, 255).astype("uint8"))
T = 32; C0, R0 = 103, 47; WL, WR = 13, 14; B = 16; RH = 9 * T; WH = 74                  # primeiro ladrilho livre (coluna, linha), larguras, paredes
XL, XR = B, B + WL * T + T; W = XR + WR * T + B; Y1, Y2 = B, B + RH + T; H = Y2 + RH + B; GX, GY = C0 * T - B, R0 * T - B         # canto da imagem no mundo
R = np.random.RandomState(4); img = np.zeros((H, W, 3), float)
cab = np.array(op("forest-open/lago-cabana.png").convert("RGB")).astype(float); lg = cab[232:272, 166:192]; lg = np.concatenate([lg, lg[:, ::-1]], 1)
ROOMS = [("cab_quarto", XL, Y1, WL * T, (124, 84, 58)), ("cab_magia", XR, Y1, WR * T, (96, 72, 70)), ("cab_cozinha", XL, Y2, WL * T, (136, 95, 62)), ("cab_armas", XR, Y2, WR * T, (116, 82, 58))]
def planks(X, Y, WW, HH, base):
    for r in range(HH // 11 + 1):
        o = R.randint(0, 64)
        for c in range(-1, WW // 64 + 2):
            t = np.array(base, float) * R.uniform(.92, 1.06); x0, x1 = max(X, X + c * 64 + o), min(X + WW, X + c * 64 + o + 64); y0, y1 = Y + r * 11, min(Y + HH, Y + r * 11 + 11)
            if x1 <= x0 or y1 <= y0: continue
            img[y0:y1, x0:x1] = t; img[y0:y0 + 1, x0:x1] = t * 1.1; img[y1 - 1:y1, x0:x1] = t * .68; img[y0:y1, x0:x0 + 1] = t * .72
            for _ in range(2): a = R.randint(x0, x1); b = min(x1, a + R.randint(4, 14)); img[min(y1 - 2, y0 + R.randint(3, 8)), a:b] = t * .86
for n, X, Y, WW, c in ROOMS:
    planks(X, Y, WW, RH, c); img[Y:Y + WH, X:X + WW] = np.tile(lg, (3, WW // lg.shape[1] + 2, 1))[:WH, :WW] * 1.22
    img[Y + WH - 6:Y + WH - 1, X:X + WW] = [104, 66, 46]; img[Y + WH - 6:Y + WH - 5, X:X + WW] = [136, 90, 62]; img[Y + WH - 1:Y + WH + 2, X:X + WW] = [38, 24, 26]
    for d in range(16): img[Y + WH + 2 + d, X:X + WW] *= .6 + .025 * d
    for d in range(10): img[Y + WH:Y + RH, X + d] *= .74 + .026 * d
def beam(x0, y0, x1, y1): img[y0:y1, x0:x1] = [84, 52, 40]; img[y0:y1, x0:x0 + 2] = [116, 74, 54]; img[y0:y1, x1 - 2:x1] = [42, 27, 29]; img[y0:y0 + 2, x0:x1] = [124, 80, 58]; img[y1 - 2:y1, x0:x1] = [42, 27, 29]
for a in ((0, 0, W, B), (0, H - B, W, H), (0, 0, B, H), (W - B, 0, W, H), (XR - T, 0, XR, H), (0, Y2 - T, W, Y2)): beam(*a)
planks(XR - T, Y2 + 4 * T, T, 2 * T, (126, 88, 60)); beam(XR - T, Y2 + 4 * T - 6, XR, Y2 + 4 * T)                                        # cozinha ↔ armas
for x, c in ((XL + 9 * T, (128, 88, 60)), (XR + 2 * T, (106, 78, 66))):                                                               # cozinha ↔ quarto, armas ↔ magia
    planks(x, Y2 - T, 2 * T, T + WH, c)
    for a, b in ((x - 5, x), (x + 2 * T, x + 2 * T + 5)): img[Y2 - T:Y2 + WH, a:b] = [108, 68, 48]
    img[Y2 - T:Y2 + WH, x - 1:x] = [42, 27, 29]; img[Y2 - T:Y2 + WH, x + 2 * T:x + 2 * T + 1] = [42, 27, 29]
D0 = XL + 5 * T; img[H - B:H, D0:D0 + 2 * T] = [112, 96, 64]; img[H - B:H - B + 2, D0:D0 + 2 * T] = [42, 27, 29]; img[H - 6:H, D0:D0 + 2 * T] *= .6
im = Image.fromarray(img.clip(0, 255).astype("uint8")).convert("RGBA"); g = ImageDraw.Draw(im)
def rug(x, y, w, h, c, c2, c3):
    x, y, w, h = map(int, (x, y, w, h)); g.rectangle((x, y, x + w, y + h), fill=c); g.rectangle((x + 3, y + 3, x + w - 3, y + h - 3), outline=c2); g.rectangle((x + 6, y + 6, x + w - 6, y + h - 6), outline=c3)
    nx, ny = (w - 24) // 14, (h - 24) // 14; sx, sy = x + (w - (nx * 14)) // 2, y + (h - (ny * 14)) // 2
    for i in range(nx + 1):
        for k in range(ny + 1): a, b = sx + i * 14, sy + k * 14; g.polygon([(a, b - 3), (a + 3, b), (a, b + 3), (a - 3, b)], fill=c3 if (i + k) % 2 else c2)
    for k in range(y + 1, y + h, 3): g.line((x - 3, k, x - 1, k), fill=c2); g.line((x + w + 1, k, x + w + 3, k), fill=c2)
L = []                                              # peças com altura: nome, imagem, centro x, pé y, sólida (largura, altura)
def put(n, a, x, y, sol=None): L.append((n, trim(a), int(round(x)), int(round(y)), sol))
def wall(a, x, y): a = trim(a); s = Image.new("RGBA", a.size, (16, 8, 10, 0)); s.putalpha(a.split()[3].point(lambda v: 110 if v > 120 else 0)); im.alpha_composite(s, (int(x - a.width / 2) + 3, int(y) + 3)); im.alpha_composite(a, (int(x - a.width / 2), int(y)))
win = op("forest-open/lago-cabana.png").crop((58, 234, 79, 266)); WIN = []
def window(x, y): wall(win, x, y); WIN.append([GX + int(x), GY + int(y) + 16])
def flat(a, x, y): a = trim(a); p = (int(x - a.width / 2), int(y - a.height)); im.alpha_composite(shd(a, .1, .1), p); im.alpha_composite(a, p)
def shd(a, kx=.2, ky=.13):
    m = np.array(a)[..., 3] > 127; h, w = m.shape; o = np.zeros((h + int(h * .2) + 3, w + int(h * .3) + 3), bool)
    for c in range(w):
        q = np.nonzero(m[:, c])[0]
        if len(q): b = q.max(); u = b - q; o[np.round(b + u * ky).astype(int), np.round(c + u * kx).astype(int)] = 1
    o = nd.binary_closing(o, iterations=2); s = np.zeros((*o.shape, 4), "uint8"); s[o] = [14, 8, 8, 92]; return Image.fromarray(s)
# ── quarto ──
x, y = XL, Y1; F = y + WH; rug(x + 3.4 * T, F + 3.1 * T, 6.2 * T, 2.5 * T, (104, 36, 40), (196, 150, 84), (150, 70, 58)); [window(x + q * T, y + 20) for q in (3.1, 9.75)]
put("cama", mv("cama-1"), x + 6.5 * T, F + 58, (66, 62)); put("criado", mv("criado-1"), x + 4.5 * T, F + 28, (26, 14)); put("criado2", mv("criado-1"), x + 8.5 * T, F + 28, (26, 14)); put("armario", mv("armario-1"), x + 11.4 * T, F + 16, (50, 16))
put("estante", mv("estante-2"), x + 1.4 * T, F + 14, (56, 14)); put("bau", mv("bau-1"), x + 1.7 * T, Y1 + RH - 14, (48, 18)); BED = [GX + int(x + 6.5 * T), GY + F + 58]
# ── cozinha ──
x, y = XL, Y2; F = y + WH; rug(D0 + 6, H - B - 44, 2 * T - 12, 34, (84, 76, 48), (166, 146, 96), (120, 106, 66)); window(x + 6.35 * T, y + 20)
put("lareira", mv("lareira-1"), x + 3.7 * T, F + 16, (84, 18)); FIRE = [GX + int(x + 3.7 * T), GY + F - 8]; put("despensa", mv("despensa-1"), x + 1.2 * T, F + 14, (52, 14)); put("fogao", mv("fogao-1"), x + 7.7 * T, F + 16, (62, 16))
ca = np.array(cx("cauldron")); k = ca[..., 1].astype(int) > ca[..., 0].astype(int) + 25; v = ca[..., 1][k].astype(float); ca[k, 0] = v.clip(0, 255); ca[k, 1] = v * .62; ca[k, 2] = v * .3; put("caldeirao", Image.fromarray(ca), x + 5.6 * T, F + 28, (32, 14))
put("mesa", mv("mesa-1"), x + 6.3 * T, F + 4 * T - 10, (92, 26)); put("lenha", vh("logs"), x + 1.2 * T, F + 2.2 * T, (24, 12)); put("balde", cx("bucket"), x + 1.2 * T, F + 3.7 * T, (22, 12)); put("saco", vh("sack"), x + 12.2 * T, F + 22, (16, 8)); put("caixa", vh("crate-tall"), x + 11.9 * T, H - B - 10, (22, 12))
# ── armas e treino ──
x, y = XR, Y2; F = y + WH; rug(x + 5.6 * T, F + 2.3 * T, 5.6 * T, 2.9 * T, (52, 60, 82), (142, 146, 150), (82, 92, 118))
for a, X, Yy in ((item("long_bow@COMMON", 46, 45), 7.6, 12), (item("axe@COMMON", 38), 8.4, 14), (item("tower_shield", 34), 9.7, 16),
    (item("axe@COMMON", 38, 0, 1), 11.0, 14), (item("bow@COMMON", 42, 45), 12.1, 14), (item("dagger@COMMON", 26), 13.2, 12), (item("mace@COMMON", 30), 13.2, 38), (item("wooden_shield@COMMON", 28), 1.0, 18)): wall(a, x + X * T, y + Yy)
qd = trim(Image.open("scripts/art-src/coliseu/quadro-2.png").convert("RGBA")).convert("RGBa").resize((76, 67), Image.LANCZOS).convert("RGBA"); q_ = np.array(qd); q_[..., 3] = np.where(q_[..., 3] > 120, 255, 0); wall(Image.fromarray(q_), x + 5.75 * T, y + 3); ARENA = [GX + int(x + 5.75 * T), GY + F]
put("suporte1", mv("suporte-1"), x + 8.4 * T, F + 46, (52, 14)); put("suporte2", mv("suporte-2"), x + 11.1 * T, F + 46, (62, 14)); put("alvo", mv("alvo-1"), x + 13.1 * T, F + 2.8 * T, (34, 12)); put("arcos", mv("arcos-1"), x + 1.4 * T, F + 2.4 * T, (46, 14))
for n, s, r, fl, X, Yy in (("sword@COMMON", 38, -38, 0, 3.3, 2.9), ("wooden_shield@COMMON", 28, 20, 0, 2.2, 4.4), ("axe@COMMON", 36, 60, 0, 12.0, 4.5), ("iron_shield@COMMON", 28, -25, 0, 12.9, 5.4), ("dagger@COMMON", 24, 100, 0, 4.3, 5.2), ("bow@COMMON", 36, -60, 0, 11.9, 3.3), ("club@COMMON", 32, 30, 1, 3.4, 4.2)): flat(item(n, s, r, fl), x + X * T, F + Yy * T + 10)
DUM = [[GX + int(x + q * T), GY + int(F + r * T)] for q, r in ((7.1, 4.4), (9.7, 4.2))]
# ── magia ──
x, y = XR, Y1; F = y + WH; PX = x + 7 * T; PB = F + 40; ar = trim(mv("arco-1")); AX, AY = PX - ar.width // 2, PB - ar.height
g.ellipse((PX - 88, PB - 4, PX + 88, PB + 66), outline=(96, 150, 190), width=2); g.ellipse((PX - 76, PB + 2, PX + 76, PB + 58), outline=(70, 104, 150))
for k in range(14): t = k / 14 * 6.283; X, Yy = PX + np.cos(t) * 82, PB + 31 + np.sin(t) * 32; g.rectangle((X - 2, Yy - 2, X + 2, Yy + 2), fill=(140, 206, 226))
for i, (q, n) in enumerate(((1.2, "estante-1"), (3.15, "estante-2"), (10.85, "estante-2"), (12.8, "estante-1"))): put(f"estante{i + 1}", mv(n), x + q * T, F + 14, (56, 14))
put("escrivaninha", mv("escrivaninha-1"), x + 2.6 * T, F + 3.9 * T, (80, 22)); BOOK = [GX + int(x + 2.6 * T), GY + int(F + 3.9 * T)]
put("astrolabio", cx("orrery"), x + 12.4 * T, F + 2.3 * T, (24, 12)); put("cristal1", cx("crystal"), x + 4.6 * T, F + 40, (26, 12)); put("cristal2", cx("crystal"), x + 9.6 * T, F + 40, (26, 12))
put("livros1", mv("livros-1"), x + 5.0 * T, F + 4.8 * T, (40, 12)); put("livros2", mv("livros-2"), x + 10.4 * T, F + 2.9 * T, (30, 12)); put("livros3", mv("livros-1"), x + 12.3 * T, F + 4.9 * T, (40, 12)); put("livros4", mv("livros-2"), x + 0.9 * T, F + 2.1 * T, (30, 12))
put("atril", cx("lectern"), x + 9.4 * T, F + 4.9 * T, (26, 12)); put("velas", cx("candles"), x + 11.0 * T, F + 4.7 * T, (14, 10))
# ── portal: abertura do arco ──
aa = np.array(ar); o = (aa[..., :3].sum(2) < 40) & (aa[..., 3] > 127); lab, n = nd.label(o); o = lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1; o = nd.binary_opening(nd.binary_fill_holes(o), np.ones((5, 5))); ys, xs = np.nonzero(o)
oy0, oy1, ox0, ox1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; oh, ow = int(oy1 - oy0), int(ox1 - ox0); om = o[oy0:oy1, ox0:ox1]; aa[o] = 0; put("arco", Image.fromarray(aa), PX, PB, (104, 22))
DEST = [("glacial", .5), ("vulcao", .5), ("rio", .72), ("morta", .27), ("temple", .55), ("castle", .5)]; ds = Image.new("RGBA", (ow * 6, oh)); tint = []
for i, (n, q) in enumerate(DEST):
    a = Image.open(f"assets/images/codex_maps/map_{n}.jpg").convert("RGB"); h = a.height; w = int(h * ow / oh); a0 = int(min(max(0, a.width * q - w / 2), a.width - w)); a = np.array(a.crop((a0, 0, a0 + w, h)).resize((ow, oh), Image.LANCZOS)); m = a.reshape(-1, 3).mean(0); m = m / m.max() * 255
    tint.append(int(m[0]) << 16 | int(m[1]) << 8 | int(m[2])); ds.paste(Image.fromarray(np.dstack([a, (om * 255).astype("uint8")])), (i * ow, 0))
ds.save(FO + "cab-destinos.png", optimize=True)
# ── luz pintada ──
YY, XX = np.mgrid[0:H, 0:W]
def lamp(X, Yy, r, p, k): n, rx, ry, rw, _ = ROOMS[k]; m = (XX >= rx - B) & (XX < rx + rw + B) & (YY >= ry - (B if k < 2 else 0)) & (YY < ry + RH + B); return p * np.exp(-(((XX - X) ** 2 + ((YY - Yy) * 1.15) ** 2) / (r * r))) * nd.gaussian_filter(m.astype(float), 5)
f1, f2 = Y1 + WH, Y2 + WH
warm = lamp(XL + 3.7 * T, f2 - 6, 190, .5, 2) + lamp(XL + 7 * T, f2 + 3 * T, 150, .24, 2) + lamp(XL + 4.5 * T, f1, 110, .32, 0) + lamp(XL + 8.5 * T, f1, 110, .32, 0) + lamp(XL + 6.5 * T, f1 + 3 * T, 170, .22, 0) + lamp(XR + 8 * T, f2 + 2.6 * T, 210, .44, 3) + lamp(XR + 11 * T, f1 + 4 * T, 80, .25, 1) + lamp(XR + 2.6 * T, f1 + 3 * T, 90, .28, 1)
cool = lamp(PX, PB - 30, 150, .34, 1); light = .70 + warm[..., None] * np.array([1.12, 1, .82]) + cool[..., None] * np.array([.86, 1, 1.16])
for n, a, X, Yy, s in sorted(L, key=lambda q: q[3]): im.alpha_composite(shd(a), (max(0, X - a.width // 2), max(0, Yy - a.height)))
Image.fromarray((np.array(im.convert("RGB")).astype(float) * light).clip(0, 255).astype("uint8")).save(FO + "cab-int.png", optimize=True)
def lit(a, X, Yy):
    b = np.array(a).astype(float); h, w = b.shape[:2]; x0, y0 = X - w // 2, Yy - h; yy = np.full(h, min(H - 1, Yy + 2)); q = light[np.clip(np.arange(y0, y0 + h), 0, H - 1)][:, np.clip(np.arange(x0, x0 + w), 0, W - 1)]
    b[..., :3] *= np.maximum(q, .8); b[..., 3] = np.where(b[..., 3] > 120, 255, 0); return Image.fromarray(b.clip(0, 255).astype("uint8"))
S = [(n, lit(a, X, Yy)) for n, a, X, Yy, s in L] + [("manequim", lit(trim(mv("manequim-1")), DUM[0][0] - GX, DUM[0][1] - GY))]
pos = {}; x = y = h = 0
for n, a in sorted(S, key=lambda q: -q[1].height):
    if x + a.width + 2 > 512: x = 0; y += h + 2; h = 0
    pos[n] = (x, y); x += a.width + 2; h = max(h, a.height)
at = Image.new("RGBA", (512, y + h)); fr = {}
for n, a in S: at.paste(a, pos[n]); fr[n] = {"frame": {"x": pos[n][0], "y": pos[n][1], "w": a.width, "h": a.height}, "rotated": False, "trimmed": False, "spriteSourceSize": {"x": 0, "y": 0, "w": a.width, "h": a.height}, "sourceSize": {"w": a.width, "h": a.height}}
at.save(FO + "cab-moveis.png", optimize=True); json.dump({"frames": fr, "meta": {"image": "cab-moveis.png", "size": {"w": at.width, "h": at.height}, "scale": "1"}}, open(FO + "cab-moveis.json", "w"), separators=(",", ":"))
c = lambda X: C0 + (X - B) // T
D = {"img": [GX, GY], "rooms": [["cab_quarto", C0, R0, WL, 9], ["cab_magia", C0 + WL + 1, R0, WR, 9], ["cab_cozinha", C0, R0 + 10, WL, 9], ["cab_armas", C0 + WL + 1, R0 + 10, WR, 9]],
     "walls": {"cab_quarto": [[C0, R0, WL, 2]], "cab_magia": [[C0 + WL + 1, R0, WR, 2]], "cab_cozinha": [[C0, R0 + 10, 9, 2], [C0 + 11, R0 + 10, 2, 2]], "cab_armas": [[C0 + WL + 1, R0 + 10, 2, 2], [C0 + WL + 5, R0 + 10, WR - 4, 2]]},
     "corr": [[C0 + 9, R0 + 9, 2, 1], [C0 + WL + 3, R0 + 9, 2, 1], [C0 + WL, R0 + 14, 1, 2], [C0 + 5, R0 + 19, 2, 1]], "in": [(C0 + 6) * T, (R0 + 18) * T], "out": [C0 + 5, R0 + 19],
     "props": [[n, GX + X, GY + Yy, *(s or (0, 0))] for n, a, X, Yy, s in L], "bed": BED, "fire": FIRE, "win": WIN, "dum": DUM, "book": BOOK, "arena": ARENA, "portal": [GX + AX + int(ox0), GY + AY + int(oy0), ow, oh, GX + PX, GY + PB], "tint": tint,
     "dest": [["Cidadela Glacial", "Glacial Citadel"], ["Vulcão de Cinzas", "Ash Volcano"], ["Ilhas", "Islands"], ["Floresta Morta", "Dead Forest"], ["Deserto Esquecido", "Forgotten Desert"], ["Castelo de Valdrak", "Valdrak Castle"]],
     "velas": [[GX + XL + int(4.5 * T), GY + f1 - 12], [GX + XL + int(8.5 * T), GY + f1 - 12], [GX + XR + 11 * T, GY + f1 + int(4.7 * T) - 44], [GX + XR + int(3.4 * T), GY + f1 + int(3.9 * T) - 52]]}
D = json.loads(json.dumps(D, default=int)); json.dump(D, open("scripts/source/cabana.json", "w"), separators=(",", ":"))
if os.path.exists("scripts/source/cabana.tpl.js"): open("scripts/source/cabana.js", "w", encoding="utf-8").write(open("scripts/source/cabana.tpl.js", encoding="utf-8").read().replace("/*DADOS*/null", json.dumps(D, separators=(",", ":"), ensure_ascii=False)))
print("interior", W, H, "móveis", len(L), "atlas", at.size, "portal", ow, oh, [hex(t) for t in tint])
