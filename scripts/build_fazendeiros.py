#!/usr/bin/env python3
"""Ziel e a esposa (p216.399): artes enviadas pelo Rafael (scripts/art-src/fazendeiros).
rostos → npc/<id>-p-<expressão>.png (128x128, 10 cada) · base → <id>-192.png (primeiro quadro das animações)
anim  → PixelLab animate-pixminimax a partir da base (PIXELLAB_API_KEY) · folha → npc/<id>.png (8 colunas de 128x192: idle, talk, special)
Uso: python3 scripts/build_fazendeiros.py rostos|base|anim|folha"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/fazendeiros"); N = os.path.join(ROOT, "assets/pixel-art/npc")
EX = {"ziel": ["talk", "special", "serio", "surpresa", "smug", "smile", "doubt", "aggression", "sadness", "calm"], "esposa": ["talk", "special", "doubt", "surpresa", "smug", "calm", "sadness", "aggression", "smile", "amor"]}
op = lambda n: Image.open(os.path.join(D, n + ".png")).convert("RGBA"); st = sys.argv[1]
def reduz(im, s, thr=120):                                                # média com alfa pré-multiplicado e borda dura
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; b = Image.merge("RGBA", [Image.fromarray(a[..., i]).resize((round(im.width * s), round(im.height * s)), Image.BOX).convert("F").convert("L") for i in range(4)])
    b = np.array(b).astype(np.float32); k = np.maximum(b[..., 3:], 1) / 255; b[..., :3] = np.clip(b[..., :3] / k, 0, 255); b[..., 3] = np.where(b[..., 3] > thr, 255, 0); b[b[..., 3] == 0] = 0; return Image.fromarray(b.astype("uint8"))
if st == "rostos":
    for id_, names in EX.items():
        im = op(id_ + "-rostos"); a = np.array(im); a[a[..., 3] < 60] = 0; CW, CH = im.width / 5, im.height / 2
        lab, n = nd.label(a[..., 3] > 60, np.ones((3, 3))); com = nd.center_of_mass(a[..., 3] > 60, lab, range(1, n + 1)); sz = nd.sum(a[..., 3] > 60, lab, range(1, n + 1))
        big = [(i + 1, c) for i, (c, z) in enumerate(zip(com, sz)) if z > 20000]
        for k, ex in enumerate(names):
            r, c = divmod(k, 5); cy, cx = (r + .5) * CH, (c + .5) * CW; b = min(big, key=lambda q: abs(q[1][0] - cy) + abs(q[1][1] - cx)); m = lab == b[0]; bx0 = np.nonzero(m.any(0))[0]; by0 = np.nonzero(m.any(1))[0]
            for i, (q, z) in enumerate(zip(com, sz)):                       # enfeites (faíscas, brilho, coração) do mesmo rosto
                if z > 150 and z <= 20000 and abs(q[0] - cy) < CH / 2 and bx0[0] - 90 < q[1] < bx0[-1] + 90: m |= lab == i + 1
            o = a.copy(); o[~m] = 0; ys, xs = np.nonzero(m); p = Image.fromarray(o).crop((xs.min(), ys.min(), xs.max() + 1, by0[-1] + 1)); s = min(126 / p.height * .985, 128 / (bx0[-1] - bx0[0] + 1)); s = 124 / 357 if s > 124 / 357 else s
            q = reduz(p, s); t = Image.new("RGBA", (128, 128)); mid = ((bx0[0] + bx0[-1]) / 2 - xs.min()) * s; x = round(64 - mid); x = min(max(x, 0), 128 - q.width) if q.width <= 128 else max(round(64 - mid), -2); t.paste(q, (x, 128 - q.height), q)
            t.save(os.path.join(N, f"{id_}-p-{ex}.png"), optimize=True); print(id_, ex, q.size, x)
if st == "base":
    for id_ in EX: im = op(id_); im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 60 else 0).getbbox()); q = reduz(im, 182 / im.height); t = Image.new("RGBA", (192, 192)); t.paste(q, ((192 - q.width) // 2, 188 - q.height), q); t.save(os.path.join(D, id_ + "-192.png")); print(id_, q.size)
ANIM = {"ziel": ("a friendly old farmer with white hair and short white beard, red neckerchief, brown vest, suspenders, patched brown trousers, leather boots, leaning on a wooden cane", {
          "idle": "standing still leaning on his cane, breathing gently, blinking once, loops seamlessly", "talk": "talking warmly with small head nods, one hand stays on the cane, loops seamlessly", "special": "laughing heartily, shoulders shaking a little, one hand stays on the cane, then returning to standing, loops seamlessly"}),
        "esposa": ("a kind middle-aged woman with shoulder-length highlighted brown hair, black glasses, golden knitted dress with a big yellow rose brooch, brown heels", {
          "idle": "standing still with hands clasped in front, breathing gently, hair swaying slightly, blinking once, loops seamlessly", "talk": "talking kindly with small head nods and a small hand gesture, loops seamlessly", "special": "smiling and waving one hand hello, then returning to hands clasped, loops seamlessly"})}
if st == "anim":
    from concurrent.futures import ThreadPoolExecutor
    from pixellab_api import post, job, images_of, b64
    def one(q):
        id_, k = q; sub, A = ANIM[id_]
        fr = [f.convert("RGBA") for f in images_of(job(post("/animate-pixminimax", {"first_frame": b64(op(id_ + "-192")), "description": A[k], "frame_count": 8, "no_background": True, "drift_threshold": 0, "direction": "south-west", "subject_description": sub, "initial_pose": "three-quarter view facing left, standing", "seed": 11})))]
        W, H = fr[0].size; o = Image.new("RGBA", (W * len(fr), H)); [o.paste(f, (i * W, 0)) for i, f in enumerate(fr)]; o.save(os.path.join(D, f"{id_}-{k}.png")); return q, len(fr), (W, H)
    L = [(i, k) for i in ANIM for k in ANIM[i][1] if len(sys.argv) < 3 or f"{i}-{k}" in sys.argv[2:]]
    with ThreadPoolExecutor(3) as ex: [print(r, flush=True) for r in ex.map(one, L)]
if st == "folha":
    for id_ in EX:
        rows = []
        for k in ("idle", "talk", "special"):
            im = op(f"{id_}-{k}"); W = im.height; L = [im.crop((i * W, 0, i * W + W, W)) for i in range(im.width // W)][:9]; L = L[1:9] if len(L) > 8 else L; L = (L + [L[-1]] * 8)[:8]; rows.append([f if f.size == (192, 192) else f.resize((192, 192), Image.NEAREST) for f in L])
        o = Image.new("RGBA", (128 * 8, 192 * 3)); [o.paste(f.crop((32, 0, 160, 192)), (i * 128, r * 192)) for r, L in enumerate(rows) for i, f in enumerate(L)]; a = np.array(o); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255; Image.fromarray(a).save(os.path.join(N, id_ + ".png"), optimize=True); print(id_, o.size)
