/* ══ p216.339: a fase Cidade das Engrenagens foi retirada ══════════════════════════════════════════════════════════
   Quem salvou dentro dela volta para o começo da floresta (o bundle troca o levelId e marca this.__egVolta).
   O Golem de Ferro continua como chefe do Modo Infinito (patch_golem_ferro.py). */
{const C0 = Sd.prototype.create; Sd.prototype.create = function (...a) { const r = C0.apply(this, a);
  try { const S = this; if (S.__egVolta) { const sp = S.level?.playerSpawn;
    if (sp && S.player) { const x = sp.col * 32 + 16, y = sp.row * 32 + 16; S.player.setPosition(x, y); S.player.body?.reset?.(x, y); S.cameras.main.centerOn(x, y) }
    S.time.delayedCall(800, () => { S.requestSave?.(50) }) } } catch (e) { console.warn("[volta da fase retirada]", e) }
  return r }}
