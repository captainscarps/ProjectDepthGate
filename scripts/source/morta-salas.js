/* ══ p216.256: Floresta Morta maior — três salas novas ao sul ═════════════════════════════════════════════════════════
   O mapa cresce de 42 para 60 linhas. Uma terceira fileira de clareiras liga-se às de cima e entre si:
     Portão do Cemitério ─ Pântano dos Enforcados ─ Ossuário Profundo ─ Altar dos Corvos ─ Trilha dos Ossos
                                                         │
                                                  Capela em Ruínas
   Ossuário e Altar têm elite e baú. O chefe continua no Trono da Rainha Necromante. Só a campanha (o modo infinito
   usa outra fase). O cenário inteiro, salas novas inclusive, é pintado como cena (morta-cena.js). */
try {
  const L = ki.morta;
  if (L && !L.rooms.some(r => r.id === "morta-02")) {
    L.world.rows = Math.max(L.world.rows, 60);
    const D = (tex, col, row, solid) => ({ type: "sprite", tex, col, row, solid: !!solid });
    L.rooms.push({ id: "morta-02", name: "Pântano dos Enforcados", rect: { x: 6, y: 45, w: 16, h: 11 }, ambient: .5, walls: [],
      enemies: [{ type: "GHOST", col: 10, row: 48 }, { type: "GHOST", col: 18, row: 50 }, { type: "NECRO_SERVANT", col: 14, row: 52 },
        { type: "SKELETON_ARCHER", col: 19, row: 47 }, { type: "SKELETON", col: 9, row: 53 }],
      decor: [{ type: "torch", col: 9, row: 44 }, { type: "torch", col: 18, row: 44 }, D("nm-bone1", 12, 50), D("nm-bone4", 16, 53), D("nm-grass1", 8, 49)] });
    L.rooms.push({ id: "morta-12", name: "Ossuário Profundo", rect: { x: 29, y: 44, w: 14, h: 12 }, ambient: .5, walls: [],
      enemies: [{ type: "SKELETON_WARRIOR", col: 36, row: 50, elite: !0 }, { type: "SKELETON_MAGE", col: 32, row: 47 }, { type: "SKELETON_MAGE", col: 40, row: 47 },
        { type: "SKELETON", col: 33, row: 53 }, { type: "SKELETON", col: 39, row: 53 }, { type: "NECRO_SERVANT", col: 36, row: 46 }],
      decor: [{ type: "torch", col: 32, row: 43 }, { type: "torch", col: 40, row: 43 }, { type: "chest", col: 36, row: 52, solid: !0 }, D("nm-bone3", 31, 51), D("nm-bone2", 41, 50)] });
    L.rooms.push({ id: "morta-22", name: "Altar dos Corvos", rect: { x: 50, y: 45, w: 16, h: 11 }, ambient: .5, walls: [],
      enemies: [{ type: "DEMON", col: 58, row: 50, elite: !0 }, { type: "GHOST", col: 53, row: 48 }, { type: "GHOST", col: 63, row: 48 },
        { type: "NECRO_SERVANT", col: 54, row: 53 }, { type: "SKELETON_ARCHER", col: 62, row: 53 }],
      decor: [{ type: "torch", col: 53, row: 44 }, { type: "torch", col: 62, row: 44 }, { type: "chest", col: 63, row: 52, solid: !0 }, D("nm-bone4", 52, 51), D("nm-grass8", 60, 54)] });
    L.corridors.push({ x: 13, y: 35, w: 3, h: 10 }, { x: 35, y: 36, w: 3, h: 8 }, { x: 57, y: 35, w: 3, h: 10 },
      { x: 22, y: 49, w: 7, h: 3 }, { x: 43, y: 49, w: 7, h: 3 });
  }
} catch (e) { console.warn("[floresta morta]", e) }
