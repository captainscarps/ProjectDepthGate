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
SOL = {"t-salao": [[771, 1050, 138, 50], [771, 1230, 138, 50], [1075, 1050, 90, 50], [1166, 1286, 60, 26]]}
# coisas penduradas no teto (lustres): recorte da própria pintura desenhado ACIMA dos personagens
LUS = {"t-salao": [(770, 974), (1097, 974), (932, 886)]}   # mesmos centros de scripts/gerar_valdrak_teto.py
TETO = {}
REMENDO = {"t-salao": [(1168, 1104, 48, 80, -160)]}   # (x, y, w, h, deslocamento vertical da origem)
for (f, sala), blks in SALAS.items():
    raw = np.array(andar(f)); H, W = raw.shape[:2]
    rm = next(r["rect"] for r in D[f]["rooms"] if r["id"] == sala)
    can = np.zeros((H, W, 4), np.float32)
    for x, y in blks:
        b = np.array(Image.open(os.path.join(OUT, f"{f}-{x}-{y}.png")).convert("RGBA")).astype(np.float32)
        h, w = min(512, H - y), min(512, W - x); can[y:y + h, x:x + w] = b[:h, :w]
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
    Image.fromarray(out.astype(np.uint8)).save(os.path.join(ROOT, f"assets/pixel-art/valdrak/vd-{sala}.png"), optimize=True)
    REG[sala] = {"f": f, "x": int(bx0), "y": int(by0)}; print(sala, out.shape)

open(os.path.join(ROOT, "scripts/source/valdrak-salas.js"), "w").write(
    "/* gerado por scripts/montar_valdrak_dentro.py — salas de dentro pintadas como cena: posição da camada e colisões */\n"
    f"const __VD_SALAS = {json.dumps(REG)};\nconst __VD_SALAS_SOL = {json.dumps(SOL)};\nconst __VD_SALAS_TETO = {json.dumps(TETO)};\n")
