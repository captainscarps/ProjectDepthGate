/* ══ Missão do navio do Capitão Scarps (p216.151+) — etapa 1: o navio em alto-mar ════════════════════════════════
   Fase própria dentro da cena Game (como as Cavernas Dorf): o herói da campanha com todas as habilidades.
   • __buildNavioLevel: grade de colisão do convés (proa à direita, popa elevada à esquerda, mastros, leme, grade
     do porão, canhões, carga) — ~5 telas de comprimento — e o mar em volta (bloqueado).
   • __navioBake: desenha o navio (tábuas, amurada, casco com vigias acesas, tombadilho, escada, grade, canhões,
     barris e caixotes) num canvas só, provisório até a arte do PixelLab.
   • Em volta: mar em camadas animadas (fundo escuro, ondas, cristas), espuma batendo no casco, esteira na popa,
     mastros com vergas, velas e cordame (altos, com profundidade), chuva, relâmpagos e balanço do navio.
   Entrada de teste: window.__navioNow("WARRIOR"). */
const NV_C = 160, NV_R = 114, NV_X0 = 22, NV_X1 = 140, NV_Y0 = 33, NV_Y1 = 45, NV_QD = 46, NV_ZOOM = 1.15;
/* p216.174: câmera mais perto do herói (no celular mais ainda); dentro do navio, mais perto que no convés */
const __nvMob = S => { if (S.__nvMobV) return !0; try { return S.__nvMobV = S.game.device.os.desktop === !1 || S.game.inputManager?.device === "touch" } catch (e) { return !1 } };   // uma vez no toque, fica (a câmera não pula)
const __nvZoom = (S, inside) => inside ? (__nvMob(S) ? 2 : 1.85) : (__nvMob(S) ? 1.8 : 1.6);   // limites do convés (tiles)
const NV_MASTS = [[60, 39], [88, 39], [114, 39]];
/* interiores (na mesma fase, fora da vista do convés; a câmera fica presa dentro deles) */
const NV_IN = { c0: 30, c1: 118, r0: 84, r1: 95, gal: 104, cannons: [50, 62, 74, 86], ladder: [100, 93] };   // convés inferior
const NV_HO = { c0: 40, c1: 120, r0: 99, r1: 110, rift: [112, 104], scarps: [105, 105] };                      // porão
const NV_HATCH = [64, 42];
/* p216.173: peças soltas do pacote espalhadas pelo convés (com colisão, menos a boia e a âncora presas na amurada) */
const NV_DECO = [["ring", 44, 35], ["bucket", 72, 43], ["ring", 110, 35], ["anchor", 126, 37], ["stool", 33, 43], ["bucket", 34, 43], ["barrelopen", 92, 36], ["coil2", 93, 36.4], ["fishbarrel", 117, 37], ["stool", 84, 43], ["bucket", 108, 43], ["crate", 128, 41], ["barrel", 129, 42], ["table", 40, 41]];
/* lanternas da missão: em postes no convés, longe das velas (antes ficavam no alto dos mastros, escondidas atrás delas) */
const NV_LAMPS = [[66, 41], [80, 38], [102, 41]];
/* p216.177: forma de navio do pacote — popa arredondada (o convés começa em NV_XS, atrás da cabine) e proa longa que
   afina até a ponta do gurupés; o casco desce mais no meio e sobe na popa e na proa (__nvHullB) */
const NV_XS = 16;
function __nvEdge(c) {   // bordas do convés (linhas, com fração) em cada coluna
  if (c < NV_XS || c > NV_X1) return null;
  const mid = (NV_Y0 + NV_Y1) / 2, H0 = (NV_Y1 - NV_Y0) / 2, s0 = NV_X0 + 3, tip = 104;
  if (c < s0) { const k = (s0 - c) / (s0 - NV_XS), h = H0 * Math.sqrt(Math.max(0, 1 - Math.pow(k, 2.4))); return [mid - h, mid + h] }
  if (c <= tip) return [NV_Y0, NV_Y1];
  const k = (c - tip) / (NV_X1 - tip), h = H0 * (1 - Math.pow(k, 1.7)); return [mid - h, mid + h];
}
function __nvHullB(c) {   // fundo do casco (linhas) em cada coluna
  const e = __nvEdge(Math.min(NV_X1, Math.max(NV_XS, c))), sm = t => { t = Math.max(0, Math.min(1, t)); return t * t * (3 - 2 * t) };
  let p = 1; if (c < NV_X0 + 8) p = .5 + .5 * sm((c - NV_XS) / (NV_X0 + 8 - NV_XS)); if (c > 96) p = Math.min(p, 1 - .88 * Math.pow((c - 96) / (NV_X1 - 96), 1.35));
  return e[1] + 4.6 * p;
}
/* p216.178: canvas grande vira pedaços de 1024 px — muitos celulares não aceitam textura com mais de 4096 px, e
   pedaços fora da tela não são desenhados (corte da câmera). Chaves fixas: ao voltar ao navio, os antigos saem. */
function __nvChunks(S, cv, x, y, depth, tag) {   // p216.179: os pedaços ficam num atlas só (2 por linha) — menos trocas de textura
  const out = [], CW = 1024, n = Math.ceil(cv.width / CW), cols = Math.min(2, n), rows = Math.ceil(n / cols), H = cv.height;
  S.textures.exists(tag) && S.textures.remove(tag);
  const t = S.textures.createCanvas(tag, CW * cols, H * rows), g = t.getContext(); g.imageSmoothingEnabled = !1;
  for (let i = 0; i < n; i++) { const sx = i * CW, w = Math.min(CW, cv.width - sx), ax = (i % cols) * CW, ay = Math.floor(i / cols) * H;
    g.drawImage(cv, sx, 0, w, H, ax, ay, w, H); t.add("p" + i, 0, ax, ay, w, H) }
  t.refresh();
  for (let i = 0; i < n; i++) out.push(S.add.image(x + i * CW, y, tag, "p" + i).setOrigin(0).setDepth(depth));
  cv.width = cv.height = 0; return out }
