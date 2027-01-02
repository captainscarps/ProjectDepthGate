"""Neve sobre sprites prontos: árvores da floresta da Cidadela Glacial (usado por build_glacial_snow.py)."""
import io, json, os, subprocess
import numpy as np
from PIL import Image
import scipy.ndimage as nd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B = os.path.join(ROOT, "assets", "pixel-art"); ORIG = "819e6856"
NV = np.array(((104, 130, 178), (150, 176, 216), (196, 214, 240), (234, 243, 252)), float)
def _atlas(j, im, pre=""):
    A = im.convert("RGBA"); return {pre + n: A.crop((f["frame"]["x"], f["frame"]["y"], f["frame"]["x"] + f["frame"]["w"], f["frame"]["y"] + f["frame"]["h"])) for n, f in j["frames"].items()}
def _git(p): return subprocess.run(["git", "-C", ROOT, "show", f"{ORIG}:assets/pixel-art/{p}"], capture_output=True, check=True).stdout
def dunmere():
    o = {}
    for d, p in (("dunmere", "up"), ("severin", "sv")):
        i = 0
        while os.path.exists(f"{B}/{d}/{p}-p{i}.json"): o |= _atlas(json.load(open(f"{B}/{d}/{p}-p{i}.json")), Image.open(f"{B}/{d}/{p}-p{i}.png"), p + ":"); i += 1
    return o
def menor(im, k, flip=0):
    im = im.crop(im.getbbox()); a = np.array(im).astype(float); a[..., :3] *= a[..., 3:] / 255; w, h = round(im.width * k), round(im.height * k); z = np.stack([np.array(Image.fromarray(a[..., i].astype(np.float32)).resize((w, h), Image.LANCZOS)) for i in range(4)], -1); al = z[..., 3:]; z[..., :3] = np.clip(z[..., :3] / np.maximum(al, 1) * 255, 0, 255); z[..., 3] = np.where(al[..., 0] > 120, 255, 0); return z[:, ::-1] if flip else z
