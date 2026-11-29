/* ══ Missão do navio do Capitão Scarps (p216.151+) — etapa 1: o navio em alto-mar ════════════════════════════════
   Fase própria dentro da cena Game (como as Cavernas Dorf): o herói da campanha com todas as habilidades.
   • __buildNavioLevel: grade de colisão do convés (proa à direita, popa elevada à esquerda, mastros, leme, grade
     do porão, canhões, carga) — ~5 telas de comprimento — e o mar em volta (bloqueado).
   • __navioBake: desenha o navio (tábuas, amurada, casco com vigias acesas, tombadilho, escada, grade, canhões,
     barris e caixotes) num canvas só, provisório até a arte do PixelLab.
   • Em volta: mar em camadas animadas (fundo escuro, ondas, cristas), espuma batendo no casco, esteira na popa,
     mastros com vergas, velas e cordame (altos, com profundidade), chuva, relâmpagos e balanço do navio.
   Entrada de teste: window.__navioNow("WARRIOR"). */
const NV_C = 160, NV_R = 114, NV_X0 = 22, NV_X1 = 140, NV_Y0 = 33, NV_Y1 = 45, NV_QD = 46, NV_ZOOM = 1.15;   // limites do convés (tiles)
const NV_MASTS = [[60, 39], [88, 39], [114, 39]];
/* interiores (na mesma fase, fora da vista do convés; a câmera fica presa dentro deles) */
const NV_IN = { c0: 30, c1: 118, r0: 84, r1: 95, gal: 104, cannons: [50, 62, 74, 86], ladder: [100, 93] };   // convés inferior
const NV_HO = { c0: 40, c1: 120, r0: 99, r1: 110, rift: [112, 104], scarps: [105, 105] };                      // porão
const NV_HATCH = [64, 42];
function __nvEdge(c) {   // bordas do convés (linhas, com fração) em cada coluna — a proa afina em curva até a ponta
  if (c < NV_X0 || c > NV_X1) return null;
  const tip = 124; if (c <= tip) return [NV_Y0, NV_Y1];
  const k = (c - tip) / (NV_X1 - tip), mid = (NV_Y0 + NV_Y1) / 2, h = (NV_Y1 - NV_Y0) / 2 * (1 - k * k * .92);
  return [mid - h, mid + h];
}
function __nvDeckRow(c) { const e = __nvEdge(c); return e && [Math.round(e[0]), Math.round(e[1])] }
function __buildNavioLevel(cfg = {}) {
  const C = NV_C, R = NV_R, grid = Array.from({ length: R }, () => new Array(C).fill(1));
  for (let c = 0; c < C; c++) { const rr = __nvDeckRow(c); if (!rr) continue; for (let r = rr[0] + 1; r < rr[1]; r++) grid[r][c] = 0 }
  const block = (c0, r0, w, h) => { for (let r = r0; r < r0 + h; r++) for (let c = c0; c < c0 + w; c++) if (grid[r]?.[c] !== undefined) grid[r][c] = 1 };
  // tombadilho (popa elevada): parapeito na borda, escada no meio
  for (let r = NV_Y0 + 1; r < NV_Y1; r++) if (r < 37 || r > 40) grid[r][NV_QD] = 1;
  block(30, 38, 1, 2);                                     // leme
  block(NV_X0 + 1, NV_Y0 + 1, 6, 3);                       // porta da cabine (parede do fundo)
  for (const [c, r] of NV_MASTS) block(c - 1, r - 1, 2, 2); // pés dos mastros
  block(86, 41, 5, 2);                                     // grade do porão (fechada)
  for (const c of [58, 70, 96, 106]) { block(c, NV_Y1 - 2, 3, 1); block(c, NV_Y0 + 1, 3, 1) }   // canhões
  const cargo = [[52, 34, 2, 2], [54, 36, 1, 1], [76, 42, 2, 2], [100, 34, 3, 2], [118, 42, 2, 2], [66, 34, 2, 1], [36, 42, 2, 2]];
  for (const q of cargo) block(...q);
  // convés inferior: paredes em volta, canhões na parede de cima (de frente para as portinholas), cozinha à direita
  for (let r = NV_IN.r0 + 1; r < NV_IN.r1; r++) for (let c = NV_IN.c0 + 1; c < NV_IN.c1; c++) grid[r][c] = 0;
  for (const c of NV_IN.cannons) block(c, NV_IN.r0 + 1, 3, 1);
  for (let r = NV_IN.r0 + 1; r < NV_IN.r1; r++) grid[r][NV_IN.gal] = 1;   // parede da cozinha (a porta abre quando o cozinheiro sai)
  block(40, NV_IN.r1 - 2, 4, 1); block(78, NV_IN.r1 - 2, 4, 1);            // beliches
  // porão
  for (let r = NV_HO.r0 + 1; r < NV_HO.r1; r++) for (let c = NV_HO.c0 + 1; c < NV_HO.c1; c++) grid[r][c] = 0;
  block(NV_HO.rift[0] - 1, NV_HO.rift[1] - 1, 3, 3);
  for (const [c, r] of [[52, 101], [53, 101], [70, 108], [84, 101], [92, 107]]) block(c, r, 1, 1);
  return {
    id: "navio", biome: "navio", name: "Corvo do Mar", depth: 1, seed: "navio_" + (cfg.seed || Date.now()), endless: !1, next: null,
    theme: Ls.navio, world: { cols: C, rows: R }, playerSpawn: { col: 74, row: 39 },
    rooms: [{ id: "nv_deck", name: "Corvo do Mar", roomType: "START", rect: { x: 2, y: 2, w: C - 4, h: R - 4 }, walls: [], enemies: [], decor: [], ambient: .5, exit: !1 }],
    corridors: [], doors: [], __organicGrid: grid, __nvCargo: cargo
  };
}
(function () {
  if (typeof Ls === "undefined") return;
  const base = Ls.dorf_cave || Ls.catacombs || Object.values(Ls)[0];
  Ls.navio = { ...base, id: "navio", name: "Corvo do Mar", ambient: .5, fogColor: 0x0a1424, fogDensity: .004, music: base.music,
    palette: { floor: 0x6b4a2c, wall: 0x3a2616, accent: 0xffb050, light: 0xffc870 }, lightPreset: { color: 0xffc070, radius: 170, intensity: .95 } };
  try { if (typeof ud !== "undefined") ud.navio = "Corvo do Mar"; if (typeof Ns !== "undefined") Ns["biome.navio"] = "Corvo do Mar"; if (typeof _s !== "undefined") _s["biome.navio"] = "The Sea Raven" } catch (e) {}
})();
/* ── desenho do navio (provisório até o PixelLab, no estilo das referências do Rafael) ──
   Paleta quente: tábuas alaranjadas com contorno escuro e brilho em cima, ferro cinza com rebites, cordas douradas,
   janelas com luz âmbar. O convés e a amurada do fundo ficam num canvas no chão; a amurada da frente e o casco num
   canvas à frente do herói; barris, caixotes, baú, sacos, canhões e balas são peças com profundidade pela base. */
const NVP = { pl: [176, 106, 53], plL: [207, 138, 75], plD: [90, 46, 20], plS: [138, 79, 38], rl: [139, 74, 34], rlL: [192, 122, 62], ol: [58, 26, 10],
  ir: [111, 116, 128], irL: [185, 190, 200], irD: [59, 63, 72], hu: [107, 58, 30], huL: [140, 80, 42], huD: [46, 23, 10], rp: [201, 154, 90], rpL: [232, 192, 124], rpD: [122, 83, 38],
  win: [255, 194, 90], winD: [255, 150, 46], red: [176, 35, 42], redD: [122, 20, 24], bone: [240, 230, 208] };
