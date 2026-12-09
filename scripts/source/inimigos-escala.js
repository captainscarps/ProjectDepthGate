/* ══ p216.243: inimigo não "pula" de tamanho ao atacar ═══════════════════════════════════════════════════════════════
   Alguns golpes (estocada do Lanceiro Esquelético, investidas e outros) fazem um "achatamento" rápido do desenho com
   escala ABSOLUTA (ex.: scaleX 1,12 / scaleY 0,9). Isso foi escrito para as folhas antigas, mostradas em escala 1; as
   folhas novas (128 px) são mostradas reduzidas (≈0,3–0,5), então o inimigo ficava 2–3× maior por um instante.
   Aqui, toda animação de escala aplicada a um inimigo/chefe/invocação com escala-base diferente de 1 passa a ser
   relativa à escala-base dele (1,12 → 1,12 × base). Animações que já são relativas não mudam.
   • O golpe de "pancada no chão" (Orc Bruto, Yeti, Estátua Revivida, Cavaleiro Dragão…) terminava com setScale(1):
     depois do primeiro golpe o inimigo ficava do tamanho da folha inteira (até 1,5× maior) para sempre. setScale(1)
     num inimigo de escala-base diferente agora volta para a escala-base. */
/* p216.293: a escala-base da Elyndra transformada (GUARDIAN_FALLEN) vem da tabela dela (data_.scale), não do tamanho
   em que ela estava na primeira animação. Ela surge crescendo a partir de 35%: a base era guardada nesse instante (≈0,29)
   e, na troca de fase, o "voltar ao tamanho normal" (0,82) e o crescimento da fase 2 eram multiplicados por 0,29 —
   ela ficava minúscula. (Só ela: outros chefes podem ser mostrados numa escala diferente da tabela.) */
function __bsBase(o) {
  const d = o instanceof hh && o.typeKey === "GUARDIAN_FALLEN" && typeof o.data_?.scale === "number" ? o.data_.scale : 0;
  return d > 0 ? [d, d] : [Math.abs(o.scaleX), Math.abs(o.scaleY)];
}
{ const TM = j.Tweens.TweenManager.prototype, A0 = TM.add;
  const rel = (o) => o && o !== o.scene?.player && o.data_ && (o instanceof lh || o instanceof oh || o instanceof hh || o instanceof Wh || o.isBoss);
  TM.add = function (cfg) {
    try { const t = cfg?.targets, o = Array.isArray(t) ? (t.length === 1 ? t[0] : null) : t;
      if (rel(o)) { const bs = o.__bs ?? (o.__bs = __bsBase(o));
        if (Math.abs(bs[0] - 1) > .15 || Math.abs(bs[1] - 1) > .15) {
          const fix = (v, b) => typeof v === "number" && v > .6 && v < 1.6 && Math.abs(v / b - 1) > .4 ? v * b : v;
          if ("scaleX" in cfg) cfg.scaleX = fix(cfg.scaleX, bs[0]); if ("scaleY" in cfg) cfg.scaleY = fix(cfg.scaleY, bs[1]);
          if ("scale" in cfg && typeof cfg.scale === "number") { const v = fix(cfg.scale, bs[1]); if (v !== cfg.scale) { cfg.scaleX = cfg.scale * bs[0]; cfg.scaleY = v; delete cfg.scale } } } } } catch (e) {}
    return A0.apply(this, arguments) } }
{ const SE = Sd.prototype.spawnEnemy; Sd.prototype.spawnEnemy = function () { const n = SE.apply(this, arguments);
    try { n && !n.__bs && (n.__bs = [Math.abs(n.scaleX), Math.abs(n.scaleY)]) } catch (e) {} return n } }
for (const C of [lh, oh, hh, Wh]) { const S0 = C.prototype.setScale;
  C.prototype.setScale = function (x, y) { const b = this.__bs;
    if (b && x === 1 && (y === undefined || y === 1) && (Math.abs(b[0] - 1) > .15 || Math.abs(b[1] - 1) > .15)) return S0.call(this, b[0], b[1]);
    return S0.apply(this, arguments) } }
try { window.__dbgTab && (window.__dbgTab.ee = ee, window.__dbgTab.hh = hh) } catch (e) {}   // testes (scripts/qa): tabela de inimigos
