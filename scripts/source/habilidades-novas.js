/* ── p216.290: habilidades novas da Maga e do Necromante ─────────────────────────────────────────────────────────────
   Aparecem como opção extra na escolha de habilidade do nível (o herói continua ficando com UMA por nível).
   • MAGA, nível 5 — VÓRTICE ARCANO: abre um redemoinho violeta no ponto mirado que puxa os inimigos para o centro e
     causa dano a cada 0,35 s por 3 s; no fim implode numa explosão maior.
   • NECROMANTE, nível 5 — ERGUER OS MORTOS: levanta o inimigo morto mais recente (até 10 s, perto do herói) como aliado
     morto-vivo (verde). Luta ao lado do herói até ser morto pelos inimigos. Até 2 ao mesmo tempo.
   • NECROMANTE, nível 10 — GOLEM DE OSSOS: usa os ossos de um inimigo ELITE morto (até 20 s, perto do herói) para erguer
     um Golem de Ossos aliado, grande e resistente, até ser destruído. Um por vez.
   Sem corpo por perto a habilidade não gasta recurso nem entra em recarga. Ícones: scripts/gerar_icones_magia_necro.py. */
const __HNX = { MAGE: { 5: "MG_VORTEX" }, NECROMANCER: { 5: "NC_RAISE", 10: "NC_GOLEM" } };
for (const [id, o, n, d] of [
  ["MG_VORTEX", { type: "gx-vortex", damageType: "magical", cost: 32, cooldown: 13, damageMult: .45, radius: 72, castDist: 150, sound: "sfx-cast-charge", tint: 11173119 },
    ["Vórtice Arcano", "Arcane Vortex", "Vórtice Arcano"],
    ["Redemoinho no ponto mirado: puxa os inimigos e causa dano por 3 s, depois implode numa explosão; recarga 13 s", "A whirlpool at the aimed spot: pulls enemies in and hurts them for 3 s, then implodes; cooldown 13 s", "Remolino en el punto apuntado: atrae a los enemigos y daña durante 3 s, luego implosiona; recarga 13 s"]],
  ["NC_RAISE", { type: "gx-raise", damageType: "magical", cost: 25, cooldown: 10, damageMult: 1, sound: "sfx-cast-charge", tint: 8388544 },
    ["Erguer os Mortos", "Raise the Dead", "Alzar a los Muertos"],
    ["O inimigo morto mais recente volta como seu aliado e luta até ser morto (até 2); recarga 10 s", "The most recently slain enemy rises as your ally and fights until killed (up to 2); cooldown 10 s", "El enemigo muerto más reciente se alza como tu aliado y lucha hasta morir (hasta 2); recarga 10 s"]],
  ["NC_GOLEM", { type: "gx-golem", damageType: "magical", cost: 40, cooldown: 25, damageMult: 1, sound: "sfx-cast-charge", tint: 12611839 },
    ["Golem de Ossos", "Bone Golem", "Gólem de Huesos"],
    ["Com os ossos de um inimigo ELITE morto, ergue um Golem de Ossos aliado que luta até ser destruído; recarga 25 s", "With the bones of a slain ELITE enemy, raises an allied Bone Golem that fights until destroyed; cooldown 25 s", "Con los huesos de un enemigo ÉLITE muerto, alza un Gólem de Huesos aliado que lucha hasta ser destruido; recarga 25 s"]]
]) {
  Ye[id] = { id, ...o, icon: "ix-" + id, get name() { return __etL(n) }, get desc() { return __etL(d) } };
  _s[`abn.${id}`] = n[1]; Io[`abn.${id}`] = n[2]; _s[`abd.${id}`] = d[1]; Io[`abd.${id}`] = d[2];
}
{ const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments);
    try { const L = this.load, op = L.path; L.setPath(""); for (const id of ["MG_VORTEX", "NC_RAISE", "NC_GOLEM"]) this.textures.exists("ix-" + id) || L.image("ix-" + id, `assets/pixel-art/ui/icons/${id}.png`); L.setPath(op) } catch (e) {}
    return r } }