const __c = (a, k = 0) => `rgb(${Math.max(0, Math.min(255, a[0] + k)) | 0},${Math.max(0, Math.min(255, a[1] + k * .7)) | 0},${Math.max(0, Math.min(255, a[2] + k * .45)) | 0})`;
function __nvProps(S) {   // texturas das peças (uma vez)
  if (S.textures.exists("nv-barrel2")) return;
  const mk = (k, w, h, f) => { const t = S.textures.createCanvas(k, w, h), g = t.getContext(); g.imageSmoothingEnabled = !1; f(g, w, h); t.refresh() };
  const R = (g, col, x, y, w, h) => { g.fillStyle = typeof col === "string" ? col : __c(col); g.fillRect(x, y, w, h) };
  mk("nv-barrel2", 34, 44, g => { R(g, NVP.ol, 3, 2, 28, 41); R(g, NVP.rl, 4, 3, 26, 39); R(g, NVP.rlL, 7, 3, 6, 39); R(g, [110, 58, 26], 22, 3, 6, 39); for (const y of [7, 20, 33]) { R(g, NVP.irD, 3, y, 28, 4); R(g, NVP.irL, 4, y, 26, 1) } R(g, [90, 48, 22], 6, 0, 22, 4); R(g, NVP.ol, 5, 0, 24, 1); R(g, [70, 36, 16], 8, 1, 18, 2) });
  mk("nv-crate2", 44, 42, g => { R(g, NVP.ol, 0, 0, 44, 42); R(g, NVP.pl, 2, 2, 40, 38); R(g, NVP.plL, 2, 2, 40, 3); for (const x of [2, 38]) R(g, NVP.plD, x, 2, 4, 38); for (const y of [2, 36]) R(g, NVP.plD, 2, y, 40, 4); g.strokeStyle = __c(NVP.plD); g.lineWidth = 4; g.beginPath(); g.moveTo(6, 6); g.lineTo(38, 36); g.stroke(); R(g, NVP.irL, 4, 4, 3, 3); R(g, NVP.irL, 37, 4, 3, 3); R(g, NVP.irL, 4, 35, 3, 3); R(g, NVP.irL, 37, 35, 3, 3) });
  mk("nv-chest2", 52, 40, g => { R(g, NVP.ol, 2, 8, 48, 31); R(g, NVP.rl, 3, 9, 46, 29); R(g, NVP.rlL, 3, 9, 46, 3); g.fillStyle = __c(NVP.ol); g.beginPath(); g.ellipse(26, 10, 24, 9, 0, Math.PI, 0); g.fill(); g.fillStyle = __c(NVP.rlL); g.beginPath(); g.ellipse(26, 10, 22, 7, 0, Math.PI, 0); g.fill();
    for (const x of [8, 40]) { R(g, NVP.irD, x, 3, 5, 36); R(g, NVP.irL, x, 3, 1, 36) } R(g, NVP.irD, 3, 20, 46, 4); R(g, [214, 168, 60], 22, 18, 8, 10); R(g, NVP.ol, 25, 23, 2, 4) });
  mk("nv-sacks", 44, 32, g => { const sack = (x, y, w, h) => { g.fillStyle = __c(NVP.ol); g.beginPath(); g.ellipse(x, y, w / 2 + 1, h / 2 + 1, 0, 0, 6.28); g.fill(); g.fillStyle = "rgb(196,160,112)"; g.beginPath(); g.ellipse(x, y, w / 2, h / 2, 0, 0, 6.28); g.fill(); g.fillStyle = "rgb(222,192,146)"; g.fillRect(x - w / 4, y - h / 3, w / 3, 3); g.fillStyle = "rgb(140,108,70)"; g.fillRect(x - 3, y - h / 2 - 3, 6, 5) }; sack(13, 19, 22, 24); sack(31, 21, 22, 20) });
  mk("nv-balls", 34, 26, g => { const b = (x, y) => { g.fillStyle = "rgb(20,20,26)"; g.beginPath(); g.arc(x, y, 6.5, 0, 6.28); g.fill(); g.fillStyle = "rgb(44,44,54)"; g.beginPath(); g.arc(x, y, 5.5, 0, 6.28); g.fill(); g.fillStyle = "rgb(110,110,124)"; g.fillRect(x - 3, y - 4, 2, 2) }; for (const [x, y] of [[7, 19], [17, 19], [27, 19], [12, 11], [22, 11], [17, 4]]) b(x, y) });
  mk("nv-cannon2", 76, 46, g => { R(g, NVP.ol, 8, 22, 46, 18); R(g, NVP.rl, 9, 23, 44, 16); R(g, NVP.rlL, 9, 23, 44, 3); for (const x of [14, 44]) { g.fillStyle = __c(NVP.ol); g.beginPath(); g.arc(x, 39, 7, 0, 6.28); g.fill(); g.fillStyle = __c(NVP.rlL); g.beginPath(); g.arc(x, 39, 5, 0, 6.28); g.fill(); R(g, NVP.irD, x - 1, 37, 3, 3) }
    R(g, "rgb(24,24,30)", 14, 8, 58, 16); R(g, "rgb(58,60,70)", 16, 9, 54, 13); R(g, "rgb(118,122,134)", 18, 10, 50, 3); R(g, "rgb(24,24,30)", 66, 6, 10, 20); R(g, "rgb(70,72,82)", 67, 7, 8, 4); R(g, "rgb(10,10,12)", 72, 11, 4, 10); for (const x of [26, 44]) R(g, "rgb(34,34,40)", x, 8, 4, 16) });
  mk("nv-coil", 34, 22, g => { for (let k = 0; k < 3; k++) { g.strokeStyle = __c(k % 2 ? NVP.rpL : NVP.rp); g.lineWidth = 4; g.beginPath(); g.ellipse(17, 11, 14 - k * 4, 8 - k * 2.4, 0, 0, 6.28); g.stroke() } g.strokeStyle = __c(NVP.rpD); g.lineWidth = 1; g.beginPath(); g.ellipse(17, 11, 16, 10, 0, 0, 6.28); g.stroke() });
  mk("nv-banner", 46, 76, g => { R(g, NVP.ol, 0, 0, 46, 6); R(g, NVP.rl, 1, 1, 44, 4); g.fillStyle = __c(NVP.redD); g.beginPath(); g.moveTo(4, 6); g.lineTo(42, 6); g.lineTo(42, 66); g.lineTo(32, 58); g.lineTo(23, 68); g.lineTo(14, 58); g.lineTo(4, 66); g.closePath(); g.fill();
    g.fillStyle = __c(NVP.red); g.beginPath(); g.moveTo(6, 6); g.lineTo(40, 6); g.lineTo(40, 62); g.lineTo(32, 55); g.lineTo(23, 64); g.lineTo(14, 55); g.lineTo(6, 62); g.closePath(); g.fill();
    g.fillStyle = __c(NVP.bone); g.beginPath(); g.arc(23, 24, 8, 0, 6.28); g.fill(); g.fillRect(19, 29, 8, 6); g.fillStyle = __c(NVP.redD); g.fillRect(19, 22, 3, 4); g.fillRect(25, 22, 3, 4); g.fillRect(22, 28, 2, 2);
    g.strokeStyle = __c(NVP.bone); g.lineWidth = 3; g.beginPath(); g.moveTo(12, 38); g.lineTo(34, 50); g.moveTo(34, 38); g.lineTo(12, 50); g.stroke() });
}
function __navioBake(B) {
  const S = B.scene; if (!B.level?.__organicGrid) return !1;
  for (let r = 0; r < B.rows; r++) for (let c = 0; c < B.cols; c++) B.grid[r][c] = B.level.__organicGrid[r]?.[c] ?? 1;
  const T = typeof dt !== "undefined" ? dt : 32, ox = (NV_X0 - 4) * T, oy = (NV_Y0 - 6) * T, W = (NV_X1 - NV_X0 + 10) * T, H = (NV_Y1 - NV_Y0 + 8) * T;
  const key = "nvb-" + Date.now(), tx = S.textures.createCanvas(key, W, H), g = tx.getContext(); g.imageSmoothingEnabled = !1;
  let sd = 1234567; const rnd = () => (sd = sd * 1664525 + 1013904223 >>> 0) / 4294967296;
  const X = c => c * T - ox, Y = r => r * T - oy, R = (col, x, y, w, h) => { g.fillStyle = typeof col === "string" ? col : __c(col); g.fillRect(x, y, w, h) };
  const E = c => __nvEdge(Math.min(NV_X1, Math.max(NV_X0, c))), STEP = .25;
  const deckPath = () => { g.beginPath(); for (let c = NV_X0; c <= NV_X1; c += STEP) { const rr = E(c); g.lineTo(X(c), Y(rr[0])) } for (let c = NV_X1; c >= NV_X0; c -= STEP) { const rr = E(c); g.lineTo(X(c), Y(rr[1]) + 6) } g.closePath() };
  // ── convés: tábuas alaranjadas, contorno escuro, brilho em cima, veios e pregos claros
  g.save(); deckPath(); g.clip();
  R(NVP.plD, 0, 0, W, H);
  for (let y = Y(NV_Y0) - 8; y < Y(NV_Y1) + 10; y += 18) {
    let x = X(NV_X0) - rnd() * 140;
    while (x < X(NV_X1) + 30) { const L = 70 + (rnd() * 4 | 0) * 32, k = (rnd() - .5) * 26;
      R(__c(NVP.pl, k), x + 1, y + 1, L - 2, 15); R(__c(NVP.plL, k), x + 1, y + 1, L - 2, 2); R(__c(NVP.plS, k), x + 1, y + 13, L - 2, 3);
      for (let v = 0; v < 2; v++) { const vx = x + 10 + rnd() * (L - 30); R(__c(NVP.plS, k), vx, y + 5 + (rnd() * 6 | 0), 8 + rnd() * 14, 1) }
      R("rgb(232,184,112)", x + 4, y + 7, 2, 2); R("rgb(232,184,112)", x + L - 7, y + 7, 2, 2); R(NVP.ol, x + 4, y + 9, 2, 1); R(NVP.ol, x + L - 7, y + 9, 2, 1);
      x += L }
  }
  // tombadilho (popa) mais escuro + escada com corrimão
  g.fillStyle = "rgba(60,24,6,.22)"; g.fillRect(X(NV_X0), Y(NV_Y0), X(NV_QD) - X(NV_X0), Y(NV_Y1) - Y(NV_Y0) + 8);
  for (let r = NV_Y0 + 1; r < NV_Y1; r++) { if (r >= 37 && r <= 40) continue; const x = X(NV_QD), y = Y(r); R(NVP.ol, x, y, T, T); R(NVP.rl, x + 2, y, T - 4, T); R(NVP.rlL, x + 2, y, 4, T); R(NVP.ol, x + 14, y, 3, T) }
  for (let k = 0; k < 4; k++) { const x = X(NV_QD) - 30 + k * 12, y = Y(37); R(NVP.ol, x, y, 12, 4 * T); R(__c(NVP.pl, 18 - k * 8), x + 1, y, 10, 4 * T); R(__c(NVP.plL, 10 - k * 6), x + 1, y, 10, 2) }
  for (const r of [36.6, 41]) { const x = X(NV_QD) - 34, y = Y(r); R(NVP.ol, x, y - 30, 8, 34); R(NVP.rlL, x + 2, y - 30, 4, 32); R(NVP.ir, x - 2, y - 34, 12, 6); R(NVP.irL, x - 1, y - 34, 10, 2) }
  g.restore();
  // ── amurada do fundo: corrimão grosso, balaústres com o mar entre eles, postes grandes com ponta de ferro
  const along = (side, dy, fn, stepPx) => { let acc = 0, px0 = null, py0 = null; for (let c = NV_X0; c <= NV_X1; c += .05) { const rr = E(c), px = X(c), py = Y(rr[side]) + dy; if (px0 != null) acc += Math.hypot(px - px0, py - py0); if (px0 == null || acc >= stepPx) { fn(px, py, c); acc = 0 } px0 = px; py0 = py } };
  const strip = (side, dy, w, col) => { g.strokeStyle = typeof col === "string" ? col : __c(col); g.lineWidth = w; g.beginPath(); for (let c = NV_X0; c <= NV_X1; c += STEP) { const rr = E(c); g.lineTo(X(c), Y(rr[side]) + dy) } g.stroke() };
  strip(0, 0, 10, NVP.ol); strip(0, -1, 7, NVP.rl);
  along(0, 0, (x, y) => { R(NVP.ol, x - 6, y - 40, 12, 40); R(NVP.rl, x - 5, y - 40, 10, 40); R(NVP.rlL, x - 5, y - 40, 3, 40) }, 22);
  strip(0, -42, 14, NVP.ol); strip(0, -43, 10, NVP.rl); strip(0, -46, 3, NVP.rlL);
  along(0, 0, (x, y) => { R(NVP.ol, x - 10, y - 58, 20, 58); R(NVP.rl, x - 8, y - 56, 16, 56); R(NVP.rlL, x - 8, y - 56, 4, 56); R(NVP.irD, x - 12, y - 64, 24, 12); R(NVP.ir, x - 11, y - 63, 22, 9); R(NVP.irL, x - 11, y - 63, 22, 2); R(NVP.irD, x - 8, y - 58, 2, 2); R(NVP.irD, x + 6, y - 58, 2, 2) }, 112);
  for (let r = NV_Y0; r <= NV_Y1; r++) { R(NVP.ol, X(NV_X0) - 14, Y(r) - 40, 16, T + 40); R(NVP.rl, X(NV_X0) - 12, Y(r) - 40, 12, T + 40); R(NVP.rlL, X(NV_X0) - 12, Y(r) - 40, 3, T + 40) }   // espelho da popa
  // ── cabine do capitão (fachada no fundo da popa): mapa, estante, velas, porta, janelas acesas
  { const x = X(NV_X0 + 1), y = Y(NV_Y0 + 1) - 60, w = 6 * T, h = 3 * T + 60; R(NVP.ol, x - 4, y - 8, w + 8, h + 8); for (let yy = y; yy < y + h; yy += 14) { R(__c(NVP.rl, (rnd() - .5) * 16), x, yy, w, 13); R(NVP.ol, x, yy + 13, w, 1) }
    R(NVP.ol, x - 6, y - 14, w + 12, 10); R(NVP.rlL, x - 6, y - 14, w + 12, 3);
    for (const px of [x, x + w - 10]) { R(NVP.ol, px, y - 6, 10, h + 6); R(NVP.rlL, px + 2, y - 6, 3, h + 6) }
    const mx = x + 18, my = y + 14; R(NVP.ol, mx, my, 54, 38); R("rgb(222,196,140)", mx + 2, my + 2, 50, 34); R("rgb(150,186,140)", mx + 10, my + 10, 16, 12); R("rgb(170,140,90)", mx + 30, my + 8, 14, 18); R(NVP.red, mx + 36, my + 16, 3, 3);
    const bx = x + w - 62, by = y + 10; R(NVP.ol, bx, by, 44, 52); for (let k = 0; k < 3; k++) { R(NVP.rl, bx + 2, by + 2 + k * 17, 40, 15); for (let b = 0; b < 6; b++) R(__c([[150, 40, 40], [60, 90, 140], [90, 120, 60], [170, 140, 70]][(b + k) % 4]), bx + 4 + b * 6, by + 5 + k * 17, 5, 11) }
    R(NVP.ol, x + w / 2 - 20, y + h - 70, 40, 70); R([40, 20, 8], x + w / 2 - 17, y + h - 67, 34, 67); R(NVP.rl, x + w / 2 - 17, y + h - 67, 34, 4); R([214, 168, 60], x + w / 2 + 9, y + h - 36, 4, 5);
    for (const cx of [x + 30, x + w - 40]) { R(NVP.ol, cx - 2, y + h - 34, 10, 16); R([255, 240, 200], cx, y + h - 32, 6, 12); R([255, 196, 90], cx + 1, y + h - 40, 4, 6) } }
  // ── leme (madeira e latão)
  { const cx = X(30) + T / 2, cy = Y(38) + T; R(NVP.ol, cx - 8, cy - 6, 16, 34); R(NVP.rl, cx - 6, cy - 6, 12, 32); g.strokeStyle = __c(NVP.ol); g.lineWidth = 9; g.beginPath(); g.arc(cx, cy - 22, 24, 0, 6.28); g.stroke(); g.strokeStyle = __c(NVP.rlL); g.lineWidth = 5; g.beginPath(); g.arc(cx, cy - 22, 24, 0, 6.28); g.stroke();
    for (let a = 0; a < 8; a++) { g.strokeStyle = __c(NVP.ol); g.lineWidth = 6; g.beginPath(); g.moveTo(cx, cy - 22); g.lineTo(cx + Math.cos(a * .785) * 34, cy - 22 + Math.sin(a * .785) * 34); g.stroke(); g.strokeStyle = __c(NVP.rlL); g.lineWidth = 3; g.stroke() }
    g.fillStyle = "rgb(214,168,60)"; g.beginPath(); g.arc(cx, cy - 22, 7, 0, 6.28); g.fill(); R("rgb(255,224,140)", cx - 2, cy - 26, 3, 3) }
  // ── grade do porão: moldura grossa com cantoneiras de ferro
  { const x = X(86), y = Y(41), w = 5 * T, h = 2 * T; R(NVP.ol, x - 10, y - 10, w + 20, h + 20); R(NVP.rl, x - 8, y - 8, w + 16, h + 16); R(NVP.rlL, x - 8, y - 8, w + 16, 3); R("rgb(16,10,8)", x, y, w, h);
    for (let xx = x; xx <= x + w; xx += 18) { R(NVP.ol, xx - 4, y, 8, h); R(NVP.rl, xx - 3, y, 6, h); R(NVP.rlL, xx - 3, y, 2, h) } for (let yy = y; yy <= y + h; yy += 18) { R(NVP.ol, x, yy - 4, w, 8); R(NVP.rl, x, yy - 3, w, 6) }
    for (const [ax, ay] of [[x - 10, y - 10], [x + w - 6, y - 10], [x - 10, y + h - 6], [x + w - 6, y + h - 6]]) { R(NVP.irD, ax, ay, 16, 16); R(NVP.ir, ax + 1, ay + 1, 14, 14); R(NVP.irL, ax + 1, ay + 1, 14, 2) } }
  // ── escotilha para o convés inferior
  { const x = X(NV_HATCH[0]), y = Y(NV_HATCH[1]); R(NVP.ol, x - 6, y - 6, 2 * T + 12, T + 12); R(NVP.rl, x - 4, y - 4, 2 * T + 8, T + 8); R("rgb(16,10,8)", x, y, 2 * T, T); for (let k = 0; k < 4; k++) { R(NVP.rlL, x + 8, y + 4 + k * 7, 2 * T - 16, 3) } R(NVP.ir, x - 6, y - 6, 8, 8); R(NVP.ir, x + 2 * T - 2, y - 6, 8, 8) }
  tx.refresh(); S.add.image(ox, oy, key).setOrigin(0).setDepth(-2);
  // ── amurada da frente + casco (na frente do herói): parede grossa de tábuas com cantoneiras, janelas acesas, âncora
  let minB = 1e9; for (let c = NV_X0; c <= NV_X1; c += STEP) minB = Math.min(minB, E(c)[1]);
  const hullH = 4 * T, fk = "nvf-" + Date.now(), fy0 = Y(minB) - 44, FH = Y(NV_Y1) - fy0 + hullH + 20, ft = S.textures.createCanvas(fk, W, FH), f = ft.getContext(); f.imageSmoothingEnabled = !1;
  const FR = (col, x, y, w, h) => { f.fillStyle = typeof col === "string" ? col : __c(col); f.fillRect(x, y - fy0, w, h) };
  f.save(); f.beginPath(); for (let c = NV_X0; c <= NV_X1; c += STEP) { const rr = E(c); f.lineTo(X(c), Y(rr[1]) - 30 - fy0) } for (let c = NV_X1; c >= NV_X0; c -= STEP) { const rr = E(c), k = Math.max(0, (c - 118) / 22); f.lineTo(X(c) - k * 34, Y(rr[1]) + hullH * (1 - k * .85) - fy0) } f.closePath(); f.clip();
  for (let y = fy0; y < fy0 + FH; y += 13) { const k = (rnd() - .5) * 14; FR(__c(NVP.hu, k), 0, y, W, 12); FR(__c(NVP.huL, k), 0, y, W, 2); FR(NVP.huD, 0, y + 12, W, 1) }
  for (let x = X(NV_X0) + 60; x < X(NV_X1) - 80; x += 150) { FR(NVP.irD, x, fy0, 14, FH); FR(NVP.ir, x + 1, fy0, 12, FH); FR(NVP.irL, x + 1, fy0, 2, FH); for (let y = fy0 + 10; y < fy0 + FH; y += 22) FR(NVP.irL, x + 5, y, 3, 3) }
  for (let x = X(NV_X0) + 130; x < X(NV_X1) - 140; x += 150) { const y = Y(NV_Y1) + 34; FR(NVP.ol, x - 22, y - 18, 44, 36); FR(NVP.rl, x - 20, y - 16, 40, 32); FR(NVP.win, x - 15, y - 11, 30, 22); FR(NVP.winD, x - 15, y + 1, 30, 10); FR(NVP.ol, x - 1, y - 11, 2, 22); FR(NVP.ol, x - 15, y - 1, 30, 2) }
  f.fillStyle = "rgba(0,0,0,.35)"; f.fillRect(0, FH - 54, W, 60);
  f.restore();
  // âncora pendurada perto da proa
  { const ax = X(112), ay = Y(NV_Y1) + 40; FR(NVP.ol, ax - 26, ay - 26, 52, 12); FR(NVP.rl, ax - 25, ay - 25, 50, 10); f.strokeStyle = __c(NVP.irD); f.lineWidth = 7; f.beginPath(); f.moveTo(ax, ay - 14 - fy0); f.lineTo(ax, ay + 34 - fy0); f.moveTo(ax - 14, ay - fy0); f.lineTo(ax + 14, ay - fy0); f.stroke(); f.beginPath(); f.arc(ax, ay + 18 - fy0, 18, .2, Math.PI - .2); f.stroke(); f.strokeStyle = __c(NVP.irL); f.lineWidth = 2; f.beginPath(); f.moveTo(ax - 2, ay - 12 - fy0); f.lineTo(ax - 2, ay + 30 - fy0); f.stroke() }
  // corrimão grosso da frente
  const fstrip = (dy, w, col) => { f.strokeStyle = typeof col === "string" ? col : __c(col); f.lineWidth = w; f.beginPath(); for (let c = NV_X0; c <= NV_X1; c += STEP) { const rr = E(c); f.lineTo(X(c), Y(rr[1]) + dy - fy0) } f.stroke() };
  fstrip(-16, 34, NVP.ol); fstrip(-17, 30, NVP.rl); fstrip(-30, 4, NVP.rlL); fstrip(-2, 3, [80, 40, 16]);
  { let acc = 0, p0 = null; for (let c = NV_X0; c <= NV_X1; c += .05) { const rr = E(c), px = X(c), py = Y(rr[1]); if (p0) acc += Math.hypot(px - p0[0], py - p0[1]); if (!p0 || acc > 150) { acc = 0; FR(NVP.irD, px - 11, py - 34, 22, 34); FR(NVP.ir, px - 10, py - 33, 20, 32); FR(NVP.irL, px - 10, py - 33, 20, 3); FR(NVP.irD, px - 6, py - 26, 3, 3); FR(NVP.irD, px + 3, py - 26, 3, 3); FR(NVP.irD, px - 6, py - 12, 3, 3); FR(NVP.irD, px + 3, py - 12, 3, 3) } p0 = [px, py] } }
  ft.refresh(); S.add.image(ox, fy0 + oy, fk).setOrigin(0).setDepth((NV_Y1 + 3) * T);
  // ── peças com profundidade: barris, caixotes, baú, sacos, canhões, balas, cordas, bandeira
  __nvProps(S); const put = (k, x, y, fl) => S.add.image(x, y, k).setOrigin(.5, 1).setDepth(y).setFlipX(!!fl);
  for (const [c, r, w, h] of B.level.__nvCargo) { const x = c * T, y = (r + h) * T; if (w >= 2) { put("nv-crate2", x + 22, y - 2); put("nv-barrel2", x + w * T - 8, y + 2); h >= 2 && put("nv-crate2", x + 22, y - 30) } else put("nv-barrel2", x + 16, y + 2) }
  for (const c of [58, 70, 96, 106]) { put("nv-cannon2", c * T + 48, (NV_Y1 - 1) * T + 6); put("nv-cannon2", c * T + 48, (NV_Y0 + 2) * T + 2); put("nv-balls", c * T + 104, (NV_Y0 + 2) * T + 4) }
  put("nv-chest2", 102 * T, 36 * T); put("nv-sacks", 99 * T, 36 * T); put("nv-sacks", 50 * T, 44 * T); put("nv-chest2", 38 * T, 35 * T + 6);
  for (const [c, r] of [[64, 37], [80, 41], [104, 38], [38, 37], [122, 39]]) S.add.image(c * T + 16, r * T + 16, "nv-coil").setDepth(r * T - 10);
  S.add.image(88 * T - 70, (NV_Y0 - .2) * T, "nv-banner").setOrigin(.5, 0).setDepth(NV_Y0 * T - 2);
  B.groundLayer?.setVisible(!1); B.wallLayer?.setVisible(!1);
  S.__nvShip = { ox, oy, W, H, T, hullH };
  __nvBakeInside(S, T);
  return !0;
}

