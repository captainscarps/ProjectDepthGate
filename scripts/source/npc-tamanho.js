/* ══ p216.244: NPCs no mesmo tamanho dos heróis ══════════════════════════════════════════════════════════════════════════
   Cada NPC de missão tinha uma escala chutada para o tamanho da folha dele, e as folhas têm molduras diferentes (o Bispo
   ocupa pouco do quadro de 128 px, a Freira quase todo o de 72 px…): uns ficavam bem maiores que o herói e a Guardiã.
   Agora a escala sai da altura VISÍVEL do desenho (pixels opacos do 1º quadro): adultos ≈ 46 px (altura da Guardiã e
   do herói), criança ≈ 34 px. Vale para todos os NPCs criados por __qNpc (Bispo, Freira, Menino, Carcereiro, Gaspar,
   Alline…) e para os moradores do Refúgio. */
const __NPC_H = { bispo: 47, freira: 45, menino: 34, carcereiro: 47, gaspar: 46, alline: 44, paje: 46 };
const __npcVis = {};
function __npcVisH(scene, key) {
  if (__npcVis[key] != null) return __npcVis[key];
  try { const f = scene.textures.getFrame(key, 0), c = document.createElement("canvas"); c.width = f.cutWidth; c.height = f.cutHeight;
    const x = c.getContext("2d"); x.drawImage(f.source.image, f.cutX, f.cutY, f.cutWidth, f.cutHeight, 0, 0, f.cutWidth, f.cutHeight);
    const d = x.getImageData(0, 0, c.width, c.height).data; let t = -1, b = -1;
    for (let y = 0; y < c.height; y++) { let any = !1; for (let i = 0; i < c.width; i++) if (d[(y * c.width + i) * 4 + 3] > 60) { any = !0; break } if (any) { t < 0 && (t = y); b = y } }
    return __npcVis[key] = t < 0 ? 0 : b - t + 1 } catch (e) { return __npcVis[key] = 0 } }
function __npcFit(scene, spr, key, sitting, k = 1) {
  const want = __NPC_H[key] * k; if (!want || !spr) return; const vh = __npcVisH(scene, key); if (!vh) return;
  spr.setScale(want * (sitting ? .72 : 1) / vh) }
{ const Q0 = __qNpc; __qNpc = function (S, key, x, y, o = {}) { const r = Q0.apply(this, arguments);
    try { if (r?.spr && !o.keepScale) { __npcFit(S, r.spr, key); r.sh?.setSize?.(Math.max(18, r.spr.displayWidth * .55), 7) } } catch (e) {}
    return r } }
// moradores do Refúgio (refugio2.js cria com H.add.sprite(x, y, tex, 0).setOrigin(.5, 1).setScale(sc)); a vila do
// Refúgio é desenhada ≈ 0,72× o tamanho das fases (o herói lá também é menor), então o alvo acompanha
{ const I0 = Fl.prototype.__inters; Fl.prototype.__inters = function () { const r = I0.apply(this, arguments);
    try { for (const o of this.children.list) { const k = o.texture?.key; if (o.type === "Sprite" && __NPC_H[k] && o.originY === 1) __npcFit(this, o, k, k === "paje", .72) } } catch (e) {}
    return r } }
window.__npcDbg = (S, k, x, y) => __qNpc(S, k, x, y, { scale: 1 });   // testes (scripts/qa)
