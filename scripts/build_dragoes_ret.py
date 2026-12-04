#!/usr/bin/env python3
"""Retratos animados dos dragões para o bestiário (p216.225).
Antes o bestiário mostrava cada dragão parado: o atlas em alta (512 px, ~47 MB na placa de vídeo) não é carregado no livro,
só um retrato de 1 quadro (<tex>-ret.png). Agora o retrato é a animação "parado" (quadros 0–7 do atlas) reduzida a
256 px: tira de 8 quadros 256×256 (~2 MB na placa), carregada como spritesheet pelo bestiário (limpeza-assets.js).
Fonte: assets/pixel-art/bosses/<tex>.json + <tex>-<n>.png (scripts/build_dragoes.py)."""
import os, json
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B = os.path.join(ROOT, "assets/pixel-art/bosses")
for tex in ["boss-dragon3", "boss-pale-dragon", "boss-dg-esmeralda", "boss-dg-abissal", "boss-dg-safira", "boss-dg-dourado"]:
    d = json.load(open(os.path.join(B, tex + ".json"))); pages = {}; frames = {}
    for t in d["textures"]:
        pages[t["image"]] = Image.open(os.path.join(B, t["image"])).convert("RGBA")
        for f in t["frames"]: frames[int(f["filename"])] = (t["image"], f)
    out = Image.new("RGBA", (256 * 8, 256))
    for i in range(8):
        img, f = frames[i]; W = f["sourceSize"]["w"]; c = Image.new("RGBA", (W, W)); r = f["frame"]; s = f["spriteSourceSize"]
        c.alpha_composite(pages[img].crop((r["x"], r["y"], r["x"] + r["w"], r["y"] + r["h"])), (s["x"], s["y"]))
        out.alpha_composite(c.resize((256, 256), Image.LANCZOS), (i * 256, 0))
    a = out.split()[3].point(lambda v: 255 if v > 110 else 0); out.putalpha(a)
    out.save(os.path.join(B, tex + "-ret.png"), optimize=True); print(tex, "ok", os.path.getsize(os.path.join(B, tex + "-ret.png")) // 1024, "KB")
