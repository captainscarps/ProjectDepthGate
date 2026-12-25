/* ══ Laser com animação de saída (p216.404) ═══════════════════════════════════════════════════════════════════════════
   __lsFire(S, o): o disparo SEMPRE nasce de um ponto do desenho (boca, fornalha…), em quatro tempos:
     carga (faíscas puxadas para a boca, clarão crescendo, mira fina) → trava da mira → feixe (clarão na boca, miolo animado, impacto) → apaga.
   o = { src: () => ({x, y}), alvo: () => ângulo, ms, trava (0–1), dur, len, w, k (tamanho), gira (rad/s seguindo o alvo), vivo, atirou, fim, dano(dir), depth }
   Folha: scripts/build_laser.py. Usado pela Caveira Mecânica (MOUTH_LASER) e pelo Golem de Ferro (FURNACE_LASER). */
{ const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments);
    try { const L = this.load, op = L.path; L.setPath(""); this.textures.exists("fx-laser") || L.spritesheet("fx-laser", "assets/pixel-art/fx/fx-laser.png", { frameWidth: 64, frameHeight: 48 }); L.setPath(op) } catch (e) {}
    return r } }
function __lsRay(S, x, y, a, len) { const c = Math.cos(a), s = Math.sin(a), R = S.__ic?.altos, D = S.dungeon; let d = 14;
  for (; d < len; d += 10) { const px = x + c * d, py = y + s * d; if (d > 26 && D?.isWallAtWorld?.(px, py)) break; let b = 0; if (R && d > 26) for (const q of R) if (px > q[0] && px < q[0] + q[2] && py > q[1] && py < q[1] + q[3]) { b = 1; break } if (b) break }
  return Math.min(d, len) }
