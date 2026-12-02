"""Folhas dos dragões novos (p216.181) → assets/pixel-art/bosses/boss-dragon3.png (Dragão Ancião, vermelho, cores da
arte de referência) e boss-pale-dragon.png (Dragão Pálido do Vulcão, cinza-cinza com brasas nas pontas dos espinhos).
Quadros 256×256, 8 colunas (2048 de largura: cabe no limite de 4096 dos celulares; a antiga tinha 8192):
   0–7 parado · 8–15 andando · 16–23 mordida/garra · 24–35 sopro de fogo · 36–39 cuspe (bola de fogo)
  40–47 voando · 48–55 rugido · 56–59 dano · 60–67 morte
Fontes: scripts/art-src/dragao/<anim>.png (scripts/gerar_dragao.py)."""
import os, colorsys
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "scripts/art-src/dragao"); F = 256; COLS = 8
def fr(n): im = Image.open(os.path.join(S, n + ".png")).convert("RGBA"); return [im.crop((i * F, 0, i * F + F, F)) for i in range(im.width // F)]
def hard(f):   # p216.182: contorno seco (o PixelLab deixa ~5 mil pixels de borda semitransparente, que borram no jogo)
    a = np.array(f); a[:, :, 3] = np.where(a[:, :, 3] >= 128, 255, 0); return Image.fromarray(a, "RGBA")
def shift(f, dx, dy): o = Image.new("RGBA", f.size); o.alpha_composite(f, (int(dx), int(dy))) if dx >= 0 and dy >= 0 else o.paste(f, (int(dx), int(dy)), f); return o
def steady(frames, ref_cx=122.5, base=249):
    """trava o passo: o centro do corpo (parte de baixo) e a base dos pés ficam no mesmo lugar em todos os quadros
    (a caminhada do PixelLab escorregava ~7 px para o lado e quicava ~6 px)"""
    out = []
    for f in frames:
        a = np.array(f)[:, :, 3] > 0; ys, xs = np.nonzero(a); low = ys > 150
        out.append(shift(f, round(ref_cx - xs[low].mean()), base - ys.max()))
    return out
br = fr("breath")
# sopro: inspira (1–3) e solta o fogo (4–8); o laço do fogo repete 5–8 (os quadros 9–12 trocavam as asas de repente)
breath = br[1:9] + br[5:9]
seq = fr("idle")[1:9] + steady(fr("walk")[1:9]) + fr("bite")[1:9] + breath + fr("hurt")[0:4] + fr("fly2")[1:9] + fr("roar")[1:9] + fr("hurt2")[1:5] + fr("death")[1:9]
seq = [hard(f) for f in seq]
assert len(seq) == 68, len(seq)
rows = (len(seq) + COLS - 1) // COLS; sheet = Image.new("RGBA", (F * COLS, F * rows))
for i, f in enumerate(seq): sheet.alpha_composite(f, ((i % COLS) * F, (i // COLS) * F))
out = os.path.join(ROOT, "assets/pixel-art/bosses")
def save(im, n):   # paleta de 255 cores por mediana (erro médio <1/255) + 1 transparente
    a = np.array(im); q = Image.fromarray(a[:, :, :3]).quantize(255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    idx = np.array(q); idx[a[:, :, 3] == 0] = 255; pal = q.getpalette()[:765] + [0, 0, 0]
    o = Image.fromarray(idx.astype(np.uint8), "P"); o.putpalette(pal); o.info["transparency"] = 255; o.save(os.path.join(out, n), optimize=True, transparency=255)
save(sheet, "boss-dragon3.png")
def cinza(Hd, S_, V):
    if 12 <= Hd <= 48 and S_ > .55 and V > .75: return (Hd / 360, S_, V)                 # fogo, olhos e brasas
    if 20 <= Hd <= 50 and S_ <= .55: return (30 / 360, S_ * .25, V * .9)                 # chifres, garras, barriga
    if 260 <= Hd <= 340: return (230 / 360, S_ * .25, V * .8)                            # membrana das asas
    return (0, S_ * .05, V * .85 + .06)                                                  # escamas
a = np.array(sheet).astype(float) / 255; ys, xs = np.nonzero(a[:, :, 3]); cache = {}
for y, x in zip(ys, xs):
    k = tuple((a[y, x, :3] * 255).astype(int))
    if k not in cache: H, S_, V = colorsys.rgb_to_hsv(*a[y, x, :3]); cache[k] = colorsys.hsv_to_rgb(*cinza(H * 360, S_, V))
    a[y, x, :3] = cache[k]
save(Image.fromarray((a * 255).round().astype(np.uint8), "RGBA"), "boss-pale-dragon.png")
print("dragões", sheet.size)