// corpos recentes (para erguer)
function __hnCorpses(S) { return (S.__hnC ||= []) }
setTimeout(function __hnInstall() { const G = window.__DED_GAME; if (!G) return setTimeout(__hnInstall, 400); if (G.__hnOn) return; G.__hnOn = 1;
  G.events.on("enemy:died", (e) => { try { const S = e?.scene; if (!S || e.__summon || e.isMinion || !e.typeKey || !ee[e.typeKey]) return;
    const L = __hnCorpses(S); L.push({ x: e.x, y: e.y, type: e.typeKey, elite: !!e.isElite, maxHp: e.maxHp || 10, dmg: (e.damage || 1) * (e.dmgScale || 1), t: S.time.now, flip: e.flipX });
    while (L.length > 24) L.shift() } catch (er) {} });
}, 0);
function __hnRefund(Y, d) { const S = Y.scene; try { const sl = Y.slots.find(s => s?.def === d); sl && (sl.cooldown = 0); S.resource?.gain?.(d.cost) } catch (e) {} }
function __hnAim(Y, dist) { const S = Y.scene, P = S.player, a = __aimDir?.last; let x, y;
  if (a && Number.isFinite(a.x) && Math.hypot(a.x - P.x, a.y - P.y) <= dist * 1.5) { x = a.x; y = a.y } else { const f = Y.facingDir(); x = P.x + f.x * dist; y = P.y + f.y * dist }
  for (let k = 0; k < 8 && S.dungeon?.isWallAtWorld?.(x, y); k++) { x += (P.x - x) * .2; y += (P.y - y) * .2 }
  return { x, y } }
function __hnSpark(S, x, y, col, n, sp = 60, life = 520) { for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, r = Math.random() * sp;
  const p = S.add.rectangle(x, y, 2, 2, col).setDepth(y + 30).setBlendMode(1); S.tweens.add({ targets: p, x: x + Math.cos(a) * r, y: y + Math.sin(a) * r * .7 - 10, alpha: 0, duration: life * (.6 + Math.random() * .6), onComplete: () => p.destroy() }) } }

/* ── VÓRTICE ARCANO ─────────────────────────────────────────────────────────────────────────────────────────────── */
function __hnVortex(Y, d) {
  const S = Y.scene, { x: cx, y: cy } = __hnAim(Y, d.castDist), R = d.radius;
  const g = S.add.graphics().setDepth(1.3).setBlendMode(1), core = S.add.circle(cx, cy - 4, 8, 0xf2d8ff, .9).setDepth(cy + 1).setBlendMode(1);
  S.tweens.add({ targets: core, scale: { from: .4, to: 1.4 }, alpha: { from: 1, to: .6 }, duration: 380, yoyo: !0, repeat: -1 });
  try { S.effects.shockwaveRing(cx, cy, R * .6); S.cameraSys?.shake?.(.003, 120) } catch (e) {}
  let t = 0, tick = 0, done = !1; const DUR = 3000;
  const draw = () => { g.clear(); const k = Math.min(1, t / 300), rot = t / 180;
    g.fillStyle(0x3a0d6a, .28 * k).fillEllipse(cx, cy, R * 2.1 * k, R * 1.3 * k);
    for (let arm = 0; arm < 4; arm++) for (let s = 0; s < 22; s++) { const q = s / 22, a = arm * Math.PI / 2 + rot + q * 4, r = (6 + q * R) * k;
      g.fillStyle(arm % 2 ? 0xc89bff : 0x7fc4ff, (1 - q) * .85).fillCircle(cx + Math.cos(a) * r, cy + Math.sin(a) * r * .62, 3.2 * (1 - q) + 1) }
    g.lineStyle(2, 0xd8b0ff, .5 * k).strokeEllipse(cx, cy, R * 2 * k, R * 1.24 * k) };
  const U = (tt, dt) => { if (done) return; t += dt; draw();
    if (Math.random() < .6) { const a = Math.random() * 6.283, r = R * (.8 + Math.random() * .4), p = S.add.rectangle(cx + Math.cos(a) * r, cy + Math.sin(a) * r * .62, 2, 2, Math.random() < .5 ? 0xe0c4ff : 0x9fd8ff).setDepth(cy + 20).setBlendMode(1);
      S.tweens.add({ targets: p, x: cx, y: cy - 4, alpha: .2, duration: 420, ease: "Quad.easeIn", onComplete: () => p.destroy() }) }
    if (t >= tick) { tick += 350;
      const { amount: a, crit } = S.stats.rollAbilityDamage(d.damageMult, "magical");
      for (const e of S.combat.getTargets()) { if (e.dead) continue; const dx = cx - e.x, dy = cy - e.y, dist = Math.hypot(dx, dy); if (dist > R + (e.body?.width ?? 16) / 2) continue;
        S.damageSystem.apply({ target: e, amount: a, critical: crit, dir: { x: -dx / (dist || 1), y: -dy / (dist || 1) }, knockbackMult: 0 });
        if (e !== S.boss && e !== S.boss2 && dist > 6) { const st = Math.min(dist - 4, 9), nx = e.x + dx / dist * st, ny = e.y + dy / dist * st; S.dungeon?.isWallAtWorld?.(nx, ny) || e.setPosition(nx, ny) } } }
    if (t >= DUR) { done = !0; S.events.off("update", U); implode() } };
  const implode = () => { try {
      S.tweens.killTweensOf(core); S.tweens.add({ targets: core, scale: 4, alpha: 0, duration: 260, onComplete: () => core.destroy() });
      S.tweens.add({ targets: g, alpha: 0, duration: 300, onComplete: () => g.destroy() });
      S.effects.shockwaveRing(cx, cy, R * 1.3); S.effects.shockwaveRing(cx, cy, R * .7); S.effects.burstTinted(cx, cy - 4, 0xc89bff, 30); S.effects.burstTinted(cx, cy - 4, 0x7fc4ff, 18);
      __hnSpark(S, cx, cy - 4, 0xe8d0ff, 40, R * 1.4, 700); S.cameraSys?.shake?.(.009, 260); S.effects.hitStop?.(70); S.audioRef?.play?.("sfx-explosion");
      const { amount: a, crit } = S.stats.rollAbilityDamage(1.8, "magical");
      for (const e of S.combat.getTargets()) { if (e.dead) continue; const dx = e.x - cx, dy = e.y - cy, dist = Math.hypot(dx, dy); if (dist > R * 1.25 + (e.body?.width ?? 16) / 2) continue;
        S.damageSystem.apply({ target: e, amount: a, critical: crit, dir: { x: dx / (dist || 1), y: dy / (dist || 1) }, knockbackMult: 1.4 }) }
    } catch (e) {} };
  S.events.on("update", U); S.events.once("shutdown", () => { S.events.off("update", U); g.destroy(); core.destroy() });
  return !0;
}

