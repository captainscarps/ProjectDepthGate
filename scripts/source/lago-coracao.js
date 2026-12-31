/* ══ Lago atrás do Coração da Floresta (p216.384) ═══════════════════════════════════════════════════════════════════
   • Trilha nova atrás da estátua da Guardiã (entre as Catacumbas e a Cidadela Glacial): leva a uma clareira com um lago
     grande, um píer, a cabana de toras do Refúgio (interior: cabana.js) e um bosque de corte.
   • A clareira é a sala "lago", nas colunas novas da floresta (92→138): o mapa antigo não muda de lugar. A trilha liga as
     duas pontas com um escurecer de tela.
   • Cortar árvore: perto do tronco, Interagir. O herói usa a folha <classe>-chop.png (8 quadros, impacto no 4). A árvore treme,
     solta folhas, cai para o lado oposto, deixa o toco e dá madeira; só volta depois que o herói dorme (materiais.js). Andar cancela.
   • Encher o balde: no meio do píer, folha <classe>-agua.png (enche no quadro 4); cada balde dá uma água para a forja.
   • Armaduras únicas e cabeça descoberta ainda não têm essas folhas: usam a do herói base durante a ação.
   Mapa e dados: scripts/build_lago_coracao.py (gera este arquivo a partir de lago-coracao.tpl.js + lago-coracao.json). */
const __LG = {"rect":[100,4,32,22],"cols":138,"walls":[[100,4,7,1],[125,4,7,1],[100,5,4,1],[115,5,1,1],[128,5,4,1],[100,6,2,1],[106,6,15,1],[130,6,2,1],[100,7,2,1],[104,7,18,1],[130,7,2,1],[100,8,1,1],[102,8,19,1],[131,8,1,1],[100,9,1,1],[102,9,17,1],[131,9,1,1],[102,10,20,1],[102,11,20,1],[102,12,20,1],[101,13,21,1],[101,14,21,1],[101,15,11,1],[113,15,9,1],[102,16,5,1],[108,16,3,1],[113,16,9,1],[103,17,4,1],[108,17,1,1],[113,17,9,1],[131,20,1,1],[131,21,1,1],[130,22,2,1],[100,23,2,1],[130,23,2,1],[100,24,4,1],[128,24,4,1],[100,25,7,1],[125,25,7,1]],"cut":[[3982,390,"frt-0-0"],[4084,360,"frt-5-0"],[4046,478,"frt-1-0"],[4130,526,"frt-0-0"],[4000,694,"frt-5-0"],[4100,668,"frt-2-0"],[3900,740,"frt-1-0"],[3350,750,"frt-5-0"],[3530,768,"frt-0-0"]],"cabin":[3760,568],"door":[3748,568],"pier":[3440,620],"props":[["lenha",3935,576],["caixa",3632,590],["saco",3646,602]],"in":[3728,848],"oeste":[3050,672],"seta":[3256,648]};
try {
  const F = ki.forest, [x, y, w, h] = __LG.rect;
  F.world.cols = Math.max(F.world.cols, __LG.cols);
  F.rooms.push({ id: "lago", name: "Morada do Descanso", rect: { x, y, w, h }, ambient: .72, banner: null, walls: __LG.walls.map(([x, y, w, h]) => ({ x, y, w, h })), enemies: [], decor: [] });
  F.corridors.push({ x: 43, y: 2, w: 3, h: 4 }, { x: x + 15, y: y + h, w: 3, h: 4 }, { x: x - 7, y: y + 16, w: 8, h: 3 });   // a última é a trilha da fazenda (fazenda.js)
  __FL_ROOMS.lago = { a: [["duck", 4], ["fish", 6], ["frog", 3], ["rabbit", 3], ["sparrow", 4], ["deer", 1], ["doe", 1]], f: [2, 4, 3, 1, 0], d: 1 };
} catch (e) { console.warn("[lago]", e) }
const __LG_CLS = ["warrior", "archer", "mage", "necromancer", "druid", "shaman", "rogue", "berserker", "hunter"];
const __lgOn = S => S.levelId === "forest" && !S.level?.endless && !S.isRift;
{ const P0 = Sd.prototype.preload; Sd.prototype.preload = function () { const r = P0.apply(this, arguments);
  try { const D = this.scene.settings.data || {}, lv = D.levelId ?? D.restore?.campaign?.levelId;
    if (lv === "forest" && !D.endless) { const L = this.load, FO = "assets/pixel-art/forest-open/";
      for (let i = 6; i < 9; i++) for (let j = 0; j < 3; j++) { const k = `frb-${i}-${j}`, u = FO + k + ".png", Z = window.__LAZY || (window.__LAZY = []); Z.some(q => q[0] === k) || Z.push([k, u]); /* na lista, o pedaço que falhar é pedido de novo (mapas-atrasados.js) */ this.textures.exists(k) || L.image(k, u) }
      for (const k of ["seta", "cabana", "lenha", "caixa", "saco", "sombra-0", "sombra-1", "sombra-2", "sombra-5"]) this.textures.exists("lago-" + k) || L.image("lago-" + k, `${FO}lago-${k}.png`);
      this.textures.exists("rp-pier") || L.image("rp-pier", "assets/pixel-art/river-prologue/rp-pier.png");
      this.textures.exists("lago-toco") || L.image("lago-toco", "assets/pixel-art/forest/fp-stump5.png");
      this.textures.exists("vh-smoke") || L.spritesheet("vh-smoke", "assets/pixel-art/hub/village/smoke.png", { frameWidth: 64, frameHeight: 80 }) } } catch (e) {}
  return r } }
