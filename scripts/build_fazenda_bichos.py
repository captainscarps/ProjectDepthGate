#!/usr/bin/env python3
"""Bichos da Fazenda do Ziel (p216.398).
1) fazenda/aves.png (48x48), vacas.png (112x96), porcos.png (96x72): animais do pacote do Winlu (FARM_PACK), 3 quadros x 4 direções
   (colunas 0-2 baixo, 3-5 esquerda, 6-8 direita, 9-11 cima) + coluna 12-14 ciscando/fuçando de lado; cores novas por troca de paleta.
2) pets/pet-*.png: raças e cores novas dos pets, trocando a paleta das folhas que o jogo já tinha, e galinhas/porco no formato de pet.
Uso: FARM_PACK=... python3 scripts/build_fazenda_bichos.py"""
import os
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PA = os.path.join(ROOT, "assets/pixel-art"); OUT = os.path.join(PA, "fazenda"); PT = os.path.join(PA, "pets"); PK = os.environ["FARM_PACK"]
ch = lambda n: Image.open(os.path.join(PK, "characters", n)).convert("RGBA")
def troca(im, mapa):
    a = np.array(im); o = a.copy()
    for k, v in mapa.items(): o[(a[..., :3] == k).all(-1) & (a[..., 3] > 10), :3] = v
    return Image.fromarray(o)
def tom(im, f):                                                          # recoloração por luminância (folhas com muitas cores)
    a = np.array(im).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]; l = r * .3 + g * .59 + b * .11; red = (r > g * 1.8) & (r > 90); yel = (r > 170) & (g > 110) & (b < 90); m = (a[..., 3] > 200) & ~red & ~yel
    c = f(l / 255.)
    for i in range(3): a[..., i] = np.where(m, np.clip(c[i], 0, 255), a[..., i])
    return Image.fromarray(a.astype("uint8"))
grad = lambda *st: (lambda t: [np.interp(t, [s[0] for s in st], [s[1][i] for s in st]) for i in range(3)])
def bica(im, ang, dy):                                                  # ciscar: inclina o corpo para a frente em volta dos pés
    w, h = im.size; b = im.getbbox(); return im.rotate(-ang, Image.NEAREST, center=((b[0] + b[2]) / 2 + 2, b[3] - 6), translate=(0, dy))
def folha(src, x0, y0, cw, chh, box):                                      # 12 colunas (4 direções) + 3 de ciscar
    fr = [[src.crop((x0 + i * cw + box[0], y0 + r * chh + box[1], x0 + i * cw + box[2], y0 + r * chh + box[3])) for i in range(3)] for r in range(4)]
    L = fr[0] + fr[1] + fr[2] + fr[3]; m = fr[2][1]; a = 26 if cw == 48 else 9; L += [bica(m, a * .5, 0), bica(m, a, 1), bica(m, a * .8, 1)]; return L
