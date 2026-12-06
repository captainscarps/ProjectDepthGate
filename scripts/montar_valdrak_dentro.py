"""Junta os blocos pintados de uma sala de dentro (scripts/gerar_valdrak_dentro.py) numa camada só, recortada: entra
só a sala (com a parede de cima) e o vazio preto que virou parede — corredores e salas vizinhas ficam como estão.
Saída: assets/pixel-art/valdrak/vd-<sala>.png + a posição em scripts/source/valdrak-salas.js"""
import os, sys, json
import numpy as np
from scipy import ndimage
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_valdrak_dentro import andar, SALAS, OUT, ROOT
D = json.load(open(os.path.join(ROOT, "assets/castle2/castle-data.json")))["floors"]
REG = {}
# colisão das peças pintadas: [centro x, centro y, largura, altura] — vista de cima, a mesa inteira é sólida
SOL = {"t-salao": [[771, 1050, 138, 50], [771, 1230, 138, 50], [1075, 1050, 90, 50], [1166, 1286, 60, 26]],
 "t-arsenal": [[304, 1060, 34, 20], [360, 1052, 48, 52], [110, 1045, 70, 36], [368, 975, 30, 26], [80, 1145, 30, 24], [96, 1212, 60, 40], [148, 1232, 36, 36], [345, 1258, 74, 22]],
 "t-galeria": [[1490, 975, 22, 26], [1520, 980, 30, 18], [1780, 972, 22, 26], [1630, 1180, 100, 36]],
 "t-capela": [[254, 472, 76, 46], [152, 550, 74, 30], [92, 570, 40, 50], [152, 620, 80, 30], [350, 548, 80, 30], [350, 620, 80, 28], [420, 575, 36, 50], [410, 715, 40, 60], [84, 465, 30, 26], [426, 468, 28, 30]],
 "t-biblioteca": [[1472, 470, 116, 30], [1728, 470, 116, 30], [1600, 482, 40, 26], [1602, 588, 70, 30], [1716, 670, 90, 70]],
 "t-antecamara": [[800, 610, 60, 48]],
 "t-trono": [[930, 225, 60, 30], [1196, 260, 80, 90]],
 "s-escada": [[80, 340, 30, 26], [80, 370, 30, 26], [100, 400, 70, 26], [368, 380, 30, 40], [320, 402, 60, 22]],
 "s-celas": [[676, 244, 72, 14], [918, 244, 340, 14], [800, 292, 8, 70], [800, 420, 8, 50], [928, 420, 8, 50], [1012, 316, 152, 12],
            [798, 189, 8, 122], [956, 189, 8, 122], [929, 293, 8, 74]],   # p216.257: divisórias entre as celas de cima e a grade da cela de baixo
 "s-cripta": [[580, 735, 80, 50], [740, 735, 80, 50], [580, 870, 80, 56], [740, 870, 80, 56], [580, 955, 80, 56], [740, 955, 80, 56], [886, 960, 80, 60]],
 "s-passagem": []}
# coisas penduradas no teto (lustres): recorte da própria pintura desenhado ACIMA dos personagens
LUS = {"t-salao": [(770, 974), (1097, 974), (932, 886)]}   # mesmos centros de scripts/gerar_valdrak_teto.py
TETO = {}
# olhos pintados na parede (centro x, y no mundo, raios da íris): a pupila sai da pintura e vira peça que segue o herói
OLHOS_IN = {"t-trono": [(720, 97, 15, 12), (929, 95, 15, 13)]}
OLHOS = {}

# p216.258: emendas entre blocos pintados (linha reta de tom diferente). Montagem pelo gradiente: nas colunas/linhas
# onde um bloco encontra o outro, o "degrau" de brilho/cor não entra no desenho, e a camada é refeita (Poisson) para
# reproduzir o resto do desenho — o detalhe fica, a reta some.
CORTES = {"t-trono": [("x", 800), ("x", 1088)], "s-cripta": [("x", 672), ("x", 992)], "t-salao": [("x", 736), ("x", 864), ("x", 1120), ("x", 1248)]}
def sem_emendas(out, bx0, by0, cortes):
    from scipy import fft
    a = out[..., :3].astype(np.float32); H_, W_ = a.shape[:2]; op = out[..., 3] > 0
    gx = a[:, 1:] - a[:, :-1]; gy = a[1:] - a[:-1]
    gx[~(op[:, 1:] & op[:, :-1])] = 0; gy[~(op[1:] & op[:-1])] = 0
    for ax, v in cortes:
        c = v - (bx0 if ax == "x" else by0)
        if ax == "x" and 0 < c < W_: gx[:, max(0, c - 14):c + 14] = 0
        if ax == "y" and 0 < c < H_: gy[max(0, c - 14):c + 14] = 0
    div = np.zeros_like(a); div[:, :-1] += gx; div[:, 1:] -= gx; div[:-1] += gy; div[1:] -= gy
    kx = 2 * np.cos(np.pi * np.arange(W_) / W_) - 2; ky = 2 * np.cos(np.pi * np.arange(H_) / H_) - 2
    den = ky[:, None] + kx[None, :]; den[0, 0] = 1; res = a.copy()
    for ch in range(3):
        d = fft.dctn(-div[..., ch], type=2, norm="ortho") / -den; d[0, 0] = 0
        sol = fft.idctn(d, type=2, norm="ortho"); sol += a[..., ch][op].mean() - sol[op].mean(); res[..., ch] = sol
    # só perto das emendas muda (até 140 px); longe delas fica o original
    wgt = np.zeros((H_, W_), np.float32)
    for ax, v in cortes:
        c = v - (bx0 if ax == "x" else by0)
        d = np.abs((np.arange(W_)[None, :] if ax == "x" else np.arange(H_)[:, None]) - c)
        wgt = np.maximum(wgt, np.clip(1 - d / 140, 0, 1))
    wgt = (wgt * op)[..., None]
    out[..., :3] = np.clip(a * (1 - wgt) + res * wgt, 0, 255).astype(out.dtype)
    return out
