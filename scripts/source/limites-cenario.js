/* p216.216: limites do cenário respeitados pelos chefes.
   O corpo físico dos chefes ficava no MEIO do quadro (128 px) e os pés da arte bem abaixo dele: o corpo parava na parede,
   mas o desenho entrava ~1,5 bloco nela (golens, Anúbis, Tengu, Minotauro...). Agora, para todo chefe sem bodyCenterY,
   os pés são medidos no 1º quadro "parado" e o corpo vai para os pés (origem e sombra junto), como os dragões já faziam. */
const __feetCache = new Map();
function __feetOf(S, key, idx) {
  const ck = key + "#" + idx; if (__feetCache.has(ck)) return __feetCache.get(ck);
  let r = null;
  try { const fr = S.textures.getFrame(key, idx), img = fr?.source?.image;
    if (fr && img) { const c = document.createElement("canvas"); c.width = fr.cutWidth; c.height = fr.cutHeight;
      const g = c.getContext("2d", { willReadFrequently: !0 }); g.drawImage(img, fr.cutX, fr.cutY, fr.cutWidth, fr.cutHeight, 0, 0, fr.cutWidth, fr.cutHeight);
      const d = g.getImageData(0, 0, c.width, c.height).data; let top = -1, bot = -1, n = 0;
      for (let y = c.height - 1; y >= 0 && bot < 0; y--) { n = 0; for (let x = 0; x < c.width; x++) d[(y * c.width + x) * 4 + 3] > 100 && n++; n >= 3 && (bot = y) }
      for (let y = 0; y < c.height && top < 0; y++) { n = 0; for (let x = 0; x < c.width; x++) d[(y * c.width + x) * 4 + 3] > 100 && n++; n >= 3 && (top = y) }
      bot > 0 && (r = { top, bot, h: fr.cutHeight }) } } catch (e) {}
  __feetCache.set(ck, r); return r }
window.__bossFeet = function (spr, o) {
  try { if (o.flying || o.noFeetFix) return;
    const idx = o.anims?.idle?.frames?.[0] ?? 0, f = __feetOf(spr.scene, o.texture, idx); if (!f) return;
    const half = (o.bodySize || 30) * .85 / 2, cy = f.bot + 1 - half;
    if (cy <= f.h / 2 + 2) return;                      // pés já perto do meio: nada a mudar
    o.bodyCenterY = cy; o.shadowOffY ??= half * (o.scale || 1) } catch (e) {} };
window.__feetOf = __feetOf;
/* Inimigos grandes (folhas de 128 px, elites com folha de chefe): o corpo fica no meio do quadro e os pés da arte até
   30 px abaixo, entrando na parede de baixo. Se a sobra passa de 12 px na tela, desce só a caixa de colisão até os pés
   (o desenho, a sombra e a barra de vida ficam onde estão). Os comuns (≤ 10 px de sobra) não mudam. */
window.__enemyFeet = function (e, a, h) {
  try { const f = __feetOf(e.scene, e.texture.key, e.frame.name); if (!f) return;
    const bw = a.bodySize / h, bh = a.bodySize * .8 / h, def = (e.height - bh) / 2, want = f.bot - 1 - bh;
    if ((want - def) * e.scaleY > 12) e.body.setOffset((e.width - bw) / 2, want) } catch (x) {} };
