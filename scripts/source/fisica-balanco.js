/* ══ p216.230: física sem atravessar e dificuldade sempre no nível do herói ═══════════════════════════════════════════
   FÍSICA
   • 2º jogador (cooperativo), a 2ª chefe das lutas em dupla e as invocações do herói (cão, esqueletos, lobos…) agora
     batem nas portas fechadas como o herói e os inimigos (antes só paredes e objetos sólidos).
   • Palmeiras e bananeiras das Ilhas têm tronco sólido (newmaps/rib-meta.json: 5º campo de "front" = largura da base).
   DIFICULDADE
   • As fases principais já escalam pelo nível do herói e pelo poder do equipamento (__dgScale: vida, dano, velocidade).
   • Missões secundárias (Floresta da Cripta, Cabana da Bruxa, Kagoshima, navio das Sereias) usavam a escala
     antiga, só pelo nível e com teto baixo — ignoravam o equipamento e ficavam fáceis. Agora usam a mesma escala das
     fases principais, um pouco mais forte: inimigos +15% de vida e +10% de dano; chefes +25% de vida e +12% de dano.
   • Floresta de Eldervale (região inicial): se o herói voltar com nível 4 ou mais, os inimigos acompanham (75% da escala
     das fases principais) em vez de ficarem no nível 1.
   • Chefes de todas as fases da campanha: +15% de vida, +8% de dano e golpes 7% mais frequentes. */
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { const D = this.roomManager?.doorsGroup; this.player2 && D && this.physics.add.collider(this.player2, D) } catch (e) {}
    try {   // troncos sólidos dos objetos da frente do chão "assado" (5º campo = largura da base)
      const P = { forest: "frb", castle: "cab", bosque: "bqb", rio: "rib", morta: "mtb", temple: "dsb", vulcao: "vcb" }[this.level?.id], M = P && this.cache.json.get(P + "-meta"), G = this.dungeon?.solids;
      if (M?.front && G) for (const [x, y, t, s, bw] of M.front) { if (!bw) continue; const z = this.add.zone(x, y - 5, bw, 10); this.physics.add.existing(z, !0); G.add(z) } } catch (e) { console.warn("[troncos]", e) }
    return r } }
{ const PU = Wh.prototype.preUpdate; Wh.prototype.preUpdate = function () {
    if (!this.__dc) { this.__dc = 1; try { const D = this.scene?.roomManager?.doorsGroup; D && this.scene.physics.add.collider(this, D) } catch (e) {} }
    return PU.apply(this, arguments) } }
const __QUEST_LV = ["cripta", "bruxa", "kagoshima", "mata", "dunmere", "irkal", "severin"];
function __balKind(S) {
  if (!S || S.endlessRun?.() || S.isRift) return null;
  if (S.isNavio || __QUEST_LV.includes(S.levelId)) return "quest";
  if (S.levelId === "forest") return (S.stats?.level ?? 1) >= 4 ? "forest" : null;
  return __HUBD.includes(S.levelId) || S.levelId === "castle" ? "main" : null }
function __balOld(S, boss) {   // a escala que a versão de antes aplicou (para trocar pela nova sem somar as duas)
  return __HUBD.includes(S.levelId) || S.levelId === "castle" ? __dgScale(S, boss) : boss ? Dh(__stLvl(S) + 1, 0) : Lh(__stLvl(S), 0) }
{ const SE = Sd.prototype.spawnEnemy; Sd.prototype.spawnEnemy = function () { const n = SE.apply(this, arguments);
    try { const k = __balKind(this); if (!n || n.__bal || !k || k === "main") return n; n.__bal = 1;
      const a0 = __balOld(this, !1), a1 = __dgScale(this, !1), f = k === "quest" ? [1.15, 1.1] : [.75, .75];
      const fh = Math.max(1, a1.hpMultiplier * f[0] / a0.hpMultiplier), fd = Math.max(1, a1.damageMultiplier * f[1] / a0.damageMultiplier);
      n.maxHp = Math.round(n.maxHp * fh); n.hp = n.maxHp; if (n.damage != null) n.damage *= fd; n.dmgScale = (n.dmgScale ?? 1) * fd } catch (e) { console.warn("[balanço]", e) }
    return n } }
{ const SB = Sd.prototype.spawnBoss; Sd.prototype.spawnBoss = function () { const r = SB.apply(this, arguments);
    try { const D = this.roomManager?.doorsGroup; this.boss2 && D && !this.boss2.__dc && (this.boss2.__dc = 1, this.physics.add.collider(this.boss2, D)) } catch (e) {}
    try { const k = __balKind(this) || (!this.endlessRun?.() && !this.isRift ? "main" : null); if (!k) return r;
      for (const b of [this.boss, this.boss2]) { if (!b || b.__bal) continue; b.__bal = 1;
        let fh = 1.15, fd = 1.08;
        if (k === "quest") { const a0 = __balOld(this, !0), a1 = __dgScale(this, !0);
          fh = Math.max(1, a1.hpMultiplier * 1.25 / a0.hpMultiplier); fd = Math.max(1, a1.damageMultiplier * 1.12 / a0.damageMultiplier);
          b.damageTakenMult = Math.min(b.damageTakenMult ?? 1, a1.damageTakenMultiplier) }
        b.maxHp = Math.round(b.maxHp * fh); b.hp = b.maxHp; b.bossDamageMult = (b.bossDamageMult ?? 1) * fd;
        b.data_ = { ...b.data_, attackCooldownMs: (b.data_.attackCooldownMs ?? 1500) * .93 } } } catch (e) { console.warn("[balanço chefe]", e) }
    return r } }
window.__balDbg = (S) => { try { return { kind: __balKind(S), lvl: S.stats?.level, poder: Math.round(Qi(S.stats, S.inventory)), esperado: Math.round(Mh((S.stats?.level ?? 1) + 2)),
  inimigo: __dgScale(S, !1), chefe: __dgScale(S, !0) } } catch (e) { return String(e) } };