function __lsFire(S, o) {
  if (!S.textures.exists("fx-laser")) return null;
  const k = o.k || .5, ADD = j.BlendModes.ADD, dep = () => (o.depth ? o.depth() : 5000), im = f => S.add.image(0, 0, "fx-laser", f).setVisible(!1), segs = [], g = S.add.graphics();
  const mz = im(6).setOrigin(20 / 64, .5), imp = im(12).setOrigin(40 / 64, .5), gl = S.add.image(0, 0, "light").setBlendMode(ADD).setTint(0xff9a40).setAlpha(0), gl2 = S.add.image(0, 0, "light").setBlendMode(ADD).setTint(0xff8a30).setAlpha(0);
  let t = 0, fase = 0, ang = o.alvo(), travou = 0, L = 0, pt = 0, hitT = 0, fora = !1;
  const limpa = () => { if (fora) return; fora = !0; S.events.off("update", U); S.events.off("shutdown", limpa); for (const q of [...segs, mz, imp, gl, gl2, g]) q.destroy(); };
  const dif = (a, b) => Math.atan2(Math.sin(a - b), Math.cos(a - b));
  const U = (_t, dt) => { try {
    if (S.uiOpen) return; if (!o.vivo()) return limpa(); dt = Math.min(dt, 50); t += dt; const p = o.src(), d = dep(), fr = (t / 48 | 0) % 6;
    if (fase === 0) { const u = Math.min(1, t / o.ms);
      if (u < (o.trava ?? .74)) ang = o.alvo(); else if (!travou) { travou = 1; o.travou?.(ang) }
      L = __lsRay(S, p.x, p.y, ang, o.len);
      mz.setVisible(!0).setFrame(6 + fr).setPosition(p.x, p.y).setRotation(ang).setScale(k * (.12 + .42 * u * u) * (1 + .12 * Math.sin(t * .05))).setDepth(d + 3); gl.setPosition(p.x, p.y).setScale(.12 + .3 * u).setAlpha((.25 + .6 * u) * (o.brilho ?? 1)).setDepth(d + 2);
      g.clear().setDepth(d + 1); const c = Math.cos(ang), s = Math.sin(ang); g.lineStyle(travou ? 1.5 : 1, travou ? 0xffe6a0 : 0xff7a3a, travou ? .85 : .16 + .3 * u); for (let q = 16 + (t * .06 % 12); q < L; q += 12) g.lineBetween(p.x + c * q, p.y + s * q, p.x + c * Math.min(L, q + (travou ? 9 : 5)), p.y + s * Math.min(L, q + (travou ? 9 : 5)));
      if ((pt -= dt) <= 0) { pt = 70 - 42 * u; const a = Math.random() * 6.283, R = (18 + Math.random() * 16) * (k / .5), z = 1 + Math.random() * 1.6, f = S.add.rectangle(p.x + Math.cos(a) * R, p.y + Math.sin(a) * R, z, z, Math.random() < .5 ? 0xffd070 : 0xff8a30).setBlendMode(ADD).setDepth(d + 2); S.tweens.add({ targets: f, x: p.x, y: p.y, duration: 230, ease: "Quad.easeIn", onComplete: () => f.destroy() }) }
      if (u >= 1) { fase = 1; t = 0; g.clear(); o.atirou?.(ang); S.cameraSys?.shake?.(o.treme || .002, 120) }
      return }
    const e = fase === 1 ? Math.min(1, t / 70) : Math.max(0, 1 - t / 130);
    if (fase === 1 && o.gira) { const q = dif(o.alvo(), ang), m = o.gira * dt / 1e3; ang += Math.max(-m, Math.min(m, q)) }
    L = __lsRay(S, p.x, p.y, ang, o.len) * (fase === 1 ? Math.min(1, t / 90) : 1); const c = Math.cos(ang), s = Math.sin(ang), W = 64 * k, n = Math.max(1, Math.ceil(L / W));
    while (segs.length < n) segs.push(im(0).setOrigin(0, .5));
    segs.forEach((q, i) => { const on = i < n; q.setVisible(on); if (!on) return; const l = Math.min(W, L - i * W); q.setFrame((fr + i) % 6 * 0 + fr).setPosition(p.x + c * i * W, p.y + s * i * W).setRotation(ang).setScale(k, k * e).setDepth(d + 2); q.setCrop(0, 0, Math.max(1, l / k), 48) });
    mz.setVisible(!0).setFrame(6 + fr).setPosition(p.x, p.y).setRotation(ang).setScale(k * 1.05 * e).setDepth(d + 3); imp.setVisible(L < o.len - 2 || fase === 1).setFrame(12 + fr).setPosition(p.x + c * L, p.y + s * L).setRotation(ang).setScale(k * .9 * e).setDepth(d + 4);
    gl.setPosition(p.x, p.y).setScale(.46 * Math.min(1.35, k / .5)).setAlpha(.9 * e * (o.brilho ?? 1)).setDepth(d + 1); gl2.setPosition(p.x + c * L, p.y + s * L).setScale(.4 * (k / .5)).setAlpha(.8 * e * (o.brilho ?? 1)).setDepth(d + 1);
    if (fase === 1) { const P = S.player; if (P && !P.dead && (hitT -= dt) <= 0 && L > 10 && S.damageSystem.rectHit(p.x + c * L / 2, p.y + s * L / 2, L, o.w, ang, P.x, P.y)) { hitT = o.gira ? 520 : 9e9; o.dano({ x: c, y: s }) }
      if (t >= o.dur) { fase = 2; t = 0; o.fim?.() } }
    else if (e <= 0) limpa();
  } catch (e) { console.warn("[laser]", e); limpa() } };
  S.events.on("update", U); S.events.once("shutdown", limpa); return { limpa };
}
/* ponto do desenho (px da folha) → mundo, respeitando espelho, origem e escala */
const __lsPt = (e, fx, fy) => ({ x: e.x + (e.flipX ? -1 : 1) * (fx - e.originX * e.width) * e.scaleX, y: e.y + (fy - e.originY * e.height) * e.scaleY });
const __lsSom = (S, n, x, v) => { try { const p = S.player; if (!p || Math.abs(p.x - x) < 420) __RM.play(S, n, v) } catch (e) {} };
/* inimigos: MOUTH_LASER (def.boca = [x, y] na folha) */
try { Ei.EXECUTORS.MOUTH_LASER = (c, i) => { const e = c.e, S = c.scene, P = S.player, [bx, by] = i.boca, tot = i.chargeMs + i.durMs + (i.recoverMs || 400);
    /* no máximo dois feixes ao mesmo tempo: dá para ler e desviar mesmo com um bando inteiro na sala */
    const agora = S.time.now; S.__lsV = (S.__lsV || []).filter(t => t > agora); if (S.__lsV.length >= 2) { c.state = "cast"; c.busyTimer = .3; return } S.__lsV.push(agora + i.chargeMs + i.durMs * .6);
    c.state = "cast"; c.busyTimer = tot / 1e3; e.setVelocity(0, 0); e.setFlipX(P.x < e.x); c.setPose("windup", i.chargeMs / 1e3 + .05); __lsSom(S, "ci-laser-carga", e.x, .4);
    const vivo = () => e.active && !e.dead && !!e.body && S.state === "playing";
    __lsFire(S, { src: () => __lsPt(e, bx, by), alvo: () => { const p = __lsPt(e, bx, by); e.setFlipX(P.x < e.x); return Math.atan2(P.y - 4 - p.y, P.x - p.x) }, ms: i.chargeMs, trava: .7, dur: i.durMs, len: i.len, w: i.width, k: i.k || .5, vivo, depth: () => e.depth,
      atirou: a => { c.setPose("strike", (i.durMs + 330) / 1e3); __lsSom(S, "ci-laser", e.x, .55); const v = 46; e.setVelocity(-Math.cos(a) * v, -Math.sin(a) * v); S.time.delayedCall(140, () => vivo() && e.setVelocity(0, 0)) },
      dano: dir => S.damageSystem.apply({ source: e, target: P, amount: c.attackDamage(i), dir, damageType: "magical", status: i.status ?? null }) }) };
  __BK_ATK.MOUTH_LASER = __L3("Laser pela boca", "Mouth laser", "Mouth laser") } catch (e) { console.warn("[laser] inimigos", e) }
