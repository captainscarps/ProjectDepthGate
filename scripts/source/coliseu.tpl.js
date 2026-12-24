/* ══ Coliseu de treino e falas da Morada do Descanso (p216.386) ════════════════════════════════════════════════════════
   • QUADRO DE BATALHA na sala de armas da cabana: escolhe qualquer chefe já derrotado (diário do bestiário ou portal concluído).
   • COLISEU (fase "coliseu"): arena fechada, os outros heróis e a Guardiã assistem sentados. Nada do que acontece lá conta: sem
     XP, ouro, itens, missões ou bestiário; vida, recurso, poções e nível voltam como estavam. Cair não é morrer: a Guardiã levanta o
     herói. O jogo salvo continua na cabana. Dá para repetir a luta, trocar de chefe e voltar quando quiser (portal ao sul).
   • Recordes (vitórias e melhor tempo) por herói e espaço: <chave da história>:arena = { CHEFE: { w, t } }.
   • A Guardiã aparece na primeira visita à Morada do Descanso e fala (só a voz) na primeira entrada na cabana.
   Cenário e dados: scripts/build_coliseu.py (gera este arquivo a partir de coliseu.tpl.js). Falas: coliseu-falas.json. */
const __CL = /*DADOS*/null;
const __CLF = /*FALAS*/null;
const __CL_INF = /^(BEHOLDER|CERBERUS|SATYR_SISTERS|IRON_GOLEM|REAPER|MAGMA_TITAN|DG_.*)$/;   // chefes que só existem no Modo Infinito
const __clT = k => __L3(__CLF[k][0], __CLF[k][1], __CLF[k][1]), __clG = (k, expr = "talk") => ({ who: "guardia", expr, name: __GN, text: __clT(k) });
const __CLP = { ABYSS_GUARDIAN: "catacombs", ANUBIS: "temple", ANCIENT_COLOSSUS: "ruins", FROST_WARDEN: "glacial", DRAGON_ANCIENT: "fortress", ANHANGA: "bosque", WILD_ENT: "rio", FOX_WITCH: "morta", PALE_DRAGON: "vulcao" };
try {
  ki.coliseu = { id: "coliseu", name: "Coliseu da Guardiã", theme: { ...Ls.ruins, name: "Coliseu da Guardiã" }, world: { cols: __CL.size[0], rows: __CL.size[1] }, pendingFinale: "", next: null, corridors: [], doors: [], playerSpawn: { col: 30, row: 27 },
    rooms: [{ id: "arena", name: "Coliseu da Guardiã", rect: { x: 1, y: 1, w: __CL.size[0] - 2, h: __CL.size[1] - 2 }, ambient: .06, zoom: .72, banner: null, walls: __CL.walls.map(([x, y, w, h]) => ({ x, y, w, h })), enemies: [], decor: [] }] };
  Object.assign(__TR.en, { "Coliseu da Guardiã": "Guardian's Coliseum", "Morada do Descanso": "Haven of Rest" });
} catch (e) { console.warn("[coliseu]", e) }

/* ───── chefes ───── */
function __clDefs(S) {
  try { __wqDefs() } catch (e) {} try { __nvSerDefs() } catch (e) {} try { __dgDefs() } catch (e) {} try { window.__boiDefs?.() } catch (e) {}
  const A = { idle: {}, walk: {}, attack: {}, strike: {}, windup: {}, hurt: {}, death: {}, phase: {} };
  if (!Yt.GASPAR_CORVO) Yt.GASPAR_CORVO = { ...Yt.ABYSS_GUARDIAN, name: "Gaspar, o Corvo", subtitle: "O Contrato Inacabado", texture: "gaspar", scale: .44, bodySize: 20, maxHp: 115, contactDamage: 2, speed: 62, xp: 750, gold: { min: 90, max: 170 }, attackCooldownMs: 1400, attacks: { SLAM: { damage: 3, range: 66, width: 78, telegraphMs: 560, recoverMs: 480 }, SHOCKWAVE: { damage: 3, radius: 112, telegraphMs: 760, recoverMs: 620 } }, phase2: { hpRatio: .5, speedMult: 1.3, cooldownMult: .65, damageMult: 1.25, radiusMult: 1.25, tint: 0x9fdcff }, anims: A };
  if (!Yt.BISPO_CAIDO) Yt.BISPO_CAIDO = { ...Yt.ABYSS_GUARDIAN, name: "Bispo do Olho", subtitle: "Servo do Observador", texture: "bispo", scale: 1, bodySize: 26, maxHp: 95, contactDamage: 2, speed: 58, xp: 700, gold: { min: 90, max: 160 }, summons: !0, attackCooldownMs: 1500, attacks: { SLAM: { damage: 3, range: 62, width: 74, telegraphMs: 600, recoverMs: 520 }, SHOCKWAVE: { damage: 3, radius: 118, telegraphMs: 800, recoverMs: 650 } }, phase2: { hpRatio: .5, speedMult: 1.3, cooldownMult: .62, damageMult: 1.3, radiusMult: 1.3, tint: 0xffd27a }, anims: A };
  if (!Yt.ESPIRITO_LAMINA && Yt.REAPER) Yt.ESPIRITO_LAMINA = { ...Yt.REAPER, name: "Espírito da Lâmina", subtitle: "A Fome", maxHp: 85, xp: 600 };
}
const __clKills = () => { try { return __bkKills() } catch (e) { return {} } };
function __clBeat(S, k, K = __clKills()) { if (window.__clAll) return !0; const n = q => (K[q]?.total ?? +K[q]) || 0; if (n(k) || k === "SATYR_SISTERS" && (n("SATYR_SISTER_1") || n("SATYR_SISTER_2"))) return !0; const p = __CLP[k]; return !!p && __isPortalDone(S, p) }
const __clRKey = S => __stKey(S) + ":arena", __clRec = S => { try { return JSON.parse(localStorage.getItem(__clRKey(S)) || "{}") || {} } catch (e) { return {} } };
const __clName = k => { const n = Yt[k]?.name || k; try { return __T(St("boss." + k, n)) } catch (e) { return n } }, __clTime = t => `${Math.floor(t / 60)}:${String(Math.floor(t % 60)).padStart(2, "0")}`;

