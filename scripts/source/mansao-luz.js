/* ══ Mansão Abandonada — luz de verdade (p216.378) ══════════════════════════════════════════════════════════════════
   • Escuridão azulada como nas telas de referência; cada vela/lareira vira uma poça quente (furo na escuridão + brilho
     aditivo que pulsa); cada janela joga um facho frio de luar no chão (com a caixilharia desenhada) que "respira" e
     estoura com os raios; janelas da fachada (jardim) ficam acesas por dentro.
   • Apagões: de tempos em tempos (só dentro da casa, fora do chefe) a luz pisca, cai e a casa fica quase no breu, só com
     o luar e a tocha do herói encolhida. Olhos vermelhos surgem na borda da escuridão e Sombras avançam. Quando a luz
     volta, as que sobraram se dissipam (matar na escuridão rende ouro extra).  */
try { __LZ.mansao = { d: .74, c: 0x050818, r: 170, a: "dust", g: 0xffd8a0, sempre: 1 } } catch (e) {}
function __mlTex(S) {
  if (S.textures.exists("ml-moon")) return;
  const c = document.createElement("canvas"); c.width = c.height = 128; const g = c.getContext("2d");
  g.filter = "blur(1.2px)";
  const gr = g.createLinearGradient(0, 0, 0, 128); gr.addColorStop(0, "rgba(255,255,255,.95)"); gr.addColorStop(.55, "rgba(255,255,255,.5)"); gr.addColorStop(1, "rgba(255,255,255,0)");
  g.fillStyle = gr; g.beginPath(); g.moveTo(34, 0); g.lineTo(94, 0); g.lineTo(126, 128); g.lineTo(2, 128); g.closePath(); g.fill();
  g.globalCompositeOperation = "destination-out"; g.fillStyle = "rgba(0,0,0,.9)";
  g.beginPath(); g.moveTo(62, 0); g.lineTo(66, 0); g.lineTo(69, 128); g.lineTo(59, 128); g.fill();   // montante central
  g.fillRect(0, 34, 128, 4); g.fillRect(0, 76, 128, 6);                                              // travessas (esticam com a perspectiva)
  S.textures.addCanvas("ml-moon", c);
}
function __mlSetup(S) {
  const L = S.__lz, R = S.__ms; if (!L || !R || S.__ml) return; __mlTex(S);
  const ML = S.__ml = { candles: [], moons: [], warm: [], surge: 0, B: { st: 0, t: S.time.now + 16000 + Math.random() * 8000, mobs: [], eyes: [] } };
  const glow = (tint, d) => S.add.image(0, 0, "lz-glow").setBlendMode(j.BlendModes.ADD).setTint(tint).setDepth(d).setVisible(!1);
  for (const [x, y, r, col] of __MB.lights) { const g = glow(col || 0xffc080, 8994); ML.candles.push({ x, y, r: Math.max(r, 92) * 1.25, g, ph: Math.random() * 6.28 }) }
  const M = S.cache.json.get("mb-meta");
  for (const [x, y, w, h] of M?.windows || []) {
    if (x > 3600) { ML.warm.push({ x: x + w / 2, y: y + h / 2, w, h, g: glow(0xffb860, 8994) }); continue }   // fachada: acesa por dentro
    const im = S.add.image(x + w / 2, y + h - 6, "ml-moon").setOrigin(.5, 0).setBlendMode(j.BlendModes.ADD).setTint(0x8fb4ff).setDepth(8994).setVisible(!1);
    im.setDisplaySize(w * 2.1, 132); const pane = glow(0x9cc0ff, 8994); ML.moons.push({ x: x + w / 2, y: y + h + 58, w, im, pane, wy: y + h / 2, ph: Math.random() * 6.28 });
  }
  const orig = R.wins; ML.flashFn = () => { ML.surge = 1 };
  L.extra = (hole, out, v) => {
    const t = S.time.now, vis = (x, y, r) => x > v.x - r && x < v.right + r && y > v.y - r && y < v.bottom + r;
    ML.surge = Math.max(0, ML.surge - .035);
    for (const c of ML.candles) {
      const on = vis(c.x, c.y, c.r); c.g.setVisible(on && out < .98); if (!on) continue;
      const f = 1 + Math.sin(t * .011 + c.ph) * .05 + Math.sin(t * .031 + c.ph * 2) * .04;
      hole(c.x, c.y, c.r * f, .9 * (1 - out));
      c.g.setPosition(c.x, c.y).setScale(c.r * 1.55 / 64 * f).setAlpha(.27 * (1 - out) * f);
    }
    for (const m of ML.moons) {
      const on = vis(m.x, m.y, 140); m.im.setVisible(on); m.pane.setVisible(on); if (!on) continue;
      /* p216.379: o luar vem de fora, então o apagão NÃO apaga as janelas — no escuro elas ficam ainda mais marcadas */
      const br = .78 + Math.sin(t * .0016 + m.ph) * .12 + ML.surge * .7;
      hole(m.x, m.y, 74 + 26 * out, Math.min(1, (.55 + .4 * out) * br));
      m.im.setPosition(m.x, m.y - 58 + 0).setAlpha(Math.min(.9, .4 * br * (1 + .7 * out)));
      m.pane.setPosition(m.x, m.wy).setScale(m.w * 1.5 / 64).setAlpha(Math.min(.8, (.22 + .3 * out) * br));
    }
    for (const w of ML.warm) { const on = vis(w.x, w.y, 120); w.g.setVisible(on); if (on) w.g.setPosition(w.x, w.y).setScale(1.6).setAlpha((.35 + Math.sin(t * .004 + w.x) * .05) * (1 - out)) }
  };
  const F0 = window.__msDbg?.flash; 
  S.events.on("ms:flash", ML.flashFn);
  S.time.addEvent({ delay: 200, loop: !0, callback: () => __mlBlackout(S) });
  S.events.once("shutdown", () => { S.__ml = null });
}
function __mlSpots(S, n) {
  const p = S.player, room = __MS.roomAt(p.x, p.y), G = S.dungeon?.solids?.getChildren?.() || [], out = [];
  for (let k = 0; k < 40 && out.length < n; k++) {
    const a = Math.random() * 6.283, d = 170 + Math.random() * 90, x = p.x + Math.cos(a) * d, y = p.y + Math.sin(a) * d;
    if (__MS.roomAt(x, y) !== room) continue;
    if (G.some(z => z.body && x > z.body.left - 16 && x < z.body.right + 16 && y > z.body.top - 16 && y < z.body.bottom + 16)) continue;
    if (out.some(o => Math.hypot(o.x - x, o.y - y) < 60)) continue;
    out.push({ x, y });
  }
  return out;
}
function __mlBlackout(S) {
  const L = S.__lz, R = S.__ms, ML = S.__ml, p = S.player; if (!L || !R || !ML || !p || p.dead) return;
  const B = ML.B, now = S.time.now, room = R.room;
  const ok = room && room !== "jardim" && room !== "lab" && !R.boss && !S.uiOpen && !R.warping && !S.transitioning;
  const mobs = () => B.mobs = B.mobs.filter(e => e.active && !e.dead);
  if (B.st === 0) { L.out = 0; if (ok && now >= B.t) { B.st = 1; B.s = now; B.spots = __mlSpots(S, 3 + (Math.random() < .5 ? 1 : 0) + (Math.random() < .3 ? 1 : 0));
      try { __RM.play(S, "mansao-apagao", .8) } catch (e) {} } return }
  if (B.st === 1) {          // pisca e cai
    const k = now - B.s; L.out = k < 1300 ? (Math.floor(k / 95) % 2 ? .78 : (k > 600 ? .25 : 0)) : 1;
    if (k >= 1300) { B.st = 2; B.s = now; B.dur = 8500 + Math.random() * 3500 } return }
  if (B.st === 2) {          // breu: olhos, depois Sombras
    L.out += (1 - L.out) * .2; const k = now - B.s;
    if (!B.eyes.length && !B.spawned) for (const sp of B.spots || []) for (const dx of [-5, 5]) B.eyes.push(S.add.image(sp.x + dx, sp.y - 6, "lz-glow").setBlendMode(j.BlendModes.ADD).setTint(0xff2a1a).setScale(.07).setDepth(9005).setAlpha(0));
    for (const e of B.eyes) e.setAlpha(Math.min(1, k / 500) * (Math.sin(now * .02 + e.x) > -.85 ? .95 : .1));
    if (!B.spawned && k > 1500) { B.spawned = 1; try { __RM.play(S, "mansao-sombras", .75) } catch (e) {}
      for (const e of B.eyes) S.tweens.add({ targets: e, alpha: 0, duration: 300, onComplete: () => e.destroy() }); B.eyes = [];
      for (const sp of B.spots || []) { const ph = Math.random();
        try { const e = S.spawnEnemy(ph < .65 ? "NECRO_SHADE" : "GHOST", Math.floor(sp.x / 32), Math.floor(sp.y / 32), { eliteRoll: !1 }); if (!e) continue;
          e.setPosition(sp.x, sp.y); e.body?.reset?.(sp.x, sp.y); e.setTint(0x6a5a9a); e.__dark = 1; const a0 = e.alpha; e.setAlpha(0); S.tweens.add({ targets: e, alpha: Math.max(.6, a0), duration: 500 }); B.mobs.push(e) } catch (er) {} } }
    if (B.spawned && !mobs().length && k > 3500) B.st = 3, B.s = now, B.early = 1;
    else if (k > B.dur) B.st = 3, B.s = now;
    return }
  if (B.st === 3) {          // a luz volta
    const k = now - B.s; L.out = k < 900 ? (Math.floor(k / 110) % 2 ? .2 : .85) * (1 - k / 1200) + .1 : 0;
    if (k >= 900) { L.out = 0; try { B.lz || __RM.play(S, "mansao-luz", .6); B.lz = 1 } catch (e) {} for (const e of mobs()) { e.dead = !0; try { e.body.enable = !1 } catch (er) {}
        S.tweens.add({ targets: e, alpha: 0, duration: 600, onComplete: () => { try { e.hpBar?.destroy(); e.shadow?.destroy(); e.destroy() } catch (er) {} } }) }
      B.lz = 0; B.mobs = []; B.spots = null; B.spawned = 0; B.st = 0; B.t = now + 24000 + Math.random() * 20000;
      if (B.early) { try { S.effects?.floatText(p.x, p.y - 36, __MS.L3("A luz voltou!", "The light is back!", "¡La luz volvió!"), "#ffe9a8") } catch (e) {} } B.early = 0 }
  }
}
{ const C0 = Sd.prototype.create;
  Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { if (this.level?.id === "mansao") this.time.delayedCall(500, () => { try { __mlSetup(this) } catch (e) { console.warn("[mansao-luz]", e) } }) } catch (e) {}
    return r } }
