#!/usr/bin/env python3
"""Capitão Scarps e Dan nas folhas do jogo (p216.319).
As matrizes em alta (quadros de 192) ficam em scripts/art-src/hd/; o jogo recebe quadros de 128, reduzidos aqui com
filtro de qualidade (o jogo desenha a ~1:1 na tela; reduzir 192→128 na placa de vídeo, ponto a ponto, comia metade dos
pixels e deixava os dois borrados/serrilhados). Também:
• centraliza cada herói no quadro (antes o Dan ficava 13 px para a esquerda: pulava ao virar e ao trocar perfil/frente);
• Dan: andar e correr novos em todas as direções (gerar_dan_andar.py, 8 quadros cada: sk3-<dir>-<walk|run>.png). Os
  de perfil entram no fim da folha (quadros 39–46 andar, 47–54 correr; o exoesqueleto ganha os mesmos índices);
• grava <herói>-pack.json (mapa, pé, escala) para os quadros de 128.
Uso: python3 scripts/build_herois_128.py"""
import json, os
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HD = os.path.join(ROOT, "scripts/art-src/hd"); OUT = os.path.join(ROOT, "assets/pixel-art/characters"); DAN = os.path.join(ROOT, "scripts/art-src/dan")
F, S, FOOT, CX = 192, 128, 177, 96