/* ───── o quadro de batalha ───── */
function __clBoard(S, pick, back) {
  const ui = S.scene.get("UI"); if (!ui || S.__cbOpen) return; __clDefs(S); S.__cbOpen = 1; S.uiOpen = !0; S.physics?.pause?.(); S.player?.setVelocity?.(0, 0); S.game.audioEngine?.sfx?.("sfx-ui-open");
  const K = __clKills(), L = __CL.ret.map((k, i) => ({ k, i, ok: !!Yt[k] && __clBeat(S, k, K) })), n = L.filter(q => q.ok).length; L.sort((a, b) => b.ok - a.ok || a.i - b.i);
  const L3 = __cbL, SER = "Georgia, 'Times New Roman', serif", C = 7, CW = 55, CH = 46, W = 590, H = 320, x0 = Math.round(_ / 2 - W / 2), y0 = Math.round(st / 2 - H / 2), gx = x0 + 16, gy = y0 + 44, dx = gx + CW * C + 8, dw = x0 + W - 16 - dx, dh = CH * 5 - 4, N = L.length, rec = __clRec(S);
  const R = ui.add.container(0, 0).setDepth(9970), dim = ui.add.rectangle(_ / 2, st / 2, _ * 1.5, st * 1.5, 0x050403, .74).setInteractive(), bg = ui.add.graphics(), hl = ui.add.graphics(); R.add([dim, bg, hl]);
  bg.fillStyle(0x2a1210, .99).fillRoundedRect(x0, y0, W, H, 9).lineStyle(2, 0xc9a24a, .95).strokeRoundedRect(x0, y0, W, H, 9).lineStyle(1, 0x6a3426, .9).strokeRoundedRect(x0 + 4, y0 + 4, W - 8, H - 8, 7).fillStyle(0xe6d3a4, 1).fillRoundedRect(dx, gy, dw, dh, 5).lineStyle(1, 0x8a6a3a, 1).strokeRoundedRect(dx, gy, dw, dh, 5).fillStyle(0x3a1a18, 1).fillRoundedRect(dx + 10, gy + 10, dw - 20, 100, 5).lineStyle(1, 0xa86a4a, .8).strokeRoundedRect(dx + 10, gy + 10, dw - 20, 100, 5);
  const tx = (x, y, s, o) => { const t = ui.add.text(x, y, s, { fontFamily: SER, fontSize: "9.5px", color: "#f3e8c8", stroke: "#0a0604", strokeThickness: 2, ...o }); R.add(t); return t };
  tx(_ / 2, y0 + 9, L3("ENFRENTE OS CHEFES", "FACE THE BOSSES"), { fontStyle: "bold", fontSize: "14px", color: "#ffe9a8", strokeThickness: 3 }).setOrigin(.5, 0); tx(_ / 2, y0 + 28, n ? L3(`Enfrente de novo quem você já derrotou, quantas vezes quiser. Chefes liberados: ${n} de ${N}.`, `Face again anyone you have already defeated, as many times as you like. Bosses unlocked: ${n} of ${N}.`) : L3("Derrote um chefe nas masmorras para poder treinar com ele aqui.", "Defeat a dungeon boss to train against it here."), { fontSize: "8.5px", color: "#e8c8a8" }).setOrigin(.5, 0);
  tx(_ / 2, y0 + H - 33, L3("Treino: sem recompensas. Sua vida e suas poções voltam como estavam.", "Training: no rewards. Your health and potions return as they were."), { fontSize: "8.5px", color: "#ffe0a0" }).setOrigin(.5, 0); tx(_ / 2, y0 + H - 19, L3("Setas: escolher     Enter / A: lutar     Esc / B: voltar", "Arrows: choose     Enter / A: fight     Esc / B: back"), { fontSize: "8px", color: "#a8987a" }).setOrigin(.5, 0);
  let sel = Math.max(0, L.findIndex(q => q.k === S.__clLast && q.ok)), shut = !1; const lock = performance.now() + 350;
  L.forEach((q, i) => { const x = gx + i % C * CW, y = gy + (i / C | 0) * CH; bg.fillStyle(q.ok ? 0x4a2420 : 0x180c0a, 1).fillRoundedRect(x, y, CW - 4, CH - 4, 4).lineStyle(1, q.ok ? 0xc08a4a : 0x4a2c20, .9).strokeRoundedRect(x, y, CW - 4, CH - 4, 4);
    if (q.ok) R.add(ui.add.image(x + (CW - 4) / 2, y + CH - 6, "col-ret", q.i).setOrigin(.5, 92 / 96).setScale(.42)); else tx(x + (CW - 4) / 2, y + (CH - 4) / 2, "?", { fontSize: "16px", fontStyle: "bold", color: "#6a4a38", strokeThickness: 0 }).setOrigin(.5);
    const z = ui.add.zone(x + (CW - 4) / 2, y + (CH - 4) / 2, CW - 4, CH - 4).setInteractive({ useHandCursor: !0 }); R.add(z); z.on("pointerdown", () => { if (performance.now() < lock) return; sel = i; draw(); S.game.audioEngine?.sfx?.("sfx-ui-move") }) });
  const big = ui.add.image(dx + dw / 2, gy + 106, "col-ret", 0).setOrigin(.5, 92 / 96); R.add(big); const qm = tx(dx + dw / 2, gy + 60, "?", { fontSize: "44px", fontStyle: "bold", color: "#7a4a38", strokeThickness: 0 }).setOrigin(.5), D = (y, z, c, o) => tx(dx + 12, gy + y, "", { fontSize: z, color: c, strokeThickness: 0, wordWrap: { width: dw - 24 }, ...o }), T1 = D(117, "12.5px", "#3a1a10", { fontStyle: "bold" }), T2 = D(150, "9px", "#7a4a1a", { fontStyle: "italic" }), T3 = D(dh - 66, "9px", "#2e1c0e", { lineSpacing: 2 }), go = __hdBtn(ui, R, bg, dx + 10, gy + dh - 34, dw - 20, 25, L3("LUTAR", "FIGHT"), () => performance.now() < lock || ok());
  function draw() { sel = (sel + N) % N; window.__cbSel = ["arena", sel, N, L[sel].k]; const q = L[sel], x = gx + sel % C * CW, y = gy + (sel / C | 0) * CH, r = rec[q.k]; hl.clear().lineStyle(2, 0xffe9a8, 1).strokeRoundedRect(x - 1, y - 1, CW - 2, CH - 2, 5); R.bringToTop(hl); big.setFrame(q.i).setVisible(q.ok); qm.setVisible(!q.ok); go.show(q.ok);
    T1.setText(q.ok ? __clName(q.k) : "???"); T2.setText(q.ok ? __T(Yt[q.k].subtitle || "") : __CL_INF.test(q.k) ? L3("Este chefe só aparece no Modo Infinito. Derrote-o lá para enfrentá-lo aqui.", "This boss only appears in Endless Mode. Defeat it there to face it here.") : L3("Você ainda não derrotou este chefe.", "You have not defeated this boss yet.")).setY(T1.y + T1.height + 2); T3.setText(!q.ok ? "" : r?.w ? L3(`Vitórias no coliseu: ${r.w}\nMelhor tempo: ${__clTime(r.t)}`, `Coliseum wins: ${r.w}\nBest time: ${__clTime(r.t)}`) : L3("Ainda sem vitória no coliseu.", "No coliseum win yet.")) }
  function close(then) { if (shut) return; shut = !0; window.removeEventListener("keydown", key, !0); window.__padUI = Math.max(0, (window.__padUI || 0) - 1); R.destroy(); S.__cbOpen = 0; S.uiOpen = !1; S.physics?.world && S.physics.resume(); S.__uiClosedAt = performance.now(); S.__uiClosedF = S.game.loop.frame; then?.() }
  function ok() { const q = L[sel]; if (!q.ok) { S.game.audioEngine?.sfx?.("sfx-ui-move"); return } close(() => pick(q.k)) }
  function key(ev) { if (shut) return; const k = ev.key; if (/^F\d+$/.test(k)) return; ev.stopImmediatePropagation?.(); ev.preventDefault?.(); if (performance.now() < lock || ev.isTrusted === !1 && /^[qQeE]$/.test(k)) return;
    const m = { ArrowLeft: -1, a: -1, A: -1, ArrowRight: 1, d: 1, D: 1, ArrowUp: -C, w: -C, W: -C, ArrowDown: C, s: C, S: C }[k]; if (m) { sel += m; draw(); S.game.audioEngine?.sfx?.("sfx-ui-move") } else if (/^(Enter| |e|E)$/.test(k)) ev.repeat || ok(); else if (/^(Escape|Backspace|q|Q)$/.test(k)) close(back) }
  dim.on("pointerdown", () => performance.now() > lock && close(back)); window.addEventListener("keydown", key, !0); window.__padUI = (window.__padUI || 0) + 1; ui.events.once("shutdown", () => close()); draw();
}

