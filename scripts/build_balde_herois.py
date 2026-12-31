#!/usr/bin/env python3
"""Monta as folhas dos heróis pegando água com balde (fontes: scripts/art-src/balde), no mesmo padrão de build_lenha_herois.py.
Saída: assets/pixel-art/characters/<classe>-agua.png — 8 quadros de 208×208: 0 balde vazio, 1 abaixa, 2–3 balde no chão,
4 ENCHE (primeiro quadro com água), 5 cheio, 6 levanta, 7 de pé com o balde cheio. balde-herois.json: quadro em que enche e [x,y] do balde."""
import json, os
import numpy as np
from PIL import Image
from build_lenha_herois import frame, legs, body, VARS, ROOT, CH, G, FS, M
SRC = os.path.join(ROOT, "scripts/art-src/balde")
W4, W5, W3 = [0, 1, 2, 3, 4, 5, 7, 8], [0, 1, 2, 3, 5, 6, 7, 8], [0, 1, 2, 2, 3, 4, 7, 8]     # água começa no quadro 4, 5 ou 3 da tira
SEQ = {"warrior": W4, "berserker": W5, "archer": W4, "mage": W3, "rogue": W5, "necromancer": W5, "hunter": W3, "shaman": W5, "druid": W5}
SEQ.update({c: W4 if c in ("warrior-saqueador", "warrior-nh", "rogue-nh", "necromancer-nh", "druid-corvo", "druid-selvagem") else W5 for c in VARS}); SEQ["mage-nh"] = [0, 1, 2, 3, 6, 6, 7, 8]
if __name__ == "__main__":
    out = {}
    for c, seq in SEQ.items():
        pm, pf = legs(np.array(Image.open(body(c)).convert("RGBA").crop((0, 0, 128, 128))))
        st = Image.open(os.path.join(SRC, f"{c}-agua.png")).convert("RGBA"); s = G if c == "shaman" else 170
        fr = [frame(st.crop((i * G, 0, i * G + G, G)), s) for i in seq]; fm, ff = legs(fr[0]); dx, dy = round(pm + M - fm), round(pf + M - ff)
        sheet = Image.new("RGBA", (FS * 8, FS)); blue = []
        for i, a in enumerate(fr):
            im = Image.new("RGBA", (FS, FS)); q = Image.fromarray(a, "RGBA"); im.paste(q, (dx, dy), q); sheet.paste(im, (i * FS, 0))
            assert np.count_nonzero(np.array(im)[..., 3]) == np.count_nonzero(a[..., 3]), f"{c} quadro {i} cortado"
            r, g, b = (a[..., k].astype(int) for k in range(3)); w = (b > 150) & (b - r > 70) & (g > 90) & (a[..., 3] > 0); blue.append(int(w.sum()))
            if i == 4:
                ys, xs = np.nonzero(w); hit = [int(xs.mean()) + dx, int(ys.mean()) + dy] if len(xs) else None
        sheet.save(os.path.join(CH, f"{c}-agua.png"), optimize=True); out[c] = hit; print(c, "balde", hit, "água por quadro", blue)
    json.dump({"fs": FS, "fill": 4, "bucket": out}, open(os.path.join(CH, "balde-herois.json"), "w"), separators=(",", ":"))
