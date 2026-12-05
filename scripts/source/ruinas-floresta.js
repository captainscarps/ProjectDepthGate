/* ══ p216.234: ruínas tomadas pela floresta (Ruínas Antigas, parte da floresta) ═══════════════════════════════════════
   As ruínas (colunas, estátuas, muros, altar, santuário, obelisco, escadarias e lajes) foram pintadas no chão assado
   (rfb-*.png) por scripts/build_ruinas_floresta.py. Aqui ficam as caixas de colisão das peças sólidas (escadas e lajes
   são chão): [x, y, largura, altura] em pixels do mundo. Gerado automaticamente — não editar à mão. */
const __RF_SOLIDS = [[296, 1884, 96, 54], [492, 1943, 86, 58], [196, 2016, 86, 48], [1616, 1941, 83, 53], [1347, 1908, 82, 40], [1103, 1823, 87, 43], [824, 1818, 83, 38], [1093, 2406, 57, 34], [1003, 2261, 77, 29]];
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { const G = this.dungeon?.solids; if (this.level?.id === "ruins" && G && !this.endlessRun?.())
      for (const [x, y, w, h] of __RF_SOLIDS) { const z = this.add.zone(x + w / 2, y + h / 2, w, h); this.physics.add.existing(z, !0); G.add(z) } } catch (e) { console.warn("[ruínas floresta]", e) }
    return r } }
