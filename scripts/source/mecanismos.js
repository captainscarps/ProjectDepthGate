/* ══ Mecanismos legíveis (p216.464) ════════════════════════════════════════════════════════════════════════════════
   Alavancas, caveira que se examina e placas de armadilha ganham arte nova (scripts/build_mecanismos.py → puzzles/mec-*.png).
   O desenho entra DENTRO da textura antiga (mesmo nome), então estados, colisão e enigmas continuam iguais, em todas as fases.
   O que ainda não foi usado tem um brilho leve que pulsa; usado, o brilho some. Vela que nasceu no lugar de um enigma sai. */
const __MEC = ["cx-lever-off", "cx-lever-on", "cx-hidden-off", "cx-hidden-on", "trap-spikes", "trap-spikes-arm", "trap-spikes-out", "trap-fire", "trap-dart"];
function __mecArte(S) {
  const T = S.textures; __leverTex(S); let n = 0;
  for (const k of __MEC) { if (!T.exists(k) || !T.exists("mec-" + k)) continue; const t = T.get(k); if (t.__mec) continue; const im = T.get("mec-" + k).getSourceImage();
    if (!t.getContext) { T.remove(k); T.addImage(k, im); T.get(k).__mec = 1; n++; for (const o of S.children.list) o.texture === t && o.setTexture(k); continue }
    t.setSize(im.width, im.height); const g = t.getContext(); g.clearRect(0, 0, im.width, im.height); g.drawImage(im, 0, 0); t.refresh(); t.__mec = 1; n++ }
  if (n) for (const o of S.children.list) if (o.texture?.__mec && o.setSizeToFrame) { o.setSizeToFrame(); o.updateDisplayOrigin?.() }
}
function __mecBrilho(S) {
  const cor = { "cx-lever-off": [0xffa45a, .2, -18], "cx-hidden-off": [0xffb060, .16, -20] }, L = [];
  for (const o of S.children.list) { const c = cor[o.texture?.key]; if (!c || o.__mecG) continue; o.__gl?.setVisible(!1); const g = o.__mecG = S.add.image(o.x, o.y + c[2], "light").setBlendMode(j.BlendModes.ADD).setTint(c[0]).setScale(c[1]).setAlpha(.24).setDepth(o.y + 12); g.__ambDim = 1; L.push(o) }
  if (!L.length) return; let n = 0; const U = t => { if (n++ % 3) return; for (const o of L) { const g = o.__mecG; if (!g?.active) continue; const on = o.active && o.visible && /-off$/.test(o.texture.key); g.setVisible(on); on && g.setAlpha(.2 + .12 * Math.sin(t * .004 + o.x)) } };
  S.events.on("update", U); S.events.once("shutdown", () => S.events.off("update", U));
}
function __mecVelas(S) {
  const L = S.children.list, V = L.filter(o => o.visible && /^vela/.test(o.frame?.name || "") && /^rfm-/.test(o.texture?.key || "")), pe = o => o.y + o.displayHeight * (1 - o.originY);
  for (const v of V) { const b = pe(v), q = L.find(o => o !== v && o.visible && (/^(pz-|cx-|chest|brazier)/.test(o.texture?.key || "") || o.kind === "brazier" || o.kind === "totem") && !/glyph|gem|heart|orb/.test(o.texture?.key || "") && Math.abs(o.x - v.x) < 22 && pe(o) - b < 48 && b - pe(o) < 26); if (!q) continue;
    v.setVisible(!1); v.body && (v.body.enable = !1); for (const o of L) /^(torch-flame|cv-cast-rfm)/.test(o.texture?.key || "") && Math.abs(o.x + (o.originX ? 0 : o.displayWidth / 2) - v.x) < 14 && o.y > b - 46 && o.y < b + 8 && o !== q.flame && o.setVisible(!1);
    for (const z of S.dungeon?.solids?.getChildren?.() || []) z.__rfmC && z.body && Math.abs(z.body.center.x - v.x) < 3 && Math.abs(z.body.bottom - b) < 4 && z.body.width < 16 && (z.body.enable = !1);
    const A = S.lighting?.lights; if (A) for (let i = A.length; i--;) Math.abs(A[i].x - v.x) < 6 && Math.abs(A[i].y - v.y) < 34 && !A[i].follow && (A[i].glow?.destroy(), A.splice(i, 1)) }
}
{ const P0 = Sd.prototype.preload; Sd.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath(""); for (const k of __MEC) this.textures.exists("mec-" + k) || L.image("mec-" + k, `assets/pixel-art/puzzles/mec-${k}.png`); L.setPath(op) } catch (e) {} return r };
  const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments); const f = (ms, g) => this.time.delayedCall(ms, () => { try { this.sys.isActive() && g(this) } catch (e) { console.warn("[mecanismos]", e) } });
    try { __mecArte(this) } catch (e) { console.warn("[mecanismos]", e) } f(200, __mecArte); f(1000, __mecBrilho); f(700, __mecVelas); return r } }
window.__mecVelas = __mecVelas;      // teste: __mecVelas(cena)
