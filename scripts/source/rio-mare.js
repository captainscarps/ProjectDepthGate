/* ══ A Maré (p216.363) — o fim do mapa dos rios ════════════════════════════════════════════════════════════════════
   • As hordas ("A HORDA SE APROXIMA — RESISTA!") e a emboscada saíram do rio: ficam os inimigos de cada área (sem sala de exploração vazia), o desafio
     dos braseiros e a sala de elite.
   • Ao pegar o cristal da Górgona o portal NÃO abre: o herói estranha ("a guardiã disse que haveria portais…"), o cenário
     escurece como noite, ouve-se a maré alta e o herói segue por um novo corredor → fase "rio2" (A Maré).
   • A Maré: ilhotas ligadas por passagens estreitas de pedra, com correnteza forte contra o herói e o rugido da maré alta,
     até a arena enorme (Olho da Tempestade): começa a chuva forte com muitos raios e o Cthulhu sobe da poça central.
     Ele não fala: só grunhe (sons de scripts/build_sons_mare.py). Vencido, o tempo abre e o portal aparece; entrar nele
     conclui a masmorra do rio como sempre (portal selado → visão → volta à floresta).
   • Chão pintado: scripts/build_mare.py (geometria em scripts/art-src/ilhas/rio_mare_geo.json) → newmaps/rmb-*.png.
   • Chefe: scripts/patch_cthulhu.py (definição) + folha scripts/build_cthulhu.py.
   Se o herói sai da fase depois de pegar o cristal (ou morre na Maré), a próxima entrada no rio leva direto à Maré. */
