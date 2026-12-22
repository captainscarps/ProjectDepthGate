#!/usr/bin/env python3
"""Monta as folhas HD dos chefes (p216.381): 12×7 de 256 px (andar 0–11 · parado 12–23 · ataque 24–35 · dano 36–43 · morte 48–59 · pancada 60–71 · rugido 72–83),
mais preparo/golpe (anim/boss-<x>-hd-windup|strike.png), a partir de scripts/art-src/hd/<chefe>/*.png (scripts/chefes_hd.py) e do Golem de Lava (scripts/art-src/lava2).
Gera scripts/source/chefes-hd.js a partir de scripts/chefes_hd.tpl.js. Uso: python3 scripts/build_chefes_hd.py [chefe…]"""
import os, sys, json, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BO = os.path.join(ROOT, "assets/pixel-art/bosses"); F = 256; C = 12
BASE = json.load(open(os.path.join(ROOT, "scripts/chefes_hd_base.json")))
def hard(f): a = np.array(f); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return Image.fromarray(a)
def build(d, tex):
    def strip(n): im = Image.open(os.path.join(d, n + ".png")).convert("RGBA"); return [im.crop((i * F, 0, i * F + F, F)) for i in range(im.width // F)]
    rows = [strip("walk")[1:13], strip("idle")[1:13], strip("attack")[1:13], strip("hurt")[1:9], [], strip("death")[1:13], strip("slam")[1:13], strip("intro")[1:13]]
    rows[3], rows[4] = rows[3], strip("death")[1:13]; rows = [rows[0], rows[1], rows[2], rows[3], rows[4], rows[6], rows[7]]
    sheet = Image.new("RGBA", (F * C, F * 7))
    for y, r in enumerate(rows):
        for x, f in enumerate(r): sheet.alpha_composite(hard(f), (x * F, y * F))
    sheet.save(os.path.join(BO, tex + "-hd.png"), optimize=True)
    def ss(fr, n):
        st = Image.new("RGBA", (F * len(fr), F))
        for i, f in enumerate(fr): st.alpha_composite(hard(f), (i * F, 0))
        st.save(os.path.join(BO, "anim", n), optimize=True)
    ss(rows[2][:6], tex + "-hd-windup.png"); ss(rows[2][6:], tex + "-hd-strike.png")
if __name__ == "__main__":
    only = sys.argv[1:]; H = os.path.join(ROOT, "scripts/art-src/hd"); table = {"boss-lava-golem": {"tex": "boss-lava-golem-hd", "scale": .77, "bodySize": 60}}
    for k in sorted(os.listdir(H)):
        d = os.path.join(H, k); tex = "boss-" + k
        if not os.path.isdir(d): continue
        if not all(os.path.exists(os.path.join(d, n + ".png")) for n in ("idle", "walk", "attack", "slam", "hurt", "death", "intro")): print("incompleto:", k); continue
        if (not only or k in only) or not os.path.exists(os.path.join(BO, tex + "-hd.png")): build(d, tex)
        b = BASE[tex]; table[tex] = {"tex": tex + "-hd", "scale": round(b["scale"] / 2, 3), "bodySize": b["body"] * 2}; print("ok", k)
    tpl = open(os.path.join(ROOT, "scripts/chefes_hd.tpl.js"), encoding="utf-8").read()
    open(os.path.join(ROOT, "scripts/source/chefes-hd.js"), "w", encoding="utf-8").write(tpl.replace("/*__HDTABLE__*/{}", json.dumps(table)))
