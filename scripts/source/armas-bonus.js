/* ══ p216.388: bônus prometidos pelas armas do Ferreiro ═══════════════════════════════════════════════════════════════
   Vida, velocidade, esquiva, alcance e recarga dessas armas estavam gravados com nomes que a conta do herói não lia (maxHpAdd, speedAdd…):
   apareciam na descrição e não valiam nada. A recarga do Cetro (0,2) era arredondada para 1 e cortava 50%.
   • Esses bônus valem agora o número exato da descrição, sem o 3x das peças únicas. Dano, defesa, crítico, poder mágico e mana não mudam.
   • A loja mostra o valor real (3x) do que é multiplicado. Cada peça forjada ainda varia um pouco (de -15% a +20%).
   Nas armas do Arsenal, o alcance já faz parte do tiro ou do golpe de cada uma; aqui só o Arco Estelar recebe os 40.
   As peças são refeitas a partir do código e da semente, então as que o jogador já tem também são corrigidas. */
const __AB_MUDOS = { maxHpAdd: "maxHp", speedAdd: "speed" };
try {
  const U0 = __itemUnique;
  __itemUnique = function (it) {
    const r = U0.apply(this, arguments), b = r && r.type === "weapon" && Xt[r.id]?.uniqueForge && Xt[r.id].stats, t = r?.stats; if (!b || r.__ab) return r;
    Object.defineProperty(r, "__ab", { value: 1 });   // não enumerável: uma vez por peça
    for (const [a, k] of Object.entries(__AB_MUDOS)) if (b[a]) { delete t[a]; t[k] = (t[k] || 0) + b[a] }
    if (b.dodgeChance) t.dodgeChance = b.dodgeChance;
    if (b.cooldownReduction) { delete t.cooldownReduction; t.recarga = Math.round(b.cooldownReduction * 100) }
    if (b.attackRangeAdd) { if (window.__ARS?.[r.id]) delete t.attackRangeAdd; else t.attackRangeAdd = b.attackRangeAdd }
    return r;
  };
  /* recarga em porcentagem → fração que as habilidades usam (teto de 50%, como sempre) */
  const R0 = Eh.prototype.recompute;
  Eh.prototype.recompute = function () { const r = R0.apply(this, arguments), t = this.total; if (t?.recarga && !t.__rec) { t.cooldownReduction = Math.min(.5, (t.cooldownReduction || 0) + t.recarga / 100); t.__rec = 1 } return r };
  /* esquiva: chance de não levar o golpe, com um instante de proteção para o mesmo contato não sortear de novo a cada quadro */
  const D0 = oh.prototype.takeDamage;
  oh.prototype.takeDamage = function () {
    const d = this.scene?.stats?.total?.dodgeChance || 0;
    if (d > 0 && !this.dead && !(this.invuln > 0) && !(this.__shieldT > 0) && Math.random() * 100 < d) { this.__contactHit = !1; this.invuln = .35; this.scene.effects?.floatText?.(this.x, this.y - 18, W("g.dodge"), "#9a7fd0"); return !1 }
    return D0.apply(this, arguments);
  };
  /* alcance: soma na distância da flecha do ataque básico */
  const A0 = dh.prototype.deliverAttack;
  dh.prototype.deliverAttack = function () {
    const P = this.scene?.projectiles, n = this.scene?.stats?.total?.attackRangeAdd || 0; if (!P || !(n > 0)) return A0.apply(this, arguments);
    const own = Object.hasOwn(P, "spawn"), s0 = P.spawn; P.spawn = function (o) { return s0.call(this, o && !o.hostile ? { ...o, maxDist: (o.maxDist || 0) + n } : o) };
    try { return A0.apply(this, arguments) } finally { if (own) P.spawn = s0; else delete P.spawn }
  };
  /* nomes nos quadros de atributos */
  Object.assign(Un, { "st.dodge": "Esquiva%", "st.rec": "Recarga mais rápida%", "st.range": "Alcance" }); for (const T of Object.values(Rs)) T !== Un && Object.assign(T, { "st.dodge": "Dodge%", "st.rec": "Faster cooldown%", "st.range": "Range" });
  for (const T of [ni, Aa]) Object.assign(T, { dodgeChance: "st.dodge", recarga: "st.rec", attackRangeAdd: "st.range" });
  /* texto da loja: multiplica por 3 só o que a peça multiplica */
  window.__abTxt = (id, s) => { const w = Xt[id]?.type === "weapon", m = bt.LEGENDARY.mult; return String(s).split(" · ").map(p => w && /VIDA|HEALTH|\bVEL\b|SPEED|ESQUIVA|DODGE|ALCANCE|RANGE/.test(p) ? p : p.replace(/^\+(\d+)/, (_0, n) => "+" + Math.round(n * m))).join(" · ") };
} catch (e) { console.warn("[bônus das armas]", e) }