const __RM = {
  L3(pt, en, es) { return typeof __L3 === "function" ? __L3(pt, en, es) : pt },
  slot(S) { try { return S.game.registry.get("save:slot") ?? 1 } catch (e) { return 1 } },
  key(S) { return "depthgate:rioMare:slot_" + this.slot(S) },
  /* p216.369: "rio concluído" = registrado na lista de portais (NÃO pela posse do cristal: ele já está no inventário quando o
     gancho de pegar o cristal roda — por isso a Maré nunca abria e o herói voltava direto para a floresta) */
  done(S, id = "rio") { try { if (S.completedDungeons?.includes(id)) return !0
      const sl = this.slot(S), cls = (S?.classDef?.id || S?.player?.classDef?.id || S?.game?.registry?.get("hub:classId") || "").toUpperCase()
      for (const k of ["depthgate:portals:slot_" + sl, cls ? "depthgate:portals:" + sl + ":" + cls : null]) if (k && JSON.parse(localStorage.getItem(k) || "[]").includes(id)) return !0 } catch (e) {} return !1 },
  flag(S) { try { return localStorage.getItem(this.key(S)) === "1" } catch (e) { return !1 } },
  setFlag(S, v) { try { v ? localStorage.setItem(this.key(S), "1") : localStorage.removeItem(this.key(S)) } catch (e) {} },
  banner(S, t, c = "#9fd0ff") { try { S.game.events.emit("ui:banner", t, c) } catch (e) {} },
  // corredores da Maré: sentido da correnteza (contra o herói, que anda sempre para a arena)
  CORR: [{ x: 18, y: 30, w: 16, h: 3, fx: -1, fy: 0 }, { x: 37, y: 14, w: 3, h: 12, fx: 0, fy: 1 }, { x: 44, y: 9, w: 26, h: 3, fx: -1, fy: 0 },
    { x: 73, y: 18, w: 3, h: 18, fx: 0, fy: -1 }, { x: 80, y: 39, w: 16, h: 3, fx: -1, fy: 0 }],
  ARENA: { x: 96, y: 14, w: 56, h: 36, cx: 124, cy: 32 },
  PUSH: 78,   // px/s contra o herói dentro dos corredores
  /* ── som: laços e golpes sintetizados (assets/audio/sfx) ── */
  play(S, name, g = 1) { try { __fsPlay(S, name, g) } catch (e) {} },
  loop(S, name, g) {
    try { const A = S.game?.audioEngine || window.__DED_GAME?.audioEngine; if (!A?.ctx || !A.sfxBus) return null;
      const c = A.ctx; c.state === "suspended" && c.resume?.(); __fsPlay(S, name, 0);
      const o = { gn: c.createGain(), src: null, dead: !1 }; o.gn.gain.value = 0; o.gn.connect(A.sfxBus);
      __fsPlay.B[name].then(buf => { if (o.dead) return; o.src = c.createBufferSource(); o.src.buffer = buf; o.src.loop = !0; o.src.connect(o.gn); o.src.start() }).catch(() => {});
      o.to = (v, sec = 1.2) => { try { o.gn.gain.cancelScheduledValues(c.currentTime); o.gn.gain.setTargetAtTime(v, c.currentTime, sec / 3) } catch (e) {} };
      o.stop = () => { o.dead = !0; try { o.to(0, .6); setTimeout(() => { try { o.src?.stop() } catch (e) {} try { o.gn.disconnect() } catch (e) {} }, 1500) } catch (e) {} };
      o.to(g); return o } catch (e) { return null } },
  grunt(S, k) { this.play(S, k || ["cthulhu-1", "cthulhu-3"][Math.random() * 2 | 0], 1) },
};
/* ── 1. sem hordas no rio ── */
try { __cdProf.rio = { ...__cdProf.def, obj: ["MECHANISM"], ambush: 0, explore: 0 } } catch (e) { console.warn("[mare] perfil", e) }
/* ── 2. a fase "rio2" ── */
try { __LZ.rio2 = { d: .5, c: 0x030814, r: 190, a: null, g: 0xbfd8ff } } catch (e) {}
{
  const room = (id, name, x, y, w, h, extra = {}) => ({ id, name, rect: { x, y, w, h }, ambient: .3, walls: [], enemies: [], decor: [], ...extra });
  ki.rio2 = {
    id: "rio2", name: "A Maré", noCd: !0,
    theme: { ...ki.rio.theme, id: "rio2", name: "A Maré", music: { explore: "musica_rio", boss: "boss-ambience" } },
    world: { cols: 160, rows: 64 },
    rooms: [room("mare-00", "Cais da Tempestade", 4, 26, 14, 10), room("mare-01", "Ilhota dos Corvos", 34, 26, 9, 10), room("mare-02", "Rochedo Alto", 32, 6, 12, 8),
      room("mare-03", "Recife", 70, 4, 9, 14), room("mare-04", "Baixio", 68, 36, 12, 8), room("mare-05", "Olho da Tempestade", 96, 14, 56, 36)],
    corridors: __RM.CORR.map(({ x, y, w, h }) => ({ x, y, w, h })), doors: [],
    playerSpawn: { col: 9, row: 31 }, next: null,
  };
}
/* a Maré só carrega a folha do Cthulhu (o resto da tabela vem de limpeza-assets.js) */
{ const B0 = __bossOfLevel; __bossOfLevel = function (d) { if (d?.levelId === "rio2" && !d.endless) return ["boss-cthulhu"]; return B0.apply(this, arguments) } }
/* ── 3. carregamento + pintura do chão da Maré ── */
{ const P0 = Sd.prototype.preload;
  Sd.prototype.preload = function () { const r = P0 ? P0.apply(this, arguments) : void 0;
    try { if ((this.scene?.settings?.data || {}).levelId === "rio2") { const L = this.load, B = "assets/pixel-art/newmaps/";
        for (let y = 0; y < 4; y++) for (let x = 0; x < 10; x++) this.textures.exists(`rmb-${x}-${y}`) || L.image(`rmb-${x}-${y}`, `${B}rmb-${x}-${y}.png`);
        for (const n of ["cover", "seal", ...Array.from({ length: 9 }, (_, i) => "mar-" + i)]) this.textures.exists("rmb-" + n) || L.image("rmb-" + n, `${B}rmb-${n}.png`);
        for (const n of ["vort", "surf"]) this.textures.exists("rmb-" + n) || L.spritesheet("rmb-" + n, `${B}rmb-${n}.png`, { frameWidth: 256, frameHeight: 256 });
        this.textures.exists("rmb-fall") || L.spritesheet("rmb-fall", B + "rmb-fall.png", { frameWidth: 26, frameHeight: 80 });
        this.textures.exists("rmb-mist") || L.spritesheet("rmb-mist", B + "rmb-mist.png", { frameWidth: 104, frameHeight: 52 });
        const frente = () => { for (const f of this.cache.json.get("rmb-meta").front || []) this.textures.exists(f[2]) || L.image(f[2], `${B}${f[2]}.png`) };
        if (this.cache.json.exists("rmb-meta")) frente(); else { L.json("rmb-meta", B + "rmb-meta.json"); L.once("filecomplete-json-rmb-meta", frente) }
        ["mare", "chuva", "vento", "onda-1", "onda-2", "trovao", "trovao-longe", "cthulhu-1", "cthulhu-2", "cthulhu-3"].forEach(n => __RM.play(this, n, 0)) } } catch (e) { console.warn("[mare] preload", e) }
    return r } }
