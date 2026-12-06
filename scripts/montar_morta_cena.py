#!/usr/bin/env python3
"""Monta a Floresta Morta pintada (p216.256): junta os blocos de scripts/art-src/morta/bloco-<x>-<y>.png (pintados em
sequência por scripts/gerar_morta_cena.py) com emendas suaves na sobreposição, aplica os retoques (retoque-<x>-<y>.png,
se houver) e corta em 6 peças de 768×960 (assets/pixel-art/morta/mc-<i>-<j>.png) — o jogo põe as peças no lugar.
Também grava a colisão das peças pintadas (scripts/source/morta-cena-dados.js).
Uso: python3 scripts/montar_morta_cena.py"""
import os, json, glob
import numpy as np
from PIL import Image, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(ROOT, "scripts/art-src/morta")
OUT = os.path.join(ROOT, "assets/pixel-art/morta"); W, H = 2304, 1920
XS = [0, 448, 896, 1344, 1792]; YS = [0, 469, 938, 1408]
# colisão das peças pintadas: [centro x, centro y, largura, altura] (medida na pintura final, só a base)
SOL = [[490, 296, 28, 14], [272, 236, 24, 12], [301, 553, 58, 45], [546, 560, 26, 30], [1069, 474, 16, 10], [1306, 520, 20, 12], [1100, 232, 40, 12], [1715, 278, 96, 64], [1952, 266, 84, 64], [1904, 448, 30, 14], [2085, 410, 24, 12], [1715, 522, 230, 36], [2003, 522, 218, 36], [1650, 170, 80, 18], [312, 811, 240, 16], [206, 906, 22, 118], [525, 946, 52, 16], [640, 946, 102, 16], [531, 822, 20, 12], [592, 854, 20, 12], [563, 877, 20, 12], [541, 909, 20, 12], [630, 915, 20, 12], [662, 890, 20, 12], [659, 826, 20, 12], [682, 819, 20, 12], [310, 1107, 160, 18], [243, 1000, 20, 14], [592, 1100, 110, 14], [1042, 992, 99, 38], [1112, 992, 35, 60], [1214, 992, 35, 60], [1280, 994, 77, 36], [1309, 1021, 58, 30], [1320, 1072, 22, 96], [981, 1104, 42, 70], [1040, 1140, 96, 22], [1019, 797, 118, 50], [1312, 874, 96, 80], [1170, 1139, 160, 14], [1920, 952, 20, 12], [2066, 960, 20, 12], [1968, 1105, 40, 16], [2068, 1080, 20, 14], [2075, 1108, 44, 24], [1774, 1090, 38, 46], [1779, 1114, 16, 12], [563, 1453, 46, 26], [661, 1456, 45, 28], [528, 1524, 20, 54], [693, 1525, 22, 64], [602, 1456, 45, 28], [227, 1459, 67, 38], [229, 1714, 67, 42], [448, 1765, 512, 54], [234, 1650, 20, 14], [1358, 1498, 35, 115], [1358, 1728, 35, 128], [947, 1717, 26, 102], [992, 1432, 64, 20], [1299, 1430, 58, 20], [1170, 1784, 108, 34], [1088, 1765, 18, 14], [1631, 1720, 58, 58], [1754, 1750, 20, 14], [1984, 1748, 50, 16], [1856, 1772, 512, 44]]
GANHO = 1.04; CONTRASTE = 1.22   # a luz da fase (luz.js) já escurece; a pintura sai um pouco mais clara para não sumir

def ramp(n):
    return (np.arange(n) + .5) / n

def piso():
    import importlib.util
    sp = importlib.util.spec_from_file_location("g", os.path.join(ROOT, "scripts/gerar_morta_cena.py")); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
    m = g.piso(); return np.array(Image.fromarray((m * 255).astype(np.uint8)).resize((W, H), Image.NEAREST).filter(ImageFilter.GaussianBlur(10))).astype(np.float32) / 255

