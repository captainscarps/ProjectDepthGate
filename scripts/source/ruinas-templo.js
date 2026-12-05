/* ══ p216.237: templo tomado pela floresta (salas de pedra das Ruínas Antigas) ════════════════════════════════════════════
   Entrada, Salão dos Antigos, Pátio Arruinado, Templo Perdido e Arena do Colosso. Nada é colado por cima de uma
   captura: cada peça é um sprite isolado do PixelLab (scripts/gerar_ruinas_templo.py → scripts/build_ruinas_templo.py →
   assets/pixel-art/ruins-temple/rt-*.png) posto sobre o chão e as paredes que já existem.
   • Objetos antigos (coluna quebrada, estátua, altar, pedra com musgo, fonte, fragmentos, raízes) trocam de desenho no
     mesmo lugar e com a mesma colisão (a base fica onde estava).
   • Peças grandes novas, sólidas só na base (o herói passa atrás da copa/dos blocos): árvore rompendo o piso (Arena) e escombros
     de teto, em cantos livres longe de portas, armadilhas e enigmas.
   • Decalques de chão sem borda quadrada (musgo entre as lajes, rachaduras com samambaia, raízes, folhas, mosaico do sol
     no Salão) e hera pendurada nas paredes de cima. Posições fixas por semente: iguais em toda partida. */
const __RT_SWAP = { "broken-column": "rt-coluna", "ancient-statue": "rt-estatua", "ruin-altar": "rt-altar", "altar": "rt-altar",
  "mossy-rock": "rt-pedra", "fountain": "rt-fonte", "temple-fragment": "rt-fragmento", "roots": "rt-raizes" };
const __RT_KEYS = ["coluna", "estatua", "altar", "pedra", "fonte", "fragmento", "arvore", "escombros", "musgo", "rachadura", "raizes", "folhas", "mosaico", "hera"];
// peças grandes: [sala, x, y (base), textura, largura sólida] — longe das portas (no Salão as duas portas laterais
// ficam na altura de cima, então só os escombros no canto de baixo)
const __RT_BIG = [   // a posição é ajustada para dentro se o desenho encostar numa parede (ou a peça não entra)
 ["salao-antigos", 1226, 1206, "rt-escombros", 70],
  ["templo", 1776, 1176, "rt-escombros", 70], ["arena-colosso", 686, 330, "rt-arvore", 40], ["arena-colosso", 1334, 360, "rt-escombros", 70]];
{ const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments);
    try { const L = this.load, op = L.path; L.setPath("");
      if (window.__rtOn) for (const k of __RT_KEYS) this.textures.exists("rt-" + k) || L.image("rt-" + k, `assets/pixel-art/ruins-temple/rt-${k}.png`);
      L.setPath(op) } catch (e) {}
    return r } }