function __rmRainTex(S) {
  if (S.textures.exists("rm-rain")) return;
  const t = S.textures.createCanvas("rm-rain", 256, 256), g = t.getContext(); let seed = 7; const R = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 46; i++) { const x = R() * 256, y = R() * 256, L = 16 + R() * 26, a = .25 + R() * .5;
    for (const [ox, oy] of [[0, 0], [256, 0], [-256, 0], [0, 256], [0, -256]]) { g.strokeStyle = `rgba(190,215,255,${a})`; g.lineWidth = 1 + (R() < .3); g.beginPath(); g.moveTo(x + ox, y + oy); g.lineTo(x + ox - L * .28, y + oy + L); g.stroke() } }
  t.refresh();
}
function __rmSetup(S) {
  if (S.__rmOn) return; S.__rmOn = 1;
  const M = S.cache.json.get("rmb-meta"), Z = M?.chunk || 512;
  try { S.dungeon.groundLayer?.setVisible(!1); S.dungeon.wallLayer?.setVisible(!1) } catch (e) {}
  S.cameras.main.setBackgroundColor(0x050c18);
  if (M) { for (let y = 0; y < M.rows; y++) for (let x = 0; x < M.cols; x++) S.textures.exists(`rmb-${x}-${y}`) && S.add.image(x * Z, y * Z, `rmb-${x}-${y}`).setOrigin(0).setDepth(-2);
    const G = S.dungeon?.solids;
    for (const [x, y, t, s, bw] of M.front || []) { if (!S.textures.exists(t)) continue; S.add.image(x, y, t).setOrigin(.5, 1).setDepth(y).setScale(s || 1);
      if (bw && G) { const z = S.add.zone(x, y - 5, bw, 10); S.physics.add.existing(z, !0); G.add(z) } } }
  try { M?.ver >= 2 && __rmWater(S, M) } catch (e) { console.warn("[mare] água", e) }
  __LZ.rio2.d = .5;
  S.__rm = { follow: [], storm: 0, bolts: 0, boss: null, foam: [], tide: __RM.loop(S, "mare", .5), wind: __RM.loop(S, "vento", .22), rain: null, done: 0 };
  /* p216.379: ondas isoladas quebrando nos rochedos (mais seguidas e fortes na tempestade) e trovão distante */
  const wave = () => { if (!S.__rm || !S.scene.isActive()) return; __RM.play(S, "onda-" + (1 + (Math.random() * 2 | 0)), S.__rm.storm ? .5 + Math.random() * .3 : .22 + Math.random() * .18);
    S.time.delayedCall((S.__rm.storm ? 2500 : 5000) + Math.random() * 5000, wave) };
  S.__rm.water = dt => S.__rmWaterUp?.(dt);
  S.time.delayedCall(2500, wave);
  const far = () => { if (!S.__rm || !S.scene.isActive()) return; S.__rm.storm || Math.random() < .5 ? __RM.play(S, "trovao-longe", .25 + Math.random() * .25) : 0; S.time.delayedCall(9000 + Math.random() * 12000, far) };
  S.time.delayedCall(6000, far);
  const cam = S.cameras.main; cam.fadeIn?.(900, 0, 4, 12);
  // espuma da correnteza nos corredores (corre contra o herói)
  for (const c of __RM.CORR) for (let i = 0; i < 16; i++) { const horiz = c.fx !== 0, len = (horiz ? c.w : c.h) * 32;
    const L = 12 + Math.random() * 22, o = S.add.rectangle(0, 0, horiz ? L : 2, horiz ? 2 : L, 0xdcecff, .55).setDepth(3).setBlendMode(j.BlendModes.ADD);
    const x0 = c.x * 32 + (horiz ? 0 : 6 + Math.random() * (c.w * 32 - 12)), y0 = c.y * 32 + (horiz ? 6 + Math.random() * (c.h * 32 - 12) : 0);
    const run = () => { const t0 = Math.random() * len; o.setPosition(x0 + (horiz ? (c.fx < 0 ? len - t0 : t0) : 0), y0 + (horiz ? 0 : (c.fy > 0 ? t0 : len - t0)));
      S.tweens.add({ targets: o, x: horiz ? x0 + (c.fx < 0 ? 0 : len) : o.x, y: horiz ? o.y : y0 + (c.fy > 0 ? len : 0), alpha: { from: .6, to: 0 }, duration: 700 + Math.random() * 600, onComplete: run }) };
    run() }
  S.events.once("shutdown", () => { S.__rm?.tide?.stop(); S.__rm?.wind?.stop(); S.__rm?.rain?.stop(); S.__rm = null; S.__rmOn = 0; S.__rmExit = 0 });   // a cena é reaproveitada ao reiniciar
  __RM.banner(S, __RM.L3("A MARÉ", "THE TIDE", "LA MAREA"), "#9fd0ff");
}
/* ── 3b. água viva (p216.379): TODA a animação vem de arte do PixelLab (scripts/art-src/agua → build_agua_art.py): mar bravo em ladrilho que se move,
   redemoinho na poça, espuma de arrebentação nas pedras da costa e cachoeiras. Por cima do mar corre a "cobertura" só com a terra (rmb-cover),
   de modo que a água só aparece onde é mar. O selo de runas pulsa só em brilho. ═ */