/* ───── idas e vindas ───── */
function __clGo(S, key, mode) {
  const P = S.player; if (S.transitioning || P.dead) return; __clBusy(S);
  S.game.registry.set("coliseu", { key, mode, hp: P.hp, res: S.resource?.current, pot: S.potions.count, herb: (() => { try { return JSON.stringify(__hbGet(S)) } catch (e) { return null } })(), level: S.stats.level, xp: S.stats.xp, gold: S.stats.gold });
  try { di(S) } catch (e) {} try { S.effects?.shockwaveRing?.(P.x, P.y, 90) } catch (e) {} __wqGo(S, "coliseu");
}
function __clBusy(S) { S.uiOpen = !0; S.player.setVelocity(0, 0); S.player.invuln = 9 }
function __clBack(S) {
  if (S.transitioning) return; const q = S.game.registry.get("coliseu") || {}; S.__cl?.hd?.end(); __clBusy(S); S.__clEnd?.(); S.player.dead = !1;
  if (q.hp != null) { S.player.hp = q.hp; S.potions.count = q.pot; if (S.resource && q.res != null) S.resource.current = q.res; S.stats.level = q.level; S.stats.xp = q.xp; S.stats.gold = q.gold; try { q.herb && __hbPut(S, JSON.parse(q.herb)) } catch (e) {} }
  __wqGo(S, "forest", { hubReturn: !0, retreat: !0, fromColiseu: 1 });
}
/* o treino nunca é gravado: o jogo salvo fica na cabana */
{ const R0 = Sd.prototype.requestSave; Sd.prototype.requestSave = function () { if (this.levelId === "coliseu") return; return R0.apply(this, arguments) } }
{ const d0 = di; di = function (c) { if (c?.levelId === "coliseu") return !1; return d0.apply(this, arguments) } }
{ const N0 = Dn; Dn = function () { const r = N0.apply(this, arguments); try { const c = r?.data?.campaign; if (c?.levelId === "coliseu") { c.levelId = "forest"; c.rooms = {}; c.roomId = null } } catch (e) {} return r } }
{ const B0 = __bossOfLevel; __bossOfLevel = function (d) { if (d?.levelId === "coliseu" && !d.endless) return []; return B0.apply(this, arguments) } }
{ const O0 = Sd.prototype.onBossDefeated; Sd.prototype.onBossDefeated = function () { if (this.levelId === "coliseu") return; return O0.apply(this, arguments) } }