const __nvCv = (w, h) => { const c = document.createElement("canvas"); c.width = w; c.height = h; const g = c.getContext("2d"); g.imageSmoothingEnabled = !1; return [c, g] };
function __nvDeckRow(c) { const e = __nvEdge(c); return e && [Math.round(e[0]), Math.round(e[1])] }
function __buildNavioLevel(cfg = {}) {
  const C = NV_C, R = NV_R, grid = Array.from({ length: R }, () => new Array(C).fill(1));
  // p216.178: andável onde se vê chão — de baixo da parede do fundo (a fileira junto a ela era barreira invisível) até
  // antes da capa da amurada da frente (antes dava para andar por baixo dela e, na proa, sobre o casco)
  for (let c = 0; c < C; c++) { const e = __nvEdge(c); if (!e) continue; for (let r = Math.ceil(e[0] - .75); r <= Math.floor(e[1] - 1.5); r++) grid[r][c] = 0 }
  const block = (c0, r0, w, h) => { for (let r = r0; r < r0 + h; r++) for (let c = c0; c < c0 + w; c++) if (grid[r]?.[c] !== undefined) grid[r][c] = 1 };
  // tombadilho (popa elevada): parapeito na borda, escada no meio
  for (let r = NV_Y0; r < NV_Y1; r++) if (r < 37 || r > 40) grid[r][NV_QD] = 1;
  block(30, 38, 1, 2);                                     // leme
  block(NV_X0 + 1, NV_Y0, 7, 4);                           // cabine do capitão (parede do fundo)
  for (const [c, r] of NV_MASTS) block(c, r, 1, 1);         // pé do mastro (o poste fica no meio da casa)
  block(86, 41, 4, 2);                                     // grade do porão (fechada)
  const cargo = [[52, 34, 2, 2], [54, 36, 1, 1], [76, 42, 2, 2], [100, 34, 3, 2], [118, 41, 2, 2], [66, 34, 2, 1], [36, 42, 2, 2]];   // canhões, carga e peças: bloqueio pelo desenho
  for (const [c, r] of NV_LAMPS) block(c, r, 1, 1);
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
/* p216.171: paleta do pacote "Time Fantasy — Ships" (o que ainda é desenhado à mão — amuradas, escada, cabine — casa com a arte) */
const NVP = { pl: [184, 126, 80], plL: [199, 153, 92], plD: [108, 60, 74], plS: [157, 95, 62], rl: [157, 95, 62], rlL: [199, 153, 92], ol: [53, 64, 72],
  ir: [111, 116, 128], irL: [185, 190, 200], irD: [59, 63, 72], hu: [125, 86, 67], huL: [157, 95, 62], huD: [108, 60, 74], rp: [201, 154, 90], rpL: [232, 192, 124], rpD: [122, 83, 38],
  win: [255, 194, 90], winD: [255, 150, 46], red: [176, 35, 42], redD: [122, 20, 24], bone: [240, 230, 208] };
const __c = (a, k = 0) => `rgb(${Math.max(0, Math.min(255, a[0] + k)) | 0},${Math.max(0, Math.min(255, a[1] + k * .7)) | 0},${Math.max(0, Math.min(255, a[2] + k * .45)) | 0})`;
const NV_TF = ["cabinfront", "bowsprit", "figure", "stool", "table", "deck", "deck2", "hull", "wall", "wallport", "port", "portglass", "mast", "mastside", "flag", "wheel", "cannon", "cannonv", "ball", "balls", "anchor", "coil", "coil2", "bucket",
  "grate", "hatchopen", "crate", "crates", "barrel", "barrelopen", "barrels", "fishbarrel", "ring", "lantern", "sea0", "sea1", "sea2", "sea3"];
function __nvTF(S, k) { const t = S.textures.exists("nvt-" + k) && S.textures.get("nvt-" + k); return t ? t.getSourceImage() : null }
if (typeof Sd !== "undefined" && !Sd.prototype.__nvTfHook) { Sd.prototype.__nvTfHook = 1;
  const P0 = Sd.prototype.preload; Sd.prototype.preload = function () { const r = P0 ? P0.apply(this, arguments) : void 0;
    // p216.183: o "Continuar" chega como fase da floresta e só vira navio no create (ajustes.js) — sem contar esse caso as
    // peças do pacote não carregavam e o navio aparecia com quadrados verdes e o convés liso
    const d = this.scene.settings.data || {}, cont = !d.isDorfCave && !d.isRift && !d.endless && d.restore?.navioCp?.on && d.restore.navioCp.p < 9;
    try { if (d.isNavio || cont) for (const k of NV_TF) this.textures.exists("nvt-" + k) || this.load.image("nvt-" + k, "assets/pixel-art/navio/tf/" + k + ".png") } catch (e) {}
    return r } }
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
  const T = typeof dt !== "undefined" ? dt : 32, ox = (NV_XS - 4) * T, oy = (NV_Y0 - 6) * T, W = (NV_X1 - NV_XS + 10) * T, H = (NV_Y1 - NV_Y0 + 8) * T;
  const [gcv, g] = __nvCv(W, H);
  let sd = 1234567; const rnd = () => (sd = sd * 1664525 + 1013904223 >>> 0) / 4294967296;
  const X = c => c * T - ox, Y = r => r * T - oy, R = (col, x, y, w, h) => { g.fillStyle = typeof col === "string" ? col : __c(col); g.fillRect(x, y, w, h) };
  const E = c => __nvEdge(Math.min(NV_X1, Math.max(NV_XS, c))), STEP = .25;
  const deckPath = () => { g.beginPath(); for (let c = NV_XS; c <= NV_X1; c += STEP) { const rr = E(c); g.lineTo(X(c), Y(rr[0])) } for (let c = NV_X1; c >= NV_XS; c -= STEP) { const rr = E(c); g.lineTo(X(c), Y(rr[1]) + 6) } g.closePath() };
  // ── convés: tábuas alaranjadas, contorno escuro, brilho em cima, veios e pregos claros
  g.save(); deckPath(); g.clip();
  const dk = __nvTF(S, "deck"), dk2 = __nvTF(S, "deck2");
  if (dk) { g.fillStyle = g.createPattern(dk, "repeat"); g.fillRect(0, 0, W, H);
    if (dk2) for (let k = 0; k < 60; k++) { const c = NV_X0 + 2 + (rnd() * (NV_X1 - NV_X0 - 4) | 0), r = NV_Y0 + 1 + (rnd() * (NV_Y1 - NV_Y0 - 1) | 0); g.drawImage(dk2, X(c), Y(r)) } }
  else { R(NVP.plD, 0, 0, W, H) }
  // tombadilho (popa) mais escuro + escada com corrimão
  g.fillStyle = "rgba(60,24,6,.22)"; g.fillRect(X(NV_XS), Y(NV_Y0), X(NV_QD) - X(NV_XS), Y(NV_Y1) - Y(NV_Y0) + 8);
  for (let r = NV_Y0; r < NV_Y1; r++) { if (r >= 37 && r <= 40) continue; const x = X(NV_QD), y = Y(r); R(NVP.ol, x, y, T, T); R(NVP.rl, x + 2, y, T - 4, T); R(NVP.rlL, x + 2, y, 4, T); R(NVP.ol, x + 14, y, 3, T) }
  for (let k = 0; k < 4; k++) { const x = X(NV_QD) - 30 + k * 12, y = Y(37); R(NVP.ol, x, y, 12, 4 * T); R(__c(NVP.pl, 18 - k * 8), x + 1, y, 10, 4 * T); R(__c(NVP.plL, 10 - k * 6), x + 1, y, 10, 2) }
  for (const r of [36.6, 41]) { const x = X(NV_QD) - 34, y = Y(r); R(NVP.ol, x, y - 30, 8, 34); R(NVP.rlL, x + 2, y - 30, 4, 32); R(NVP.ir, x - 2, y - 34, 12, 6); R(NVP.irL, x - 1, y - 34, 10, 2) }
  /* p216.173: detalhes — tábuas com tons diferentes, manchas de sal e de piche, poças da chuva com reflexo, sarjeta
     escura junto às amuradas e a sombra da amurada do fundo sobre o convés */
  if (dk) {
    for (let y = Y(NV_Y0) - 8; y < Y(NV_Y1) + 8; y += 8) { let x = X(NV_X0) - rnd() * 200;
      while (x < X(NV_X1) + 40) { const L = 48 + (rnd() * 6 | 0) * 32, k = rnd(); if (k < .3) { g.fillStyle = "rgba(40,16,24,.13)"; g.fillRect(x, y, L, 8) } else if (k > .78) { g.fillStyle = "rgba(255,226,170,.08)"; g.fillRect(x, y, L, 8) } x += L } }
    for (let k = 0; k < 70; k++) { const x = X(NV_X0 + 2 + rnd() * (NV_X1 - NV_X0 - 6)), y = Y(NV_Y0 + 1.3 + rnd() * (NV_Y1 - NV_Y0 - 2.3)), w = 14 + rnd() * 40;
      g.fillStyle = rnd() < .5 ? "rgba(30,14,22,.09)" : "rgba(220,230,220,.06)"; g.beginPath(); g.ellipse(x, y, w, w * .35, 0, 0, 6.28); g.fill() }
    for (let k = 0; k < 26; k++) { const x = X(NV_X0 + 3 + rnd() * (NV_X1 - NV_X0 - 8)), y = Y(NV_Y0 + 2 + rnd() * (NV_Y1 - NV_Y0 - 3)), w = 18 + rnd() * 34;
      g.fillStyle = "rgba(60,90,130,.16)"; g.beginPath(); g.ellipse(x, y, w, w * .28, 0, 0, 6.28); g.fill();
      g.fillStyle = "rgba(190,215,240,.28)"; g.fillRect(x - w * .4, y - 2, w * .5, 2); g.fillRect(x + w * .1, y + 2, w * .25, 1) }
    const gr = g.createLinearGradient(0, Y(NV_Y0), 0, Y(NV_Y0) + 70); gr.addColorStop(0, "rgba(20,10,20,.55)"); gr.addColorStop(1, "rgba(20,10,20,0)"); g.fillStyle = gr; g.fillRect(0, Y(NV_Y0) - 4, W, 74);
    for (const sd of [0, 1]) { g.strokeStyle = "rgba(40,18,28,.55)"; g.lineWidth = 6; g.beginPath(); for (let c = NV_XS; c <= NV_X1; c += STEP) { const rr = E(c); g.lineTo(X(c), Y(rr[sd]) + (sd ? -4 : 8)) } g.stroke();
      g.strokeStyle = "rgba(255,220,160,.12)"; g.lineWidth = 1; g.beginPath(); for (let c = NV_XS; c <= NV_X1; c += STEP) { const rr = E(c); g.lineTo(X(c), Y(rr[sd]) + (sd ? -8 : 12)) } g.stroke() }
  }
  g.restore();
  // ── amurada do fundo (p216.177, como no pacote): parede interna de tábuas, cavernas de madeira e capa larga por cima
  const along = (side, dy, fn, stepPx) => { let acc = 0, px0 = null, py0 = null; for (let c = NV_XS; c <= NV_X1; c += .05) { const rr = E(c), px = X(c), py = Y(rr[side]) + dy; if (px0 != null) acc += Math.hypot(px - px0, py - py0); if (px0 == null || acc >= stepPx) { fn(px, py, c); acc = 0 } px0 = px; py0 = py } };
  const strip = (side, dy, w, col) => { g.strokeStyle = typeof col === "string" ? col : __c(col); g.lineWidth = w; g.beginPath(); for (let c = NV_XS; c <= NV_X1; c += STEP) { const rr = E(c); g.lineTo(X(c), Y(rr[side]) + dy) } g.stroke() };
  // faixas entre duas linhas paralelas (deslocadas na vertical): na curva da popa a parede não engorda para o mar
  const band = (side, d0, d1, col) => { g.fillStyle = typeof col === "string" ? col : __c(col); g.beginPath(); for (let c = NV_XS; c <= NV_X1; c += STEP) { const rr = E(c); g.lineTo(X(c), Y(rr[side]) + d0) } for (let c = NV_X1; c >= NV_XS; c -= STEP) { const rr = E(c); g.lineTo(X(c), Y(rr[side]) + d1) } g.closePath(); g.fill() };
  band(0, -44, 2, NVP.ol);
  for (let k = 0; k < 5; k++) { band(0, -40 + k * 8, -33 + k * 8, k % 2 ? NVP.hu : NVP.plS); band(0, -40 + k * 8, -39 + k * 8, NVP.plD) }
  strip(0, 1, 3, NVP.plD);
  along(0, 0, (x, y) => { R(NVP.ol, x - 6, y - 42, 12, 42); R(NVP.rl, x - 5, y - 42, 10, 41); R(NVP.rlL, x - 5, y - 42, 2, 41); R(NVP.plD, x + 3, y - 42, 2, 41) }, 96);
  strip(0, -44, 14, NVP.ol); strip(0, -45, 10, NVP.pl); strip(0, -48, 3, NVP.rlL); strip(0, -40, 2, NVP.plD);
  // ── cabine do capitão (p216.173): telhado de telhas com cumeeira e beiral, parede de tábuas com postes (pacote),
  //    porta funda, duas janelas de vidro acesas, placa e degrau; sombra no convés. As lanternas acesas vêm em __navioSetup.
  { const cf = __nvTF(S, "cabinfront"), wl = __nvTF(S, "wall"), pg = __nvTF(S, "portglass");
    const x = X(NV_X0 + 1), w = 7 * T, yb = Y(NV_Y0 + 4), hw = 132, yw = yb - hw, rh = 76, yr = yw - rh + 10;
    // sombra no convés
    const sg = g.createLinearGradient(0, yb, 0, yb + 26); sg.addColorStop(0, "rgba(15,8,16,.55)"); sg.addColorStop(1, "rgba(15,8,16,0)"); g.fillStyle = sg; g.fillRect(x - 10, yb, w + 20, 26);
    // parede: faixa de cima com tábuas e janelas, embaixo a frente do pacote (postes + porta)
    R(NVP.ol, x - 3, yw - 3, w + 6, hw + 6);
    if (wl) { g.save(); g.beginPath(); g.rect(x, yw, w, hw); g.clip(); for (let xx = x; xx < x + w; xx += wl.width) g.drawImage(wl, xx, yw - 30); g.restore() } else R(NVP.rl, x, yw, w, hw);
    if (cf) { R(NVP.ol, x, yb - cf.height - 2, w, 2); g.drawImage(cf, x + 3 * T - 80, yb - cf.height) }   // a porta do desenho fica alinhada com a porta da cabine (coluna 26)
    g.fillStyle = "rgba(0,0,0,.18)"; g.fillRect(x, yw, w, 10);
    for (const wx of [x + 22, x + w - 54]) { if (pg) { R(NVP.ol, wx - 3, yw + 14, 38, 38); g.drawImage(pg, wx, yw + 17); g.fillStyle = "rgba(255,196,96,.45)"; g.fillRect(wx + 7, yw + 24, 18, 18) } R(NVP.rlL, wx - 5, yw + 52, 42, 4); R(NVP.ol, wx - 5, yw + 56, 42, 2) }
    // placa com a âncora entre as janelas
    { const px = x + w / 2 - 22, py = yw + 16; R(NVP.ol, px, py, 44, 26); R(NVP.plL, px + 2, py + 2, 40, 22); R(NVP.rl, px + 2, py + 18, 40, 6); g.strokeStyle = __c(NVP.ol); g.lineWidth = 3; g.beginPath(); g.moveTo(px + 22, py + 6); g.lineTo(px + 22, py + 20); g.moveTo(px + 15, py + 10); g.lineTo(px + 29, py + 10); g.stroke(); g.beginPath(); g.arc(px + 22, py + 15, 7, .3, Math.PI - .3); g.stroke() }
    // telhado: telhas em fileiras, cumeeira e beiral que sobra dos lados
    for (let k = 0; k < 8; k++) { const yy = yr + k * 9, ex = 18 - k * 1.5; R(NVP.ol, x - ex - 2, yy, w + 2 * ex + 4, 11); for (let xx = x - ex; xx < x + w + ex; xx += 14) { R(k % 2 ? NVP.hu : [140, 82, 70], xx + (k % 2 ? 7 : 0), yy + 1, 13, 8); R(NVP.huL, xx + (k % 2 ? 7 : 0), yy + 1, 13, 2) } }
    R(NVP.ol, x - 18, yr - 6, w + 36, 9); R(NVP.rl, x - 16, yr - 5, w + 32, 6); R(NVP.rlL, x - 16, yr - 5, w + 32, 2);
    R(NVP.ol, x - 16, yw - 6, w + 32, 7); R(NVP.rlL, x - 14, yw - 5, w + 28, 2);
    // degrau na porta
    { const dx = x + 3 * T - 34; R(NVP.ol, dx, yb - 2, 68, 10); R(NVP.plL, dx + 2, yb - 1, 64, 4); R(NVP.rl, dx + 2, yb + 3, 64, 4) }
    S.__nvCabin = { x, w, yb, yw };
  }
  // ── leme (pacote)
  { const wh = __nvTF(S, "wheel"), cx = X(30) + T / 2, cy = Y(38) + T; if (wh) g.drawImage(wh, cx - wh.width / 2, cy + 26 - wh.height) }
  // ── grade do porão (duas grades do pacote) e a escotilha aberta para o convés inferior
  { const gr = __nvTF(S, "grate"); if (gr) for (const k of [0, 1]) g.drawImage(gr, X(86) + k * 2 * T, Y(41)) }
  { const ht = __nvTF(S, "hatchopen"); if (ht) g.drawImage(ht, X(NV_HATCH[0]), Y(NV_HATCH[1]) - T / 2) }
  // ── amurada da frente + casco (na frente do herói) — p216.177: casco do pacote, de tábuas que acompanham a curva do
  //    navio (afinam e sobem na proa, contornam a popa redonda), com duas cintas (verdugos), vigias e sombra na água.
  //    As tábuas são pintadas na metade da resolução e ampliadas 2x, no mesmo pixel da arte do pacote.
  let minB = 1e9, maxH = 0; for (let c = NV_XS; c <= NV_X1; c += STEP) { minB = Math.min(minB, E(c)[1]); maxH = Math.max(maxH, __nvHullB(c)) }
  const hullH = 4.6 * T, fk = "nvf-" + Date.now(), fy0 = Y(minB) - 44, FH = Math.ceil(Y(maxH) - fy0 + 24), [fcv, f] = __nvCv(W, FH);
  const FR = (col, x, y, w, h) => { f.fillStyle = typeof col === "string" ? col : __c(col); f.fillRect(x, y - fy0, w, h) };
  const topY = c => Y(E(c)[1]) - 30 - fy0, botY = c => Y(__nvHullB(c)) - fy0, colC = x => (x + ox) / T;
  { const hw = Math.ceil(W / 2), hh = Math.ceil(FH / 2), hc = document.createElement("canvas"); hc.width = hw; hc.height = hh; const h = hc.getContext("2d");
    const P = (col, x, y, w, ht) => { h.fillStyle = typeof col === "string" ? col : __c(col); h.fillRect(x, y, w, ht) };
    const N = 13, x0 = Math.floor(X(NV_XS) / 2), x1 = Math.ceil(X(NV_X1) / 2), hs = (a, b) => { let v = (a * 73856093 ^ b * 19349663) >>> 0; v = (v ^ v >>> 13) * 1274126177 >>> 0; return (v & 1023) / 1023 };
    for (let u = x0; u <= x1; u++) { const c = colC(u * 2); if (c < NV_XS || c > NV_X1) continue; const t0 = topY(c) / 2, b0 = botY(c) / 2, ht = b0 - t0; if (ht <= 1) continue;
      for (let i = 0; i < N; i++) { const ya = Math.round(t0 + ht * i / N), yb = Math.round(t0 + ht * (i + 1) / N); if (yb <= ya) continue;
        const L = 34 + (i * 7) % 23, seg = Math.floor((u + i * 29) / L), r = hs(i, seg), base = r < .33 ? NVP.hu : r < .8 ? NVP.plS : NVP.pl;
        P(base, u, ya, 1, yb - ya); P(NVP.plD, u, ya, 1, 1); if (r > .55 && yb - ya > 2) P(NVP.plS, u, ya + 1, 1, 1);
        if ((u + i * 29) % L === 0) P(NVP.plD, u, ya, 1, yb - ya) }
      // verdugos: cintas grossas e claras ao longo do casco
      for (const [ta, tb] of [[.1, .19], [.56, .63]]) { const ya = Math.round(t0 + ht * ta), yb = Math.max(ya + 2, Math.round(t0 + ht * tb)); P(NVP.ol, u, ya - 1, 1, yb - ya + 2); P(NVP.pl, u, ya, 1, yb - ya); P(NVP.plL, u, ya, 1, 1); P(NVP.plD, u, yb - 1, 1, 1) }
      // água: o fundo escurece e o contorno fecha o casco
      const gy = Math.round(t0 + ht * .72); for (let y = gy; y < b0; y++) { h.fillStyle = `rgba(16,10,24,${(.42 * (y - gy) / Math.max(1, b0 - gy)).toFixed(3)})`; h.fillRect(u, y, 1, 1) }
      P(NVP.ol, u, Math.round(b0) - 1, 1, 2) }
    // contorno da popa e da ponta da proa
    for (const cc of [NV_XS, NV_X1]) { const u = Math.round(X(cc) / 2), t0 = topY(cc) / 2, b0 = botY(cc) / 2; P(NVP.ol, u - (cc === NV_XS ? 1 : 0), Math.round(t0), 1, Math.round(b0 - t0) + 1) }
    f.drawImage(hc, 0, 0, hw * 2, hh * 2) }
  // vigias do pacote numa fileira entre os verdugos (acesas e apagadas), longe da popa e da proa
  { const po = __nvTF(S, "port"), pg = __nvTF(S, "portglass"); let k = 0;
    for (let c = NV_X0 + 7; c < 98; c += 4.5) { const t0 = topY(c), b0 = botY(c), y = t0 + (b0 - t0) * .38, x = X(c), lit = (k++ % 3) !== 1, im = lit ? pg : po; if (!im) continue;
      f.drawImage(im, x - im.width / 2, y - im.height / 2); if (lit) { f.fillStyle = "rgba(255,190,90,.38)"; f.fillRect(x - 8, y - 8, 16, 16) } } }
  // âncora pendurada perto da proa
  { const ax = X(110), ay = Y(E(110)[1]) + 40; FR(NVP.ol, ax - 26, ay - 26, 52, 12); FR(NVP.rl, ax - 25, ay - 25, 50, 10); f.strokeStyle = __c(NVP.irD); f.lineWidth = 7; f.beginPath(); f.moveTo(ax, ay - 14 - fy0); f.lineTo(ax, ay + 34 - fy0); f.moveTo(ax - 14, ay - fy0); f.lineTo(ax + 14, ay - fy0); f.stroke(); f.beginPath(); f.arc(ax, ay + 18 - fy0, 18, .2, Math.PI - .2); f.stroke(); f.strokeStyle = __c(NVP.irL); f.lineWidth = 2; f.beginPath(); f.moveTo(ax - 2, ay - 12 - fy0); f.lineTo(ax - 2, ay + 30 - fy0); f.stroke() }
  // capa da amurada da frente: larga e clara como no pacote, com cavernas de madeira por baixo
  const fstrip = (dy, w, col) => { f.strokeStyle = typeof col === "string" ? col : __c(col); f.lineWidth = w; f.beginPath(); for (let c = NV_XS; c <= NV_X1; c += STEP) { const rr = E(c); f.lineTo(X(c), Y(rr[1]) + dy - fy0) } f.stroke() };
  fstrip(-16, 34, NVP.ol); fstrip(-17, 30, NVP.plS); fstrip(-26, 12, NVP.pl); fstrip(-31, 4, NVP.plL); fstrip(-20, 2, NVP.plD); fstrip(-2, 3, NVP.plD);
  { let acc = 0, p0 = null; for (let c = NV_XS; c <= NV_X1; c += .05) { const rr = E(c), px = X(c), py = Y(rr[1]); if (p0) acc += Math.hypot(px - p0[0], py - p0[1]); if (!p0 || acc > 96) { acc = 0; FR(NVP.ol, px - 5, py - 18, 10, 16); FR(NVP.rl, px - 4, py - 18, 8, 15); FR(NVP.rlL, px - 4, py - 18, 2, 15) } p0 = [px, py] } }
  __nvChunks(S, fcv, ox, fy0 + oy, (NV_Y1 + 3) * T, "nvf");
  // ── peças com profundidade: barris, caixotes, baú, sacos, canhões, balas, cordas, bandeira
  const blk = (c, r) => { if (B.grid[r]?.[c] !== undefined) { B.grid[r][c] = 1; B.level.__organicGrid[r] && (B.level.__organicGrid[r][c] = 1) } };
  __nvProps(S); const put = (k, x, y, fl, fy, solid = !0) => { const im = S.add.image(x, y, S.textures.exists("nvt-" + k) ? "nvt-" + k : "nv-" + k).setOrigin(.5, 1).setDepth(y).setFlipX(!!fl).setFlipY(!!fy);
    g.fillStyle = "rgba(20,10,16,.35)"; g.beginPath(); g.ellipse(x - ox, y - 2 - oy, im.width * .45, Math.max(3, im.width * .14), 0, 0, 6.28); g.fill();
    if (solid) { const w = im.displayWidth, h = im.displayHeight, x0 = x - w * .36, x1 = x + w * .36, yb = y - 4, yt = y - Math.min(h * .45, 40);   // p216.178: bloqueia a base do que está desenhado
      let c0 = Math.floor((x0 + 6) / T), c1 = Math.floor((x1 - 6) / T); if (c1 < c0) c0 = c1 = Math.floor(x / T);
      for (let r = Math.floor((yt + 4) / T); r <= Math.floor(yb / T); r++) for (let c = c0; c <= c1; c++) blk(c, r) }
    return im };
  const pick = a => a[(rnd() * a.length) | 0];
  for (const [c, r, w, h] of B.level.__nvCargo) { const x = c * T, y = (r + h) * T; if (w >= 2) { put(pick(["crates", "crate"]), x + 16, y); put(pick(["barrels", "barrel", "fishbarrel"]), x + w * T - 10, y + 2); h >= 2 && put("barrel", x + 20, y - 34) } else put(pick(["barrel", "barrelopen"]), x + 16, y + 2) }
  for (const c of [58, 70, 96, 106]) { put("cannonv", c * T + 48, (NV_Y1 - 1) * T - 12); put("cannonv", c * T + 48, (NV_Y0 + 2) * T + 10, !1, !0); put("balls", c * T + 100, (NV_Y0 + 2) * T + 4) }
  put("chest2", 102 * T, 36 * T); put("barrels", 99 * T, 36 * T); put("fishbarrel", 50 * T, 44 * T); put("chest2", 38 * T, 35 * T + 6);
  for (const [c, r] of [[64, 37], [80, 41], [104, 38], [38, 37], [122, 39]]) S.add.image(c * T + 16, r * T + 16, S.textures.exists("nvt-coil") ? "nvt-coil" : "nv-coil").setDepth(r * T - 10);
  for (const [k, c, r] of NV_DECO) S.textures.exists("nvt-" + k) && put(k, c * T, r * T, !1, !1, k !== "ring" && k !== "anchor" && k !== "coil2");
  // gurupés e carranca na ponta da proa
  S.textures.exists("nvt-bowsprit") && S.add.image(NV_X1 * T - 18, ((NV_Y0 + NV_Y1) / 2) * T - 8, "nvt-bowsprit").setOrigin(0, .5).setScale(2.2).setDepth((NV_Y1 + 3) * T + 2);
  S.textures.exists("nvt-figure") && S.add.image(NV_X1 * T - 34, ((NV_Y0 + NV_Y1) / 2) * T + 70, "nvt-figure").setOrigin(.5, 1).setDepth((NV_Y1 + 3) * T + 3);
  S.textures.exists("nvt-flag") || S.add.image(88 * T - 70, (NV_Y0 - .2) * T, "nv-banner").setOrigin(.5, 0).setDepth(NV_Y0 * T - 2);
  __nvChunks(S, gcv, ox, oy, -2, "nvb");
  B.groundLayer?.setVisible(!1); B.wallLayer?.setVisible(!1);
  S.__nvShip = { ox, oy, W, H, T, hullH };
  __nvBakeInside(S, T);
  return !0;
}

