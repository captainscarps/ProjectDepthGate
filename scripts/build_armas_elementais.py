"""Armas elementais: encaixa os ícones no atlas items-hd, monta as faixas animadas (assets/pixel-art/armas-ele) e grava os números dos quadros
em scripts/source/elementais.js (troca o bloco /*ELE_ANIM*/). Os sons vêm prontos de gerar_armas_sons.py + tratar_armas_sons.py."""
import glob, json, os, re, sys
from PIL import Image
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, "scripts/art-src/elementais"); O = os.path.join(R, "assets/pixel-art/armas-ele"); os.makedirs(O, exist_ok=True)
sys.path.insert(0, os.path.join(R, "scripts"))
from armas_elementais import ARMAS
AT = os.path.join(R, "assets/pixel-art/items-hd"); J = json.load(open(os.path.join(AT, "items.json"))); F = J["frames"]; atlas = Image.open(os.path.join(AT, "items.png")).convert("RGBA")
cols = atlas.width // 80; extra = [k for k in ARMAS if k not in F]; used = {(v["frame"]["x"], v["frame"]["y"]) for v in F.values()}
slots = [(x * 80, y * 80) for y in range(atlas.height // 80) for x in range(cols) if (x * 80, y * 80) not in used]; rows = -(-max(0, len(extra) - len(slots)) // cols)
out = Image.new("RGBA", (atlas.width, atlas.height + rows * 80)); out.paste(atlas, (0, 0)); slots += [(x * 80, atlas.height + y * 80) for y in range(rows) for x in range(cols)]
for k in extra:
    x, y = slots.pop(0); F[k] = {"frame": {"x": x, "y": y, "w": 80, "h": 80}, "rotated": False, "trimmed": False, "spriteSourceSize": {"x": 0, "y": 0, "w": 80, "h": 80}, "sourceSize": {"w": 80, "h": 80}}
IC = {k: Image.open(os.path.join(A, "icones", k + ".png")).convert("RGBA") for k in ARMAS}
for k, im in IC.items(): out.paste(im, (F[k]["frame"]["x"], F[k]["frame"]["y"]))
J["meta"]["size"] = {"w": out.width, "h": out.height}; out.save(os.path.join(AT, "items.png"), optimize=True); json.dump(J, open(os.path.join(AT, "items.json"), "w"), separators=(",", ":"))
man = {}
for js in sorted(glob.glob(os.path.join(A, "vfx/*.json"))):
    n = os.path.basename(js)[:-5]; m = json.load(open(js)); sh = Image.open(js[:-5] + ".png").convert("RGBA"); fr = m["frames"]; fr = fr if isinstance(fr, list) else list(fr.values()); L = []
    for q in fr:
        r, s, z = q["frame"], q.get("spriteSourceSize", {"x": 0, "y": 0}), q["sourceSize"]; c = Image.new("RGBA", (z["w"], z["h"])); c.paste(sh.crop((r["x"], r["y"], r["x"] + r["w"], r["y"] + r["h"])), (s["x"], s["y"])); L.append(c)
    if n.startswith("viva-"):   # mesma posição do ícone: acha o deslocamento que melhor encaixa a arma
        ic = np.array(IC[n[5:]]).astype(int); base = np.array(L[0]).astype(int); best = None
        for dy in range(-24, 25):
            for dx in range(-24, 25):
                c = np.zeros((80, 80, 4), int); ys, xs = max(0, dy), max(0, dx); h, w = min(80, base.shape[0] + dy) - ys, min(80, base.shape[1] + dx) - xs
                if h <= 0 or w <= 0: continue
                c[ys:ys + h, xs:xs + w] = base[ys - dy:ys - dy + h, xs - dx:xs - dx + w]; e = np.abs(c - ic).sum()
                if best is None or e < best[0]: best = (e, dx, dy)
        _, dx, dy = best; N = []
        for c in L: q = Image.new("RGBA", (80, 80)); q.paste(c, (dx, dy)); N.append(q)
        L = N
    w, h = L[0].size; st = Image.new("RGBA", (w * len(L), h)); [st.paste(c, (i * w, 0)) for i, c in enumerate(L)]; st.save(os.path.join(O, n + ".png"), optimize=True)
    man[n] = [w, h, len(L), round(1000 / (sum(q.get("duration", 80) for q in fr) / len(fr)))]
p = os.path.join(R, "scripts/source/elementais.js"); s = open(p, encoding="utf-8").read(); s = re.sub(r"/\*ELE_ANIM\*/.*?/\*FIM\*/", lambda _: "/*ELE_ANIM*/" + json.dumps(man, separators=(",", ":")) + "/*FIM*/", s, flags=re.S); open(p, "w", encoding="utf-8").write(s)
print(len(extra), "ícones novos; atlas", out.size, "·", len(man), "faixas")
