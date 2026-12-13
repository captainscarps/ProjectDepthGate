#!/usr/bin/env python3
"""Dan, o Tinkerer (p216.315): monta as folhas do jogo a partir de scripts/art-src/dan (gerar_dan*.py, dan_costas.py).
• dan-pack-body/-dirs/-sk.png — o Dan em quadros de 192 (como o Scarps: o jogo desenha com 2/3 da escala), no
  mapa de quadros do pacote dele (dan-pack.json), pé fixo; anão: 88% da altura de referência.
• dan-exo-body/-dirs/-sk.png — o exoesqueleto no mesmo esquema (parado/andando/socando; frente e costas usam
  o perfil), 1,35× a altura do Dan.
• dan-torreta.png (quadros de 128: 0 parada, 1–8 atirando), dan-constructo.png (quadros de 192: 0–8 andando,
  9–17 socando), ícones 24×24 em ui/icon-dan-*.png, retratos heroes-p/dan-*.png e a tela de escolha
  (selecao-hd/dan-idle.png e dan-acao.png → build_selecao_herois.py).
Uso: python3 scripts/build_dan.py"""
import json, os, shutil
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/dan"); OUT = os.path.join(ROOT, "assets/pixel-art/characters")
UI = os.path.join(ROOT, "assets/pixel-art/ui"); HP = os.path.join(ROOT, "assets/pixel-art/heroes-p")
K = 1.5; S = 192
HDO = os.path.join(ROOT, "scripts/art-src/hd")   # p216.319: matrizes em alta; o jogo usa build_herois_128.py
meta = json.load(open(os.path.join(OUT, "dan-pack.json")))
FOOT, MAP = 177, {**meta["map"], "walk": list(range(6, 12)), "run": list(range(12, 18))}        # pé no quadro de 192 (o pacote do jogo é de 128)
E8 = [2, 3, 4, 5, 6, 7, 8, 8]
FN = {"dan": "dan-pack", "danexo": "dan-exo"}


