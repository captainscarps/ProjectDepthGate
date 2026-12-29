/* ══ Templo dos Irmãos ══
   Fase de exploração com o pack "Free 2D Top-Down Pixel Dungeon" (atlas: scripts/build_temple_dungeon.py).
   Paredes altas de pedra com arcos, nichos de vela, portas e grades; piso com bordas, rachaduras e
   ladrilhos decorados; cisterna com água, altar elevado com braseiro, escadas de mão, caixas, barris,
   vasos, ouro e escudos; baús do pack; alavanca que abre a câmara secreta; portão do santuário que só
   abre depois de explorar o templo. Chefe: o Tengu. */
const __TP = {
  id: "templo",
  SECRET_LEVER: "tp-arquivo",
};
{
  const R = (id, name, x, y, w, h, o = {}) => ({ id, name, rect: { x, y, w, h }, ambient: o.ambient ?? .5, walls: o.walls || [], enemies: o.enemies || [], decor: o.decor || [], tp: o.tp || [], ...o.extra, queda: o.extra?.queda });
  const E = (type, col, row, x = {}) => ({ type, col, row, ...x });
  ki.templo = {
    id: "templo", name: "Templo dos Irmãos", noCd: !0, pendingFinale: "O GUARDIÃO DO TEMPLO CAIU",
    theme: { ...Xn, id: "templo", name: "Templo dos Irmãos", music: { explore: "catacombs-ambience", boss: "boss-ambience" } },
    world: { cols: 84, rows: 46 },
    rooms: [
      R("tp-entrada", "Pátio da Entrada", 4, 30, 12, 10, { ambient: .74,
        walls: [{ x: 11, y: 30, w: 3, h: 2, water: !0 }],
        extra: { queda: [[11, 3]], fundo: [[5, 34, 6, 5]], grade: [[12, 35, 3, 2]], cristal: [[5, 36, 1], [14, 34, 0]] },
        tp: [["big", 9, 33], ["crates2", 5, 31], ["vases", 14, 31], ["barrel-box", 5, 38], ["gold3", 13, 38], ["hatch", 7, 36]] }),
      R("tp-salao", "Salão das Lanternas", 22, 28, 16, 12, { ambient: .62,
        extra: { queda: [[32, 2]], fundo: [[27, 32, 6, 5]], grade: [[23, 30, 2, 3], [35, 32, 2, 3]], cristal: [[23, 34, 0], [36, 31, 2]] },
        walls: [{ x: 31, y: 28, w: 4, h: 2, water: !0 }, { x: 31, y: 38, w: 3, h: 2, water: !0 }, { x: 26, y: 38, w: 3, h: 2, water: !0 }, { x: 25, y: 31, w: 1, h: 2 }, { x: 34, y: 31, w: 1, h: 2 }, { x: 25, y: 36, w: 1, h: 2 }, { x: 34, y: 36, w: 1, h: 2 }],
        enemies: [E("SKELETON", 27, 30), E("SKELETON", 32, 35), E("SKELETON_ARCHER", 36, 30), E("GOBLIN_ASSASSIN", 30, 37)],
        tp: [["small", 29, 33], ["small", 30, 33], ["crate-barrel", 23, 29], ["box-tall", 37, 38], ["pot1", 23, 38], ["urn1", 36, 29]] }),
      R("tp-cisterna", "Cisterna Antiga", 44, 30, 16, 12, { ambient: .62,
        extra: { queda: [[52, 5]], cristal: [[57, 34, 0], [46, 32, 2], [46, 40, 1]], grade: [[57, 35, 2, 3]] },
        walls: [{ x: 52, y: 30, w: 5, h: 4, water: !0 }, { x: 47, y: 36, w: 9, h: 3, water: !0 }],
        enemies: [E("GHOST", 46, 38), E("GHOST", 57, 32), E("SKELETON_WARRIOR", 50, 40), E("SKELETON_MAGE", 58, 40)],
        decor: [{ type: "chest", col: 45, row: 31, solid: !0, tier: "RARE" }],
        tp: [["vases2", 58, 31], ["crates1", 45, 40], ["gold2", 50, 32], ["box", 56, 40]] }),
      R("tp-arquivo", "Arquivo dos Monges", 22, 10, 12, 10, { ambient: .64,
        extra: { fundo: [[25, 13, 6, 4]], grade: [[23, 17, 3, 2], [30, 17, 2, 2]], cristal: [[32, 13, 0], [23, 13, 2]] },
        enemies: [E("SKELETON_MAGE", 27, 13), E("SKELETON", 24, 17), E("SKELETON_ARCHER", 31, 12)],
        decor: [{ type: "lever", col: 32, row: 18, id: __TP.SECRET_LEVER, hidden: !0, solid: !0 }],
        tp: [["crate-tall", 23, 11], ["crates3", 25, 11], ["box-tall2", 30, 11], ["pot2", 32, 11], ["candle", 28, 15], ["ladder", 33, 10, !1]] }),
      R("tp-tesouro", "Câmara dos Irmãos", 4, 10, 10, 9, { ambient: .74, extra: { secret: !0, fundo: [[6, 12, 6, 5]], cristal: [[13, 12, 2], [4, 17, 0]] },
        decor: [{ type: "chest", col: 8, row: 13, solid: !0, tier: "EPIC" }],
        tp: [["gold5", 5, 11], ["gold1", 11, 11], ["chest-gold", 6, 16], ["basket-gold", 11, 16], ["gold4", 9, 17], ["shield", 5, 14], ["shield2", 12, 14], ["bowl", 8, 11]] }),
      R("tp-altar", "Altar do Fogo Eterno", 40, 8, 14, 12, { ambient: .66,
        extra: { queda: [[46, 2]], grade: [[41, 16, 3, 2], [51, 14, 2, 2]], cristal: [[43, 9, 0], [50, 9, 2]] },
        walls: [{ x: 45, y: 11, w: 4, h: 3, plat: !0 }, { x: 46, y: 8, w: 2, h: 2, water: !0 }, { x: 44, y: 10, w: 6, h: 1, water: !0 }, { x: 44, y: 11, w: 1, h: 4, water: !0 }, { x: 49, y: 11, w: 1, h: 4, water: !0 }, { x: 45, y: 14, w: 4, h: 1, water: !0 }],
        enemies: [E("SKELETON_WARRIOR", 42, 16, { elite: !0 }), E("SKELETON", 51, 10), E("GHOST", 51, 17)],
        decor: [{ type: "chest", col: 52, row: 18, solid: !0, tier: "RARE" }],
        tp: [["big", 47, 12, !1], ["urn1", 41, 9], ["urn2", 52, 9], ["pot3", 41, 18]] }),
      R("tp-santuario", "Santuário do Tengu", 62, 8, 18, 22, { ambient: .56,
        walls: [{ x: 65, y: 8, w: 3, h: 2, water: !0 }, { x: 74, y: 8, w: 3, h: 2, water: !0 }, { x: 66, y: 28, w: 3, h: 2, water: !0 }, { x: 73, y: 28, w: 3, h: 2, water: !0 }, { x: 65, y: 12, w: 2, h: 2 }, { x: 75, y: 12, w: 2, h: 2 }, { x: 65, y: 23, w: 2, h: 2 }, { x: 75, y: 23, w: 2, h: 2 }, { x: 69, y: 9, w: 4, h: 2, plat: !0 }],
        tp: [["big", 70, 9, !1], ["big", 63, 27], ["big", 78, 27], ["shield", 63, 9], ["shield2", 78, 9]],
        extra: { boss: "RIVER_TENGU", bossCol: 71, bossRow: 17, queda: [[65, 3], [74, 3]], fundo: [[67, 14, 8, 8]], grade: [[63, 19, 2, 3], [77, 19, 2, 3]], cristal: [[62, 12, 0], [79, 12, 2], [62, 25, 1], [79, 25, 0]] } }),
    ],
    corridors: [
      { x: 16, y: 33, w: 6, h: 3 }, { x: 38, y: 34, w: 6, h: 3 }, { x: 27, y: 20, w: 3, h: 8 },
      { x: 14, y: 13, w: 8, h: 3 }, { x: 34, y: 13, w: 6, h: 3 }, { x: 48, y: 20, w: 3, h: 10 }, { x: 54, y: 13, w: 8, h: 3 },
    ],
    doors: [
      { id: "tp-porta-tesouro", orientation: "v", col: 17, row: 14, rooms: ["tp-arquivo", "tp-tesouro"], cdSeal: "gate", gate: "lever:" + __TP.SECRET_LEVER, gateRoom: "tp-tesouro" },
      { id: "tp-porta-santuario", orientation: "v", col: 58, row: 14, rooms: ["tp-altar", "tp-santuario"], cdSeal: "gate", gate: "explore", model: "gate" },
    ],
    playerSpawn: { col: 9, row: 37 }, next: null,
  };
  __tpOrganic(ki.templo);
}
/* peças grandes do templo por sala: [nome, coluna, linha, opções] */
const __TP_PROPS = {
  "tp-entrada": [["column-broken", 5, 33], ["urns", 14, 35]],
  "tp-salao": [["urns", 37, 34]],
  "tp-cisterna": [["column-broken", 45, 35], ["column-intact", 58, 36]],
  "tp-arquivo": [["sarcophagus-effigy", 24, 15], ["coffin-skeleton", 31, 14], ["urns", 30, 18]],
  "tp-tesouro": [["sarcophagus-effigy", 6, 13], ["sarcophagus-effigy", 11, 13, { flip: !0 }]],
  "tp-altar": [["column-intact", 42, 12], ["column-intact", 51, 12], ["urns", 47, 18]],
  "tp-santuario": [["winged-idol", 71, 8, { back: !0, dy: 6, glow: !0 }], ["column-broken", 64, 18], ["column-broken", 78, 18, { flip: !0 }], ["column-intact", 67, 26], ["column-intact", 76, 26]],
};
/* sem lados retos: cantos das salas desmoronados em degraus, mordidas nas bordas e corredores com
   paredes irregulares (sempre longe das entradas, portas, inimigos e objetos) */
