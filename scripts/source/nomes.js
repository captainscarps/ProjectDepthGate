/* ══ p216.420: o nome nunca cobre o rosto ═════════════════════════════════════════════════════════════════════════
   Cada personagem punha o nome numa altura chutada (y - 42, y - 50…) e, quando o desenho ficou mais alto que o chute, o nome
   caiu em cima do rosto (a Guardiã no lago). Aqui a altura sai do desenho: o topo VISÍVEL da cabeça no 1º quadro. Vale para todo
   nome de personagem das fases e do Refúgio, inclusive os que o próprio código reposiciona enquanto o personagem anda. */
const __nmTopo = {};
/* 1ª linha opaca do quadro, em pixels do quadro inteiro */
function __nmTop(S, key, fr) {
  const id = key + "|" + fr; if (__nmTopo[id] != null) return __nmTopo[id];
  try { const f = S.textures.getFrame(key, fr), c = document.createElement("canvas"); c.width = f.cutWidth; c.height = f.cutHeight; const x = c.getContext("2d", { willReadFrequently: !0 });
    x.drawImage(f.source.image, f.cutX, f.cutY, f.cutWidth, f.cutHeight, 0, 0, f.cutWidth, f.cutHeight); const d = x.getImageData(0, 0, c.width, c.height).data;
    for (let y = 0; y < c.height; y++) { let n = 0; for (let i = 0; i < c.width; i++) d[(y * c.width + i) * 4 + 3] > 90 && n++; if (n > 1) return __nmTopo[id] = y + (f.y || 0) } } catch (e) {}
  return __nmTopo[id] = -1 }
function __nmInit(S) {
  const seen = new WeakMap(), pares = new Map(), fora = o => o === S.player || o === S.playerVisual || o === S.playerVisual?.mk2 || o === S.playerVisual?.sprite || o === S.rig || o === S.rig?.mk2 || S.enemies?.contains?.(o);
  const cabeca = o => { const f0 = o.anims?.currentAnim?.frames?.[0]?.textureFrame ?? o.frame?.name, t = __nmTop(S, o.texture.key, f0); return t < 0 ? null : o.y + (t - o.originY * (o.frame?.realHeight || 0)) * Math.abs(o.scaleY) };
  const varre = () => { try {
    const T = [], P = [];
    for (const o of S.children.list) {
      if (o.type === "Text") { const n = seen.get(o) || 0; if (n > 3 || pares.has(o)) continue; seen.set(o, n + 1);
        const t = String(o.text || "").trim(); if (!o.visible || o.scrollFactorX !== 1 || t.length < 3 || t.length > 30 || /[\n\d+!?…]/.test(t)) continue;
        if (S.tweens.getTweensOf(o).some(w => w.data?.some?.(d => d.key === "y"))) continue; T.push(o) }
      else if (o.type === "Sprite" && o.visible && o.texture && o.anims?.currentAnim && o.scrollFactorX === 1 && !/portal|animal|deer|fish|bird|smoke|fire|torch|chama|spark|^fx|^pet/i.test(o.texture.key) && !fora(o)) P.push(o) }
    if (!T.length) return;
    for (const t of T) { const cy = t.y + (.5 - t.originY) * t.height; let b = null, bd = 13;
      for (const p of P) { const d = Math.abs(p.x - t.x); if (d >= bd) continue; const top = cabeca(p); if (top == null) continue; const pe = p.y + (1 - p.originY) * p.displayHeight; if (cy > top - 26 && cy < pe && pe - top > 16 && pe - top < 150) { b = p; bd = d } }
      if (b) { pares.set(t, b); t.__nmDe = b } }
  } catch (e) {} };
  const poe = () => { for (const [t, p] of pares) { if (!t.active || !p.active) { pares.delete(t); continue }
    const top = cabeca(p); if (top == null) continue; const base = t.y + (1 - t.originY) * t.height, lim = top - 1; if (base > lim) t.y -= base - lim; } };
  const ev = S.time.addEvent({ delay: 250, loop: !0, callback: varre }); S.events.on("postupdate", poe); S.events.once("shutdown", () => { ev.remove(); S.events.off("postupdate", poe) }); S.__nmPares = pares }
for (const C of [Sd, Fl]) { const K0 = C.prototype.create; C.prototype.create = function () { const r = K0.apply(this, arguments); try { __nmInit(this) } catch (e) { console.warn("[nomes]", e) } return r } }
