"""Junta os blocos pintados do Pátio (scripts/gerar_valdrak_patio.py) numa cena só, sem emenda:
cada bloco tem a cor/luz igualada à do que já foi colado (média e desvio por canal, medidos na faixa em comum) e entra
com uma borda de mistura larga. Depois a cena inteira recebe o tom escuro do bloco do portão.
Saída: assets/pixel-art/valdrak/vd-patio.png (região X0..X1 × Y0..Y1 do mundo)."""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_valdrak_cena import mundo, ROOT, OUT, escurece
X0, Y0, X1, Y1 = 384, 100, 1536, 800
ORD = [(768, 100), (384, 100), (1024, 100), (384, 288), (768, 288), (1024, 288)]
W = escurece(mundo()); can = np.array(W).astype(np.float32); done = np.zeros(can.shape[:2], bool)
for i, (x, y) in enumerate(ORD):
    b = np.array(Image.open(os.path.join(OUT, f"txt-{x}-{y}.png")).convert("RGBA")).astype(np.float32)
    pr = done[y:y + 512, x:x + 512]
    ref = can[y:y + 512, x:x + 512]
    # iguala o tom ao do bloco do portão (ganho por canal sobre o chão de pedra — pixels pouco saturados)
    sat = b[..., :3].max(-1) - b[..., :3].min(-1); flo = (sat < 40) & (b[..., 3] > 0)
    if i == 0: tgt = b[flo][:, :3].mean(0)
    else: b[..., :3] = np.clip(b[..., :3] * (tgt / (b[flo][:, :3].mean(0) + 1)), 0, 255)
    m = np.where(pr, 0, 255).astype(np.uint8)
    m = np.array(Image.fromarray(m).filter(ImageFilter.GaussianBlur(28))).astype(np.float32) / 255; m[~pr] = 1
    reg = can[y:y + 512, x:x + 512]
    can[y:y + 512, x:x + 512] = reg * (1 - m[..., None]) + b * m[..., None]
    done[y:y + 512, x:x + 512] = True
can[..., 3] = 255
out = Image.fromarray(np.clip(can, 0, 255).astype(np.uint8)).crop((X0, Y0, X1, Y1))
# só a borda da região inteira se mistura com o mapa de fora (12 px)
al = np.ones((Y1 - Y0, X1 - X0), np.float32); r = 12
for k in range(r): f = (k + 1) / r; al[k] *= f; al[-k - 1] *= f; al[:, k] *= f; al[:, -k - 1] *= f
o = np.array(out); o[..., 3] = (al * 255).astype(np.uint8); out = Image.fromarray(o)
os.makedirs(os.path.join(ROOT, "assets/pixel-art/valdrak"), exist_ok=True)
out.save(os.path.join(ROOT, "assets/pixel-art/valdrak/vd-patio.png"), optimize=True); print(out.size)
# peças grandes pintadas (medidas na pintura final; coordenadas do mundo)
SOLID = [[529, 498, 100, 26], [469, 572, 56, 28], [617, 578, 50, 22], [504, 708, 108, 26], [839, 718, 78, 22], [1384, 468, 88, 24], [1401, 578, 78, 22], [1224, 738, 70, 20]]
# ── olho: a pupila sai da pintura (vira um desenho à parte que acompanha o herói) e a íris ganha brilho roxo
EX, EY, RX, RY = 959 - X0, 272 - Y0, 15, 11          # centro e raio da íris na pintura (bloco do portão)
o = np.array(out).astype(np.float32); H_, W_ = o.shape[:2]
yy, xx = np.mgrid[0:H_, 0:W_]; iris = ((xx - EX) / RX) ** 2 + ((yy - EY) / RY) ** 2 < 1
lum = o[..., :3].mean(-1); pup = iris & (lum < np.percentile(lum[iris], 30))
irc = np.median(o[iris & ~pup][:, :3], 0)
pu = np.zeros((RY * 2 + 4, RX * 2 + 4, 4), np.uint8)
for y_, x_ in zip(*np.nonzero(pup)): pu[y_ - EY + RY + 2, x_ - EX + RX + 2] = (14, 4, 20, 255)
o[pup, :3] = irc
# íris mais acesa (no centro) — o olho do Observador brilha
d = np.sqrt(((xx - EX) / RX) ** 2 + ((yy - EY) / RY) ** 2)
gl = np.clip(1 - d, 0, 1) * iris
o[..., 0] += gl * 70; o[..., 1] += gl * 10; o[..., 2] += gl * 110
Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).save(os.path.join(ROOT, "assets/pixel-art/valdrak/vd-patio.png"), optimize=True)
Image.fromarray(pu).save(os.path.join(ROOT, "assets/pixel-art/valdrak/vd-pupila.png"))
open(os.path.join(ROOT, "scripts/source/valdrak-patio.js"), "w").write(
    "/* gerado por scripts/montar_valdrak_patio.py — posição da pintura do Pátio, do olho e das peças sólidas pintadas */\n"
    f"const __VD_PATIO = {{ x: {X0}, y: {Y0}, w: {X1 - X0}, h: {Y1 - Y0} }};\n"
    f"const __VD_OLHO = {{ x: {EX + X0}, y: {EY + Y0}, rx: {RX}, ry: {RY}, mx: {RX - 6}, my: {RY - 6} }};\n"
    "// colisão das peças grandes pintadas: [centro x, centro y, largura, altura] (só a base de cada uma)\n"
    f"const __VD_SOLID = {SOLID};\n")
print("olho ok", pup.sum())