/* ── interiores desenhados (provisório): convés inferior com portinholas abertas para o mar e o porão escuro ── */
function __nvBakeInside(S, T) {
  const bx0 = (NV_IN.c0 - 2) * T, by0 = (NV_IN.r0 - 3) * T, W = (NV_HO.c1 - NV_IN.c0 + 6) * T, H = (NV_HO.r1 - NV_IN.r0 + 6) * T;
  const key = "nvi-" + Date.now(), tx = S.textures.createCanvas(key, W, H), g = tx.getContext(); g.imageSmoothingEnabled = !1;
  const X = c => c * T - bx0, Y = r => r * T - by0, rgb = (r, g2, b) => `rgb(${r | 0},${g2 | 0},${b | 0})`; let sd = 77; const rnd = () => (sd = sd * 1664525 + 1013904223 >>> 0) / 4294967296;
  g.fillStyle = "#07060a"; g.fillRect(0, 0, W, H);
  const floor = (A, dark) => { for (let y = Y(A.r0 + 1); y < Y(A.r1); y += 14) { let x = X(A.c0 + 1) - rnd() * 80; while (x < X(A.c1)) { const L = 70 + rnd() * 110, v = (dark ? 70 : 96) + rnd() * 16; g.fillStyle = rgb(v + 14, v * .62, v * .36); g.fillRect(Math.max(x, X(A.c0 + 1)), y, L, 13); g.fillStyle = rgb(40, 24, 12); g.fillRect(x + L - 1, y, 1, 13); x += L } g.fillStyle = rgb(36, 20, 10); g.fillRect(X(A.c0 + 1), y + 13, X(A.c1) - X(A.c0 + 1), 1) } };
  const wallTop = (A, h) => { for (let y = Y(A.r0 + 1) - h; y < Y(A.r0 + 1); y += 12) { const v = 58 + rnd() * 10; g.fillStyle = rgb(v + 10, v * .6, v * .34); g.fillRect(X(A.c0), y, X(A.c1 + 1) - X(A.c0), 11) } for (let c = A.c0; c <= A.c1; c += 6) { g.fillStyle = rgb(44, 26, 12); g.fillRect(X(c), Y(A.r0 + 1) - h, 12, h + 6) } };
  const side = A => { g.fillStyle = rgb(48, 28, 14); g.fillRect(X(A.c0), Y(A.r0 + 1), T, Y(A.r1) - Y(A.r0 + 1)); g.fillRect(X(A.c1), Y(A.r0 + 1), T, Y(A.r1) - Y(A.r0 + 1)); g.fillRect(X(A.c0), Y(A.r1), X(A.c1 + 1) - X(A.c0), 14) };
  // convés inferior
  wallTop(NV_IN, 80); floor(NV_IN, !1); side(NV_IN);
  for (const c of NV_IN.cannons) { const x = X(c) + T * 1.5, y = Y(NV_IN.r0 + 1) - 46;   // portinhola (buraco: o mar de verdade aparece por ela)
    g.fillStyle = rgb(30, 18, 8); g.fillRect(x - 24, y - 20, 48, 40); g.clearRect(x - 18, y - 14, 36, 28); g.fillStyle = rgb(90, 90, 98); g.fillRect(x - 24, y - 20, 48, 4); g.fillRect(x - 24, y + 16, 48, 4);
    g.fillStyle = rgb(70, 44, 22); g.fillRect(X(c) + 6, Y(NV_IN.r0 + 1) + 6, 3 * T - 20, 20); g.fillStyle = rgb(40, 40, 46); g.fillRect(X(c) + 12, Y(NV_IN.r0 + 1) - 6, 3 * T - 34, 18); g.fillStyle = rgb(70, 70, 80); g.fillRect(X(c) + 12, Y(NV_IN.r0 + 1) - 6, 3 * T - 34, 4) }
  for (const c0 of [40, 78]) { const x = X(c0), y = Y(NV_IN.r1 - 2); g.fillStyle = rgb(80, 48, 22); g.fillRect(x, y - 6, 4 * T, T + 6); g.fillStyle = rgb(150, 136, 110); g.fillRect(x + 4, y - 2, 4 * T - 8, T - 6); g.fillStyle = rgb(120, 40, 34); g.fillRect(x + 4, y + 10, 4 * T - 8, 6) }
  { const x = X(NV_IN.gal); g.fillStyle = rgb(60, 36, 16); g.fillRect(x, Y(NV_IN.r0 + 1) - 80, T, Y(NV_IN.r1) - Y(NV_IN.r0 + 1) + 80); g.fillStyle = rgb(90, 56, 26); g.fillRect(x + 4, Y(NV_IN.r0 + 1) - 80, 6, Y(NV_IN.r1) - Y(NV_IN.r0 + 1) + 80);
    g.fillStyle = rgb(40, 40, 46); g.fillRect(X(110), Y(NV_IN.r0 + 1) + 4, 3 * T, 2 * T); g.fillStyle = rgb(255, 140, 40); g.fillRect(X(110) + 10, Y(NV_IN.r0 + 1) + 30, 3 * T - 20, 10) }   // parede e fogão da cozinha
  { const [c, r] = NV_IN.ladder, x = X(c), y = Y(r); g.fillStyle = rgb(10, 8, 8); g.fillRect(x - 4, y - 4, 2 * T + 8, T + 8); g.fillStyle = rgb(120, 80, 38); g.fillRect(x + 6, y, 6, T); g.fillRect(x + 2 * T - 12, y, 6, T); for (let k = 0; k < 4; k++) g.fillRect(x + 6, y + 4 + k * 8, 2 * T - 12, 3) }
  // porão
  wallTop(NV_HO, 60); floor(NV_HO, !0); side(NV_HO);
  for (let k = 0; k < 9; k++) { const x = X(NV_HO.c0 + 4 + rnd() * (NV_HO.c1 - NV_HO.c0 - 8)), y = Y(NV_HO.r0 + 3 + rnd() * 6); g.fillStyle = "rgba(40,80,110,.45)"; g.beginPath(); g.ellipse(x, y, 30 + rnd() * 40, 8 + rnd() * 8, 0, 0, 6.28); g.fill(); g.fillStyle = "rgba(120,170,200,.25)"; g.fillRect(x - 10, y - 2, 20, 2) }
  for (const [c, r] of [[52, 101], [53, 101], [70, 108], [84, 101], [92, 107]]) { const x = X(c), y = Y(r); g.fillStyle = rgb(90, 50, 22); g.fillRect(x + 3, y - 4, 26, 32); g.fillStyle = rgb(120, 70, 32); g.fillRect(x + 6, y - 4, 6, 32); g.fillStyle = rgb(70, 70, 78); g.fillRect(x + 3, y + 3, 26, 3); g.fillRect(x + 3, y + 20, 26, 3) }
  tx.refresh(); S.add.image(bx0, by0, key).setOrigin(0).setDepth(-1);
}
/* ── mar, mastros, chuva, relâmpagos e balanço ── */
function __nvSeaTex(S) {
  if (S.textures.exists("nv-sea")) return;
  const mk = (k, f) => { const t = S.textures.createCanvas(k, 256, 256), g = t.getContext(); f(g); t.refresh() };
  mk("nv-sea", g => { g.fillStyle = "#0d2a44"; g.fillRect(0, 0, 256, 256); let sd = 99; const r = () => (sd = sd * 1664525 + 1013904223 >>> 0) / 4294967296;
    for (let i = 0; i < 220; i++) { const x = r() * 256, y = r() * 256, w = 10 + r() * 34; g.fillStyle = r() < .5 ? "#123653" : "#0a2238"; g.fillRect(x, y, w, 2); x + w > 256 && g.fillRect(x - 256, y, w, 2) }
    for (let i = 0; i < 70; i++) { const x = r() * 256, y = r() * 256, w = 6 + r() * 16; g.fillStyle = "#1d4a6c"; g.fillRect(x, y, w, 2); x + w > 256 && g.fillRect(x - 256, y, w, 2) } });
  mk("nv-crest", g => { let sd = 7; const r = () => (sd = sd * 1664525 + 1013904223 >>> 0) / 4294967296;
    for (let i = 0; i < 46; i++) { const x = r() * 256, y = r() * 256, w = 8 + r() * 22; g.fillStyle = "rgba(170,210,235,.55)"; g.fillRect(x, y, w, 2); g.fillStyle = "rgba(230,245,255,.75)"; g.fillRect(x + w * .3, y - 1, w * .4, 1); x + w > 256 && g.fillRect(x - 256, y, w, 2) } });
  // mastro (poste com cintas de ferro, verga, vela rasgada e cesto da gávea)
  const t = S.textures.createCanvas("nv-mast", 300, 560), g = t.getContext(); g.imageSmoothingEnabled = !1;
  const cx = 150; g.fillStyle = "#5a361a"; g.fillRect(cx - 14, 40, 28, 520); g.fillStyle = "#7c4e26"; g.fillRect(cx - 14, 40, 8, 520); g.fillStyle = "#3a2210"; g.fillRect(cx + 10, 40, 4, 520);
  for (let y = 120; y < 560; y += 90) { g.fillStyle = "#6e6e78"; g.fillRect(cx - 16, y, 32, 10); g.fillStyle = "#9a9aa6"; g.fillRect(cx - 16, y, 32, 3) }
  g.fillStyle = "#5a361a"; g.fillRect(10, 150, 280, 12); g.fillRect(40, 330, 220, 10);
  g.fillStyle = "#d8cdb0"; g.beginPath(); g.moveTo(16, 162); g.lineTo(284, 162); g.lineTo(270, 300); g.lineTo(180, 290); g.lineTo(150, 318); g.lineTo(100, 292); g.lineTo(30, 300); g.closePath(); g.fill();
  g.fillStyle = "#b8ab8c"; for (let x = 40; x < 280; x += 46) g.fillRect(x, 164, 4, 128); g.fillStyle = "#e8dfc6"; g.fillRect(16, 162, 268, 6);
  g.fillStyle = "#1a1210"; g.fillRect(200, 210, 18, 26); g.fillRect(90, 240, 12, 20);
  g.fillStyle = "#6a4020"; g.fillRect(cx - 34, 40, 68, 26); g.fillStyle = "#8a5a2c"; g.fillRect(cx - 34, 40, 68, 6); g.fillStyle = "#3a2210"; for (let x = cx - 30; x < cx + 34; x += 10) g.fillRect(x, 46, 3, 20);
  t.refresh();
}
function __nvLampTex(S) { if (S.textures.exists("nv-lamp")) return; const t = S.textures.createCanvas("nv-lamp", 20, 34), g = t.getContext();
  g.fillStyle = "#2a1a0e"; g.fillRect(9, 0, 2, 6); g.fillStyle = "#1a1a20"; g.fillRect(3, 6, 14, 4); g.fillRect(2, 28, 16, 4); g.fillStyle = "#ffd070"; g.fillRect(4, 10, 12, 18); g.fillStyle = "#fff4c0"; g.fillRect(7, 14, 6, 10);
  g.fillStyle = "#1a1a20"; g.fillRect(3, 10, 2, 18); g.fillRect(15, 10, 2, 18); g.fillRect(9, 10, 2, 18); t.refresh() }