function __rmWater(S, M) {
  const NEAR = j.Textures?.FilterMode?.NEAREST, ADD = j.BlendModes.ADD, cam = S.cameras.main, st = { t: 0, k: 1, fi: 0, ft: 0 };
  try { for (const n of ["cover", "vort", "surf", "seal"]) S.textures.get("rmb-" + n)?.setFilter(NEAR); for (let i = 0; i < 9; i++) S.textures.get("rmb-mar-" + i)?.setFilter(NEAR) } catch (e) {}
  const sea = S.add.tileSprite(0, 0, 1400, 800, "rmb-mar-0").setDepth(-1.9).setTileScale(2).setAlpha(.82);
  const PP = [0, 1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 3, 2, 1];   // vai e volta: o primeiro e o último quadro do PixelLab não se emendam
  const mk = (key, fps) => { const k = "rm-" + key; S.anims.exists(k) || S.anims.create({ key: k, frames: PP.map(f => ({ key: "rmb-" + key, frame: f })), frameRate: fps, repeat: -1 }); return k };
  const vk = mk("vort", 9), sk = mk("surf", 8);
  // surf: espuma que quebra nas pedras da costa
  const surfs = []; for (const [x, y, a] of M.surf || []) { const f = S.add.sprite(x, y, "rmb-surf", 0).setDepth(-1.7).setScale(1.1).setAngle(a).setAlpha(.5); f.play({ key: sk, startFrame: Math.random() * 16 | 0 }); surfs.push(f);
    // a espuma avança contra a pedra e recua, na direção da terra (a mesma que a imagem aponta: 45° + ângulo)
    const r = (a + 45) * Math.PI / 180, d = 9 + Math.random() * 5, T = 2300 + Math.random() * 1200;
    S.tweens.add({ targets: f, x: x + Math.cos(r) * d, y: y + Math.sin(r) * d, alpha: { from: .35, to: .85 }, scale: { from: .95, to: 1.2 }, duration: T, yoyo: !0, repeat: -1, ease: "Sine.easeInOut", delay: Math.random() * T }) }
  S.add.image(0, 0, "rmb-cover").setOrigin(0).setScale(2).setDepth(-1.6);
  // redemoinho da poça central (por cima do mar; a cobertura não o esconde porque a poça é água)
  let vort = null; if (M.pool) { vort = S.add.sprite(M.pool[0], M.pool[1], "rmb-vort", 0).setDepth(-1.62).setScale(2).setAlpha(.96); vort.play(vk) }
  // cachoeiras (arte do PixelLab: coluna d'água + respingo)
  if (!S.anims.exists("rm-fall")) { const fr = (key) => [...Array(9).keys()].map(f => ({ key, frame: f }));
    S.anims.create({ key: "rm-fall", frames: fr("rmb-fall"), frameRate: 12, repeat: -1, yoyo: !0 });
    S.anims.create({ key: "rm-mist", frames: fr("rmb-mist"), frameRate: 8, repeat: -1, yoyo: !0 }) }
  for (const [x, y, w] of M.falls || []) {
    const f = S.add.sprite(x, y, "rmb-fall", 0).setOrigin(.5, 0).setDepth(-1.5).setScale(w > 1 ? 1.5 : 1, 1); f.play({ key: "rm-fall", startFrame: Math.random() * 9 | 0 });
    const m = S.add.sprite(x, y + 76, "rmb-mist", 0).setOrigin(.5, .85).setDepth(-1.45).setBlendMode(ADD).setAlpha(.85).setScale(w > 1 ? 1.1 : .8); m.play({ key: "rm-mist", startFrame: Math.random() * 9 | 0 }) }
  let seal = null; if (M.seal && S.textures.exists("rmb-seal")) seal = S.add.image(M.seal[0], M.seal[1], "rmb-seal").setScale(2).setDepth(-1.55).setBlendMode(ADD).setAlpha(.4);
  st.upd = dt => {
    const storm = S.__rm?.storm ? 1 : 0, k = st.k += ((storm ? 1.7 : 1) - st.k) * Math.min(1, dt * .8), v = cam.worldView, w = v.width + 96, h = v.height + 96;
    st.t += dt; st.ft += dt * k; if (st.ft > .11) { st.ft = 0; st.fi = (st.fi + 1) % 16; sea.setTexture("rmb-mar-" + PP[st.fi]) }
    if (sea.width !== (w | 0) || sea.height !== (h | 0)) sea.setSize(w | 0, h | 0); sea.setPosition(v.centerX, v.centerY);
    sea.tilePositionX = (v.centerX - w / 2) / 2 + st.t * 7 * k; sea.tilePositionY = (v.centerY - h / 2) / 2 + st.t * 3 * k; sea.setAlpha(.82 + .18 * storm);
    vort && (vort.anims.timeScale = k * 1.2); for (const f of surfs) f.anims.timeScale = k;
    seal?.setAlpha(.26 + (.2 + .22 * storm) * (.5 + .5 * Math.sin(st.t * (1.3 + 1.6 * storm)))) };
  S.__rmWaterSt = st; S.__rmWaterUp = st.upd;
}
function __rmFollowRect(S, col, a, depth) {
  const r = S.add.rectangle(0, 0, 4000, 3000, col, a).setDepth(depth).setScrollFactor(1); (S.__rm.follow ||= []).push(r); return r; }