function __tpOrganic(L) {
  let sd = 4242; const rnd = () => (sd = sd * 1664525 + 1013904223 >>> 0) / 4294967296;
  const inR = (q, x, y) => x >= q.x && x < q.x + q.w && y >= q.y && y < q.y + q.h;
  const floor = (x, y) => L.rooms.some((r) => inR(r.rect, x, y)) || L.corridors.some((c) => inR(c, x, y));
  // poças de contorno irregular no lugar dos retângulos de água (uniões de elipses tortas)
  for (const r of L.rooms) {
    break; const ws = [];
    r.walls = r.walls.filter((w) => !w.water);
    const q = r.rect, cells = new Set();
    for (const w of ws) {
      const blobs = [[w.x + w.w / 2, w.y + w.h / 2, w.w / 2 + .3, w.h / 2 + .3]];
      for (let k = 0; k < 4; k++) blobs.push([w.x + rnd() * w.w, w.y + rnd() * w.h, 1.2 + rnd() * w.w * .45, 1 + rnd() * w.h * .45]);
      blobs[0][2] *= .8 + rnd() * .2; blobs[0][3] *= .75 + rnd() * .25;
      for (let y = q.y + 1; y < q.y + q.h - 1; y++) for (let x = q.x + 1; x < q.x + q.w - 1; x++) {
        const cx = x + .5, cy = y + .5;
        if (blobs.some(([bx, by, rx, ry]) => ((cx - bx) / rx) ** 2 + ((cy - by) / ry) ** 2 < 1 + (rnd() - .5) * .25)) cells.add(x + "," + y);
      }
    }
    for (const k of cells) { const [x, y] = k.split(",").map(Number); r.walls.push({ x, y, w: 1, h: 1, water: !0 }) }
  }
  const keep = new Set();
  const mark = (x, y, rad = 2) => { for (let dy = -rad; dy <= rad; dy++) for (let dx = -rad; dx <= rad; dx++) keep.add((x + dx) + "," + (y + dy)) };
  // entradas: células da borda da sala encostadas num corredor
  for (const r of L.rooms) { const q = r.rect; for (let x = q.x - 1; x <= q.x + q.w; x++) for (let y = q.y - 1; y <= q.y + q.h; y++) if (!inR(q, x, y) && L.corridors.some((c) => inR(c, x, y))) mark(x, y, 2) }
  for (const d of L.doors || []) mark(d.col, d.row, 2);
  mark(L.playerSpawn.col, L.playerSpawn.row, 2);
  for (const r of L.rooms) {
    for (const e of r.enemies || []) mark(e.col, e.row, 1);
    for (const d of r.decor || []) mark(d.col, d.row, 1);
    for (const t of r.tp || []) mark(t[1], t[2], 1);
    for (const w of r.walls || []) for (let y = w.y - 1; y <= w.y + w.h; y++) for (let x = w.x - 1; x <= w.x + w.w; x++) keep.add(x + "," + y);
    r.bossCol != null && mark(r.bossCol, r.bossRow, 3);
  }
  const bite = () => {}; // sem recortes nas salas: acabamento reto e bem feito, como no pack
  for (const r of L.rooms) {
    const q = r.rect;
    // cantos em degrau (2 ou 3 células)
    const corners = [[q.x, q.y, 1, 1], [q.x + q.w - 1, q.y, -1, 1], [q.x, q.y + q.h - 1, 1, -1], [q.x + q.w - 1, q.y + q.h - 1, -1, -1]];
    for (const [cx, cy, sx, sy] of corners) {
      const n = 2 + (rnd() * 3 | 0);
      for (let i = 0; i < n; i++) for (let j = 0; j < n - i; j++) bite(r, cx + sx * i, cy + sy * j);
    }
    // mordidas nas bordas
    const edges = [];
    for (let x = q.x + 3; x < q.x + q.w - 3; x++) edges.push([x, q.y, 0, 1], [x, q.y + q.h - 1, 0, -1]);
    for (let y = q.y + 3; y < q.y + q.h - 3; y++) edges.push([q.x, y, 1, 0], [q.x + q.w - 1, y, -1, 0]);
    for (const [x, y, dx, dy] of edges) {
      if (rnd() > .26) continue;
      const top = dy === 1, len = top ? 3 + (rnd() * 2 | 0) : 1 + (rnd() * 3 | 0), deep = top ? 1 : rnd() < .5 ? 2 : 1;
      for (let k = 0; k < len; k++) for (let d = 0; d < deep; d++) bite(r, x + (dx ? 0 : k) + dx * d, y + (dy ? 0 : k) + dy * d);
    }
  }
  // corredores com paredes irregulares
  for (const c of L.corridors) {
    const horiz = c.w > c.h, len = horiz ? c.w : c.h;
    for (let i = 1; i < len - 1; i++) {
      if (!0) continue;
      const side = rnd() < .5 ? 0 : (horiz ? c.h : c.w) - 1;
      const x = horiz ? c.x + i : c.x + side, y = horiz ? c.y + side : c.y + i;
      if (keep.has(x + "," + y)) continue;
      const host = L.rooms.find((r) => inR(r.rect, x, y)) || L.rooms[0];
      if (L.rooms.some((r) => inR(r.rect, x, y))) continue;
      (L.__cw ??= []).push({ x, y, w: 1, h: 1 }); keep.add(x + "," + y);
    }
  }
  // paredes dos corredores entram como paredes da sala mais próxima (o mapa só lê paredes de salas)
  if (L.__cw) L.rooms[0].walls.push(...L.__cw);
  // porta lateral num corredor de 3 de altura: a fileira de cima vira parede (verga), para a porta ficar
  // encaixada numa parede de verdade em vez de solta no meio do corredor
  for (const d of L.doors || []) {
    if (d.orientation !== "v") continue;
    const c = L.corridors.find((q) => d.col >= q.x && d.col < q.x + q.w && d.row >= q.y && d.row < q.y + q.h);
    if (c && c.h === 3 && d.row === c.y + 1) L.rooms[0].walls.push({ x: d.col, y: c.y, w: 1, h: 1, doorHead: !0 });
  }
  // "ambient" é quanto ESCURECE: aqui fica leve, para a água e a pedra aparecerem (o breu dos cantos é do luz.js)
  for (const r of L.rooms) r.ambient = +(r.ambient * .58).toFixed(2);
}
/* ─── pintura do mapa com os ladrilhos do pack (cada célula do jogo = 1 ladrilho de 16 px em 2x) ─── */
let __tpN = 0;
function __tpBake(B) {
  const S = B.scene, M = S.cache.json.get("tpd-atlas");
  if (!M || !S.textures.exists("tpd-atlas")) return !1;
  const src = S.textures.get("tpd-atlas").getSourceImage(), C = B.cols, R = B.rows, T = dt, key = "tpb-" + ++__tpN;
  const tx = S.textures.createCanvas(key, C * T, R * T), g = tx.getContext();
  g.imageSmoothingEnabled = !1;
  let sd = 9137; const rnd = () => (sd = sd * 1664525 + 1013904223 >>> 0) / 4294967296, pick = (a) => a[rnd() * a.length | 0];
  const WF = M.sheets.walls_floor, CR = M.sheets.decorative_cracks_floor, CW = 13;
  const tile = (i, c, r, sx = 0, sy = 0, sw = 16, sh = 16, dx = 0, dy = 0) => g.drawImage(src, WF[0] + (i % CW) * 16 + sx, WF[1] + (i / CW | 0) * 16 + sy, sw, sh, c * T + dx * 2, r * T + dy * 2, sw * 2, sh * 2);
  const CWs = M.sheets.decorative_cracks_walls, CRK = M.cracks || {}, plain = new Set();
  const rng = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i);
  // bordas do piso quebradas (variações do pack para cada peça de borda)
  const FRC = { 65: [...rng(24, 27), ...rng(32, 35)], 66: rng(0, 3), 67: [...rng(28, 31), ...rng(36, 39)], 78: rng(8, 11), 80: rng(12, 15), 59: rng(4, 7), 61: rng(20, 23), 64: rng(16, 19), 73: rng(48, 51), 71: rng(52, 55), 74: rng(44, 47), 77: rng(40, 43) };
  // ladrilho de parede com chance de vir rachado (variações do próprio pack)
  const wtile = (i, c, r, ch = .45) => { const v = CRK[i]; if (v && CWs && rnd() < ch) { const k = pick(v); g.drawImage(src, CWs[0] + (k % 8) * 16, CWs[1] + (k / 8 | 0) * 16, 16, 16, c * T, r * T, 32, 32) } else tile(i, c, r) };
  const rooms = B.level.rooms || [];
  const special = new Map();
  for (const rm of rooms) for (const w of rm.walls || []) if (w.water || w.plat) for (let y = w.y; y < w.y + w.h; y++) for (let x = w.x; x < w.x + w.w; x++) special.set(x + "," + y, w.water ? "water" : "plat");
  const F = (c, r) => c >= 0 && r >= 0 && c < C && r < R && !B.isWallTile(c, r);
  const SP = (c, r) => special.get(c + "," + r);
  const W = (c, r) => !F(c, r) && !SP(c, r);
  const face = new Uint8Array(C * R); // 1 = base da parede, 2 = meio, 3 = topo
  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) {
    if (!W(c, r)) continue;
    const L = (x, y) => F(x, y) || SP(x, y);
    if (L(c, r + 1)) face[r * C + c] = 1;
    else if (W(c, r + 1) && L(c, r + 2) && r + 1 < R) face[r * C + c] = 2;
    else if (W(c, r + 1) && W(c, r + 2) && L(c, r + 3)) face[r * C + c] = 3;
  }
  const fc = (c, r) => c >= 0 && r >= 0 && c < C && r < R ? face[r * C + c] : 0;
  const DH = new Set(); for (const rm of rooms) for (const w of rm.walls || []) if (w.doorHead) DH.add(w.x + "," + w.y);
  const pt = __tpPinta({ g, src, M, C, R, F, SP, W, fc, DH, rooms, level: B.level, rnd, pick, special }), niches = pt.niches;
  try {
    const keep = new Set();
    const mk = (x, y, rad = 1) => { for (let dy = -rad; dy <= rad; dy++) for (let dx = -rad; dx <= rad; dx++) keep.add((x + dx) + "," + (y + dy)) };
    for (const rm of rooms) { for (const t of rm.tp || []) mk(t[1], t[2]); for (const d of rm.decor || []) mk(d.col, d.row); for (const e of rm.enemies || []) mk(e.col, e.row, 0); for (const pp of __TP_PROPS[rm.id] || []) mk(pp[1], pp[2], 2) }
    for (const d of B.level.doors || []) mk(d.col, d.row, 2);
    __tpGrime({ g, C, R, F, SP, fc: pt.tijolo, rooms, keep });
  } catch (e) { console.warn("[templo] acabamento", e) }
  tx.refresh();
  S.add.image(0, 0, key).setOrigin(0).setDepth(-2);
  // névoa densa e fria correndo pelo chão do templo
  try {
    __gyFogTex(S);
    const fa = S.add.tileSprite(0, 0, C * T, R * T, "gy-fog").setOrigin(0).setDepth(.9).setAlpha(.07).setTint(0x7c84ae).setTileScale(2.4);
    const fb = S.add.tileSprite(0, 0, C * T, R * T, "gy-fog").setOrigin(0).setDepth(8990).setAlpha(0).setTint(0x8088b0).setTileScale(3.6);
    const fc2 = S.add.tileSprite(0, 0, C * T, R * T, "gy-fog").setOrigin(0).setDepth(.95).setAlpha(0).setTint(0x9aa2c8).setTileScale(1.4).setFlipY(!0);
    // o vazio escuro fica por cima da névoa (borda suave), para a névoa só correr pelo chão
    const vk = key + "-v", vc = S.textures.createCanvas(vk, C * T, R * T), vg = vc.getContext();
    const sm = document.createElement("canvas"); sm.width = C * 2; sm.height = R * 2; const sg = sm.getContext("2d");
    sg.fillStyle = "rgb(29,28,43)";
    for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) if (pt.escuro(c, r)) sg.fillRect(c * 2, r * 2, 2, 2);
    vg.imageSmoothingEnabled = !0; vg.imageSmoothingQuality = "high"; vg.drawImage(sm, 0, 0, C * 2, R * 2, 0, 0, C * T, R * T); vc.refresh();
    S.add.image(0, 0, vk).setOrigin(0).setDepth(.97);
    S.events.once("shutdown", () => { S.textures.exists(vk) && S.textures.remove(vk) });
    const dr = (t, ms) => { const k = ms / 1000; fa.tilePositionX += 4 * k; fa.tilePositionY += 1 * k; fb.tilePositionX -= 2.5 * k; fc2.tilePositionX += 7 * k; fc2.tilePositionY -= 1.4 * k; fa.setAlpha(.06 + Math.sin(t / 5600) * .02) };
    S.events.on("update", dr); S.events.once("shutdown", () => S.events.off("update", dr));
  } catch (e) {}
  B.groundLayer?.setVisible(!1); B.wallLayer?.setVisible(!1);
  S.cameras.main.setBackgroundColor("rgb(29,28,43)");
  S.events.once("shutdown", () => { S.textures.exists(key) && S.textures.remove(key) });
  S.__tpAgua = { cv: pt.mask, t: "agua" }; S.events.once("shutdown", () => { S.__tpAgua = null });
  S.__tpFogos = pt.fogos; __tpProps(S, B, M, niches, special); __tpVivo(S, pt);
  return !0;
}
/* ─── objetos, chamas, água viva e baús do pack ─── */
function __tpProps(S, B, M, niches, special) {
  const T = dt, TX = S.textures.get("tpd-atlas");
  for (const [k, q] of Object.entries(M.props)) TX.has(k) || TX.add(k, 0, q[0], q[1], q[2], q[3]);
  for (const [k, q] of Object.entries(M.fire)) for (let f = 0; f < q[4]; f++) TX.has(`fire-${k}-${f}`) || TX.add(`fire-${k}-${f}`, 0, q[0], q[1] + f * 48, q[2], 48);
  const ch = M.chest; for (let f = 0; f < ch[4]; f++) TX.has("chest-" + f) || TX.add("chest-" + f, 0, ch[0] + f * 32, ch[1], 32, 32);
  for (const k of Object.keys(M.fire)) S.anims.exists("tpf-" + k) || S.anims.create({ key: "tpf-" + k, frames: Array.from({ length: 6 }, (_, f) => ({ key: "tpd-atlas", frame: `fire-${k}-${f}` })), frameRate: 9, repeat: -1 });
  S.anims.exists("tp-chest-open") || S.anims.create({ key: "tp-chest-open", frames: Array.from({ length: 5 }, (_, f) => ({ key: "tpd-atlas", frame: "chest-" + f })), frameRate: 12, repeat: 0 });
  const SQ = [], solid = (x, y, w, h) => SQ.push([x, y, w, h]);
  const fire = (k, x, y, solidIt = !0) => {
    const s = S.add.sprite(x, y, "tpd-atlas", `fire-${k}-0`).setOrigin(.5, 1).setScale(2).setDepth(y).play("tpf-" + k); s.anims.setProgress(Math.random());
    const rad = k === "big" ? 150 : k === "bowl" ? 110 : k === "small" ? 90 : 60;
    S.lighting?.addLight?.({ x, y: y - 30, radius: rad, flicker: .35, color: 16753450, warm: !0 });
    const gl = S.add.image(x, y - 34, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffb050).setScale(rad / 520).setAlpha(.35).setDepth(y + 1);
    S.tweens.add({ targets: gl, alpha: .18, duration: 380 + Math.random() * 300, yoyo: !0, repeat: -1 });
    solidIt && k !== "candle" && solid(x, y - 14, k === "big" ? 60 : 36, 22);
  };
  for (const rm of B.level.rooms || []) for (const [k, c, r, sol] of rm.tp || []) {
    const x = c * T + 16, y = (r + 1) * T - 2;
    if (M.fire[k]) { fire(k, x, y, sol !== !1); continue }
    const q = M.props[k]; if (!q) continue;
    if (special.get(c + "," + r) === "water") continue;
    const o = S.add.image(x, y, "tpd-atlas", k).setOrigin(.5, 1).setScale(2).setDepth(k === "hatch" ? 0.95 : y); k === "hatch" && o.setTint(0x8c8894);      // moldura clara estourava na luz do herói
    if (sol !== !1 && !/^gold|hatch|ladder/.test(k)) solid(x, y - Math.min(q[3], 14), q[2] * 2 - 6, Math.min(q[3] * 2, 26));
  }
  // velas nos nichos das paredes
  for (const [x, y] of niches) fire("candle", x, y + 2, !1);
  for (const [x, y] of S.__tpFogos || []) fire("small", x, y, !1);
  // água viva: manchas de reflexo que derivam devagar e brilhos piscando na linha d'água
  {
    const mk = (key, w, h, draw) => { if (S.textures.exists(key)) return; const cv = S.textures.createCanvas(key, w, h), x = cv.getContext(); draw(x); cv.refresh() };
    for (let v = 0; v < 3; v++) mk("tpw-rip" + v, 24, 8, (x) => {
      x.fillStyle = "rgb(72,149,195)"; const L = [[4, 0, 12], [1, 1, 20], [0, 2, 24], [2, 3, 18], [6, 4, 10]];
      for (const [a, y, w] of L) x.fillRect(a + (v * 2) % 5, y, w - v * 2, 1);
      x.fillStyle = "rgb(100,190,230)"; x.fillRect(9 + v, 2, 4, 1); x.fillStyle = "rgb(190,235,250)"; x.fillRect(10 + v, 2, 1, 1);
    });
    mk("tpw-spark", 2, 1, (x) => { x.fillStyle = "rgb(200,240,255)"; x.fillRect(0, 0, 2, 1) });
    const cells = [...special].filter(([, v]) => v === "water").map(([k]) => k.split(",").map(Number));
    // reflexos do próprio pack: grupos de ladrilhos animados copiados do mapa de exemplo
    const WD = M.wdet, WS = M.sheets.water_details;
    if (WD && WS) {
      for (const [k, fr] of Object.entries(WD.anim)) {
        const ids = fr.length ? fr : [+k];
        for (const id of ids) TX.has("wd-" + id) || TX.add("wd-" + id, 0, WS[0] + (id % WD.cols) * 16, WS[1] + (id / WD.cols | 0) * 16, 16, 16);
        S.anims.exists("wd-a-" + k) || S.anims.create({ key: "wd-a-" + k, frames: ids.map((id) => ({ key: "tpd-atlas", frame: "wd-" + id })), frameRate: 6.6, repeat: -1 });
      }
      for (const gp of WD.groups) for (const [, , id] of gp) TX.has("wd-" + id) || TX.add("wd-" + id, 0, WS[0] + (id % WD.cols) * 16, WS[1] + (id / WD.cols | 0) * 16, 16, 16);
      const isW = (c, r) => special.get(c + "," + r) === "water", used = new Set();
      const order = cells.slice().sort(() => Math.random() - .5);
      for (const [c0, r0] of order) {
        const gp = WD.groups[Math.random() * WD.groups.length | 0];
        if (!gp.every(([dx, dy]) => isW(c0 + dx, r0 + dy) && isW(c0 + dx, r0 + dy - 1) && !used.has((c0 + dx) + "," + (r0 + dy)))) continue;
        for (const [dx, dy, id] of gp) {
          used.add((c0 + dx) + "," + (r0 + dy));
          const o = S.add.sprite((c0 + dx) * T, (r0 + dy) * T, "tpd-atlas", "wd-" + ((WD.anim[id] || [id])[0])).setOrigin(0).setScale(2).setDepth(.955);
          WD.anim[id] && o.play("wd-a-" + id);
        }
      }
    }
    // grades de buracos no chão (grupos da camada de armadilhas do exemplo do pack, recolhidas)
    const TPg = M.traps, TS = M.sheets.trap_animation;
    if (TPg && TS) {
      for (const gp of TPg.groups) for (const [, , id] of gp) TX.has("tg-" + id) || TX.add("tg-" + id, 0, TS[0] + (id % TPg.cols) * 16, TS[1] + (id / TPg.cols | 0) * 16, 16, 16);
      const free = (c, r) => !B.isWallTile(c, r) && !special.has(c + "," + r) && !(B.level.rooms || []).some((q) => [...(q.grade || []), ...(q.fundo || []), ...(q.cristal || []).map(([x, y]) => [x, y, 1, 1])].some(([x, y, w, h]) => c >= x - 1 && c <= x + w && r >= y - 1 && r <= y + h)) && !(B.level.rooms || []).some((q) => (q.tp || []).some((t) => Math.abs(t[1] - c) < 2 && Math.abs(t[2] - r) < 2)) && !(B.level.rooms || []).some((q) => (q.enemies || []).some((e) => e.col === c && e.row === r));
      const taken = new Set();
      for (const rm of B.level.rooms || []) {
        const q = rm.rect; if (!q || rm.boss) continue;
        for (let k = 0; k < 1; k++) {
          const gp = TPg.groups[Math.random() * TPg.groups.length | 0];
          for (let t = 0; t < 20; t++) {
            const c0 = q.x + 1 + (Math.random() * Math.max(1, q.w - 3) | 0), r0 = q.y + 2 + (Math.random() * Math.max(1, q.h - 4) | 0);
            if (!gp.every(([dx, dy]) => free(c0 + dx, r0 + dy) && !taken.has((c0 + dx) + "," + (r0 + dy)))) continue;
            for (const [dx, dy, id] of gp) { taken.add((c0 + dx) + "," + (r0 + dy)); S.add.image((c0 + dx) * T, (r0 + dy) * T, "tpd-atlas", "tg-" + id).setOrigin(0).setScale(2).setDepth(.93) }
            break;
          }
        }
      }
    }
    const shore = cells.filter(([c, r]) => special.get(c + "," + (r - 1)) !== "water");
    for (const [c, r] of shore) for (let k = 0; k < 2; k++) {
      const sp = S.add.image(c * T + 2 + Math.random() * 26 | 0, r * T + (B.isWallTile(c, r - 1) ? 10 : 26), "tpw-spark").setOrigin(0).setScale(2).setDepth(.956).setAlpha(0);
      S.tweens.add({ targets: sp, alpha: 1, duration: 220, yoyo: !0, repeat: -1, delay: Math.random() * 4000, repeatDelay: 1800 + Math.random() * 3200 });
    }
  }
  // baús do jogo com a arte do pack (os objetos são criados depois das paredes)
  // estátuas, colunas e sarcófagos do templo (pacote props-temple), na mesma escala 2x do piso
  for (const rm of window.__tpPropsOn ? B.level.rooms || [] : []) for (const [k, c, r, o = {}] of __TP_PROPS[rm.id] || []) {
    const key = "ptp-" + k; if (!S.textures.exists(key)) continue;
    const PAD = { "column-broken": 10, "column-intact": 11 }, TN = { "column-broken": 0xa4a9cc, "column-intact": 0xa4a9cc, "sarcophagus-effigy": 0xc4c8de, "coffin-skeleton": 0xc4c8de, "urns": 0xd8ccc4, "winged-idol": 0xb4b8d6 };
    const fr = S.textures.get(key).getSourceImage(), sc = k === "urns" ? 1.5 : 2;
    const x = c * T + 16 + (o.dx || 0), y = (r + 1) * T + (o.dy || 0), im = S.add.image(x, y, key).setOrigin(.5, 1 - (PAD[k] || 0) / fr.height).setScale(sc).setDepth(o.back ? .96 : y).setFlipX(!!o.flip);
    TN[k] && im.setTint(TN[k]);
    const sh = S.add.ellipse(x, y - 3, im.displayWidth * .8, 10, 0x0a0814, .4).setDepth(.958);
    o.back || o.walk || solid(x, y - 10, Math.min(im.displayWidth - 8, 44), 18);
    if (o.glow) { S.lighting?.addLight?.({ x, y: y - im.displayHeight * .5, radius: 170, flicker: .12, color: 0x9fb2ff }); const gl = S.add.image(x, y - im.displayHeight * .55, "light").setBlendMode(j.BlendModes.ADD).setTint(0x8f9cff).setScale(.5).setAlpha(.22).setDepth(y + 1); S.tweens.add({ targets: gl, alpha: .1, duration: 2400, yoyo: !0, repeat: -1 }) }
  }
  S.events.once("update", () => { const G = B.solids || S.dungeon?.solids; if (G) for (const [x, y, w, h] of SQ) { const b = G.create(x, y, "rock"); b.setVisible(!1).setDisplaySize(w, h); b.refreshBody?.() } __tpChests(S, B); __tpDoors(S, B) });
}
/* portas laterais: batentes de pedra dos dois lados, presos na verga, e sombra no chão */
function __tpDoors(S, B) {
  const T = dt, G = B.solids || S.dungeon?.solids;
  const ds = S.children.list.filter((o) => o?.texture && /^door/.test(o.texture.key) && o.displayHeight >= 48 && o.displayWidth <= 40);
  for (const o of ds) {
    const x = o.x, top = o.y - o.displayHeight / 2, bot = o.y + o.displayHeight / 2, gfx = S.add.graphics().setDepth(bot + 1);
    for (const sx of [-1, 1]) {
      const X = x + sx * (T / 2 + 3) - 5;
      gfx.fillStyle(0x1d1c2b, 1).fillRect(X - 1, top - 4, 12, bot - top + 6);
      gfx.fillStyle(0x5e5c7a, 1).fillRect(X, top - 4, 10, bot - top + 4);
      for (let y = top; y < bot - 6; y += 12) { gfx.fillStyle(0x7c7aa0, 1).fillRect(X, y, 10, 2); gfx.fillStyle(0x45445e, 1).fillRect(X, y + 10, 10, 2) }
      gfx.fillStyle(0x8a8aaa, 1).fillRect(X + (sx < 0 ? 0 : 8), top - 4, 2, bot - top + 4);
      gfx.fillStyle(0x3a394f, 1).fillRect(X - 2, bot - 4, 14, 6);
      if (G) { const b = G.create(X + 5, bot - 8, "rock"); b.setVisible(!1).setDisplaySize(10, 14); b.refreshBody?.() }
    }
    S.add.ellipse(x, bot + 2, T + 16, 8, 0x0a0814, .45).setDepth(.958);
  }
}
function __tpChests(S, B) {
  const chests = (B.objects || S.dungeon?.objects || []).filter((o) => o?.texture && /^chest/.test(o.texture.key));
  for (const o of chests) {
    const a = S.add.sprite(o.x, o.y + o.displayHeight / 2, "tpd-atlas", "chest-0").setOrigin(.5, 1).setScale(2).setDepth(o.depth + .1);
    o.setAlpha(0.001);
    // a sombra do baú original ficava solta embaixo: encosta ela no pé do baú novo
    for (const sh of S.children.list) if (sh !== o && sh.texture?.key === "shadow" && Math.abs(sh.x - o.x) < 20 && sh.y > o.y && sh.y - o.y < 90) sh.setPosition(a.x, a.y - 3).setScale(.9, .7);
    let was = !!o.opened; if (was) a.setFrame("chest-4");
    const U = () => { if (!o.scene || !a.active) { S.events.off("update", U); return } if (o.opened && !was) { was = !0; a.play("tp-chest-open") } };
    S.events.on("update", U); S.events.once("shutdown", () => S.events.off("update", U));
  }
}
{
  const BW = _l.prototype.buildWallVisuals;
  _l.prototype.buildWallVisuals = function () {
    if (this.level?.theme?.id === "templo") { try { if (__tpBake(this)) return } catch (e) { console.warn("[templo]", e) } }
    return BW.apply(this, arguments);
  };
  const P0 = bo.prototype.preload;
  bo.prototype.preload = function () {
    const r = P0.apply(this, arguments);
    try { const L = this.load, op = L.path; L.setPath(""); this.textures.exists("tpd-atlas") || L.image("tpd-atlas", "assets/pixel-art/temple/tpd-atlas.png"); L.json("tpd-atlas", "assets/pixel-art/temple/tpd-atlas.json");
      for (const k of ["column-broken", "column-intact", "sarcophagus-effigy", "coffin-skeleton", "urns", "winged-idol", "banner"]) this.textures.exists("ptp-" + k) || L.image("ptp-" + k, "assets/pixel-art/props-temple/temple-" + k + ".png");
      L.setPath(op) } catch (e) {}
    return r;
  };
  // vencido o Tengu, a Guardiã traz o herói de volta
  const HS = __hubSetup;
  __hubSetup = function (S) {
    const r = HS.apply(this, arguments);
    try {
      if (S.levelId !== "templo") return r;
      const on = (b) => {
        if (b?.typeKey !== "RIVER_TENGU") return;
        S.time.delayedCall(2600, () => S.scene.isActive() && __dlg(S, [{ who: "guardia", expr: "smile", name: __GN, text: "O templo está em silêncio outra vez. Venha, vou te trazer de volta." }], () => __goLevel(S, "forest", { hubReturn: !0, fromLevel: "templo" })));
      };
      S.game.events.on("boss:defeated", on); S.events.once("shutdown", () => S.game.events.off("boss:defeated", on));
    } catch (e) {}
    return r;
  };
}
/* ─── acabamento orgânico: pedras irregulares, sujeira, musgo, cantos escuros, teias, ossos e poças ───
   Tudo desenhado na resolução da arte (1 px = 2 px do jogo), por cima dos ladrilhos do pack. */