def frames(im, n=None):
    return [im.crop((i * F, 0, i * F + F, F)) for i in range(n or im.width // F)]


def grid(im):
    return [[im.crop((c * F, r * F, c * F + F, r * F + F)) for c in range(im.width // F)] for r in range(im.height // F)]


def bbox(im):
    a = np.array(im)[..., 3] > 0; ys, xs = np.nonzero(a)
    return (xs.min(), ys.min(), xs.max(), ys.max()) if len(xs) else None


def shift(im, dx, dy=0):
    o = Image.new("RGBA", im.size); o.paste(im, (int(dx), int(dy)), im); return o


def fit(seq, ref_h, foot=FOOT, cx=CX):
    """uma transformação para a sequência inteira (escala e posição do 1º quadro): sem tremer entre quadros"""
    b = bbox(seq[0]); k = ref_h / (b[3] - b[1]); out = []
    for fr in seq:
        im = fr.resize((round(F * k), round(F * k)), Image.LANCZOS) if abs(k - 1) > 1e-3 else fr
        x0, y1 = (b[0] + b[2]) / 2 * k, b[3] * k
        c = clean(im); o = Image.new("RGBA", (F, F)); o.paste(c, (round(cx - x0), round(foot - y1)), c); out.append(o)
    return out


def clean(im):
    a = np.array(im.convert("RGBA")); a[..., 3] = np.where(a[..., 3] >= 110, 255, 0); a[a[..., 3] == 0] = 0
    return Image.fromarray(a, "RGBA")


def down(im):
    """192 → 128 com alfa pré-multiplicado (sem borda escura) e alfa firme no fim"""
    a = np.array(im.convert("RGBA")).astype(np.float32); al = a[..., 3:4] / 255
    pm = np.concatenate([a[..., :3] * al, a[..., 3:4]], -1)
    r = np.stack([np.array(Image.fromarray(np.clip(pm[..., c], 0, 255).astype(np.uint8), "L").resize((S, S), Image.LANCZOS)).astype(np.float32) for c in range(4)], -1)
    A = r[..., 3:4]; rgb = np.where(A > 0, r[..., :3] / np.maximum(A, 1) * 255, 0)
    o = np.concatenate([np.clip(rgb, 0, 255), np.where(A >= 120, 255, 0)], -1).astype(np.uint8); o[o[..., 3] == 0] = 0
    return Image.fromarray(o, "RGBA")


def sheet(rows):
    w = max(len(r) for r in rows); o = Image.new("RGBA", (w * S, len(rows) * S))
    for y, r in enumerate(rows):
        for x, fr in enumerate(r): o.alpha_composite(down(fr), (x * S, y * S))
    return o


def recenter(frs, ref):
    b = bbox(ref); dx = round(CX - (b[0] + b[2]) / 2); return [shift(f, dx) for f in frs], dx


def build(tag, body, dirs, sk, extra_body=None):
    """body: 39 quadros (192) · dirs: linhas de quadros · sk: linhas · extra_body: quadros a mais no fim do perfil"""
    body, dx = recenter(body, body[0])
    if extra_body: body += extra_body
    dirs = [recenter(r, r[0])[0] for r in dirs]
    sk = [[shift(f, dx) for f in r] for r in sk]
    sheet([body]).save(os.path.join(OUT, f"{tag}-body.png"))
    sheet(dirs).save(os.path.join(OUT, f"{tag}-dirs.png"))
    sheet(sk).save(os.path.join(OUT, f"{tag}-sk.png"))
    return len(body)


LAYOUT = json.load(open(os.path.join(OUT, "scarps-pack.json")))
def layout(tag, walk=None, run=None):
    L = dict(LAYOUT); K = S / F
    L.update(frameW=S, frameH=S, scale=.488, footY=round(FOOT * K), hires=.697, baseScale=.7, pcrop=[round(v * K) for v in L["pcrop"]] if L["frameW"] == F else L["pcrop"])
    for q in ("anchors", "torso", "head"):
        if L["frameW"] == F: L[q] = [[round(x * K, 1), round(y * K, 1)] for x, y in L[q]]
    L["map"] = dict(L["map"]); walk and (L["map"].__setitem__("walk", walk)); run and (L["map"].__setitem__("run", run))
    L["sk"] = {**L["sk"], "f": f"{tag}-pack-sk.png"}; L["dirs"] = {"c": 9, "f": f"{tag}-pack-dirs.png"}
    json.dump(L, open(os.path.join(OUT, f"{tag}-pack.json"), "w"), separators=(",", ":"))


# ── Capitão Scarps (folhas de 192 como estão) ──
sb = Image.open(os.path.join(HD, "scarps-pack-body.png")).convert("RGBA")
build("scarps-pack", frames(sb), grid(Image.open(os.path.join(HD, "scarps-pack-dirs.png")).convert("RGBA")), grid(Image.open(os.path.join(HD, "scarps-pack-sk.png")).convert("RGBA")))
layout("scarps", walk=list(range(39, 47)), run=list(range(47, 55)))

# ── Dan: andar/correr novos ──
db = frames(Image.open(os.path.join(HD, "dan-pack-body.png")).convert("RGBA"))
H = bbox(db[0])[3] - bbox(db[0])[1]
strip = lambda n: frames(Image.open(os.path.join(DAN, f"sk3-{n}.png")).convert("RGBA"))
side = fit(strip("side-walk"), H) + fit(strip("side-run"), H)
d0 = grid(Image.open(os.path.join(HD, "dan-pack-dirs.png")).convert("RGBA"))
dirs = []
for kind in ("walk", "run"):
    for d in ("south", "north", "se", "ne"):
        r = d0[("south", "north", "se", "ne").index(d)]; idle = fit([r[0]], H)[0]
        dirs.append([idle] + fit(strip(f"{d}-{kind}"), H))
n = build("dan-pack", db, dirs, grid(Image.open(os.path.join(HD, "dan-pack-sk.png")).convert("RGBA")), extra_body=side)
# exoesqueleto: os mesmos índices no fim (andar de 6 quadros esticado para 8)
eb = frames(Image.open(os.path.join(HD, "dan-exo-body.png")).convert("RGBA"))
W6, R6 = eb[6:12], eb[12:18]; st = lambda q: [q[round(i * 6 / 8) % 6] for i in range(8)]
eb_c, dx = recenter(eb, eb[0])
build("dan-exo", eb, grid(Image.open(os.path.join(HD, "dan-exo-dirs.png")).convert("RGBA")), grid(Image.open(os.path.join(HD, "dan-exo-sk.png")).convert("RGBA")),
      extra_body=[shift(f, dx) for f in st(W6) + st(R6)])
layout("dan", walk=list(range(39, 47)), run=list(range(47, 55)))
print("ok", n)