/* ── 4. chuva, raios e trovões ── */
function __rmStorm(S, on) {
  const R = S.__rm; if (!R) return;
  if (on && !R.storm) { R.storm = 1; __rmRainTex(S);
    const cam = S.cameras.main, mk = (a, d, sc) => { const t = S.add.tileSprite(0, 0, 3200, 2200, "rm-rain").setDepth(d).setAlpha(0).setTileScale(sc); R.follow.push(t); S.tweens.add({ targets: t, alpha: a, duration: 3200 }); return t };
    R.rainA = mk(.55, 9100, 1); R.rainB = mk(.38, 9101, 1.6);
    R.tide?.to(.95, 3); R.wind?.to(.7, 4); R.rain = __RM.loop(S, "chuva", .75);
    const bolt = () => { if (!R.storm || !S.scene.isActive()) return;
      __rmBolt(S); S.time.delayedCall(900 + Math.random() * 2600, bolt) };
    S.time.delayedCall(900, bolt);
  } else if (!on && R.storm) { R.storm = 0; [R.rainA, R.rainB].forEach(t => t && S.tweens.add({ targets: t, alpha: 0, duration: 4000, onComplete: () => t.destroy() }));
    R.rain?.to(0, 3); setTimeout(() => R.rain?.stop(), 4000); R.tide?.to(.3, 4); R.wind?.to(.15, 5) }
}
function __rmBolt(S) {
  const cam = S.cameras.main, v = cam.worldView, x = v.x + 40 + Math.random() * (v.width - 80), yEnd = v.y + v.height * (.35 + Math.random() * .5);
  const g = S.add.graphics().setDepth(9300); let px = x + (Math.random() - .5) * 60, py = v.y - 20; const pts = [[px, py]];
  while (py < yEnd) { py += 18 + Math.random() * 26; px += (Math.random() - .5) * 46; pts.push([px, py]) }
  const draw = (w, c, a) => { g.lineStyle(w, c, a); g.beginPath(); g.moveTo(pts[0][0], pts[0][1]); for (const p of pts) g.lineTo(p[0], p[1]); g.strokePath() };
  draw(9, 0x6ea8ff, .35); draw(4, 0xcfe4ff, .7); draw(1.5, 0xffffff, 1);
  const fl = S.add.rectangle(cam.midPoint.x, cam.midPoint.y, 4000, 3000, 0xdbe9ff, 1).setAlpha(0).setDepth(9299);
  S.tweens.add({ targets: fl, alpha: { from: .5, to: 0 }, duration: 320, onComplete: () => fl.destroy() });
  S.tweens.add({ targets: g, alpha: 0, duration: 260, delay: 70, onComplete: () => g.destroy() });
  Math.random() < .5 && S.cameraSys?.shake?.(.003, 160);
  S.time.delayedCall(250 + Math.random() * 800, () => S.scene.isActive() && __RM.play(S, "trovao", .85));
}
/* ── 5. Cthulhu sobe da poça ── */
function __rmEmerge(S) {
  const R = S.__rm, A = __RM.ARENA, wx = A.cx * 32 + 16, wy = A.cy * 32 + 16;
  __rmStorm(S, !0);
  // a câmera deixa o herói e mostra a poça; o herói fica parado até o chefe terminar de subir
  const cam = S.cameras.main; S.uiOpen = !0; S.player?.setVelocity?.(0, 0); cam.stopFollow(); cam.pan(wx, wy - 40, 1800, "Sine.easeInOut");
  const back = () => { try { if (!S.scene.isActive()) return; S.uiOpen = !1; cam.startFollow(S.player, !0, typeof Ze !== "undefined" ? Ze.LERP : .08, typeof Ze !== "undefined" ? Ze.LERP : .08) } catch (e) {} };
  S.time.delayedCall(3200, () => {
    if (!S.scene.isActive()) return;
    S.cameraSys?.shake?.(.006, 3400); __RM.grunt(S, "cthulhu-3");
    const ring = () => { S.effects?.shockwaveRing?.(wx, wy, 70 + Math.random() * 40); S.effects?.burstTinted?.(wx + (Math.random() - .5) * 120, wy + (Math.random() - .5) * 60, 0x9ccfff, 8) };
    for (let i = 0; i < 9; i++) S.time.delayedCall(i * 380, ring);
    S.time.delayedCall(1100, () => {
      if (!S.scene.isActive()) return;
      const lv = S.levelId; S.levelId = "rio";   // mesma escala dos chefes das masmorras
      let b; try { b = S.spawnBoss("CTHULHU", wx, wy + 40, {}) } finally { S.levelId = lv }
      R.boss = b; const sc = b.scaleY, H = b.frame.height;
      b.__rmHold = 1; b.body.enable = !1; b.shadow?.setAlpha(0);
      const u0 = b.update; b.update = function (...q) { if (this.__rmHold) { return } return u0.apply(this, q) };
      b.arenaBounds = { x1: (A.x + 3) * 32, y1: (A.y + 4) * 32, x2: (A.x + A.w - 3) * 32, y2: (A.y + A.h - 2) * 32 };
      b.setFlipX(!1); const fy = wy + 40, st = { h: 6 };
      const place = () => { b.setCrop(0, 0, b.frame.width, st.h); b.y = fy + (H - st.h) * sc; b.setDepth(wy + 60) };
      place(); __RM.grunt(S, "cthulhu-2"); S.cameraSys?.shake?.(.008, 2600);
      S.tweens.add({ targets: st, h: H, duration: 3200, ease: "Sine.easeInOut", onUpdate: place, onComplete: () => {
        b.setCrop(); b.y = fy; b.__rmHold = 0; b.body.enable = !0; b.shadow?.setAlpha(1); b.state_ = "recover"; b.stateTimer = 1.2;
        S.effects?.shockwaveRing?.(wx, wy + 30, 150); S.cameraSys?.shake?.(.012, 500); __RM.grunt(S, "cthulhu-2");
        S.audioRef?.bossEntrance?.("boss-ambience"); S.game.events.emit("boss:spawned", b.data_.name, b.data_.subtitle); S.time.delayedCall(1500, back);
        // golpes grunhem; rosnado de fundo de tempos em tempos
        const T0 = b.startTelegraph; b.startTelegraph = function (k, t) { try { __RM.grunt(S, k === "ROAR" || k === "SHOCKWAVE" ? "cthulhu-2" : ["cthulhu-1", "cthulhu-3"][Math.random() * 2 | 0]) } catch (e) {} return T0.apply(this, arguments) };
        const idle = () => { if (!b.active || b.dead || !S.scene.isActive()) return; __RM.grunt(S, "cthulhu-3"); S.time.delayedCall(7000 + Math.random() * 6000, idle) };
        S.time.delayedCall(6000, idle);
        const on = (bb) => { if (bb?.typeKey !== "CTHULHU") return; S.game.events.off("boss:defeated", on); __rmWin(S) };
        S.game.events.on("boss:defeated", on); S.events.once("shutdown", () => S.game.events.off("boss:defeated", on)) } });
    });
  });
}
/* ── 6. vitória: o tempo abre e o portal aparece ── */
function __rmWin(S) {
  const R = S.__rm; if (!R || R.done) return; R.done = 1; __rmStorm(S, !1);
  S.time.delayedCall(2600, () => {
    if (!S.scene.isActive()) return;
    S.__lz?.C && S.tweens.addCounter({ from: S.__lz.C.d, to: .1, duration: 5000, onUpdate: t => { S.__lz.C.d = t.getValue() } });
    const A = __RM.ARENA, wx = A.cx * 32 + 16, wy = A.cy * 32 + 16, gl = S.add.rectangle(S.cameras.main.midPoint.x, S.cameras.main.midPoint.y, 4000, 3000, 0xfff0c8, 1).setAlpha(0).setDepth(9000).setBlendMode(j.BlendModes.ADD);
    R.follow.push(gl); S.tweens.add({ targets: gl, alpha: .1, duration: 4000 });
    __RM.banner(S, __RM.L3("A TEMPESTADE CEDE… UM PORTAL SE ABRE", "THE STORM BREAKS… A PORTAL OPENS", "LA TORMENTA CEDE… SE ABRE UN PORTAL"), "#ffe9a8");
    S.time.delayedCall(1200, () => {
      if (!S.scene.isActive()) return;
      let o = null; try { o = __PP.make(S, wx, wy + 30, "w", 1.25, 0xdff0ff, wy + 30) } catch (e) {}
      S.effects?.shockwaveRing?.(wx, wy + 20, 140); S.cameraSys?.shake?.(.006, 400);
      try { const cam = S.cameras.main; cam.stopFollow(); cam.pan(wx, wy - 30, 1400, "Sine.easeInOut");   // mostra o portal e devolve a câmera ao herói
        S.time.delayedCall(3600, () => { try { S.scene.isActive() && cam.startFollow(S.player, !0, typeof Ze !== "undefined" ? Ze.LERP : .08, typeof Ze !== "undefined" ? Ze.LERP : .08) } catch (e) {} }) } catch (e) {}
      const z = S.add.zone(wx, wy + 18, 40, 40); z.interactLabel = __RM.L3("Entrar no portal", "Enter the portal", "Entrar al portal");
      z.interact = () => { if (S.uiOpen || S.__rmExit || S.player?.dead) return; S.__rmExit = 1; __rmFinish(S) };
      S.dungeon.objects.push(z); S.events.once("shutdown", () => { const i = S.dungeon.objects.indexOf(z); i >= 0 && S.dungeon.objects.splice(i, 1) }) });
  });
}
function __rmFinish(S) {   // a mesma conclusão que o jogo dá a toda masmorra do Coração
  const pid = "rio"; (S.completedDungeons ??= []).includes(pid) || S.completedDungeons.push(pid);
  try { const sl = __RM.slot(S), cur = JSON.parse(localStorage.getItem("depthgate:portals:slot_" + sl) || "[]"); cur.includes(pid) || cur.push(pid); localStorage.setItem("depthgate:portals:slot_" + sl, JSON.stringify(cur)) } catch (e) {}
  __RM.setFlag(S, !1); try { localStorage.setItem("depthgate:rioMareM:slot_" + __RM.slot(S), "1") } catch (e) {} S.requestSave?.(100);
  S.game.events.emit("ui:banner", "CRISTAL OBTIDO! PORTAL SELADO!", "#c9a0ff");
  S.time.delayedCall(900, () => {
    if (!S.scene.isActive()) return;
    const lv = S.levelId; S.levelId = pid; try { __heroAfter(S, () => S.scene.isActive() && __vision(S, pid, () => S.scene.isActive() && (S.game.events.emit("ui:banner", "RETORNANDO À FLORESTA...", "#c9a0ff"), S.time.delayedCall(1200, () => S.scene.isActive() && (S.levelId = pid, __goLevel(S, "forest", { hubReturn: !0, fromLevel: pid })))))) } finally { S.levelId = lv }
  });
}
/* ── 7. o cristal do rio não abre o portal: abre a Maré ── */
function __rmNight(S) {
  if (S.__rmGoing) return; S.__rmGoing = 1; S.events.once("shutdown", () => { S.__rmGoing = 0 }); __RM.setFlag(S, !0); try { localStorage.getItem("depthgate:rioMareM:slot_" + __RM.slot(S)) || localStorage.setItem("depthgate:rioMareM:slot_" + __RM.slot(S), "m") } catch (e) {} S.requestSave?.(100);
  const nm = (typeof __HN !== "undefined" ? __HN[S.classDef?.id] : null) ?? S.classDef?.name ?? "", NM = String(nm).toUpperCase(), L3 = __RM.L3;
  const cam = S.cameras.main, ov = S.add.rectangle(cam.midPoint.x, cam.midPoint.y, 4000, 3000, 0x040a1c, 1).setAlpha(0).setDepth(8900);
  const tide = __RM.loop(S, "mare", 0); S.events.once("shutdown", () => tide?.stop());
  S.time.delayedCall(700, () => {
    if (!S.scene.isActive()) return;
    __dlg(S, [{ name: NM, text: L3("Algo aconteceu… A guardiã disse que haveria portais sempre que o cristal fosse pego. E nada se abriu.", "Something's wrong… The guardian said portals would open whenever the crystal was taken. And nothing opened.", "Algo pasó… La guardiana dijo que habría portales siempre que se tomara el cristal. Y nada se abrió.") }], () => {
      if (!S.scene.isActive()) return;
      S.uiOpen = !0; S.player?.setVelocity?.(0, 0);
      const f = () => { if (S.scene.isActive() && ov.active) ov.setPosition(S.cameras.main.midPoint.x, S.cameras.main.midPoint.y) }; S.events.on("update", f);
      S.tweens.add({ targets: ov, alpha: .78, duration: 3800, ease: "Sine.easeIn" }); tide?.to(1, 3.4); S.cameraSys?.shake?.(.003, 3600);
      S.time.delayedCall(4000, () => {
        if (!S.scene.isActive()) return;
        __dlg(S, [{ name: NM, text: L3("O céu… escureceu de uma vez. E esse som — é a maré subindo. Algo está me chamando pelas águas.", "The sky… went dark all at once. And that sound — it's the tide rising. Something is calling me across the water.", "El cielo… se oscureció de golpe. Y ese sonido: es la marea subiendo. Algo me llama por las aguas.") }], () => {
          if (!S.scene.isActive()) return;
          __RM.banner(S, L3("UM CAMINHO SE ABRE ENTRE AS ONDAS…", "A PATH OPENS BETWEEN THE WAVES…", "UN CAMINO SE ABRE ENTRE LAS OLAS…"), "#9fd0ff");
          S.time.delayedCall(1800, () => { S.events.off("update", f); S.transitioning = !1; S.uiOpen = !1; S.scene.isActive() && __goLevel(S, "rio2", {}) }) }) }) }) });
}
{ const H0 = __hubOnPickup;
  __hubOnPickup = function (S, it) {
    try { if (it?.type === "quest" && it.id === __CRY.rio && S.levelId === "rio") { __rmNight(S); return }   /* p216.378: também ao refazer a fase pela Guardiã (antes, com o rio já concluído, o cristal não abria nada e o herói ficava preso) */ } catch (e) { console.warn("[mare] cristal", e) }
    return H0.apply(this, arguments) } }