function __tpGrime(o) {
  const { g, C, R, F, SP, fc, rooms, keep } = o;
  const PW = C * 16, PH = R * 16, N = PW * PH;
  let sd = 77031; const rnd = () => (sd = sd * 1664525 + 1013904223 >>> 0) / 4294967296;
  const h2 = (x, y) => { let n = (x * 374761393 + y * 668265263) | 0; n = (n ^ (n >>> 13)) * 1274126177 | 0; return ((n ^ (n >>> 16)) >>> 0) / 4294967296 };
  const vn = (x, y, s) => { const X = x / s, Y = y / s, xi = Math.floor(X), yi = Math.floor(Y), xf = X - xi, yf = Y - yi, u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf); const a = h2(xi, yi), b = h2(xi + 1, yi), c = h2(xi, yi + 1), d = h2(xi + 1, yi + 1); return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v };
  const BY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
  const by = (x, y) => (BY[(y & 3) * 4 + (x & 3)] + .5) / 16;
  // tipo de cada pixel: 1 piso, 2 parede de frente, 0 vazio/água
  const kind = new Uint8Array(N);
  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) {
    const sp = SP(c, r), k = (F(c, r) && sp !== "water") || sp === "plat" ? 1 : fc(c, r) ? 2 : 0;
    if (!k) continue;
    for (let y = 0; y < 16; y++) kind.fill(k, (r * 16 + y) * PW + c * 16, (r * 16 + y) * PW + c * 16 + 16);
  }
  // distância (px) de cada piso até a parede/vazio mais próximo: chanfro em duas passadas
  const D = new Float32Array(N); for (let i = 0; i < N; i++) D[i] = kind[i] === 1 ? 999 : 0;
  for (let y = 0; y < PH; y++) for (let x = 0; x < PW; x++) { const i = y * PW + x; if (!D[i]) continue; let m = D[i]; if (x) m = Math.min(m, D[i - 1] + 1); if (y) { m = Math.min(m, D[i - PW] + 1); if (x) m = Math.min(m, D[i - PW - 1] + 1.41); if (x < PW - 1) m = Math.min(m, D[i - PW + 1] + 1.41) } D[i] = m }
  for (let y = PH - 1; y >= 0; y--) for (let x = PW - 1; x >= 0; x--) { const i = y * PW + x; if (!D[i]) continue; let m = D[i]; if (x < PW - 1) m = Math.min(m, D[i + 1] + 1); if (y < PH - 1) { m = Math.min(m, D[i + PW] + 1); if (x < PW - 1) m = Math.min(m, D[i + PW + 1] + 1.41); if (x) m = Math.min(m, D[i + PW - 1] + 1.41) } D[i] = m }
  // perto d'água (para o musgo e a umidade)
  const wet = new Uint8Array(C * R);
  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) if (SP(c, r) === "water") for (let dy = -2; dy <= 2; dy++) for (let dx = -2; dx <= 2; dx++) { const x = c + dx, y = r + dy; if (x >= 0 && y >= 0 && x < C && y < R) wet[y * C + x] = 1 }
  const mul = new Uint8ClampedArray(N * 4), ov = new Uint8ClampedArray(N * 4);
  const put = (A, i, r, g_, b, a) => { A[i * 4] = r; A[i * 4 + 1] = g_; A[i * 4 + 2] = b; A[i * 4 + 3] = a };
  const CELL = 13;
  for (let y = 0; y < PH; y++) for (let x = 0; x < PW; x++) {
    const i = y * PW + x, k = kind[i];
    if (!k) { put(mul, i, 255, 255, 255, 255); continue }
    if (k === 1) {
      // lajes irregulares (Voronoi): junta mais escura e tom próprio de cada pedra
      const gx = Math.floor(x / CELL), gy = Math.floor(y / CELL); let d1 = 1e9, d2 = 1e9, s1 = 0;
      for (let j = -1; j <= 1; j++) for (let q = -1; q <= 1; q++) { const cx = gx + q, cy = gy + j, px = (cx + .15 + h2(cx, cy) * .7) * CELL, py = (cy + .15 + h2(cy + 91, cx - 37) * .7) * CELL, d = Math.hypot(x - px, y - py); if (d < d1) { d2 = d1; d1 = d; s1 = h2(cx * 7 + 3, cy * 5 - 11) } else if (d < d2) d2 = d }
      let v = .975 + s1 * .03;
      const seam = d2 - d1;
      if (seam < 1.1) v *= .965;
      const n = vn(x, y, 36) * .6 + vn(x + 311, y - 97, 10) * .4;
      v *= .94 + n * .08;
      const d = D[i]; if (d < 28) v *= 1 - .1 * Math.pow(1 - d / 28, 1.6);
      v = Math.round(Math.min(1, v) * 28) / 28;
      put(mul, i, v * 246 | 0, v * 250 | 0, v * 255 | 0, 255);
      // sujeira, umidade e musgo (por cima, com borda pontilhada)
      const cw = wet[(y >> 4) * C + (x >> 4)];
      const m = vn(x + 500, y + 40, 24) * .7 + vn(x - 80, y + 700, 7) * .3, mt = (cw ? .74 : d < 16 ? .8 : .95) - by(x, y) * .07;
      if (m > mt) { const t = m - mt; put(ov, i, t > .1 ? 74 : t > .05 ? 64 : 54, t > .1 ? 112 : t > .05 ? 98 : 84, t > .1 ? 104 : t > .05 ? 94 : 88, t > .1 ? 84 : 96) }
      else {
        const dd = vn(x + 900, y + 300, 44) * .75 + vn(x, y, 6) * .25;
        if (dd > .68 - by(x, y) * .06) put(ov, i, 64, 60, 74, 20);
        else if (h2(x * 3 + 1, y * 5 + 7) < .006) { const lt = h2(x, y + 1) < .5; put(ov, i, lt ? 150 : 40, lt ? 150 : 40, lt ? 176 : 54, 150) }
      }
    } else {
      // parede: escorridos verticais de umidade e base encardida
      const s = vn(x * 1.0, y * .12, 5) * .65 + vn(x, y, 3) * .35, base = (y & 15) > 11 && kind[Math.min(N - 1, i + PW * (16 - (y & 15)))] === 1;
      let v = .86 + s * .16; if (base) v *= .86;
      v = Math.round(Math.min(1, v) * 24) / 24;
      put(mul, i, v * 248 | 0, v * 250 | 0, v * 255 | 0, 255);
      const drip = vn(x, 0, 7), top = kind[i - PW * 3] !== 2;
      if (drip > .76 && vn(x, y, 9) > .5 && !top) put(ov, i, 50, 92, 98, 40 + (drip - .76) * 260);
    }
  }
  const mk = (A) => { const cv = document.createElement("canvas"); cv.width = PW; cv.height = PH; cv.getContext("2d").putImageData(new ImageData(A, PW, PH), 0, 0); return cv };
  const big = (cv) => { g.save(); g.imageSmoothingEnabled = !1; g.drawImage(cv, 0, 0, PW, PH, 0, 0, PW * 2, PH * 2); g.restore() };
  g.save(); g.globalCompositeOperation = "multiply"; big(mk(mul)); g.restore();
  big(mk(ov));
  // detalhes desenhados à mão: teias nos cantos, ossos, crânios, cacos e poças rasas
  const art = document.createElement("canvas"); art.width = PW; art.height = PH; const a = art.getContext("2d");
  const P = (x, y, col, w = 1, h = 1) => { a.fillStyle = col; a.fillRect(x | 0, y | 0, w, h) };
  const free = (x, y) => { const c = x >> 4, r = y >> 4; return kind[(y | 0) * PW + (x | 0)] === 1 && !keep.has(c + "," + r) };
  const web = (x0, y0, sx, sz) => {
    const col = "rgba(214,218,232,.42)";
    for (let k = 0; k < 4; k++) { const ang = (k / 3) * Math.PI / 2; for (let t = 0; t < sz; t++) P(x0 + sx * Math.cos(ang) * t, y0 + Math.sin(ang) * t, col) }
    for (let ring = 4; ring < sz; ring += 4) for (let t = 0; t <= 12; t++) { const ang = t / 12 * Math.PI / 2, rr = ring + Math.sin(t * 1.7) * .8; P(x0 + sx * Math.cos(ang) * rr, y0 + Math.sin(ang) * rr, "rgba(214,218,232,.3)") }
  };
  for (const rm of rooms) {
    const q = rm.rect; if (!q) continue;
    // primeira fileira de piso logo abaixo da parede de cima, nos dois cantos
    const yTop = (q.y) * 16, xl = q.x * 16, xr = (q.x + q.w) * 16 - 1;
    if (rnd() < .8 && kind[(yTop + 2) * PW + xl + 2] === 1) web(xl, yTop, 1, 12 + (rnd() * 8 | 0));
    if (rnd() < .8 && kind[(yTop + 2) * PW + xr - 2] === 1) web(xr, yTop, -1, 12 + (rnd() * 8 | 0));
    if (rm.boss) continue;
    // ossos e crânios espalhados
    for (let n = 0, t = 0; n < 2 + (rnd() * 3 | 0) && t < 60; t++) {
      const x = (q.x + 1 + rnd() * (q.w - 2)) * 16 | 0, y = (q.y + 1 + rnd() * (q.h - 2)) * 16 | 0;
      if (!free(x, y) || !free(x + 10, y + 6)) continue; n++;
      if (rnd() < .4) { // crânio
        P(x + 1, y, "#cfc9b8", 5, 1); P(x, y + 1, "#e4dfcf", 7, 3); P(x + 1, y + 4, "#bdb6a3", 5, 1); P(x + 2, y + 5, "#a8a08c", 3, 1);
        P(x + 1, y + 2, "#3a3446", 2, 1); P(x + 4, y + 2, "#3a3446", 2, 1); P(x + 3, y + 3, "#5a5262"); P(x, y + 4, "rgba(20,16,30,.35)", 7, 2);
      } else { // osso solto
        const L = 6 + (rnd() * 4 | 0), d = rnd() < .5;
        for (let s = 0; s < L; s++) P(x + s, y + (d ? s >> 2 : 0) + 1, "#d8d2c2");
        P(x - 1, y, "#e8e3d4", 2, 3); P(x + L - 1, y + (d ? (L - 1) >> 2 : 0), "#e8e3d4", 2, 3);
        for (let s = 0; s < L; s++) P(x + s, y + (d ? s >> 2 : 0) + 2, "rgba(20,16,30,.3)");
      }
    }
    // cacos de pedra e lascas
    for (let n = 0; n < 6; n++) { const x = (q.x + rnd() * q.w) * 16 | 0, y = (q.y + rnd() * q.h) * 16 | 0; if (!free(x, y)) continue; P(x, y, "#8a8aa6", 2, 1); P(x, y + 1, "#5c5c78", 2, 1); P(x + 2, y + 1, "rgba(20,16,30,.3)") }
    // poça rasa num canto úmido de algumas salas
    if (!1) {
      for (let t = 0; t < 30; t++) {
        const cx = (q.x + 1.5 + rnd() * (q.w - 3)) * 16, cy = (q.y + 1.5 + rnd() * (q.h - 3)) * 16, rx = 9 + rnd() * 9, ry = 4 + rnd() * 4;
        let ok = !0; for (let yy = -ry; yy <= ry && ok; yy += 2) for (let xx = -rx; xx <= rx; xx += 2) if (!free(cx + xx, cy + yy)) { ok = !1; break }
        if (!ok) continue;
        const lob = [[0, 0, rx, ry], [rx * .55, ry * .4, rx * .5, ry * .7], [-rx * .5, -ry * .3, rx * .45, ry * .6]];
        const inP = (x, y) => lob.some(([ox, oy, a1, b1]) => ((x - ox) / a1) ** 2 + ((y - oy) / b1) ** 2 < 1);
        for (let yy = -ry * 2; yy <= ry * 2; yy++) for (let xx = -rx * 2; xx <= rx * 2; xx++) {
          if (!inP(xx, yy)) continue;
          const edge = !inP(xx, yy - 1), edgeB = !inP(xx, yy + 1);
          P(cx + xx, cy + yy, edge ? "rgba(150,176,206,.55)" : edgeB ? "rgba(26,30,46,.35)" : "rgba(44,58,84,.42)");
        }
        P(cx - rx * .3, cy - 1, "rgba(200,225,245,.5)", 3, 1);
        break;
      }
    }
  }
  big(art);
}

