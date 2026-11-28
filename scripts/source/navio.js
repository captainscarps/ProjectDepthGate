/* ══ Missão do navio do Capitão Scarps (p216.151+) — etapa 1: o navio em alto-mar ════════════════════════════════
   Fase própria dentro da cena Game (como as Cavernas Dorf): o herói da campanha com todas as habilidades.
   • __buildNavioLevel: grade de colisão do convés (proa à direita, popa elevada à esquerda, mastros, leme, grade
     do porão, canhões, carga) — ~5 telas de comprimento — e o mar em volta (bloqueado).
   • __navioBake: desenha o navio (tábuas, amurada, casco com vigias acesas, tombadilho, escada, grade, canhões,
     barris e caixotes) num canvas só, provisório até a arte do PixelLab.
   • Em volta: mar em camadas animadas (fundo escuro, ondas, cristas), espuma batendo no casco, esteira na popa,
     mastros com vergas, velas e cordame (altos, com profundidade), chuva, relâmpagos e balanço do navio.
   Entrada de teste: window.__navioNow("WARRIOR"). */
const NV_C = 160, NV_R = 78, NV_X0 = 22, NV_X1 = 140, NV_Y0 = 33, NV_Y1 = 45, NV_QD = 46, NV_ZOOM = 1.15;   // limites do convés (tiles)
const NV_MASTS = [[60, 39], [88, 39], [114, 39]];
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
/* ── desenho do navio (provisório, procedural) ── */
function __navioBake(B) {
  const S = B.scene; if (!B.level?.__organicGrid) return !1;
  for (let r = 0; r < B.rows; r++) for (let c = 0; c < B.cols; c++) B.grid[r][c] = B.level.__organicGrid[r]?.[c] ?? 1;
  const T = typeof dt !== "undefined" ? dt : 32, ox = (NV_X0 - 4) * T, oy = (NV_Y0 - 6) * T, W = (NV_X1 - NV_X0 + 10) * T, H = (NV_Y1 - NV_Y0 + 16) * T;
  const key = "nvb-" + Date.now(), tx = S.textures.createCanvas(key, W, H), g = tx.getContext(); g.imageSmoothingEnabled = !1;
  let sd = 1234567; const rnd = () => (sd = sd * 1664525 + 1013904223 >>> 0) / 4294967296;
  const X = c => c * T - ox, Y = r => r * T - oy, rgb = (r, g2, b) => `rgb(${r | 0},${g2 | 0},${b | 0})`;
  const E = c => __nvEdge(Math.min(NV_X1, Math.max(NV_X0, c))), STEP = .25;
  const deckPath = (off = 0) => { g.beginPath(); for (let c = NV_X0; c <= NV_X1; c += STEP) { const rr = E(c); g.lineTo(X(c), Y(rr[0]) - off) } for (let c = NV_X1; c >= NV_X0; c -= STEP) { const rr = E(c); g.lineTo(X(c), Y(rr[1]) + off) } g.closePath() };
  // casco (lateral à vista, embaixo do convés) — tábuas escuras, faixa de vigias acesas, bordas de ferro
  const hullH = 4 * T;
  g.save(); g.beginPath();
  for (let c = NV_X0; c <= NV_X1; c += STEP) { const rr = E(c); g.lineTo(X(c), Y(rr[1])) }
  for (let c = NV_X1; c >= NV_X0; c -= STEP) { const rr = E(c), k = Math.max(0, (c - 118) / 22); g.lineTo(X(c) - k * 30, Y(rr[1]) + hullH * (1 - k * .85)) }
  g.closePath(); g.clip();
  for (let y = Y(NV_Y0); y < Y(NV_Y1) + hullH + 40; y += 12) { const v = 52 + rnd() * 14; g.fillStyle = rgb(v + 18, v * .62, v * .38); g.fillRect(0, y, W, 11); g.fillStyle = rgb(28, 16, 10); g.fillRect(0, y + 11, W, 1) }
  for (let x = X(NV_X0) + 40; x < X(NV_X1) - 60; x += 150) { g.fillStyle = rgb(120, 120, 128); g.fillRect(x, Y(NV_Y1), 8, hullH) }   // bordas de ferro
  for (let x = X(NV_X0) + 100; x < X(NV_X1) - 120; x += 150) {   // vigias com luz
    const y = Y(NV_Y1) + hullH * .42; g.fillStyle = rgb(70, 44, 24); g.fillRect(x - 16, y - 14, 32, 28); g.fillStyle = rgb(255, 196, 92); g.fillRect(x - 11, y - 9, 22, 18); g.fillStyle = rgb(120, 70, 30); g.fillRect(x - 1, y - 9, 2, 18); g.fillRect(x - 11, y - 1, 22, 2) }
  g.fillStyle = "rgba(0,0,0,.35)"; g.fillRect(0, Y(NV_Y1) + hullH - 26, W, 40);
  g.restore();
  // convés: tábuas compridas em fileiras, emendas desencontradas e pregos
  g.save(); deckPath(); g.clip();
  for (let y = Y(NV_Y0) - 4; y < Y(NV_Y1) + 4; y += 16) {
    let x = X(NV_X0) - rnd() * 120;
    while (x < X(NV_X1) + 20) { const L = 90 + rnd() * 140, v = 118 + rnd() * 22; g.fillStyle = rgb(v + 22, v * .66, v * .38); g.fillRect(x, y, L, 15);
      g.fillStyle = rgb(v + 40, v * .8, v * .48); g.fillRect(x, y, L, 2); g.fillStyle = rgb(62, 36, 18); g.fillRect(x + L - 1, y, 1, 15); g.fillStyle = rgb(48, 30, 18); g.fillRect(x + 4, y + 7, 2, 2); g.fillRect(x + L - 7, y + 7, 2, 2); x += L }
    g.fillStyle = rgb(58, 34, 18); g.fillRect(X(NV_X0), y + 15, W, 1);
  }
  // tombadilho (popa): madeira mais escura, parapeito com balaústres, degraus na escada
  g.fillStyle = "rgba(40,20,8,.28)"; g.fillRect(X(NV_X0), Y(NV_Y0), X(NV_QD) - X(NV_X0), Y(NV_Y1) - Y(NV_Y0));
  for (let r = NV_Y0 + 1; r < NV_Y1; r++) { if (r >= 37 && r <= 40) continue; g.fillStyle = rgb(90, 52, 24); g.fillRect(X(NV_QD), Y(r), T, T); g.fillStyle = rgb(140, 88, 44); g.fillRect(X(NV_QD) + 4, Y(r), 6, T); g.fillRect(X(NV_QD) + 22, Y(r), 6, T); g.fillStyle = rgb(60, 32, 14); g.fillRect(X(NV_QD), Y(r) + T - 3, T, 3) }
  for (let k = 0; k < 4; k++) { g.fillStyle = rgb(150 - k * 12, 96 - k * 8, 50 - k * 4); g.fillRect(X(NV_QD) - 8 + k * 10, Y(37), 10, 4 * T) }
  g.restore();
  // amurada (borda de cima com balaústres; borda de baixo grossa)
  const line = (side, dy, w, col) => { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); for (let c = NV_X0; c <= NV_X1; c += STEP) { const rr = E(c); g.lineTo(X(c), Y(rr[side]) + dy) } g.stroke() };
  for (let c = NV_X0; c <= NV_X1 - .5; c += 1.6) { const rr = E(c), y = Y(rr[0]); g.fillStyle = rgb(120, 74, 36); g.fillRect(X(c) + 6, y - 18, 9, 20); g.fillStyle = rgb(70, 40, 18); g.fillRect(X(c) + 13, y - 18, 2, 20) }   // balaústres
  line(0, 2, 5, rgb(70, 40, 18)); line(0, -22, 11, rgb(96, 58, 28)); line(0, -26, 3, rgb(150, 96, 48));
  line(1, 2, 16, rgb(110, 66, 30)); line(1, -5, 3, rgb(160, 104, 52)); line(1, 10, 3, rgb(60, 34, 16));
  { const rr = E(NV_X1); g.fillStyle = rgb(90, 52, 24); g.beginPath(); g.moveTo(X(NV_X1) - 6, Y(rr[0]) - 24); g.lineTo(X(NV_X1) + 90, Y(rr[0]) - 40); g.lineTo(X(NV_X1) + 90, Y(rr[0]) - 32); g.lineTo(X(NV_X1) - 6, Y(rr[0]) - 12); g.fill() }   // gurupés
  for (let r = NV_Y0; r <= NV_Y1; r++) { g.fillStyle = rgb(100, 60, 28); g.fillRect(X(NV_X0) - 12, Y(r), 14, T); g.fillStyle = rgb(150, 96, 48); g.fillRect(X(NV_X0) - 12, Y(r), 3, T) }
  // cabine do capitão (parede do fundo da popa com porta e janelas)
  { const x = X(NV_X0 + 1), y = Y(NV_Y0 + 1), w = 6 * T, h = 3 * T; g.fillStyle = rgb(78, 46, 22); g.fillRect(x, y, w, h); for (let yy = y; yy < y + h; yy += 12) { g.fillStyle = rgb(92, 56, 28); g.fillRect(x, yy, w, 10) }
    g.fillStyle = rgb(40, 22, 10); g.fillRect(x + w / 2 - 18, y + h - 64, 36, 64); g.fillStyle = rgb(200, 150, 60); g.fillRect(x + w / 2 + 10, y + h - 34, 4, 4);
    for (const wx of [x + 24, x + w - 52]) { g.fillStyle = rgb(255, 196, 96); g.fillRect(wx, y + 30, 28, 22); g.fillStyle = rgb(70, 40, 18); g.fillRect(wx + 13, y + 30, 2, 22); g.fillRect(wx, y + 40, 28, 2) } }
  // leme
  { const cx = X(30) + T / 2, cy = Y(38) + T; g.fillStyle = rgb(80, 46, 20); g.fillRect(cx - 6, cy - 4, 12, 30); g.strokeStyle = rgb(130, 82, 38); g.lineWidth = 6; g.beginPath(); g.arc(cx, cy - 20, 22, 0, 6.28); g.stroke();
    g.lineWidth = 4; for (let a = 0; a < 8; a++) { g.beginPath(); g.moveTo(cx, cy - 20); g.lineTo(cx + Math.cos(a * .785) * 30, cy - 20 + Math.sin(a * .785) * 30); g.stroke() } g.fillStyle = rgb(180, 130, 60); g.beginPath(); g.arc(cx, cy - 20, 6, 0, 6.28); g.fill() }
  // grade do porão
  { const x = X(86), y = Y(41), w = 5 * T, h = 2 * T; g.fillStyle = rgb(60, 36, 18); g.fillRect(x - 6, y - 6, w + 12, h + 12); g.fillStyle = rgb(14, 10, 10); g.fillRect(x, y, w, h); g.fillStyle = rgb(110, 70, 34);
    for (let xx = x; xx <= x + w; xx += 20) g.fillRect(xx - 3, y, 6, h); for (let yy = y; yy <= y + h; yy += 20) g.fillRect(x, yy - 3, w, 6); g.fillStyle = rgb(140, 140, 150); for (const [ax, ay] of [[x - 4, y - 4], [x + w - 4, y - 4], [x - 4, y + h - 4], [x + w - 4, y + h - 4]]) g.fillRect(ax, ay, 8, 8) }
  // canhões (nas duas amuradas)
  const cannon = (c, r, down) => { const x = X(c), y = Y(r) + (down ? 6 : 0); g.fillStyle = rgb(70, 44, 22); g.fillRect(x + 6, y + 8, 3 * T - 20, 18); g.fillStyle = rgb(40, 40, 46); g.fillRect(x + 10, y + (down ? 10 : 0), 3 * T - 28, 14); g.fillStyle = rgb(70, 70, 80); g.fillRect(x + 10, y + (down ? 10 : 0), 3 * T - 28, 4); g.fillStyle = rgb(24, 24, 28); g.fillRect(x + 3 * T - 22, y + (down ? 8 : -2), 10, 18);
    g.fillStyle = rgb(30, 30, 34); g.beginPath(); g.arc(x + 14, y + 28, 6, 0, 6.28); g.arc(x + 3 * T - 26, y + 28, 6, 0, 6.28); g.fill() };
  for (const c of [58, 70, 96, 106]) { cannon(c, NV_Y1 - 2, !0); cannon(c, NV_Y0 + 1, !1) }
  // barris e caixotes
  const barrel = (x, y) => { g.fillStyle = rgb(110, 62, 28); g.fillRect(x + 3, y, 26, 30); g.fillStyle = rgb(140, 84, 40); g.fillRect(x + 6, y, 6, 30); g.fillStyle = rgb(80, 80, 88); g.fillRect(x + 3, y + 6, 26, 3); g.fillRect(x + 3, y + 21, 26, 3); g.fillStyle = rgb(70, 40, 18); g.fillRect(x + 3, y + 28, 26, 2) };
  const crate = (x, y, w, h) => { g.fillStyle = rgb(150, 100, 52); g.fillRect(x, y, w, h); g.strokeStyle = rgb(90, 56, 26); g.lineWidth = 3; g.strokeRect(x + 1.5, y + 1.5, w - 3, h - 3); g.beginPath(); g.moveTo(x + 3, y + 3); g.lineTo(x + w - 3, y + h - 3); g.stroke(); g.fillStyle = rgb(190, 136, 74); g.fillRect(x + 2, y + 2, w - 4, 3) };
  for (const [c, r, w, h] of B.level.__nvCargo) { if (w >= 2) { crate(X(c), Y(r), w * T, h * T * .8); barrel(X(c) + w * T - 10, Y(r) + h * T * .5) } else barrel(X(c), Y(r)) }
  // cordas enroladas e baldes espalhados no chão
  for (const [c, r] of [[64, 37], [80, 41], [104, 38], [38, 36], [122, 39]]) { const x = X(c), y = Y(r); g.strokeStyle = rgb(176, 140, 84); g.lineWidth = 3; for (let k = 0; k < 3; k++) { g.beginPath(); g.ellipse(x + 16, y + 16, 14 - k * 4, 9 - k * 2.5, 0, 0, 6.28); g.stroke() } }
  tx.refresh();
  S.add.image(ox, oy, key).setOrigin(0).setDepth(-2);
  B.groundLayer?.setVisible(!1); B.wallLayer?.setVisible(!1);
  S.__nvShip = { ox, oy, W, H, T, hullH };
  return !0;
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
  for (const [c, r] of NV_MASTS) { const mx = c * T, top = (r + 1) * T - 540; for (let k = -3; k <= 3; k++) { if (!k) continue; ropes.lineBetween(mx + k * 26, NV_Y0 * T - 20, mx + k * 4, top + 60); ropes.lineBetween(mx + k * 22, NV_Y1 * T - 4, mx + k * 3, top + 90) } }
  // lanternas acesas nos mastros e na popa (luzes do jogo, se houver o sistema)
  const lamps = [[60, 36], [88, 36], [114, 36], [24, 35], [44, 43]].map(([c, r]) => { const x = c * T, y = r * T; const gl = S.add.image(x, y, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffb050).setScale(.55).setAlpha(.55).setDepth(9e3); S.tweens.add({ targets: gl, alpha: { from: .4, to: .65 }, duration: 600 + Math.random() * 400, yoyo: !0, repeat: -1 }); return gl });
  // chuva (na tela) e relâmpagos
  const cam = S.cameras.main, rain = S.add.graphics().setScrollFactor(0).setDepth(9500), drops = Array.from({ length: 160 }, () => [Math.random() * cam.width, Math.random() * cam.height, 6 + Math.random() * 8]);
  const night = S.add.rectangle(0, 0, cam.width * 3, cam.height * 3, 0x061020, .28).setOrigin(0).setScrollFactor(0).setDepth(9400);
  const flash = S.add.rectangle(0, 0, cam.width * 3, cam.height * 3, 0xdfe8ff, 0).setOrigin(0).setScrollFactor(0).setDepth(9450);
  let nextBolt = 4000;
  S.__nv = { sea, crest, crest2, foam, wake, masts, ropes, lamps, rain, drops, night, flash };
  S.events.on("update", S.__nvUpd = (t, dms) => {
    const dt2 = Math.min(dms, 50) / 1000;
    sea.tilePositionX += 18 * dt2; sea.tilePositionY = Math.sin(t / 2600) * 10; crest.tilePositionX += 34 * dt2; crest.tilePositionY = Math.sin(t / 1800) * 14; crest2.tilePositionX -= 12 * dt2; crest2.tilePositionY += 6 * dt2;
    cam.zoom !== NV_ZOOM && cam.setZoom(NV_ZOOM);
    // balanço: a câmera inclina devagar (o mar parece subir e descer em volta)
    cam.setRotation(Math.sin(t / 2300) * .012 + Math.sin(t / 900) * .003);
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
function __nvSay(S, scene, done) {
  const rows = NV_L?.scenes?.[scene] || []; if (!rows.length || typeof __dlg !== "function") { done?.(); return }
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
    if (st.lit >= 3) { clearInterval(st.waveT); S.game.events.emit("ui:banner", __L3("CONVÉS SEGURO", "DECK SECURED", "CUBIERTA SEGURA"), "#9cf29c"); st.p = 4; S.time.delayedCall(2500, () => __nvObj(S, "o_gavea")) } }) });
  // enquanto as lanternas não acendem, os esqueletos continuam subindo
  st.waveT = setInterval(() => { if (!S.scene.isActive() || st.p !== 3) return clearInterval(st.waveT); __nvAlive(st.wx) < 3 && (st.wx = __nvWave(S, 3, 56, 118)) }, 11000);
  S.events.once("shutdown", () => clearInterval(st.waveT));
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