/* ── ERGUER OS MORTOS / GOLEM DE OSSOS ──────────────────────────────────────────────────────────────────────────── */
function __hnAllyDamage(S, m) {   // inimigos encostados machucam o aliado (senão ele seria imortal)
  const hit = (a, b) => { const e = a === m ? b : a; if (!e || e.dead || m.dead || e === m) return; const now = S.time.now; e.__hnT ||= {};
    if ((e.__hnT[m.unitId] || 0) > now) return; e.__hnT[m.unitId] = now + 900;
    const dmg = e === S.boss || e === S.boss2 ? (e.data_?.contactDamage ?? 2) * (e.bossDamageMult ?? 1) * 1.5 : (e.damage ?? 1) * (e.dmgScale ?? 1);
    m.takeDamage(Math.max(1, Math.round(dmg)), { x: (m.x - e.x) / (Math.hypot(m.x - e.x, m.y - e.y) || 1), y: (m.y - e.y) / (Math.hypot(m.x - e.x, m.y - e.y) || 1) }, 60);
    try { S.effects.burstTinted(m.x, m.y - 8, m.__hnCol, 4) } catch (er) {} };
  try { S.enemies && S.physics.add.overlap(S.enemies, m, hit); S.boss && S.physics.add.overlap(S.boss, m, hit); S.boss2 && S.physics.add.overlap(S.boss2, m, hit) } catch (e) {}
}
function __hnAura(S, m, col) { const ev = S.time.addEvent({ delay: 380, loop: !0, callback: () => { if (!m.active || m.dead) { ev.remove(); return }
  const p = S.add.rectangle(m.x + (Math.random() - .5) * m.displayWidth * .6, m.y - Math.random() * m.displayHeight * .7, 2, 2, col).setDepth(m.y + 5).setBlendMode(1).setAlpha(.9);
  S.tweens.add({ targets: p, y: p.y - 14, alpha: 0, duration: 700, onComplete: () => p.destroy() }) } }) }
