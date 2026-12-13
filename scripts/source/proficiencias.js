/* ── p216.289: proficiências por classe e inimigos que acompanham a progressão ─────────────────────────────────────
   Cada golpe do herói é classificado como CORPO A CORPO, DISTÂNCIA, ÁREA, PET ou HABILIDADE e multiplicado pela
   proficiência da classe. O dano recebido também depende da classe (armadura do guerreiro, magos frágeis ao físico).
   - Guerreiro: corpo a corpo forte (+35%), distância fraca (−40%), recebe −25% de dano físico (além da resistência a contato que já tinha) e −15% do resto.
   - Samurai: corpo a corpo muito forte (+40%), mais crítico (chance 12→18%, multiplicador 1.8→2.1), cada golpe corpo a
     corpo deixa SANGRAMENTO; distância fraca (−40%); recebe −15% de dano físico.
   - Arqueiro: distância forte (+35%), corpo a corpo fraco (−45%).
   - Ladina / Assassino das Sombras: muito dano por segundo (+20%/+25% corpo a corpo, ataque mais rápido) e a esquiva
     (dash) corta quem estiver no caminho.
   - Mago / Necromante / Bruxo: dano em área massivo (+50% / +35% / +35%), corpo a corpo fraco (−40%), recebem +30% de
     dano físico.
   - Druida: área +30%; na forma humana recebe +25% de dano físico (na forma animal −20%).
   - Caçador: distância +25% e até +35% a mais quanto mais longe o alvo; com machado +35% em tudo; qualquer pet ou
     invocação causa 3× mais dano com ele.
   - Xamã: equilibrado.
   Inimigos: além da escala pelo nível e equipamento do herói (já existente), cada região mais adiante na campanha deixa
   os inimigos e chefes mais fortes (vida +7% e dano +5% por etapa). */
const __PF = {
  WARRIOR: { melee: 1.35, ranged: .6, aoe: 1, phys: .75, other: .85 },
  BERSERKER: { melee: 1.4, ranged: .6, aoe: 1, phys: .85, other: .95, bleed: 1 },
  ARCHER: { melee: .55, ranged: 1.35, aoe: 1, phys: 1, other: 1 },
  ROGUE: { melee: 1.2, ranged: .8, aoe: 1, phys: 1, other: 1, dash: 1 },
  SHADOW_ASSASSIN: { melee: 1.25, ranged: .8, aoe: 1, phys: 1, other: 1, dash: 1 },
  MAGE: { melee: .6, ranged: 1, aoe: 1.5, phys: 1.3, other: 1 },
  NECROMANCER: { melee: .6, ranged: 1, aoe: 1.35, phys: 1.3, other: 1 },
  WARLOCK: { melee: .6, ranged: 1, aoe: 1.35, phys: 1.3, other: 1 },
  DRUID: { melee: 1, ranged: 1, aoe: 1.3, phys: 1.25, other: 1 },
  HUNTER: { melee: .8, ranged: 1.25, aoe: 1, phys: 1, other: 1, pet: 3 },
  SHAMAN: { melee: 1, ranged: 1, aoe: 1, phys: 1, other: 1 }
};
// ajustes de atributos da classe (uma vez)
try { const B = pe.BERSERKER?.baseStats; B && !B.__pf && (B.__pf = 1, B.critChance = 18, B.critMult = 2.1);
  const R = pe.ROGUE?.baseStats; R && !R.__pf && (R.__pf = 1, R.attackSpeed = 1.55);
  const A = pe.SHADOW_ASSASSIN?.baseStats; A && !A.__pf && (A.__pf = 1, A.attackSpeed = 1.55) } catch (e) {}
function __pfCls(S) { return S?.classDef?.id || S?.player?.__cls || "WARRIOR" }
function __pfWeap(S) { try { return String(S.inventory?.equipment?.weapon?.id || S.inventory?.equipment?.weapon?.base || "") } catch (e) { return "" } }
window.__petMult = (S) => (__PF[__pfCls(S)]?.pet || 1);
function __pfAbKind(d) {
  const t = String(d?.type || ""), id = String(d?.id || "");
  if (d?.radius || /aoe|nova|meteor|quake|storm|rain|zone|field|circle/i.test(t + " " + id)) return "aoe";
  if (/melee|dash|backstab|slash|strike|whirl|bash|cleave|iai|giri|charge|spin/i.test(t + " " + id)) return "melee";
  if (/projectile|beam|orb|bolt|arrow|shot/i.test(t + " " + id)) return "ranged";
  return "ability" }