/* ─── templo alagado (p216.418): o vazio em volta das salas virou canal ───
   Pinta o mapa em pixels da arte (1 = 2 do jogo) e copia ampliado. Cada quadradinho é:
     piso · parede de cima (3 fileiras + passadiço) · barranco de tijolo embaixo de piso (2 fileiras, com arcos e bueiros)
     · represa (passadiço + 2 fileiras) entre os canais de cima e de baixo · água, que escurece longe das salas.
   Por sala, em extra: queda [[coluna, largura]] = cascata na parede de cima; fundo/grade [[x, y, w, h]] = piso rebaixado e
   grade de ferro; cristal [[coluna, linha, cor]]. A represa fica em __TP_REPRESA. */
const __TP_REPRESA = { y: 21, faixas: [[0, 26], [30, 47], [51, 61], [80, 83]], quedas: [[16, 4], [35, 4], [55, 4], [81, 2]] };
function __tpPinta(o) {
  const { g, src, M, C, R, F, SP, W, fc, DH, rooms, level, rnd, pick, special } = o, PW = C * 16, PH = R * 16;
  const cv = document.createElement("canvas"); cv.width = PW; cv.height = PH; const a = cv.getContext("2d"); a.imageSmoothingEnabled = !1;
  const WF = M.sheets.walls_floor, CR = M.sheets.decorative_cracks_floor, CK = M.sheets.decorative_cracks_walls, CRK = M.cracks || {};
  const t = (i, c, r, x = 0, y = 0, sx = 0, sy = 0, w = 16, h = 16) => a.drawImage(src, WF[0] + i % 13 * 16 + sx, WF[1] + (i / 13 | 0) * 16 + sy, w, h, c * 16 + x, r * 16 + y, w, h);
  const px = (x, y, w, h, k) => { a.fillStyle = k; a.fillRect(x, y, w, h) };
  const tj = (i, c, r, ch = .22) => { const v = CRK[i]; if (v && CK && rnd() < ch) { const k = pick(v); a.drawImage(src, CK[0] + k % 8 * 16, CK[1] + (k / 8 | 0) * 16, 16, 16, c * 16, r * 16, 16, 16) } else t(i, c, r) };
  const dentro = (c, r) => c >= 0 && r >= 0 && c < C && r < R, plat = (c, r) => SP(c, r) === "plat", poca = (c, r) => SP(c, r) === "water", chao = (c, r) => F(c, r) || plat(c, r), terra = (c, r) => chao(c, r) || poca(c, r);
  // ── que quadradinho é o quê
  const K = new Uint8Array(C * R), k = (c, r) => dentro(c, r) ? K[r * C + c] : 0;      // 1 parede de cima, 2 passadiço, 3 barranco (1ª), 4 barranco (2ª), 5/6 represa (faces), 9 canal
  const vaz = (c, r) => dentro(c, r) && W(c, r) && !K[r * C + c];
  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) if (fc(c, r)) K[r * C + c] = 1;
  for (let r = 1; r < R; r++) for (let c = 0; c < C; c++) { if (vaz(c, r) && terra(c, r - 1)) K[r * C + c] = 3 }
  for (let r = 1; r < R; r++) for (let c = 0; c < C; c++) { if (vaz(c, r) && k(c, r - 1) === 3) K[r * C + c] = 4 }
  for (let r = 0; r < R - 1; r++) for (let c = 0; c < C; c++) if (vaz(c, r) && k(c, r + 1) === 1) K[r * C + c] = 2;
  const RP = __TP_REPRESA, naRep = c => RP.faixas.some(([x, y]) => c >= x && c <= y);
  for (let c = 0; c < C; c++) if (naRep(c)) { if (vaz(c, RP.y)) K[RP.y * C + c] = 2; for (const d of [1, 2]) if (vaz(c, RP.y + d)) K[(RP.y + d) * C + c] = 4 + d }
  for (const v of DH) { const [c, r] = v.split(",").map(Number); K[(r - 3) * C + c] = 1; K[(r - 4) * C + c] = 2 }      // a verga da porta fica uma fileira abaixo: completa a parede até a altura das vizinhas
  for (let i = 0; i < K.length; i++) if (!K[i] && W(i % C, i / C | 0)) K[i] = 9;
  const agua = (c, r) => poca(c, r) || k(c, r) === 9 || !dentro(c, r), tij = (c, r) => { const q = k(c, r); return q === 1 || q >= 3 && q <= 6 };
  // distância (em quadradinhos) até a construção mais perto: o canal some no escuro
  const D = new Float32Array(C * R).fill(99); for (let i = 0; i < D.length; i++) if (K[i] !== 9) D[i] = 0;
  for (let n = 0; n < 2; n++) { for (let i = 0; i < D.length; i++) { const c = i % C; if (c) D[i] = Math.min(D[i], D[i - 1] + 1); if (i >= C) { D[i] = Math.min(D[i], D[i - C] + 1); c && (D[i] = Math.min(D[i], D[i - C - 1] + 1.4)); c < C - 1 && (D[i] = Math.min(D[i], D[i - C + 1] + 1.4)) } }
    for (let i = D.length - 1; i >= 0; i--) { const c = i % C; if (c < C - 1) D[i] = Math.min(D[i], D[i + 1] + 1); if (i < D.length - C) { D[i] = Math.min(D[i], D[i + C] + 1); c < C - 1 && (D[i] = Math.min(D[i], D[i + C + 1] + 1.4)); c && (D[i] = Math.min(D[i], D[i + C - 1] + 1.4)) } } }
  const AG = "rgb(39,92,134)", AF = "rgb(33,79,120)", AC = "rgb(52,112,156)", LN = "rgb(92,204,224)", LN2 = "rgb(58,140,182)", NO = "rgb(29,28,43)";
  px(0, 0, PW, PH, AG);
  // ── água: remansos mais fundos e riscos claros
  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) { if (!agua(c, r)) continue; const X = c * 16, Y = r * 16;
    if (rnd() < .5) { const w = 7 + (rnd() * 12 | 0), y = Y + (rnd() * 14 | 0), x = X + (rnd() * 8 | 0); px(x, y, w, 1, AF); px(x + 2, y + 1, w - 5, 1, AF) }
    if (rnd() < .2) { const w = 4 + (rnd() * 9 | 0), y = Y + (rnd() * 14 | 0), x = X + (rnd() * 8 | 0); px(x, y, w, 1, AC); px(x + 3, y + 1, Math.max(2, w - 5), 1, AC) } }
  // ── tijolo: parede de cima, barrancos e represa
  const quedas = [], naQ = (c, r) => quedas.some(q => c >= q.c && c < q.c + q.w && r >= q.r0 && r <= q.r1);
  for (const rm of rooms) for (const [c, w] of rm.queda || []) quedas.push(k(c, rm.rect.y - 5) === 9 && k(c + w - 1, rm.rect.y - 5) === 9 ? { c, w, r0: rm.rect.y - 4, r1: rm.rect.y - 1, sala: 1 } : { c, w: 2, r0: rm.rect.y - 1, r1: rm.rect.y - 1, tunel: 1 });
  for (const [c, w] of RP.quedas) { let ok = !0; for (let x = c; x < c + w; x++) if (k(x, RP.y - 1) !== 9 || k(x, RP.y) !== 2) ok = !1; ok ? quedas.push({ c, w, r0: RP.y, r1: RP.y + 2 }) : console.warn("[templo] cascata sem água acima", c) }
  for (let r = 1; r < R; r++) for (let c = 0; c < C; c++) if (k(c, r) === 3 && poca(c, r - 1) && !poca(c - 1, r - 1)) { let w = 1; while (poca(c + w, r - 1)) w++; quedas.push({ c, w, r0: r, r1: r + 1, borda: 1 }) }
  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) {
    const q = k(c, r); if (!tij(c, r)) continue; const l = !tij(c - 1, r) && k(c - 1, r) !== 2, d = !tij(c + 1, r) && k(c + 1, r) !== 2; if (chao(c - 1, r) || chao(c + 1, r)) { t(79, c, r); agua(c, r + 1) && px(c * 16, r * 16 + 11, 16, 5, AG) }
    const pe = !tij(c, r + 1), b = pe ? 52 : 39;
    if (q === 1 && F(c - 1, r) && F(c + 1, r)) { t(79, c, r); t(k(c, r - 1) === 1 || !F(c, r - 1) && W(c, r - 1) ? 184 : 158, c, r); if (F(c, r - 1)) t(158, c, r); continue }
    tj(b + (l && d ? 1 : l ? 0 : d ? 2 : 1), c, r) }
  // pilares de 2x2 e colunas dentro das salas: par de colunas do pacote sobre o piso
  for (const rm of rooms) for (const w of rm.walls || []) { if (w.water || w.plat || w.doorHead) continue;
    for (let y = 0; y < w.h; y++) for (let x = 0; x < w.w; x++) { const c = w.x + x, r = w.y + y; t(79, c, r); if (w.w === 1) t(y === 0 ? 158 : y === w.h - 1 ? 197 : 184, c, r); else t((y === 0 ? 161 : y === w.h - 1 ? 187 : 174) + Math.min(x, 1), c, r) }
    if (w.w === 1 && w.h >= 2) { const r = w.y + w.h - 1; t(79, w.x, r); t(184, w.x, r); for (let y = 0; y < w.h; y++) { t(79, w.x, w.y + y); t(171, w.x, w.y + y) } t(158, w.x, w.y - 1); t(184, w.x, r); px(w.x * 16 + 3, r * 16 + 14, 10, 2, "rgba(20,16,34,.6)") } }
  // verga das portas laterais
  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) if (DH.has(c + "," + r)) { const X = c * 16, Y = r * 16; for (const d of [3, 2, 1, 0]) if (k(c, r - d) === 1) { t(d ? 40 : 53, c, r - d); px(X, Y - d * 16, 1, 16, NO); px(X + 15, Y - d * 16, 1, 16, NO) }
    px(X + 2, Y + 12, 12, 4, "rgb(24,22,36)"); for (const [x, y] of [[2, 9], [5, 7], [8, 7], [11, 7]]) { px(X + x, Y + y, 3, 12 - y, "rgb(96,94,124)"); px(X + x, Y + y, 3, 1, "rgb(150,150,186)"); px(X + x + 2, Y + y, 1, 12 - y, NO) } }
  // ── passadiço: faixa de piso com borda clara dos dois lados
  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) { if (k(c, r) !== 2) continue; const viz = (x) => k(x, r) === 2 || chao(x, r) || tij(x, r), l = !viz(c - 1), d = !viz(c + 1);
    const cima = l ? 65 : d ? 67 : 66, baixo = l ? 91 : d ? 93 : 92; t(cima, c, r, 0, 0, 0, 0, 16, 8); t(baixo, c, r, 0, 8, 0, 8, 16, 8) }
  // ── piso com as bordas e cantos do pacote
  const FRC = (() => { const n = (x, y) => Array.from({ length: y - x + 1 }, (_, i) => x + i); return { 65: [...n(24, 27), ...n(32, 35)], 66: n(0, 3), 67: [...n(28, 31), ...n(36, 39)], 78: n(8, 11), 80: n(12, 15) } })();
  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) {
    if (!chao(c, r)) continue; const p = plat(c, r), ab = (x, y) => p ? !plat(x, y) : agua(x, y) || k(x, y) >= 3 && k(x, y) <= 6;
    const u = ab(c, r - 1), b = ab(c, r + 1), l = ab(c - 1, r), d = ab(c + 1, r); let i = 79;
    if (u && l) i = 65; else if (u && d) i = 67; else if (b && l) i = 91; else if (b && d) i = 93; else if (u) i = 66; else if (b) i = 92; else if (l) i = 78; else if (d) i = 80;
    else if (ab(c + 1, r + 1)) i = 68; else if (ab(c - 1, r + 1)) i = 70; else if (ab(c + 1, r - 1)) i = 94; else if (ab(c - 1, r - 1)) i = 96;
    const v = FRC[i]; if (v && CR && rnd() < .2) { const q = pick(v); a.drawImage(src, CR[0] + q % 8 * 16, CR[1] + (q / 8 | 0) * 16, 16, 16, c * 16, r * 16, 16, 16) } else t(i, c, r);
    // faixas finas (largura 1): completa a borda do outro lado
    if (l && d) t(u ? 67 : b ? 93 : 80, c, r, 8, 0, 8, 0, 8, 16); if (u && b) t(l ? 91 : d ? 93 : 92, c, r, 0, 8, 0, 8, 16, 8);
    if (i === 79 && rnd() < .07) t(pick([284, 285, 297, 298]), c, r) }
  // piso rebaixado: painel escuro de cantos redondos
  for (const rm of rooms) for (const [x, y, w, h] of rm.fundo || []) for (let r = y; r < y + h; r++) for (let c = x; c < x + w; c++) { if (!F(c, r)) continue; const L = c === x || !F(c - 1, r), Q = c === x + w - 1 || !F(c + 1, r), U = r === y || !F(c, r - 1), B = r === y + h - 1 || !F(c, r + 1); t(79, c, r); t((U ? 117 : B ? 143 : 130) + (L ? 0 : Q ? 2 : 1), c, r); if (!L && !Q && !U && !B && rnd() < .16) t(pick([273, 274, 286, 287]), c, r) }
  // ── água encostada: beirada de tijolo embaixo do piso, sombra e linha d'água
  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) { if (!agua(c, r)) continue; const X = c * 16, Y = r * 16, n = !agua(c, r - 1), s = !agua(c, r + 1), w = !agua(c - 1, r), e = !agua(c + 1, r); let y0 = 0;
    if (n) { if (chao(c, r - 1)) { const L = !chao(c - 1, r - 1), Q = !chao(c + 1, r - 1); t(104 + (L ? 0 : Q ? 2 : 1), c, r, 0, 0, 0, 3, 16, 10); y0 = 10 } px(X, Y + y0, 16, 1, LN); px(X, Y + y0 + 1, 16, 2, AF); px(X, Y + y0 + 3, 16, 1, LN2); if (y0 < 8) { px(X, Y + 5, 16, 3, AF); rnd() < .5 && px(X + (rnd() * 8 | 0), Y + 7, 7, 1, LN2) } }
    if (w) px(X, Y + y0, 1, 16 - y0, LN), px(X + 1, Y + y0, 1, 16 - y0, LN2); if (e) px(X + 15, Y + y0, 1, 16 - y0, LN), px(X + 14, Y + y0, 1, 16 - y0, LN2); if (s) px(X, Y + 15, 16, 1, LN2);
    if (!n && !w && !agua(c - 1, r - 1)) px(X, Y, 2, 1, LN); if (!n && !e && !agua(c + 1, r - 1)) px(X + 14, Y, 2, 1, LN) }
  // ── arcos por onde o canal passa embaixo das passarelas, bueiros e correntes
  const oc = new Set(), livre = (c, r) => !naQ(c, r) && !oc.has(c + "," + r), fios = [], niches = [];
  const portas = new Set((level.doors || []).flatMap(d => [0, 1, 2, 3].flatMap(i => [-1, 0, 1].map(x => (d.col + x) + "," + (d.row - i)))));
  const corr = (level.corridors || []).filter(q => q.w > q.h);
  const arco = (c, r, i) => { for (const [x, y] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { px((c + x) * 16, (r + y) * 16, 16, 16, "rgb(17,20,34)"); oc.add((c + x) + "," + (r + y)) } if (i === 250) { px(c * 16 + 6, (r + 1) * 16 + 6, 20, 10, AF); px(c * 16 + 6, (r + 1) * 16 + 6, 20, 1, LN2); px(c * 16 + 10, (r + 1) * 16 + 10, 9, 1, AC) } for (const [x, y, d] of [[0, 0, 0], [1, 0, 1], [0, 1, 13], [1, 1, 14]]) t(i + d, c + x, r + y) };
  for (const q of corr) { const r = q.y + q.h; for (let c = q.x + 1; c + 1 < q.x + q.w; c += 3) if (k(c, r) === 3 && k(c + 1, r) === 3 && k(c, r + 1) === 4 && k(c + 1, r + 1) === 4 && livre(c, r) && livre(c + 1, r)) arco(c, r, 250) }
  const corrente = (x, y, n) => { for (let i = 0; i < n; i++) { px(x, y + i * 3, 2, 2, "rgb(120,124,168)"); px(x, y + i * 3 + 2, 1, 1, "rgb(66,66,98)"); px(x + 1, y + i * 3 + 1, 1, 1, "rgb(66,66,98)") } px(x - 1, y - 1, 4, 1, NO) };
  const varal = (x0, x1, y, f) => { for (let x = x0; x <= x1; x += 2) { const u = (x - x0) / (x1 - x0), Y = Math.round(y + f * 4 * u * (1 - u)), par = (x - x0) / 2 & 1; px(x, Y, 2, 2, par ? "rgb(126,130,174)" : "rgb(82,84,120)"); px(x, Y + 2, 2, 1, "rgba(16,14,28,.55)") } for (const x of [x0, x1]) { px(x - 1, y - 2, 4, 4, NO); px(x, y - 1, 2, 2, "rgb(168,172,210)") } };
  // enfeites por trecho de parede: vela no nicho, arco com grade, bueiro, correntes
  for (let r = 1; r < R; r++) { let ini = -1; for (let c = 0; c <= C; c++) { const q = k(c, r), ok = c < C && (q === 1 && fc(c, r) === 1 && k(c, r - 1) === 1 || q === 4 && k(c, r - 1) === 3 || q === 6) && !naQ(c, r) && !portas.has(c + "," + r) && !oc.has(c + "," + r);
    if (ok) { ini < 0 && (ini = c); continue } if (ini >= 0 && c - ini >= 3) { const alta = k(ini + 1, r) === 1, n = c - ini; let x = ini + (n % 4 >> 1), v = 0;
      for (; x + 1 < c; x += 2 + (rnd() < .45 ? 1 : 0)) { const s = rnd(), X = x * 16, Y = r * 16; v++;
        if (alta && (v % 3 === 1) && x + 1 < c) { for (const [a1, b1, d] of [[0, -1, 0], [1, -1, 1], [0, 0, 13], [1, 0, 14]]) t(282 + d, x + a1, r + b1); niches.push([(x + 1) * dt, r * dt + dt - 6]) }
        else if (s < .3) arco(x, r - 1, alta ? 278 : 278);
        else if (s < .52 && !alta) { px(X + 9, Y - 11, 14, 11, NO); px(X + 10, Y - 12, 12, 1, "rgb(120,118,154)"); px(X + 8, Y - 10, 1, 9, "rgb(120,118,154)"); px(X + 23, Y - 10, 1, 9, "rgb(120,118,154)"); px(X + 11, Y - 9, 10, 9, "rgb(17,20,34)"); fios.push([X + 12, Y - 4, 8, 20]) }
        else if (s < .78 && n >= 4) varal(X + 3, X + 27, Y - 10 + (rnd() * 4 | 0), 7 + (rnd() * 4 | 0)), corrente(X + 15, Y - 9, 5 + (rnd() * 3 | 0));
        else corrente(X + 6, Y - 13, 5 + (rnd() * 5 | 0)), corrente(X + 13, Y - 13, 3 + (rnd() * 4 | 0)) } } ini = -1 } }
  // ── grades de ferro no piso, com água lá embaixo
  for (const rm of rooms) for (const [x, y, w, h] of rm.grade || []) { let ok = !0; for (let r = y; r < y + h; r++) for (let c = x; c < x + w; c++) F(c, r) || (ok = !1); if (!ok) { console.warn("[templo] grade fora do piso", rm.id, x, y); continue }
    const X = x * 16, Y = y * 16, L = w * 16, H = h * 16; px(X, Y, L, H, "rgb(98,108,134)"); px(X + 1, Y + 1, L - 2, H - 2, NO); px(X + 2, Y + 2, L - 4, H - 4, "rgb(20,30,50)");
    for (let i = 0; i < w * h * 2; i++) px(X + 3 + (rnd() * (L - 12) | 0), Y + H * .3 + (rnd() * H * .6 | 0), 4 + (rnd() * 6 | 0), 1, rnd() < .4 ? LN2 : "rgb(36,80,118)");
    for (let i = 4; i < L - 2; i += 4) { px(X + i, Y + 2, 2, H - 4, "rgb(66,76,122)"); px(X + i, Y + 2, 1, H - 4, "rgb(98,112,166)") } for (let i = 4; i < H - 2; i += 4) { px(X + 2, Y + i, L - 4, 2, "rgb(58,66,108)"); px(X + 2, Y + i, L - 4, 1, "rgb(98,112,166)") } }
  // ── cristais
  const COR = [["#dff8ff", "#8fdcf0", "#4aa6cc", "#2c6894"], ["#ffffff", "#dfe4f2", "#a7aec8", "#6c7090"], ["#c4d8ff", "#7e9cec", "#4c62b8", "#303c7c"]], luzes = [];
  const caco = (x, y, h, w, inc, q) => { for (let i = 0; i < h; i++) { const u = i / h, l = Math.max(1, Math.round(w * Math.min(1, (1 - u) * 2.1))), X = Math.round(x + inc * i - l / 2), Y = y - i; px(X - 1, Y, l + 2, 1, NO); px(X, Y, l, 1, q[1]); px(X, Y, Math.max(1, l >> 1), 1, u > .72 ? q[0] : q[1]); l > 1 && px(X + l - (l >> 1), Y, l >> 1, 1, q[2]); l > 3 && px(X + l - 1, Y, 1, 1, q[3]) } px(Math.round(x + inc * h) - 1, y - h, 2, 1, NO) };
  const cristal = (c, r, n, gde = 1) => { const x = c * 16 + 8, y = r * 16 + 14, q = COR[n]; px(x - 8, y, 16, 1, "rgba(20,16,34,.5)"); px(x - 6, y + 1, 12, 1, "rgba(20,16,34,.35)"); const v = rnd(), e = v < .5 ? 1 : -1; gde *= .95 + rnd() * .4; caco(x - 4 * e, y, 8 * gde | 0, 3, -.5 * e, q); v > .3 && caco(x + 6 * e, y + 1, 6 * gde | 0, 3, .5 * e, q); caco(x + 3 * e, y, 11 * gde | 0, 4, .3 * e, q); caco(x - e, y + 1, 15 * gde | 0, 6, -.08 * e, q); luzes.push([x, y - 6, n]) };
  for (const rm of rooms) for (const [c, r, n] of rm.cristal || []) F(c, r) && cristal(c, r, n);
  // nos canais: pedras com cristal e braseiros nos passadiços
  const fogos = [], usado = []; for (let r = 2; r < R - 2; r++) for (let c = 2; c < C - 2; c++) { const longe = d => !usado.some(([x, y]) => Math.hypot(x - c, y - r) < d);
    if (k(c, r) === 9 && k(c, r - 1) !== 9 && k(c + 1, r) === 9 && !quedas.some(q => c >= q.c - 1 && c <= q.c + q.w && Math.abs(r - q.r1) < 3) && !fios.some(f => Math.abs((f[0] >> 4) - c) < 2 && Math.abs((f[1] >> 4) - r) < 3) && rnd() < .12 && longe(6)) { usado.push([c, r]); const X = c * 16, Y = r * 16; px(X + 1, Y + 12, 15, 5, "rgb(44,44,66)"); px(X + 2, Y + 11, 13, 2, "rgb(94,94,126)"); px(X, Y + 17, 17, 1, LN); cristal(c, r, rnd() * 3 | 0, 1.15) }
    if (k(c, r) === 2 && k(c - 1, r) === 2 && k(c + 1, r) === 2 && !quedas.some(q => c >= q.c - 1 && c <= q.c + q.w && r > q.r0 - 2 && r < q.r1 + 3)) { const lado = quedas.some(q => (c === q.c - 2 || c === q.c + q.w + 1) && r === q.r0); if (lado || rnd() < .05 && longe(7)) { usado.push([c, r]); fogos.push([c * dt + 16, r * dt + 26]) } } }
  // ── leito das cascatas (a água que cai é viva: __tpVivo)
  for (const q of quedas) if (q.tunel) { arco(q.c, q.r0 - 1, 250); px(q.c * 16 + 6, q.r0 * 16 + 1, 20, 15, "rgb(40,100,142)"); for (const [x, d] of [[0, 13], [1, 14]]) t(250 + d, q.c + x, q.r0) }
  for (const q of quedas) { if (q.tunel) continue; const X = q.c * 16, L = q.w * 16, y0 = q.r0 * 16 + (q.borda ? 0 : 5), y1 = (q.r1 + 1) * 16; px(X, y0, L, y1 - y0, "rgb(40,100,142)"); if (!q.borda) { px(X, q.r0 * 16, L, 5, AG); px(X - 2, q.r0 * 16, 2, 16, "rgb(120,118,154)"); px(X + L, q.r0 * 16, 2, 16, "rgb(120,118,154)") } else { px(X, q.r0 * 16 - 1, L, 2, AG) } px(X - 1, y0, 1, y1 - y0, NO); px(X + L, y0, 1, y1 - y0, NO) }
  // ── o canal escurece longe das salas (degraus pontilhados)
  { const I = a.getImageData(0, 0, PW, PH), d = I.data, BY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5], v = (c, r) => D[Math.min(R - 1, Math.max(0, r)) * C + Math.min(C - 1, Math.max(0, c))];
    for (let y = 0; y < PH; y++) for (let x = 0; x < PW; x++) { const c = x >> 4, r = y >> 4; const K0 = K[r * C + c]; if (K0 !== 9 && (K0 < 2 || x > 48 && x < PW - 48)) continue; const fx = (x - 8) / 16, fy = (y - 8) / 16, x0 = Math.floor(fx), y0 = Math.floor(fy), u = fx - x0, w = fy - y0, q = (v(x0, y0) * (1 - u) + v(x0 + 1, y0) * u) * (1 - w) + (v(x0, y0 + 1) * (1 - u) + v(x0 + 1, y0 + 1) * u) * w, bd = Math.min(x, y, PW - 1 - x, PH - 1 - y) / 16;
      let e = Math.max((q - 3.4) / 4.4, 1 - bd / 3); if (e <= 0) continue; e = Math.min(1, Math.floor(e * 9 + BY[(y & 3) * 4 + (x & 3)] / 16) / 9); const i = (y * PW + x) * 4; d[i] += (20 - d[i]) * e; d[i + 1] += (20 - d[i + 1]) * e; d[i + 2] += (33 - d[i + 2]) * e }
    a.putImageData(I, 0, 0) }
  // sombra ao pé das paredes de cima
  for (let r = 1; r < R; r++) for (let c = 0; c < C; c++) if (F(c, r) && k(c, r - 1) === 1) { px(c * 16, r * 16, 16, 2, "rgba(22,18,40,.42)"); px(c * 16, r * 16 + 2, 16, 2, "rgba(22,18,40,.26)"); px(c * 16, r * 16 + 4, 16, 2, "rgba(22,18,40,.12)") }
  g.drawImage(cv, 0, 0, PW, PH, 0, 0, PW * 2, PH * 2);
  // máscara da água para os reflexos (cenario-vivo.js), em meia resolução
  const mask = document.createElement("canvas"); mask.width = PW; mask.height = PH; const m = mask.getContext("2d"); m.fillStyle = "#fff";
  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) if (agua(c, r) && D[r * C + c] < 6) { const n = chao(c, r - 1) ? 11 : 1; m.fillRect(c * 16 + (agua(c - 1, r) ? 0 : 1), r * 16 + (agua(c, r - 1) ? 0 : n), 16 - (agua(c - 1, r) ? 0 : 1) - (agua(c + 1, r) ? 0 : 1), 16 - (agua(c, r - 1) ? 0 : n)) }
  const mar = []; for (let r = 1; r < R - 1; r++) for (let c = 1; c < C - 1; c++) if (k(c, r) === 9 && D[r * C + c] < 4) mar.push([c, r]);
  // lâminas: retângulos de água para a ondulação viva (a fileira encostada em piso ou parede começa mais embaixo)
  const lamina = [], viva = (c, r) => dentro(c, r) && agua(c, r) && D[r * C + c] < 4.6, topo = (c, r) => agua(c, r - 1) ? 0 : chao(c, r - 1) ? 12 : 4, feito = new Set();
  for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) { if (!viva(c, r) || feito.has(r * C + c)) continue; const tp = topo(c, r), ok = (x, y) => viva(x, y) && !feito.has(y * C + x) && topo(x, y) === (y === r ? tp : 0); let w = 1, h = 1; while (ok(c + w, r)) w++;
    for (; r + h < R; h++) { let t1 = !0; for (let x = c; x < c + w && t1; x++) t1 = ok(x, r + h); if (!t1) break } for (let y = r; y < r + h; y++) for (let x = c; x < c + w; x++) feito.add(y * C + x);
    const e = agua(c - 1, r) ? 0 : 2, d = agua(c + w, r) ? 0 : 2; lamina.push([c * 16 + e, r * 16 + tp, w * 16 - e - d, h * 16 - tp - (agua(c, r + h) ? 0 : 1)]) }
  return { lamina, niches, quedas, fios, luzes, fogos, mask, mar, tijolo: (c, r) => tij(c, r) ? 1 : 0, escuro: () => !1 };
}
/* parte viva: cascatas correndo, espuma, névoa fria, brilho dos cristais e braseiros dos passadiços */
function __tpVivo(S, pt) {
  const X = S.textures, mk = (key, w, h, f) => { if (X.exists(key)) return; const c = X.createCanvas(key, w, h); f(c.getContext()); c.refresh() };
  mk("tpw-queda", 32, 64, (x) => { x.fillStyle = "rgb(46,118,150)"; x.fillRect(0, 0, 32, 64); let s = 5; const n = () => (s = s * 16807 % 2147483647) / 2147483647;
    for (let i = 0; i < 74; i++) { const c = n(), X0 = n() * 32 | 0, Y = n() * 64 | 0, H = 6 + (n() * 18 | 0); x.fillStyle = c < .34 ? "rgb(36,94,126)" : c < .74 ? "rgb(66,150,176)" : c < .94 ? "rgb(104,196,210)" : "rgb(200,242,246)"; for (const d of [0, -64]) x.fillRect(X0, Y + d, 1, H) } });
  for (let f = 0; f < 4; f++) mk("tpw-esp" + f, 16, 9, (x) => { let s = 11 + f * 977; const n = () => (s = s * 16807 % 2147483647) / 2147483647; for (let i = 0; i < 16; i++) { const h = 1 + (n() * 3 | 0), q = n(); x.fillStyle = q < .4 ? "rgb(236,252,255)" : q < .75 ? "rgb(150,228,240)" : "rgb(92,190,214)"; x.fillRect(i, 3 - h + (n() * 3 | 0), 1, h + 1) } for (let i = 0; i < 5; i++) { x.fillStyle = i & 1 ? "rgba(150,228,240,.8)" : "rgba(92,190,214,.8)"; x.fillRect(n() * 13 | 0, 5 + (n() * 4 | 0), 3, 1) } });
  S.anims.exists("tpw-esp") || S.anims.create({ key: "tpw-esp", frames: [0, 1, 2, 3].map((f) => ({ key: "tpw-esp" + f })), frameRate: 9, repeat: -1 });
  // ondulação: 8 quadros de riscos que abrem e fecham, ladrilhados; vale em todas as qualidades
  for (let f = 0; f < 8; f++) mk("tpw-onda" + f, 96, 64, (x) => { let s = 29; const n = () => (s = s * 16807 % 2147483647) / 2147483647, risco = (X, Y, L, k) => { x.fillStyle = k; for (const d of [0, -96]) x.fillRect(X + d, Y & 63, L, 1) };
    for (let i = 0; i < 40; i++) { const X = n() * 96 | 0, Y = n() * 64 | 0, L0 = 5 + (n() * 13 | 0), fa = n() * 8, tom = n(), u = Math.sin((f + fa) / 8 * Math.PI * 2) * .5 + .5, L = Math.round(L0 * u); if (L < 2) continue; const a = X + (L0 - L >> 1);
      if (tom < .42) { risco(a, Y, L, "rgba(24,62,100,.75)"); risco(a + 2, Y + 1, Math.max(1, L - 4), "rgba(24,62,100,.55)") } else { risco(a, Y, L, "rgba(84,168,204,.8)"); L > 6 && risco(a + 2, Y - 1, L - 5, "rgba(84,168,204,.45)"); tom > .8 && L > 4 && risco(a + (L >> 1) - 1, Y, 3, "rgba(196,240,250,.95)") } } });
  const ondas = pt.lamina.map(([x, y, w, h]) => { const o = S.add.tileSprite(x * 2, y * 2, w * 2, h * 2, "tpw-onda0").setOrigin(0).setTileScale(2).setDepth(.951); o.__x0 = x; o.tilePositionY = y; o.tilePositionX = x; return o }); let oF = 0, oT = 0;
  const T = [], q2 = (window.__gfxQ?.() ?? 2) >= 2;
  const cai = (x, y, w, h, vel) => { const o = S.add.tileSprite(x * 2, y * 2, w * 2, h * 2, "tpw-queda").setOrigin(0).setTileScale(2).setDepth(.956); o.tilePositionX = x % 32; o.__v0 = vel; T.push(o);
    for (let i = 0; i < w; i += 16) { const L = Math.min(16, w - i), e = S.add.sprite((x + i) * 2, (y + h - 4) * 2, "tpw-esp0").setOrigin(0).setScale(L / 16 * 2, 2).setDepth(.957).play("tpw-esp"); e.anims.setProgress(Math.random()) } return o };
  for (const q of pt.quedas) { const tn = q.tunel ? 6 : 0, x = q.c * 16 + tn, w = q.w * 16 - tn * 2, y0 = q.r0 * 16 + (q.borda || q.tunel ? 1 : 5), y1 = (q.r1 + 1) * 16 + 2; cai(x, y0, w, y1 - y0, 44);
    S.add.rectangle(x * 2, y0 * 2, w * 2, 2, 0xc8f4fc, .75).setOrigin(0).setDepth(.957);
    if (q2 && X.exists("light")) { const n = S.add.image((x + w / 2) * 2, y1 * 2, "light").setTint(0x86d4ea).setBlendMode(j.BlendModes.ADD).setDepth(.958).setAlpha(.16).setDisplaySize(w * 3.4, 90); S.tweens.add({ targets: n, alpha: .08, duration: 1700 + Math.random() * 900, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" }) } }
  for (const [x, y, w, h] of pt.fios) cai(x, y, w, h, 38);
  const u = (t, d) => { const v = S.cameras.main.worldView; for (const o of T) if (o.x < v.right && o.x + o.displayWidth > v.x && o.y < v.bottom && o.y + o.displayHeight > v.y) o.tilePositionY -= o.__v0 * Math.min(50, d) / 1e3;
    oT += d; const novo = oT > 140; novo && (oT = 0, oF = (oF + 1) & 7); const der = Math.floor(t / 260);      // deriva de 1 pixel da arte por vez, igual em todas as lâminas
    for (const o of ondas) { if (o.x >= v.right || o.x + o.displayWidth <= v.x || o.y >= v.bottom || o.y + o.displayHeight <= v.y) continue; const k = "tpw-onda" + oF; o.texture.key !== k && o.setTexture(k); o.tilePositionX = o.__x0 - der } };
  S.events.on("update", u); S.events.once("shutdown", () => S.events.off("update", u));
  const TC = [0x7ad4f0, 0xc8d0f0, 0x7c98f0]; for (const [x, y, n] of pt.luzes) { const l = S.add.image(x * 2, y * 2, "light").setTint(TC[n]).setBlendMode(j.BlendModes.ADD).setDepth(.96).setAlpha(.26).setScale(.13); S.tweens.add({ targets: l, alpha: .12, duration: 1500 + Math.random() * 1400, yoyo: !0, repeat: -1 }) }
  // reflexos do pacote também nos canais de fora
  const AN = S.anims, TX = X.get("tpd-atlas"), M = S.cache.json.get("tpd-atlas"), WD = M?.wdet; if (WD) { const tem = new Set(pt.mar.map((v) => v.join())), us = new Set(); let n = 0;
    for (const [c, r] of pt.mar.slice().sort(() => Math.random() - .5)) { if (n >= 46) break; const gp = WD.groups[Math.random() * WD.groups.length | 0]; if (!gp.every(([a, b]) => tem.has((c + a) + "," + (r + b)) && tem.has((c + a) + "," + (r + b - 1)) && !us.has((c + a) + "," + (r + b)))) continue; n++;
      for (const [a, b, id] of gp) { us.add((c + a) + "," + (r + b)); const f = "wd-" + ((WD.anim[id] || [id])[0]); if (!TX.has(f)) continue; const s = S.add.sprite((c + a) * dt, (r + b) * dt, "tpd-atlas", f).setOrigin(0).setScale(2).setDepth(.955).setAlpha(.8); WD.anim[id] && AN.exists("wd-a-" + id) && s.play("wd-a-" + id) } } }
}

window.__dgTP = __TP;