/* ── interiores desenhados (provisório): convés inferior com portinholas abertas para o mar e o porão escuro ── */
function __nvBakeInside(S, T) {
  const bx0 = (NV_IN.c0 - 2) * T, by0 = (NV_IN.r0 - 3) * T, W = (NV_HO.c1 - NV_IN.c0 + 6) * T, H = (NV_HO.r1 - NV_IN.r0 + 6) * T;
  const [icv, g] = __nvCv(W, H);
  const X = c => c * T - bx0, Y = r => r * T - by0, rgb = (r, g2, b) => `rgb(${r | 0},${g2 | 0},${b | 0})`; let sd = 77; const rnd = () => (sd = sd * 1664525 + 1013904223 >>> 0) / 4294967296;
  g.fillStyle = "#07060a"; g.fillRect(0, 0, W, H);
  const dk = __nvTF(S, "deck"), wl = __nvTF(S, "wall");
  const floorTF = (A, dark) => { g.save(); g.beginPath(); g.rect(X(A.c0 + 1), Y(A.r0 + 1), X(A.c1) - X(A.c0 + 1), Y(A.r1) - Y(A.r0 + 1)); g.clip(); g.fillStyle = g.createPattern(dk, "repeat"); g.fillRect(0, 0, W, H); if (dark) { g.fillStyle = "rgba(10,6,14,.45)"; g.fillRect(0, 0, W, H) } g.restore() };
  const wallTF = (A, h) => { g.save(); g.beginPath(); g.rect(X(A.c0), Y(A.r0 + 1) - h, X(A.c1 + 1) - X(A.c0), h); g.clip(); for (let x = X(A.c0); x < X(A.c1 + 1); x += wl.width) g.drawImage(wl, x, Y(A.r0 + 1) - wl.height); g.restore() };
  const floor = (A, dark) => { if (dk) return floorTF(A, dark); for (let y = Y(A.r0 + 1); y < Y(A.r1); y += 14) { let x = X(A.c0 + 1) - rnd() * 80; while (x < X(A.c1)) { const L = 70 + rnd() * 110, v = (dark ? 70 : 96) + rnd() * 16; g.fillStyle = rgb(v + 14, v * .62, v * .36); g.fillRect(Math.max(x, X(A.c0 + 1)), y, L, 13); g.fillStyle = rgb(40, 24, 12); g.fillRect(x + L - 1, y, 1, 13); x += L } g.fillStyle = rgb(36, 20, 10); g.fillRect(X(A.c0 + 1), y + 13, X(A.c1) - X(A.c0 + 1), 1) } };
  const wallTop = (A, h) => { if (wl) return wallTF(A, h); for (let y = Y(A.r0 + 1) - h; y < Y(A.r0 + 1); y += 12) { const v = 58 + rnd() * 10; g.fillStyle = rgb(v + 10, v * .6, v * .34); g.fillRect(X(A.c0), y, X(A.c1 + 1) - X(A.c0), 11) } for (let c = A.c0; c <= A.c1; c += 6) { g.fillStyle = rgb(44, 26, 12); g.fillRect(X(c), Y(A.r0 + 1) - h, 12, h + 6) } };
  const side = A => { g.fillStyle = rgb(48, 28, 14); g.fillRect(X(A.c0), Y(A.r0 + 1), T, Y(A.r1) - Y(A.r0 + 1)); g.fillRect(X(A.c1), Y(A.r0 + 1), T, Y(A.r1) - Y(A.r0 + 1)); g.fillRect(X(A.c0), Y(A.r1), X(A.c1 + 1) - X(A.c0), 14) };
  // convés inferior
  wallTop(NV_IN, 80); floor(NV_IN, !1); side(NV_IN);
  for (const c of NV_IN.cannons) { const x = X(c) + T * 1.5, y = Y(NV_IN.r0 + 1) - 46;   // portinhola (buraco: o mar de verdade aparece por ela)
    /* p216.174: portinhola maior (o bote aparece inteiro por ela), moldura de madeira com cantoneiras de ferro */
    g.fillStyle = rgb(30, 18, 8); g.fillRect(x - 43, y - 24, 86, 48); g.fillStyle = rgb(92, 58, 30); g.fillRect(x - 41, y - 22, 82, 44); g.clearRect(x - 36, y - 18, 72, 36);
    g.fillStyle = rgb(124, 82, 44); g.fillRect(x - 41, y - 22, 82, 2); g.fillStyle = rgb(60, 36, 18); g.fillRect(x - 41, y + 18, 82, 4);
    g.fillStyle = rgb(70, 72, 80); for (const [cx, cy] of [[x - 43, y - 24], [x + 35, y - 24], [x - 43, y + 16], [x + 35, y + 16]]) { g.fillRect(cx, cy, 8, 8); g.fillStyle = rgb(150, 150, 160); g.fillRect(cx + 3, cy + 3, 2, 2); g.fillStyle = rgb(70, 72, 80) }
    g.fillStyle = rgb(70, 44, 22); g.fillRect(X(c) + 6, Y(NV_IN.r0 + 1) + 6, 3 * T - 20, 20); g.fillStyle = rgb(40, 40, 46); g.fillRect(X(c) + 12, Y(NV_IN.r0 + 1) - 6, 3 * T - 34, 18); g.fillStyle = rgb(70, 70, 80); g.fillRect(X(c) + 12, Y(NV_IN.r0 + 1) - 6, 3 * T - 34, 4) }
  for (const c0 of [40, 78]) { const x = X(c0), y = Y(NV_IN.r1 - 2); g.fillStyle = rgb(80, 48, 22); g.fillRect(x, y - 6, 4 * T, T + 6); g.fillStyle = rgb(150, 136, 110); g.fillRect(x + 4, y - 2, 4 * T - 8, T - 6); g.fillStyle = rgb(120, 40, 34); g.fillRect(x + 4, y + 10, 4 * T - 8, 6) }
  { const x = X(NV_IN.gal); g.fillStyle = rgb(60, 36, 16); g.fillRect(x, Y(NV_IN.r0 + 1) - 80, T, Y(NV_IN.r1) - Y(NV_IN.r0 + 1) + 80); g.fillStyle = rgb(90, 56, 26); g.fillRect(x + 4, Y(NV_IN.r0 + 1) - 80, 6, Y(NV_IN.r1) - Y(NV_IN.r0 + 1) + 80);
    g.fillStyle = rgb(40, 40, 46); g.fillRect(X(110), Y(NV_IN.r0 + 1) + 4, 3 * T, 2 * T); g.fillStyle = rgb(255, 140, 40); g.fillRect(X(110) + 10, Y(NV_IN.r0 + 1) + 30, 3 * T - 20, 10) }   // parede e fogão da cozinha
  { const [c, r] = NV_IN.ladder, x = X(c), y = Y(r); g.fillStyle = rgb(10, 8, 8); g.fillRect(x - 4, y - 4, 2 * T + 8, T + 8); g.fillStyle = rgb(120, 80, 38); g.fillRect(x + 6, y, 6, T); g.fillRect(x + 2 * T - 12, y, 6, T); for (let k = 0; k < 4; k++) g.fillRect(x + 6, y + 4 + k * 8, 2 * T - 12, 3) }
  // porão
  wallTop(NV_HO, 60); floor(NV_HO, !0); side(NV_HO);
  for (let k = 0; k < 9; k++) { const x = X(NV_HO.c0 + 4 + rnd() * (NV_HO.c1 - NV_HO.c0 - 8)), y = Y(NV_HO.r0 + 3 + rnd() * 6); g.fillStyle = "rgba(40,80,110,.45)"; g.beginPath(); g.ellipse(x, y, 30 + rnd() * 40, 8 + rnd() * 8, 0, 0, 6.28); g.fill(); g.fillStyle = "rgba(120,170,200,.25)"; g.fillRect(x - 10, y - 2, 20, 2) }
  for (const [c, r] of [[52, 101], [53, 101], [70, 108], [84, 101], [92, 107]]) { const x = X(c), y = Y(r); g.fillStyle = rgb(90, 50, 22); g.fillRect(x + 3, y - 4, 26, 32); g.fillStyle = rgb(120, 70, 32); g.fillRect(x + 6, y - 4, 6, 32); g.fillStyle = rgb(70, 70, 78); g.fillRect(x + 3, y + 3, 26, 3); g.fillRect(x + 3, y + 20, 26, 3) }
  __nvChunks(S, icv, bx0, by0, -1, "nvi");
}
/* ── mar, mastros, chuva, relâmpagos e balanço ── */
function __nvSeaTex(S) {
  if (S.textures.exists("nv-sea")) return;
  const fr = [0, 1, 2, 3].map(i => __nvTF(S, "sea" + i));
  if (fr.every(Boolean)) fr.forEach((im, i) => { const t = S.textures.createCanvas(i ? "nv-sea" + i : "nv-sea", 256, 256), g = t.getContext(); g.imageSmoothingEnabled = !1; g.fillStyle = g.createPattern(im, "repeat"); g.fillRect(0, 0, 256, 256); g.fillStyle = "rgba(6,16,40,.55)"; g.fillRect(0, 0, 256, 256); t.refresh() });
  const tfMast = __nvTF(S, "mast"), tfSide = __nvTF(S, "mastside");
  const mk = (k, f) => { if (S.textures.exists(k)) return; const t = S.textures.createCanvas(k, 256, 256), g = t.getContext(); f(g); t.refresh() };
  mk("nv-sea", g => { g.fillStyle = "#0d2a44"; g.fillRect(0, 0, 256, 256); let sd = 99; const r = () => (sd = sd * 1664525 + 1013904223 >>> 0) / 4294967296;
    for (let i = 0; i < 220; i++) { const x = r() * 256, y = r() * 256, w = 10 + r() * 34; g.fillStyle = r() < .5 ? "#123653" : "#0a2238"; g.fillRect(x, y, w, 2); x + w > 256 && g.fillRect(x - 256, y, w, 2) }
    for (let i = 0; i < 70; i++) { const x = r() * 256, y = r() * 256, w = 6 + r() * 16; g.fillStyle = "#1d4a6c"; g.fillRect(x, y, w, 2); x + w > 256 && g.fillRect(x - 256, y, w, 2) } });
  mk("nv-crest", g => { let sd = 7; const r = () => (sd = sd * 1664525 + 1013904223 >>> 0) / 4294967296;
    for (let i = 0; i < 46; i++) { const x = r() * 256, y = r() * 256, w = 8 + r() * 22; g.fillStyle = "rgba(170,210,235,.55)"; g.fillRect(x, y, w, 2); g.fillStyle = "rgba(230,245,255,.75)"; g.fillRect(x + w * .3, y - 1, w * .4, 1); x + w > 256 && g.fillRect(x - 256, y, w, 2) } });
  // mastro (poste com cintas de ferro, verga, vela rasgada e cesto da gávea)
  if (tfSide) {   // p216.177: mastro de lado do pacote (poste, cesto da gávea, velas bojudas para a proa)
    const t = S.textures.createCanvas("nv-mast", 120, 620), g = t.getContext(); g.imageSmoothingEnabled = !1;
    g.save(); g.translate(30 + tfSide.width, 620 - tfSide.height); g.scale(-1, 1); g.drawImage(tfSide, 0, 0); g.restore(); t.refresh(); return }
  const t = S.textures.createCanvas("nv-mast", 300, 560), g = t.getContext(); g.imageSmoothingEnabled = !1;
  if (tfMast) { g.drawImage(tfMast, 150 - tfMast.width / 2, 560 - tfMast.height - 2); g.fillStyle = "#4a2e1c"; g.fillRect(150 - 10, 556, 20, 4); t.refresh(); return }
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
  if (S.textures.exists("nv-sea3")) { let fi = 0; S.time.addEvent({ delay: 260, loop: !0, callback: () => { fi = (fi + 1) % 4; sea.setTexture(fi ? "nv-sea" + fi : "nv-sea") } }) }   // mar do pacote: 4 quadros
  const crest = S.add.tileSprite(0, 0, Wd, Hd, "nv-crest").setOrigin(0).setDepth(-19).setAlpha(.7);
  const crest2 = S.add.tileSprite(0, 0, Wd, Hd, "nv-crest").setOrigin(0).setDepth(-19).setAlpha(.45).setTileScale(1.6);
  // espuma no casco e esteira atrás da popa
  const foam = S.add.graphics().setDepth(-3), wake = S.add.graphics().setDepth(-18);
  // mastros e cordame (altos: profundidade pelo pé)
  const masts = NV_MASTS.map(([c, r]) => S.add.image((c + .5) * T, (r + 1) * T, "nv-mast").setOrigin(.5, 1).setDepth((r + 1) * T + 4).setScale(1));
  const ropes = [];
  for (const [c, r] of NV_MASTS) { const mx = (c + .5) * T, top = (r + 1) * T - 460, gx = mx - 84, gy = top + 54, gw = 168, gh = NV_Y1 * T + 4 - gy, rg = S.add.graphics();
    for (const [y0, y1, sp, sp2] of [[NV_Y0 * T - 20, top + 60, 26, 4], [NV_Y1 * T - 4, top + 90, 22, 3]]) for (const sd of [-1, 1]) {   // enfrechates: cabos + degraus de corda (rede)
      const L = [1, 2, 3].map(k => [mx + sd * k * sp - gx, y0 - gy, mx + sd * k * sp2 - gx, y1 - gy]);
      rg.lineStyle(2, 0x2a1a0e, .8); L.forEach(([a, b, c2, d]) => rg.lineBetween(a, b, c2, d));
      rg.lineStyle(1, 0x6a4a26, .7); for (let q = .06; q < .9; q += .055) for (let k = 0; k < 2; k++) { const A = L[k], B = L[k + 1]; rg.lineBetween(A[0] + (A[2] - A[0]) * q, A[1] + (A[3] - A[1]) * q, B[0] + (B[2] - B[0]) * q, B[1] + (B[3] - B[1]) * q) } }
    const k = "nv-ropes-" + c; S.textures.exists(k) && S.textures.remove(k); rg.generateTexture(k, gw, gh); rg.destroy();
    ropes.push(S.add.image(gx, gy, k).setOrigin(0).setDepth(NV_Y1 * T + 30)) }
  // lanternas acesas nos mastros e na popa (luzes do jogo, se houver o sistema)
  // lanternas: as três da missão em postes no convés (visíveis, longe das velas) e as de enfeite na popa
  if (!S.textures.exists("nv-post")) { const t = S.textures.createCanvas("nv-post", 14, 84), q = t.getContext(); q.fillStyle = __c(NVP.ol); q.fillRect(4, 0, 6, 80); q.fillRect(0, 76, 14, 8); q.fillStyle = __c(NVP.rl); q.fillRect(5, 0, 4, 78); q.fillStyle = __c(NVP.rlL); q.fillRect(5, 0, 1, 78); q.fillStyle = __c(NVP.rl); q.fillRect(1, 77, 12, 6); q.fillRect(5, 2, 10, 3); t.refresh() }
  const lampAt = (x, base, post) => { __nvLampTex(S); let lt = null;
    if (post) { S.add.image(x, base, "nv-post").setOrigin(.5, 1).setDepth(base); S.add.ellipse(x, base - 2, 22, 7, 0x140a10, .35).setDepth(-1.5) }
    lt = S.add.image(x + (post ? 6 : 0), base - (post ? 84 : 0), S.textures.exists("nvt-lantern") ? "nvt-lantern" : "nv-lamp").setOrigin(.5, 0).setDepth(base + 1);
    const gl = S.add.image(lt.x, lt.y + 12, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffb050).setScale(.55).setAlpha(.55).setDepth(9e3); gl.__lamp = lt; gl.__base = base;
    S.tweens.add({ targets: gl, alpha: { from: .4, to: .65 }, duration: 600 + Math.random() * 400, yoyo: !0, repeat: -1 }); return gl };
  const lamps = [...NV_LAMPS.map(([c, r]) => { const gl = lampAt(c * T + 16, (r + 1) * T - 2, !0); gl.y = gl.__base - 70; return gl }),
    lampAt(44 * T, 43 * T + 6, !1)];
  const CB = S.__nvCabin; if (CB) for (const lx of [CB.x + 3 * T - 42, CB.x + 3 * T + 26]) lampAt(sh.ox + lx, sh.oy + CB.yb - 64, !1)
  // bandeira pirata no alto do mastro grande
  S.textures.exists("nvt-flag") && S.add.image((NV_MASTS[1][0] + .5) * T, (NV_MASTS[1][1] + 1) * T - 592, "nvt-flag").setOrigin(.5, 1).setDepth((NV_MASTS[1][1] + 1) * T + 5);
  // chuva (na tela) e relâmpagos
  const cam = S.cameras.main, rain = S.add.graphics().setScrollFactor(0).setDepth(9500), drops = Array.from({ length: 160 }, () => [Math.random() * cam.width, Math.random() * cam.height, 6 + Math.random() * 8]);
  const night = S.add.rectangle(0, 0, cam.width * 3, cam.height * 3, 0x061020, .28).setOrigin(0).setScrollFactor(0).setDepth(9400);
  const flash = S.add.rectangle(0, 0, cam.width * 3, cam.height * 3, 0xdfe8ff, 0).setOrigin(0).setScrollFactor(0).setDepth(9450);
  let nextBolt = 4000;
  S.__nv = { sea, crest, crest2, foam, wake, masts, ropes, lamps, rain, drops, night, flash };
  S.events.on("update", S.__nvUpd = (t, dms) => {
    try { const P = S.player; if (P) for (const m of masts) { const inS = Math.abs(P.x - m.x) < 70 && P.y < m.y - 10 && P.y > m.y - 600; m.setAlpha(m.alpha + ((inS ? .35 : 1) - m.alpha) * .15) }
      for (const g of lamps) g.__lamp && g.__lamp.setTint(g.alpha < .2 ? 0x55505a : 0xffffff) } catch (e) {}
    const dt2 = Math.min(dms, 50) / 1000;
    sea.tilePositionX += 18 * dt2; sea.tilePositionY = Math.sin(t / 2600) * 10; crest.tilePositionX += 34 * dt2; crest.tilePositionY = Math.sin(t / 1800) * 14; crest2.tilePositionX -= 12 * dt2; crest2.tilePositionY += 6 * dt2;
    const zz = __nvZoom(S, !!S.__nvInside); cam.zoom !== zz && cam.setZoom(zz);
    // balanço: a câmera inclina devagar (o mar parece subir e descer em volta)
    const sw = S.__nvSway || 1; cam.setRotation((Math.sin(t / 2300) * .012 + Math.sin(t / 900) * .003) * sw);
    // espuma batendo no casco
    if ((S.__nvF = (S.__nvF || 0) + 1) % 3 === 0 && !S.__nvInside) {
      foam.clear(); const vw = cam.worldView, xa = Math.max(NV_XS * T, vw.x - 60), xb = Math.min(NV_X1 * T, vw.right + 60);
      for (let x = xa - xa % 18; x < xb; x += 18) { const a = .35 + .3 * Math.sin(t / 300 + x * .05); foam.fillStyle(0xd8eef8, a).fillRect(x, __nvHullB(x / T) * T - 6 + Math.sin(t / 420 + x * .03) * 4, 14, 4) }
      for (let c = Math.max(NV_XS, Math.floor(xa / T)); c <= Math.min(NV_X1, Math.ceil(xb / T)); c += 1) { const rr = __nvEdge(c); foam.fillStyle(0xc8e4f2, .3 + .2 * Math.sin(t / 350 + c)).fillRect(c * T, rr[0] * T - 34 + Math.sin(t / 500 + c) * 3, T, 3) }
      wake.clear(); for (let k = 0; k < 26; k++) { const x = NV_XS * T - 30 - k * 46, sp = 30 + k * 9, a = Math.max(0, .5 - k * .018); wake.fillStyle(0xcfe6f2, a).fillRect(x, (NV_Y0 + NV_Y1) / 2 * T - sp + Math.sin(t / 400 + k) * 6, 30, 3).fillRect(x, (NV_Y0 + NV_Y1) / 2 * T + sp + Math.sin(t / 380 + k) * 6, 30, 3) }
    }
    // chuva inclinada
    rain.clear(); rain.lineStyle(1, 0xaecbe6, .5);
    for (const d of drops) { d[1] += 520 * dt2; d[0] -= 140 * dt2; if (d[1] > cam.height) { d[1] = -10; d[0] = Math.random() * cam.width * 1.2 } rain.lineBetween(d[0], d[1], d[0] - d[2] * .27, d[1] - d[2]) }
    // relâmpago de vez em quando
    nextBolt -= dms; if (nextBolt <= 0) { nextBolt = 5000 + Math.random() * 9000; flash.setAlpha(.55); S.tweens.add({ targets: flash, alpha: 0, duration: 380, ease: "Quad.easeOut" }); S.time.delayedCall(140, () => { flash.setAlpha(.3); S.tweens.add({ targets: flash, alpha: 0, duration: 260 }) }); __nvAmb(S, "navio-e1.mp3", .9) }
  });
  S.events.once("shutdown", () => { S.events.off("update", S.__nvUpd); cam.setRotation(0) }); cam.setZoom(__nvZoom(S, !1));
  // HUD: no lugar de "SALAS 0/0", onde o herói está no navio
  const hudFix = () => { try { const U = S.scene.get("UI"), h = U?.hud; if (h && !h.__nvPatched) { h.__nvPatched = 1; const r0 = h.redraw.bind(h);
    h.redraw = function () { r0(); if (S.isNavio && this.statusText) this.statusText.setText(__L3("ALTO-MAR · TEMPESTADE", "HIGH SEAS · STORM", "ALTA MAR · TORMENTA")) }; h.redraw() } } catch (e) {} }; hudFix(); S.time.delayedCall(600, hudFix); S.time.delayedCall(2000, hudFix);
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
    const top = Math.random() < .55, c = Math.round(c0 + Math.random() * (c1 - c0)), Gd = S.level.__organicGrid, rows = []; for (let r = NV_Y0 - 1; r <= NV_Y1; r++) Gd[r]?.[c] === 0 && rows.push(r);
    if (!rows.length) continue; const r = top ? rows[0] : rows[rows.length - 1];
    try { const e = S.spawnEnemy(types[i % types.length], c, r, { eliteRoll: !1 }); if (!e) continue; e.setAlpha(0); S.tweens.add({ targets: e, alpha: 1, duration: 400 });
      e.y += top ? -24 : 24; S.tweens.add({ targets: e, y: e.y + (top ? 24 : -24), duration: 450, ease: "Quad.easeOut" }); e.aggro = !0; e.ai && (e.ai.aggro = !0); out.push(e) } catch (er) {}
  }
  out.length && __nvAmb(S, "navio-e0.mp3", .7);
  return out;
}
const __nvAlive = a => (a || []).filter(e => e?.active && !e.dead && e.hp > 0).length;
/* ── a história: parte 3, o convés principal ── */
/* p216.174: ponto de controle — cada etapa concluída grava no save da campanha (navioCp); "Continuar" no menu e o
   Scarps na Doca voltam o herói para a última etapa alcançada (ver __nvSave e o gancho de create em ajustes.js) */