function __navioSetup(S) {
  const sh = S.__nvShip; if (!sh) return; const T = sh.T, Wd = NV_C * T, Hd = NV_R * T; __nvSeaTex(S);
  S.cameras.main.setBackgroundColor(0x0b2338);
  const sea = S.add.tileSprite(0, 0, Wd, Hd, "nv-sea").setOrigin(0).setDepth(-20);
  const crest = S.add.tileSprite(0, 0, Wd, Hd, "nv-crest").setOrigin(0).setDepth(-19).setAlpha(.7);
  const crest2 = S.add.tileSprite(0, 0, Wd, Hd, "nv-crest").setOrigin(0).setDepth(-19).setAlpha(.45).setTileScale(1.6);
  // espuma no casco e esteira atrás da popa
  const foam = S.add.graphics().setDepth(-3), wake = S.add.graphics().setDepth(-18);
  // mastros e cordame (altos: profundidade pelo pé)
  const masts = NV_MASTS.map(([c, r]) => S.add.image(c * T, (r + 1) * T, "nv-mast").setOrigin(.5, 1).setDepth((r + 1) * T + 4).setScale(1));
  const ropes = S.add.graphics().setDepth(NV_Y1 * T + 30);
  ropes.lineStyle(2, 0x2a1a0e, .75);
  for (const [c, r] of NV_MASTS) { const mx = c * T, top = (r + 1) * T - 540;
    for (const [y0, y1, sp, sp2] of [[NV_Y0 * T - 20, top + 60, 26, 4], [NV_Y1 * T - 4, top + 90, 22, 3]]) for (const sd of [-1, 1]) {   // enfrechates: cabos + degraus de corda (rede)
      const L = [1, 2, 3].map(k => [mx + sd * k * sp, y0, mx + sd * k * sp2, y1]);
      ropes.lineStyle(2, 0x2a1a0e, .8); L.forEach(([a, b, c2, d]) => ropes.lineBetween(a, b, c2, d));
      ropes.lineStyle(1, 0x6a4a26, .7); for (let q = .06; q < .9; q += .055) for (let k = 0; k < 2; k++) { const A = L[k], B = L[k + 1]; ropes.lineBetween(A[0] + (A[2] - A[0]) * q, A[1] + (A[3] - A[1]) * q, B[0] + (B[2] - B[0]) * q, B[1] + (B[3] - B[1]) * q) } } }
  // lanternas acesas nos mastros e na popa (luzes do jogo, se houver o sistema)
  const lamps = [[60, 36], [88, 36], [114, 36], [24, 35], [44, 43]].map(([c, r]) => { const x = c * T, y = r * T; __nvLampTex(S); S.add.image(x, y + 6, "nv-lamp").setOrigin(.5, 0).setDepth(r * T + 40); const gl = S.add.image(x, y + 20, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffb050).setScale(.55).setAlpha(.55).setDepth(9e3); S.tweens.add({ targets: gl, alpha: { from: .4, to: .65 }, duration: 600 + Math.random() * 400, yoyo: !0, repeat: -1 }); return gl });
  // chuva (na tela) e relâmpagos
  const cam = S.cameras.main, rain = S.add.graphics().setScrollFactor(0).setDepth(9500), drops = Array.from({ length: 160 }, () => [Math.random() * cam.width, Math.random() * cam.height, 6 + Math.random() * 8]);
  const night = S.add.rectangle(0, 0, cam.width * 3, cam.height * 3, 0x061020, .28).setOrigin(0).setScrollFactor(0).setDepth(9400);
  const flash = S.add.rectangle(0, 0, cam.width * 3, cam.height * 3, 0xdfe8ff, 0).setOrigin(0).setScrollFactor(0).setDepth(9450);
  let nextBolt = 4000;
  S.__nv = { sea, crest, crest2, foam, wake, masts, ropes, lamps, rain, drops, night, flash };
  S.events.on("update", S.__nvUpd = (t, dms) => {
    const dt2 = Math.min(dms, 50) / 1000;
    sea.tilePositionX += 18 * dt2; sea.tilePositionY = Math.sin(t / 2600) * 10; crest.tilePositionX += 34 * dt2; crest.tilePositionY = Math.sin(t / 1800) * 14; crest2.tilePositionX -= 12 * dt2; crest2.tilePositionY += 6 * dt2;
    const zz = S.__nvInside ? 1.62 : (S.__nvZoom || NV_ZOOM); cam.zoom !== zz && cam.setZoom(zz);
    // balanço: a câmera inclina devagar (o mar parece subir e descer em volta)
    const sw = S.__nvSway || 1; cam.setRotation((Math.sin(t / 2300) * .012 + Math.sin(t / 900) * .003) * sw);
    // espuma batendo no casco
    if ((S.__nvF = (S.__nvF || 0) + 1) % 3 === 0) {
      foam.clear(); const bY = NV_Y1 * T + sh.hullH;
      for (let x = NV_X0 * T; x < NV_X1 * T; x += 18) { const a = .35 + .3 * Math.sin(t / 300 + x * .05); foam.fillStyle(0xd8eef8, a).fillRect(x, bY - 6 + Math.sin(t / 420 + x * .03) * 4, 14, 4) }
      for (let c = NV_X0; c <= NV_X1; c += 1) { const rr = __nvEdge(c); foam.fillStyle(0xc8e4f2, .3 + .2 * Math.sin(t / 350 + c)).fillRect(c * T, rr[0] * T - 34 + Math.sin(t / 500 + c) * 3, T, 3) }
      wake.clear(); for (let k = 0; k < 26; k++) { const x = NV_X0 * T - 40 - k * 46, sp = 30 + k * 9, a = Math.max(0, .5 - k * .018); wake.fillStyle(0xcfe6f2, a).fillRect(x, (NV_Y0 + NV_Y1) / 2 * T - sp + Math.sin(t / 400 + k) * 6, 30, 3).fillRect(x, (NV_Y0 + NV_Y1) / 2 * T + sp + Math.sin(t / 380 + k) * 6, 30, 3) }
    }
    // chuva inclinada
    rain.clear(); rain.lineStyle(1, 0xaecbe6, .5);
    for (const d of drops) { d[1] += 520 * dt2; d[0] -= 140 * dt2; if (d[1] > cam.height) { d[1] = -10; d[0] = Math.random() * cam.width * 1.2 } rain.lineBetween(d[0], d[1], d[0] - d[2] * .27, d[1] - d[2]) }
    // relâmpago de vez em quando
    nextBolt -= dms; if (nextBolt <= 0) { nextBolt = 5000 + Math.random() * 9000; flash.setAlpha(.55); S.tweens.add({ targets: flash, alpha: 0, duration: 380, ease: "Quad.easeOut" }); S.time.delayedCall(140, () => { flash.setAlpha(.3); S.tweens.add({ targets: flash, alpha: 0, duration: 260 }) }); __nvAmb(S, "navio-e1.mp3", .9) }
  });
  S.events.once("shutdown", () => { S.events.off("update", S.__nvUpd); cam.setRotation(0) }); cam.setZoom(NV_ZOOM);
  // HUD: no lugar de "SALAS 0/0", onde o herói está no navio
  const hudFix = () => { try { const U = S.scene.get("UI"), h = U?.hud; if (h && !h.__nvPatched) { h.__nvPatched = 1; const r0 = h.redraw.bind(h);
    h.redraw = function () { r0(); if (S.isNavio && this.statusText) this.statusText.setText(S.__nvArea || __L3("ALTO-MAR · TEMPESTADE", "HIGH SEAS · STORM", "ALTA MAR · TORMENTA")) }; h.redraw() } } catch (e) {} }; hudFix(); S.time.delayedCall(600, hudFix); S.time.delayedCall(2000, hudFix);
}