/* os outros inimigos que atiram magia: a carga e o clarão também aparecem no ponto de onde o tiro sai */
try { const X = Ei.EXECUTORS, P0 = X.PROJECTILE; X.PROJECTILE = function (c, i, t) { const r = P0.apply(this, arguments);
    try { if (i.damageType === "magical") { const e = c.e, S = c.scene, ADD = j.BlendModes.ADD, col = i.tint ?? 0xffa050, g = S.add.image(e.x, e.y, "light").setBlendMode(ADD).setTint(col).setScale(.05).setAlpha(.2); let q = 0, f = 0;
        const U = (_t, dt) => { if (S.uiOpen) return; q += dt; if (!e.active || e.dead || q > i.castMs + 160) { S.events.off("update", U); g.destroy(); return } const p = S.player, a = Math.atan2(p.y - e.y, p.x - e.x), u = Math.min(1, q / i.castMs); g.setPosition(e.x + Math.cos(a) * 12, e.y + Math.sin(a) * 12).setDepth(e.depth + 1);
          if (u < 1) g.setScale(.05 + .2 * u).setAlpha(.2 + .6 * u); else { f || (f = 1, S.effects?.burstTinted?.(g.x, g.y, col, 7)); g.setScale(.36).setAlpha(Math.max(0, .9 - (q - i.castMs) / 180)) } };
        S.events.on("update", U); S.events.once("shutdown", () => S.events.off("update", U)) } } catch (e) {}
    return r } } catch (e) {}
/* chefe: Golem de Ferro — a grade do peito acende e solta um feixe que varre atrás do herói */
try { const G = Yt.IRON_GOLEM, H = hh.prototype, ST = H.startTelegraph; const poe = () => { const G = Yt.IRON_GOLEM; if (!G || G.__ls) return; G.__ls = 1; G.attacks = { ...G.attacks, FURNACE_LASER: { damage: 3, len: 430, width: 26, telegraphMs: 1050, durMs: 1150, recoverMs: 620, minDist: 70, maxDist: 460 } }; G.attackPools = { 1: ["SLAM", "CHARGE", "SHOCKWAVE", "FURNACE_LASER"], 2: ["SLAM", "CHARGE", "SHOCKWAVE", "FURNACE_LASER", "FURNACE_LASER"], 3: ["SLAM", "CHARGE", "SHOCKWAVE", "FURNACE_LASER"] } };
  poe(); const SB = Sd.prototype.spawnBoss; Sd.prototype.spawnBoss = function (k) { k === "IRON_GOLEM" && poe(); return SB.apply(this, arguments) };
  H.startTelegraph = function (i, t) { if (i !== "FURNACE_LASER") return ST.apply(this, arguments); const b = this, S = b.scene, P = S.player, e = b.data_.attacks[i], tok = b.__lsTok = (b.__lsTok || 0) + 1, vivo = () => !b.dead && b.active && b.__lsTok === tok && S.scene.isActive() && b.state_ !== "phase_transition";
    b.state_ = "telegraph"; b.currentAttack = i; b.setVelocity(0, 0); b.setFlipX(t.x < b.x); b.__dgAnim = "special"; __lsSom(S, "ci-laser-carga", b.x, .8); const src = () => __lsPt(b, 152, 143);
    const L = __lsFire(S, { src, alvo: () => { const p = src(); return Math.atan2(P.y - 4 - p.y, P.x - p.x) }, ms: e.telegraphMs, trava: .82, dur: e.durMs, len: e.len, w: e.width, k: .95, gira: .62, brilho: .5, treme: .005, vivo, depth: () => b.depth,
      atirou: () => { if (vivo()) { b.state_ = "attack"; __lsSom(S, "ci-laser", b.x, 1) } }, fim: () => { b.__dgAnim = null; vivo() && b.recover(e.recoverMs) }, dano: dir => b.hitPlayer(b.scaledDamage(e.damage), dir) });
    if (!L) { b.__dgAnim = null; b.recover(300); return }
    const w = S.time.addEvent({ delay: 200, loop: !0, callback: () => { if (!vivo()) { w.remove(); b.__lsTok === tok && (b.__dgAnim = null) } } }); S.time.delayedCall(e.telegraphMs + e.durMs + 200, () => w.remove()) };
} catch (e) { console.warn("[laser] golem", e) }