{ const P0 = Sd.prototype.preload; Sd.prototype.preload = function () { const r = P0.apply(this, arguments);
  try { const D = this.scene.settings.data || {}, lv = D.levelId ?? D.restore?.campaign?.levelId, L = this.load, T = this.textures, P = "assets/pixel-art/coliseu/"; if (D.endless) return r;
    if (lv === "forest" || lv === "coliseu") T.exists("col-ret") || L.spritesheet("col-ret", P + "retratos.png", { frameWidth: 96, frameHeight: 96 });
    if (lv === "coliseu") { T.exists("col-arena") || L.image("col-arena", P + "arena.png"); T.exists("col-pl") || L.spritesheet("col-pl", P + "plateia.png", { frameWidth: 64, frameHeight: 64 }); T.exists("col-trono") || L.image("col-trono", P + "trono.png");
      for (const n of ["gaspar", "bispo"]) T.exists(n) || L.spritesheet(n, "assets/pixel-art/npc/" + n + ".png", { frameWidth: 128, frameHeight: 128 }) } } catch (e) {}
  return r } }
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
  try { if (this.levelId === "coliseu") __clArena(this); else if (this.levelId === "forest" && this.__cb && this.__lg) __clCabin(this) } catch (e) { console.warn("[coliseu]", e) } return r } }

