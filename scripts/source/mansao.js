/* ══ A Mansão Abandonada (p216.364) ═══════════════════════════════════════════════════════════════════════════════
   • Portal novo no Jardim Escondido do Coração da Floresta (lado direito, onde só havia um baú). Ao chegar, a Guardiã avisa:
     "esse portal costuma enlouquecer quem tenta atravessar".
   • Fase "mansao": jardim com tempestade forte e raios → Grande Hall (patamar com escada entre corrimãos, sacadas/mezaninos
     por cima do herói) → biblioteca, jantar, cozinha, salão, quartos e escritório → porão (adega e laboratório).
     Salas secretas: Gabinete (estante da biblioteca) e Câmara dos Retratos (guarda-roupa do quarto de hóspedes).
     Dentro de casa a tempestade aparece pelas janelas (flash dos raios, trovão abafado).
   • Inimigos: fantasmas e servos erguidos. Chefe final: Franky, no laboratório. Vencido, um portal leva de volta à floresta.
   • Arte: scripts/build_mansao.py (TilesetV2/PropsV2) → newmaps/mb-*.png, mb-props, mb-slab-*; dados em mansao-data.js (const __MB). */
const __MS = {
  L3(pt, en, es) { return typeof __L3 === "function" ? __L3(pt, en, es) : pt },
  slot(S) { try { return S.game.registry.get("save:slot") ?? 1 } catch (e) { return 1 } },
  key(S) { return "depthgate:mansao:slot_" + this.slot(S) },
  done(S) { try { return localStorage.getItem(this.key(S)) === "1" } catch (e) { return !1 } },
  setDone(S) { try { localStorage.setItem(this.key(S), "1") } catch (e) {} },
  T: 32,
  rect(id) { const r = __MB.rooms[id].rect; return { x: r.x * 32, y: r.y * 32, w: r.w * 32, h: r.h * 32 } },
  at(id, rx, ry) { const r = __MB.rooms[id].rect; return { x: (r.x + rx) * 32, y: (r.y + ry) * 32 } },
  roomAt(x, y) { const c = x / 32, r = y / 32; for (const k in __MB.rooms) { const q = __MB.rooms[k].rect; if (c >= q.x && c < q.x + q.w && r >= q.y && r < q.y + q.h) return k } return null },
  banner(S, t, c = "#e8d6ff") { try { S.game.events.emit("ui:banner", t, c) } catch (e) {} },
};
/* ── 1. a fase ── */
try { __LZ.mansao = { d: .6, c: 0x07050e, r: 215, a: null, g: 0xffe0b0 } } catch (e) {}
{
  const ENEM = {   // [tipo, col relativa, linha relativa]
    hall: [["GHOST", 8, 21], ["GHOST", 22, 23], ["GHOST", 15, 27], ["NECRO_SERVANT", 12, 24], ["NECRO_SERVANT", 18, 17], ["GHOST", 8, 8], ["GHOST", 22, 7], ["NECRO_SERVANT", 15, 7]],
    biblioteca: [["GHOST", 13, 11], ["GHOST", 5, 12], ["GHOST", 24, 13], ["NECRO_SERVANT", 13, 18], ["NECRO_SERVANT", 25, 16], ["NECRO_SERVANT", 4, 16]],
    jantar: [["NECRO_SERVANT", 4, 9], ["NECRO_SERVANT", 18, 9], ["NECRO_SERVANT", 11, 16], ["GHOST", 5, 14], ["GHOST", 17, 14]],
    cozinha: [["NECRO_SERVANT", 6, 9], ["NECRO_SERVANT", 15, 9], ["NECRO_SERVANT", 15, 14], ["NECRO_SERVANT", 8, 15], ["GHOST", 10, 15]],
    salao: [["GHOST", 7, 7], ["GHOST", 23, 7], ["NECRO_SERVANT", 11, 8], ["NECRO_SERVANT", 17, 8], ["NECRO_SERVANT", 14, 12]],
    quarto: [["GHOST", 6, 10], ["GHOST", 21, 10], ["GHOST", 12, 11], ["NECRO_SERVANT", 8, 13]],
    hospedes: [["GHOST", 10, 11], ["GHOST", 20, 11], ["GHOST", 15, 9], ["NECRO_SERVANT", 6, 12]],
    escritorio: [["GHOST", 5, 9], ["GHOST", 18, 10], ["NECRO_SERVANT", 9, 9], ["NECRO_SERVANT", 18, 14]],
    adega: [["NECRO_SERVANT", 6, 9], ["NECRO_SERVANT", 12, 8], ["NECRO_SERVANT", 18, 10], ["NECRO_SERVANT", 21, 13], ["GHOST", 14, 13], ["GHOST", 9, 13]],
  };
  const CHEST = { gabinete: [[11, 5]], camara: [[10, 7]], escritorio: [[3, 8]], adega: [[24, 8]] };
  const rooms = Object.values(__MB.rooms).map(m => {
    const r = m.rect;
    return { id: "ms-" + m.id, name: m.name, rect: { x: r.x, y: r.y, w: r.w, h: r.h }, ambient: m.amb, secret: m.secret || void 0,
      walls: m.id === "jardim" ? __MB.walls : [],
      enemies: (ENEM[m.id] || []).map(([type, c, rr]) => ({ type, col: r.x + c, row: r.y + rr })),
      decor: (CHEST[m.id] || []).map(([c, rr]) => ({ type: "chest", col: r.x + c, row: r.y + rr, solid: !0 })) };
  });
  const jd = __MB.rooms.jardim.rect;
  ki.mansao = {
    id: "mansao", name: "Mansão Abandonada", noCd: !0, theme: { ...ki.castle.theme, id: "mansao", name: "Mansão Abandonada", music: { explore: "catacombs-ambience", boss: "boss-ambience" } },
    world: { cols: __MB.world.cols, rows: __MB.world.rows }, rooms, corridors: __MB.corr.map(c => ({ ...c })), doors: [],
    playerSpawn: { col: jd.x + 16, row: jd.y + 25 }, next: null,
  };
}
{ const B0 = __bossOfLevel; __bossOfLevel = function (d) { if (d?.levelId === "mansao" && !d.endless) return ["boss-franky"]; return B0.apply(this, arguments) } }
/* ── 2. carregamento ── */
{ const P0 = Sd.prototype.preload;
  Sd.prototype.preload = function () { const r = P0 ? P0.apply(this, arguments) : void 0;
    try { if ((this.scene?.settings?.data || {}).levelId === "mansao") { const L = this.load, B = "assets/pixel-art/newmaps/", op = L.path; L.setPath("");
        const arte = () => { const M = this.cache.json.get("mb-meta");
            for (const c of M.chunks) { const [x, y] = c.split(","); this.textures.exists(`mb-${x}-${y}`) || L.image(`mb-${x}-${y}`, `${B}mb-${x}-${y}.png`) }
            for (const s of M.slabs) this.textures.exists("mb-slab-" + s.name) || L.image("mb-slab-" + s.name, `${B}mb-slab-${s.name}.png`) };
        if (this.cache.json.exists("mb-meta")) arte(); else { L.json("mb-meta", B + "mb-meta.json"); L.once("filecomplete-json-mb-meta", arte) }      // a arte sai da memória entre visitas; a ficha, não
        this.textures.exists("mb-props") || L.atlas("mb-props", B + "mb-props.png", B + "mb-props.json");
        L.setPath(op); ["chuva", "trovao"].forEach(n => __RM.play(this, n, 0)) } } catch (e) { console.warn("[mansao] preload", e) }
    return r } }
