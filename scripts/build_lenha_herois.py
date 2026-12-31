#!/usr/bin/env python3
"""Monta as folhas dos heróis cortando lenha (fontes: scripts/art-src/lenha, gerar_lenha_herois.py), no padrão da pesca.
Saída: assets/pixel-art/characters/<classe>-chop.png — 8 quadros de 208×208 numa linha (o quadro de 128 do herói + 40 px de folga):
0 pronto, 1 levanta, 2 machado atrás, 3 no alto, 4 IMPACTO, 5–6 lâmina na lenha, 7 volta. Pé e meio das pernas no mesmo lugar do
sprite parado, então troca de folha sem pular. lenha-herois.json: quadro do impacto e ponto [x,y] da lâmina nele, por classe."""
import json, os
import numpy as np
from PIL import Image
from scipy import ndimage
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/lenha"); CH = os.path.join(ROOT, "assets/pixel-art/characters"); G, FS, M = 256, 208, 40
A4, A5 = [0, 1, 2, 3, 4, 5, 7, 8], [0, 1, 2, 4, 5, 6, 7, 8]        # impacto no quadro 4 ou no 5 da tira
SEQ = {"warrior": A4, "berserker": A4, "rogue": A4, "necromancer": A4, "hunter": A4, "shaman": A4, "archer": A5, "mage": A5,
       "druid": [0, 1, 2, 4, 6, 6, 7, 8]}                       # o 5 do Druida veio com um tronco colado no machado
VARS = ["warrior-saqueador", "warrior-dh", "warrior-templario", "warrior-nh", "berserker-oni", "berserker-ronin", "berserker-nh", "archer-rubro", "archer-kyudo", "archer-nh", "mage-vendaval", "mage-nh",
        "rogue-esmeralda", "rogue-nh", "necromancer-ossos", "necromancer-nh", "hunter-lobo", "hunter-nh", "druid-corvo", "druid-selvagem", "druid-nh", "shaman-penas"]   # armaduras únicas e cabeça descoberta
body = lambda c: os.path.join(CH, f"{c}-body.png" if c in VARS else f"{c}-pack-t0-body.png")
SEQ.update({c: A4 for c in VARS}); SEQ.update({c: A5 for c in ("warrior-saqueador", "warrior-templario", "berserker-oni", "archer-nh", "rogue-esmeralda", "hunter-lobo")})
SEQ.update({c: [0, 1, 2, 2, 4, 5, 7, 8] for c in ("archer-kyudo", "rogue-nh", "necromancer-ossos")})       # o quadro 3 veio com o rastro da lâmina desenhado
SEQ.update({"hunter-lobo": [0, 1, 2, 4, 6, 6, 7, 8], "mage-nh": [0, 1, 2, 3, 5, 6, 7, 8], "necromancer-nh": [0, 1, 2, 4, 6, 7, 7, 8]})
def frame(im, s):
    a = np.array(im if s == G else im.resize((s, s), Image.LANCZOS)); a[..., 3] = np.where(a[..., 3] >= 90, 255, 0); a[a[..., 3] == 0] = 0
    lab, n = ndimage.label(a[..., 3] > 0, structure=np.ones((3, 3)))       # só o herói com o machado: tira lascas e riscos soltos
    if n > 1:
        sz = ndimage.sum(a[..., 3] > 0, lab, range(1, n + 1)); a[lab != int(np.argmax(sz)) + 1] = 0
    return a
def legs(a):
    ys, xs = np.nonzero(a[..., 3]); t, b = ys.min(), ys.max(); f = (ys >= b - 6)
    return (xs[f].min() + xs[f].max()) / 2, b
if __name__ == "__main__":
    out = {}
    for c, seq in SEQ.items():
        pack = np.array(Image.open(body(c)).convert("RGBA").crop((0, 0, 128, 128))); pm, pf = legs(pack)
        st = Image.open(os.path.join(SRC, f"{c}-chop.png")).convert("RGBA"); s = G if c == "shaman" else 170
        fr = [frame(st.crop((i * G, 0, i * G + G, G)), s) for i in seq]; fm, ff = legs(fr[0]); dx, dy = round(pm + M - fm), round(pf + M - ff)
        sheet = Image.new("RGBA", (FS * 8, FS))
        for i, a in enumerate(fr):
            im = Image.new("RGBA", (FS, FS)); q = Image.fromarray(a, "RGBA"); im.paste(q, (dx, dy), q)
            assert np.count_nonzero(np.array(im)[..., 3]) == np.count_nonzero(a[..., 3]), f"{c} quadro {i} cortado"
            sheet.paste(im, (i * FS, 0))
            if i == 4: ys, xs = np.nonzero(np.array(im)[..., 3]); k = xs >= xs.max() - 5; hit = [int(xs.max()), int(ys[k].mean())]
        sheet.save(os.path.join(CH, f"{c}-chop.png"), optimize=True); out[c] = hit
        h = np.nonzero(fr[0][..., 3])[0]; print(c, "desl", dx, dy, "lâmina", hit, "pé", round(pf + M), "altura", h.max() - h.min())
    json.dump({"fs": FS, "hit": 4, "blade": out}, open(os.path.join(CH, "lenha-herois.json"), "w"), separators=(",", ":"))
