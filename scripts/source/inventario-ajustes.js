/* ══ Inventário e cartões de save (p216.321) ═══════════════════════════════════════════════════════════════════════
   • Vaga de escudo some para quem não usa escudo (só o Guerreiro usa; Ee() decide — vale para todos os heróis).
   • O herói aparece de frente na mochila e no cartão do espaço salvo (quadro parado da folha de direções), em vez de
     de lado. Heróis sem folha de direções continuam como estavam. */
const __iaShield = c => { try { return !!Ee(c, { type: "shield", slot: "offhand", id: "wooden_shield" }) } catch (e) { return !0 } };
{const R0 = Cd.prototype.refresh; Cd.prototype.refresh = function () {
  let H = new Set;   // espaços que a classe não usa: escudo (quem não usa escudo) e armadura (Capitão Scarps, p216.327)
  try { const S = this.gs?.(), c = S?.classDef?.id;
    if (c && !__iaShield(c)) H.add("offhand");
    if (c) { let ok = !0; try { ok = !!Ee(c, { type: "armor", slot: "armor", id: "leather_armor" }) } catch (e) {} ok || H.add("armor") }
    for (const o of this.equipUi || []) { if (o.slotName !== "offhand" && o.slotName !== "armor") continue; const hide = H.has(o.slotName);
      o.__x0 ??= o.pos.x; o.pos.x = hide ? -9999 : o.__x0;
      hide && o.lab?.setVisible(!1); hide ? o.zone?.disableInteractive?.() : o.__x0 !== o.pos.x || o.zone?.setInteractive?.() } } catch (e) {}   /* p216.330: não força o rótulo visível (aparecia nas outras abas) */
  const r = R0.apply(this, arguments);
  try { if (H.size) for (const o of this.equipUi || []) if (H.has(o.slotName)) { o.icon?.setVisible(!1); o.lab?.setVisible(!1) } } catch (e) {}
  return r }}
/* de frente na mochila: a regra das direções (hero-dirs.js) desenha o quadro parado da linha 0 quando __hd está marcado */
{const E0 = Cd.prototype.ensurePreview; Cd.prototype.ensurePreview = function () {
  const r = E0.apply(this, arguments);
  try { const V = this.preview; V && !V.__hd && (V.__hd = { row: 0, sg: 1 }) } catch (e) {}
  return r }}
/* de frente no cartão do save */
function __iaFront(sc, sp, tries = 0) {
  try { if (!sp?.active) return; const k = String(sp.texture?.key || ""); if (!/^mk4b-/.test(k) || /-dirs$/.test(k)) return;
    const d = __hdFall(sc.textures, k, "-dirs");
    if (!d) { tries < 12 && sc.time.delayedCall(250, () => __iaFront(sc, sp, tries + 1)); return }
    sp.anims.stop(); sp.setTexture(d, 0) } catch (e) {}
}
{const S0 = $o.prototype.showSaveSelect; $o.prototype.showSaveSelect = function () {
  const r = S0.apply(this, arguments);
  try { const walk = L => { for (const o of L || []) { o.list && walk(o.list); o.type === "Sprite" && /^mk4b-/.test(o.texture?.key || "") && __iaFront(this, o) } };
    walk(this.subPanel?.list) } catch (e) {}
  return r }}
/* ══ Paredes (p216.322) ══════════════════════════════════════════════════════════════════════════════════════════════
   O topo das paredes laterais (com chão à esquerda ou à direita) fica por cima dos personagens: o desenho do herói ou
   do inimigo, mais largo que o corpo, não entra mais "por cima" da parede. A borda pontilhada do topo das paredes
   (linha clara sem função) foi tirada das folhas walltop-*.png (scripts/limpar_walltop.py). */
function __iaWallTops(S) {
  try { for (const o of S.children.list) { if (o.type !== "Image" || !/^walltop-/.test(o.texture?.key || "")) continue;
    const f = +o.frame?.name; const c = Math.floor(o.x / 32), r = Math.floor(o.y / 32), D = S.dungeon;
    /* p216.412: se logo abaixo há a face de uma parede (que tem 2 blocos de altura e cobre este), o topo por cima virava um quadrado liso ao lado das portas */
    const face = D?.isWallTile?.(c, r + 1) && !D.isWallTile(c, r + 2);
    if (f & 10 && !face) o.setDepth(9e3); else if (face && o.depth === 9e3) o.setDepth(2) } } catch (e) {}
}
{const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments); try { __iaWallTops(this); this.time.delayedCall(50, () => __iaWallTops(this)) } catch (e) {} return r }}