def ycc(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return np.stack([.299 * r + .587 * g + .114 * b, -.1687 * r - .3313 * g + .5 * b, .5 * r - .4187 * g - .0813 * b], -1)

def rgb(q):
    y, cb, cr = q[..., 0], q[..., 1], q[..., 2]
    return np.stack([y + 1.402 * cr, y - .34414 * cb - .71414 * cr, y + 1.772 * cb], -1)

def conteudo(rgbimg):
    """peso "chão" (1) × "mata" (0) tirado da PRÓPRIA pintura (brilho suavizado), não da grade de paredes da fase —
    usar a grade fazia a correção de cor seguir linhas retas de bloco de 32 px (retângulos de tom diferente)"""
    from scipy import ndimage
    Yb = ndimage.gaussian_filter(rgbimg.mean(-1), 6)
    return (1 / (1 + np.exp(-(Yb - 46) / 6))).astype(np.float32)

ALVO = {}
def tom(b, x, y):
    """cada bloco saiu do PixelLab com um tom diferente (do roxo ao verde): chão e mata de cada bloco recebem o brilho,
    o contraste e a cor do primeiro bloco (o do exemplo aprovado)"""
    m = conteudo(b); q = ycc(b); out = q.copy()
    for k, wgt in (("chao", m), ("mata", 1 - m)):
        sw = wgt.sum()
        if sw < 2000: continue
        mu_b = (q * wgt[..., None]).sum((0, 1)) / sw; sd_b = np.sqrt((((q[..., 0] - mu_b[0]) ** 2) * wgt).sum() / sw)
        if k not in ALVO: ALVO[k] = (mu_b, sd_b)
        mu, sd = ALVO[k]; ks = min(max(sd / max(sd_b, 1), .7), 1.4)
        out[..., 0] += wgt * ((q[..., 0] - mu_b[0]) * (ks - 1) + (mu[0] - mu_b[0]))
        out[..., 1] += wgt * (mu[1] - mu_b[1]); out[..., 2] += wgt * (mu[2] - mu_b[2])
    return rgb(out)

def traçado(can):
    """a pintura segue as paredes da fase: bloco de chão pintado escuro (mata) recebe chão de um vizinho e bloco de
    parede colado ao chão pintado claro (clareira) recebe mata — senão haveria árvore em que se anda por cima ou
    clareira com parede invisível"""
    import importlib.util
    sp = importlib.util.spec_from_file_location("g", os.path.join(ROOT, "scripts/gerar_morta_cena.py")); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
    m = g.piso(); T = 32; R, C = m.shape; Y = can.mean(-1)
    t = np.array([[np.median(Y[r * T:(r + 1) * T, c * T:(c + 1) * T]) for c in range(C)] for r in range(R)])
    sala = np.zeros_like(m)
    for _, ((x, y, w, h), _) in g.SALAS.items(): sala[y + 1:y + h - 1, x + 1:x + w - 1] = True
    fm, wm = np.median(t[m]), np.median(t[~m]); LIM = (fm + wm) / 2; BOMC = np.percentile(t[m], 40); BOMM = wm
    print("traçado: chão", round(fm), "mata", round(wm), "limite", round(LIM))
    viz = lambda r, c: any(0 <= r + a < R and 0 <= c + b < C and m[r + a, c + b] for a in (-1, 0, 1) for b in (-1, 0, 1))
    from scipy import ndimage
    Q = 64; yy, xx = np.mgrid[0:Q, 0:Q] - (Q - 1) / 2; fe = np.clip(1.25 - np.hypot(xx, yy) / 26, 0, 1)[..., None] ** 1.5; n = 0
    can = np.pad(can, ((16, 16), (16, 16), (0, 0)), mode="edge")
    for r in range(R):
        for c in range(C):
            ruim = m[r, c] and t[r, c] < wm + 8 and sala[r, c]   # só árvore pintada em chão andável; clareira avançando um pouco na mata fica (corrigir criava bordas retas na grade)
            if not ruim: continue
            alvo = (lambda rr, cc: m[rr, cc] and t[rr, cc] > BOMC) if m[r, c] else (lambda rr, cc: not m[rr, cc] and t[rr, cc] < BOMM)
            got = None
            for d in range(1, 6):
                for a, b in ((0, -d), (0, d), (-d, 0), (d, 0), (-d, -d), (d, d), (-d, d), (d, -d)):
                    rr, cc = r + a, c + b
                    if 0 <= rr < R and 0 <= cc < C and alvo(rr, cc): got = (rr, cc); break
                if got: break
            if not got: continue
            src = can[got[0] * T:got[0] * T + Q, got[1] * T:got[1] * T + Q].copy()   # (com a margem de 16 px)
            dst = can[r * T:r * T + Q, c * T:c * T + Q]
            if src.shape != dst.shape: continue
            can[r * T:r * T + Q, c * T:c * T + Q] = dst * (1 - fe) + src * fe; n += 1
    print("traçado: blocos corrigidos", n)
    return can[16:-16, 16:-16]

def montar():
    global MASK
    MASK = piso()
    can = np.zeros((H, W, 3), np.float32); acc = np.zeros((H, W, 1), np.float32); BL = {}; WT = {}
    for y in YS:
        for x in XS:
            b = np.array(Image.open(os.path.join(A, f"bloco-{x}-{y}.png")).convert("RGB")).astype(np.float32)
            b = tom(b, x, y)
            w = np.ones((512, 512, 1), np.float32)
            ox = 64 if x else 0; oy = (YS[YS.index(y)] - YS[YS.index(y) - 1] - 512) * -1 if y else 0
            if ox: w[:, :ox, 0] *= ramp(ox)[None, :]
            if x + 512 < W: w[:, -64:, 0] *= ramp(64)[None, ::-1]
            if oy > 0: w[:oy, :, 0] *= ramp(oy)[:, None]
            nxt = [v for v in YS if v > y]
            if nxt and y + 512 > nxt[0]: o2 = y + 512 - nxt[0]; w[-o2:, :, 0] *= ramp(o2)[::-1, None]
            BL[(x, y)] = b; WT[(x, y)] = w
    # montagem pelo GRADIENTE (Poisson): cada bloco entra com as suas diferenças entre pixels vizinhos (o desenho), e a
    # imagem final é a que melhor reproduz esse desenho no mapa todo. A diferença de cor/brilho de fundo entre blocos
    # (os retângulos e as retas onde um bloco termina) some, porque um "degrau" entre blocos não existe dentro de
    # nenhum bloco; o detalhe e as cores de cada bloco ficam.
    from scipy import ndimage, fft
    gx = np.zeros((H, W - 1, 3), np.float32); gy = np.zeros((H - 1, W, 3), np.float32)
    wx = np.zeros((H, W - 1, 1), np.float32); wy = np.zeros((H - 1, W, 1), np.float32)
    for (x, y), b in BL.items():
        w = WT[(x, y)]
        bx = b[:, 1:] - b[:, :-1]; by = b[1:] - b[:-1]
        # cada bloco foi pintado a partir da base com o vizinho já pintado colado na faixa de sobreposição: o PixelLab
        # às vezes manteve essa divisa como uma reta (roxo de um lado, cinza-esverdeado do outro). O "degrau" exatamente
        # nessa reta não entra no desenho — a montagem o desfaz
        if x: bx[:, 60:68] = 0
        if y: oy_ = YS[YS.index(y) - 1] + 512 - y; by[oy_ - 4:oy_ + 4] = 0
        if y <= 1344 < y + 512: by[1344 - y - 4:1344 - y + 4] = 0   # emenda da base (fileira nova de salas)
        ww_x = np.minimum(w[:, 1:], w[:, :-1]); ww_y = np.minimum(w[1:], w[:-1])
        gx[y:y + 512, x:x + 511] += bx * ww_x; wx[y:y + 512, x:x + 511] += ww_x
        gy[y:y + 511, x:x + 512] += by * ww_y; wy[y:y + 511, x:x + 512] += ww_y
        can[y:y + 512, x:x + 512] += b * w; acc[y:y + 512, x:x + 512] += w
    can /= np.maximum(acc, 1e-6)
    gx /= np.maximum(wx, 1e-6); gy /= np.maximum(wy, 1e-6)
    div = np.zeros((H, W, 3), np.float32)
    div[:, :-1] += gx; div[:, 1:] -= gx; div[:-1] += gy; div[1:] -= gy
    kx = 2 * np.cos(np.pi * np.arange(W) / W) - 2; ky = 2 * np.cos(np.pi * np.arange(H) / H) - 2
    den = ky[:, None] + kx[None, :]; den[0, 0] = 1
    out = np.zeros_like(can)
    for ch in range(3):
        d = fft.dctn(-div[..., ch], type=2, norm="ortho"); d = d / -den; d[0, 0] = 0
        sol = fft.idctn(d, type=2, norm="ortho")
        # o nível bem de fundo (escala de mapa) volta a ser o da colagem, para não derivar de um canto ao outro
        out[..., ch] = sol - ndimage.gaussian_filter(sol, 220) + ndimage.gaussian_filter(can[..., ch], 220)
    can = out
    # cor de fundo puxada para o roxo da cena (alguns blocos ficaram cinza-esverdeados); detalhe pequeno fica
    q = ycc(can); mu_c = ALVO["chao"][0]
    for ch in (1, 2):
        loc = ndimage.gaussian_filter(q[..., ch], 24)
        q[..., ch] += (mu_c[ch] - loc) * .75
    can = rgb(q)
    can = traçado(can)
    for f in sorted(glob.glob(os.path.join(A, "retoque-*.png"))):   # retoques (inpaint) por cima, com borda suave
        x, y = map(int, os.path.basename(f)[8:-4].split("-")); r = np.array(Image.open(f).convert("RGBA")).astype(np.float32)
        h, w = r.shape[:2]; m = (r[..., 3:] / 255)
        can[y:y + h, x:x + w] = can[y:y + h, x:x + w] * (1 - m) + r[..., :3] * m
    mu = can.mean((0, 1)); can = np.clip(((can - mu) * CONTRASTE + mu) * GANHO, 0, 255).astype(np.uint8)
    full = Image.fromarray(can); full.save(os.path.join(A, "cena.png"))
    os.makedirs(OUT, exist_ok=True)
    for j in range(2):
        for i in range(3):
            full.crop((i * 768, j * 960, i * 768 + 768, j * 960 + 960)).save(os.path.join(OUT, f"mc-{i}-{j}.png"), optimize=True)
    open(os.path.join(ROOT, "scripts/source/morta-cena-dados.js"), "w").write(
        "/* gerado por scripts/montar_morta_cena.py — Floresta Morta pintada: peças (3×2 de 768×960) e colisão das peças pintadas */\n"
        f"const __MC_SOL = {json.dumps(SOL)};\n")
    print("ok", full.size)

if __name__ == "__main__":
    montar()
