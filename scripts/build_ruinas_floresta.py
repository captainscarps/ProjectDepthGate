#!/usr/bin/env python3
"""Aplica as ruínas tomadas pela floresta (p216.234) no chão assado da floresta das Ruínas Antigas.
Cola só as áreas pintadas (scripts/gerar_ruinas_floresta.py, máscaras com borda suave) nos pedaços
assets/pixel-art/ruins-forest/rfb-*.png e grava as caixas de colisão das peças sólidas em scripts/source/ruinas-floresta.js.
Os pedaços originais ficam em scripts/art-src/ruinas-floresta/rfb-original/ (para desfazer: copiar de volta).
Uso: python3 scripts/build_ruinas_floresta.py"""
import os, json, shutil
from PIL import Image, ImageDraw, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/ruinas-floresta"); RB = os.path.join(ROOT, "assets/pixel-art/ruins-forest")
M = json.load(open(os.path.join(RB, "rfb-meta.json"))); SAL = json.load(open(os.path.join(D, "salas.json")))
BK = os.path.join(D, "rfb-original"); os.makedirs(BK, exist_ok=True)
for k, x, y in M["chunks"]:
    if not os.path.exists(os.path.join(BK, k + ".png")): shutil.copy(os.path.join(RB, k + ".png"), os.path.join(BK, k + ".png"))
W, H = 1920, 2560; full = Image.new("RGBA", (W, H))
for k, x, y in M["chunks"]: full.alpha_composite(Image.open(os.path.join(BK, k + ".png")).convert("RGBA"), (x, y))
solids = []
for nome, s in SAL.items():
    ox, oy = s["org"]; pin = Image.open(os.path.join(D, f"{nome}_v0.png")).convert("RGBA")
    m = Image.new("L", pin.size, 0); md = ImageDraw.Draw(m)
    for (x0, y0, x1, y1), sol in s["areas"]:
        md.rounded_rectangle((x0, y0, x1, y1), radius=26, fill=255)
        if sol:   # colisão: metade de baixo da peça, um pouco para dentro
            w, h = x1 - x0, y1 - y0
            solids.append([ox + x0 + int(w * .14), oy + y0 + int(h * .42), int(w * .72), int(h * .44)])
    m = m.filter(ImageFilter.GaussianBlur(1.2)); full.paste(pin, (ox, oy), m)
for k, x, y in M["chunks"]:
    w, h = Image.open(os.path.join(BK, k + ".png")).size
    full.crop((x, y, x + w, y + h)).convert("RGB").save(os.path.join(RB, k + ".png"), optimize=True)
js = os.path.join(ROOT, "scripts/source/ruinas-floresta.js")
open(js, "w").write('''/* ══ p216.234: ruínas tomadas pela floresta (Ruínas Antigas, parte da floresta) ═══════════════════════════════════════
   As ruínas (colunas, estátuas, muros, altar, santuário, obelisco, escadarias e lajes) foram pintadas no chão assado
   (rfb-*.png) por scripts/build_ruinas_floresta.py. Aqui ficam as caixas de colisão das peças sólidas (escadas e lajes
   são chão): [x, y, largura, altura] em pixels do mundo. Gerado automaticamente — não editar à mão. */
const __RF_SOLIDS = ''' + json.dumps(solids) + ''';
// armadilhas de espinhos que caíam dentro do Lago Sombrio vão para a margem (bloco de terra mais próximo da sala)
try { const P = new Set(''' + json.dumps(sorted({f"{x // 32},{y // 32}" for x, y in M["pond"]})) + '''), L = ki.ruins, G = L && L.rooms;
  for (const r of G || []) for (const d of r.decor || []) { if (d.type !== "trap-spikes" || !P.has(d.col + "," + d.row)) continue;
    let best = null; for (let rr = r.rect.y + 1; rr < r.rect.y + r.rect.h - 1; rr++) for (let cc = r.rect.x + 1; cc < r.rect.x + r.rect.w - 1; cc++) {
      if (P.has(cc + "," + rr) || [-1, 0, 1].some(a => [-1, 0, 1].some(b => P.has((cc + a) + "," + (rr + b))))) continue;
      if ((r.decor || []).some(o => o !== d && o.col === cc && o.row === rr)) continue;
      const dd = (cc - d.col) ** 2 + (rr - d.row) ** 2; if (!best || dd < best[0]) best = [dd, cc, rr] }
    if (best) { d.col = best[1]; d.row = best[2] } } } catch (e) { console.warn("[armadilhas do lago]", e) }
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { const G = this.dungeon?.solids; if (this.level?.id === "ruins" && G && !this.endlessRun?.())
      for (const [x, y, w, h] of __RF_SOLIDS) { const z = this.add.zone(x + w / 2, y + h / 2, w, h); this.physics.add.existing(z, !0); G.add(z) } } catch (e) { console.warn("[ruínas floresta]", e) }
    return r } }
''')
print("ok", len(solids), "peças sólidas")
