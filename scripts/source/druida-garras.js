/* p216.360 — Formas do Druida atacam com o corpo do animal, não com a arma.
   Antes o golpe da forma (corpo a corpo) ainda tirava o dano do MÁGICO da arma/cajado (+ status da arma). Agora cada forma
   tem o próprio ataque físico, com a força de cada bicho:
     base da fera = dano físico do herói (sem o da arma) + 1,5 × o poder natural do Druida no nível (sem o da arma)
     urso    : ×1,8 · golpe mais lento (×1,35 de intervalo) e golpe mais largo — o mais forte e o mais resistente
     javali  : ×1,0 · TODO golpe é crítico (100%)
     pantera : ×1,0 · ataque comum, mantém a velocidade (+ esquiva e crítico da forma)
     tigre   : ×1,5 · lobisomem: ×0,85 (como já descrito nas habilidades)
   O golpe da forma não aplica o status da arma. window.__noBeastAtk=1 volta ao comportamento antigo. */
{
  const L3 = (a, b, c) => { try { return __L3(a, b, c) } catch (e) { return a } };
  const PROF = { urso: { m: 1.8, cd: 1.35, key: "__urso" }, javali: { m: 1, crit: 1, key: "__fera" }, pantera: { m: 1, key: "__fera" },
                 tigre: { m: 1.5, key: "__fera" }, lobisomem: { m: .85, key: "__fera" } };
  const formKey = (S) => !S?.__form ? null : S.__etBearOn ? "urso" : S.__form.type;
  const prof = (S) => { if (window.__noBeastAtk || S?.classDef?.id !== "DRUID") return null; const k = formKey(S); return k ? PROF[k] || { m: 1, key: "__fera" } : null };

  oe.__urso = { ...oe.__fera, anim: { windupMs: 130, hitMs: 90, recoveryMs: 150 }, sound: "sfx-sword-swing" };
  oa.__urso = { range: 62, angle: 175 };

  /* escolhe o golpe do animal (o urso tem o seu, mais largo) */
  { const G1 = dh.prototype.getWeaponKey; dh.prototype.getWeaponKey = function () {
      try { const p = prof(this.scene); if (p) return p.key } catch (e) {}
      return G1.apply(this, arguments) } }
  /* sem status da arma (queimar, lentidão…) no golpe da fera */
  { const W1 = dh.prototype.getWeaponStatus; dh.prototype.getWeaponStatus = function () {
      try { if (prof(this.scene)) return null } catch (e) {}
      return W1.apply(this, arguments) } }
  /* durante o golpe, o dano vem do corpo do animal */
  { const D1 = dh.prototype.deliverAttack; dh.prototype.deliverAttack = function () {
      const S = this.scene, p = (() => { try { return prof(S) } catch (e) { return null } })();
      if (!p || !S.stats) return D1.apply(this, arguments);
      const st = S.stats, own = Object.getOwnPropertyDescriptor(st, "rollDamage");
      st.rollDamage = function () {
        const t = st.total, w = S.inventory?.equipment?.weapon?.stats || {};
        let nat = 0; try { nat = Js(S.classDef, st.level).magicDamage } catch (e) {}
        const base = Math.max(1, (t.damage ?? 0) - (w.damage ?? 0)) + nat * 1.5;
        const crit = p.crit ? !0 : Math.random() * 100 < (t.critChance ?? 0);
        return { amount: Math.max(1, Math.round(base * p.m * (crit ? (t.critMult ?? 1.5) : 1))), crit } };
      try { return D1.apply(this, arguments) } finally { own ? Object.defineProperty(st, "rollDamage", own) : delete st.rollDamage } } }
  /* urso: golpe pesado, mais lento */
  { const T1 = dh.prototype.tryAttack; dh.prototype.tryAttack = function () {
      const c0 = this.cooldown, r = T1.apply(this, arguments);
      try { const p = prof(this.scene); p?.cd && c0 <= 0 && this.cooldown > 0 && (this.cooldown *= p.cd) } catch (e) {}
      return r } }

  /* textos das habilidades (o javali não dá mais +80% de dano: o golpe é normal e sempre crítico) */
  try {
    Ye.JAVALI_FORM.damageMult = 1;
    const T = {
      JAVALI_FORM: [["Forma de Javali", "Vira javali selvagem por 5s: golpe de presas normal, mas todo golpe é crítico (100%), e +4 de defesa. Recarrega 10s depois de voltar."],
                    ["Boar Form", "Become a wild boar for 5s: normal tusk strikes, but every hit is a critical (100%), and +4 defense. Recharges 10s after returning."],
                    ["Forma de Jabalí", "Te conviertes en jabalí salvaje durante 5s: golpes normales de colmillo, pero todos son críticos (100%), y +4 de defensa. Recarga 10s después de volver."]],
      LOBISOMEM_FORM: [["Forma de Lobisomem", "Vira lobisomem por 5s: +60% de velocidade e 35% de chance de esquivar. Golpes de garra 15% mais fracos. Recarrega 10s depois de voltar."],
                       ["Werewolf Form", "Become a werewolf for 5s: +60% speed and 35% dodge chance. Claw strikes 15% weaker. Recharges 10s after returning."],
                       ["Forma de Hombre Lobo", "Te conviertes en hombre lobo durante 5s: +60% de velocidad y 35% de esquiva. Zarpazos un 15% más débiles. Recarga 10s después de volver."]],
      PANTERA_FORM: [["Forma de Pantera Negra", "Vira pantera-negra por 6s: +45% de velocidade, 30% de chance de esquivar e +25% de crítico, com ataque comum. Recarrega 10s depois de voltar."],
                     ["Black Panther Form", "Become a black panther for 6s: +45% speed, 30% dodge chance and +25% crit, with a normal attack. Recharges 10s after returning."],
                     ["Forma de Pantera Negra", "Te conviertes en pantera negra durante 6s: +45% de velocidad, 30% de esquiva y +25% de crítico, con ataque normal. Recarga 10s después de volver."]],
    };
    for (const [id, a] of Object.entries(T)) { if (!Ye[id]) continue; Ye[id].desc = a[0][1]; try { _s[`abn.${id}`] = a[1][0]; _s[`abd.${id}`] = a[1][1]; Io[`abn.${id}`] = a[2][0]; Io[`abd.${id}`] = a[2][1] } catch (e) {} }
  } catch (e) {}
}
