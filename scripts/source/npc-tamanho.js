/* ══ p216.244: NPCs no mesmo tamanho dos heróis ══════════════════════════════════════════════════════════════════════════
   Cada NPC de missão tinha uma escala chutada para o tamanho da folha dele, e as folhas têm molduras diferentes (o Bispo
   ocupa pouco do quadro de 128 px, a Freira quase todo o de 72 px…): uns ficavam bem maiores que o herói e a Guardiã.
   Agora a escala sai da altura VISÍVEL do desenho (pixels opacos do 1º quadro): adultos ≈ 46 px (altura da Guardiã e
   do herói), criança ≈ 34 px. Vale para todos os NPCs criados por __qNpc (Bispo, Freira, Menino, Carcereiro, Gaspar,
   Alline…) e para os moradores do Refúgio. */
const __NPC_H = { bispo: 47, freira: 45, menino: 34, carcereiro: 47, gaspar: 46, alline: 44, paje: 46, ziel: 47, esposa: 44.5 };
const __npcVis = {};
function __npcVisH(scene, key, fr = 0) {
  if (__npcVis[key] != null) return __npcVis[key];
  try { const f = scene.textures.getFrame(key, fr), c = document.createElement("canvas"); c.width = f.cutWidth; c.height = f.cutHeight;
    const x = c.getContext("2d"); x.drawImage(f.source.image, f.cutX, f.cutY, f.cutWidth, f.cutHeight, 0, 0, f.cutWidth, f.cutHeight);
    const d = x.getImageData(0, 0, c.width, c.height).data; let t = -1, b = -1;
    for (let y = 0; y < c.height; y++) { let any = !1; for (let i = 0; i < c.width; i++) if (d[(y * c.width + i) * 4 + 3] > 60) { any = !0; break } if (any) { t < 0 && (t = y); b = y } }
    return __npcVis[key] = t < 0 ? 0 : b - t + 1 } catch (e) { return __npcVis[key] = 0 } }
/* p216.395 — memórias ("Um eco do passado…"): cada fantasma usava a conta da própria folha e a rainha saía bem menor que o mago.
   Agora todos têm a MESMA altura visível: a do herói em jogo (49 px); a rainha e o rei ganham só o tanto da coroa. */
function __memFit(S, tex, old) {
  const vh = __npcVisH(S, tex); if (!vh) return old;
  return (/guardia|rei-sp/.test(tex) ? 51 : 49) / vh }
/* os outros heróis não ficam na memória (só o do jogador): na memória do passado o segundo fantasma nem aparecia. Baixa antes de começar. */
function __memLoad(S, keys, done) {
  try { const miss = keys.filter(k => !S.textures.exists(k) && __HDEF.get(k)); if (!miss.length || S.__memTry === S.levelId) return !1; S.__memTry = S.levelId;
    const L = S.load; __hBypass++; try { for (const k of miss) { const d = __HDEF.get(k); L.spritesheet(k, d.url, d.cfg) } } finally { __hBypass-- }
    let ok = 0; const go = () => { if (!ok && S.sys.isActive()) { ok = 1; done() } }; L.once("complete", go); S.time.delayedCall(4000, go); L.isLoading() || L.start(); return !0 } catch (e) { return !1 } }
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
window.__npcH = __npcVisH; window.__ECOT = (S, r) => __echo(S, r);
/* p216.303 — Refúgio: todos os ADULTOS na altura do herói. A conta antiga (46 px × 0,72 ≈ 33 px) deixava ferreiro,
   Farias, Maria, Alline, Capitão Scarps e os moradores ~12% mais altos que o herói (29 px visíveis no Refúgio), e o
   Vendedor da barraca ficava menor (24 px). Agora a altura visível de cada adulto = 28 px (um tico abaixo do herói, como
   nas fases); crianças e bichos continuam como estão. Confere a cada 0,5 s porque alguns entram depois (Scarps, moradores). */
const __HUB_ADULT_H = 28;
const __hubAdult = k => /^(ferreiro|farias|maria|alline|nv-scarps|merchant-npc|elf-1|herborista|ivone|gaspar|paje|bispo|freira|carcereiro)$/.test(k) ||
  (/^vkv-/.test(k) && !/menino|menina|crian|kid|child/.test(k));
/* p216.395 — crianças: a Olivia estava na lista dos adultos (28 px, a altura do herói). Criança = 2/3 do herói, dentro e fora da forja. */
const __HUB_KID_H = 19.5, __hubKid = k => k === "olivia" || /^vkv-.*(menino|menina|crian|kid|child)/.test(k);
/* a Olivia é medida em pé (quadro 15): o quadro 0 dela é correndo, abaixada */
const __HUB_FR = { olivia: 15 };
const __hubSc = {};
function __hubFitAdults(S) {
  try { for (const o of S.children.list) { const k = o.texture?.key; if ((o.type !== "Sprite" && o.type !== "Image") || !k) continue; const kid = __hubKid(k); if (!kid && !__hubAdult(k)) continue;
      let s = __hubSc[k]; if (s == null) { const vh = __npcVisH(S, k, __HUB_FR[k] || 0); s = __hubSc[k] = vh ? (kid ? __HUB_KID_H : __HUB_ADULT_H) / vh : 0 } if (!s) continue;
      Math.abs(Math.abs(o.scaleY) - s) > .002 && o.setScale(Math.sign(o.scaleX || 1) * s, s) } } catch (e) {} }
/* roda a cada quadro (barato): o jogo volta a escala original do ferreiro ao trocar de área, e o Scarps é recriado */
{ const C0 = Fl.prototype.create; Fl.prototype.create = function () { const r = C0.apply(this, arguments); const S = this;
    try { const f = () => __hubFitAdults(S); f(); S.events.on("postupdate", f); S.events.once("shutdown", () => S.events.off("postupdate", f)) } catch (e) {}
    return r } }
