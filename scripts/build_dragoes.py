"""Dragões em alta (p216.186; refeitos do zero em p216.187) — Fortaleza, Vulcão e os quatro do modo Infinito.
Fonte: scripts/art-src/dragoes/<desenho>/<anim>.png (PixelLab, scripts/gerar_dragoes2.py), cores em scripts/dragoes_cores.py.
Cada quadro (256 px) passa por: cores da variante, limpeza do ruído (pontos soltos de cor), ampliação 2× com xBR (ffmpeg;
arredonda as diagonais sem borrar) e recorte do retângulo útil. Saída em atlas (Phaser multiatlas):
  assets/pixel-art/bosses/<tex>.json + <tex>-<n>.png (páginas até 4096 px) · <tex>-ret.png (retrato do bestiário)
Quadros "0".."67" (512×512 lógicos, recortados): 0–7 parado · 8–15 andando · 16–23 mordida/garra · 24–35 sopro de fogo ·
36–39 cuspe · 40–47 voando · 48–55 rugido · 56–59 dano · 60–67 morte. No jogo: escala 0,5 (dragoes.js).
Uso: python3 scripts/build_dragoes.py [textura…]"""
import os, json, subprocess, colorsys
import numpy as np
from PIL import Image
from scipy import ndimage
import sys
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dragoes_cores as CORES
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/dragoes"); OUT = os.path.join(ROOT, "assets/pixel-art/bosses"); F = 256; K = 2; PAGE = 4096
# textura → (desenho, paleta ou None)
TEX = {"boss-dragon3": ("fortaleza", None), "boss-pale-dragon": ("palido", None),   # p216.226: desenho próprio (antes "vulcao" recolorido)
      
       "boss-dg-esmeralda": ("serpe", CORES.VARS["esmeralda"]), "boss-dg-abissal": ("serpe", CORES.VARS["abissal"]),
       "boss-dg-safira": ("classico", CORES.VARS["safira"]), "boss-dg-dourado": ("classico", CORES.VARS["dourado"])}
