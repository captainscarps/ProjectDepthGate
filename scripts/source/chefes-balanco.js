/* ══ p216.383: calibragem final dos chefes pelo poder REAL do herói (nível + itens) ═══════════════════════════════════
   As escalas anteriores (__dgScale, balanço, revisita, progressão…) se empilham e dependem de uma fórmula de "poder"
   aproximada: com itens fracos o chefe ficava impossível (golpes de 30%+ da vida, lutas de vários minutos) e com itens
   fortes virava passeio. Esta camada roda por ÚLTIMO, depois de todas, e mede o herói de verdade (dano, velocidade de
   ataque, crítico, vida e defesa) para puxar o chefe a uma meta de jogo:
     • duração da luta (herói esforçado): ~50–110 s, mais longa para chefes mais pesados;
     • cada golpe médio do chefe, já com a defesa do herói, tira de 7% a 20% da vida máxima (6–14 golpes para morrer).
   A correção é parcial (85% rumo à meta) e limitada, para preservar a personalidade de cada chefe e a progressão.
   Não mexe no modo Infinito (tem escala própria), nas fendas, nem nos chefes de 1º encontro / Guardião Caído. */
const __CB = { ttkMin: 50, ttkMax: 110, hitLo: .07, hitHi: .20, pull: .85, upt: .55 };
function __cbHero(S) {
  const t = S.stats?.total; if (!t) return null;
  const dm = Math.max(t.damage || 0, t.magicDamage || 0, 1), as = t.attackSpeed || 1, cc = Math.min(1, (t.critChance || 0) / 100), cm = t.critMult || 1.5;
  return { dps: dm * as / .35 * (1 + cc * (cm - 1)) * __CB.upt, hp: Math.max(1, S.player?.maxHp || t.maxHp || 1), def: t.defense || 0, lvl: S.stats?.level ?? 1 } }
function __cbAvgHit(b) {
  const A = b.data_?.attacks, v = A ? Object.values(A).map(a => a && typeof a.damage === "number" ? a.damage : null).filter(x => x > 0) : [];
  const base = v.length ? v.reduce((a, c) => a + c, 0) / v.length : (b.data_?.contactDamage ?? 2) * 1.5;
  return base * 1.1 }
function __cbBalance(S, b) {
  if (!b || b.__cb || b.dead) return; const h = __cbHero(S); if (!h) return; b.__cb = 1;
  const base = Yt?.[b.typeKey]?.maxHp ?? 100, taken = b.damageTakenMult ?? 1;
  // — vida: duração da luta
  const ttkT = Math.max(__CB.ttkMin, Math.min(__CB.ttkMax, 38 + base * .5)), hpT = h.dps * ttkT * taken;
  const lo = h.lvl < 6 ? .6 : .4, hi = h.lvl < 6 ? 1.6 : 2.5, cur = b.maxHp;
  let hp = Math.exp(__CB.pull * Math.log(Math.max(1, hpT)) + (1 - __CB.pull) * Math.log(cur));
  hp = Math.max(cur * lo, Math.min(cur * hi, hp));
  // — dano: fração da vida do herói por golpe médio
  const raw = __cbAvgHit(b) * (b.bossDamageMult ?? 1), mit = (r) => Math.max(r * .3, r - h.def * .35), frac = mit(raw) / h.hp;
  let tgt = frac < __CB.hitLo ? __CB.hitLo : frac > __CB.hitHi ? __CB.hitHi : frac, fm = 1;
  if (tgt !== frac) { const f = Math.exp(__CB.pull * Math.log(tgt / frac)); fm = Math.max(.1, Math.min(2.2, f)) }
  b.maxHp = Math.round(hp); b.hp = Math.min(b.hp ?? b.maxHp, b.maxHp) === b.hp && b.hp < cur ? Math.round(b.hp * hp / cur) : b.maxHp;
  b.bossDamageMult = (b.bossDamageMult ?? 1) * fm;
  b.__cbInfo = { ttkAntes: Math.round(cur / taken / h.dps), hpAntes: cur, hpDepois: b.maxHp, ttk: Math.round(b.maxHp / taken / h.dps), golpe: +(mit(raw * fm) / h.hp * 100).toFixed(1), golpeAntes: +(frac * 100).toFixed(1), fm: +fm.toFixed(2) };
  try { S.game.events.emit("boss:hp", b.hp, b.maxHp, b.phase || 1) } catch (e) {} }
{ const SB = Sd.prototype.spawnBoss; Sd.prototype.spawnBoss = function (key, x, y, d) { const r = SB.apply(this, arguments);
    try {
      if (this.endlessRun?.() || this.isRift || key === "GUARDIAN_FALLEN" || d?.encounter === "first") return r;
      for (const b of [this.boss, this.boss2]) __cbBalance(this, b) } catch (e) { console.warn("[balanço final]", e) }
    return r } }
window.__cbDbg = (S) => { try { return { heroi: __cbHero(S), chefe: S.boss?.__cbInfo } } catch (e) { return String(e) } };