/* ── falas (embutidas pelo patch a partir de scripts/navio_lines.json) e diálogo do jogo ── */
const NV_L = /*__NVLINES__*/null/*__NVLINES_END__*/;
function __nvT(a) { try { return __L3(a[0], a[1], a[2]) } catch (e) { return a[0] } }
function __nvSay(S, scene, done, a = 0, b = 99) {
  const rows = (NV_L?.scenes?.[scene] || []).slice(a, b); if (!rows.length || typeof __dlg !== "function") { done?.(); return }
  __dlg(S, rows.map(([who, pt, en, es]) => who === "hero" ? { who: "hero", expr: "talk", text: __nvT([pt, en, es]) } : { who, expr: "talk", name: __nvT(NV_L.speakers[who]?.name || [who, who, who]), text: __nvT([pt, en, es]) }), done);
}
function __nvAmb(S, file, vol = 1) {
  const E = S.game.audioEngine; if (!E?.ctx || !E.ambientBus) return;
  fetch("assets/audio/ambient/bioma/" + file).then(r => r.arrayBuffer()).then(a => new Promise((ok, ko) => E.ctx.decodeAudioData(a, ok, ko))).then(b => { const s = E.ctx.createBufferSource(), g = E.ctx.createGain(); s.buffer = b; g.gain.value = vol; s.connect(g); g.connect(E.ambientBus); s.start() }).catch(() => {});
}
/* objetivo: texto no canto (no lugar de SALAS), faixa ao trocar e "!" sobre o alvo */
function __nvObj(S, k, extra = "") {
  const t = k ? __nvT(NV_L.ui[k]) + extra : ""; S.__nvArea = t || null; S.__nvObjK = k;
  try { S.scene.get("UI")?.hud?.redraw?.() } catch (e) {}
  k && !extra && S.game.events.emit("ui:banner", t.toUpperCase(), "#ffd27a");
}
function __nvMark(S, x, y) {
  S.__nvMk?.destroy(); if (x == null) { S.__nvMk = null; return }
  const m = S.__nvMk = S.add.text(x, y, "!", { fontFamily: "Georgia, serif", fontStyle: "bold", fontSize: "22px", color: "#ffd24a", stroke: "#100806", strokeThickness: 4 }).setOrigin(.5, 1).setDepth(9800);
  S.tweens.add({ targets: m, y: y - 6, duration: 420, yoyo: !0, repeat: -1 });
}
/* marujo provisório (camponês de Valdrak) até a arte do PixelLab */
function __nvLoadNpc(S, k, cb) {
  const t = "vkv-" + k; if (S.textures.exists(t)) return cb();
  S.load.spritesheet(t, `assets/pixel-art/valdrak/npc/${k}.png`, { frameWidth: 128, frameHeight: 128 }); S.load.once("complete", cb); S.load.start();
}
function __nvNpc(S, k, c, r, flip) {
  const t = "vkv-" + k, s = S.add.sprite(c * 32, r * 32, t, 0).setOrigin(.5, .95).setScale(.62).setFlipX(!!flip).setDepth(r * 32);
  const a = "nv-i-" + k; S.anims.exists(a) || S.anims.create({ key: a, frames: S.anims.generateFrameNumbers(t, { start: 0, end: 5 }), frameRate: 6, repeat: -1 }); s.play(a); return s;
}
function __nvZone(S, x, y, label, fn) {
  const z = S.add.zone(x, y, 4, 4); z.interactLabel = label; z.interact = () => fn(z); S.dungeon.objects.push(z); return z;
}
function __nvUnzone(S, z) { const i = S.dungeon?.objects?.indexOf(z) ?? -1; i >= 0 && S.dungeon.objects.splice(i, 1) }
/* ondas de esqueletos piratas subindo pela amurada (por enquanto os esqueletos do jogo; a roupa pirata vem do PixelLab) */
function __nvWave(S, n, c0, c1) {
  const out = [], types = ["SKELETON", "SKELETON_WARRIOR", "SKELETON_ARCHER", "SKELETON_SPEARMAN"];
  for (let i = 0; i < n; i++) {
    const top = Math.random() < .55, c = Math.round(c0 + Math.random() * (c1 - c0)), rr = __nvDeckRow(c); if (!rr) continue;
    const r = top ? rr[0] + 1 : rr[1] - 1; if (S.level.__organicGrid[r]?.[c] !== 0) continue;
    try { const e = S.spawnEnemy(types[i % types.length], c, r, { eliteRoll: !1 }); if (!e) continue; e.setAlpha(0); S.tweens.add({ targets: e, alpha: 1, duration: 400 });
      e.y += top ? -24 : 24; S.tweens.add({ targets: e, y: e.y + (top ? 24 : -24), duration: 450, ease: "Quad.easeOut" }); e.aggro = !0; e.ai && (e.ai.aggro = !0); out.push(e) } catch (er) {}
  }
  out.length && __nvAmb(S, "navio-e0.mp3", .7);
  return out;
}
const __nvAlive = a => (a || []).filter(e => e?.active && !e.dead && e.hp > 0).length;
/* ── a história: parte 3, o convés principal ── */
function __navioStory(S) {
  const st = S.__nvSt = { p: 3 }, T = 32;
  __nvLoadNpc(S, "camp-rapaz-1", () => {
    st.vigia = __nvNpc(S, "camp-rapaz-1", 68, 36, !0); st.vigia.setTint(0xb8c8d8);
    S.time.delayedCall(1400, () => {
      S.game.events.emit("ui:banner", __nvT(NV_L.ui.title), "#ffd27a");
      S.time.delayedCall(2200, () => { __nvObj(S, "o_conves"); st.w1 = __nvWave(S, 6, 62, 92) });
    });
  });
  S.events.on("update", st.U = () => {
    if (!S.scene.isActive() || S.player?.dead) return;
    if (st.p === 3 && st.w1 && !st.v1 && __nvAlive(st.w1) === 0) {          // convés limpo: falar com o vigia
      st.v1 = 1; __nvMark(S, st.vigia.x, st.vigia.y - 52);
      st.zv = __nvZone(S, st.vigia.x, st.vigia.y - 6, __L3("Falar com o vigia", "Talk to the lookout", "Hablar con el vigía"), z => { __nvUnzone(S, z); __nvMark(S); __nvSay(S, "n3_vigia", () => __nvLanterns(S)) });
    }
  });
  S.events.once("shutdown", () => S.events.off("update", st.U));
}
function __nvLanterns(S) {
  const st = S.__nvSt; st.lit = 0; __nvObj(S, "o_lanternas", " (0/3)"); S.game.events.emit("ui:banner", __nvT(NV_L.ui.o_lanternas).toUpperCase(), "#ffd27a");
  const L = S.__nv.lamps.slice(0, 3); L.forEach(g => { S.tweens.killTweensOf(g); g.setAlpha(.08) });
  L.forEach((g, i) => { const z = __nvZone(S, g.x, g.y + 70, __L3("Acender a lanterna", "Light the lantern", "Encender el farol"), z => {
    __nvUnzone(S, z); g.setAlpha(.6); S.tweens.add({ targets: g, alpha: { from: .45, to: .7 }, duration: 600, yoyo: !0, repeat: -1 }); st.lit++;
    S.game.audioEngine?.sfx?.("sfx-mage-fireball"); __nvObj(S, "o_lanternas", ` (${st.lit}/3)`);
    if (st.lit >= 3) { clearInterval(st.waveT); S.game.events.emit("ui:banner", __L3("CONVÉS SEGURO", "DECK SECURED", "CUBIERTA SEGURA"), "#9cf29c"); st.p = 4; S.time.delayedCall(2500, () => __nvBow(S)) } }) });
  // enquanto as lanternas não acendem, os esqueletos continuam subindo
  st.waveT = setInterval(() => { if (!S.scene.isActive() || st.p !== 3) return clearInterval(st.waveT); __nvAlive(st.wx) < 3 && (st.wx = __nvWave(S, 3, 56, 118)) }, 11000);
  S.events.once("shutdown", () => clearInterval(st.waveT));
}

/* ── parte 4: proa e gávea — esqueletos subindo pela corrente da âncora; o grumete preso no cesto do mastro da proa ── */
function __nvBow(S) {
  const st = S.__nvSt, T = 32, [mc, mr] = NV_MASTS[2], topY = (mr + 1) * T - 506;
  __nvObj(S, "o_gavea");
  __nvLoadNpc(S, "camp-rapaz-3", () => {
    st.grumete = __nvNpc(S, "camp-rapaz-3", mc, 0).setPosition(mc * T + 6, topY).setScale(.5).setDepth((mr + 1) * T + 6).setTint(0xd8c8a8);
    S.tweens.add({ targets: st.grumete, y: topY - 3, duration: 500, yoyo: !0, repeat: -1 });
    st.w4 = __nvWave(S, 6, 122, 136);
    st.U4 = () => { if (st.p !== 4 || st.z4 || __nvAlive(st.w4) > 0) return;
      __nvMark(S, mc * T, (mr + 2) * T - 20);
      st.z4 = __nvZone(S, mc * T + 30, (mr + 2) * T, __L3("Subir pelo cordame até a gávea", "Climb the rigging to the crow's nest", "Subir por la jarcia hasta la cofa"), z => {
        __nvUnzone(S, z); __nvMark(S); const cam = S.cameras.main; cam.stopFollow(); S.uiOpen = !0; S.player.setVelocity?.(0, 0);
        cam.pan(mc * T, topY + 40, 1100, "Sine.easeInOut", !0, (c, k) => { if (k < 1) return;
          __nvSay(S, "n4_grumete", () => { S.tweens.killTweensOf(st.grumete); S.tweens.add({ targets: st.grumete, y: (mr + 2) * T + 10, x: mc * T + 46, duration: 900, ease: "Quad.easeIn", onComplete: () => { st.grumete.setScale(.62).setDepth((mr + 2) * T + 10) } });
            cam.pan(S.player.x, S.player.y, 900, "Sine.easeInOut", !0, (c2, k2) => { if (k2 < 1) return; cam.startFollow(S.player, !0, .1, .1); S.uiOpen = !1; st.p = 5; S.time.delayedCall(800, () => __nvHelm(S)) }) }) });
      }) };
    S.events.on("update", st.U4); S.events.once("shutdown", () => S.events.off("update", st.U4));
  });
}
/* ── parte 5: popa — o leme travado deixa o navio jogando; girar 3 vezes, depois a cabine (diário do Scarps e a chave) ── */
function __nvHelm(S) {
  const st = S.__nvSt, T = 32; st.turns = 0; S.__nvSway = 3.2; __nvObj(S, "o_leme");
  const wheel = [30 * T + 16, 38 * T], go = () => {
    __nvMark(S, wheel[0], wheel[1] - 40);
    st.zh = __nvZone(S, wheel[0] + 26, wheel[1] + 10, __L3("Girar o leme", "Turn the helm", "Girar el timón"), z => {
      if (__nvAlive(st.wh) > 1) { S.game.events.emit("ui:banner", __L3("LIMPE A POPA ANTES", "CLEAR THE STERN FIRST", "LIMPIA LA POPA ANTES"), "#ff9a7a"); return }
      st.turns++; S.cameras.main.shake(260, .004); S.game.audioEngine?.sfx?.("sfx-door-open"); S.__nvSway = Math.max(1, 3.2 - st.turns * .8);
      __nvObj(S, "o_leme", ` (${st.turns}/3)`);
      if (st.turns < 3) { st.wh = __nvWave(S, 3, NV_X0 + 2, NV_QD - 2); return }
      __nvUnzone(S, z); __nvMark(S); S.__nvSway = 1; S.game.events.emit("ui:banner", __L3("O NAVIO ENDIREITOU", "THE SHIP STEADIED", "EL BARCO SE ENDEREZÓ"), "#9cf29c");
      const door = [NV_X0 * T + 4 * T, (NV_Y0 + 4) * T]; __nvMark(S, door[0], door[1] - 50);
      __nvZone(S, door[0], door[1] + 6, __L3("Entrar na cabine do capitão", "Enter the captain's cabin", "Entrar al camarote del capitán"), z2 => {
        __nvUnzone(S, z2); __nvMark(S);
        __nvSay(S, "n5_leme", () => { st.key = 1; S.game.events.emit("ui:banner", __L3("CHAVE DO PORÃO", "HOLD KEY", "LLAVE DE LA BODEGA"), "#ffd27a"); S.game.audioEngine?.sfx?.("sfx-item-pickup"); st.p = 6; S.time.delayedCall(2200, () => __nvLower(S)) });
      });
    });
  };
  st.wh = __nvWave(S, 5, NV_X0 + 2, NV_QD - 2); go();
}

/* ── descer: a câmera fica presa no interior, sem chuva; o porão tem o próprio som ── */
function __nvGo(S, A, c, r, cb) {
  const cam = S.cameras.main, T = 32; S.uiOpen = !0; cam.fadeOut(450, 0, 0, 0);
  S.time.delayedCall(470, () => {
    S.player.setPosition(c * T + 16, r * T + 16); S.player.setVelocity?.(0, 0);
    cam.setBounds(A.c0 * T, (A.r0 - 3) * T, (A.c1 - A.c0 + 1) * T, (A.r1 - A.r0 + 4) * T); cam.centerOn(S.player.x, S.player.y);
    S.__nv.rain.setVisible(!1); S.__nv.night.setAlpha(A === NV_HO ? 1.6 : 1.3); S.__nvInside = A === NV_HO ? "porao" : "inferior";
    A === NV_HO && S.game.audioEngine?.startAmbience?.("porao");
    S.__nvArea = null; cam.fadeIn(500); S.uiOpen = !1; cb?.();
  });
}
function __nvBoatTex(S) { if (S.textures.exists("nv-boat")) return; const t = S.textures.createCanvas("nv-boat", 64, 30), g = t.getContext();
  g.fillStyle = "#3a2414"; g.beginPath(); g.moveTo(2, 12); g.lineTo(62, 12); g.lineTo(54, 26); g.lineTo(10, 26); g.closePath(); g.fill(); g.fillStyle = "#5a3820"; g.fillRect(4, 12, 56, 3);
  g.fillStyle = "#d8d0c0"; for (const x of [16, 30, 44]) { g.fillRect(x, 2, 6, 10); g.fillStyle = "#1a1210"; g.fillRect(x + 1, 4, 2, 2); g.fillRect(x + 3, 4, 2, 2); g.fillStyle = "#d8d0c0" } t.refresh() }
