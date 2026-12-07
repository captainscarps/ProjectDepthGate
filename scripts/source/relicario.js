/* ══ p216.259: Relicário Selado novo (santuário dos desafios) ═══════════════════════════════════════════════════════════
   O pedestal e a casca de cristal eram desenhados pelo código. Agora são do PixelLab (scripts/gerar_relicario.py →
   assets/pixel-art/puzzles/rl-base.png e rl-casca.png): pedestal de pedra antiga com runas, aro dourado e quatro
   encaixes na frente; casca de lascas de cristal em volta do orbe. As gemas dos selos ficam nos encaixes desenhados e o
   orbe flutua dentro da casca. Vale para os enigmas de todas as fases (level-puzzles.js e glacial-puzzles.js):
   aqui só se troca o desenho e as posições — colisão, selos e a quebra da casca continuam iguais. */
{ const P0 = Sd.prototype.preload; Sd.prototype.preload = function () { const r = P0.apply(this, arguments);
    try { const L = this.load, op = L.path; L.setPath("");
      for (const k of ["rl-base", "rl-casca"]) this.textures.exists(k) || L.image(k, `assets/pixel-art/puzzles/${k}.png`);
      for (const k of __PZN) this.textures.exists("pzn-" + k) || L.image("pzn-" + k, `assets/pixel-art/puzzles/pzn-${k}.png`);
      L.setPath(op) } catch (e) {}
    return r } }
/* p216.260: as outras peças dos desafios também (scripts/gerar_pecas_desafio.py → scripts/build_pecas_desafio.py →
   pzn-<textura>.png): braseiro, espelhos, pilares das runas, placa de pressão (solta/apertada), pedra de empurrar,
   tabuleta, poste e pedra de reiniciar. O desenho entra DENTRO da textura antiga (mesmo nome, tamanho novo), então todo
   o código dos enigmas — troca de estado, cores, colisão — continua igual. */
const __PZN = ["brazier", "mirror-a", "mirror-b", "stone", "plaque", "post", "reset", "plate", "plate-on", "pillar-0", "pillar-1", "pillar-2", "pillar-3"];
function __pznApply(S) {
  const T = S.textures; let n = 0;
  for (const k of __PZN) { const ok = "pz-" + k, nk = "pzn-" + k; if (!T.exists(ok) || !T.exists(nk)) continue;
    const t = T.get(ok); if (t.__pzn || !t.getContext) continue;
    const im = T.get(nk).getSourceImage(); t.setSize(im.width, im.height); const g = t.getContext(); g.clearRect(0, 0, im.width, im.height); g.drawImage(im, 0, 0); t.refresh(); t.__pzn = 1; n++ }
  if (n) for (const o of S.children.list) if (o.texture?.__pzn && o.setSizeToFrame) { o.setSizeToFrame(); o.updateDisplayOrigin?.() } }
const __RL_SC = .7, __RL_TOP = 52, __RL_GEM = [[-13.8, -30.8], [-4.9, -28.6], [4.9, -28.6], [13.8, -30.8]];
function __rlApply(S) {
  try { __pznApply(S) } catch (e) {}
  if (!S.textures.exists("rl-base")) return;
  const L = S.children.list;
  for (const b of L) { if (b.type !== "Image" || b.texture?.key !== "pz-relic" || b.__rl) continue; b.__rl = 1;
    const x = b.x, y = b.y, near = (k, dx, dy, r = 14) => L.filter(o => o.texture?.key === k && Math.abs(o.x - x - dx) < r && Math.abs(o.y - y - dy) < r);
    b.setTexture("rl-base").setOrigin(.5, 1).setScale(__RL_SC);
    for (const sh of near("pz-relic-ice", 0, -38)) { sh.setTexture("rl-casca").setOrigin(.5, 1).setScale(__RL_SC); sh.y = y - __RL_TOP + 4; sh.setAlpha(Math.min(sh.alpha, .9)) }
    const oy = y - __RL_TOP - 30;
    for (const o of [...near("pz-orb", 0, -66, 12), ...L.filter(o => o.type === "Image" && /light|glow/.test(o.texture?.key || "") && Math.abs(o.x - x) < 4 && Math.abs(o.y - (y - 66)) < 10 && o.depth < y + 1)]) {
      S.tweens.killTweensOf(o); o.y = oy; S.tweens.add({ targets: o, y: oy - 5, duration: 1300, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" }) }
    const gems = near("pz-gem", 0, -23, 24).sort((a, c) => a.x - c.x);
    gems.forEach((g, k) => { const p = __RL_GEM[k]; if (!p) return; const gx = x + p[0], gy = y + p[1];
      for (const o of L) if (o !== g && o.type === "Image" && Math.abs(o.x - g.x) < 1 && Math.abs(o.y - g.y) < 1) { o.x = gx; o.y = gy }   // brilho da gema
      g.x = gx; g.y = gy; g.setScale(.62) }) } }
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { for (const t of [0, 400, 1200, 2500, 5000]) this.time.delayedCall(t, () => __rlApply(this)) } catch (e) { console.warn("[relicário]", e) }
    return r } }