def strip(name):
    im = Image.open(os.path.join(SRC, name + ".png")).convert("RGBA"); f = im.height
    return [im.crop((i * f, 0, i * f + f, f)) for i in range(im.width // f)]


def clean(im):
    a = np.array(im); a[..., 3] = np.where(a[..., 3] >= 110, 255, 0)
    op = a[..., 3] > 0; lab, n = ndimage.label(op, structure=np.ones((3, 3)))
    if n > 1:
        sz = ndimage.sum(op, lab, range(1, n + 1)); a[np.isin(lab, [i + 1 for i, s in enumerate(sz) if s < 30])] = 0
    a[a[..., 3] == 0] = 0
    return Image.fromarray(a, "RGBA")


def bbox(im):
    ys, xs = np.nonzero(np.array(im)[..., 3] > 0); return xs, ys


def scaled(fr, k):
    return clean(fr.resize((max(1, round(fr.width * k)), max(1, round(fr.height * k))), Image.LANCZOS, reducing_gap=None))


def offset(f, cx, foot):
    """deslocamento que põe o meio do tronco (faixa de 25–55% da altura) em cx e o pé em foot"""
    xs, ys = bbox(f); top, bot = ys.min(), ys.max()
    band = np.sort(xs[(ys >= top + (bot - top) * .25) & (ys <= top + (bot - top) * .55)])
    mid = (band[len(band) // 10] + band[-len(band) // 10 - 1]) / 2 if len(band) > 10 else xs.mean()
    return round(cx - mid), foot - bot


def put(f, dx, dy):
    c = Image.new("RGBA", (S, S)); c.alpha_composite(f, (max(0, dx), max(0, dy)), (max(0, -dx), max(0, -dy))); return c


def place(f, cx, foot):
    return put(f, *offset(f, cx, foot))


REF_H, CX = 148.5, 78.8          # altura de referência no quadro de 192 e centro do pé (fixos)


def hero_sheets(tag, anims, H):
    """anims: perfil {idle, walk, run, attack, cast, hurt, death} e dirs {south, north, se, ne} → (walk, run)"""
    def k_of(fr0):
        xs, ys = bbox(clean(fr0)); return H / (ys.max() - ys.min())
    base_k = k_of(anims["idle"][0])
    I, Wk, R, A, C, Hu, D = (anims[n] for n in ("idle", "walk", "run", "attack", "cast", "hurt", "death"))
    o0 = offset(scaled(I[0], base_k), CX, FOOT)
    P = lambda f: put(scaled(f, base_k), *o0)             # p216.317: o mesmo lugar para todos os quadros (antes cada um era recentrado e tremia)
    EV = lambda X: [X[2], X[4], X[6], X[8], X[10], X[12]] if len(X) >= 13 else [X[1], X[2], X[3], X[5], X[6], X[7]]   # ciclo de 12 → um sim um não
    pick = {"idle": [I[1], I[3], I[5], I[7]], "idlevar": [I[2], I[6]], "walk": EV(Wk), "run": EV(R), "windupA": A[1], "windup": A[2], "hitA": A[4], "hit": A[5], "recovery": A[7],
            "guardStart": A[1], "guard": A[1], "hurt": Hu[2], "hurtB": Hu[3], "stunA": Hu[2], "stunB": Hu[3], "dashA": R[3], "dash": R[4],
            "castA": C[2], "cast": C[4], "castC": C[6], "deathA": D[3], "deathB": D[6], "deathC": D[8], "upA": I[0], "upB": I[0]}
    n = max(max(v) if isinstance(v, list) else v for v in MAP.values()) + 1
    body = Image.new("RGBA", (S * n, S))
    for key, idx in MAP.items():
        src = pick[key]; idx = idx if isinstance(idx, list) else [idx]; src = src if isinstance(src, list) else [src] * len(idx)
        for i, fr in zip(idx, src): body.alpha_composite(P(fr), (i * S, 0))
    body.save(os.path.join(HDO, f"{FN[tag]}-body.png"), optimize=True)
    dirs = Image.new("RGBA", (S * 9, S * 8))
    for r, d in enumerate(("south", "north", "se", "ne")):
        for row, kind in ((r, "walk"), (r + 4, "run")):
            fr = anims["dirs"][d][kind][:9]; kk = k_of(fr[0]) if tag == "dan" else base_k
            if len(fr) == 8: fr = [fr[0]] + fr                     # p216.317: 8 quadros da IA = o ciclo inteiro (antes a 9ª coluna ficava vazia e piscava)
            od = offset(scaled(fr[0], kk), S / 2, FOOT)
            for j, f in enumerate(fr): dirs.alpha_composite(put(scaled(f, kk), *od), (j * S, row * S))
    dirs.save(os.path.join(HDO, f"{FN[tag]}-dirs.png"), optimize=True)
    rows = meta["sk"]["rows"]; sk = Image.new("RGBA", (S * 8, S * len(rows)))
    for key, r in rows.items():
        fr = A if key in ("atk", "draw", "spin", "slam") else C
        for j, i in enumerate(E8): sk.alpha_composite(P(fr[min(i, len(fr) - 1)]), (j * S, r * S))
    sk.save(os.path.join(HDO, f"{FN[tag]}-sk.png"), optimize=True)
    print(tag, "escala", round(base_k, 3))


# ── Dan ──
dan = {n: strip(n) for n in ("idle", "walk", "run", "attack", "cast", "hurt", "death")}
dan["dirs"] = {d: {k: strip(f"dirs-{d}-{k}") for k in ("walk", "run")} for d in ("south", "north", "se", "ne")}
DAN_H = REF_H * .88
hero_sheets("dan", dan, DAN_H)
# ── exoesqueleto ──
ep, ea, es = strip("exo-parado"), strip("exo-anda"), strip("exo-soca")
exo = {"idle": ep, "walk": ea, "run": ea, "attack": es, "cast": es, "hurt": ep, "death": ep}
exo["dirs"] = {d: {"walk": ea, "run": ea} for d in ("south", "north", "se", "ne")}
hero_sheets("danexo", exo, min(DAN_H * 1.35, FOOT - 4))
# ── torreta e constructo ──
tf = strip("torreta-fogo"); tor = Image.new("RGBA", (128 * 9, 128))
for i in range(9): tor.alpha_composite(clean(tf[min(i, len(tf) - 1)]), (i * 128, 0))
tor.save(os.path.join(OUT, "dan-torreta.png"), optimize=True)
ca, cs = strip("constructo-anda"), strip("constructo-soca"); con = Image.new("RGBA", (192 * 18, 192))
for i in range(9): con.alpha_composite(clean(ca[min(i, len(ca) - 1)]), (i * 192, 0)); con.alpha_composite(clean(cs[min(i, len(cs) - 1)]), ((9 + i) * 192, 0))
con.save(os.path.join(OUT, "dan-constructo.png"), optimize=True)
# ── ícones ──
for f in os.listdir(os.path.join(SRC, "icones")):
    im = Image.open(os.path.join(SRC, "icones", f)).convert("RGBA"); bb = im.getchannel("A").getbbox(); im = im.crop(bb)
    s = 22 / max(im.size); im = clean(im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS))
    c = Image.new("RGBA", (24, 24)); c.alpha_composite(im, ((24 - im.width) // 2, (24 - im.height) // 2)); c.save(os.path.join(UI, "icon-dan-" + f))
# ── retratos (rosto da arte careca) ──
b = Image.open(os.path.join(SRC, "base-256.png")).convert("RGBA")
face = b.crop((88, 8, 216, 136)); face.save(os.path.join(HP, "dan-p-talk.png"))
hud = clean(face.crop((8, 0, 100, 92)).resize((64, 64), Image.LANCZOS)); bg = Image.new("RGBA", (64, 64), (52, 40, 30, 255)); bg.alpha_composite(hud)
m = Image.new("L", (64, 64), 0); ImageDraw.Draw(m).ellipse((0, 0, 63, 63), fill=255); o = Image.new("RGBA", (64, 64)); o.paste(bg, (0, 0), m)
o.save(os.path.join(HP, "dan-hud.png"))
# ── tela de escolha ──
SH = os.path.join(ROOT, "scripts/art-src/selecao-hd")
def sel_anao(src, dst, K=.8):     # p216.319: anão — 80% da altura dos outros na tela de escolha (pé no mesmo lugar)
    im = Image.open(src).convert("RGBA"); fh = im.height; o = Image.new("RGBA", im.size)
    for i in range(im.width // fh):
        fr = im.crop((i * fh, 0, i * fh + fh, fh)); a = np.array(fr)[..., 3] > 0; foot = np.nonzero(a.any(1))[0].max() if a.any() else fh - 1
        sm = fr.resize((round(fh * K), round(fh * K)), Image.LANCZOS); o.paste(sm, (i * fh + round(fh / 2 * (1 - K)), round(foot * (1 - K))), sm)
    o.save(dst)
sel_anao(os.path.join(SRC, "sel-idle.png"), os.path.join(SH, "dan-idle.png")); sel_anao(os.path.join(SRC, "sel-acao.png"), os.path.join(SH, "dan-acao.png"))
print("ok")
