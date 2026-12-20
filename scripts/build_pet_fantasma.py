"""Pet Espectro (cão fantasma) — folha assets/pixel-art/pets/pet-fantasma.png.
Fonte: scripts/art-src/pets/cao-fantasma.png (uma imagem só, com o xadrez de transparência desenhado dentro).
Passos: tira o xadrez, recorta, e gera as animações por deformação (ondulação das chamas, balanço, bote):
  linha 0 parado 7 · linha 1 andando 10 · linha 2 bote 5 · linha 3 especial 12 (13 colunas, quadro 176x136, virado p/ a direita)."""
import os, math
import numpy as np, cv2
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts", "art-src", "pets", "cao-fantasma.png")
OUT = os.path.join(ROOT, "assets", "pixel-art", "pets", "pet-fantasma.png")
FW, FH, COLS, SS = 176, 136, 13, 2          # quadro, colunas, supersample
ART_W = 140                                   # largura da arte dentro do quadro


def cutout():
    im = cv2.imread(SRC)[:, :, ::-1].copy()
    mx, mn = im.max(2).astype(int), im.min(2).astype(int)
    bg = ((mn >= 212) & (mx - mn <= 12)).astype(np.uint8)
    fg = cv2.morphologyEx(1 - bg, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(fg, connectivity=8)
    keep = np.zeros_like(fg)
    for i in range(1, n):
        if st[i, 4] > 1500: keep[lab == i] = 1
    keep = cv2.erode(keep, np.ones((2, 2), np.uint8))
    a = cv2.GaussianBlur((keep * 255).astype(np.uint8), (3, 3), 0)
    ys, xs = np.where(a > 30)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    rgba = np.dstack([im, a])[y0:y1, x0:x1].copy()
    # o branco do olho some junto com o fundo: devolve um brilho ciano ali
    h, w = a[y0:y1, x0:x1].shape
    cx, cy = int(w * .883), int(h * .29)
    yy, xx = np.ogrid[:h, :w]
    m = ((xx - cx) ** 2 + (yy - cy) ** 2 < 17 ** 2) & (rgba[:, :, 3] < 200)
    rgba[m] = (205, 255, 255, 255)
    return rgba


def premult_resize(rgba, w, h):
    f = rgba.astype(np.float32); f[:, :, :3] *= f[:, :, 3:] / 255
    f = cv2.resize(f, (w, h), interpolation=cv2.INTER_AREA)
    return f


def frame(base, tx=0., ty=0., rot=0., sx=1., sy=1., amp=0., ph=0., amp2=0., rot_head=0.):
    """base: float32 premultiplicado (altura/largura do quadro em SS). Devolve RGBA uint8 do quadro."""
    H, W = base.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ax, ay = W * .5, H * .5
    # peso: 0 na cabeça (direita), 1 no rabo e nas chamas (esquerda)
    wt = np.clip((W * .72 - xx) / (W * .55), 0, 1) ** 1.2
    dy = amp * SS * np.sin(2 * math.pi * (ph + xx / (W * .21))) * wt + amp2 * SS * np.sin(2 * math.pi * (ph * 2 + yy / (H * .17))) * wt * .6
    dx = amp * SS * .55 * np.sin(2 * math.pi * (ph + yy / (H * .24))) * wt
    # inclinação da cabeça em torno do pescoço
    if rot_head:
        nx, ny = W * .62, H * .5
        r = math.radians(rot_head) * np.clip((xx - nx) / (W * .3), 0, 1)
        c, s = np.cos(r), np.sin(r)
        px, py = xx - nx, yy - ny
        xx = nx + px * c - py * s; yy = ny + px * s + py * c
    # transformação global inversa (destino -> origem)
    th = math.radians(rot)
    c, s = math.cos(th), math.sin(th)
    X = (xx - ax - tx * SS) / sx; Y = (yy - ay - ty * SS) / sy
    mx = ax + X * c + Y * s - dx
    my = ay - X * s + Y * c - dy
    out = cv2.remap(base, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    out = cv2.resize(out, (W // SS, H // SS), interpolation=cv2.INTER_AREA)
    a = out[:, :, 3:]
    rgb = np.where(a > 0.5, out[:, :, :3] / np.maximum(a, 1) * 255, 0)
    a8 = np.clip(a[:, :, 0] * 1.0, 0, 255)
    a8 = np.where(a8 < 40, 0, np.minimum(255, a8 * 1.15))     # limpa o véu fraco de borda
    return np.dstack([np.clip(rgb, 0, 255), a8]).astype(np.uint8)


def build():
    art = cutout()
    ah = round(art.shape[0] * ART_W / art.shape[1])
    small = premult_resize(art, ART_W * SS, ah * SS)
    base = np.zeros((FH * SS, FW * SS, 4), np.float32)
    ox, oy = (FW - ART_W) * SS // 2, (FH - ah) * SS - 6 * SS
    base[oy:oy + small.shape[0], ox:ox + small.shape[1]] = small
    rows = []
    # parado: respira e as chamas ondulam devagar
    rows.append([frame(base, ty=1.6 * math.sin(2 * math.pi * k / 7), amp=1.6, ph=-k / 7, amp2=.8) for k in range(7)])
    # andando: balança mais, inclina para a frente e as chamas correm para trás
    rows.append([frame(base, ty=2.4 * math.sin(2 * math.pi * k / 10), tx=1.5 * math.sin(2 * math.pi * k / 10 + 1), rot=-3 + 1.5 * math.sin(2 * math.pi * k / 10), amp=2.6, ph=-2 * k / 10, amp2=1.2) for k in range(10)])
    # bote: recua, salta para a frente, fecha a mordida e volta
    bote = [(-8, 2, 3, .96, 1.04, -2), (4, -2, -5, 1.04, .98, 4), (16, -3, -9, 1.08, .96, 9), (9, 0, -4, 1.03, 1, 4), (0, 0, 0, 1, 1, 0)]
    rows.append([frame(base, tx=t[0], ty=t[1], rot=t[2], sx=t[3], sy=t[4], rot_head=t[5], amp=3 + k, ph=-k / 5, amp2=1.2) for k, t in enumerate(bote)])
    # especial: abaixa a cabeça, uiva para cima e as chamas incham
    esp = []
    for k in range(12):
        t = k / 12; h = math.sin(math.pi * t)
        esp.append(frame(base, ty=-2 * h, rot_head=-9 * math.sin(2 * math.pi * t), amp=2 + 2.5 * h, ph=-t, amp2=1 + 1.5 * h, sx=1 + .02 * h, sy=1 + .03 * h))
    rows.append(esp)
    sheet = np.zeros((FH * len(rows), FW * COLS, 4), np.uint8)
    for r, fr in enumerate(rows):
        for k, f in enumerate(fr): sheet[r * FH:(r + 1) * FH, k * FW:(k + 1) * FW] = f
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    Image.fromarray(sheet).save(OUT)
    print("salvo", OUT, sheet.shape)
    if "--preview" in os.sys.argv:
        pv = Image.new("RGBA", (sheet.shape[1], sheet.shape[0]), (34, 28, 44, 255)); pv.alpha_composite(Image.fromarray(sheet))
        pv.convert("RGB").save("/tmp/gd/sheet_prev.png")


if __name__ == "__main__":
    build()
