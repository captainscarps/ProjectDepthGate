#!/usr/bin/env python3
"""Araí (Xamã) refeita no PixelLab (p216.251) — monta a folha shaman-pack-t*-body.png (39 quadros 128×128) a partir
das animações de scripts/gerar_arai.py (scripts/art-src/arai2/a-side-<anim>.png, quadros 128×128; quadro 0 = pose
de entrada, 1…8 gerados). Corrida de verdade (passadas largas), golpe de lança, magia do espírito, dano e morte.

Mapa de shaman-pack.json:
  idle 0-3 (+4,5 extras) · walk 6-11 · run 12-17 · windupA 18 · windup 19 · hitA 20 · hit 21 · recovery 22
  guardStart 23 · guard 24 · hurt 25 · hurtB 26 · stunA 27 · stunB 28 · dashA 29 · dash 30
  castA 31 · cast 32 · castC 33 · deathA 34 · deathB 35 · deathC 36 · upA 37 · upB 38
Os quadros são reduzidos de 192 para 128 (altura ~99 px, igual à Araí antiga), o pé fica em footY e o corpo
no mesmo x da folha antiga. Recalcula torso/head do json; as 5 camadas (t0…t4) recebem a mesma arte.
"""
import json, os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/arai2")
OUT = os.path.join(ROOT, "assets/pixel-art/characters")
F, S = 128, 128

def frames(name):
    im = Image.open(os.path.join(SRC, f"a-side-{name}.png")).convert("RGBA")
    return [im.crop((i * F, 0, i * F + F, F)) for i in range(im.width // F)]

A = {n: frames(n) for n in ("idle", "walk", "run", "attack", "hurt", "death", "spirit")}
I, W, R, K, H, D, P = (A[n] for n in ("idle", "walk", "run", "attack", "hurt", "death", "spirit"))
cyc = lambda X: [X[1], X[2], X[4], X[5], X[7], X[8]]   # ciclo de 8 → 6 quadros (o jogo usa 6)
seq = [
    I[0], I[2], I[4], I[6], I[3], I[7],          # 0-5 parada (respiração)
    *cyc(W),                                     # 6-11 caminhada
    *cyc(R),                                     # 12-17 corrida (passadas largas)
    K[2], K[3], K[4], K[5], K[7],                # 18 windupA 19 windup 20 hitA 21 hit 22 recovery (estocada)
    K[1], K[2],                                  # 23 guardStart 24 guard
    H[2], H[3], H[2], H[4],                      # 25 hurt 26 hurtB 27 stunA 28 stunB
    R[3], R[4],                                  # 29 dashA 30 dash
    P[2], P[2], P[1],                            # 31 castA 32 cast 33 castC (ergue a lança; os quadros com o corpo todo verde ficam de fora)
    D[4], D[6], D[8],                            # 34-36 morte (ajoelha, cai, deitada)
    I[0], I[0],                                  # 37 upA 38 upB
]
assert len(seq) == 39

def shrink(fr):
    # premultiplica para não sujar a borda, reduz e corta o alfa em degrau (pixel limpo)
    r = fr.resize((S, S), Image.LANCZOS, reducing_gap=None)
    px = r.load()
    for y in range(S):
        for x in range(S):
            c = px[x, y]
            px[x, y] = (c[0], c[1], c[2], 255) if c[3] >= 110 else (0, 0, 0, 0)
    return r

small = [shrink(f) for f in seq]

def is_blade(c):  # lança (cabo marrom-escuro fino e ponta azul) fica fora das contas de corpo só pela ponta azul
    return c[3] and c[2] > c[0] + 25 and c[2] > c[1]

def body_px(im):
    px = im.load()
    return [(x, y) for y in range(S) for x in range(S) if px[x, y][3] and not is_blade(px[x, y])]

# alinhamento: pé em footY; x do corpo parado igual ao da folha antiga
meta = json.load(open(os.path.join(OUT, "shaman-pack.json")))
FOOT = meta["footY"]
ox = 64.8                                        # x médio do corpo parado (igual à Araí antiga)
b0 = body_px(small[0])
nx = sum(p[0] for p in b0) / len(b0)
foot0 = max(p[1] for p in b0)
dx, dy = round(ox - nx), FOOT - foot0

sheet = Image.new("RGBA", (S * 39, S), (0, 0, 0, 0))
torso, head = [], []
for i, fr in enumerate(small):
    c = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    c.alpha_composite(fr, (dx, dy)) if dx >= 0 and dy >= 0 else c.paste(fr, (dx, dy), fr)
    sheet.alpha_composite(c, (i * S, 0))
    bp = body_px(c)
    top = min(p[1] for p in bp); bot = max(p[1] for p in bp)
    hh = [p for p in bp if p[1] <= top + 10]
    tt = [p for p in bp if top + 18 <= p[1] <= top + 34] or bp
    head.append([round(sum(p[0] for p in hh) / len(hh), 1), float(top + 7)])
    torso.append([round(sum(p[0] for p in tt) / len(tt), 1), round(sum(p[1] for p in tt) / len(tt), 1)])

for t in ("", "-t0", "-t1", "-t2", "-t3", "-t4"):
    sheet.save(os.path.join(OUT, f"shaman-pack{t}-body.png"), optimize=True)
meta["torso"], meta["head"] = torso, head
# mais detalhe: a figura ocupa ~99 px do quadro (a antiga, 68). A escala cai na mesma proporção para ela ficar
# do mesmo tamanho no jogo; "hires" corrige as telas de escala fixa e "pcrop" recorta o rosto do retrato do HUD.
h0 = FOOT - head[0][1] + 7                       # altura da figura parada (topo da cabeça ao pé)
k = round(68 / h0, 3)
meta["scale"], meta["hires"], meta["baseScale"] = round(.69 * k, 3), k, .69
hx, hy = head[0]
meta["pcrop"] = [round(hx - 9), round(hy - 4), 28, 28]
json.dump(meta, open(os.path.join(OUT, "shaman-pack.json"), "w"), separators=(",", ":"))
print("ok dx,dy", dx, dy)
