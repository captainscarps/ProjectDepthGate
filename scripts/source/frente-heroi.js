/* ══ p216.192: inimigos sempre de frente para o herói ═══════════════════════════════════════════════════════════════
   Antes cada inimigo virava pela direção em que andava: quem recuava (arqueiros, magos, fantasma), quem disparava
   para longe (cão, assassino) ou quem lançava parado depois de andar ficava de costas para o herói. Agora, depois de
   todos os updates do quadro (postupdate), todo inimigo que já notou o herói olha para ele — inclusive recuando.
   Só quem ainda não notou (parado ou patrulhando longe) continua virando pelo próprio passo.
   Chefes: olham para o herói quando estão parados no chão (preparando golpe, se recuperando); em investidas, voos
   e rasantes mantêm a própria direção. Todas as folhas do jogo olham para a direita (espelho = olhar à esquerda). */
const __FH_CALM = new Set(["idle", "patrol", "sit", "rest", "sleep", "dormant"]);
function __fhTick() {
  const S = this, P = S.player; if (!P || !P.active || P.dead) return;
  try {
    for (const e of S.enemies?.getChildren?.() || []) {
      if (!e.active || e.dead || !e.visible || e.__noFace) continue;
      const dx = P.x - e.x; if (Math.abs(dx) < 6) continue;
      const st = e.ai?.state, near = Math.hypot(dx, P.y - e.y) < 300;
      if (__FH_CALM.has(st) && !near) continue;
      e.setFlipX(dx < 0);
    }
    for (const b of [S.boss, S.boss2]) {
      if (!b || !b.active || b.dead || b.__dgLift || b.flying || b.__dgHold) continue;
      const v = b.body?.velocity, dx = P.x - b.x, calm = b.state_ === "telegraph" || b.state_ === "recover" || b.state_ === "idle";
      if (Math.abs(dx) < 8 || (!calm && v && Math.hypot(v.x, v.y) > 25)) continue;   // preparando/recuperando: sempre de frente (mesmo escorregando)
      if (b.state_ === "fleeing" || b.state_ === "dead" || b.state_ === "phase_transition") continue;
      b.setFlipX(dx < 0);
    }
  } catch (e) {}
}
{ const C0 = Sd.prototype.create;
  Sd.prototype.create = function () { const r = C0.apply(this, arguments); try { this.events.off("postupdate", __fhTick, this); this.events.on("postupdate", __fhTick, this) } catch (e) {} return r } }