/* ── 8. gancho da cena: pinta a Maré, correnteza, gatilho da arena; atalho se o herói já pegou o cristal ── */
{ const C0 = Sd.prototype.create;
  Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { if (this.level?.id === "rio2") __rmSetup(this);
      else if (this.level?.id === "rio" && __RM.flag(this) && !(this.scene.settings.data || {}).noMare)
        this.time.delayedCall(400, () => this.scene.isActive() && __goLevel(this, "rio2", {})) } catch (e) { console.warn("[mare] create", e) }
    return r } }
{ const U0 = Sd.prototype.update;
  Sd.prototype.update = function (t, dt) { const r = U0.apply(this, arguments);
    try { const R = this.__rm; if (R && this.level?.id === "rio2") {
        const cam = this.cameras.main, mx = cam.midPoint.x, my = cam.midPoint.y; R.water?.(dt / 1e3);
        for (const o of R.follow) if (o?.active) { o.setPosition(mx, my); if (o.tilePositionX != null) { const k = o === R.rainB ? 1.5 : 1; o.tilePositionX += dt * .05 * k; o.tilePositionY -= dt * .62 * k } }
        const p = this.player; if (p?.body && !p.dead && !this.uiOpen) {
          const c = Math.floor(p.x / 32), rw = Math.floor(p.y / 32); let inC = !1;
          for (const k of __RM.CORR) if (c >= k.x && c < k.x + k.w && rw >= k.y && rw < k.y + k.h) { p.body.velocity.x += k.fx * __RM.PUSH; p.body.velocity.y += k.fy * __RM.PUSH; inC = !0; break }
          R.tide?.to(R.storm ? .95 : inC ? .9 : .38, .8);
          const A = __RM.ARENA; if (!R.bolts && p.x > (A.cx - 17) * 32 && p.y > A.y * 32 && p.y < (A.y + A.h) * 32) { R.bolts = 1; __rmEmerge(this) } } } } catch (e) {}
    return r } }