def nevada(a, quanto, seed, frio=(.86, 1.24, 1.06), ate=.86):
    """neve acumulada no alto da copa e no dorso de cada tufo, em manchas inteiras; o resto fica verde-frio"""
    R = np.random.RandomState(seed); m = a[..., 3] > 0; h, w = m.shape; l = a[..., :3].max(2); y = np.arange(h)[:, None] / h; copa = m & (y < ate)
    bl = lambda v, s: nd.gaussian_filter(np.where(m, v, 0.), s) / np.maximum(nd.gaussian_filter(m.astype(float), s), 1e-3); fino, largo = bl(l, 1.5), bl(l, 8); luz = (fino - largo); luz = luz / (luz[copa].std() + 1e-6)
    topo = np.zeros((h, w)); c = np.full(w, 999.)
    for k in range(h): c = np.where(m[k], np.where(c > 900, 0, c + 1), 999.); topo[k] = c
    n = nd.zoom(R.rand(h // 6 + 3, w // 6 + 3), 6, order=3)[:h, :w] - .5; g = a[..., :3].mean(2, keepdims=True); o = a.copy(); o[..., :3] = (g + (a[..., :3] - g) * 1.05) * np.array(frio)
    s = luz * .95 + np.clip(7 - topo, 0, 7) * .24 + n * .9 - y * .9 + (quanto - 1) * 1.5; v = copa & (s > .30); v = nd.binary_closing(nd.binary_opening(v, np.ones((2, 3))), np.ones((2, 2))) & copa; lb, q = nd.label(v); t = nd.sum(v, lb, range(1, q + 1)); v = np.isin(lb, 1 + np.flatnonzero(np.asarray(t) >= 9))
    dentro = np.zeros((h, w)); c = np.zeros(w)
    for k in range(h - 1, -1, -1): c = np.where(v[k], c + 1, 0); dentro[k] = c                                                   # altura até a borda de baixo da mancha: embaixo sombra, em cima branco
    o[v, :3] = NV[np.clip(dentro[v].astype(int), 1, 3)]; b = m & ~v & np.roll(v, 1, 0); o[b, :3] *= .62; borda = m & ~nd.binary_erosion(m); o[borda & ~v, :3] *= .5; return Image.fromarray(np.clip(o, 0, 255).astype(np.uint8))
def galhos(a, seed):
    R = np.random.RandomState(seed); m = a[..., 3] > 0; o = a.copy(); o[..., :3] = a[..., :3].mean(2, keepdims=True) * np.array((.80, .86, 1.0)); c = m & ~np.pad(m, ((1, 0), (0, 0)))[:-1]; c &= np.arange(m.shape[0])[:, None] < m.shape[0] * .9; e = c | np.roll(c, 1, 0) & m & (R.rand(*m.shape) > .35); o[e, :3] = NV[2]; o[c, :3] = NV[3]; return Image.fromarray(np.clip(o, 0, 255).astype(np.uint8))
def pecas():
    """árvores desenhadas já nevadas e no tamanho certo (scripts/gerar_arvores.py): nada é ampliado nem reduzido"""
    V = _atlas(json.loads(_git("glacial-snow/gs-props.json")), Image.open(io.BytesIO(_git("glacial-snow/gs-props.png")))); D = dunmere(); P = {}
    N = lambda n, f=0: (lambda im: im.transpose(Image.FLIP_LEFT_RIGHT) if f else im)((lambda im: im.crop(im.getbbox()))(Image.open(os.path.join(ROOT, "scripts", "art-src", "arvores", n + ".png")).convert("RGBA")))
    for n, a, f in (("tree_3", "nevado-0", 0), ("tree_8", "nevado-1", 0), ("tree_9", "nevado-3", 0), ("tree_2", "jovemN-1", 0), ("tree_4", "jovemN-6", 0), ("tree_5", "nevado-2", 1), ("tree_6", "jovemN-3", 1), ("tree_7", "nevado-1", 1),
                    ("tree_1", "jovemN-7", 0), ("tree_10", "jovemN-2", 1), ("tree_11", "jovemN-0", 0), ("tree_12", "jovemN-8", 0)): P[n] = N(a, f)
    def baixa(n, k, q=1.15, f=0): return nevada(menor(D[n], k, f), q, len(P) + 3, ate=.8)
    for n, (k, e) in {"stones_4": ("up:entB2", .8), "stones_5": ("up:rocA", .8), "stones_6": ("up:entB1", .74), "stones_7": ("up:pedras", .8), "stones_1": ("up:rochaB", 1.05), "tree_13": ("up:toco", .9), "tree_14": ("up:cepo", .8), "tree_15": ("up:toco", 1.05),
                      "greenery_1": ("up:moi0", 1.15), "greenery_2": ("up:sam0", .9), "greenery_3": ("up:sam1", .8), "greenery_6": ("up:moi1", 1), "greenery_9": ("up:moi0", 1.35)}.items(): P[n] = baixa(k, e)
    for n in ("stones_1", "stones_4", "stones_5", "stones_6", "stones_7"):                                                  # pedra de gelo: cinza-azulada, sem o musgo verde
        q = np.array(P[n]).astype(float); g = q[..., :3].mean(2, keepdims=True); q[..., :3] = (g + (q[..., :3] - g) * .18) * np.array((.90, .98, 1.16)); P[n] = Image.fromarray(np.clip(q, 0, 255).astype(np.uint8))
    for n, k in (("decor_1", "stones_4"), ("decor_8", "sign"), ("decor_6", "lamp"), ("decor_4", "banner"), ("decor_9", "barrel")): P[n] = V["gs-" + k] if n != "decor_1" else P["stones_5"]
    for n, k in (("stones_3", .45), ("stones_2", .55)): P[n] = baixa("up:pedras", k)
    for i, n in enumerate(("greenery_4", "greenery_5", "greenery_7", "greenery_8")): P[n] = baixa("up:sam0" if i % 2 else "up:sam1", .42 + .05 * i, 1.1, i > 1)
    return P
def textura():
    R = np.random.RandomState(9); a = np.zeros((400, 400))
    for e, k in ((50, 1), (20, .6), (8, .35)): g = R.rand(400 // e, 400 // e); a += nd.zoom(np.pad(g, 1, mode="wrap"), e, order=1)[e:e + 400, e:e + 400] * k
    a = (a - a.mean()) / a.std() * 7 + 236; return Image.fromarray(np.clip(np.stack([a - 4, a, a + 6], -1), 0, 255).astype(np.uint8))
