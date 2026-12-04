/* ══ p216.224: raio do Beholder Abissal ════════════════════════════════════════════════════════════════════════════════
   O Beholder tinha o ataque RAY na ficha (alcance 240), mas o jogo nunca o implementou: quando ele era escolhido, caía no
   ataque genérico de onda (com raio indefinido) e só o raio desenhado na animação — curto, preso ao quadro — aparecia.
   Agora: com o herói entre 90 px e o alcance, o Beholder prefere o raio (60%). Marca a faixa no chão durante o aviso e
   dispara um feixe vermelho do olho até o fim do alcance; quem estiver na faixa leva o dano. */
{ const ST0 = hh.prototype.startTelegraph;
  hh.prototype.startTelegraph = function (i, t) {
    try { const R = this.data_?.attacks?.RAY;
      if (R && t && !this.dead) { const dist = Math.hypot(t.x - this.x, t.y - this.y);
        if (i !== "RAY" && dist > 90 && dist <= R.range + 40 && Math.random() < .6) i = "RAY";
        if (i === "RAY") return __bhRay(this, R, t) } } catch (e) { console.warn("[beholder raio]", e) }
    return ST0.apply(this, arguments) } }
function __bhEye(b, s) { return { x: b.x + s.x * b.displayWidth * .18, y: b.y - b.displayHeight * .42 + s.y * b.displayWidth * .1 } }
function __bhRay(b, R, t) {
  const S = b.scene; b.state_ = "telegraph"; b.currentAttack = "RAY";
  S.audioRef?.play(R.sound ?? Ct.BOSS_ATTACK);
  const dx = t.x - b.x, dy = t.y - b.y, n = Math.hypot(dx, dy) || 1, s = { x: dx / n, y: dy / n }, rot = Math.atan2(s.y, s.x);
  b.setFlipX(s.x < 0); b.setVelocity?.(0, 0);
  const L = R.range * b.mult("radiusMult"), W = R.width, e0 = __bhEye(b, s);
  const cx = e0.x + s.x * L / 2, cy = b.y + s.y * L / 2;       // faixa no chão, na altura dos pés
  b.anims?.play?.(`${b.texture.key}-windup`, !0);
  // olho carregando
  const glow = S.add.image(e0.x, e0.y, "light").setBlendMode(j.BlendModes.ADD).setTint(0xff3030).setScale(.15).setAlpha(.9).setDepth(b.depth + 1);
  S.tweens.add({ targets: glow, scale: .55, duration: R.telegraphMs, ease: "Quad.easeIn" });
  b.telegraph = S.telegraphs.rect(cx, cy, L, W, rot, R.telegraphMs, 16722484, () => { glow.destroy(); __bhFire(b, R, s, rot, L, W, cx, cy) });
}
function __bhFire(b, R, s, rot, L, W, cx, cy) {
  if (b.dead || !b.active) return;
  const S = b.scene, e0 = __bhEye(b, s), ex = e0.x + s.x * L, ey = e0.y + s.y * L;
  b.anims?.play?.(`${b.texture.key}-strike`, !0);
  const g = S.add.graphics().setBlendMode(j.BlendModes.ADD).setDepth(9e3);
  const draw = (k) => { g.clear();
    g.lineStyle(W * .9 * k, 0xff1a1a, .35).lineBetween(e0.x, e0.y, ex, ey);
    g.lineStyle(W * .45 * k, 0xff4d4d, .8).lineBetween(e0.x, e0.y, ex, ey);
    g.lineStyle(Math.max(2, W * .14 * k), 0xfff0f0, 1).lineBetween(e0.x, e0.y, ex, ey);
    g.fillStyle(0xffd0d0, .9).fillCircle(e0.x, e0.y, W * .35 * k) };
  draw(1); const o = { k: 1 };
  S.tweens.add({ targets: o, k: 0, duration: 380, ease: "Quad.easeIn", onUpdate: () => draw(o.k), onComplete: () => g.destroy() });
  for (let q = 1; q <= 6; q++) S.effects?.burstTinted?.(e0.x + s.x * L * q / 6, b.y + s.y * L * q / 6, 16722484, 5);
  S.cameraSys?.shake?.(.006, 200);
  const p = S.player;
  if (p && !p.dead && S.damageSystem.rectHit(cx, cy, L, W, rot, p.x, p.y)) b.hitPlayer(b.scaledDamage(R.damage), s);
  b.recover(R.recoverMs);
}