REMENDO = {"t-salao": [(1168, 1104, 48, 80, -160)]}   # (x, y, w, h, deslocamento vertical da origem)
for (f, sala), blks in SALAS.items():
    raw = np.array(andar(f)); H, W = raw.shape[:2]
    rm = next(r["rect"] for r in D[f]["rooms"] if r["id"] == sala)
    can = np.zeros((H, W, 4), np.float32)
    for x, y in blks:
        b = np.array(Image.open(os.path.join(OUT, f"{f}-{x}-{y}.png" if sala == "t-salao" else f"{sala}-{x}-{y}.png")).convert("RGBA")).astype(np.float32)
        h, w = min(512, H - y), min(512, W - x); b = b[:h, :w]
        old = can[y:y + h, x:x + w]; ov = old[..., 3] > 0
        if ov.sum() > 2000:   # bloco seguinte: mesmo tom do anterior (ganho por canal na faixa comum) e mistura em rampa
            g = old[ov][:, :3].mean(0) / (b[ov][:, :3].mean(0) + 1); b[..., :3] = np.clip(b[..., :3] * g, 0, 255)
            xs = np.nonzero(ov.any(0))[0]; ramp = np.ones((h, w), np.float32)
            if len(xs) and xs.min() == 0 and xs.max() < w - 1:   # sobreposição à esquerda: rampa horizontal
                e = xs.max() + 1; ramp[:, :e] = np.linspace(0, 1, e)[None, :]
            # a parte nova (fora da faixa comum) recebe a cor do bloco anterior (média e desvio por canal), senão o
            # PixelLab mantém o tom do mapa cru ali e aparece uma "linha" de luz
            ref = old[ov][:, :3]; nw = ~ov & (b[..., 3] > 0)
            if nw.sum() > 1000:
                mu_r, sd_r = ref.mean(0), ref.std(0) + 1; src = b[nw][:, :3]; mu_s, sd_s = src.mean(0), src.std(0) + 1
                t = np.clip((b[..., :3] - mu_s) / sd_s * sd_r + mu_r, 0, 255)
                wgt = np.clip(np.array(Image.fromarray(np.where(ov, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(24))).astype(np.float32) / 255, 0, 1)
                b[..., :3] = b[..., :3] * (1 - wgt[..., None]) + t * wgt[..., None]
            b = old * (1 - ramp[..., None]) * ov[..., None] + b * np.where(ov[..., None], ramp[..., None], 1)
        can[y:y + h, x:x + w] = b
    x0, y0, x1, y1 = (rm["x"]) * 32, (rm["y"] - 3) * 32, (rm["x"] + rm["w"]) * 32, (rm["y"] + rm["h"]) * 32
    m = np.zeros((H, W), np.uint8); m[y0:y1, x0:x1] = 255
    void = (raw[..., :3].max(-1) < 22) | (raw[..., 3] == 0)                # vazio preto → parede pintada (perto da sala)
    near = np.zeros((H, W), bool); near[max(0, y0 - 96):y1 + 96, max(0, x0 - 96):x1 + 96] = True
    m[void & near & (can[..., 3] > 0)] = 255
    m = np.array(Image.fromarray(m).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)
    floor = ~void
    soft = np.array(Image.fromarray(np.where(m > 127, 255, 0).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))).astype(np.float32)
    ring = floor & (m > 0) & (np.array(Image.fromarray(np.where(floor, 255, 0).astype(np.uint8)).filter(ImageFilter.MinFilter(9))) > 0)
    m = np.where(ring & ~((np.arange(W)[None, :] >= x0 + 16) & (np.arange(W)[None, :] < x1 - 16) & (np.arange(H)[:, None] >= y0 + 16) & (np.arange(H)[:, None] < y1 - 16)), np.minimum(m, soft), m).astype(np.uint8)
    ys, xs = np.nonzero(m); bx0, by0, bx1, by1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    out = can[by0:by1, bx0:bx1].copy(); out[..., 3] = m[by0:by1, bx0:bx1] * (can[by0:by1, bx0:bx1, 3] > 0)
    for (px, py, pw, ph, dy) in REMENDO.get(sala, []):   # pedaço cortado pela borda da sala → chão pintado de outro lugar
        out[py - by0:py - by0 + ph, px - bx0:px - bx0 + pw, :3] = can[py + dy:py + dy + ph, px:px + pw, :3]
    # lustres: o chão sem lustre (inpaint) entra na camada e o lustre vira peça do teto (acima dos personagens)
    TETO[sala] = []
    for i, (cx, cy) in enumerate(LUS.get(sala, [])):
        pc = os.path.join(OUT, f"teto-{sala}-{i}-chao.png"); pl = os.path.join(OUT, f"teto-{sala}-{i}-lustre.png")
        if not (os.path.exists(pc) and os.path.exists(pl)): continue
        lx, ly = cx - bx0 - 64, max(0, cy - by0 - 64)
        ch = np.array(Image.open(pc).convert("RGBA").resize((128, 128))).astype(np.float32)
        lu = np.array(Image.open(pl).convert("RGBA"))
        mk = ndimage.binary_dilation(lu[..., 3] > 0, iterations=3)          # só onde estava o lustre (+ borda)
        h_, w_ = min(128, out.shape[0] - ly), min(128, out.shape[1] - lx)
        reg = out[ly:ly + h_, lx:lx + w_]; m2 = mk[:h_, :w_]
        reg[m2, :3] = ch[:h_, :w_][m2, :3]
        k = f"vd-lustre-{sala}-{i}"; Image.fromarray(lu).save(os.path.join(ROOT, f"assets/pixel-art/valdrak/{k}.png"))
        TETO[sala].append([int(lx + bx0), int(ly + by0), k])
    if sala in CORTES: out = sem_emendas(out, bx0, by0, CORTES[sala])
    OLHOS[sala] = []
    for i, (wx, wy, RX, RY) in enumerate(OLHOS_IN.get(sala, [])):
        EX, EY = wx - bx0, wy - by0; o = out.astype(np.float32); H_, W_ = o.shape[:2]
        yy, xx = np.mgrid[0:H_, 0:W_]; d = np.sqrt(((xx - EX) / RX) ** 2 + ((yy - EY) / RY) ** 2); iris = d < 1
        lum = o[..., :3].mean(-1); pup = iris & (lum < np.percentile(lum[iris], 25)) & (np.abs(xx - EX) <= 4)
        lb, nl = ndimage.label(pup); pup = lb == (1 + np.argmax(ndimage.sum(pup, lb, range(1, nl + 1))))   # só a fenda (sem pontos soltos)
        cut = ndimage.binary_dilation(pup, iterations=2) & iris                 # fenda + o brilho em volta dela
        pu = np.zeros((RY * 2 + 4, RX * 2 + 4, 4), np.uint8)
        for y_, x_ in zip(*np.nonzero(cut)): pu[y_ - EY + RY + 2, x_ - EX + RX + 2] = (*o[y_, x_, :3].astype(np.uint8), 255 if pup[y_, x_] else 170)
        keep = (iris & ~cut).astype(np.float32); den = ndimage.gaussian_filter(keep, 3) + 1e-6   # íris refeita: média suave da volta
        for ch_ in range(3): o[..., ch_] = np.where(cut, ndimage.gaussian_filter(o[..., ch_] * keep, 3) / den, o[..., ch_])
        gl = np.clip(1 - d, 0, 1) * iris
        o[..., 0] += gl * 50; o[..., 1] += gl * 8; o[..., 2] += gl * 80
        out = np.clip(o, 0, 255).astype(np.uint8)
        k = f"vd-pupila-{sala}-{i}"; Image.fromarray(pu).save(os.path.join(ROOT, f"assets/pixel-art/valdrak/{k}.png"))
        OLHOS[sala].append({"x": wx, "y": wy, "rx": RX, "ry": RY, "mx": RX - 6, "my": RY - 6, "k": k})
    Image.fromarray(out.astype(np.uint8)).save(os.path.join(ROOT, f"assets/pixel-art/valdrak/vd-{sala}.png"), optimize=True)
    REG[sala] = {"f": f, "x": int(bx0), "y": int(by0)}; print(sala, out.shape)

open(os.path.join(ROOT, "scripts/source/valdrak-salas.js"), "w").write(
    "/* gerado por scripts/montar_valdrak_dentro.py — salas de dentro pintadas como cena: posição da camada e colisões */\n"
    f"const __VD_SALAS = {json.dumps(REG)};\nconst __VD_SALAS_SOL = {json.dumps(SOL)};\nconst __VD_SALAS_TETO = {json.dumps(TETO)};\nconst __VD_SALAS_OLHOS = {json.dumps(OLHOS)};\n")
