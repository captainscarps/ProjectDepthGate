#!/usr/bin/env python3
"""Profundezas Amazônicas ampliadas (p216.196) — estende o chão desenhado (bqb-*) de 72 para 104 colunas.
O mapa original (5×3 pedaços de 512 px; o pedaço 4 tinha só 256 de largura) vem de assets/pixel-art/newmaps/bqb-0..3-*
e scripts/art-src/bqb-orig/bqb-4-*. A área nova é pintada com texturas recortadas do próprio mapa: copa da mata, clareira
de grama (Trilha das Ocas e Aldeia da Mata, com o terreiro de terra batida em volta da fogueira) e trilha de terra
ligando as Pedras Pintadas à trilha e à aldeia. Saída: bqb-0..6-0..2 (7×3 pedaços) e bqb-meta.json (cols 7)."""
import os, json
import numpy as np
from PIL import Image
from scipy import ndimage
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NM = os.path.join(ROOT, "assets/pixel-art/newmaps"); ORIG = os.path.join(ROOT, "scripts/art-src/bqb-orig")
T = 32; Z = 512; W0, H = 72 * T, 42 * T; W = 104 * T
rng = np.random.default_rng(196)
base = np.zeros((H, W0, 3), np.uint8)
for x in range(5):
    for y in range(3):
        p = os.path.join(ORIG if x == 4 else NM, f"bqb-{x}-{y}.png"); im = np.array(Image.open(p).convert("RGB")); base[y * Z:y * Z + im.shape[0], x * Z:x * Z + im.shape[1]] = im
def tile(src, h, w):   # textura repetida com espelhamentos e deslocamento aleatório (sem costura visível)
    sh, sw = src.shape[:2]; out = np.zeros((h, w, 3), np.uint8)
    for yy in range(0, h, sh):
        for xx in range(0, w, sw):
            t = src[:, ::-1] if rng.random() < .5 else src; t = t[::-1] if rng.random() < .3 else t
            out[yy:yy + sh, xx:xx + sw] = t[:min(sh, h - yy), :min(sw, w - xx)]
    return out
