/* ══ p216.234: ruínas tomadas pela floresta (Ruínas Antigas, parte da floresta) ═══════════════════════════════════════
   As ruínas (colunas, estátuas, muros, altar, santuário, obelisco, escadarias e lajes) foram pintadas no chão assado
   (rfb-*.png) por scripts/build_ruinas_floresta.py. Aqui ficam as caixas de colisão das peças sólidas (escadas e lajes
   são chão): [x, y, largura, altura] em pixels do mundo. Gerado automaticamente — não editar à mão. */
const __RF_SOLIDS = [[296, 1884, 96, 54], [492, 1943, 86, 58], [196, 2016, 86, 48], [1616, 1941, 83, 53], [1347, 1908, 82, 40], [1103, 1823, 87, 43], [824, 1818, 83, 38], [1093, 2406, 57, 34], [1003, 2261, 77, 29]];
// armadilhas de espinhos que caíam dentro do Lago Sombrio vão para a margem (bloco de terra mais próximo da sala)
try { const P = new Set(["43,62", "44,61", "44,62", "44,63", "45,61", "45,62", "45,63", "46,60", "46,61", "46,62", "46,63", "46,64", "47,60", "47,61", "47,62", "47,63", "47,64", "48,61", "48,62", "48,63", "49,61", "49,62", "49,63", "50,62"]), L = ki.ruins, G = L && L.rooms;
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