/* o lago não é ponto de retorno: quem salva ali continua no Coração da Floresta */
{ const R0 = __safeRoomId; __safeRoomId = function (c) { const r = R0.apply(this, arguments); return r === "lago" || /^cab_/.test(r || "") ? "coracao" : r } }
/* cenas que esperam um momento calmo (o olho do Observador, pensamentos do herói) não acontecem no lago: ficam para o Coração */
{ const Q0 = __calmNow; __calmNow = function (S) { return /^(lago$|cab_)/.test(S?.roomManager?.activeRoom?.id || "") ? !1 : Q0.apply(this, arguments) } }
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
  try { __lgOn(this) && __lgInit(this) } catch (e) { console.warn("[lago]", e) } return r } }
function __lgInit(S) {
  if (S.__lg || !S.textures.exists("lago-cabana")) return;
  const L3 = (p, e) => __L3(p, e, e), T = 32, G = S.__lg = { act: null, trees: [], tp: 0 }, snd = (f, v) => { try { __nvAmbC(S, f + ".mp3", v) } catch (e) {} };
  const solid = (x, y, w, h) => { const z = S.add.zone(x, y, w, h); S.physics.add.existing(z, !0); S.dungeon.solids.add(z); return z };
  const spot = (x, y, label, fn) => { const z = S.add.zone(x, y, 4, 4); Object.defineProperty(z, "interactLabel", { get: () => G.act || S.uiOpen ? null : label() }); z.interact = () => fn(z); S.dungeon.objects.push(z); return z };
  /* cabana, fumaça e objetos (a sombra deles, na forma do desenho, já vem pintada no chão) */
  const [cx, cy] = __LG.cabin; S.add.image(cx, cy, "lago-cabana").setOrigin(.5, 1).setDepth(cy - 6);
  if (S.textures.exists("vh-smoke")) { S.anims.exists("lago-fumaca") || S.anims.create({ key: "lago-fumaca", frames: S.anims.generateFrameNumbers("vh-smoke", {}), frameRate: 7, repeat: -1 });
    S.add.sprite(cx - 98, cy - 252, "vh-smoke", 0).setOrigin(.5, 1).setAlpha(.55).setDepth(cy - 5).play("lago-fumaca") }
  for (const [k, x, y] of __LG.props) { S.add.image(x, y, "lago-" + k).setOrigin(.5, 1).setDepth(y - 4); solid(x, y - 9, k === "lenha" ? 56 : 40, 14) }
  const [px, py] = __LG.pier; S.add.image(px, py + 6, "rp-pier").setOrigin(.5, 1).setDepth(.8);
  for (const f of S.__fl?.flowers || []) if (Math.abs(f.x - px) < 40 && f.y > py - 134 && f.y < py + 10) f.setScale(0);      // nada de flor nas tábuas
  if (S.textures.exists("light")) { const lp = S.add.image(px + 11, py - 110, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffc878).setScale(.18).setAlpha(.14).setDepth(9000); S.tweens.add({ targets: lp, alpha: { from: .1, to: .18 }, duration: 1300, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" }) }
  const say = (x, y, t, h = 900) => { const o = S.add.text(x, y, t, { ...Le, fontSize: "10px", color: "#f2e6c8", stroke: "#120c08", strokeThickness: 3 }).setOrigin(.5).setDepth(9200); S.tweens.add({ targets: o, y: y - 12, alpha: { from: 1, to: 0 }, delay: h, duration: 700, onComplete: () => o.destroy() }) };
  spot(__LG.door[0], __LG.door[1] + 10, () => L3("Entrar na cabana", "Enter the cabin"), () => { S.game.audioEngine?.sfx?.("sfx-door-open"); hop(__CABD.in[0], __CABD.in[1], 0, -1) });
  /* ── o herói em ação: a folha entra no lugar da animação dele e sai quando termina ou ele anda ── */
  const sheet = (suf, then) => { const V = S.playerVisual, m = V?.mk2; let P = V?.animPrefix || ""; const cls = P.replace(/^mk4b-/, "").replace(/-.*$/, "");
    if (!m || !__LG_CLS.includes(cls)) return null;
    /* p216.445: de qual folha vem a ação: armadura única, cabeça descoberta (lendária) ou traje da classe; as cores e as variantes raras são pintadas por cima dela */
    const t0 = `mk4b-${cls}-t0`; if (P === `mk4b-${cls}`) P = t0;
    const nh = /-nh$/.test(P) && __PQV.includes(cls + "-nh"), uni = nh ? null : __PQU.find(u => P === "mk4b-" + u || P.startsWith(`mk4b-${u}-`)), id = nh ? cls + "-nh" : uni || cls, src = nh ? `mk4b-${cls}-nh` : uni ? "mk4b-" + uni : t0, base = src + suf, key = P + suf;
    const go = () => { if (P !== src && !S.textures.exists(key) && S.textures.exists(base)) try { nh ? __haDerive(S, t0, P.slice(0, -3), src, P, [suf], 1) : __haDerive(S, src, P, src, P, [suf], 1) } catch (e) { console.warn("[lago] cor da ação", e) } S.sys.isActive() && then(V, m, S.textures.exists(key) ? key : base) };
    if (S.textures.exists(base)) return go(), 1;
    /* o filtro de folhas sob demanda (limpeza-assets.js) seguraria o pedido: __hBypass deixa passar */
    const L = S.load, op = L.path; let byp = 0; try { __hBypass++; byp = 1 } catch (e) {}
    try { L.setPath(""); L.spritesheet(base, `assets/pixel-art/characters/${id}${suf}.png`, { frameWidth: 208, frameHeight: 208 }) } finally { L.setPath(op); if (byp) try { __hBypass-- } catch (e) {} }
    L.once("filecomplete-spritesheet-" + base, go); L.isLoading() || L.start(); return 1 };
  const FOOT = 12;
  /* ACT: {suf, sg, x, y, frames:[[quadro, ms]…], loops, on(quadro, volta), done()} */
  const start = A => { const P = S.player; if (G.act || P.dead) return; G.act = A; P.setVelocity(0, 0);
    if (!sheet(A.suf, (V, m, key) => { if (G.act !== A) return; A.V = V; A.m = m; A.key = key; A.saved = m.anims.currentAnim?.key; A.i = 0; A.n = 0; A.t = 0; A.fresh = 1;
      A.hp = P.hp; S.tweens.add({ targets: P, x: A.x, y: A.y, duration: 130, onUpdate: () => P.body?.reset(P.x, P.y), onComplete: () => { P.body?.reset(A.x, A.y); A.go = 1 } }) })) G.act = null;
    S.time.delayedCall(4e3, () => { G.act === A && !A.m && (G.act = null) }) };
  const stop = () => { const A = G.act; G.act = null; if (!A?.m?.active) return; try { A.m.setTexture(A.V.animPrefix, 0); A.saved && A.m.play(A.saved) } catch (e) {} };
  const moving = () => { const i = S.inputMgr, v = S.player.body?.velocity; return !!v && Math.hypot(v.x, v.y) > 12 };
  const tick = (t, ms) => { const A = G.act, P = S.player;
    if (A?.m) {
      if (!A.m.active || P.dead || P.hp < A.hp || A.go && moving()) { stop() } else {
        P.facing = { x: A.sg, y: 0 };
        if (A.go) { if (A.fresh) { A.fresh = 0; A.on?.(A.frames[0][0], A.n) } A.t += ms; while (G.act === A && A.t >= A.frames[A.i][1]) { A.t -= A.frames[A.i][1]; A.i++; if (A.i >= A.frames.length) { A.i = 0; A.n++; if (A.n >= A.loops) { stop(); A.done?.(); break } } A.on?.(A.frames[A.i][0], A.n) } }
        if (G.act === A) { A.m.anims.stop(); A.m.setTexture(A.key, A.frames[A.i][0]); const C = A.V.container; C.setScale(A.sg * Math.abs(C.scaleX), C.scaleY) } } }
    /* passagem: as duas pontas da trilha */
    if (!G.tp && !P.dead && !S.uiOpen && !S.transitioning) {
      const c = P.x / T, r = P.y / T;
      if (c > 42 && c < 47 && r < 3.3) hop(__LG.in[0], __LG.in[1] - 40, 0, -1); else if (r > __LG.rect[1] + __LG.rect[3] + 2.3 && c > __LG.rect[0] && c < __LG.rect[0] + __LG.rect[2] && r < 34) hop(1420, 178, 0, 1) } };
  const hop = (x, y, fx, fy) => { const cam = S.cameras.main, P = S.player; G.tp = 1; stop(); S.uiOpen = !0; P.setVelocity(0, 0); cam.fadeOut(320, 0, 0, 0);
    S.time.delayedCall(340, () => { P.body.reset(x, y); P.facing = { x: fx, y: fy }; for (const m of S.minions || []) m?.active && (m.body ? m.body.reset(x + 18, y + 10) : m.setPosition?.(x + 18, y + 10)); cam.centerOn(x, y); G.onHop?.(x, y); S.uiOpen = !1; cam.fadeIn(420, 0, 0, 0);
      if (y > 600 && y < 1e3 && x < 4400) for (const f of ["-chop", "-agua"]) try { sheet(f, () => {}) } catch (e) {}
      if (y > 600 && y < 1e3 && x < 4400 && !G.seen) { G.seen = 1; try { __rtTitle(S, L3("Morada do Descanso", "Haven of Rest"), L3("Floresta de Eldervale", "Eldervale Forest")) } catch (e) {} }
      S.time.delayedCall(450, () => { G.tp = 0 }) }) };
  S.events.on("postupdate", tick); S.events.once("shutdown", () => { S.events.off("postupdate", tick); S.__lg = null });
  G.hop = hop; G.spot = spot; G.solid = solid; G.say = say; G.stop = stop;
  /* ── árvores de corte ── */
  const leaf = (x, y, n, sp) => { for (let k = 0; k < n; k++) { const f = S.add.image(x + (Math.random() - .5) * sp, y + (Math.random() - .5) * sp * .7, "fl-px").setDisplaySize(3, 2).setTint([0x7fb08a, 0x5f8f74, 0xa8c98a][k % 3]).setDepth(9050).setRotation(Math.random() * 3);
      S.tweens.add({ targets: f, x: f.x + (Math.random() - .5) * 40, y: f.y + 30 + Math.random() * 40, rotation: f.rotation + 3, alpha: { from: .95, to: 0 }, duration: 700 + Math.random() * 700, onComplete: () => f.destroy() }) } };
  const chips = (x, y, sg) => { for (let k = 0; k < 7; k++) { const f = S.add.image(x, y, "fl-px").setDisplaySize(2 + Math.random() * 2, 2).setTint([0xe2c08a, 0xb98a56, 0x7a5236][k % 3]).setDepth(y + 20), dx = -sg * (8 + Math.random() * 22); const c = { u: 0 }, h = 8 + Math.random() * 14;
      S.tweens.add({ targets: c, u: 1, duration: 340 + Math.random() * 160, onUpdate: () => f.setPosition(x + dx * c.u, y - Math.sin(c.u * Math.PI) * h + 6 * c.u), onComplete: () => S.tweens.add({ targets: f, alpha: 0, delay: 500, duration: 400, onComplete: () => f.destroy() }) }) } };
  const cutN = __mtGet(S).c; let ti = -1;
  for (const [x, y, tex] of __LG.cut) {
    ti++; if (!S.textures.exists(tex)) continue;
    const o = { i: ti, x, y, up: !0, hits: 0, im: S.add.image(x, y, tex).setOrigin(.5, .985).setDepth(y), sh: S.add.image(x - S.textures.getFrame(tex).width / 2, y + 1 - S.textures.getFrame(tex).height, "lago-sombra-" + tex.split("-")[1]).setOrigin(0).setAlpha(.38).setDepth(.9), st: S.add.image(x, y + 1, "lago-toco").setOrigin(.5, .85).setScale(.6).setDepth(y - 1).setVisible(!1) };
    solid(x, y - 5, 12, 8); G.trees.push(o);
    if (cutN.includes(o.i)) { o.up = !1; o.im.setVisible(!1); o.sh.setAlpha(0); o.st.setVisible(!0) }      // cortada numa visita anterior
    o.zone = spot(x, y - FOOT, () => o.up ? L3("Cortar árvore", "Chop tree") : null, () => {
      const P = S.player, wall = sx => S.dungeon.isWallAtWorld(sx, y - 6) || S.dungeon.isWallAtWorld(sx, y + 4); let sd = P.x <= x ? -1 : 1; if (wall(x + sd * 33)) sd = -sd;
      const sg = -sd;
      start({ suf: "-chop", sg, x: x + sd * 33, y: y - FOOT + 3, loops: 4 - o.hits, frames: [[0, 90], [1, 90], [2, 90], [3, 130], [4, 80], [5, 130], [6, 100], [7, 90]],
        on: f => { if (f !== 4) return; o.hits++; snd("lago-corte", .55); chips(x, y - 7, sg); leaf(x, y - o.im.height * .62, 7, 34); S.cameraSys?.shake?.(.0012, 70);
          S.tweens.killTweensOf(o.im); o.im.setRotation(0); S.tweens.add({ targets: o.im, rotation: { from: sg * .055, to: 0 }, duration: 380, ease: "Elastic.easeOut" });
          if (o.hits >= 4) fall(o, sg) } }) }) }
  const fall = (o, sg) => { o.up = !1; { const c = __mtGet(S).c; c.includes(o.i) || __mtSet(S, { c: [...c, o.i] }) } S.tweens.killTweensOf(o.im); snd("lago-queda", .6); o.st.setVisible(!0).setAlpha(1);
    S.tweens.add({ targets: o.sh, alpha: 0, duration: 600 });
    S.tweens.add({ targets: o.im, rotation: sg * 1.5, duration: 950, ease: "Quad.easeIn", onComplete: () => { S.cameraSys?.shake?.(.003, 140); leaf(o.x + sg * o.im.height * .6, o.y - 8, 22, 54); __mtGain(S, "w", __MT_WOOD, o.x + sg * o.im.height * .4, o.y - 6);
      if (!__mtGet(S).h) { __mtSet(S, { h: 1 }); S.time.delayedCall(2600, () => S.sys.isActive() && say(S.player.x, S.player.y - 52, L3("A árvore volta a crescer depois que você dormir", "The tree grows back after you sleep"), 3200)) }
      S.tweens.add({ targets: o.im, rotation: { from: sg * 1.44, to: sg * 1.5 }, duration: 160 }); S.tweens.add({ targets: o.im, alpha: 0, delay: 900, duration: 700, onComplete: () => o.im.setVisible(!1) }) } }) };
  G.regrow = () => { for (const o of G.trees) { S.tweens.killTweensOf([o.im, o.sh]); o.up = !0; o.hits = 0; o.st.setVisible(!1); o.im.setVisible(!0).setAlpha(1).setRotation(0).setScale(1); o.sh.setAlpha(.38) } };   // chamado ao dormir
  /* ── balde no meio do píer (a ponta é da pesca: lago-pesca.js) ── */
  spot(px + 2, py - 48, () => L3("Encher o balde", "Fill the bucket"), () => start({ suf: "-agua", sg: 1, x: px + 6, y: py - 48, loops: 1, frames: [[0, 260], [1, 150], [2, 160], [3, 240], [4, 220], [5, 320], [6, 190], [7, 900]],
    on: f => { if (f === 2) snd("lago-balde", .6); if (f === 6) __mtGain(S, "a", 1, S.player.x + 14, S.player.y - 4); if (f === 4) { const x = S.player.x + 16, y = S.player.y + 12; try { __flRing(S, x, y + 28, 12); __flDrops(S, x, y, 6) } catch (e) {} } } }));
}
window.__lgDbg = () => { const S = window.__DED_GAME?.scene?.getScene?.("Game"); return S?.__lg };