canopy_src = base[470:770, 680:880]          # copa entre as salas
grass_src = base[200:520, 1625:1815]         # chão do Coração da Sumaúma (sem trilha)
dirt_src = base[400:900, 1140:1186]          # trilha vertical
dirt_h = base[372:418, 560:1100]             # trilha horizontal (Nascente → Aldeia Abandonada)
dirt_col = dirt_src.reshape(-1, 3).mean(0)
M = np.zeros((H, W, 3), np.uint8); M[:, :W0] = base
# copa na área nova, emendada com a borda antiga (que tinha a vinheta escura)
can = tile(canopy_src, H, W - 2112)
a = np.clip((np.arange(W - 2112) - 20) / 150, 0, 1)[None, :, None]
M[:, 2112:] = (M[:, 2112:] * (1 - a) + can * a).astype(np.uint8)
def organic(x0, y0, x1, y1, r=26, amp=40):   # máscara de clareira com bordas irregulares
    m = np.zeros((H, W), bool); m[y0:y1, x0:x1] = True
    n = ndimage.gaussian_filter(rng.standard_normal((H // 8 + 1, W // 8 + 1)), 2); n = np.kron(n, np.ones((8, 8)))[:H, :W]
    d = ndimage.distance_transform_edt(m) - ndimage.distance_transform_edt(~m)
    return ndimage.gaussian_filter(((d + n * amp) > r * .3).astype(float), 1.2) > .5
def paint(mask, tex, ring=10, dark=.45):
    global M
    edge = ndimage.binary_dilation(mask, iterations=ring) & ~mask
    M[edge] = (M[edge] * dark).astype(np.uint8)
    M[mask] = tex[mask]
grass = tile(grass_src, H, W)
rooms = [(72, 25, 13, 10), (70, 4, 30, 14)]
for (x, y, w, h) in rooms: paint(organic(x * T + 10, y * T + 6, (x + w) * T - 10, (y + h) * T - 6), grass)
# terreiro de terra batida em volta da fogueira (85, 12)
yy, xx = np.mgrid[0:H, 0:W]; cx, cy = 85 * T + 16, 12 * T + 8
n2 = ndimage.gaussian_filter(rng.standard_normal((H, W)) , 6) * 60
terr = ((xx - cx) ** 2 + (yy - cy) ** 2 * 1.6 + n2 * 40) < 200 ** 2
terr = ndimage.gaussian_filter(terr.astype(float), 6)
lum = M.mean(2, keepdims=True) / 110
M = (M * (1 - terr[..., None] * .8) + (dirt_col[None, None] * lum * terr[..., None] * .8)).astype(np.uint8)   # terra batida: cor da trilha com o relevo da grama
dirt = tile(dirt_src, H, W)
# trilhas de terra (largura ~52 px, pontas arredondadas)
def path(pts, wpx=46):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        seg(x0, y0, x1, y1, wpx)
def seg(x0, y0, x1, y1, wpx):   # trecho reto: copia a trilha original na mesma direção (o grão da terra acompanha)
    m = np.zeros((H, W), bool)
    for _ in [0]:
        L = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for t in np.linspace(0, 1, L):
            px, py = int(x0 + (x1 - x0) * t), int(y0 + (y1 - y0) * t); m[max(0, py - wpx // 2):py + wpx // 2, max(0, px - wpx // 2):px + wpx // 2] = True
    m = ndimage.binary_closing(m, iterations=3)
    e = ndimage.binary_dilation(m, iterations=3) & ~m; M[e] = (M[e] * .7).astype(np.uint8)
    if abs(y1 - y0) > abs(x1 - x0):
        tex = np.zeros((H, W, 3), np.uint8); sh, sw = dirt_src.shape[:2]; cx = (x0 + x1) // 2 - sw // 2
        for yy in range(0, H, sh): t = dirt_src[::-1] if (yy // sh) % 2 else dirt_src; tex[yy:yy + sh, cx:cx + sw] = t[:min(sh, H - yy)]
        tex[:, cx - wpx:cx] = tex[:, cx:cx + 1]; tex[:, cx + sw:cx + sw + wpx] = tex[:, cx + sw - 1:cx + sw]
    else:
        tex = np.zeros((H, W, 3), np.uint8); sh, sw = dirt_h.shape[:2]; cy = (y0 + y1) // 2 - sh // 2
        for xx in range(0, W, sw): t = dirt_h[:, ::-1] if (xx // sw) % 2 else dirt_h; tex[cy:cy + sh, xx:xx + sw] = t[:, :min(sw, W - xx)]
        tex[cy - wpx:cy] = tex[cy:cy + 1]; tex[cy + sh:cy + sh + wpx] = tex[cy + sh - 1:cy + sh]
    M[m] = tex[m]
path([(1856, 976), (2512, 976)]); path([(2512, 976), (2512, 500)])
# vinheta nas bordas novas (direita, topo e base da área nova)
v = np.ones((H, W))
v[:, W - 200:] *= np.linspace(1, .25, 200)[None, :]
top = np.linspace(.3, 1, 140); v[:140, W0 - 200:] *= top[:, None]; v[H - 140:, W0 - 200:] *= top[::-1][:, None]
M = (M * v[..., None]).astype(np.uint8)
meta = json.load(open(os.path.join(NM, "bqb-meta.json")))
meta["cols"] = 7
front = [f for f in meta.get("front", []) if f[0] < W0 - 120]
for x in range(2200, W - 60, 90):   # árvores na frente, ao longo das bordas novas
    for y in (rng.integers(40, 110), rng.integers(1180, 1290)):
        front.append([int(x + rng.integers(-20, 20)), int(y), f"am-tree{rng.integers(0, 8)}"])
meta["front"] = front
json.dump(meta, open(os.path.join(NM, "bqb-meta.json"), "w"), separators=(",", ":"))
for x in range(7):
    for y in range(3):
        c = M[y * Z:min(H, (y + 1) * Z), x * Z:min(W, (x + 1) * Z)]
        if x < 4: continue   # pedaços 0–3 não mudam
        Image.fromarray(c).save(os.path.join(NM, f"bqb-{x}-{y}.png"), optimize=True)
Image.fromarray(M[::3, ::3]).save("/tmp/claude-0/-home-claude/05d738b9-ef31-56af-b89c-b8c1230dd305/scratchpad/cu/bqb_novo.png")
print("ok", M.shape, "front", len(front))