/* ── 3. montagem da cena ── */
function __msSetup(S) {
  if (S.__msOn) return; S.__msOn = 1;
  const M = S.cache.json.get("mb-meta"), Z = M?.chunk || 512, G = S.dungeon?.solids;
  try { S.dungeon.groundLayer?.setVisible(!1); S.dungeon.wallLayer?.setVisible(!1) } catch (e) {}
  S.cameras.main.setBackgroundColor(0x020204);
  for (const c of M?.chunks || []) { const [x, y] = c.split(",").map(Number); S.textures.exists(`mb-${x}-${y}`) && S.add.image(x * Z, y * Z, `mb-${x}-${y}`).setOrigin(0).setDepth(-2) }
  const solid = (x, y, w, h) => { if (!G) return; const z = S.add.zone(x, y, w, h); S.physics.add.existing(z, !0); G.add(z) };
  for (const [x, y, n, s, bw, bh, fl, dp] of __MB.props) {
    const im = S.add.image(x, y, "mb-props", n).setOrigin(.5, 1).setDepth(dp ?? y); fl && im.setFlipX(!0); n === "bancada_branca" && im.setTint(0xa89f94);   // mármore claro estourava em branco puro sob a luz

    if (bw) solid(x, y - bh / 2, bw, bh);
  }
  for (const [x, y] of __MB.pillars) solid(x, y - 6, 22, 14)
  // portas de verdade: batentes fixos, folha com colisão que abre quando o herói chega (nada de andar por cima da arte)
  const doors = [];
  for (const d of __MB.doors || []) {
    const im = S.add.image(d.x, d.y, "mb-props", `door-${d.kind}-0`).setOrigin(.5, 1).setDepth(d.y + 2);
    solid(d.x - 40, d.y - 16, 16, 32); solid(d.x + 40, d.y - 16, 16, 32);
    const sol = S.add.zone(d.x, d.y - 52, 64, 104);   /* p216.369: a folha fecha o vão TODO (da verga ao chão) — antes só os 28 px de baixo: dava para entrar pelo alto, por trás */ S.physics.add.existing(sol, !0); G?.add(sol);
    doors.push({ d, im, sol, open: !1, busy: !1 });
  }
  // pilares das sacadas (desenhados aqui: tronco de madeira)
  for (const [x, y] of __MB.pillars) { const g = S.add.graphics().setDepth(y); g.fillStyle(0x4a2c26, 1).fillRect(x - 9, y - 70, 18, 70); g.fillStyle(0x8a5a46, 1).fillRect(x - 9, y - 70, 5, 70); g.fillStyle(0x2a1618, 1).fillRect(x - 11, y - 6, 22, 6).fillRect(x - 11, y - 74, 22, 6) }
  // sacadas: por cima do herói; ficam translúcidas quando ele passa por baixo
  S.__ms = { doors, slabs: [], wins: [], rain: [], bolts: 0, room: null, ext: !1, cool: 0, boss: null, done: 0, warned: 0, lit: [] };
  for (const s of M?.slabs || []) { if (!S.textures.exists("mb-slab-" + s.name)) continue;
    const im = S.add.image(s.x, s.y, "mb-slab-" + s.name).setOrigin(0).setDepth(9000); S.__ms.slabs.push({ im, r: s.rect }) }
  // janelas: brilho do raio
  for (const [x, y, w, h] of M?.windows || []) { const g = S.add.rectangle(x + w / 2, y + h / 2, w, h, 0xbcd8ff, 1).setAlpha(0).setDepth(1).setBlendMode(j.BlendModes.ADD); S.__ms.wins.push(g) }
  // luzes das velas e da lareira
  for (const [x, y, r, c] of __MB.lights) S.lighting?.addLight?.({ x, y, radius: r, flicker: .18, color: c });
  // chuva (só no jardim) e som de tempestade
  try { __rmRainTex(S) } catch (e) {}
  const mk = (a, d, sc) => { const t = S.add.tileSprite(0, 0, 3200, 2200, "rm-rain").setDepth(d).setAlpha(0).setTileScale(sc); t.__a = a; S.__ms.rain.push(t); return t };
  mk(.55, 9100, 1); mk(.38, 9101, 1.6);
  S.__ms.snd = __RM.loop(S, "chuva", .25);
  S.cameras.main.fadeIn?.(900, 0, 0, 0);
  const bolt = () => { if (!S.scene.isActive()) return; const R = S.__ms; if (!R) return;
    if (R.ext) __rmBolt(S); else { __msFlash(S); S.time.delayedCall(250 + Math.random() * 1300, () => S.scene.isActive() && __RM.play(S, "mansao-trovao-" + (1 + (Math.random() * 3 | 0)), .7 + Math.random() * .3)) }
    S.time.delayedCall(2600 + Math.random() * 6200, bolt) };
  try { ["mansao-trovao-1", "mansao-trovao-2", "mansao-trovao-3", "mansao-apagao", "mansao-sombras", "mansao-luz"].forEach(n => __RM.play(S, n, 0)) } catch (e) {}
  S.time.delayedCall(1800, bolt);
  S.events.once("shutdown", () => { S.__ms?.snd?.stop(); S.__ms = null; S.__msOn = 0; S.__msBoss = 0 });
  __msObjects(S);
  __MS.banner(S, __MS.L3("MANSÃO ABANDONADA", "ABANDONED MANSION", "MANSIÓN ABANDONADA"), "#d8c8ff");
}
function __msFlash(S) {
  const R = S.__ms; if (!R) return; try { S.events.emit("ms:flash") } catch (e) {}
  for (const g of R.wins) S.tweens.add({ targets: g, alpha: { from: .75, to: 0 }, duration: 380, ease: "Quad.easeOut" });
  try { const C = S.__lz?.C; if (C) { const d0 = C.d; C.d = Math.max(.25, d0 - .12); S.time.delayedCall(140, () => { if (S.__lz?.C) S.__lz.C.d = d0 }) } } catch (e) {}
}
/* ── 4. objetos interativos e passagens ── */
function __msWarp(S, x, y, then) {
  const R = S.__ms, p = S.player; if (!R || !p || R.warping || S.uiOpen) return; R.warping = 1; p.setVelocity?.(0, 0);
  const cam = S.cameras.main;
  cam.fadeOut(240, 0, 0, 0, (c, t) => { if (t < 1) return;
    p.body?.reset ? p.body.reset(x, y) : p.setPosition(x, y); p.setPosition(x, y);
    try { cam.stopFollow(); cam.centerOn(x, y); cam.startFollow(p, !0, typeof Ze !== "undefined" ? Ze.LERP : .08, typeof Ze !== "undefined" ? Ze.LERP : .08) } catch (e) {}
    R.cool = S.time.now + 900; cam.fadeIn(300, 0, 0, 0); R.warping = 0; then?.() });
}
/* enc = [x central, meia largura, base do móvel]: o botão só aparece com o herói encostado, e acompanha ele ao longo do móvel */
function __msUse(S, x, y, label, fn, enc) {
  const z = S.add.zone(x, y, 44, 44); z.interactLabel = label; z.interact = () => { if (S.uiOpen || S.player?.dead || S.__ms?.warping) return; fn() };
  S.dungeon.objects.push(z);
  if (enc) { const [cx, mw, by] = enc, f = () => { const p = S.player; if (!p) return; const on = Math.abs(p.x - cx) < mw + 8 && p.y > by - 4 && p.y < by + 26; z.interactLabel = on ? label : null; z.setPosition(j.Math.Clamp(p.x, cx - mw, cx + mw), by - 6) };
    f(); S.events.on("update", f); S.events.once("shutdown", () => S.events.off("update", f)) }
  S.events.once("shutdown", () => { const i = S.dungeon.objects.indexOf(z); i >= 0 && S.dungeon.objects.splice(i, 1) });
}
function __msObjects(S) {
  const L3 = __MS.L3, A = __MS.at;
  // estante da biblioteca <-> gabinete secreto
  const b = A("biblioteca", 23.6, 7.3), g = A("gabinete", 4, 6.8), gb = A("gabinete", 5.1, 6.9);
  __msUse(S, b.x, b.y, L3("Examinar a estante", "Examine the bookcase", "Examinar el estante"), () => { __MS.banner(S, L3("UMA PASSAGEM SECRETA SE ABRE…", "A SECRET PASSAGE OPENS…", "SE ABRE UN PASAJE SECRETO…"), "#ffe9a8"); __msWarp(S, gb.x, gb.y) }, [953, 62, 1488]);
  __msUse(S, g.x, g.y, L3("Voltar à biblioteca", "Back to the library", "Volver a la biblioteca"), () => __msWarp(S, b.x, b.y + 30), [326, 62, 2320]);
  // guarda-roupa do quarto de hóspedes <-> câmara dos retratos
  const w = A("hospedes", 27.4, 7.6), cm = A("camara", 3.4, 7.3), cb = A("camara", 3, 6.8);
  __msUse(S, w.x, w.y, L3("Entrar no guarda-roupa", "Enter the wardrobe", "Entrar al armario"), () => { __MS.banner(S, L3("O FUNDO DO ARMÁRIO SE ABRE…", "THE BACK OF THE WARDROBE OPENS…", "EL FONDO DEL ARMARIO SE ABRE…"), "#ffe9a8"); __msWarp(S, cm.x, cm.y) }, [2284, 38, 272]);
  __msUse(S, cb.x, cb.y, L3("Voltar pelo guarda-roupa", "Back through the wardrobe", "Volver por el armario"), () => __msWarp(S, w.x, w.y + 40));
  // portas e escadas por toque (teste a cada quadro no update)
  const J = __MB.rooms.jardim.rect, H = __MB.rooms.hall.rect, K = __MB.rooms.cozinha.rect, D = __MB.rooms.adega.rect;
  S.__ms.auto = [
    { x0: (K.x + 1) * 32, x1: (K.x + 4) * 32, y0: (K.y + 14) * 32, y1: (K.y + 17) * 32, go: () => __msWarp(S, (D.x + 21.5) * 32, (D.y + 12) * 32, () => __MS.banner(S, __MS.L3("PORÃO", "CELLAR", "SÓTANO"), "#b8a8d8")) },
    { x0: (D.x + 23) * 32, x1: (D.x + 26) * 32, y0: (D.y + 11) * 32, y1: (D.y + 14) * 32, go: () => __msWarp(S, (K.x + 4.6) * 32, (K.y + 15.2) * 32) },
  ];
}
/* ── portas: abrem sozinhas quando o herói chega pela frente, fecham quando ele se afasta; a passagem leva ao outro lado ── */
function __msDoors(S, p, R) {
  const set = (D, st) => { if (D.open === st || D.busy) return; D.busy = !0; D.open = st;
    const f = st ? [1, 2] : [1, 0], k = D.d.kind; D.im.setTexture("mb-props", `door-${k}-${f[0]}`);
    st && (D.sol.body.enable = !1, D.im.setDepth(D.d.y - 130));   /* aberta: o herói passa NA FRENTE da arte (andando pelo vão) */
    S.time.delayedCall(90, () => { D.im.setTexture("mb-props", `door-${k}-${f[1]}`); !st && (D.sol.body.enable = !0, D.im.setDepth(D.d.y + 2)); D.busy = !1 }) };
  for (const D of R.doors) { const d = D.d, dx = Math.abs(p.x - d.x), dy = p.y - d.y;
    const near = dx < 62 && dy > -150 && dy < 54, inside = dx < 50 && dy > -118 && dy < 26;   /* abre dos DOIS lados (frente e fundo) e fica aberta enquanto o herói está no vão */
    if (near && !D.open) set(D, !0); else if (!near && D.open && !inside) set(D, !1);
    if (D.open && d.trig && !S.uiOpen && !R.warping && S.time.now > R.cool && p.x > d.trig[0] && p.x < d.trig[2] && p.y > d.trig[1] && p.y < d.trig[3]) {
      const o = R.doors.find(q => q.d.id === (d.to === "hall" ? "exit" : "front"))?.d; if (!o) continue;
      __msWarp(S, o.x, o.y + 58, () => __MS.banner(S, d.to === "hall" ? __MS.L3("GRANDE HALL", "GRAND HALL", "GRAN VESTÍBULO") : __MS.L3("JARDIM DA MANSÃO", "MANSION GARDEN", "JARDÍN DE LA MANSIÓN"), "#d8c8ff")); break } }
}
/* ── 5. Franky ── */
function __msBoss(S) {
  const R = S.__ms; if (!R || R.boss || R.done) return; const lb = __MB.rooms.lab.rect, wx = (lb.x + 22) * 32, wy = (lb.y + 14) * 32;
  R.boss = 1; __MS.banner(S, __MS.L3("O LABORATÓRIO DO FRANKY", "FRANKY'S LABORATORY", "EL LABORATORIO DE FRANKY"), "#c8ffb0");
  S.cameraSys?.shake?.(.004, 500); __msFlash(S);
  S.time.delayedCall(900, () => {
    if (!S.scene.isActive()) return;
    const lv = S.levelId; S.levelId = "rio"; let b; try { b = S.spawnBoss("FRANKY", wx, wy, {}) } finally { S.levelId = lv }
    R.boss = b; try { const k = 2.3; if (b.maxHp) { b.maxHp = Math.round(b.maxHp * k); b.hp = b.maxHp } } catch (e) {}
    b.arenaBounds = { x1: (lb.x + 3) * 32, y1: (lb.y + 4) * 32, x2: (lb.x + lb.w - 3) * 32, y2: (lb.y + lb.h - 2) * 32 };
    S.audioRef?.bossEntrance?.("boss-ambience"); S.game.events.emit("boss:spawned", b.data_.name, b.data_.subtitle);
    const on = (bb) => { if (bb?.typeKey !== "FRANKY") return; S.game.events.off("boss:defeated", on); __msWin(S, wx, wy) };
    S.game.events.on("boss:defeated", on); S.events.once("shutdown", () => S.game.events.off("boss:defeated", on));
  });
}
function __msWin(S, wx, wy) {
  const R = S.__ms; if (!R || R.done) return; R.done = 1; __MS.setDone(S); S.requestSave?.(100);
  const L3 = __MS.L3;
  const portal = () => {
    if (!S.scene.isActive()) return;
    __MS.banner(S, L3("A MANSÃO SE CALA… UM PORTAL SE ABRE", "THE MANSION FALLS SILENT… A PORTAL OPENS", "LA MANSIÓN CALLA… SE ABRE UN PORTAL"), "#ffe9a8");
    let o = null; try { o = __PP.make(S, wx, wy + 30, "w", 1.25, 0xe8d8ff, wy + 30) } catch (e) {}
    S.effects?.shockwaveRing?.(wx, wy + 20, 140); S.cameraSys?.shake?.(.006, 400);
    const z = S.add.zone(wx, wy + 18, 40, 40); z.interactLabel = L3("Voltar à floresta", "Return to the forest", "Volver al bosque");
    z.interact = () => { if (S.uiOpen || S.__msExit || S.player?.dead) return; S.__msExit = 1; S.game.events.emit("ui:banner", "RETORNANDO À FLORESTA...", "#c9a0ff"); S.time.delayedCall(900, () => { S.__msExit = 0; S.scene.isActive() && __goLevel(S, "forest", { hubReturn: !0, fromLevel: "mansao" }) }) };
    S.dungeon.objects.push(z); S.events.once("shutdown", () => { const i = S.dungeon.objects.indexOf(z); i >= 0 && S.dungeon.objects.splice(i, 1) });
  };
  S.time.delayedCall(2200, () => {
    if (!S.scene.isActive()) return;
    let has = !1; try { has = !!__petSt(S).own?.fantasma } catch (e) {}
    if (has) return portal();
    // o cristal da Mansão: quem o pega ganha o Espectro, o cão fantasma
    const x = wx, y = wy + 14, g = S.add.graphics().setDepth(y + 2), gl = S.add.image(x, y - 22, "light").setScale(.8).setBlendMode(j.BlendModes.ADD).setTint(0x7ff5ff).setAlpha(.6).setDepth(y + 1);
    g.fillStyle(0x2ad6e8, 1).fillPoints([{ x: 0, y: -40 }, { x: 11, y: -22 }, { x: 0, y: -2 }, { x: -11, y: -22 }], !0);
    g.fillStyle(0xbffcff, 1).fillPoints([{ x: 0, y: -40 }, { x: 11, y: -22 }, { x: 0, y: -22 }], !0);
    g.fillStyle(0x1690b8, 1).fillPoints([{ x: 0, y: -22 }, { x: 11, y: -22 }, { x: 0, y: -2 }], !0);
    g.lineStyle(1, 0x0a4c66, 1).strokePoints([{ x: 0, y: -40 }, { x: 11, y: -22 }, { x: 0, y: -2 }, { x: -11, y: -22 }], !0); g.setPosition(x, y);
    S.tweens.add({ targets: g, y: y - 5, duration: 1300, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" });
    S.tweens.add({ targets: gl, alpha: .25, scale: 1.05, duration: 1300, yoyo: !0, repeat: -1 });
    S.lighting?.addLight?.({ x, y: y - 24, radius: 150, flicker: .12, color: 0x7ff5ff });
    S.effects?.shockwaveRing?.(x, y, 90); S.game.audioEngine?.sfx?.("sfx-portal");
    __MS.banner(S, L3("UM CRISTAL BRILHA ONDE O FRANKY CAIU", "A CRYSTAL GLOWS WHERE FRANKY FELL", "UN CRISTAL BRILLA DONDE CAYÓ FRANKY"), "#9ff4ff");
    const z = S.add.zone(x, y - 10, 46, 46); z.interactLabel = L3("Pegar o cristal da Mansão", "Take the Mansion crystal", "Tomar el cristal de la Mansión");
    z.interact = () => {
      if (S.uiOpen || S.player?.dead || z.__got) return; z.__got = 1;
      try { const ps = __petSt(S); ps.own ??= {}; ps.mis ??= {}; ps.own.fantasma = 1; ps.mis.fantasma ??= 0; ps.act = "fantasma"; __petSave(S, ps) } catch (e) { console.warn("[mansao] pet", e) }
      S.effects?.burstTinted?.(x, y - 20, 0x7ff5ff, 22); S.effects?.shockwaveRing?.(x, y - 10, 120); S.cameraSys?.shake?.(.005, 300); S.game.audioEngine?.sfx?.("sfx-portal");
      g.destroy(); gl.destroy(); const i = S.dungeon.objects.indexOf(z); i >= 0 && S.dungeon.objects.splice(i, 1);
      __MS.banner(S, L3("CRISTAL OBTIDO! O ESPECTRO, UM CÃO FANTASMA, AGORA TE ACOMPANHA", "CRYSTAL OBTAINED! THE ESPECTRO, A GHOST HOUND, NOW FOLLOWS YOU", "¡CRISTAL OBTENIDO! EL ESPECTRO, UN PERRO FANTASMA, TE ACOMPAÑA"), "#9ff4ff");
      try { window.__dgPets?.swap?.(S) } catch (e) {}
      S.requestSave?.(100); S.time.delayedCall(2600, portal);
    };
    S.dungeon.objects.push(z); S.events.once("shutdown", () => { const i = S.dungeon.objects.indexOf(z); i >= 0 && S.dungeon.objects.splice(i, 1) });
  });
}
/* ── 6. ganchos da cena ── */
{ const C0 = Sd.prototype.create;
  Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { if (this.level?.id === "mansao") __msSetup(this); else if (this.level?.id === "forest") __msForest(this) } catch (e) { console.warn("[mansao] create", e) }
    return r } }
{ const U0 = Sd.prototype.update;
  Sd.prototype.update = function (t, dt) { const r = U0.apply(this, arguments);
    try { const R = this.__ms; if (R && this.level?.id === "mansao") {
        const cam = this.cameras.main, mx = cam.midPoint.x, my = cam.midPoint.y, p = this.player;
        const room = p ? __MS.roomAt(p.x, p.y) : null; R.room = room; R.ext = room === "jardim";
        for (const o of R.rain) if (o?.active) { o.setPosition(mx, my); const k = o.tileScaleX > 1 ? 1.5 : 1; o.tilePositionX += dt * .05 * k; o.tilePositionY -= dt * .62 * k; const tg = R.ext ? o.__a : 0; o.alpha += (tg - o.alpha) * Math.min(1, dt * .004) }
        R.snd?.to(R.ext ? .7 : .22, .8);
        if (p && !p.dead) {
          for (const s of R.slabs) { const under = p.x >= s.r[0] && p.x <= s.r[0] + s.r[2] && p.y >= s.r[1] - 30 && p.y <= s.r[1] + s.r[3] + 40; s.im.alpha += ((under ? .3 : 1) - s.im.alpha) * Math.min(1, dt * .012) }
          __msDoors(this, p, R);
          if (!this.uiOpen && !R.warping && this.time.now > R.cool) for (const a of R.auto) if (p.x > a.x0 && p.x < a.x1 && p.y > a.y0 && p.y < a.y1) { a.go(); break }
          const lb = __MB.rooms.lab.rect; if (!R.boss && !R.done && (!__MS.done(this) || this.__rv) && room === "lab" && p.x > (lb.x + 6) * 32) __msBoss(this);
          if (!R.boss && !R.done && __MS.done(this) && !this.__rv && room === "lab" && p.x > (lb.x + 6) * 32) { R.boss = 1 }   // já vencido: o laboratório fica vazio
        } } } catch (e) {}
    return r } }
/* ── 7. Coração da Floresta: o portal no Jardim Escondido ── */
function __msForest(S) {
  if (S.__msPortal) return; S.__msPortal = 1;
  const J = { x: 60 * 32, y: 10 * 32, w: 10 * 32, h: 8 * 32 }, px = 67.4 * 32, py = 16.2 * 32;
  let o = null; try { o = __PP.make(S, px, py, "w", 1.05, 0xb888ff, py) } catch (e) {}
  const gl = S.add.image(px, py - 34, "light").setScale(.5).setBlendMode(j.BlendModes.ADD).setTint(0x9a6aff).setAlpha(.4).setDepth(py - 1);
  S.tweens.add({ targets: gl, alpha: .18, scale: .6, duration: 1500, yoyo: !0, repeat: -1 }); S.lighting?.addLight?.({ x: px, y: py - 30, radius: 130, flicker: .15, color: 0x9a6aff });
  const z = S.add.zone(px, py - 6, 46, 46); z.interactLabel = __MS.L3("Entrar: Mansão Abandonada", "Enter: Abandoned Mansion", "Entrar: Mansión Abandonada");
  /* p216.369: concluída, a Mansão fica SELADA como os outros portais (só a Guardiã reabre, pelo menu de revisitas) */
  const sealed = __MS.done(S);
  if (sealed) { try { o?.s?.anims?.pause?.(); o?.ov?.anims?.pause?.(); o?.s?.setTint?.(0x5a5a68); o?.ov?.setAlpha?.(0); gl.setAlpha(.08); S.tweens.killTweensOf(gl) } catch (e) {}
    z.interactLabel = __MS.L3("Portal selado (concluído)", "Portal sealed (completed)", "Portal sellado (completado)") }
  z.interact = () => { if (S.uiOpen || S.transitioning || S.__msGo) return;
    if (sealed) { try { S.effects.floatText(px, py - 40, __MS.L3("Selado — já concluído", "Sealed — already completed", "Sellado — ya completado"), "#c9a24a") } catch (e) {} return }
    S.__msGo = 1; S.game.audioEngine?.stinger?.("portal"); S.cameraSys?.fadeOut?.(600, () => { S.__msGo = 0; __goLevel(S, "mansao", {}) }) || (S.__msGo = 0, __goLevel(S, "mansao", {})) };
  S.dungeon.objects.push(z); S.events.once("shutdown", () => { S.__msPortal = 0; const i = S.dungeon.objects.indexOf(z); i >= 0 && S.dungeon.objects.splice(i, 1) });
  // a Guardiã avisa na primeira vez que o herói chega ao jardim
  const U = () => { const p = S.player; if (!p || S.uiOpen || S.transitioning) return;
    if (p.x > J.x && p.x < J.x + J.w && p.y > J.y && p.y < J.y + J.h) { S.events.off("update", U);
      if (!__stFlag(S, "mansaoWarn")) { __stFlag(S, "mansaoWarn", !0); __dlg(S, [__WQ.G(__MS.L3("Cuidado. Esse portal costuma enlouquecer quem tenta atravessá-lo.", "Careful. That portal tends to drive mad anyone who tries to cross it.", "Cuidado. Ese portal suele enloquecer a quien intenta cruzarlo."), "aggression")]) } } };
  S.events.on("update", U); S.events.once("shutdown", () => S.events.off("update", U));
}
{ const RT = __hubReturnTalk;
  __hubReturnTalk = function (S, from) {
    if (from === "mansao") { if (!S.__guard || S.__guard.intro) return; __gSay(S, [__WQ.G(__MS.L3("Você voltou inteiro… A Mansão devora a razão de muita gente. Fico aliviada.", "You came back in one piece… The Mansion devours many a mind. I'm relieved.", "Volviste de una pieza… La Mansión devora la razón de muchos. Me alivia."), "smile")]); return }
    return RT.apply(this, arguments) } }
try { window.__msDbg = { MS: __MS, setup: __msSetup, warp: __msWarp, boss: __msBoss, win: __msWin, flash: __msFlash } } catch (e) {}

/* ── morte na Mansão: a tela de derrota passa a oferecer "VOLTAR À FLORESTA" (antes só tinha "tentar de novo" → seleção de herói) ── */
{ const G0 = Vd.prototype.onGameOver;
  Vd.prototype.onGameOver = function () {
    const g = this.scene.get("Game");
    if (g?.levelId === "mansao" && !__HUBD.includes("mansao")) { __HUBD.push("mansao"); try { return G0.apply(this, arguments) } finally { const i = __HUBD.indexOf("mansao"); i >= 0 && __HUBD.splice(i, 1) } }
    return G0.apply(this, arguments) } }
/* o save feito dentro da Mansão continua na floresta (como o navio e a fenda) */
{ const N1 = Dn; Dn = function () { const r = N1.apply(this, arguments); try { const c = r?.data?.campaign; if (c && c.levelId === "mansao") { c.levelId = "forest"; c.rooms = {}; c.roomId = null } } catch (e) {} return r } }

/* ── p216.369: concluída, a Mansão vira "portal concluído": a Guardiã a reabre pelo menu de revisitas (mais perigosa a cada volta) ── */
{ const PD = __isPortalDone; __isPortalDone = function (S, id) { if (id === "mansao") return __MS.done(S); return PD.apply(this, arguments) } }
{ const RM = __revisitMenu; __revisitMenu = function (S) {
    if (S && !__HUBD.includes("mansao") && __MS.done(S)) { __HUBD.push("mansao"); try { return RM.apply(this, arguments) } finally { const i = __HUBD.indexOf("mansao"); i >= 0 && __HUBD.splice(i, 1) } }
    return RM.apply(this, arguments) } }