/* ───── na cabana e no lago ───── */
function __clCabin(S) {
  const G = S.__lg, L3 = __cbL, [ax, ay] = __CABD.arena, P = S.player;
  G.spot(ax, ay + 12, () => L3("Quadro de batalha", "Battle board"), () => __clModes(S, k => { S.__clLast = k; __clGo(S, k) }, () => __clGo(S, null, "horda")));
  const gl = S.add.image(ax, ay - 36, "light").setBlendMode(j.BlendModes.ADD).setTint(0xff8a5a).setScale(.42).setAlpha(.12).setDepth(8989); S.tweens.add({ targets: gl, alpha: .28, duration: 1300, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" });
  if (S.scene.settings.data?.fromColiseu) { const x = ax, y = ay + 34; P.body.reset(x, y); S.cameras.main.centerOn(x, y); const q = S.game.registry.get("coliseu"); S.__clLast = q?.key; S.time.delayedCall(60, () => { P.body.reset(x, y); S.cameras.main.centerOn(x, y); G.onHop?.(x, y) }); /* a volta ao Coração da Floresta cura (às vezes um pouco depois de a fase abrir); o treino não */ const same = () => { if (q?.hp != null) { P.hp = Math.min(P.maxHp, q.hp); S.potions.count = q.pot; if (S.resource && q.res != null) { S.resource.current = q.res; S.resource.emit?.() } S.game.events.emit("hud:hp", P.hp, P.maxHp); S.game.events.emit("hud:potions", S.potions.count, S.potions.max) } }; for (let t = 60; t < 3200; t += 260) S.time.delayedCall(t, () => { if (t === 60 || S.potions.count === q?.pot && P.hp > q?.hp) same() }); S.time.delayedCall(3300, () => S.requestSave?.(400)) }
  /* a Guardiã: aparece na primeira visita; dentro da cabana, só a voz */
  let on = 0, acc = 0; const live = () => S.scene.isActive() && !P.dead, tick = (t, ms) => { if ((acc += ms) < 300) return; acc = 0; if (on || S.uiOpen || G.tp || G.act || S.transitioning || !live()) return; const R = S.roomManager?.activeRoom?.id || "";
    if (R === "lago" && !__stFlag(S, "mrdLago")) { on = 1; meet() } else if (/^cab_/.test(R) && !__stFlag(S, "mrdCab")) { on = 1; S.time.delayedCall(500, () => { if (!live()) { on = 0; return } __stFlag(S, "mrdCab", !0); __dlg(S, [__clG("cab1", "smile"), __clG("cab2"), __clG("cab3", "smile"), __clG("cab4", "calm")], () => { on = 0 }) }) } };
  const meet = () => { S.uiOpen = !0; P.setVelocity(0, 0); let x = P.x + 54, y = P.y - 6; for (const [a, b] of [[54, -6], [-54, -6], [0, 52], [0, -46]]) { const w = (u, v) => S.dungeon.isWallAtWorld(u, v); if (!w(P.x + a, P.y + b) && !w(P.x + a, P.y + b - 20) && !w(P.x + a / 2, P.y + b / 2)) { x = P.x + a; y = P.y + b; break } }
    const g = __guardianNpc(S, x, y, __GN), all = [g.spr, g.au, g.sh, g.nm]; all.forEach(o => o.setAlpha(0)); g.spr.setFlipX(P.x < x); const ray = S.add.image(x, y - 30, "light").setBlendMode(j.BlendModes.ADD).setTint(0xfff2c0).setScale(.1, 1.3).setAlpha(0).setDepth(8990);
    S.tweens.add({ targets: ray, alpha: .9, scaleX: .5, duration: 480, yoyo: !0, hold: 260, onComplete: () => ray.destroy() }); S.audio?.play?.("sfx-cast-charge"); S.time.delayedCall(420, () => { S.effects?.burstTinted?.(x, y - 24, 0xffe9a8, 22); S.effects?.shockwaveRing?.(x, y, 46); S.tweens.add({ targets: [g.spr, g.nm], alpha: 1, duration: 420 }); S.tweens.add({ targets: g.sh, alpha: .35, duration: 420 }); S.tweens.add({ targets: g.au, alpha: .3, duration: 420 }) });
    S.time.delayedCall(1150, () => { S.uiOpen = !1; if (!live()) return; __stFlag(S, "mrdLago", !0); const A = k => S.anims.exists("guardia-a-" + k) && g.spr.active && g.spr.play("guardia-a-" + k); A("talk");
      __dlg(S, [__clG("lago1", "smile"), __clG("lago2")], () => { A("idle"); S.time.delayedCall(700, () => { S.effects?.burstTinted?.(x, y - 24, 0xffe9a8, 22); S.tweens.killTweensOf(g.au); S.tweens.add({ targets: all, alpha: 0, duration: 700, onComplete: () => all.forEach(o => o.destroy()) }); on = 0 }) }) }) };
  S.events.on("update", tick); S.events.once("shutdown", () => S.events.off("update", tick));
}

/* ───── o coliseu ───── */
function __clArena(S) {
  const L3 = __cbL, ADD = j.BlendModes.ADD, P = S.player, G = S.game, [CX, CY, A, B] = __CL.c, cam = S.cameras.main, Q = G.registry.get("coliseu") || {}, ui = () => S.scene.get("UI"), live = () => S.scene.isActive() && S.levelId === "coliseu" && !S.transitioning;
  __clDefs(S); const Z = S.__cl = { state: "espera", key: Q.key, pl: {} };
  for (const o of S.children.list.slice()) if (/^Tile/.test(o.type) || o.type === "Image" && /^(wall|amb-|web$)/.test(o.texture?.key || "") || o.type === "Rectangle" && o.depth <= 2) o.setVisible(!1);
  S.add.image(0, 0, "col-arena").setOrigin(0).setDepth(-1); try { cam.setBounds(0, 0, __CL.size[0] * 32, __CL.size[1] * 32) } catch (e) {} cam.setBackgroundColor?.(0x16142e);
  if (S.lighting) { S.lighting.setAmbient = function () { this.targetAmbient = .06 }; S.lighting.ambient = S.lighting.targetAmbient = .06 }   // claro durante toda a luta (a fase 2 dos chefes escurece as masmorras)
  const snd = (n, v) => { try { __nvAmbC(S, "torcida-" + n + ".mp3", v) } catch (e) {} };
  /* céu: estrelas que piscam; braseiros */
  for (let k = 0; k < 26; k++) { const a = Math.random() * 6.28, x = CX + Math.cos(a) * 860, y = CY + Math.sin(a) * 640; if (x < 0 || y < 0 || x > 1920 || y > 1408) continue; const s = S.add.rectangle(x, y, 2, 2, 0xdfe6ff, .9).setDepth(-.5); S.tweens.add({ targets: s, alpha: .15, duration: 900 + Math.random() * 1600, yoyo: !0, repeat: -1 }) }
  for (const [x, y] of __CL.fire) { const f = S.add.image(x, y, "light").setBlendMode(ADD).setTint(0xff9a3a).setScale(.5).setAlpha(.42).setDepth(8990); S.tweens.add({ targets: f, alpha: .26, scale: .44, duration: 260 + Math.random() * 180, yoyo: !0, repeat: -1 });
    if (S.textures.exists("fl-px") || S.textures.exists("particle")) S.add.particles(x, y - 2, S.textures.exists("fl-px") ? "fl-px" : "particle", { lifespan: 620, speedY: { min: -34, max: -16 }, speedX: { min: -6, max: 6 }, scale: { start: 1.7, end: .3 }, tint: [0xffe08a, 0xff9a3a, 0xe0502a], alpha: { start: .9, end: 0 }, frequency: 90, emitZone: { type: "random", source: new j.Geom.Rectangle(-7, 0, 14, 2) } }).setDepth(8989) }
  /* plateia */
  const me = String(S.classDef?.id || "").toLowerCase(), g0 = __CL.seat.guardia; S.add.image(g0[0], g0[1] + 8, "col-trono").setOrigin(.5, 1).setDepth(g0[1] - 1);
  __CL.ord.forEach((n, r) => { if (n === me) return; const [x, y] = __CL.seat[n], gd = n === "guardia", k = "col-" + n; S.anims.exists(k) || S.anims.create({ key: k, frames: S.anims.generateFrameNumbers("col-pl", { start: r * 9, end: r * 9 + 8 }), frameRate: 9, repeat: 0 });
    const s = S.add.sprite(x, y - (gd ? 14 : 0), "col-pl", r * 9).setOrigin(.5, 63 / 64).setDepth(y); s.on("animationcomplete", () => s.setFrame(r * 9)); Z.pl[n] = s });
  const cheer = (all, vol = .5) => { const L = Object.keys(Z.pl).filter(n => Z.pl[n].visible); for (const n of L) if (all || Math.random() < .35) S.time.delayedCall(Math.random() * 500, () => Z.pl[n].active && Z.pl[n].play("col-" + n, !0)); all && snd(1, vol) };
  const HERO = { warrior: ["Aqui o escudo não é enfeite!", "That shield isn't just for show!"], berserker: ["Leia a respiração do inimigo.", "Read your enemy's breathing."], archer: ["Mantenha a distância e acerte!", "Keep your distance and strike!"], mage: ["Observe o chão antes do golpe!", "Watch the ground before the blow!"], rogue: ["Pelas costas, vai!", "Go for its back!"], necromancer: ["Conheço o cheiro da morte. Não é o seu.", "I know the scent of death. It isn't yours."], hunter: ["Não perca o rastro!", "Don't lose the trail!"], shaman: ["A mata está com você!", "The forest is with you!"], druid: ["Firme como raiz!", "Steady as a root!"], guardia: ["Eu confio em você.", "I trust you."] };
  const talk = (n, t, c, ms) => { const s = Z.pl[n]; if (!s?.active || !s.visible) return; const o = S.add.text(s.x, s.y - 54, t, { ...Le, fontSize: "9px", color: c || "#fff2d0", stroke: "#120c08", strokeThickness: 3, backgroundColor: "rgba(18,12,8,.66)", padding: { x: 5, y: 3 }, align: "center", wordWrap: { width: 260 } }).setOrigin(.5, 1).setDepth(9200); s.play("col-" + n, !0); S.tweens.add({ targets: o, y: o.y - 6, alpha: { from: 1, to: 0 }, delay: ms || 2300, duration: 500, onComplete: () => o.destroy() }) };
  let nt = 9e3; const idle = (t, ms) => { if ((nt -= ms) > 0) return; nt = 7e3 + Math.random() * 7e3; if ((Z.state === "luta" || Z.hd?.st === "luta") && Math.random() < .6) { const L = Object.keys(Z.pl).filter(n => Z.pl[n].visible), n = L[Math.random() * L.length | 0]; talk(n, L3(...HERO[n])) } else cheer(0) };
  /* nada do treino chega às missões, ao bestiário, às conquistas ou ao saque */
  const E0 = G.events.emit, ev = G.events; ev.emit = function (n, ...q) { if (n === "boss:defeated") { fell(q[0]); return !0 } if (n === "enemy:died" || n === "boss:fled" || n === "save:saving" || n === "room:cleared") return !1; return E0.call(this, n, ...q) };
  Z.off = () => { if (ev.emit !== E0) delete ev.emit }; Z.off0 = Z.off;
  if (S.lootSystem) for (const k of ["spawnItem", "spawnGold", "dropFromBoss", "dropFromEnemy", "drop"]) if (typeof S.lootSystem[k] === "function") S.lootSystem[k] = () => null;
  /* cair não é morrer */
  P.die = () => { if (Z.state === "caiu" || Z.hd?.st === "fim") return; P.hp = 1; P.invuln = 30; Z.hd ? Z.hd.die() : lose() };
  /* ── a luta ── */
  const load = (key, cb) => { const d = Yt[key], tx = [d.texture]; if (key === "SATYR_SISTERS") tx.push(Yt.SATYR_SISTER_1?.texture, Yt.SATYR_SISTER_2?.texture); if (key === "WITCH_CRONE") try { __wqTex(S) } catch (e) {} if (key === "GASPAR_CORVO") try { __feAnims(S) } catch (e) {} if (key === "BISPO_CAIDO") try { __qAnims(S) } catch (e) {}
    const miss = tx.filter(t => t && !S.textures.exists(t)); if (!miss.length) return cb(); let c = 0; const go = () => { if (c) return; c = 1; S.scene.isActive() && S.time.delayedCall(60, cb) };
    const n = __bossNeed(S, miss); if (!n) return go(); S.load.once("complete", go); S.time.delayedCall(12e3, go); S.load.isLoading() || S.load.start() };
  const lights = () => { const L = S.lighting; if (!L?.lights) return; L.lights = L.lights.filter(q => { if (!(q.follow instanceof hh)) return !0; q.glow?.destroy(); return !1 }) };   // a luz que segue o chefe estoura as cores num lugar já claro
  const clear = () => { for (const b of [S.boss, S.boss2, ...(Z.bs || [])]) if (b?.active) { b.dead = !0; try { b.telegraph?.cancel() } catch (e) {} try { b.__fxAura?.stop?.() } catch (e) {} b.body && (b.body.enable = !1); S.effects?.burstTinted?.(b.x, b.y - 10, 0xc8b0ff, 26); S.tweens.killTweensOf(b); S.tweens.add({ targets: [b, b.shadow].filter(Boolean), alpha: 0, duration: 500, onComplete: () => { b.shadow?.destroy?.(); b.debugGfx?.destroy?.(); b.destroy() } }) }
    lights(); S.boss = S.boss2 = null; Z.bs = []; for (const e of S.enemies?.getChildren?.().slice() || []) { e.shadow?.destroy?.(); e.hpBar?.destroy?.(); e.hpTxt?.destroy?.(); e.destroy() } try { ui()?.bossBar?.hide() } catch (e) {} };
  const heal = () => { P.dead = !1; P.hp = P.maxHp; E0.call(ev, "hud:hp", P.hp, P.maxHp); if (S.resource) { S.resource.current = S.resource.max; S.resource.emit?.() } };
  const pan = (x, y, d, cb) => { try { cam.stopFollow(); cam.pan(x, y, d, "Sine.easeInOut") } catch (e) {} S.time.delayedCall(d + 40, () => cb?.()) }, follow = () => { try { cam.startFollow(P, !0, .1, .1) } catch (e) {} };
  const confetti = () => { for (let k = 0; k < 60; k++) { const x = P.x + (Math.random() - .5) * 560, q = S.add.rectangle(x, P.y - 230 - Math.random() * 90, 3, 5, [0xffd24a, 0x5ad08a, 0xff7a5a, 0x7ab8ff, 0xf4e8d0][k % 5]).setDepth(9100); S.tweens.add({ targets: q, y: q.y + 400, x: x + (Math.random() - .5) * 80, angle: 720 * (Math.random() - .5), duration: 2200 + Math.random() * 1400, delay: Math.random() * 700, onComplete: () => q.destroy() }) } };
  const ray = () => { const r = S.add.image(P.x, P.y - 30, "light").setBlendMode(ADD).setTint(0xfff2c0).setScale(.3, 1.6).setAlpha(.9).setDepth(8990); S.tweens.add({ targets: r, alpha: 0, duration: 1500, onComplete: () => r.destroy() }) };
  const horde = () => { if (Z.hd) return; Z.kit = Z.kit || { load, clear, bossAt, CX, CY, A, B, E0, ev, talk, cheer, snd, heal, live, follow, confetti, ray, rest, boss: k => start(k), horde }; follow(); __hdRun(S, Z, Z.kit) };
  const start = (key, first) => { Z.hd?.end(); Z.state = "abre"; Z.key = key; clear(); heal(); P.body.reset(CX, CY + 150); P.facing = { x: 0, y: -1 }; __clBusy(S); Z.pl.guardia?.setVisible(key !== "GUARDIAN_FALLEN"); Q.key = key; G.registry.set("coliseu", { ...G.registry.get("coliseu"), key });
    let ready = 0, seen = 0; const go = () => { if (ready && seen && live()) spawn(key) }; load(key, () => { ready = 1; go() });
    S.time.delayedCall(first ? 700 : 150, () => pan(CX, CY - B - 60, first ? 1100 : 700, () => { cheer(1, .55); try { __dub(__clT("col1")) } catch (e) {} talk("guardia", __clT("col1"), "#ffe9a8"); S.time.delayedCall(first ? 2100 : 1200, () => { seen = 1; go() }) })) };
  /* chefe no meio de uma horda (horda.js): entra pelo norte, sem pausar a luta */
  const bossAt = key => { const x = CX, y = CY - B + 96, d = Yt[key], lv = S.levelId; S.effects?.shockwaveRing?.(x, y, 130); S.effects?.burstTinted?.(x, y, 0xc8a0ff, 34); S.cameraSys?.shake?.(.008, 420);
    S.levelId = "rio"; let b; try { b = S.spawnBoss(key, x, y, {}) } finally { S.levelId = lv } Z.bs = [b].filter(Boolean); if (!b) return [];
    b.arenaBounds = { x1: CX - A * .84, x2: CX + A * .84, y1: CY - B * .78, y2: CY + B * .72 }; b.xp = 0; b.state_ = "recover"; b.stateTimer = 1.4; b.setAlpha(0); S.tweens.add({ targets: b, alpha: 1, duration: 500 }); if (key === "CERBERUS_ROT") b.setTint(0xa8e88a); if (key === "ESPIRITO_LAMINA") b.setTint(0xc060ff); if (key === "WITCH_CRONE") try { __wqWitchAI(S, b) } catch (e) {}
    lights(); E0.call(ev, "boss:spawned", b.data_.name, b.data_.subtitle); return Z.bs };
  const spawn = key => { const x = CX, y = CY - B + 96, d = Yt[key], lv = S.levelId; S.effects?.shockwaveRing?.(x, y, 130); S.effects?.burstTinted?.(x, y, 0xc8a0ff, 34); S.cameraSys?.shake?.(.008, 420); snd(3, .4);
    S.levelId = "rio"; let b; try { b = S.spawnBoss(key, x, y, {}) } finally { S.levelId = lv } const ab = { x1: CX - A * .84, x2: CX + A * .84, y1: CY - B * .78, y2: CY + B * .72 }; Z.bs = [b, S.boss2].filter(Boolean);
    for (const q of Z.bs) { q.arenaBounds = ab; q.xp = 0; q.state_ = "recover"; q.stateTimer = 1.6; q.setAlpha(0); S.tweens.add({ targets: q, alpha: 1, duration: 500 }) }
    if (key === "WITCH_CRONE") try { __wqWitchAI(S, b) } catch (e) {} if (key === "CERBERUS_ROT") b.setTint(0xa8e88a); if (key === "ESPIRITO_LAMINA") b.setTint(0xc060ff);
    lights(); try { S.audioRef?.playMusic?.(d.music ?? "boss-ambience") } catch (e) {} S.audioRef?.setCombat?.(!0); E0.call(ev, "boss:spawned", b.data_.name, b.data_.subtitle); E0.call(ev, "boss:hp", b.hp, b.maxHp, 1);
    pan(CX, CY + 40, 800, () => { follow(); S.uiOpen = !1; P.invuln = 1; Z.state = "luta"; Z.t = 0 }) };
  const fell = b => { if (Z.state !== "luta") return; Z.bs = (Z.bs || []).filter(q => q !== b && q.active && !q.dead); if (Z.bs.length) { S.boss = Z.bs[0]; S.boss2 = null; try { E0.call(ev, "boss:spawned", S.boss.data_.name, S.boss.data_.subtitle); E0.call(ev, "boss:hp", S.boss.hp, S.boss.maxHp, 1) } catch (e) {} return }
    Z.state = "venceu"; P.invuln = 30; const t = Z.t / 1e3, R = __clRec(S), r = R[Z.key] || { w: 0, t: 0 }, nr = !r.t || t < r.t; r.w++; if (nr) r.t = Math.round(t * 10) / 10; R[Z.key] = r; try { localStorage.setItem(__clRKey(S), JSON.stringify(R)) } catch (e) {}
    S.boss = null; for (const e of S.enemies?.getChildren?.().slice() || []) e.takeDamage ? (e.hp = 0, e.shadow?.destroy?.(), e.hpBar?.destroy?.(), e.hpTxt?.destroy?.(), e.destroy()) : 0; try { ui()?.bossBar?.hide() } catch (e) {} S.audioRef?.play?.(Ct.BOSS_VICTORY); S.audioRef?.setCombat?.(!1); snd(2, .7); cheer(1, 0); S.time.delayedCall(1300, () => live() && cheer(1, .4));
    confetti();
    E0.call(ev, "ui:banner", L3("VITÓRIA NO COLISEU!", "COLISEUM VICTORY!"), "#ffd24a"); S.time.delayedCall(700, () => { if (!live()) return; try { __dub(__clT("col3")) } catch (e) {} talk("guardia", __clT("col3"), "#ffe9a8") });
    S.time.delayedCall(2900, () => live() && menu(L3("VITÓRIA!", "VICTORY!"), L3(`${__clName(Z.key)}  ·  tempo ${__clTime(t)}${nr ? "  ·  novo recorde!" : `  ·  recorde ${__clTime(r.t)}`}`, `${__clName(Z.key)}  ·  time ${__clTime(t)}${nr ? "  ·  new record!" : `  ·  best ${__clTime(r.t)}`}`))) };
  const lose = () => { Z.state = "caiu"; __clBusy(S); P.invuln = 30; S.audioRef?.setCombat?.(!1); S.effects?.shockwaveRing?.(P.x, P.y, 80); S.effects?.burstTinted?.(P.x, P.y - 10, 0xffe9a8, 30); snd(3, .6); const nm = Z.key; clear(); try { __dub(__clT("col2")) } catch (e) {} ray();
    __say(S, P.x, P.y - 62, __clT("col2"), "#ffe9a8", 2600); S.time.delayedCall(900, heal); S.time.delayedCall(2700, () => { if (!live()) return; menu(L3("QUASE LÁ!", "ALMOST THERE!"), L3(`${__clName(nm)} levou a melhor desta vez. A Guardiã levantou você.`, `${__clName(nm)} got the better of you this time. The Guardian picked you up.`)) }) };
  const menu = (title, sub) => { S.uiOpen = !1; follow(); __cbPanel(S, { id: "coliseu", title, sub, back: rest, items: [{ label: L3("Lutar de novo", "Fight again"), sub: __clName(Z.key) }, { label: L3("Escolher outro chefe", "Choose another boss"), sub: L3("Abrir o quadro de batalha", "Open the battle board") }, { label: L3("Voltar para a cabana", "Return to the cabin"), sub: L3("Vida e poções voltam como estavam", "Health and potions return as they were") }], pick: i => i === 0 ? start(Z.key) : i === 1 ? __clBoard(S, k => start(k), rest) : __clBack(S) }) };
  const rest = () => { Z.state = "espera"; heal(); P.invuln = 1; S.uiOpen = !1; follow(); try { S.audioRef?.playMusic?.(S.level.theme.music.explore) } catch (e) {} };
  /* portal de saída ao sul e quadro no centro */
  const px = CX, py = CY + B * .8; try { __PP.make(S, px, py + 8, "w", 1.05, 0xe8d8ff, py) } catch (e) {} const zone = (x, y, l, fn) => { const z = S.add.zone(x, y, 6, 6); Object.defineProperty(z, "interactLabel", { get: () => S.uiOpen ? null : l() }); z.interact = fn; S.dungeon.objects.push(z); return z };
  zone(px, py - 4, () => L3("Voltar para a cabana", "Return to the cabin"), () => __clBack(S)); zone(CX, CY, () => Z.state === "espera" ? L3("Quadro de batalha", "Battle board") : null, () => Z.state === "espera" && __clModes(S, k => start(k), horde, rest));
  const rooms = v => { try { ui().hud.statusText.setVisible(v) } catch (e) {} }, cl = (t, ms) => { try { rooms(!1); idle(t, ms); if (Z.state === "luta" && !S.uiOpen) Z.t += ms; Z.hd?.tick(ms) } catch (e) {} }; S.events.on("update", cl);
  S.__clEnd = () => { Z.hd?.end(); clear(); Z.off() }; S.events.once("shutdown", () => { S.events.off("update", cl); rooms(!0); Z.off(); S.__cl = null });
  const pills = v => { window.__pilulasEsq = v; try { const T = ui()?.touchControls; T?.built && T.applyLayout() } catch (e) {} }; pills(1); S.time.delayedCall(400, () => pills(1)); S.events.once("shutdown", () => pills(0));
  Z.dbg = { start, fell, lose, menu, cheer, clear }; S.uiOpen = !1; const k0 = Q.key; if (Q.mode === "horda") { __clBusy(S); P.invuln = 2; P.body.reset(CX, CY + 60); follow(); S.time.delayedCall(700, () => live() && horde()) } else if (k0 && Yt[k0]) start(k0, 1); else rest();
}
try { window.__dbgTab && Object.assign(window.__dbgTab, { arena: (S, k) => __clGo(S, k) }) } catch (e) {}   // testes automáticos (scripts/qa)