def linha(L): w, h = L[0].size; o = Image.new("RGBA", (w * len(L), h)); [o.paste(q, (i * w, 0)) for i, q in enumerate(L)]; return o
def grava(rows, nome): w = rows[0].width; h = rows[0].height; o = Image.new("RGBA", (w, h * len(rows))); [o.paste(q, (0, i * h)) for i, q in enumerate(rows)]; o.save(nome, optimize=True)
FA = ch("Farm_animals.png"); B = (0, 0, 48, 48)
gb, gm, gl, pi = [folha(FA, x, y, 48, 48, B) for x, y in ((288, 0), (432, 0), (288, 192), (432, 192))]
preta = [tom(q, grad((0, (10, 9, 14)), (.45, (34, 32, 44)), (.8, (58, 56, 74)), (1, (96, 96, 122)))) for q in gb]
ruiva = [tom(q, grad((0, (20, 8, 8)), (.4, (96, 34, 20)), (.75, (182, 78, 38)), (1, (230, 146, 84)))) for q in gb]
grava([linha(q) for q in (gb, gm, preta, ruiva, gl, pi)], os.path.join(OUT, "aves.png"))
CB = (16, 48, 128, 144); v1, v2 = [folha(ch(n), 0, 0, 144, 144, CB) for n in ("!$farm_cow.png", "!$farm_cow2.png")]
v3 = [tom(q, grad((0, (22, 10, 8)), (.25, (120, 62, 36)), (.55, (168, 98, 58)), (.85, (236, 214, 190)), (1, (250, 240, 226)))) for q in v1]
grava([linha(q) for q in (v1, v2, v3)], os.path.join(OUT, "vacas.png"))
PB = (24, 72, 120, 144); p1 = folha(ch("!$farm_pig.png"), 0, 0, 144, 144, PB)
def suino(q, f): a = np.array(q).astype(float); l = (a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11) / 255; m = a[..., 3] > 200; c = f(l); [a.__setitem__((..., i), np.where(m, c[i], a[..., i])) for i in range(3)]; return Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
p2 = [suino(q, grad((0, (12, 9, 10)), (.35, (44, 36, 40)), (.7, (84, 72, 78)), (1, (150, 134, 138)))) for q in p1]
p3 = [suino(q, grad((0, (24, 12, 8)), (.35, (110, 62, 36)), (.7, (176, 116, 70)), (1, (222, 176, 126)))) for q in p1]
grava([linha(q) for q in (p1, p2, p3)], os.path.join(OUT, "porcos.png"))
# ── pets: galinhas, galo e porquinhos (só de lado; parado 0-5, andando 6-9, ação 10-13, ciscando 14-19) ──
def pet(L, nome): m, a, b = L[7], L[6], L[8]; k1, k2, k3 = L[12:15]; linha([m, m, m, m, k1, m, a, m, b, m, k1, k2, k1, m, k1, k2, k3, k2, k3, k1]).save(os.path.join(PT, nome + ".png"), optimize=True)
def semsombra(L): o = []; [o.append(Image.fromarray(np.where(np.array(q)[..., 3:4] > 200, np.array(q), 0).astype("uint8"))) for q in L]; return o
for L, n in ((gb, "gal-branca"), (preta, "gal-preta"), (gl, "galo"), (p1, "porco"), (p2, "porco-preto")): pet(semsombra(L), "pet-" + n)
# ── raças novas nas folhas que já existem ──
op = lambda n: Image.open(os.path.join(PA, n)).convert("RGBA"); sv = lambda im, n: im.quantize(64, method=2, dither=0).save(os.path.join(PT, f"pet-{n}.png"), optimize=True)
lk = [(45, 27, 30), (136, 110, 106), (89, 77, 77), (14, 12, 12)]; ck = [(140, 91, 62), (178, 148, 118), (76, 61, 46), (79, 52, 47)]; gk = [(150, 154, 164), (62, 64, 74), (112, 116, 128), (214, 216, 224)]; ak = [(255, 224, 183), (45, 27, 30), (189, 164, 153), (136, 110, 106)]
rk = [(241, 235, 219), (221, 206, 191), (189, 164, 153)]; bk = [(64, 82, 115), (12, 15, 42), (48, 56, 67), (188, 173, 159)]
for base, ks, n, cs in [
  ("pets/pet-lobo.png", lk, "lobo-branco", [(222, 227, 234), (248, 249, 252), (166, 177, 194), (118, 128, 148)]), ("pets/pet-lobo.png", lk, "lobo-cinza", [(104, 111, 124), (186, 190, 196), (74, 80, 93), (50, 54, 64)]), ("pets/pet-lobo.png", lk, "lobo-rubro", [(146, 62, 40), (224, 172, 122), (98, 42, 33), (60, 28, 26)]),
  ("pets/pet-cao.png", ck, "cao-dourado", [(214, 160, 86), (245, 216, 164), (150, 104, 58), (122, 84, 50)]), ("pets/pet-cao.png", ck, "cao-preto", [(50, 46, 51), (188, 122, 68), (35, 32, 37), (24, 22, 26)]), ("pets/pet-cao.png", ck, "cao-branco", [(230, 226, 216), (250, 248, 243), (174, 166, 157), (138, 130, 125)]),
  ("npc/gato-g.png", gk, "gato-laranja", [(224, 142, 68), (138, 70, 36), (190, 108, 50), (251, 228, 194)]), ("npc/gato-g.png", gk, "gato-preto", [(47, 45, 56), (25, 23, 31), (35, 33, 43), (78, 74, 88)]), ("npc/gato-g.png", gk, "gato-branco", [(238, 236, 232), (172, 166, 168), (208, 204, 203), (255, 255, 255)]), ("npc/gato-a.png", ak, "gato-siames", [(238, 220, 196), (70, 46, 42), (190, 160, 138), (112, 80, 68)]),
  ("pets/pet-rato.png", rk, "rato-marrom", [(152, 106, 72), (128, 88, 60), (100, 68, 48)]), ("pets/pet-rato.png", rk, "rato-cinza", [(96, 97, 108), (79, 80, 91), (60, 61, 72)]), ("pets/pet-rato.png", rk, "rato-dourado", [(233, 180, 102), (213, 156, 80), (178, 120, 62)]),
  ("pets/pet-corvo.png", bk, "ave-rubi", [(216, 60, 52), (72, 16, 26), (52, 104, 178), (238, 222, 192)]), ("pets/pet-corvo.png", bk, "ave-neve", [(243, 245, 250), (108, 116, 138), (204, 211, 224), (233, 172, 92)]), ("pets/pet-corvo.png", bk, "ave-sol", [(250, 213, 84), (122, 82, 28), (231, 170, 52), (240, 132, 62)]), ("pets/pet-corvo.png", bk, "ave-mata", [(80, 180, 88), (20, 62, 44), (226, 92, 62), (240, 202, 96)])]:
    sv(troca(op(base), dict(zip(ks, cs))), n)
if __name__ == "__main__":
    g = Image.new("RGBA", (1700, 1500), (111, 140, 89, 255)); y = 0
    for f in ("fazenda/aves.png", "fazenda/vacas.png", "fazenda/porcos.png"): m = op(f); g.alpha_composite(m, (0, y)); y += m.height + 4
    x = 0
    for n in sorted(os.listdir(PT)):
        if not n.startswith("pet-") or n in ("pet-hay.png", "pet-bowl.png", "pet-kennel.png", "pet-pen-back.png", "pet-pen-front.png", "pet-trough.png", "pet-fantasma.png"): continue
        m = op("pets/" + n); m = m.crop((0, 0, min(m.width, 330), min(m.height, 140)))
        if x + m.width > 1700: x = 0; y += 144
        g.alpha_composite(m, (x, y)); x += 336
    g.crop((0, 0, 1700, min(1500, y + 144))).save("/tmp/farm/bichos.png")