function __nvCp(S, p) { const st = S.__nvSt; if (!st) return; st.cp = p; try { typeof __nvSave === "function" && __nvSave(S) } catch (e) {} }
function __nvResume(S, cp) {
  const st = S.__nvSt, T = 32;
  S.game.events.emit("ui:banner", __L3("CONTINUANDO DO ÚLTIMO PONTO", "RESUMING FROM THE LAST CHECKPOINT", "CONTINUANDO DESDE EL ÚLTIMO PUNTO"), "#ffd27a");
  S.time.delayedCall(1600, () => {
    if (cp === 4) __nvBow(S);
    else if (cp === 5) __nvHelm(S);
    else if (cp === 6) { st.key = 1; __nvLower(S) }
    else if (cp === 7) __nvGo(S, NV_IN, NV_IN.ladder[0] - 6, NV_IN.ladder[1] - 3, () => __nvHold(S));
    else if (cp === 8) { __nvGorgons(S); S.time.delayedCall(3000, () => __nvSay(S, "n8_gorgonas")) }
  });
}
function __navioStory(S) {
  const cp = Math.max(3, Math.min(8, Math.round(+(S.restoreData?.navioCp?.p) || 3)));
  const st = S.__nvSt = { p: cp }, T = 32;
  __nvMate(S); __nvCp(S, cp);
  if (cp > 3) { S.time.delayedCall(1400, () => { S.game.events.emit("ui:banner", __nvT(NV_L.ui.title), "#ffd27a"); S.time.delayedCall(2000, () => __nvResume(S, cp)) }); return }
  S.time.delayedCall(1400, () => {
    S.game.events.emit("ui:banner", __nvT(NV_L.ui.title), "#ffd27a");
    S.time.delayedCall(2200, () => { __nvObj(S, "o_conves"); st.w1 = __nvWave(S, 6, 62, 92) });
  });
  S.events.on("update", st.U = () => {
    if (!S.scene.isActive() || S.player?.dead) return;
    if (st.p === 3 && st.w1 && !st.v1 && __nvAlive(st.w1) === 0) {          // convés limpo: o Scarps manda acender as lanternas
      st.v1 = 1; S.time.delayedCall(700, () => __nvSay(S, "n3_conves", () => __nvLanterns(S)));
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
    if (st.lit >= 3) { clearInterval(st.waveT); S.game.events.emit("ui:banner", __L3("CONVÉS SEGURO", "DECK SECURED", "CUBIERTA SEGURA"), "#9cf29c"); st.p = 4; __nvCp(S, 4); S.time.delayedCall(2500, () => __nvBow(S)) } }) });
  // enquanto as lanternas não acendem, os esqueletos continuam subindo
  clearInterval(st.waveT); const wt = st.waveT = setInterval(() => { if (!S.scene.isActive() || st.p !== 3 || st.waveT !== wt || !S.isNavio) return clearInterval(wt);      // p216.417: ligado duas vezes, o primeiro ficava solto e seguia na fase seguinte
    __nvAlive(st.wx) < 3 && (st.wx = __nvWave(S, 3, 56, 118)) }, 11000);
  S.events.once("shutdown", () => clearInterval(st.waveT));
}

