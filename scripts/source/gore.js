/* ── p216.288: Sangue e gore ──────────────────────────────────────────────────────────────────────────────
   Configurações → GERAL → SANGUE: Desligado / Moderado / Pesado (padrão: Pesado).
   - Ao acertar: respingo na direção do golpe; gotas que caem viram manchas no chão.
   - Ao morrer: poça que se espalha, jato de gotas e, no Pesado, pedaços (carne ou ossos) voando que ficam no chão.
   - Pesado: inimigo com menos de metade da vida deixa rastro enquanto anda; manchas ficam até sair da fase.
   - Moderado: menos gotas, sem pedaços e sem rastro; manchas somem devagar.
   Cada tipo de inimigo tem o seu "material": carne (vermelho), ossos (lascas brancas, sem sangue), pedra/elemental
   (lascas, sem sangue), planta (seiva verde), sombra/demônio (icor escuro), fantasma (nada no chão).
   As manchas ficam no chão (abaixo das sombras, das paredes e dos personagens) e nunca em parede ou água. */
const __GORE_MAT = (k) => {
  k = String(k || "");
  if (/SKELETON|BONE_GOLEM|NECRO_SERVANT/.test(k)) return "bone";
  if (/GHOST|NECRO_SHADE|ASH_SPIRIT|SOMBRA_CANAL|GALLA/.test(k)) return "spirit";
  if (/COLOSSUS|GOLEM|STATUE|ELEMENTAL|CRYSTAL|METEORO|MECH_|MAGMA|ABYSS_GUARDIAN|MIMIC|ARGILA|LAMASSU/.test(k)) return "stone";
  if (/CURSED_|WILD_ENT/.test(k)) return "plant";
  if (/SHADOW_DEMON|^DEMON|FROST_DEMON|DEMON_CASTER|SPY_EYE_VOID|BEHOLDER/.test(k)) return "ichor";
  return "flesh";
};
const __GORE_COL = { flesh: [0x8a0d0d, 0x6e0606, 0xa81414], plant: [0x4f6a1a, 0x3d5212, 0x6b7f25], ichor: [0x2a0a32, 0x3a0d3a, 0x1a0620], bone: [0xe8dcc0, 0xcfc2a2], stone: [0x8a8478, 0x6e6a60] };
function __goreLvl(S) { const g = (S?.game?.registry?.get("settings") || {}).gore; return g === "off" ? 0 : g === "moderate" ? 1 : 2 }
function __goreTex(S) {
  const T = S.textures; if (T.exists("gore-s3")) return;
  const g = S.make.graphics({ add: !1 });
  const blob = (key, w, n, seed) => { let r = seed; const rnd = () => (r = (r * 9301 + 49297) % 233280) / 233280;
    g.clear(); g.fillStyle(0xffffff, 1); const c = w / 2;
    g.fillCircle(c, c, w * .26);
    for (let i = 0; i < n; i++) { const a = rnd() * 6.283, d = w * (.1 + rnd() * .3), rr = w * (.05 + rnd() * .12); g.fillCircle(Math.round(c + Math.cos(a) * d), Math.round(c + Math.sin(a) * d * .7), Math.max(1, Math.round(rr))) }
    for (let i = 0; i < n / 2; i++) { const a = rnd() * 6.283, d = w * (.36 + rnd() * .1); g.fillRect(Math.round(c + Math.cos(a) * d), Math.round(c + Math.sin(a) * d * .7), 1 + (rnd() * 2 | 0), 1 + (rnd() * 2 | 0)) }
    g.generateTexture(key, w, w) };
  blob("gore-s0", 32, 9, 11); blob("gore-s1", 32, 12, 47); blob("gore-s2", 32, 7, 83); blob("gore-s3", 40, 16, 131);
  blob("gore-d0", 8, 3, 5); blob("gore-d1", 8, 4, 29);
  g.clear(); g.fillStyle(0xffffff, 1).fillRect(0, 0, 2, 2); g.generateTexture("gore-px", 2, 2);
  const jet = (key, seed) => { let r = seed; const rnd = () => (r = (r * 9301 + 49297) % 233280) / 233280;
    g.clear(); g.fillStyle(0xffffff, 1); g.fillEllipse(9, 8, 14, 9);
    for (let x = 14; x < 44; x += 2) { const w = Math.max(1, Math.round(4.5 * (1 - (x - 14) / 32) + rnd() * 1.5)); g.fillRect(x, 8 - (w >> 1) + Math.round((rnd() - .5) * 2), 2, w) }
    for (let i = 0; i < 9; i++) { const x = 18 + rnd() * 28, y = 8 + (rnd() - .5) * 12, rr = 1 + rnd() * 1.6; g.fillCircle(Math.round(x), Math.round(y), rr) }
    g.generateTexture(key, 48, 16) };
  jet("gore-j0", 7); jet("gore-j1", 61); jet("gore-j2", 113);
  // pedaços: carne (tons próprios) e osso
  g.clear(); g.fillStyle(0x5a0606, 1).fillRect(0, 1, 6, 4); g.fillStyle(0x9c1a1a, 1).fillRect(1, 0, 4, 3); g.fillStyle(0xd0484a, 1).fillRect(2, 1, 2, 1); g.generateTexture("gore-c0", 6, 5);
  g.clear(); g.fillStyle(0x4a0505, 1).fillRect(0, 0, 4, 4); g.fillStyle(0x8e1414, 1).fillRect(1, 1, 3, 2); g.fillStyle(0xe6c9a8, 1).fillRect(3, 0, 1, 1); g.generateTexture("gore-c1", 4, 4);
  g.clear(); g.fillStyle(0xe8dcc0, 1).fillRect(1, 1, 6, 2); g.fillRect(0, 0, 2, 4); g.fillRect(6, 0, 2, 4); g.fillStyle(0xb8a888, 1).fillRect(2, 2, 4, 1); g.generateTexture("gore-b0", 8, 4);
  g.clear(); g.fillStyle(0xe8dcc0, 1).fillRect(0, 0, 5, 5); g.fillStyle(0x2a2218, 1).fillRect(1, 1, 1, 1).fillRect(3, 1, 1, 1).fillRect(2, 3, 1, 1); g.generateTexture("gore-b1", 5, 5);
  g.destroy();
}
function __goreOk(S, x, y) { try { const D = S.dungeon; if (!D) return !0; if (D.isWallAtWorld?.(x, y)) return !1; const c = Math.floor(x / 32), r = Math.floor(y / 32); return !D.__water?.has?.(c + "," + r) } catch (e) { return !0 } }
function __goreDecal(S, x, y, key, col, sc, a = .9, grow = 0) {
  if (!__goreOk(S, x, y)) return null;
  const L = (S.__goreD ||= []), lv = __goreLvl(S), cap = lv >= 2 ? 280 : 110;
  const im = S.add.image(Math.round(x), Math.round(y), key).setTint(col).setAlpha(a).setDepth(.9).setAngle((Math.random() * 4 | 0) * 90).setScale(grow ? sc * .25 : sc);
  im.flipX = Math.random() < .5;
  grow && S.tweens.add({ targets: im, scale: sc, duration: grow, ease: "Quad.easeOut" });
  L.push(im);
  while (L.length > cap) { const o = L.shift(); o?.scene && S.tweens.add({ targets: o, alpha: 0, duration: 600, onComplete: () => o.destroy() }) }
  if (lv === 1) S.tweens.add({ targets: im, alpha: 0, delay: 12000 + Math.random() * 6000, duration: 4000, onComplete: () => { im.destroy(); const i = L.indexOf(im); i >= 0 && L.splice(i, 1) } });
  return im;
}
// gota/pedaço em arco até o chão; ao cair vira mancha (ou fica como pedaço)
function __goreFly(S, x, y, h, vx, vy, key, col, onLand, scale = 1) {
  if ((S.__goreF | 0) > 70) return; S.__goreF = (S.__goreF | 0) + 1;
  const o = S.add.image(x, y - h, key).setDepth(y + 2).setScale(scale); col != null && o.setTint(col);
  const t = .28 + Math.random() * .22, ex = x + vx * t, ey = y + vy * t, peak = 10 + Math.random() * 14;
  S.tweens.addCounter({ from: 0, to: 1, duration: t * 1000, onUpdate: (tw) => { const k = tw.getValue(); if (!o.scene) return;
      o.x = x + (ex - x) * k; o.y = (y + (ey - y) * k) - h * (1 - k) - peak * 4 * k * (1 - k); o.angle += 9 },
    onComplete: () => { S.__goreF--; if (!o.scene) return; o.destroy(); onLand && onLand(ex, ey) } });
}
function __goreHit(S, e, dmg, dir, boss) {
  const lv = __goreLvl(S); if (!lv || !e?.active || !S.add) return;
  const mat = __GORE_MAT(e.typeKey || e.data_?.key || e.texture?.key?.toUpperCase?.()); if (mat === "spirit") return;
  __goreTex(S);
  const C = __GORE_COL[mat] || __GORE_COL.flesh, pick = () => C[Math.random() * C.length | 0];
  const h = (e.displayHeight || 24) * .45, sz = boss ? 1.6 : 1;
  let dx = dir?.x || 0, dy = dir?.y || 0; const m = Math.hypot(dx, dy) || 1; dx /= m; dy /= m; if (!dir) { const a = Math.random() * 6.283; dx = Math.cos(a); dy = Math.sin(a) }
  const solid = mat === "bone" || mat === "stone";
  const n = Math.min(boss ? 18 : 14, Math.round((lv >= 2 ? 8 : 3) + Math.min(6, (dmg || 5) / 6)));
  for (let i = 0; i < n; i++) {
    const sp = 40 + Math.random() * 90, a = Math.atan2(dy, dx) + (Math.random() - .5) * 1.4;
    __goreFly(S, e.x + (Math.random() - .5) * 6, e.y, h, Math.cos(a) * sp, Math.sin(a) * sp * .7, "gore-px", pick(),
      solid ? null : (x, y) => Math.random() < (lv >= 2 ? .9 : .5) && __goreDecal(S, x, y, Math.random() < .5 ? "gore-d0" : "gore-d1", pick(), (1 + Math.random() * .8) * sz, .88));
  }
  if (!solid) {
    try { S.effects?.burstTinted?.(e.x + dx * 4, e.y - h * .6, pick(), lv >= 2 ? 12 : 6) } catch (er) {}
    const ang = Math.atan2(dy, dx) * 180 / Math.PI;
    if (lv >= 2 || Math.random() < .5) { const d = 10 + Math.random() * 12, j = __goreDecal(S, e.x + dx * d, e.y + 2 + dy * d * .7, "gore-j" + (Math.random() * 3 | 0), pick(), (.55 + Math.random() * .35) * sz, .88);
      j && j.setAngle(ang + (Math.random() - .5) * 30).setOrigin(.18, .5) }
    if (Math.random() < (lv >= 2 ? .8 : .35)) __goreDecal(S, e.x + dx * 4, e.y + 3 + dy * 3, "gore-s" + (Math.random() * 3 | 0), pick(), (.45 + Math.random() * .35) * sz, .85);
  }
}
function __goreDeath(S, e, boss) {
  const lv = __goreLvl(S); if (!lv || !e || !S.add) return;
  const mat = __GORE_MAT(e.typeKey || e.data_?.key); if (mat === "spirit") return;
  __goreTex(S);
  const C = __GORE_COL[mat] || __GORE_COL.flesh, pick = () => C[Math.random() * C.length | 0];
  const x = e.x, y = e.y, h = (e.displayHeight || 24) * .45, big = boss ? 2.2 : Math.max(.8, Math.min(1.6, (e.displayHeight || 24) / 26));
  const solid = mat === "bone" || mat === "stone";
  if (!solid) {
    try { S.effects?.burstTinted?.(x, y - h * .5, C[0], lv >= 2 ? 26 : 12); S.effects?.burstTinted?.(x, y - h * .3, C[2] || C[0], lv >= 2 ? 14 : 6) } catch (er) {}
    S.time.delayedCall(150, () => __goreDecal(S, x, y + 3, "gore-s3", pick(), (lv >= 2 ? 1.15 : .8) * big, .94, 900));
    const ns = lv >= 2 ? 5 : 2;
    for (let i = 0; i < ns; i++) S.time.delayedCall(200 + i * 40, () => { const a = Math.random() * 6.283, d = (10 + Math.random() * 14) * big;
      __goreDecal(S, x + Math.cos(a) * d, y + 3 + Math.sin(a) * d * .6, "gore-s" + (Math.random() * 3 | 0), pick(), (.45 + Math.random() * .35) * big, .88, 500) });
    const nj = lv >= 2 ? 4 : 1;
    for (let i = 0; i < nj; i++) S.time.delayedCall(120 + i * 30, () => { const a = Math.random() * 6.283, d = 12 * big;
      const j = __goreDecal(S, x + Math.cos(a) * d, y + 3 + Math.sin(a) * d * .6, "gore-j" + (Math.random() * 3 | 0), pick(), (.7 + Math.random() * .4) * big, .9);
      j && j.setAngle(a * 180 / Math.PI).setOrigin(.18, .5) });
  }
  const n = (lv >= 2 ? 24 : 9) + (boss ? 16 : 0);
  for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, sp = 50 + Math.random() * 110;
    __goreFly(S, x, y, h, Math.cos(a) * sp, Math.sin(a) * sp * .7, "gore-px", pick(),
      solid ? null : (px, py) => Math.random() < .6 && __goreDecal(S, px, py, Math.random() < .5 ? "gore-d0" : "gore-d1", pick(), .9 + Math.random() * .7, .85)) }
  if (lv >= 2) {   // pedaços: carne/ossos que voam e ficam no chão
    const keys = mat === "bone" ? ["gore-b0", "gore-b1", "gore-b0"] : mat === "stone" ? ["gore-px", "gore-px"] : mat === "plant" ? ["gore-c1"] : ["gore-c0", "gore-c1", "gore-c0"];
    const tint = mat === "stone" ? C[0] : mat === "plant" ? 0x5a4a20 : mat === "ichor" ? 0x2a0a32 : null;
    const k = (boss ? 9 : 4) + (Math.random() * 3 | 0);
    for (let i = 0; i < k; i++) { const a = Math.random() * 6.283, sp = 40 + Math.random() * 80, key = keys[i % keys.length];
      __goreFly(S, x, y, h, Math.cos(a) * sp, Math.sin(a) * sp * .7, key, tint, (px, py) => { const d = __goreDecal(S, px, py, key, tint ?? 0xffffff, mat === "stone" ? 2 : 1, 1); d && !solid && Math.random() < .7 && __goreDecal(S, px + 1, py + 1, "gore-d0", pick(), 1.2, .8) }, mat === "stone" ? 2 : 1) }
  }
}
// rastro do inimigo ferido (Pesado)
function __goreTrail(S) {
  if (__goreLvl(S) < 2 || !S.enemies) return;
  const L = S.enemies.getChildren?.() || []; let n = 0;
  for (const e of L) { if (n > 6) break; if (!e.active || e.dead || !e.maxHp || e.hp / e.maxHp > .5) continue;
    const mat = __GORE_MAT(e.typeKey || e.data_?.key); if (mat !== "flesh" && mat !== "plant" && mat !== "ichor") continue;
    const p = e.__gTr || (e.__gTr = { x: e.x, y: e.y }); if (Math.hypot(e.x - p.x, e.y - p.y) < 14) continue; p.x = e.x; p.y = e.y; n++;
    __goreTex(S); const C = __GORE_COL[mat]; __goreDecal(S, e.x + (Math.random() - .5) * 4, e.y + 2, Math.random() < .5 ? "gore-d0" : "gore-d1", C[Math.random() * C.length | 0], .9 + Math.random() * .5, .8) }
}
{ const TD = lh.prototype.takeDamage; lh.prototype.takeDamage = function (i, t, e) { const alive = !this.dead; const r = TD.apply(this, arguments);
    try { if (alive && this.scene) { __goreHit(this.scene, this, i, t, !1); this.dead && __goreDeath(this.scene, this, !1) } } catch (err) {} return r } }
{ const TD = hh.prototype.takeDamage; hh.prototype.takeDamage = function (i, t, e, d) { const alive = !this.dead; const r = TD.apply(this, arguments);
    try { if (alive && this.scene && (this.scene.__gBT | 0) < this.scene.time.now) { this.scene.__gBT = this.scene.time.now + 90; __goreHit(this.scene, this, i, t, !0) } if (alive && this.dead && this.scene) __goreDeath(this.scene, this, !0) } catch (err) {} return r } }
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments); const S = this; S.__goreD = []; S.__goreF = 0;
    let acc = 0; const U = (t, dt) => { acc += dt; if (acc < 250) return; acc = 0; try { __goreTrail(S) } catch (e) {} };
    S.events.on("update", U); S.events.once("shutdown", () => { S.events.off("update", U); S.__goreD = [] }); return r } }
