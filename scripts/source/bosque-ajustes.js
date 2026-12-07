/* ══ p216.265: Profundezas Amazônicas — menos poços ══════════════════════════════════════════════════════════════════
   Havia 8 poços de pedra (nb-decor13) na fase, 4 deles só na Trilha dos Ossos e 2 lado a lado na entrada — repetidos
   demais. Fica no máximo um por sala (o primeiro da lista); os outros saem junto com a colisão deles. */
try { for (const r of ki.bosque?.rooms || []) { let n = 0; r.decor = (r.decor || []).filter(d => d.tex !== "nb-decor13" || n++ < 1) } } catch (e) { console.warn("[bosque]", e) }