/* ── parte 4: proa — esqueletos subindo pela corrente da âncora; o Scarps segura a proa com o herói ── */
function __nvBow(S) {
  const st = S.__nvSt;
  __nvObj(S, "o_gavea"); __nvSay(S, "n4_proa", () => { st.w4 = __nvWave(S, 7, 120, 136) }, 0, 1);
  st.U4 = () => { if (st.p !== 4 || !st.w4 || st.b4 || __nvAlive(st.w4) > 0) return; st.b4 = 1;
    S.game.events.emit("ui:banner", __L3("PROA SEGURA", "BOW SECURED", "PROA SEGURA"), "#9cf29c");
    S.time.delayedCall(900, () => __nvSay(S, "n4_proa", () => { st.p = 5; __nvCp(S, 5); S.time.delayedCall(600, () => __nvHelm(S)) }, 1, 2)) };
  S.events.on("update", st.U4); S.events.once("shutdown", () => S.events.off("update", st.U4));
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
        __nvSay(S, "n5_leme", () => { st.key = 1; S.game.events.emit("ui:banner", __L3("CHAVE DO PORÃO", "HOLD KEY", "LLAVE DE LA BODEGA"), "#ffd27a"); S.game.audioEngine?.sfx?.("sfx-item-pickup"); st.p = 6; __nvCp(S, 6); S.time.delayedCall(2200, () => __nvLower(S)) });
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
/* p216.174: botes de verdade — o bote a remo do jogo com esqueletos a bordo, bandeira pirata e lanterna
   (assets/pixel-art/navio/botes.png, montado por scripts/build_navio_botes.py); o desenho antigo fica de reserva */
function __nvBotesLoad(S, cb) { if (S.textures.exists("nv-botes")) return cb?.(); S.load.spritesheet("nv-botes", "assets/pixel-art/navio/botes.png", { frameWidth: 192, frameHeight: 104 }); S.load.once("complete", () => cb?.()); S.load.start() }
function __nvBoats(S) {
  const st = S.__nvSt, T = 32, has = S.textures.exists("nv-botes"); has || __nvBoatTex(S);
  st.boats = NV_IN.cannons.slice(0, 3).map((c, i) => {
    const wx = c * T + 1.5 * T, wy = (NV_IN.r0 + 1) * T - 46, sd = i % 2 ? 1 : -1;
    const b = has ? S.add.sprite(wx + sd * 70, wy + 15, "nv-botes", i).setOrigin(.5, .82).setScale(.44).setFlipX(i === 1) : S.add.image(wx, wy, "nv-boat").setScale(.8);
    b.setDepth(-15); b.__wx = wx; b.__wy = wy;
    if (has) {
      S.tweens.add({ targets: b, x: wx + sd * 3, duration: 7000 + i * 1800, ease: "Sine.easeOut" });   // remando para perto do navio
      S.tweens.add({ targets: b, angle: { from: -2.5, to: 2.5 }, duration: 1100 + i * 140, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" });
      b.__gl = S.add.image(b.x, b.y, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffa040).setScale(.16).setAlpha(.7).setDepth(-14.4);
      S.tweens.add({ targets: b.__gl, alpha: { from: .45, to: .8 }, duration: 500 + i * 90, yoyo: !0, repeat: -1 });
    } else S.tweens.add({ targets: b, y: b.y - 3, duration: 700 + Math.random() * 300, yoyo: !0, repeat: -1 });
    return b;
  });
  if (!has) return;
  const fo = st.boatFoam = S.add.graphics().setDepth(-14.6);
  const U = (t) => { fo.clear();
    for (const b of st.boats) { if (!b?.active) continue; const fl = b.flipX ? -1 : 1, bob = Math.sin(t / 380 + b.__wx) * 1.5;
      b.y = b.__sink ? b.y : b.__wy + 15 + bob;
      b.__gl?.active && b.__gl.setPosition(b.x - fl * 37, b.y - 19);
      if (!b.__sink) { fo.fillStyle(0xd8eef8, .55); for (let k = -3; k <= 3; k++) fo.fillRect(b.x + k * 12 - 4 + Math.sin(t / 200 + k) * 2, b.__wy + 18 + Math.sin(t / 260 + k * 1.7) * 1.2, 7, 1.5) } } };
  S.events.on("update", U); S.events.once("shutdown", () => S.events.off("update", U)); st.boatU = U;
}
/* tiro de canhão: clarão na portinhola, bala, explosão no bote, lascas, água espirrando e o bote afundando */
function __nvBoatHit(S, b, x, y) {
  const fl = S.add.image(x, y, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffa040).setScale(.9).setDepth(-13.9);
  S.tweens.add({ targets: fl, alpha: 0, scale: 1.6, duration: 500, onComplete: () => fl.destroy() });
  const smk = S.add.ellipse(x, y + 2, 26, 16, 0xbfb8b0, .7).setDepth(-13.8); S.tweens.add({ targets: smk, scale: 2.4, alpha: 0, y: y - 10, duration: 1100, onComplete: () => smk.destroy() });
  if (!b?.active) return; const bx = b.x, by = b.y - 14;
  const ball = S.add.circle(x, y, 3, 0x1a1a1e).setDepth(-14.2); S.tweens.add({ targets: ball, x: bx, y: by, scale: .6, duration: 220, onComplete: () => ball.destroy() });
  S.time.delayedCall(230, () => {
    if (!b.active) return; b.__sink = 1; S.cameras.main.shake(220, .006); S.game.audioEngine?.sfx?.("sfx-heavy-smash");
    const ex = S.add.image(bx, by, "light").setBlendMode(j.BlendModes.ADD).setTint(0xff7a20).setScale(.2).setDepth(-14.1);
    S.tweens.add({ targets: ex, scale: 1.1, alpha: 0, duration: 600, onComplete: () => ex.destroy() });
    for (let k = 0; k < 14; k++) { const w = k < 8, p = S.add.rectangle(bx + (Math.random() - .5) * 30, by, w ? 4 : 2, w ? 2 : 4, w ? 0x7a4a22 : 0xd8eef8).setDepth(-14.05).setAngle(Math.random() * 90);
      S.tweens.add({ targets: p, x: p.x + (Math.random() - .5) * 70, y: p.y - 18 - Math.random() * 26, angle: p.angle + 200, duration: 360, ease: "Quad.easeOut", onComplete: () => S.tweens.add({ targets: p, y: b.__wy + 22, alpha: 0, duration: 420, ease: "Quad.easeIn", onComplete: () => p.destroy() }) }) }
    b.setTint(0x6a5040); b.__gl && (S.tweens.killTweensOf(b.__gl), S.tweens.add({ targets: b.__gl, alpha: 0, duration: 300, onComplete: () => b.__gl?.destroy() }));
    S.tweens.killTweensOf(b); S.tweens.add({ targets: b, y: b.y + 34, angle: (b.flipX ? -1 : 1) * 24, alpha: 0, duration: 1700, ease: "Quad.easeIn", onComplete: () => b.destroy() });
  });
}
function __nvBoatTex(S) { if (S.textures.exists("nv-boat")) return; const t = S.textures.createCanvas("nv-boat", 64, 30), g = t.getContext();
  g.fillStyle = "#3a2414"; g.beginPath(); g.moveTo(2, 12); g.lineTo(62, 12); g.lineTo(54, 26); g.lineTo(10, 26); g.closePath(); g.fill(); g.fillStyle = "#5a3820"; g.fillRect(4, 12, 56, 3);
  g.fillStyle = "#d8d0c0"; for (const x of [16, 30, 44]) { g.fillRect(x, 2, 6, 10); g.fillStyle = "#1a1210"; g.fillRect(x + 1, 4, 2, 2); g.fillRect(x + 3, 4, 2, 2); g.fillStyle = "#d8d0c0" } t.refresh() }
/* ── parte 6: convés inferior — soltar o cozinheiro e afundar os botes de esqueletos pelas portinholas ── */
function __nvLower(S) {
  const st = S.__nvSt, T = 32; __nvBotesLoad(S); __nvObj(S, "o_inferior"); __nvMark(S, NV_HATCH[0] * T + T, NV_HATCH[1] * T - 10);
  __nvZone(S, NV_HATCH[0] * T + T, NV_HATCH[1] * T + 20, __L3("Descer ao convés inferior", "Go down to the lower deck", "Bajar a la cubierta inferior"), z => {
    __nvUnzone(S, z); __nvMark(S);
    __nvGo(S, NV_IN, NV_IN.c0 + 4, 90, () => {
      __nvObj(S, "o_inferior", ""); st.wi = __nvWaveIn(S, 4, NV_IN, 50, 96);
      __nvBoats(S);
      st.U6 = () => { if (st.p !== 6 || st.zc || __nvAlive(st.wi) > 0) return; st.zc = 1;
        S.time.delayedCall(600, () => __nvSay(S, "n6_canhoes", () => __nvCannons(S))) };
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
      const b = st.boats[i];
      if (b?.__wx != null && S.textures.exists("nv-botes")) __nvBoatHit(S, b, x, (NV_IN.r0 + 1) * T - 46);
      else { const fl = S.add.image(x, (NV_IN.r0 + 1) * T - 44, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffa040).setScale(.9).setDepth(-14);
        S.tweens.add({ targets: fl, alpha: 0, scale: 1.6, duration: 500, onComplete: () => fl.destroy() });
        S.time.delayedCall(250, () => { S.tweens.killTweensOf(b); S.tweens.add({ targets: b, y: b.y + 18, alpha: 0, angle: 18, duration: 1200, onComplete: () => b.destroy() }) }) }
      __nvObj(S, "o_inferior", ` (${st.fired}/3)`);
      if (st.fired >= 3) { S.game.events.emit("ui:banner", __L3("BOTES AFUNDADOS", "BOATS SUNK", "BOTES HUNDIDOS"), "#9cf29c"); st.p = 7; __nvCp(S, 7); S.time.delayedCall(2000, () => __nvHold(S)) }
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
    st.mateHoldOn?.(); st.U7 = () => __nvHoldTick(S); S.events.on("update", st.U7); S.events.once("shutdown", () => S.events.off("update", st.U7));
  });
  __nvZone(S, NV_IN.ladder[0] * T + T, NV_IN.ladder[1] * T + 10, __L3("Descer ao porão", "Go down to the hold", "Bajar a la bodega"), z => { __nvUnzone(S, z); __nvMark(S); goDown() });
}
function __nvHoldTick(S) {
  const st = S.__nvSt, T = 32, P = S.player; if (!P || st.p !== 7) return;
  const [rc0, rr0] = NV_HO.scarps; if (!st.met && Math.hypot(P.x - rc0 * T, P.y - rr0 * T) < 300) { st.met = 1; __nvObj(S, "o_porao", ""); __nvSay(S, "n7_porao", () => { st.wv = 1; st.wh7 = __nvWaveIn(S, 5, NV_HO, 92, 108) }, 0, 2) }
  if (st.wv === 1 && __nvAlive(st.wh7) === 0) { st.wv = 2; st.wh7 = __nvWaveIn(S, 6, NV_HO, 90, 108) }
  if (st.wv === 2 && __nvAlive(st.wh7) === 0) { st.wv = 3;
    __nvSay(S, "n7_porao", () => { const [rc, rr] = NV_HO.rift; let e = null; try { e = S.spawnEnemy("SKELETON_LEGIONARY", rc - 3, rr, { elite: !0, eliteRoll: !1 }) } catch (er) {}
      if (!e) return; st.boss = e; e.maxHp = e.hp = Math.max(40, (e.maxHp || 10) * 9); e.setScale((e.scaleX || 1) * 1.6); e.setTint(0xc090ff); e.aggro = !0; e.ai && (e.ai.aggro = !0); try { e.eliteLabel?.setText?.("Morvan, o Afogado") } catch (er) {} __nvObj(S, "o_morvan"); S.cameras.main.shake(500, .006) }, 2, 4) }
  if (st.wv === 3 && st.boss && (!st.boss.active || st.boss.dead || st.boss.hp <= 0)) { st.wv = 4;
    S.cameras.main.shake(1200, .01); S.tweens.add({ targets: st.rift, scale: 1.5, duration: 900, yoyo: !0, repeat: 2 });
    S.time.delayedCall(900, () => __nvSay(S, "n7_fenda", () => __nvGoDeck(S, () => { S.time.delayedCall(600, () => __nvGorgons(S)); S.time.delayedCall(3600, () => __nvSay(S, "n8_gorgonas")) }))) }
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
/* ── parte 8: as Sereias das Profundezas — ao cair Morvan a fenda não fecha; ela se abre no convés, na proa, e dela
   sobem duas sereias irmãs, Ligeia (verde-água) e Partênope (carmesim). Quando uma cai, a outra entra em fúria.
   p216.180: eram as Górgonas (chefes das Ruínas e da Floresta). Arte própria do PixelLab (scripts/gerar_sereias.py →
   build_sereias.py): folhas boss-sereia-a/-b 128×128, 9 colunas — idle 0–8, nado 9–17, garras 18–26, grito 27–35,
   dano 36–40, morte 45–53. Ligeia usa os golpes da Górgona das Ruínas e Partênope os da Górgona da Floresta. ── */
const NV_SER_ANIMS = { idle: { frames: [0, 1, 2, 3, 4, 5, 6, 7, 8], frameRate: 8, repeat: -1 }, walk: { frames: [14, 15, 16, 17, 16, 15], frameRate: 9, repeat: -1 },
  attack: { frames: [19, 20, 21, 22, 23, 24, 25, 26], frameRate: 14, repeat: 0 }, hurt: { frames: [37, 38, 39, 40], frameRate: 12, repeat: 0 },
  death: { frames: [46, 47, 48, 49, 50, 51, 52, 53], frameRate: 7, repeat: 0 }, windup: { frames: [28, 29, 30, 31], frameRate: 10, repeat: 0 },
  strike: { frames: [21, 22, 23, 24, 25, 26], frameRate: 15, repeat: 0 }, phase: { frames: [31, 32, 33, 34, 35], frameRate: 8, repeat: 0 },
  special: { frames: [32, 33, 34, 35], frameRate: 8, repeat: -1 } };
function __nvSerDefs() {   // na hora da luta (a tabela de chefes fica pronta depois deste trecho); fora dos sorteios (implemented: false)
  // p216.185: só com a base pronta (e refaz se tiver nascido vazia — a Górgona da Floresta é criada depois)
  Yt.SEREIA_A?.maxHp || !Yt.ANCIENT_COLOSSUS?.maxHp || (Yt.SEREIA_A = { ...Yt.ANCIENT_COLOSSUS, name: "Ligeia", subtitle: __L3("Sereia do Abismo", "Siren of the Abyss", "Sirena del Abismo"), texture: "boss-sereia-a", scale: 1.15, implemented: !1, anims: NV_SER_ANIMS });
  Yt.SEREIA_B?.maxHp || !Yt.WILD_ENT?.maxHp || (Yt.SEREIA_B = { ...Yt.WILD_ENT, name: "Partênope", subtitle: __L3("Sereia Carmesim", "Crimson Siren", "Sirena Carmesí"), texture: "boss-sereia-b", scale: 1.15, implemented: !1, anims: NV_SER_ANIMS });
}
function __nvSerLoad(S, cb) {
  __nvSerDefs();
  const mkA = () => { for (const t of ["boss-sereia-a", "boss-sereia-b"]) for (const [e, d] of Object.entries(NV_SER_ANIMS)) { const k = `${t}-${e}`; S.anims.exists(k) && S.anims.get(k).frames.length || (S.anims.remove(k), S.anims.create({ key: k, frames: d.frames.map(f => ({ key: t, frame: f })), frameRate: d.frameRate, repeat: d.repeat })) } };
  const need = ["boss-sereia-a", "boss-sereia-b"].filter(k => !S.textures.exists(k));
  if (!need.length) { mkA(); return cb() }
  // o filtro de memória (limpeza-assets.js) barra folhas "boss-" carregadas fora da hora: estas passam por ele
  const byp = d => { try { __hBypass += d } catch (e) {} }; byp(1);
  try { for (const k of need) S.load.spritesheet(k, `assets/pixel-art/bosses/${k}.png`, { frameWidth: 128, frameHeight: 128 }) } finally { byp(-1) }
  S.load.once("complete", () => { mkA(); cb() }); S.load.start();
}
const NV_GO = { rift: [106, 40], arena: { x1: 94, x2: 134, y1: 34.6, y2: 44.2 } };
function __nvGorgons(S) {
  const st = S.__nvSt, T = 32, cam = S.cameras.main; st.p = 8; __nvCp(S, 8); __nvRiftTex(S);
  const G = st.go = { done: !1, t: 0 }, [rc, rr] = NV_GO.rift, rx = rc * T, ry = rr * T;
  G.rift = S.add.image(rx, ry, "nv-rift").setDepth(ry + 30).setBlendMode(j.BlendModes.ADD).setScale(0);
  G.riftGl = S.add.image(rx, ry, "light").setBlendMode(j.BlendModes.ADD).setTint(0xa040ff).setScale(0).setAlpha(.32).setDepth(9001);
  S.tweens.add({ targets: G.rift, scaleX: 1.5, scaleY: 1.3, duration: 1200, ease: "Back.easeOut", onComplete: () => S.tweens.add({ targets: G.rift, angle: { from: -4, to: 4 }, scaleX: { from: 1.4, to: 1.6 }, duration: 900, yoyo: !0, repeat: -1 }) });
  S.tweens.add({ targets: G.riftGl, scale: 2.4, duration: 1200 });
  cam.shake(1200, .008); S.game.audioEngine?.sfx?.("sfx-boss-intro");
  S.time.delayedCall(1500, () => __nvSerLoad(S, go));   // a arte das sereias carrega antes de elas nascerem
  const go = () => {
    const A = NV_GO.arena, ab = { x1: A.x1 * T, x2: A.x2 * T, y1: A.y1 * T, y2: A.y2 * T }, mk = (key, dx, nm, sub) => {
      let b = null; try { b = S.spawnBoss(key, rx + dx, ry + 10, {}) } catch (e) { console.warn("[navio] sereia", e) }
      if (!b) return null; b.arenaBounds = ab; b.maxHp = b.hp = Math.max(30, Math.round(b.maxHp * .7)); b.data_ = { ...b.data_, name: nm, subtitle: sub };
      b.setAlpha(0); S.tweens.add({ targets: b, alpha: 1, duration: 700 }); const u0 = b.update; b.update = function (...q) { if (!this.__nvMine) return; return u0.apply(this, q) }; S.effects?.burstTinted?.(b.x, b.y, 0xa040ff, 24); S.effects?.shockwaveRing?.(b.x, b.y, 80); return b };
    G.a = mk("SEREIA_A", -70, "Ligeia", __L3("Sereia do Abismo", "Siren of the Abyss", "Sirena del Abismo"));
    G.b = mk("SEREIA_B", 70, __L3("Partênope", "Parthenope", "Parténope"), __L3("Sereia Carmesim", "Crimson Siren", "Sirena Carmesí"));
    if (G.a && G.b) { S.boss2 = G.a; try { S.physics.add.collider(G.a, G.b) } catch (e) {} }   // as duas não se sobrepõem
    G.max = (G.a?.maxHp || 0) + (G.b?.maxHp || 0);
    S.game.audioEngine?.sfx?.("sfx-boss-roar"); cam.shake(500, .01);
    S.game.events.emit("boss:spawned", __L3("Sereias das Profundezas", "Sirens of the Deep", "Sirenas de las Profundidades"), __L3("Ligeia e Partênope", "Ligeia and Parthenope", "Ligeia y Parténope"));
    __nvObj(S, "o_gorgonas", " (0/2)"); __nvObj(S, "o_gorgonas");
    G.U = () => __nvGorgonTick(S); S.events.on("postupdate", G.U); S.events.once("shutdown", () => S.events.off("postupdate", G.U));
  };
}
/* p216.184: no navio as duas sereias são alvo (a lista de alvos do herói — golpes, flechas, magias, explosões — só tinha
   o chefe principal; a segunda sereia nunca levava dano) */
if (typeof dh !== "undefined" && !dh.prototype.__nvT2) { dh.prototype.__nvT2 = 1; const GT = dh.prototype.getTargets;
  dh.prototype.getTargets = function () { const r = GT.apply(this, arguments), S = this.scene, b2 = S?.boss2;
    if (S?.isNavio && b2 && b2.active && !b2.dead && !r.includes(b2)) r.push(b2); return r } }
function __nvGorgonTick(S) {
  const st = S.__nvSt, G = st.go; if (!G || G.done || !G.a && !G.b) return;
  const dead = b => !b || b.dead || b.hp <= 0, L = [G.a, G.b];
  // p216.184: o herói só acerta o chefe principal da cena (combat.getTargets) e o jogo zera esse chefe quando um morre
  // (onBossDefeated) — a última sereia ficava fora dos alvos e não levava dano. A cada quadro as vivas ficam registradas.
  { const viv = L.filter(b => !dead(b) && b.active); if (viv.length) { viv.includes(S.boss) || (S.boss = viv[0]); S.boss2 = viv.find(b => b !== S.boss) || null } }
  // fora de uma sala de chefe o jogo não move as duas direito: as duas são atualizadas só aqui, com o tempo real do quadro
  if (!S.uiOpen && S.state === "playing") for (const b of L) if (b && b.active && !b.dead) { try { b.__nvMine = 1; b.update(Math.min(S.game.loop.delta, 50) / 1000, S.player) } catch (e) {} finally { b.__nvMine = 0 } }
  const hp = L.reduce((n, b) => n + (dead(b) ? 0 : Math.max(0, b.hp)), 0), cut = L.filter(dead).length;
  S.game.events.emit("boss:hp", hp, G.max || 1, cut ? 2 : 1);
  if (cut !== G.cut) { G.cut = cut; __nvObj(S, "o_gorgonas", ` (${cut}/2)`);
    for (const b of L) if (dead(b) && !b.__nvLoot) { b.__nvLoot = 1; try { S.stats?.addXp?.(b.xp || 0); S.effects?.floatText?.(b.x, b.y - 30, `+${b.xp || 0} XP`, "#c9a24a"); S.lootSystem?.dropFromBoss?.(b) } catch (e) {} }
    if (cut === 1) { const o = L.find(b => !dead(b)); if (o) { S.boss = o; S.time.delayedCall(1800, () => !o.dead && S.game.events.emit("boss:spawned", o.data_.name, __L3("Em fúria", "Enraged", "Enfurecida"))); o.phase = 2; o.speed = Math.round((o.speed || 50) * 1.35); o.attackCooldown = .4; o.setTint(0xff6a6a); try { o.data_ = { ...o.data_, speed: (o.data_.speed || 50) * 1.35, attackCooldownMs: (o.data_.attackCooldownMs || 1500) * .7 } } catch (e) {}
      S.effects?.floatText?.(o.x, o.y - 45, __L3("FÚRIA DA IRMÃ!", "SISTER'S FURY!", "¡FURIA DE LA HERMANA!"), "#ff3333"); S.game.events.emit("ui:banner", __L3("A OUTRA IRMÃ ENTRA EM FÚRIA!", "THE OTHER SISTER FLIES INTO A FURY!", "¡LA OTRA HERMANA ENTRA EN FURIA!"), "#ff4444"); S.game.audioEngine?.sfx?.("sfx-boss-phase2") } } }
  if (cut === 2) __nvGorgonEnd(S);
}
function __nvGorgonEnd(S) {
  const st = S.__nvSt, G = st.go, cam = S.cameras.main; if (G.done) return; G.done = !0;
  try { S.scene.get("UI")?.bossBar?.hide?.() } catch (e) {} S.boss2 = null;
  S.game.events.emit("ui:banner", __L3("AS SEREIAS CAÍRAM", "THE SIRENS HAVE FALLEN", "LAS SIRENAS CAYERON"), "#ffd27a");
  S.time.delayedCall(2600, () => __nvSay(S, "n8_kfim", () => __nvSay(S, "n7_fim", () => {
    cam.flash(700, 220, 180, 255); S.tweens.killTweensOf(G.rift); S.tweens.add({ targets: [G.rift, G.riftGl], scale: 0, alpha: 0, duration: 1600, ease: "Quad.easeIn" });
    S.game.events.emit("ui:banner", __L3("A FENDA SE FECHOU", "THE RIFT IS CLOSED", "LA GRIETA SE CERRÓ"), "#c9a0ff"); __nvObj(S, null); st.p = 9;
    S.time.delayedCall(3200, () => S.game.events.emit("ui:banner", __L3("O CORVO DO MAR ESTÁ SALVO", "THE SEA RAVEN IS SAVED", "EL CUERVO DEL MAR ESTÁ A SALVO"), "#ffd27a"));
  })));
}
/* ── o Capitão Scarps, ferido, fica no convés dando as ordens (arte provisória: sem poses de andar/atacar) ──
   Parado ao pé do mastro grande, encostado, respirando pesado e virado para o herói. Quando o herói chega ao porão
   ele aparece lá também (desceu mancando) para o confronto com o Morvan, e volta ao convés para as Sereias. */
/* p216.179: Capitão Scarps luta ao lado do herói (PixelLab: scripts/gerar_scarps_aliado.py → build_scarps_aliado.py).
   Folha nv-scarps-ally (128×128, 9 colunas): 0–8 parado, 9–14 correndo, 18–25 golpe de sabre. No convés (e no porão,
   o segundo Scarps) ele acompanha o herói; com inimigos perto do herói corre até o mais próximo e golpeia. Não toma
   dano, não anda por paredes (grade do navio) e, se ficar preso longe, reaparece atrás do herói. Durante falas para. */
const NV_SC = { spd: 168, reach: 46, cd: 950, leash: 330, follow: 120 };
function __nvScAnims(S) {
  const A = S.anims; if (A.exists("nvsc-idle")) return;
  A.create({ key: "nvsc-idle", frames: A.generateFrameNumbers("nv-scarps-ally", { start: 0, end: 8 }), frameRate: 7, repeat: -1 });
  A.create({ key: "nvsc-run", frames: A.generateFrameNumbers("nv-scarps-ally", { start: 9, end: 14 }), frameRate: 12, repeat: -1 });
  A.create({ key: "nvsc-atk", frames: A.generateFrameNumbers("nv-scarps-ally", { start: 18, end: 25 }), frameRate: 18, repeat: 0 });
}
function __nvScTick(S, o, dt) {
  const P = S.player, m = o.m; if (!P || !m.active) return;
  const T = 32, G = S.level.__organicGrid, free = (x, y) => G[Math.floor(y / T)]?.[Math.floor(x / T)] === 0;
  if ((P.y > 60 * T) !== (m.y > 60 * T)) return;                                          // o outro Scarps (convés × interior)
  let dH = Math.hypot(P.x - m.x, P.y - m.y);
  if (dH > 520 && !o.busy && !S.uiOpen) {                                                      // ficou muito para trás: reaparece perto do herói
    const side = P.flipX ? 1 : -1;
    for (const k of [2, 3, 1, -2, -3]) { const x = P.x + side * 36 * k, y = P.y; if (free(x, y)) { o.busy = 1; S.tweens.add({ targets: m, alpha: 0, duration: 160, onComplete: () => { m.setPosition(x, y); S.tweens.add({ targets: m, alpha: 1, duration: 220, onComplete: () => { o.busy = 0 } }) } }); break } }
    return;
  }
  o.sh.setPosition(m.x, m.y); m.setDepth(m.y);
  if (S.uiOpen || P.dead) { o.busy || m.anims.currentAnim?.key === "nvsc-idle" || m.play("nvsc-idle"); return }
  if (o.busy) return;
  const st = S.__nvSt, alive = e => e && e.active && !e.dead && (e.hp ?? 1) > 0;
  const L = (S.enemies?.getChildren?.() || []).concat([S.boss, st?.go?.a, st?.go?.b].filter(Boolean));
  let tg = null, bd = 1e9;
  for (const e of L) { if (!alive(e) || Math.hypot(e.x - P.x, e.y - P.y) > NV_SC.leash) continue; const d = Math.hypot(e.x - m.x, e.y - m.y); if (d < bd) { bd = d; tg = e } }
  let gx, gy, stop;
  if (tg) { const side = m.x < tg.x ? -1 : 1; gx = tg.x + side * (NV_SC.reach - 8); gy = tg.y; stop = 6 }
  else { const side = P.flipX ? 1 : -1; gx = P.x + side * 54; gy = P.y - 10; stop = NV_SC.follow * .5; if (dH < NV_SC.follow) { m.anims.currentAnim?.key !== "nvsc-idle" && m.play("nvsc-idle"); m.setFlipX(P.x < m.x); return } }
  const dx = gx - m.x, dy = gy - m.y, d = Math.hypot(dx, dy);
  if (tg && Math.abs(tg.x - m.x) < NV_SC.reach + 6 && Math.abs(tg.y - m.y) < 22) {          // golpe
    if (S.time.now < (o.cdU || 0)) { m.anims.currentAnim?.key !== "nvsc-idle" && m.play("nvsc-idle"); m.setFlipX(tg.x < m.x); return }
    o.busy = 1; o.cdU = S.time.now + NV_SC.cd; m.setFlipX(tg.x < m.x); m.play("nvsc-atk");
    S.time.delayedCall(230, () => {
      if (!m.active || !alive(tg) || Math.abs(tg.x - m.x) > NV_SC.reach + 20 || Math.abs(tg.y - m.y) > 34) return;
      const boss = tg === S.boss || tg === st?.go?.a || tg === st?.go?.b, base = Math.max(2, (S.stats?.total?.damage || 3) * .7), dmg = Math.max(1, Math.round(base * (boss ? .5 : 1)));
      try { tg.takeDamage(dmg, null, 0); o.hits = (o.hits || 0) + 1 } catch (e) {}
      try { S.effects?.burstTinted?.(tg.x, tg.y - 8, 0xe8d0a0, 8); S.effects?.floatText?.(tg.x, tg.y - 30, `${dmg}`, "#f0c070", 11) } catch (e) {}
      S.game.audioEngine?.sfx?.("sfx-hit");
    });
    m.once("animationcomplete", () => { o.busy = 0; m.active && m.play("nvsc-idle") });
    return;
  }
  if (d <= stop) { m.anims.currentAnim?.key !== "nvsc-idle" && m.play("nvsc-idle"); tg && m.setFlipX(tg.x < m.x); return }
  const v = NV_SC.spd * dt / 1e3, sx = dx / d * Math.min(v, d), sy = dy / d * Math.min(v, d);
  let mv = !1;
  if (free(m.x + sx, m.y + sy)) { m.x += sx; m.y += sy; mv = !0 } else if (free(m.x + sx, m.y)) { m.x += sx; mv = Math.abs(sx) > .05 } else if (free(m.x, m.y + sy)) { m.y += sy; mv = Math.abs(sy) > .05 }
  m.setFlipX(dx < 0); m.anims.currentAnim?.key !== "nvsc-run" && m.play("nvsc-run");
  o.stuck = mv ? 0 : (o.stuck || 0) + dt;
  if (o.stuck > 1200 && dH > 200) {                                                             // preso: reaparece atrás do herói
    o.stuck = 0; const side = P.flipX ? 1 : -1;
    for (const k of [1, 2, 3, -1, -2]) { const x = P.x + side * 40 * k, y = P.y; if (free(x, y)) { o.busy = 1; S.tweens.add({ targets: m, alpha: 0, duration: 160, onComplete: () => { m.setPosition(x, y); S.tweens.add({ targets: m, alpha: 1, duration: 200, onComplete: () => { o.busy = 0 } }) } }); break } }
  }
}
function __nvMate(S) {
  const st = S.__nvSt, T = 32; if (st.mate) return;
  const make = () => {
    if (st.mate || !S.sys.displayList) return;
    const ally = S.textures.exists("nv-scarps-ally"); ally && __nvScAnims(S);
    const put = (x, y) => {
      const sh = S.add.ellipse(x, y, 26, 7, 0, .32).setDepth(y - 1);
      if (ally) { const m = S.add.sprite(x, y, "nv-scarps-ally", 0).setOrigin(.5, .97).setScale(.47).setDepth(y).play("nvsc-idle"); return { m, sh } }
      const m = S.add.image(x, y, "nv-scarps").setOrigin(.5, .95).setScale(.52).setDepth(y).setTint(0xeadcd2).setAngle(-3);
      S.tweens.add({ targets: m, scaleY: m.scaleY * 1.025, duration: 1100, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" });
      return { m, sh };
    };
    st.mate = put(50 * T, 37 * T + 8);
    const U = (t, dt) => { const P = S.player; if (!P) return;
      for (const o of [st.mate, st.mateHold]) { if (!o) continue; if (ally) { try { __nvScTick(S, o, Math.min(dt || 16, 50)) } catch (e) {} } else o.m.setFlipX(P.x < o.m.x) } };
    S.events.on("update", U); S.events.once("shutdown", () => S.events.off("update", U));
    st.mateHoldOn = () => { if (!st.mateHold) st.mateHold = put(NV_HO.scarps[0] * T, NV_HO.scarps[1] * T + 30) };
  };
  const need = [["nv-scarps", "image", "assets/pixel-art/navio/scarps-prov.png"], ["scarps-p-talk", "image", "assets/pixel-art/navio/scarps-p-talk.png"], ["nv-scarps-ally", "sheet", "assets/pixel-art/navio/scarps-ally.png"]].filter(([k]) => !S.textures.exists(k));
  if (!need.length) return make();
  for (const [k, t, u] of need) t === "sheet" ? S.load.spritesheet(k, u, { frameWidth: 128, frameHeight: 128 }) : S.load.image(k, u);
  S.load.once("complete", make); S.load.start();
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
  const sl = g.registry.get("save:slot") || 1; let rData = null; try { const cr = Dn(sl); if (cr?.ok) rData = cr.data } catch (e) {}
  g.registry.set("mode", "campaign"); g.registry.set("save:slot", sl);
  g.scene.start("Game", { isNavio: !0, originMode: "campaign", endless: !1, depth: 1, slot: sl, classId: String(rData?.player?.classId || cls || window.__heroCls || "WARRIOR").toUpperCase(), restore: rData });
};
window.__buildNavioLevel = __buildNavioLevel;
window.__nvDbgEdge = c => __nvEdge(c)?.[1];   // testes (scripts/qa)
window.__nvDbg = { cp: (S, p) => { S.__nvSt.p = p; __nvCp(S, p) }, bow: S => __nvBow(S), helm: S => __nvHelm(S), lanterns: S => __nvLanterns(S), lower: S => __nvLower(S), hold: S => __nvHold(S), gorgonas: S => { S.__nvSt.p = 8; __nvGorgons(S); S.time.delayedCall(3000, () => __nvSay(S, "n8_gorgonas")) } };
