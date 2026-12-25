#!/usr/bin/env python3
"""Caveira Mecânica (p216.402): arte base do PixelLab (scripts/art-src/industrial/caveira-1.png) animada por partes em código.
Mandíbula com dobradiça e fornalha dentro, engrenagem do ouvido girando, olhos pulsando, vapor dos canos, jato que a mantém no ar.
Saída: assets/pixel-art/enemies/v2/enemy-caveira-mecanica.png — quadros de 144 px, 8 colunas × 5 linhas: voar, parada, ataque, dano, morte."""
import math, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); F = 144; OX, OY = 14, 14
B = Image.open("scripts/art-src/industrial/caveira-1.png").convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT); A = np.array(B); A[A[..., 3] < 128] = 0; H, W = 128, 128; yy, xx = np.mgrid[0:H, 0:W]
def poly(p): m = Image.new("L", (W, H)); ImageDraw.Draw(m).polygon(p, fill=1); return np.array(m) > 0
JAW = poly([(51, 79), (62, 79), (63, 92), (66, 94), (99, 94), (99, 119), (49, 119)]) & (A[..., 3] > 0)
BOCA = poly([(63, 88), (95, 88), (95, 97), (84, 101), (68, 97)])
EYE = [((73.5, 61), 6.6), ((95.5, 60), 4)]
RING = (np.hypot(xx - 39.5, yy - 48.5) < 19.5) & (np.hypot(xx - 39.5, yy - 48.5) > 12) & (xx > 41) & (A[..., 3] > 0)
def rot(src, ang, cx, cy):                                                # rotação "nearest" em torno de (cx, cy)
    c, s = math.cos(ang), math.sin(ang); X = cx + (xx - cx) * c + (yy - cy) * s; Y = cy - (xx - cx) * s + (yy - cy) * c; X = np.rint(X).astype(int); Y = np.rint(Y).astype(int); ok = (X >= 0) & (X < W) & (Y >= 0) & (Y < H)
    o = np.zeros_like(src); o[ok] = src[Y[ok], X[ok]]; return o
def over(d, s): m = s[..., 3] > 127; d[m] = s[m]
def cabeca(ab=0., gira=0., olho=1., calor=0.):
    o = np.zeros_like(A); jaw = A.copy(); jaw[~JAW] = 0; top = A.copy(); top[JAW] = 0
    if ab > .02:                                                          # interior da boca: fornalha
        jr = rot(jaw, ab, 56, 80); low = nd.binary_dilation(jr[..., 3] > 0, iterations=1); m = np.zeros((H, W), bool); ys = np.arange(90, 92 + int(40 * ab))
        m[ys[0]:ys[-1] + 1, 62:96] = True; m &= ~(jr[..., 3] > 0) | True; dst = np.abs(yy - (91 + 16 * ab)) / (1 + 20 * ab); c = np.zeros((H, W, 4), np.uint8); c[..., 3] = 255; c[..., :3] = (34, 14, 14)
        k = calor; c[(dst < .8)] = (120, 30, 10, 255) if k > .2 else (60, 20, 16, 255); c[(dst < .5) & (k > .3)] = (232, 92, 16, 255); c[(dst < .26) & (k > .6)] = (255, 214, 90, 255)
        lim = xx < 95 - np.maximum(0, (yy - 95)) * .35; m &= lim & (yy < 92 + 34 * ab + (xx - 62) * .0); o[m] = c[m]; over(o, jr)
    else: over(o, jaw)
    over(o, top)
    if gira: r = A.copy(); r[~RING] = 0; full = rot(np.where(((np.hypot(xx - 39.5, yy - 48.5) < 19.5) & (np.hypot(xx - 39.5, yy - 48.5) > 12))[..., None], np.where(RING[..., None], A, rot(r, math.pi, 39.5, 48.5)), 0), gira, 39.5, 48.5); m = RING & (full[..., 3] > 0); o[m] = full[m]
    for (cx, cy), R in EYE:
        d = np.hypot(xx - cx, yy - cy); R2 = R * (.82 + .3 * olho); m = (d < R2) & (o[..., 3] > 0) & (np.abs(xx - cx) < 9) & (d < 8.4 if R > 5 else xx < 98)
        o[m] = (122, 12, 10, 255); o[m & (d < R2 * .82)] = (212, 62, 8, 255); o[m & (d < R2 * (.36 + .2 * olho))] = (246, 214, 30, 255); o[m & (d < R2 * .2 * olho)] = (255, 252, 220, 255)
    return o