try { window.__rmDbg = { RM: __RM, setup: __rmSetup, storm: __rmStorm, bolt: __rmBolt, emerge: __rmEmerge, win: __rmWin, night: __rmNight } } catch (e) {}

/* p216.369: saves de quem já venceu a Górgona antes da correção — o gancho do cristal falhava e o herói voltava à floresta com o
   portal do rio selado, sem nunca ver a Maré. Ao carregar o save (uma única vez por espaço), o rio é reaberto: o cristal sai do
   inventário, o portal deixa de constar como concluído e a próxima entrada no rio leva direto à Maré. */
try { const D0 = Dn; Dn = function (sl = 1) { const r = D0.apply(this, arguments);
  try { const d = r?.ok && r.data, mk = "depthgate:rioMareM:slot_" + sl, items = d?.player?.items;
    if (d && d.campaign && Array.isArray(items) && !localStorage.getItem(mk) && items.some(q => q && q.id === __CRY.rio)) {
      d.player.items = items.filter(q => !(q && q.id === __CRY.rio));
      if (Array.isArray(d.campaign.completedDungeons)) d.campaign.completedDungeons = d.campaign.completedDungeons.filter(x => x !== "rio");
      const cls = String(d.player.classId || "").toUpperCase();
      for (const k of ["depthgate:portals:slot_" + sl, cls ? "depthgate:portals:" + sl + ":" + cls : null]) { if (!k) continue; try { const l = JSON.parse(localStorage.getItem(k) || "null"); Array.isArray(l) && localStorage.setItem(k, JSON.stringify(l.filter(x => x !== "rio"))) } catch (e) {} }
      localStorage.setItem("depthgate:rioMare:slot_" + sl, "1"); localStorage.setItem(mk, "m");
      if (d.campaign.levelId === "rio") { /* já dentro do rio: segue para a Maré no próximo carregamento da fase */ } }
  } catch (e) { console.warn("[mare] migração", e) }
  return r } } catch (e) { console.warn("[mare] Dn", e) }