function __rtRand(s) { return () => (s = (s * 1103515245 + 12345) & 2147483647, s / 2147483647) }
function __rtTemplo(S) {
  const L = S.level, W = S.dungeon?.wallLayer, G = S.dungeon?.solids; if (!L?.rooms || !W || !S.textures.exists("rt-arvore")) return;
  const rooms = L.rooms.filter(r => ["entrada-ruinas", "salao-antigos", "patio", "templo", "arena-colosso"].includes(r.id));
  const inRoom = (x, y, m = 0) => rooms.find(r => x >= r.rect.x * dt - m && x < (r.rect.x + r.rect.w) * dt + m && y >= r.rect.y * dt - 3 * dt - m && y < (r.rect.y + r.rect.h) * dt + m);
  const wall = (c, r) => !!W.getTileAt(c, r)?.collides;
  // regra do cenário: nenhum desenho passa por cima de parede. Um objeto em pé só pode ter o topo (¼ de cima)
  // diante da face da parede de cima, como os personagens; decalques de chão ficam 100% sobre o chão.
  const clear = (x0, y0, x1, y1) => { for (let r = Math.floor(y0 / dt); r <= Math.floor((y1 - 1) / dt); r++)
    for (let c = Math.floor(x0 / dt); c <= Math.floor((x1 - 1) / dt); c++) if (wall(c, r)) return !1; return !0 };
  const fitsUp = (x, y, w, h) => clear(x - w / 2, y - h * .75, x + w / 2, y);
  // 1) objetos antigos → desenho novo, base no mesmo ponto, colisão intocada
  const busy = [];
  for (const o of [...S.children.list]) { const k = o.texture?.key;
    if (o.type !== "Image" && o.type !== "Sprite") continue;
    if (/^(pz-|trap-|door|chest|cx-|ice-crystal|dx-crystal|merchant|shop|icon-)/.test(k || "")) busy.push([o.x, o.y, 44]);
    const nk = __RT_SWAP[k]; if (!nk || !inRoom(o.x, o.y, 64)) continue;
    if (o.type === "Sprite" || (k === "ruin-altar" && !o.body)) continue;   // altares de enigma ficam como estão
    const bottom = o.y + (1 - o.originY) * o.displayHeight, floor = o.depth <= 2;
    o.setTexture(nk); o.setScale(1); o.setOrigin(.5, 1); o.y = bottom;
    if (k === "temple-fragment" || k === "roots") o.setScale(.85);
    while (!fitsUp(o.x, o.y, o.displayWidth, o.displayHeight) && o.scale > .62) o.setScale(o.scale * .9);
    floor || o.setDepth(bottom - 2); busy.push([o.x, bottom, 40]) }
  for (const d of S.roomManager?.doors ?? []) busy.push([d.x, d.y, 80]);
  for (const t of S.traps?.getChildren?.() ?? []) busy.push([t.x, t.y, 30]);
  const free = (x, y, r) => busy.every(([bx, by, br]) => Math.hypot(bx - x, by - y) > br + r);
  // 2) peças grandes (sólidas na base)
  for (const [rid, x0, y0, key, bw] of __RT_BIG) { if (!rooms.some(r => r.id === rid)) continue;
    const fr = S.textures.getFrame(key); let x = null, y = y0, sc = 1;
    for (const k of [1, .88, .76]) for (const dy of [0, -8, -16, -24, -32]) for (const dx of [0, 8, -8, 16, -16, 24, -24, 32, -32, 40, -40, 48, -48, 64, -64])
      if (x == null && fitsUp(x0 + dx, y0 + dy, fr.width * k + 4, fr.height * k)) { x = x0 + dx; y = y0 + dy; sc = k }
    if (x == null) continue;
    const im = S.add.image(x, y, key).setOrigin(.5, 1).setScale(sc).setDepth(y - 4);
    if (G) { const z = S.add.zone(x, y - 9, bw * sc, 16); S.physics.add.existing(z, !0); G.add(z) }
    busy.push([x, y - 20, 60]) }
  // 3) decalques de chão e hera nas paredes de cima
  for (const r of rooms) { const R = r.rect, rnd = __rtRand(R.x * 977 + R.y * 131 + 7);
    const n = Math.round(R.w * R.h / 16);
    for (let i = 0, t = 0; i < n && t < n * 12; t++) {
      const c = R.x + rnd() * R.w, rw = R.y + rnd() * R.h, x = c * dt, y = rw * dt;
      // perto das paredes e cantos (o meio da sala fica limpo para lutar)
      const edge = Math.min(c - R.x, R.x + R.w - c, rw - R.y, R.y + R.h - rw); if (edge > 2.6 && rnd() < .8) continue;
      if (!free(x, y, 18)) continue;
      const kind = ["rt-musgo", "rt-musgo", "rt-rachadura", "rt-folhas", "rt-raizes", "rt-musgo"][Math.floor(rnd() * 6)];
      const sc = .75 + rnd() * .35, fr = S.textures.getFrame(kind), hw = Math.max(fr.width, fr.height) * sc / 2;
      if (!clear(x - hw, y - hw, x + hw, y + hw)) continue;
      S.add.image(x, y, kind).setDepth(1.5).setAlpha(.92).setAngle(kind === "rt-folhas" ? 0 : Math.floor(rnd() * 4) * 90)
        .setFlipX(rnd() < .5).setScale(sc).setTint(kind === "rt-musgo" || kind === "rt-rachadura" ? 15132390 : 11579568); i++ }
    for (let c = R.x + 1; c < R.x + R.w - 1;) {
      if (wall(c, R.y - 1) && !wall(c, R.y) && wall(c + 1, R.y - 1) && free((c + 1) * dt, R.y * dt, 30) && rnd() < .55) {
        S.add.image((c + 1) * dt, (R.y - 2) * dt, rnd() < .7 ? "rt-hera" : "rt-raizes").setOrigin(.5, 0).setDepth(R.y * dt + 8).setTint(13687984).setFlipX(rnd() < .5); c += 3 }
      else c += 1 } }
  // 4) floresta das Ruínas: as ruínas antes pintadas no chão (pareciam remendo) viram peças isoladas, sólidas na base,
  //    sem encostar em árvore/parede, água do lago ou outro objeto sólido (procura o lugar livre mais próximo)
  try { if (typeof __RF_PROPS !== "undefined" && G) {
    const solid = G.getChildren().map(o => o.body).filter(Boolean);
    const hitSolid = (x0, y0, x1, y1) => solid.some(b => b.x < x1 && b.x + b.width > x0 && b.y < y1 && b.y + b.height > y0);
    const pond = (x0, y0, x1, y1) => { for (let r = Math.floor(y0 / dt); r <= Math.floor((y1 - 1) / dt); r++) for (let c = Math.floor(x0 / dt); c <= Math.floor((x1 - 1) / dt); c++) if (__RF_POND.has(c + "," + r)) return !0; return !1 };
    for (const [x0, y0, key] of __RF_PROPS) { const fr = S.textures.getFrame(key); if (!fr) continue; let got = null;
      for (const k of [1, .88, .76]) for (const dy of [0, 8, -8, 16, -16, 24, -24, 32, -32]) for (const dx of [0, 8, -8, 16, -16, 24, -24, 32, -32, 48, -48, 64, -64]) {
        if (got) break; const x = x0 + dx, y = y0 + dy, w = fr.width * k, h = fr.height * k;
        if (!fitsUp(x, y, w + 4, h) || pond(x - w / 2, y - h * .6, x + w / 2, y + 4) || hitSolid(x - w * .4, y - 18, x + w * .4, y) || !free(x, y - 10, Math.min(30, w / 3))) continue;
        got = [x, y, k] }
      if (!got) continue; const [x, y, k] = got, bw = Math.round(fr.width * k * .62);
      S.add.image(x, y, key).setOrigin(.5, 1).setScale(k).setDepth(y - 4);
      const z = S.add.zone(x, y - 8, bw, 14); S.physics.add.existing(z, !0); G.add(z); busy.push([x, y - 10, 50]) } } } catch (e) { console.warn("[ruínas floresta]", e) }
  const sal = rooms.find(r => r.id === "salao-antigos");
  sal && S.add.image((sal.rect.x + sal.rect.w / 2) * dt, (sal.rect.y + sal.rect.h / 2 + .5) * dt, "rt-mosaico").setDepth(1.4) }
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    // p216.244: DESLIGADO a pedido — as peças (128 px reduzidas) destoavam do cenário natural e da resolução do jogo.
    // Salas de pedra e floresta das Ruínas voltam aos objetos originais. O código fica para referência.
    if (window.__rtOn) try { this.levelId === "ruins" && !this.endlessRun?.() && __rtTemplo(this) } catch (e) { console.warn("[templo]", e) }
    return r } }