/* ══ Mansão — mezaninos do Grande Hall acessíveis (p216.378) ═══════════════════════════════════════════════════════
   As duas sacadas (oeste e leste) deixam de ser só enfeite: uma escadinha de madeira no lado do corrimão leva ao
   mezanino ("Subir ao mezanino"). Lá em cima o herói anda sobre o assoalho (corrimão em volta, só a escada abre),
   há um baú com ouro e um recado; descer é só sair pela escada. Por baixo, tudo continua como era.  */
function __mzSetup(S) {
  const R = S.__ms, G = S.dungeon?.solids; if (!R || !G || S.__mz) return;
  const MZ = S.__mz = { up: -1, decks: [], hidden: [], off: [], rails: [] };
  const L3 = __MS.L3;
  const LORE = [L3("“Apaguei as velas, mas elas voltam a acender sozinhas… e as sombras vêm com o escuro.”", "“I snuffed the candles, but they relight on their own… and the shadows come with the dark.”", "“Apagué las velas, pero se encienden solas… y las sombras vienen con la oscuridad.”"),
                L3("“Não olhe para o térreo quando a luz piscar. Algo olha de volta.”", "“Don't look at the ground floor when the light flickers. Something looks back.”", "“No mires la planta baja cuando la luz parpadee. Algo te mira.”")];
  R.slabs.forEach((s, i) => {
    const r = s.r, west = r[0] < 1800, cy = r[1] + r[2 - 0 + 0] * 0 + r[3] / 2, ex = west ? r[0] + r[2] : r[0];
    const dk = { i, s, r, west, cx: r[0] + r[2] / 2, sy: r[1] + r[3], key: "mansaoMez" + i };
    dk.chest = S.add.image(west ? r[0] + 44 : r[0] + r[2] - 44, r[1] + 64, "mb-props", "bauzinho").setOrigin(.5, 1).setDepth(r[1] + 64).setVisible(!1);
    MZ.decks.push(dk);
    // p216.380: sem botão — sobe-se andando até o topo da escada (update, mais abaixo)
    __msUse(S, dk.chest.x, dk.chest.y - 10, L3("Abrir baú", "Open chest", "Abrir cofre"), () => {
      if (MZ.up !== i) return; const p = S.player;
      if (__stFlag(S, dk.key)) { S.effects?.floatText(p.x, p.y - 34, L3("Vazio.", "Empty.", "Vacío."), "#c8b8a0"); return }
      __stFlag(S, dk.key, !0); try { S.game.audioEngine?.stinger?.("chest") } catch (e) {} try { __RM.play(S, "baucreak", 0) } catch (e) {}
      S.lootSystem?.spawnGold?.(dk.chest.x, dk.chest.y + 20, 55 + Math.floor(Math.random() * 40)); dk.chest.setTint(0x7a7a8a);
      S.effects?.floatText(dk.chest.x, dk.chest.y - 60, LORE[i], "#e8d6ff", 8) });
    if (__stFlag(S, dk.key)) dk.chest.setTint(0x7a7a8a);
  });
  S.events.once("shutdown", () => { S.__mz = null });
}
function __mzUp(S, i) {
  const MZ = S.__mz, dk = MZ?.decks[i], p = S.player; if (!dk || MZ.up >= 0) return;
  __msWarp(S, dk.cx, dk.sy - 30, () => {
    const r = dk.r; MZ.up = i;
    dk.s.im.setDepth(-1).setAlpha(1); dk.chest.setVisible(!0);
    const inR = (x, y, pad = 0) => x > r[0] - pad && x < r[0] + r[2] + pad && y > r[1] - pad && y < r[1] + r[3] + pad;
    for (const o of S.children.list) if (o.texture?.key === "mb-props" && o !== dk.chest && o.y > r[1] && o.y < r[1] + r[3] + 40 && o.x > r[0] - 8 && o.x < r[0] + r[2] + 8 && o.visible) { o.setVisible(!1); MZ.hidden.push(o) }
    for (const z of S.dungeon.solids.getChildren()) if (z.body && z.body.enable && inR(z.body.center.x, z.body.center.y)) { z.body.enable = !1; MZ.off.push(z) }
    for (const e of S.children.list) if (e.typeKey && e.data_ && !e.dead && e.body && inR(e.x, e.y, 8)) { e.setPosition(dk.cx + (Math.random() - .5) * 120, dk.sy + 90); e.body.reset(e.x, e.y) }
    const T = 18, add = (x, y, w, h) => { const z = S.add.zone(x + w / 2, y + h / 2, w, h); S.physics.add.existing(z, !0); S.dungeon.solids.add(z); MZ.rails.push(z) };
    add(r[0], r[1] - T + 6, r[2], T);                                                              // fundo (parede)
    add(r[0] - T + 6, r[1], T, r[3]); add(r[0] + r[2] - 6, r[1], T, r[3]);                         // lados (balaustrada)
    const gap = 54; add(r[0], dk.sy - 8, dk.cx - gap - r[0], T); add(dk.cx + gap, dk.sy - 8, r[0] + r[2] - dk.cx - gap, T);   // frente: aberta só na escada
    S.effects?.floatText(p.x, p.y - 34, __MS.L3("Mezanino", "Mezzanine", "Entresuelo"), "#ffe9a8");
  });
}
function __mzDown(S) {
  const MZ = S.__mz; if (!MZ || MZ.up < 0) return; const dk = MZ.decks[MZ.up]; MZ.up = -1;
  MZ.cd = S.time.now + 900; dk.s.im.setDepth(9000); dk.chest.setVisible(!1);
  for (const o of MZ.hidden) o.active && o.setVisible(!0); MZ.hidden = [];
  for (const z of MZ.off) z.body && (z.body.enable = !0); MZ.off = [];
  for (const z of MZ.rails) { try { S.dungeon.solids.remove(z, !0, !0) } catch (e) {} } MZ.rails = [];
}
{ const U1 = Sd.prototype.update;
  Sd.prototype.update = function () { const r = U1.apply(this, arguments);
    try { const MZ = this.__mz, p = this.player;
      if (MZ && p && this.level?.id === "mansao" && MZ.up < 0 && !p.dead && !this.uiOpen && !this.__ms?.warping && this.time.now > (MZ.cd || 0) && p.y < (MZ.ly ?? p.y) - .15)
        for (const dk of MZ.decks) if (Math.abs(p.x - dk.cx) < 46 && p.y > dk.sy + 6 && p.y < dk.sy + 46) { __mzUp(this, dk.i); break }   // p216.379: subir a escada ANDANDO até o topo
      if (MZ && p) MZ.ly = p.y;
      if (MZ && p && this.level?.id === "mansao") { if (MZ.up >= 0) { const dk = MZ.decks[MZ.up]; dk.s.im.alpha = 1;
          if (p.dead || p.y > dk.sy + 14) __mzDown(this) } } } catch (e) {}
    return r } }
{ const C1 = Sd.prototype.create;
  Sd.prototype.create = function () { const r = C1.apply(this, arguments);
    try { if (this.level?.id === "mansao") this.time.delayedCall(700, () => { try { __mzSetup(this) } catch (e) { console.warn("[mansao-mez]", e) } }) } catch (e) {}
    return r } }