function __hnRiseFx(S, x, y, col, big) {
  const g = S.add.graphics().setDepth(1.2).setBlendMode(1); let t = 0; const R = big ? 46 : 26;
  const U = (tt, dt) => { t += dt; const k = Math.min(1, t / 250), a = t < 900 ? 1 : Math.max(0, 1 - (t - 900) / 500); g.clear();
    g.lineStyle(2, col, .9 * a).strokeEllipse(x, y + 2, R * 2 * k, R * 1.1 * k); g.lineStyle(1, col, .6 * a).strokeEllipse(x, y + 2, R * 1.4 * k, R * .78 * k);
    for (let i = 0; i < 8; i++) { const q = i / 8 * 6.283 + t / 400; g.fillStyle(col, .9 * a).fillRect(x + Math.cos(q) * R * k - 1.5, y + 2 + Math.sin(q) * R * .55 * k - 1.5, 3, 3) }
    if (t > 1400) { S.events.off("update", U); g.destroy() } };
  S.events.on("update", U);
  for (let i = 0; i < (big ? 26 : 12); i++) { const a = Math.random() * 6.283, r = R * (1 + Math.random()), p = S.add.rectangle(x + Math.cos(a) * r, y + Math.sin(a) * r * .55, big ? 3 : 2, big ? 2 : 2, big ? 0xe8dcc0 : col).setDepth(y + 20);
    S.tweens.add({ targets: p, x, y: y - 8, alpha: .3, duration: 380 + Math.random() * 300, ease: "Quad.easeIn", onComplete: () => p.destroy() }) }
  try { S.effects.burstTinted(x, y - 6, col, big ? 30 : 16); S.effects.shockwaveRing(x, y, R); big && S.cameraSys?.shake?.(.008, 260) } catch (e) {}
}
function __hnFind(S, elite, maxAge, range) { const P = S.player, now = S.time.now, L = __hnCorpses(S);
  for (let i = L.length - 1; i >= 0; i--) { const c = L[i]; if (now - c.t > maxAge) continue; if (elite && !c.elite) continue; if (Math.hypot(c.x - P.x, c.y - P.y) > range) continue; return i }
  return -1 }
function __hnRaise(Y, d, golem) {
  const S = Y.scene, P = S.player, i = __hnFind(S, golem, golem ? 20000 : 10000, golem ? 240 : 220);
  if (i < 0) { S.effects.floatText(P.x, P.y - 26, golem ? __L3("Nenhum elite morto por perto", "No slain elite nearby", "Ningún élite muerto cerca") : __L3("Nenhum morto recente por perto", "No recent dead nearby", "Ningún muerto reciente cerca"), "#9fe8b0", 9); __hnRefund(Y, d); return !1 }
  const c = __hnCorpses(S).splice(i, 1)[0], col = golem ? 0xc490ff : 0x7dffa8, mag = Math.max(1, S.stats.total.magicDamage ?? 1);
  S.minions = (S.minions ?? []).filter(m => m.active && !m.dead);
  const mine = S.minions.filter(m => m.__hnKind === (golem ? "golem" : "raise"));
  if (golem) mine.forEach(m => m.expire?.() ?? m.die?.()); else while (mine.length >= 2) { const o = mine.shift(); o.expire?.() ?? o.die?.() }
  __hnRiseFx(S, c.x, c.y, col, golem);
  S.time.delayedCall(golem ? 650 : 380, () => { if (!S.sys?.isActive?.() || P.dead) return;
    try { const type = golem ? "BONE_GOLEM" : c.type, def = ee[type] || ee.SKELETON;
      const m = new Wh(S, c.x, c.y, { type, hp: golem ? Math.max(Math.round(c.maxHp * 1.3), mag * 16) : Math.max(Math.round(c.maxHp * .65), mag * 5),
        damage: golem ? Math.max(2, Math.round(mag * 1.7)) : Math.max(1, Math.round(Math.max(c.dmg * .9, mag * .8))), bossDamageMult: golem ? .8 : .55,
        speed: Math.max(70, (def.speed ?? 90) * (golem ? 1.1 : 1)), lifetimeSec: 99999, attackRange: golem ? 30 : 24, attackCooldown: golem ? 1.4 : 1.05, unitIndex: 0, totalUnits: 1 });
      m.__hnKind = golem ? "golem" : "raise"; m.__hnCol = col; m.__etDone = 1;
      m.setTint(col); golem && m.setScale(m.scaleX * 1.55); c.flip && m.setFlipX(!0);
      (S.minions ||= []).push(m); __hnAura(S, m, col); __hnAllyDamage(S, m);
      m.setAlpha(0); S.tweens.add({ targets: m, alpha: .95, duration: 300 });
      S.effects.floatText(c.x, c.y - 30, golem ? __L3("GOLEM DE OSSOS!", "BONE GOLEM!", "¡GÓLEM DE HUESOS!") : __L3("ERGUIDO!", "RISEN!", "¡ALZADO!"), golem ? "#d8b4ff" : "#9fffc0", golem ? 12 : 10);
      S.audioRef?.play?.(golem ? "sfx-ancient-dragon-roar" : "sfx-summon");
    } catch (e) { console.warn("[erguer]", e) } });
  return !0;
}
{ const X0 = Yh.prototype.__exec0; Yh.prototype.__exec0 = function (d) {
    if (d?.type === "gx-vortex") return __hnVortex(this, d);
    if (d?.type === "gx-raise") return __hnRaise(this, d, !1);
    if (d?.type === "gx-golem") return __hnRaise(this, d, !0);
    return X0.apply(this, arguments) } }
