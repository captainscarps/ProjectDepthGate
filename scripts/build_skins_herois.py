#!/usr/bin/env python3
"""Skins do Capitão Scarps e do Dan (p216.323) — só cores de roupa, sem PixelLab, em tons fechados (nada vivo demais).
Recolore as folhas do jogo (characters/<herói>-pack-{body,dirs,sk}.png, quadros de 128) e a arte da tela de escolha
(heroes-sel/<herói>.png e -acao.png, quadros de 256) por faixa de matiz/saturação/brilho:
• Scarps: casaco e calça de couro (marrom escuro; o rosto e a pele, mais claros, ficam) e a faixa vermelha da cintura.
  A cabeça (1/5 de cima de cada quadro) não muda — cabelo e barba ficam com a cor deles.
• Dan: só a capa vermelha (o couro e o latão ficam).
Saída: characters/<herói>-<skin>-{body,dirs,sk}.png e heroes-sel/<herói>-<skin>(-acao).png.
Uso: python3 scripts/build_skins_herois.py"""
import os
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = os.path.join(ROOT, "assets/pixel-art/characters"); SEL = os.path.join(ROOT, "assets/pixel-art/heroes-sel")


def rgb2hsv(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]; mx = a.max(-1); mn = a.min(-1); d = mx - mn; m = d > 1e-6; dd = np.where(m, d, 1)
    rc, gc, bc = (mx - r) / dd, (mx - g) / dd, (mx - b) / dd
    h = np.where(r == mx, bc - gc, np.where(g == mx, 2 + rc - bc, 4 + gc - rc)); h = np.where(m, (h / 6) % 1, 0)
    return h, np.where(mx > 0, d / np.where(mx > 0, mx, 1), 0), mx


def hsv2rgb(h, s, v):
    i = np.floor(h * 6).astype(int) % 6; f = h * 6 - np.floor(h * 6); p, q, t = v * (1 - s), v * (1 - s * f), v * (1 - s * (1 - f))
    return np.stack([np.choose(i, [v, q, p, p, t, v]), np.choose(i, [t, v, v, q, p, p]), np.choose(i, [p, p, t, v, v, q])], -1)


def tile(im, rules, head):
    a = np.array(im).astype(np.float32) / 255; h, s, v = rgb2hsv(a[..., :3]); al = a[..., 3] > 0
    if head and al.any():   # cabeça (cabelo, barba) fica como está
        ys = np.nonzero(al.any(1))[0]; lim = ys.min() + (ys.max() - ys.min()) * head; al = al & (np.arange(a.shape[0])[:, None] > lim)
    out = a.copy(); free = al.copy()
    for hue, w, smin, vmax, (th, ks, kv) in rules:
        d = np.abs(h * 360 - hue); d = np.minimum(d, 360 - d)
        m = free & (d <= w) & (s >= smin) & (v <= vmax)
        out[..., :3] = np.where(m[..., None], hsv2rgb(np.full_like(h, th / 360), np.clip(s * ks, 0, 1), np.clip(v * kv, 0, 1)), out[..., :3]); free &= ~m
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8), "RGBA")


def sheet(src, dst, F, rules, head):
    im = Image.open(src).convert("RGBA"); o = Image.new("RGBA", im.size)
    for y in range(0, im.height, F):
        for x in range(0, im.width, F): o.paste(tile(im.crop((x, y, x + F, y + F)), rules, head), (x, y))
    o.save(dst)


COAT, SASH, CAPE = (22, 14, .25, .47), (355, 16, .4, 1), (352, 12, .38, 1)
SKINS = {
    "scarps": {"head": .2, "skins": {
        "marinho": [SASH + ((40, .5, .92),), COAT + ((218, .45, .92),)],      # Casaca da Marinha: azul-marinho, faixa dourada gasta
        "negro": [SASH + ((350, .65, .7),), COAT + ((28, .18, .6),)],        # Bandeira Negra: casaco carvão, faixa vinho
        "musgo": [SASH + ((45, .3, 1),), COAT + ((105, .38, .85),)]}},       # Corsário do Mangue: verde-musgo, faixa creme
    "dan": {"head": 0, "skins": {
        "aco": [CAPE + ((212, .3, .8),)],                                   # Aço Frio: capa cinza-azulada
        "musgo": [CAPE + ((88, .35, .8),)],                                  # Oficina do Pântano: capa verde-musgo
        "carvao": [CAPE + ((20, .12, .55),)]}},                              # Fuligem: capa cinza-carvão
}
for c, cfg in SKINS.items():
    for sk, rules in cfg["skins"].items():
        for part in ("body", "dirs", "sk"):
            sheet(os.path.join(CH, f"{c}-pack-{part}.png"), os.path.join(CH, f"{c}-{sk}-{part}.png"), 128, rules, cfg["head"])
        for suf in ("", "-acao"):
            sheet(os.path.join(SEL, f"{c}{suf}.png"), os.path.join(SEL, f"{c}-{sk}{suf}.png"), 256, rules, cfg["head"])
        print(c, sk)
# tela de escolha: as variantes entram no manifest com as medidas da arte original (rodar de novo depois de
# build_selecao_herois.py, que refaz o manifest)
import json
mp = os.path.join(SEL, "manifest.json"); man = json.load(open(mp, encoding="utf-8"))
for c, cfg in SKINS.items():
    for sk in cfg["skins"]: man[f"{c}-{sk}"] = dict(man[c])
json.dump(man, open(mp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