def fr(d, n): im = Image.open(os.path.join(SRC, d, n + ".png")).convert("RGBA"); return [im.crop((i * F, 0, i * F + F, F)) for i in range(im.width // F)]
def shift(f, dx, dy): o = Image.new("RGBA", f.size); o.paste(f, (int(dx), int(dy)), f); return o
def steady(d, frames):   # caminhada travada no lugar (o PixelLab escorrega e quica); referência: o conceito parado
    a = np.array(Image.open(os.path.join(SRC, d, "src.png")))[:, :, 3] > 0; ys, xs = np.nonzero(a); cut = ys.min() + (ys.max() - ys.min()) * .6
    ref_cx, base = xs[ys > cut].mean(), ys.max(); out = []
    for f in frames:
        a = np.array(f)[:, :, 3] > 0; ys, xs = np.nonzero(a); out.append(shift(f, round(ref_cx - xs[ys > cut].mean()), base - ys.max()))
    return out
def seq(d):
    br = fr(d, "breath")
    s = fr(d, "idle")[1:9] + steady(d, fr(d, "walk")[1:9]) + fr(d, "bite")[1:9] + br[1:9] + br[5:9] + fr(d, "spit")[1:5] + fr(d, "fly")[1:9] + fr(d, "roar")[1:9] + fr(d, "hurt")[1:5] + fr(d, "death")[1:9]
    assert len(s) == 68, len(s); return s
def denoise(a, thr=70):   # troca pontos de cor soltos pela mediana dos vizinhos (não mexe no contorno)
    rgb = a[:, :, :3].astype(int); al = a[:, :, 3] > 0
    med = np.stack([ndimage.median_filter(rgb[:, :, c], size=3) for c in range(3)], -1)
    m = (np.abs(rgb - med).sum(-1) > thr) & al & (ndimage.uniform_filter(al.astype(float), 3) * 9 >= 8)
    rgb[m] = med[m]; o = a.copy(); o[:, :, :3] = rgb; return o
def xbr(arr):
    h, w = arr.shape[:2]
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-i", "-", "-vf", f"xbr=n={K}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], input=arr.tobytes(), capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(h * K, w * K, 3)
def hd(a):
    a = a.copy(); a[:, :, 3] = np.where(a[:, :, 3] >= 128, 255, 0); a = denoise(a); al = a[:, :, 3] > 0
    idx = ndimage.distance_transform_edt(~al, return_distances=False, return_indices=True)   # cor espalhada no fundo: contorno sem halo escuro
    R = xbr(a[:, :, :3][idx[0], idx[1]].astype(np.uint8)); A = xbr(np.repeat((al * 255).astype(np.uint8)[..., None], 3, -1))[:, :, 0]
    return np.dstack([R, np.where(A >= 128, 255, 0).astype(np.uint8)])
def recolor(a, fn, cache):
    a = a.copy(); ys, xs = np.nonzero(a[:, :, 3])
    for y, x in zip(ys, xs):
        k = tuple(int(v) for v in a[y, x, :3])
        if k not in cache:
            H, S_, V = colorsys.rgb_to_hsv(*(np.array(k) / 255)); h, s_, v = fn(H * 360, S_, V)
            cache[k] = tuple(int(round(c * 255)) for c in colorsys.hsv_to_rgb((h % 360) / 360, min(1, max(0, s_)), min(1, max(0, v))))
        a[y, x, :3] = cache[k]
    return a
def build(tex, frames):
    W = F * K; items = []
    for i, f in enumerate(frames):
        a = hd(f); ys, xs = np.nonzero(a[:, :, 3]); x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
        items.append((i, a[y0:y1, x0:x1], int(x0), int(y0)))
    # prateleiras (shelf packing) em páginas de até PAGE×PAGE
    pages, cur, x, y, sh = [], [], 0, 0, 0
    for it in sorted(items, key=lambda t: -t[1].shape[0]):
        h, w = it[1].shape[:2]
        if x + w > PAGE: x, y, sh = 0, y + sh + 1, 0
        if y + h > PAGE: pages.append(cur); cur, x, y, sh = [], 0, 0, 0
        cur.append((it, x, y)); x += w + 1; sh = max(sh, h)
    cur and pages.append(cur)
    tx = []
    for p, pl in enumerate(pages):
        pw = max(x + it[1].shape[1] for it, x, y in pl); ph = max(y + it[1].shape[0] for it, x, y in pl)
        img = np.zeros((ph, pw, 4), np.uint8); fr_ = []
        for (i, a, ox, oy), x, y in pl:
            h, w = a.shape[:2]; img[y:y + h, x:x + w] = a
            fr_.append({"filename": str(i), "frame": {"x": x, "y": y, "w": w, "h": h}, "rotated": False, "trimmed": True,
                        "spriteSourceSize": {"x": ox, "y": oy, "w": w, "h": h}, "sourceSize": {"w": W, "h": W}})
        q = Image.fromarray(img[:, :, :3]).quantize(255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)   # 255 cores + transparente
        ix = np.array(q); ix[img[:, :, 3] == 0] = 255; o = Image.fromarray(ix.astype(np.uint8), "P"); o.putpalette(q.getpalette()[:765] + [0, 0, 0])
        name = f"{tex}-{p}.png"; o.save(os.path.join(OUT, name), optimize=True, transparency=255)
        tx.append({"image": name, "format": "RGBA8888", "size": {"w": pw, "h": ph}, "scale": 1, "frames": sorted(fr_, key=lambda f: int(f["filename"]))})
    json.dump({"textures": tx, "meta": {"app": "build_dragoes.py", "version": "1"}}, open(os.path.join(OUT, tex + ".json"), "w"), separators=(",", ":"))
    r = items[0]; ret = np.zeros((W, W, 4), np.uint8); h, w = r[1].shape[:2]; ret[r[3]:r[3] + h, r[2]:r[2] + w] = r[1]
    Image.fromarray(ret, "RGBA").save(os.path.join(OUT, tex + "-ret.png"), optimize=True)
    print(tex, [(t["image"], t["size"]["w"], t["size"]["h"]) for t in tx], "memória", round(sum(t["size"]["w"] * t["size"]["h"] for t in tx) * 4 / 2 ** 20, 1), "MB")
def run(tex):
    d, pal = TEX[tex]; arr = [np.array(f) for f in seq(d)]; cache = {}
    build(tex, [recolor(a, pal, cache) for a in arr] if pal else arr)
if __name__ == "__main__":
    with Pool(min(6, os.cpu_count() or 2)) as P: P.map(run, sys.argv[1:] or list(TEX))