/* ── parte 6: convés inferior — soltar o cozinheiro e afundar os botes de esqueletos pelas portinholas ── */
function __nvLower(S) {
  const st = S.__nvSt, T = 32; __nvObj(S, "o_inferior"); __nvMark(S, NV_HATCH[0] * T + T, NV_HATCH[1] * T - 10);
  __nvZone(S, NV_HATCH[0] * T + T, NV_HATCH[1] * T + 20, __L3("Descer ao convés inferior", "Go down to the lower deck", "Bajar a la cubierta inferior"), z => {
    __nvUnzone(S, z); __nvMark(S);
    __nvGo(S, NV_IN, NV_IN.c0 + 4, 90, () => {
      __nvObj(S, "o_inferior", ""); st.wi = __nvWaveIn(S, 4, NV_IN, 50, 96);
      __nvBoatTex(S); st.boats = NV_IN.cannons.slice(0, 3).map(c => { const b = S.add.image(c * T + 1.5 * T, (NV_IN.r0 + 1) * T - 44, "nv-boat").setDepth(-15).setScale(.8); S.tweens.add({ targets: b, y: b.y - 3, duration: 700 + Math.random() * 300, yoyo: !0, repeat: -1 }); return b });
      __nvLoadNpc(S, "camp-lavrador-2", () => { st.cook = __nvNpc(S, "camp-lavrador-2", 112, 91, !0).setTint(0xe0d0c0) });
      st.U6 = () => { if (st.p !== 6 || st.zc || __nvAlive(st.wi) > 0) return;
        const bx = NV_IN.gal * T - 6, by = 90 * T; __nvMark(S, bx, by - 40);
        st.zc = __nvZone(S, bx - 20, by + 10, __L3("Tirar a barricada da cozinha", "Clear the galley barricade", "Quitar la barricada de la cocina"), z2 => {
          __nvUnzone(S, z2); __nvMark(S); S.game.audioEngine?.sfx?.("sfx-wood-attack");
          st.cook?.setPosition(bx - 50, by + 20).setFlipX(!0);
          __nvSay(S, "n6_cozinheiro", () => __nvCannons(S));
        }) };
      S.events.on("update", st.U6); S.events.once("shutdown", () => S.events.off("update", st.U6));
    });
  });
}
function __nvWaveIn(S, n, A, c0, c1) {
  const out = [], types = ["SKELETON", "SKELETON_WARRIOR", "SKELETON_SPEARMAN", "GHOST"];
  for (let i = 0; i < n; i++) { const c = Math.round(c0 + Math.random() * (c1 - c0)), r = A.r0 + 2 + Math.floor(Math.random() * (A.r1 - A.r0 - 3)); if (S.level.__organicGrid[r]?.[c] !== 0) continue;
    try { const e = S.spawnEnemy(types[i % types.length], c, r, { eliteRoll: !1 }); if (!e) continue; e.setAlpha(0); S.tweens.add({ targets: e, alpha: 1, duration: 500 }); e.aggro = !0; e.ai && (e.ai.aggro = !0); out.push(e) } catch (er) {} }
  return out;
}
function __nvCannons(S) {
  const st = S.__nvSt, T = 32; st.fired = 0; __nvObj(S, "o_inferior", " (0/3)");
  NV_IN.cannons.slice(0, 3).forEach((c, i) => { const x = c * T + 1.5 * T, y = (NV_IN.r0 + 2) * T + 16;
    __nvZone(S, x, y + 8, __L3("Disparar o canhão", "Fire the cannon", "Disparar el cañón"), z => {
      __nvUnzone(S, z); st.fired++; S.cameras.main.shake(300, .008); S.game.audioEngine?.sfx?.("sfx-heavy-smash"); S.game.audioEngine?.sfx?.("sfx-archer-explosive-arrow");
      const b = st.boats[i], fl = S.add.image(x, (NV_IN.r0 + 1) * T - 44, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffa040).setScale(.9).setDepth(-14);
      S.tweens.add({ targets: fl, alpha: 0, scale: 1.6, duration: 500, onComplete: () => fl.destroy() });
      S.time.delayedCall(250, () => { S.tweens.killTweensOf(b); S.tweens.add({ targets: b, y: b.y + 18, alpha: 0, angle: 18, duration: 1200, onComplete: () => b.destroy() }) });
      __nvObj(S, "o_inferior", ` (${st.fired}/3)`);
      if (st.fired >= 3) { S.game.events.emit("ui:banner", __L3("BOTES AFUNDADOS", "BOATS SUNK", "BOTES HUNDIDOS"), "#9cf29c"); st.p = 7; S.time.delayedCall(2000, () => __nvHold(S)) }
    }) });
}
/* ── parte 7: o porão — o Scarps luta ao seu lado contra o que sai da fenda; depois Morvan ── */
function __nvRiftTex(S) { if (S.textures.exists("nv-rift")) return; const t = S.textures.createCanvas("nv-rift", 128, 160), g = t.getContext();
  for (let k = 0; k < 6; k++) { g.fillStyle = `rgba(${150 + k * 15},${40 + k * 10},${220 + k * 5},${.18 + k * .1})`; g.beginPath(); g.ellipse(64, 80, 54 - k * 8, 74 - k * 11, 0, 0, 6.28); g.fill() }
  g.fillStyle = "#12051e"; g.beginPath(); g.ellipse(64, 80, 14, 34, 0, 0, 6.28); g.fill(); t.refresh() }
function __nvHold(S) {
  const st = S.__nvSt, T = 32; __nvObj(S, "o_porao"); __nvMark(S, NV_IN.ladder[0] * T + T, NV_IN.ladder[1] * T - 10);
  const goDown = () => __nvGo(S, NV_HO, NV_HO.c0 + 4, 104, () => {
    __nvRiftTex(S); const [rc, rr] = NV_HO.rift;
    st.rift = S.add.image(rc * T + 16, rr * T + 16, "nv-rift").setDepth(rr * T + 40).setBlendMode(j.BlendModes.ADD);
    S.tweens.add({ targets: st.rift, scaleX: { from: .9, to: 1.08 }, scaleY: { from: 1, to: 1.12 }, angle: { from: -3, to: 3 }, duration: 900, yoyo: !0, repeat: -1 });
    st.riftGl = S.add.image(rc * T + 16, rr * T + 16, "light").setBlendMode(j.BlendModes.ADD).setTint(0xa040ff).setScale(1.6).setAlpha(.6).setDepth(9001);
    const sc = () => { st.scarps = S.add.image(NV_HO.scarps[0] * T, NV_HO.scarps[1] * T + 30, "nv-scarps").setOrigin(.5, 1).setScale(.95).setFlipX(!0).setDepth(NV_HO.scarps[1] * T + 30);
      S.tweens.add({ targets: st.scarps, y: st.scarps.y - 2, duration: 500, yoyo: !0, repeat: -1 }); st.U7 = () => __nvHoldTick(S); S.events.on("update", st.U7); S.events.once("shutdown", () => S.events.off("update", st.U7)) };
    if (S.textures.exists("nv-scarps")) sc(); else { S.load.image("nv-scarps", "assets/pixel-art/navio/scarps-prov.png"); S.load.image("scarps-p-talk", "assets/pixel-art/navio/scarps-p-talk.png"); S.load.once("complete", sc); S.load.start() }
  });
  __nvZone(S, NV_IN.ladder[0] * T + T, NV_IN.ladder[1] * T + 10, __L3("Descer ao porão", "Go down to the hold", "Bajar a la bodega"), z => { __nvUnzone(S, z); __nvMark(S); goDown() });
}
function __nvHoldTick(S) {
  const st = S.__nvSt, T = 32, P = S.player; if (!P || st.p !== 7) return;
  // o Scarps ajuda: golpeia o inimigo mais perto dele
  if (st.scarps && (st.scd = (st.scd || 0) - S.game.loop.delta) <= 0) { st.scd = 1400; const near = (S.enemies?.getChildren?.() || []).filter(e => e.active && !e.dead && e.hp > 0 && Math.hypot(e.x - st.scarps.x, e.y - st.scarps.y) < 150).sort((a, b) => Math.hypot(a.x - st.scarps.x, a.y - st.scarps.y) - Math.hypot(b.x - st.scarps.x, b.y - st.scarps.y))[0];
    if (near) { try { near.takeDamage?.(st.boss === near ? 2 : 3, { x: Math.sign(near.x - st.scarps.x) || 1, y: 0 }) } catch (e) {} st.scarps.setFlipX(near.x < st.scarps.x); S.game.audioEngine?.sfx?.("sfx-sword-swing") } }
  if (!st.met && Math.hypot(P.x - st.scarps.x, P.y - st.scarps.y) < 260) { st.met = 1; __nvObj(S, "o_porao", ""); __nvSay(S, "n7_porao", () => { st.wv = 1; st.wh7 = __nvWaveIn(S, 5, NV_HO, 92, 108) }, 0, 2) }
  if (st.wv === 1 && __nvAlive(st.wh7) === 0) { st.wv = 2; st.wh7 = __nvWaveIn(S, 6, NV_HO, 90, 108) }
  if (st.wv === 2 && __nvAlive(st.wh7) === 0) { st.wv = 3;
    __nvSay(S, "n7_porao", () => { const [rc, rr] = NV_HO.rift; let e = null; try { e = S.spawnEnemy("SKELETON_LEGIONARY", rc - 3, rr, { elite: !0, eliteRoll: !1 }) } catch (er) {}
      if (!e) return; st.boss = e; e.maxHp = e.hp = Math.max(40, (e.maxHp || 10) * 9); e.setScale((e.scaleX || 1) * 1.6); e.setTint(0xc090ff); e.aggro = !0; e.ai && (e.ai.aggro = !0); try { e.eliteLabel?.setText?.("Morvan, o Afogado") } catch (er) {} __nvObj(S, "o_morvan"); S.cameras.main.shake(500, .006) }, 2, 4) }
  if (st.wv === 3 && st.boss && (!st.boss.active || st.boss.dead || st.boss.hp <= 0)) { st.wv = 4;
    S.cameras.main.shake(1200, .01); S.tweens.add({ targets: st.rift, scale: 1.5, duration: 900, yoyo: !0, repeat: 2 });
    S.time.delayedCall(900, () => __nvSay(S, "n7_kraken", () => __nvGoDeck(S, () => { st.scarps = null; S.time.delayedCall(600, () => __nvKraken(S)); S.time.delayedCall(5600, () => __nvSay(S, "n8_kraken")) }))) }
}
/* ── parte 8: o Kraken das Profundezas — três tentáculos rompem o convés; cada um tem a sua vida; a cabeça e a
   fenda ficam no mar ao lado da proa. A fenda só fecha quando os três caem. (arte procedural até o PixelLab) ── */
