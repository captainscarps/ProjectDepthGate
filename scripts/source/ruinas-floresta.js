/* ══ p216.234 → p216.243: ruínas na floresta das Ruínas Antigas ════════════════════════════════════════════════════════
   Peças isoladas (sprites com fundo transparente) postas por ruinas-templo.js: [x, base y, textura] em pixels do mundo.
   O chão assado (rfb-*.png) é o original. Gerado por scripts/build_ruinas_floresta.py — não editar à mão. */
const __RF_PROPS = [[345, 1946, "rt-escombros"], [536, 2010, "rt-estatua"], [240, 2070, "rt-fragmento"], [1658, 2002, "rt-fonte"], [1389, 1952, "rt-coluna"], [1147, 1870, "rt-pedra"], [866, 1860, "rt-altar"], [1122, 2442, "rt-coluna"], [1042, 2290, "rt-fragmento"]], __RF_POND = new Set(["43,62", "44,61", "44,62", "44,63", "45,61", "45,62", "45,63", "46,60", "46,61", "46,62", "46,63", "46,64", "47,60", "47,61", "47,62", "47,63", "47,64", "48,61", "48,62", "48,63", "49,61", "49,62", "49,63", "50,62"]);
// armadilhas de espinhos que caíam dentro do Lago Sombrio vão para a margem (bloco de terra mais próximo da sala)
try { const P = __RF_POND, L = ki.ruins, G = L && L.rooms;
  for (const r of G || []) for (const d of r.decor || []) { if (d.type !== "trap-spikes" || !P.has(d.col + "," + d.row)) continue;
    let best = null; for (let rr = r.rect.y + 1; rr < r.rect.y + r.rect.h - 1; rr++) for (let cc = r.rect.x + 1; cc < r.rect.x + r.rect.w - 1; cc++) {
      if (P.has(cc + "," + rr) || [-1, 0, 1].some(a => [-1, 0, 1].some(b => P.has((cc + a) + "," + (rr + b))))) continue;
      if ((r.decor || []).some(o => o !== d && o.col === cc && o.row === rr)) continue;
      const dd = (cc - d.col) ** 2 + (rr - d.row) ** 2; if (!best || dd < best[0]) best = [dd, cc, rr] }
    if (best) { d.col = best[1]; d.row = best[2] } } } catch (e) { console.warn("[armadilhas do lago]", e) }