// contextos: dentro de uma habilidade, de um projétil, de um dash da ladina
{ const EX = Yh.prototype.execute; Yh.prototype.execute = function (d) { const S = this.scene, prev = S.__pfCtx; S.__pfCtx = __pfAbKind(d);
    try { return EX.apply(this, arguments) } finally { S.__pfCtx = prev } } }
{ const SP = Kh.prototype.spawn; Kh.prototype.spawn = function (o) { const p = SP.apply(this, arguments); try { p && !p.hostile && (p.__pfAb = this.scene.__pfCtx || null) } catch (e) {} return p } }
{ const IM = Kh.prototype.impact; Kh.prototype.impact = function (t, e) { const S = this.scene, prev = S.__pfProj; S.__pfProj = e; try { return IM.apply(this, arguments) } finally { S.__pfProj = prev } } }
{ const FO = Kh.prototype.falloffDamage; Kh.prototype.falloffDamage = function (e) { this.scene.__pfProjF = e; return FO.apply(this, arguments) } }   // flecha que atravessa: o apply vem logo depois
function __pfOut(S, kind, o, pj) {
  const c = __pfCls(S), P = __PF[c] || __PF.SHAMAN; let m = P[kind] ?? 1;
  if (c === "HUNTER") {
    if (/axe|machad/i.test(__pfWeap(S))) m *= 1.35;
    if (kind === "ranged" && pj) { const e = pj, f = Math.min(1, (e.traveled || 0) / Math.max(60, e.maxDist || 280)); m *= 1 + .35 * f } }
  if (c === "DRUID" && kind === "melee" && !S.__form) m *= .85;
  if (c === "BERSERKER" && o.critical) m *= 1.12;
  return m }
{ const A0 = Uh.prototype.apply; Uh.prototype.apply = function (o) {
    try { const S = this.scene, P = S.player, t = o?.target;
      if (t && P && t !== P && t !== S.player2 && !t.isDowned) {
        const src = o.source, pj = S.__pfProj || S.__pfProjF; S.__pfProjF = null; let kind = null;
        if (src === P || src === S.player2) kind = "melee";
        else if (src && (src instanceof Wh || src.isSummon || src.__pet)) kind = "pet";
        else if (!src) kind = S.__pfDash ? "melee" : pj ? (pj.__pfAb === "aoe" ? "aoe" : "ranged") : (S.__pfCtx || "aoe");
        if (kind && o.amount > 0) {
          const m = __pfOut(S, kind, o, pj); o = { ...o, amount: Math.max(1, Math.round(o.amount * m)) };
          if (kind === "melee" && __PF[__pfCls(S)]?.bleed && !t.dead) { const amt = o.amount; setTimeout(() => { try { !t.dead && S.statusFx?.apply(t, "BLEED", { duration: 3, power: Math.max(1, Math.round(amt * .55)) }) } catch (e) {} }, 0) }
        }
      } else if (t && (t === P || t === S.player2) && o.amount > 0) {
        const pf = __PF[__pfCls(S)] || __PF.SHAMAN, phys = !!(o.source && (o.source instanceof lh || o.source instanceof hh));
        let m = phys ? pf.phys : pf.other; if (__pfCls(S) === "DRUID" && S.__form && phys) m = .8;
        o = { ...o, amount: o.amount * m };
      }
    } catch (e) {}
    return A0.call(this, o) } }
// Ladina/Assassino: a esquiva corta quem estiver no caminho
{ const TD = Sd.prototype.tryDash; Sd.prototype.tryDash = function () { const r = TD.apply(this, arguments);
    try { const S = this; if (!r || !__PF[__pfCls(S)]?.dash) return r;
      const hit = new Set(); let left = .32; const U = (tt, dt) => { left -= dt / 1000; const P = S.player;
        if (left <= 0 || !P || P.dead) { S.events.off("update", U); return }
        for (const e of S.combat?.getTargets?.() || []) { if (hit.has(e) || e.dead) continue; if (Math.hypot(e.x - P.x, e.y - P.y) > 26) continue; hit.add(e);
          const { amount: a, crit: k } = S.stats.rollDamage(), n = Math.hypot(e.x - P.x, e.y - P.y) || 1;
          S.__pfDash = 1; try { S.damageSystem.apply({ target: e, amount: Math.round(a * 1.1), critical: k, dir: { x: (e.x - P.x) / n, y: (e.y - P.y) / n } }) } finally { S.__pfDash = 0 }
          try { S.effects.slash(e.x, e.y, Math.atan2(e.y - P.y, e.x - P.x), 14217983) } catch (er) {} } };
      S.events.on("update", U); S.events.once("shutdown", () => S.events.off("update", U)) } catch (e) {}
    return r } }
// inimigos mais fortes em cada região mais adiante da campanha (além da escala pelo nível do herói)
const __PROG = { forest: 0, catacombs: 1, cripta: 1.2, bosque: 1.5, bruxa: 1.5, ruins: 2, temple: 2.2, rio: 2.5, templo: 2.5, glacial: 3, morta: 3.5, vulcao: 4, engrenagem: 4.2, fortress: 4.5 };
function __progF(S) { if (!S || S.endlessRun?.() || S.isRift || S.level?.endless) return 0; return __PROG[S.levelId] ?? 0 }
{ const SE = Sd.prototype.spawnEnemy; Sd.prototype.spawnEnemy = function () { const n = SE.apply(this, arguments);
    try { const k = __progF(this); if (n && k > 0 && !n.__prog) { n.__prog = 1; n.maxHp = Math.round(n.maxHp * (1 + .07 * k)); n.hp = n.maxHp; n.damage != null && (n.damage *= 1 + .05 * k); n.dmgScale = (n.dmgScale ?? 1) * (1 + .05 * k) } } catch (e) {}
    return n } }
{ const SB = Sd.prototype.spawnBoss; Sd.prototype.spawnBoss = function () { const r = SB.apply(this, arguments);
    try { const k = __progF(this); if (k > 0) for (const b of [this.boss, this.boss2]) { if (!b || b.__prog) continue; b.__prog = 1;
      b.maxHp = Math.round(b.maxHp * (1 + .07 * k)); b.hp = b.maxHp; b.bossDamageMult = (b.bossDamageMult ?? 1) * (1 + .05 * k); this.game.events.emit("boss:hp", b.hp, b.maxHp, b.phase || 1) } } catch (e) {}
    return r } }
window.__pfDbg = (S) => ({ cls: __pfCls(S), arma: __pfWeap(S), prog: __progF(S), tabela: __PF[__pfCls(S)] });