const NV_KR_PX = 1;   // 1 quando scripts/gerar_kraken_pixellab.py instalar assets/pixel-art/navio/kraken-cabeca.png (arte do PixelLab no lugar do desenho por código)
const NV_KR = { head: [125, 30.2], rift: [122, 27], tents: [[90, 0, "Esquerdo", "Left", "Izquierdo"], [101, 0, "Central", "Central", "Central"], [112, 0, "Direito", "Right", "Derecho"]] };
function __nvKrakenTex(S) {
  if (S.textures.exists("nv-kraken")) return;
  const t = S.textures.createCanvas("nv-kraken", 340, 250), g = t.getContext(); g.imageSmoothingEnabled = !1;
  const el = (x, y, rx, ry, c) => { g.fillStyle = c; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 6.28); g.fill() };
  el(170, 150, 150, 118, "#1c0712"); el(170, 146, 144, 112, "#5a1a3c"); el(150, 110, 96, 70, "#74264c"); el(130, 84, 46, 28, "#93406a");   // manto
  for (let k = 0; k < 26; k++) { const a = k * .91, r = 40 + (k * 37 % 90); el(170 + Math.cos(a) * r, 120 + Math.sin(a) * r * .7, 7 + (k % 3) * 3, 5 + (k % 2) * 2, "rgba(30,6,20,.45)") }   // manchas
  for (const sx of [-1, 1]) { const ex = 170 + sx * 64, ey = 182;
    el(ex, ey, 40, 30, "#1c0712"); el(ex, ey, 34, 25, "#ffcf3a"); el(ex, ey, 26, 19, "#ffe98a"); g.fillStyle = "#120408"; g.fillRect(ex - 5, ey - 22, 10, 44);
    el(ex - 12 * sx, ey - 10, 6, 5, "#fffbe0"); g.fillStyle = "#3a0c22"; g.beginPath(); g.moveTo(ex - 44, ey - 26 - sx * 0); g.lineTo(ex + 44, ey - 34 + sx * 10); g.lineTo(ex + 40, ey - 22); g.lineTo(ex - 40, ey - 16); g.closePath(); g.fill() }   // olhos + sobrancelha
  g.fillStyle = "#2a0a1a"; g.fillRect(0, 226, 340, 24);
  t.refresh();
}
function __nvAmbC(S, file, vol = 1) {   // como __nvAmb, mas guarda o áudio decodificado (golpes repetem muito)
  const E = S.game.audioEngine; if (!E?.ctx || !E.ambientBus) return; const C = window.__nvBufs || (window.__nvBufs = {});
  const go = b => { const s = E.ctx.createBufferSource(), g = E.ctx.createGain(); s.buffer = b; s.playbackRate.value = .93 + Math.random() * .14; g.gain.value = vol; s.connect(g); g.connect(E.ambientBus); s.start() };
  if (C[file] instanceof AudioBuffer) return go(C[file]); if (C[file]) return;
  C[file] = 1; fetch("assets/audio/ambient/bioma/" + file).then(r => r.arrayBuffer()).then(a => new Promise((ok, ko) => E.ctx.decodeAudioData(a, ok, ko))).then(b => { C[file] = b; go(b) }).catch(() => { C[file] = 0 });
}
function __nvGoDeck(S, cb) {
  const cam = S.cameras.main, T = 32; S.uiOpen = !0; cam.fadeOut(450, 0, 0, 0);
  S.time.delayedCall(470, () => {
    S.player.setPosition(84 * T, 38 * T); S.player.setVelocity?.(0, 0);
    cam.setBounds(0, 0, NV_C * T, (NV_Y1 + 12) * T); cam.centerOn(S.player.x, S.player.y);
    S.__nv.rain.setVisible(!0); S.__nv.night.setAlpha(1); S.__nvInside = null; S.game.audioEngine?.startAmbience?.("navio");
    S.__nvArea = null; cam.fadeIn(500); S.uiOpen = !1; cb?.();
  });
}
function __nvKraken(S) {
  const st = S.__nvSt, T = 32, cam = S.cameras.main; st.p = 8; __nvKrakenTex(S); __nvRiftTex(S);
  const K = st.kr = { tents: [], t: 0, done: !1 };
  S.__nvZoom = .9; cam.setFollowOffset(0, 120);
  // fenda no céu, atrás da cabeça, e a cabeça subindo do mar
  const [hc, hr] = NV_KR.head, [rc, rr] = NV_KR.rift;
  K.rift = S.add.image(rc * T, rr * T, "nv-rift").setDepth(-6).setScale(2.4, 2).setBlendMode(j.BlendModes.ADD).setAlpha(0);
  K.riftGl = S.add.image(rc * T, rr * T, "light").setBlendMode(j.BlendModes.ADD).setTint(0xa040ff).setScale(4).setAlpha(0).setDepth(-6);
  S.tweens.add({ targets: [K.rift, K.riftGl], alpha: { from: 0, to: .9 }, duration: 1600 });
  S.tweens.add({ targets: K.rift, angle: { from: -4, to: 4 }, duration: 1300, yoyo: !0, repeat: -1 });
  K.head = S.add.image(hc * T, hr * T + 420, "nv-kraken").setOrigin(.5, 1).setDepth(-5).setScale(.92);
  if (NV_KR_PX) { const sw = () => S.textures.exists("nv-kraken-px") && K.head?.active && K.head.setTexture("nv-kraken-px").setScale(470 / S.textures.get("nv-kraken-px").getSourceImage().width);
    if (S.textures.exists("nv-kraken-px")) sw(); else { S.load.image("nv-kraken-px", "assets/pixel-art/navio/kraken-cabeca.png"); S.load.once("complete", sw); S.load.start() } }
  // linha d'água: um pedaço do mar (mesma textura, alinhada) cobre a parte de baixo da cabeça, com espuma por cima
  const WL = hr * T, SX0 = hc * T - 330, SW = 660; K.wl = WL;
  K.seaSeg = S.add.tileSprite(SX0, WL, SW, 260, "nv-sea").setOrigin(0).setDepth(-4.6);
  K.crSeg = S.add.tileSprite(SX0, WL, SW, 260, "nv-crest").setOrigin(0).setDepth(-4.55).setAlpha(.7);
  K.water = S.add.graphics().setDepth(-4.5);
  K.deco = [-1, 1].map(sx => { const hx = hc * T, hy = hr * T; return { ax: hx + sx * 110, ay: hy + 6, rx: hx + sx * 175, railY: hy - 30, dx: hx + sx * 235, dy: hy + 14, grow: 0, k: 0, lift: 0, sway: sx * 2, g: S.add.graphics().setDepth(-5) } });
  S.time.delayedCall(700, () => { __nvAmbC(S, "kraken-emerge.mp3", 1); cam.shake(1400, .008);
    for (let q = 0; q < 46; q++) { const sx = hc * T + (Math.random() - .5) * 360, p = S.add.rectangle(sx, hr * T, 3 + Math.random() * 5, 3 + Math.random() * 5, q % 4 ? 0xe6f4fb : 0x9cc8e0).setDepth(-4.4); S.tweens.add({ targets: p, x: sx + (Math.random() - .5) * 120, y: hr * T - 60 - Math.random() * 160, alpha: 0, duration: 900 + Math.random() * 700, delay: Math.random() * 1400, ease: "Quad.easeOut", onComplete: () => p.destroy() }) } });
  S.tweens.add({ targets: K.head, y: hr * T + 95, duration: 2400, delay: 700, ease: "Quad.easeOut", onComplete: () => {
    __nvAmbC(S, "kraken-roar.mp3", 1); S.tweens.add({ targets: K.head, y: K.head.y + 8, scaleX: K.head.scaleX * 1.04, duration: 1500, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" }) } });
  // os três tentáculos rompem o convés, um de cada vez
  const lv = Math.max(1, S.stats?.level || 1), HP = Math.round(38 + lv * 8);
  NV_KR.tents.forEach(([c, r, pt, en, es], i) => S.time.delayedCall(3400 + i * 650, () => {
    const rr0 = __nvEdge(c)[0], railY = rr0 * T - 58, rx = c * T + 16, tn = { i, rx, railY, ax: rx - 54, ay: railY - 26, dx: rx + 40, dy: (rr0 + 2.8) * T, hpMax: HP, name: __L3("Tentáculo " + pt, en + " Tentacle", "Tentáculo " + es), st: "rise", k: 0, lift: 0, grow: 0, cd: 2600 + i * 900, sway: Math.random() * 6 };
    tn.bx = tn.dx; tn.by = tn.dy;
    __nvAmbC(S, "kraken-emerge.mp3", .7); S.time.delayedCall(350, () => { __nvAmbC(S, "kraken-slam.mp3", .9); cam.shake(380, .01) });
    for (let s2 = 0; s2 < 16; s2++) { const p = S.add.rectangle(tn.ax, tn.ay, 3 + Math.random() * 4, 3, 0xd8eef8).setDepth(9200); S.tweens.add({ targets: p, x: tn.ax + (Math.random() - .5) * 120, y: tn.ay - 30 - Math.random() * 80, alpha: 0, duration: 600 + Math.random() * 400, ease: "Quad.easeOut", onComplete: () => p.destroy() }) }
    tn.g = S.add.graphics().setDepth(tn.dy + 24); tn.tel = S.add.graphics().setDepth(tn.dy - 40); const bx = tn.dx, by = tn.dy;
    tn.lab = S.add.text(tn.rx, tn.railY - 150, tn.name, { fontFamily: "Georgia, serif", fontStyle: "bold", fontSize: "13px", color: "#ffe6c0", stroke: "#100806", strokeThickness: 4 }).setOrigin(.5, 1).setDepth(9600);
    tn.bar = S.add.graphics().setDepth(9600);
    // corpo que recebe os golpes: um inimigo do jogo, parado e invisível, na base do tentáculo
    let e = null; try { e = S.spawnEnemy("SKELETON_WARRIOR", Math.floor(bx / T), Math.floor(by / T), { eliteRoll: !1 }) } catch (er) {}
    if (e) { e.maxHp = e.hp = HP; e.setAlpha(.01); e.shadow?.setVisible(!1); e.hpBar?.setVisible?.(!1); e.setScale((e.scaleX || 1) * 1.7); e.body && (e.body.immovable = !0, e.body.pushable = !1);
      const th = e.takeDamage.bind(e); e.takeDamage = (n, d, kb) => { const m = tn.st === "down" ? 1.6 : 1; th(Math.max(1, Math.round(n * m)), null, 0); tn.hitT = 1; if (Math.random() < .35) __nvAmbC(S, "kraken-hurt.mp3", .55) };
      e.update = function () { if (this.dead) return; this.setPosition(tn.bx, tn.by); this.setVelocity?.(0, 0); this.setDepth(tn.by) };
      e.__nvTent = 1 }
    tn.e = e; K.tents.push(tn);
    if (i === 0) S.game.events.emit("boss:spawned", __L3("Kraken das Profundezas", "Kraken of the Deep", "Kraken de las Profundidades"), __L3("Guardião da Fenda", "Warden of the Rift", "Guardián de la Grieta"));
    if (i === 2) { __nvObj(S, "o_kraken", " (0/3)"); __nvObj(S, "o_kraken") }
  }));
  K.U = (tm, dms) => __nvKrakenTick(S, tm, Math.min(dms, 50));
  S.events.on("update", K.U); S.events.once("shutdown", () => { S.events.off("update", K.U); S.__nvZoom = null; cam.setFollowOffset(0, 0) });
}
function __nvTentPts(tn) {   // arco do mar, por cima da amurada, até a ponta no convés (ou no alvo / no alto)
  const N = 22, out = [], g = tn.grow ?? 1, tx = tn.tx ?? tn.dx, ty = tn.ty ?? tn.dy, k = tn.k, L = tn.lift;
  const ex = tn.dx + (tx - tn.dx) * k, ey = tn.dy + (ty - tn.dy) * k - L * 190, P0 = [tn.ax, tn.ay + (1 - g) * 90], P1 = [tn.rx - 22, tn.railY - 70 - L * 130], P2 = [ex + (tn.rx - ex) * .45, Math.min(ey, tn.railY) - 50 - L * 90], P3 = [ex, ey];
  const n = Math.max(2, Math.round(N * Math.min(1, g)));
  for (let i = 0; i <= n; i++) { const s = i / N, u = 1 - s; let x = u * u * u * P0[0] + 3 * u * u * s * P1[0] + 3 * u * s * s * P2[0] + s * s * s * P3[0], y = u * u * u * P0[1] + 3 * u * u * s * P1[1] + 3 * u * s * s * P2[1] + s * s * s * P3[1];
    x += Math.sin(tn.sway + s * 5) * 7 * s; y += Math.cos(tn.sway * .8 + s * 4) * 4 * s; out.push([x, y]) }
  return out;
}
function __nvTentDraw(S, tn) {
  const g = tn.g; g.clear(); const pts = __nvTentPts(tn); if (pts.length < 3) return; const N = 22, hit = tn.hitT > 0;
  const R = s => 30 * Math.pow(1 - s, .6) + 9;
  const C = hit ? [0xff9ab8, 0xffc0d8, 0xffe0ec] : [0x58205e, 0x93408c, 0xe0868a];
  for (let i = 0; i < pts.length; i++) g.fillStyle(0x1a0612, 1).fillCircle(pts[i][0], pts[i][1], R(i / N) + 3);
  for (let i = 0; i < pts.length; i++) g.fillStyle(C[0], 1).fillCircle(pts[i][0], pts[i][1] + R(i / N) * .12, R(i / N));
  for (let i = 0; i < pts.length; i++) { const r = R(i / N); g.fillStyle(C[1], 1).fillCircle(pts[i][0], pts[i][1] - r * .18, r * .8) }
  for (let i = 0; i < pts.length; i++) { const r = R(i / N); g.fillStyle(C[2], 1).fillCircle(pts[i][0] - r * .25, pts[i][1] - r * .45, r * .32) }
  // ventosas grandes do lado de baixo do arco
  for (let i = 1; i < pts.length - 1; i += 2) { const s = i / N, [x0, y0] = pts[i - 1], [x1, y1] = pts[i + 1], dx = x1 - x0, dy = y1 - y0, d = Math.hypot(dx, dy) || 1; let nx = -dy / d, ny = dx / d; if (ny < 0) { nx = -nx; ny = -ny }
    const r = R(s), sx = pts[i][0] + nx * r * .55, sy = pts[i][1] + ny * r * .55, rs = r * .42 + 1.5;
    g.fillStyle(0x7a2a18, 1).fillCircle(sx, sy, rs + 1.5); g.fillStyle(0xf2a878, 1).fillCircle(sx, sy, rs); g.fillStyle(0xd06a44, 1).fillCircle(sx, sy, rs * .55); g.fillStyle(0x6a1e10, 1).fillCircle(sx, sy, rs * .22) }
  // espuma onde sai do mar e gotas pingando
  const t = S.time.now; g.fillStyle(0xd8eef8, .7); for (let q = -3; q <= 3; q++) g.fillRect(tn.ax + q * 12 - 5, tn.ay + 8 + Math.sin(t / 200 + q) * 3, 10, 3);
  if (tn.grow >= 1) for (let q = 0; q < 3; q++) { const p = pts[Math.min(pts.length - 1, 8 + q * 4)], fy = ((t / 6 + q * 97) % 60); g.fillStyle(0xbfe4f4, .8 - fy / 80).fillRect(p[0] + 4 * q - 4, p[1] + R(.4) * .8 + fy, 2, 4) }
  tn.topY = Math.min(...pts.map(p => p[1]));
}
function __nvKrakenTick(S, tm, dms) {
  const st = S.__nvSt, K = st.kr, P = S.player, T = 32; if (!K || K.done || !P) return; const dt = dms / 1000; K.t += dt;
  // água batendo na cabeça
  if (K.head) { const w = K.water, sea = S.__nv?.sea, cr = S.__nv?.crest; w.clear();
    if (sea) { K.seaSeg.tilePositionX = sea.tilePositionX + K.seaSeg.x; K.seaSeg.tilePositionY = sea.tilePositionY + K.seaSeg.y; K.crSeg.tilePositionX = cr.tilePositionX + K.crSeg.x; K.crSeg.tilePositionY = cr.tilePositionY + K.crSeg.y }
    const x0 = K.seaSeg.x, wl = K.wl, hx = K.head.x, hw = K.head.displayWidth * .5;
    // borda ondulada do mar (cobre a reta do recorte) e espuma batendo no corpo
    for (let x = x0; x < x0 + K.seaSeg.width; x += 6) { const yy = wl + Math.sin(tm / 380 + x * .045) * 4 + Math.sin(tm / 210 + x * .11) * 2; w.fillStyle(0x0d2a44, 1).fillRect(x, yy, 6, wl - yy + 8) }
    for (let x = hx - hw; x < hx + hw; x += 10) { const near = 1 - Math.abs(x - hx) / hw, yy = wl - 2 + Math.sin(tm / 260 + x * .07) * 4; w.fillStyle(0xe6f4fb, .45 + .45 * near * Math.abs(Math.sin(tm / 300 + x))).fillRect(x, yy, 9, 3); near > .3 && w.fillStyle(0xbfe0f0, .5 * near).fillRect(x + 3, yy - 3 - near * 3 * Math.abs(Math.sin(tm / 170 + x * .3)), 3, 3) }
    for (let x = x0 + 8; x < x0 + K.seaSeg.width; x += 26) { const yy = wl + 14 + Math.sin(tm / 500 + x) * 6; w.fillStyle(0xcfe6f2, .25 + .2 * Math.sin(tm / 330 + x)).fillRect(x, yy, 16, 2) }
    if ((K.spl = (K.spl || 0) - dms) <= 0) { K.spl = 260 + Math.random() * 300; const sx = hx + (Math.random() - .5) * hw * 1.8; for (let q = 0; q < 5; q++) { const p = S.add.rectangle(sx, wl, 3, 3, 0xe6f4fb).setDepth(-4.4); S.tweens.add({ targets: p, x: sx + (Math.random() - .5) * 40, y: wl - 18 - Math.random() * 30, alpha: 0, duration: 520 + Math.random() * 300, ease: "Quad.easeOut", onComplete: () => p.destroy() }) } } }
  if (K.deco && !K.decoOff && !NV_KR_PX) for (const d of K.deco) { if (K.t > 3) d.grow = Math.min(1, d.grow + dt * .8); d.sway += dt * 1.3; d.lift = .25 + Math.sin(K.t * .9 + d.ax) * .2; __nvTentDraw(S, d) }
  if (S.uiOpen) { for (const tn of K.tents) __nvTentDraw(S, tn); return }
  let alive = 0, hp = 0, max = 0;
  for (const tn of K.tents) {
    const e = tn.e, dead = !e || e.dead || e.hp <= 0; max += tn.hpMax; hp += dead ? 0 : Math.max(0, e.hp); tn.hitT = Math.max(0, (tn.hitT || 0) - dt * 6); tn.sway += dt * (1.6 + (tn.enr || 0) * .8);
    if (dead && tn.st !== "gone" && tn.st !== "dying") { tn.st = "dying"; tn.tel.clear(); __nvAmbC(S, "kraken-retract.mp3", .9); S.cameras.main.shake(300, .006); tn.lab.setColor("#8a8a8a"); K.tents.forEach(o => o !== tn && (o.enr = (o.enr || 0) + 1)); S.game.events.emit("ui:banner", tn.name.toUpperCase() + " " + __L3("CORTADO!", "SEVERED!", "¡CORTADO!"), "#9cf29c") }
    if (!dead) alive++;
    if (tn.st === "rise") { tn.grow = Math.min(1, tn.grow + 1.6 * dt); tn.grow >= 1 && (tn.st = "idle") }
    else if (tn.st === "dying") { tn.k = Math.max(0, tn.k - dt * 3); tn.lift = Math.max(0, tn.lift - dt * 3); tn.grow = Math.max(0, tn.grow - dt * 1.2); if (tn.grow <= 0) { tn.st = "gone"; tn.g.clear(); tn.bar.clear(); tn.lab.setAlpha(.5) } }
    else if (tn.st === "idle") { tn.cd -= dms * (1 + (tn.enr || 0) * .45); tn.bx = tn.dx; tn.by = tn.dy;
      if (tn.cd <= 0 && Math.hypot(P.x - tn.rx, P.y - tn.railY) < 420) { tn.st = "tel"; tn.tt = 0; const vx = P.x - tn.dx, vy = P.y - tn.dy, d = Math.hypot(vx, vy) || 1, rch = Math.min(d, 260); tn.tx = tn.dx + vx / d * rch; tn.ty = tn.dy + vy / d * rch; __nvAmbC(S, "kraken-hurt.mp3", .35) } else if (tn.cd <= 0) tn.cd = 500 }
    else if (tn.st === "tel") { tn.tt += dt; const D = 1.05 - (tn.enr || 0) * .15, q = Math.min(1, tn.tt / D); tn.lift = Math.min(1, tn.lift + dt * 2.4); tn.k = q * .35;
      tn.tel.clear().fillStyle(0xff2020, .14 + q * .26).fillEllipse(tn.tx, tn.ty, 80 + q * 26, 34 + q * 12).lineStyle(2, 0xff5040, .5 + q * .4).strokeEllipse(tn.tx, tn.ty, 108, 46);
      tn.tel.fillStyle(0xff2020, .07 + q * .1); for (let s2 = .15; s2 < 1; s2 += .12) tn.tel.fillEllipse(tn.dx + (tn.tx - tn.dx) * s2, tn.dy + (tn.ty - tn.dy) * s2, 44, 20);
      if (tn.tt >= D) { tn.st = "slam"; tn.tt = 0 } }
    else if (tn.st === "slam") { tn.k = Math.min(1, tn.k + dt * 8); tn.lift = Math.max(0, tn.lift - dt * 9);
      if (tn.k >= 1 && tn.lift <= 0 && !tn.hitDone) { tn.hitDone = 1; tn.tel.clear(); __nvAmbC(S, "kraken-slam.mp3", 1); S.cameras.main.shake(260, .012);
        const vx = tn.tx - tn.dx, vy = tn.ty - tn.dy, L2 = vx * vx + vy * vy || 1, u = Math.max(0, Math.min(1.1, ((P.x - tn.dx) * vx + (P.y - tn.dy) * vy) / L2)), cx = tn.dx + vx * u, cy = tn.dy + vy * u;
        if (Math.hypot(P.x - cx, (P.y - cy) * 1.4) < 44) { try { P.takeDamage?.(2, { x: Math.sign(vx) || 1, y: Math.sign(vy) || 0 }) } catch (er) {} }
        for (let s2 = 0; s2 < 10; s2++) { const p = S.add.rectangle(tn.tx, tn.ty, 4 + Math.random() * 6, 3, s2 % 3 ? 0xb07a40 : 0xd8eef8).setDepth(9200); S.tweens.add({ targets: p, x: tn.tx + (Math.random() - .5) * 120, y: tn.ty - 20 - Math.random() * 50, alpha: 0, duration: 500 + Math.random() * 300, onComplete: () => p.destroy() }) }
        tn.st = "down"; tn.tt = 0; tn.hitDone = 0; tn.bx = tn.tx; tn.by = tn.ty } }
    else if (tn.st === "down") { tn.tt += dt; if (tn.tt > 1.6 - (tn.enr || 0) * .25) tn.st = "up" }
    else if (tn.st === "up") { tn.k = Math.max(0, tn.k - dt * 2.2); tn.bx = tn.dx; tn.by = tn.dy; if (tn.k <= 0) { tn.st = "idle"; tn.cd = 2200 + Math.random() * 1600; tn.tx = tn.ty = null } }
    __nvTentDraw(S, tn);
    // barra de vida sobre cada tentáculo
    if (tn.st !== "gone") { const bw = 92, x = tn.rx - bw / 2, y = (tn.topY ?? tn.railY) - 30, f = dead ? 0 : Math.max(0, e.hp) / tn.hpMax; tn.lab.setPosition(tn.rx, y - 3);
      tn.bar.clear().fillStyle(0x100806, .9).fillRect(x - 2, y - 2, bw + 4, 11).fillStyle(0x3a0a10, 1).fillRect(x, y, bw, 7).fillStyle(f > .35 ? 0xd8323a : 0xff7a2a, 1).fillRect(x, y, bw * f, 7).fillStyle(0xffffff, .25).fillRect(x, y, bw * f, 2) }
  }
  if (K.tents.length === 3) {
    S.game.events.emit("boss:hp", hp, max, 1);
    const cut = K.tents.filter(t => !t.e || t.e.dead || t.e.hp <= 0).length; if (cut !== K.cut) { K.cut = cut; __nvObj(S, "o_kraken", ` (${cut}/3)`) }
    if (alive === 0 && K.tents.every(t => t.st === "gone")) __nvKrakenEnd(S);
  }
}
function __nvKrakenEnd(S) {
  const st = S.__nvSt, K = st.kr, cam = S.cameras.main; if (K.done) return; K.done = !0;
  try { S.scene.get("UI")?.bossBar?.hide?.() } catch (e) {}
  __nvAmbC(S, "kraken-sink.mp3", 1); cam.shake(1600, .006); S.tweens.killTweensOf(K.head);
  S.tweens.add({ targets: K.head, y: K.head.y + 280, duration: 2600, ease: "Quad.easeIn", onComplete: () => { K.head.destroy(); K.water.destroy(); K.seaSeg.destroy(); K.crSeg.destroy() } });
  K.deco?.forEach(d => S.tweens.add({ targets: d, grow: 0, duration: 1800, onUpdate: () => __nvTentDraw(S, d), onComplete: () => d.g.destroy() })); K.decoOff = 1;
  S.game.events.emit("ui:banner", __L3("O KRAKEN AFUNDOU", "THE KRAKEN SANK", "EL KRAKEN SE HUNDIÓ"), "#ffd27a");
  S.time.delayedCall(2800, () => __nvSay(S, "n8_kfim", () => __nvSay(S, "n7_fim", () => {
    cam.flash(700, 220, 180, 255); S.tweens.add({ targets: [K.rift, K.riftGl], scale: 0, alpha: 0, duration: 1600, ease: "Quad.easeIn" });
    S.game.events.emit("ui:banner", __L3("A FENDA SE FECHOU", "THE RIFT IS CLOSED", "LA GRIETA SE CERRÓ"), "#c9a0ff"); __nvObj(S, null); st.p = 9;
    K.tents.forEach(t => { t.lab.destroy(); t.bar.destroy(); t.tel.destroy() });
    S.__nvZoom = null; cam.setFollowOffset(0, 0);
    S.time.delayedCall(3200, () => S.game.events.emit("ui:banner", __L3("O CORVO DO MAR ESTÁ SALVO", "THE SEA RAVEN IS SAVED", "EL CUERVO DEL MAR ESTÁ A SALVO"), "#ffd27a"));
  })));
}
/* ── ganchos na cena Game ── */
if (typeof Sd !== "undefined" && !Sd.prototype.__nvHook) {
  Sd.prototype.__nvHook = 1;
  const C0 = Sd.prototype.create;
  Sd.prototype.create = function (...a) { const r = C0.apply(this, a); try { if (this.isNavio) { __navioSetup(this); __navioStory(this) } } catch (e) { console.warn("[navio]", e) } return r };
}
window.__navioNow = function (cls) {
  const g = window.__DED_GAME; if (!g) return;
  g.scene.getScenes(!0).forEach(s => { const k = s.sys.settings.key; k !== "LazyMaps" && g.scene.stop(k) });
  g.scene.start("Game", { isNavio: !0, originMode: "campaign", endless: !1, depth: 1, slot: g.registry.get("save:slot") || 1, classId: String(cls || window.__heroCls || "WARRIOR").toUpperCase() });
};
window.__buildNavioLevel = __buildNavioLevel;
window.__nvDbg = { bow: S => __nvBow(S), helm: S => __nvHelm(S), lanterns: S => __nvLanterns(S), lower: S => __nvLower(S), hold: S => __nvHold(S), kraken: S => { S.__nvSt.p = 8; __nvKraken(S); S.time.delayedCall(5000, () => __nvSay(S, "n8_kraken")) } };