VAP = [(236, 236, 240), (200, 200, 210), (150, 150, 164)]
def puff(d, x, y, r, a=235):
    d.ellipse((x - r, y - r, x + r, y + r), fill=VAP[2] + (a,)); r *= .86; d.ellipse((x - r - .4, y - r - .8, x + r - .8, y + r - 1), fill=VAP[1] + (a,)); r *= .6; d.ellipse((x - r - 1, y - r - 1.4, x + r - 1, y + r - 1.4), fill=VAP[0] + (a,))
def quadro(t, ab=0., olho=1., calor=0., inc=0., dx=0, dy=0, vap=1., jato=1., branco=0.):
    f = Image.new("RGBA", (F, F)); d = ImageDraw.Draw(f)
    if jato:                                                              # jato sob o crânio
        for k, (c, w, l) in enumerate([((150, 40, 10, 255), 7, 17), ((240, 120, 24, 255), 5, 13), ((255, 226, 120, 255), 2.6, 8)]): L = l * jato * (1 + .28 * math.sin(t * 6.283 * 2 + k)); x0, y0 = 40 + OX + dx, 79 + OY + dy; d.polygon([(x0 - w, y0), (x0 + w, y0), (x0 + w * .4 - 2, y0 + L * .7), (x0 - 3, y0 + L), (x0 - w * .5 - 1, y0 + L * .65)], fill=c)
    if vap:
        for (px, py, ph) in ((42, 11, 0), (33, 25, .45)):
            for k in range(3): u = (t + ph + k / 3) % 1; puff(d, px + OX + dx - 17 * u - 2 * math.sin(u * 5), py + OY + dy - 13 * u, (1.8 + 4.4 * u) * vap * (1 - .35 * u), int(240 * (1 - u * .55)))
    c = cabeca(ab, (t * math.pi / 4) if t else 0, olho, calor)
    if branco: m = c[..., 3] > 0; c[m, :3] = (c[m, :3] * (1 - branco) + 255 * branco).astype(np.uint8)
    im = Image.fromarray(c); q = Image.new("RGBA", (F, F)); q.paste(im, (OX + 2 + round(dx), OY + round(dy)))
    if inc: q = q.rotate(-inc, Image.NEAREST, center=(OX + 60, OY + 60))
    f.alpha_composite(q); return f
def morte():
    c = cabeca(.25, 0, 1, 1); rs = np.random.RandomState(4); P = [(36, 46), (58, 26), (84, 36), (74, 62), (92, 70), (44, 74), (58, 92), (84, 92), (78, 108), (40, 20)]; lab = np.argmin([np.hypot(xx - x, yy - y) + rs.rand(H, W) * 3 for x, y in P], 0); O = []
    V = [((x - 62) * .19 + rs.uniform(-1, 1), -3.2 - rs.rand() * 3 + (y - 60) * .03, rs.uniform(-18, 18)) for x, y in P]
    for n in range(8):
        f = Image.new("RGBA", (F, F)); d = ImageDraw.Draw(f)
        if n == 0: O.append(quadro(.1, .3, 1.5, 1, 0, 0, -1, 0, 0, .75)); continue
        t = n
        for k, (x, y) in enumerate(P):
            q = c.copy(); q[lab != k] = 0; vx, vy, w = V[k]; X = vx * t; Y = vy * t + .82 * t * t; Y = min(Y, 118 - y); im = Image.new("RGBA", (F, F)); im.paste(Image.fromarray(q), (OX, OY)); im = im.rotate(w * t * (1 if Y < 118 - y else .8), Image.NEAREST, center=(OX + x, OY + y))
            if n >= 6: a = np.array(im); a[((np.add(*np.mgrid[0:F, 0:F])) % 2 == 0) if n == 6 else (np.add(*np.mgrid[0:F, 0:F]) % 3 != 0)] = 0; im = Image.fromarray(a)
            q = Image.new('RGBA', (F, F)); q.paste(im, (round(X), round(Y))); f.alpha_composite(q)
        if n < 5:                                                          # clarão e fumaça
            R = (10, 26, 34, 38, 40)[n]; bx, by = OX + 62, OY + 60
            if n < 3: d.ellipse((bx - R, by - R, bx + R, by + R), fill=(226, 90, 20, 255)); d.ellipse((bx - R * .68, by - R * .7, bx + R * .7, by + R * .66), fill=(255, 190, 60, 255)); d.ellipse((bx - R * .34, by - R * .36, bx + R * .36, by + R * .34), fill=(255, 248, 214, 255))
        for k in range(9): a = k * .698 + .3; r = 10 + 7.5 * n; (n < 7) and puff(d, OX + 62 + math.cos(a) * r, OY + 58 + math.sin(a) * r * .75 - n * 1.5, max(0, 9 - n * 1.15), 230 - n * 18)
        for k in range(12): a = k * .52; r = 14 + 9 * n; x, y = OX + 62 + math.cos(a) * r, OY + 60 + math.sin(a) * r + n * n * .5; n < 6 and d.rectangle((x, y, x + 1, y + 1), fill=(255, 210, 90, 255))
        O.append(f)
    return O
