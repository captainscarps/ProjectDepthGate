/* ══ p216.218: Rainha Necromante, invocações com resistência e cemitério só de esqueletos ══════════════════════════════
   • Resistência a tipo de dano: um inimigo com data_.resist = { physical: x, magical: y } recebe o dano multiplicado
     por x (golpes físicos: armas, flechas, habilidades "physical" ou sem tipo) ou por y (magia: "magical"). Ao resistir,
     mostra "RESISTE" (no máximo a cada 0,7 s por inimigo).
   • Sombra Invocada (NECRO_SHADE): resiste a dano físico (recebe 25%). Golem de Ossos (BONE_GOLEM, invocado pela Rainha
     na fase 2 e no máximo um por vez): resiste a magia (recebe 25%).
   • Inimigos do cemitério (gw-*: zumbi, coveiro, sudário, espantalho, múmia, bruxa, lobisomem, abominação, vampiro) saíram
     do jogo e as folhas foram apagadas; a Floresta da Cripta, o cemitério do Infinito e as invocações da Bruxa usam
     esqueletos variados. A folha da bruxa (gw-witch-v2) fica: é a base da Velha (gw-crone2). */
try { for (const k of ["GW_ZOMBIE", "GW_SKELETON_GRAVEDIGGER", "GW_SHEET_GHOST", "GW_PUMPKIN_SCARECROW", "GW_MUMMY", "GW_WITCH", "GW_WEREWOLF", "GW_STITCHE_BRUTE", "GW_VAMPIRE"]) delete ee[k] } catch (e) {}
try { ee.NECRO_SHADE && (ee.NECRO_SHADE.resist = { physical: .25, magical: 1 }) } catch (e) {}
{ const A0 = Uh.prototype.apply; Uh.prototype.apply = function (o) {
    try { const t = o?.target, R = t && t !== this.scene.player && t.data_?.resist;
      if (R && o.amount > 0) { const mag = o.type === "magical", m = mag ? (R.magical ?? 1) : (R.physical ?? 1);
        if (m !== 1) { o = { ...o, amount: Math.max(.1, Math.round(o.amount * m * 10) / 10) };
          const now = this.scene.time.now; if (m < 1 && !(t.__resT > now)) { t.__resT = now + 700;
            this.scene.effects?.floatText?.(t.x, t.y - (t.displayHeight || 30) * .55, mag ? "RESISTE À MAGIA" : "RESISTE A GOLPES", mag ? "#b79bff" : "#c9c9c9", 9) } } } } catch (e) {}
    return A0.call(this, o) } }
// invocações da Rainha: sombras sempre; na fase 2, a 2ª invocação de cada leva vira um Golem de Ossos (no máximo 1 vivo)
window.__queenSummonTy = function (S, b, k) {
  try { if (!ee.BONE_GOLEM || k !== 1 || b.hp / b.maxHp >= .5) return "NECRO_SHADE";
    const g = (S.enemies?.getChildren?.() ?? []).some(e => e.__summon && e.active && !e.dead && e.typeKey === "BONE_GOLEM");
    return g ? "NECRO_SHADE" : "BONE_GOLEM" } catch (e) { return "NECRO_SHADE" } };
