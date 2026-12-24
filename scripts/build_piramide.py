"""Pirâmide do Deserto (p216.396): recorte da arte de FRENTE (scripts/art-src/piramide/f0-0.png), SOMBRA PROJETADA na forma dela
(triângulo deitado no chão, para a direita, com a ponta = topo) e faixas de colisão seguindo a silhueta.
Saída: newmaps/ds-pyramid.png, newmaps/ds-pyramid-sombra.png e decor da sala em desert_level.json (depois: patch_desert_cenario.py)."""
import os, json
import numpy as np, cv2
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = os.path.join(R, "assets/pixel-art/newmaps")
S, CX, BY = .86, 1336, 278                       # escala, centro e pé da pirâmide no mundo
a = np.array(Image.open(os.path.join(R, "scripts/art-src/piramide/f0-0.png")).convert("RGBA"))
a[..., 3] = np.where(a[..., 3] > 110, 255, 0)
h = int(np.where((a[..., 3] > 0).sum(1) > 3)[0].max()) + 1; a = a[:h]
# a arte encosta nas bordas: os dois cantos de baixo terminam em ponta de areia, sem corte reto
yy, xx = np.mgrid[0:h, 0:400]
a[..., 3][(yy > h - 9 + xx * .55) & (xx < 18)] = 0
a[..., 3][(yy < h - 13 + (xx - 376) * .5) & (xx > 390)] = 0
a[..., 3][(yy > h - (399 - xx) * .55) & (xx > 380)] = 0
a[a[..., 3] == 0] = 0
# areia soprada escorrendo da base sobre a praça: borda de baixo irregular em vez de uma linha reta
E = 15; a = np.vstack([a, np.zeros((E, 400, 4), np.uint8)]); rng = np.random.default_rng(396)
n = lambda sg: (lambda v: (v - v.mean()) / v.std())(cv2.GaussianBlur(rng.random((1, 400)).astype(np.float32), (0, 0), sg)[0])
e = np.clip(6.5 + n(16) * 3.6 + n(4) * 1.1, 1, E) * np.clip(np.minimum(np.arange(400) - 10, 388 - np.arange(400)) / 26, 0, 1)
for x in range(400):
    k = int(round(e[x]))
    for j in range(-3, k):
        if a[h - 4, x, 3] == 0: break
        a[h + j, x] = (150, 108, 58, 255) if j >= k - 1 else (196, 148, 86, 255) if j >= k - 3 or (x * 7 + j * 13) % 23 == 0 else (213, 168, 104, 255)
h += E
Image.fromarray(a).save(os.path.join(O, "ds-pyramid.png"))
W, H = 600, h + 10; s = lambda L: np.array([[x * 4, y * 4] for x, y in L], np.int32)
def poly(L):
    m = np.zeros((H * 4, W * 4), np.uint8); cv2.fillPoly(m, [s(L)], 255); return cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
m = poly([(230, 190), (572, 232), (396, h - E - 3), (300, h - E - 3)])
yy, xx = np.mgrid[0:H, 0:W]
k = np.clip((xx - 380) / 190, 0, 1); m = (m * (1 - k) + cv2.GaussianBlur(m, (0, 0), 2.6) * k) * (.52 - .2 * k)   # firme junto da base, macia na ponta
c = cv2.GaussianBlur(poly([(8, h - E - 8), (392, h - E - 8), (360, h), (40, h)]), (0, 0), 2.4) * .34               # contato com o chão
al = np.round(np.maximum(m, c) * 14) / 14
o = np.zeros((H, W, 4), np.uint8); o[..., :3] = (48, 26, 14); o[..., 3] = (al * 255).astype(np.uint8)
Image.fromarray(o).save(os.path.join(O, "ds-pyramid-sombra.png"))
rects = []
for y0 in range(20, h - E - 4, 26):
    y1 = min(h - E - 4, y0 + 26); q = np.where(a[(y0 + y1) // 2, :, 3])[0]; x0, x1 = q.min() + 6, q.max() - 6
    rects.append([round(float(v)) for v in ((x0 + x1) / 2 * S - 200 * S, ((y0 + y1) / 2 - h) * S, (x1 - x0) * S, (y1 - y0) * S)])
p = os.path.join(R, "scripts/desert_level.json"); L = json.load(open(p)); left, top = CX - 200 * S, BY - h * S
for r in L["rooms"]:
    for d in r.get("decor", []):
        if d.get("tex") == "ds-pyramid": d["rects"], d["row"] = rects, (BY - 32) / 32
        if d.get("tex") == "ds-pyramid-sombra": d["col"], d["row"] = (left + W * S / 2 - 16) / 32, (top + H * S / 2 - 16) / 32
json.dump(L, open(p, "w"), ensure_ascii=False, indent=1); print("ok", h, rects)