L = [[quadro(k / 8, .06 + .05 * math.sin(k * .785), 1 + .18 * math.sin(k * 1.57), .5, 5, 0, 2 * math.sin(k * .785), 1, 1.35) for k in range(8)],
     [quadro(k / 8, .05 * max(0, math.sin(k * .785)), 1 + .15 * math.sin(k * .785), .4, 0, 0, 2 * math.sin(k * .785), 1, .9) for k in range(8)],
     # ataque: 16–19 a boca abre e carrega · 20–23 atirando (boca toda aberta, tremendo com o recuo) · 28–31 fecha, soltando fumaça
     [quadro(k / 8, ab, ol, ca, inc, dx, dy, 1.2, 1.2) for k, (ab, ol, ca, inc, dx, dy) in enumerate([(.16, 1.2, .35, -3, -1, 0), (.3, 1.4, .55, -6, -2, -1), (.44, 1.6, .8, -8, -3, -1), (.55, 1.8, 1, -9, -4, -2), (.62, 1.9, 1, 3, 1, 0), (.58, 1.7, 1, 2, -1, 1), (.63, 1.9, 1, 4, 0, 0), (.59, 1.7, 1, 2, -2, 1)])],
     [quadro(k / 8, ab, ol, .4, inc, dx, 0, 1, .5, br) for k, (ab, ol, inc, dx, br) in enumerate([(.3, .3, -12, -5, .8), (.35, .3, -14, -7, .35), (.2, .6, -7, -4, 0), (.08, .9, -2, -1, 0)])] + [quadro(k / 8, ab, ol, ca, inc, dx, 0, 1.5, 1) for k, (ab, ol, ca, inc, dx) in enumerate([(.46, 1.2, .8, 2, -1), (.32, 1, .6, 1, 0), (.18, 1, .4, 0, 0), (.06, 1, .3, 0, 0)])], morte()]
S = Image.new("RGBA", (F * 8, F * 5))
for r, q in enumerate(L):
    for i, f in enumerate(q): S.paste(f, (i * F, r * F))
S.save("assets/pixel-art/enemies/v2/enemy-caveira-mecanica.png"); g = Image.new("RGBA", S.size, (90, 90, 110, 255)); g.alpha_composite(S); g.convert("RGB").save("/tmp/city/skf.png")
# pet Caveirinha (metade do tamanho)
import cv2
a = np.array(S).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; b = cv2.resize(a, (F * 4, F * 5 // 2), interpolation=cv2.INTER_AREA); b[..., :3] /= np.maximum(b[..., 3:], 1) / 255; b = np.clip(b, 0, 255).astype(np.uint8); b[b[..., 3] < 110] = 0; b[b[..., 3] > 0, 3] = 255; Image.fromarray(b).save("assets/pixel-art/pets/pet-caveira.png")
