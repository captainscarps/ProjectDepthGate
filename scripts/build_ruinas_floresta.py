#!/usr/bin/env python3
"""Aplica as ruínas tomadas pela floresta (p216.234) no chão assado da floresta das Ruínas Antigas.
p216.243: não cola mais nada no chão (parecia remendo); restaura os pedaços rfb originais e grava em
scripts/source/ruinas-floresta.js a posição de cada ruína sólida como sprite isolado (colocado por ruinas-templo.js).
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
# p216.243: NADA é colado no chão assado (os recortes repintados pareciam pedaços colados). Os pedaços rfb voltam ao
# original e cada ruína sólida vira um sprite isolado com fundo transparente (assets/pixel-art/ruins-temple/rt-*.png),
# posto no jogo por ruinas-templo.js sobre o chão, sem encostar em árvore, parede ou água.
for k, x, y in M["chunks"]: shutil.copy(os.path.join(BK, k + ".png"), os.path.join(RB, k + ".png"))
PECA = {"clareira": ["rt-escombros", "rt-estatua", "rt-fragmento"], "lago": ["rt-fonte", "rt-coluna"],
        "bosque": ["rt-pedra", "rt-altar"], "trilha": ["rt-coluna", "rt-fragmento"]}
props = []
for nome, s in SAL.items():
    if nome not in PECA: continue
    ox, oy = s["org"]; pecas = iter(PECA[nome])
    for (x0, y0, x1, y1), sol in s["areas"]:
        if not sol: continue
        props.append([ox + (x0 + x1) // 2, oy + y1 - 10, next(pecas)])
js = os.path.join(ROOT, "scripts/source/ruinas-floresta.js")
open(js, "w").write('''/* ══ p216.234 → p216.243: ruínas na floresta das Ruínas Antigas ════════════════════════════════════════════════════════
   Peças isoladas (sprites com fundo transparente) postas por ruinas-templo.js: [x, base y, textura] em pixels do mundo.
   O chão assado (rfb-*.png) é o original. Gerado por scripts/build_ruinas_floresta.py — não editar à mão. */
const __RF_PROPS = ''' + json.dumps(props) + ''', __RF_POND = new Set(''' + json.dumps(sorted({f"{x // 32},{y // 32}" for x, y in M["pond"]})) + ''');
// armadilhas de espinhos que caíam dentro do Lago Sombrio vão para a margem (bloco de terra mais próximo da sala)
try { const P = __RF_POND, L = ki.ruins, G = L && L.rooms;
  for (const r of G || []) for (const d of r.decor || []) { if (d.type !== "trap-spikes" || !P.has(d.col + "," + d.row)) continue;
    let best = null; for (let rr = r.rect.y + 1; rr < r.rect.y + r.rect.h - 1; rr++) for (let cc = r.rect.x + 1; cc < r.rect.x + r.rect.w - 1; cc++) {
      if (P.has(cc + "," + rr) || [-1, 0, 1].some(a => [-1, 0, 1].some(b => P.has((cc + a) + "," + (rr + b))))) continue;
      if ((r.decor || []).some(o => o !== d && o.col === cc && o.row === rr)) continue;
      const dd = (cc - d.col) ** 2 + (rr - d.row) ** 2; if (!best || dd < best[0]) best = [dd, cc, rr] }
    if (best) { d.col = best[1]; d.row = best[2] } } } catch (e) { console.warn("[armadilhas do lago]", e) }
''')
print("ok", len(props), "peças")
