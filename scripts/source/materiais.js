/* ══ Materiais da forja: madeira e água (p216.392) ═══════════════════════════════════════════════════════════════════
   • Coleta na Morada do Descanso (lago-coracao.js): árvore derrubada = 2 madeiras, balde cheio = 1 água.
   • A árvore cortada fica no toco, mesmo saindo do jogo, e só volta quando o herói dorme na cabana (12 h ou 6 h).
   • Gasto, só na campanha (no Modo Infinito não existe o lago): peças do ferreiro (loja-nova.js) e a forja de
     itens da mochila (forge.js).
   • Onde se vê: quadro MATERIAIS DA FORJA no Inventário, placa na loja do ferreiro e topo da janela da forja.
   Ferro (p216.446): só vem de desmontar armas e só é gasto em armaduras; minijogo e desmonte em forja-mini.js.
   Por herói, em depthgate:mat:<etiqueta>: { w: madeira, a: água, f: ferro, c: [árvores cortadas], h: dica já mostrada }.       */
const __MT_WOOD = 2;
const __mtKey = S => "depthgate:mat:" + __hmTag(S);   // a mesma etiqueta do martelo (vale na run, no Refúgio e no inventário aberto no Refúgio)
const __mtOn = S => S?.__hubInv ? S.mode !== "endless" : !!S?.fromForest || (S?.game?.registry || S?.registry)?.get?.("mode") !== "endless";
function __mtGet(S) { let d = {}; try { d = JSON.parse(localStorage.getItem(__mtKey(S)) || "{}") || {} } catch (e) {} return { w: d.w | 0, a: d.a | 0, f: d.f | 0, c: Array.isArray(d.c) ? d.c : [], h: d.h | 0 } }
function __mtSet(S, o) { const d = Object.assign(__mtGet(S), o); try { localStorage.setItem(__mtKey(S), JSON.stringify(d)) } catch (e) {} return d }
const __mtHas = (S, c) => { if (!c || !__mtOn(S)) return !0; const d = __mtGet(S); return d.w >= c[0] && d.a >= c[1] && d.f >= (c[2] || 0) };
function __mtPay(S, c) { if (!c || !__mtOn(S)) return !0; if (!__mtHas(S, c)) return !1; const d = __mtGet(S); __mtSet(S, { w: d.w - c[0], a: d.a - c[1], f: d.f - (c[2] || 0) }); return !0 }
/* custo de uma peça do ferreiro, pelo preço cheio em cobalto; e da fusão, pela raridade dos 3 itens */
const __mtCost = (p, arm) => [Math.max(1, Math.round((+p || 0) / 50)), Math.max(1, Math.round((+p || 0) / 90)), arm ? Math.max(2, Math.round((+p || 0) / 45)) : 0];   // ferro: só armadura
const __MT_FUSE = { COMMON: [1, 1], UNCOMMON: [1, 1], RARE: [2, 1], EPIC: [3, 2], LEGENDARY: [4, 2], RELIC: [2, 1] };
const __mtMiss = (S, c) => { const d = __mtGet(S), w = Math.max(0, c[0] - d.w), a = Math.max(0, c[1] - d.a), f = Math.max(0, (c[2] || 0) - d.f), L = (p, e) => __L3(p, e, e);
  const t = [w && `${w} ${L("de madeira", "wood")}`, a && `${a} ${L("de água", "water")}`, f && `${f} ${L("de ferro", "iron")}`].filter(Boolean), tj = t.length > 1 ? t.slice(0, -1).join(", ") + L(" e ", " and ") + t[t.length - 1] : t[0], onde = [f && L("Desmonte armas para ter ferro.", "Dismantle weapons to get iron."), (w || a) && L("Madeira e água: Morada do Descanso.", "Wood and water: Haven of Rest.")].filter(Boolean).join(" ");
  return L(`Falta ${tj}. ${onde}`, `You need ${tj} more. ${onde}`) };
try { Object.assign(window, { __mtGet, __mtSet, __mtHas, __mtPay, __mtCost, __mtOn }) } catch (e) {}
{ const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath("");
  for (const [k, f] of [["mat-w", "madeira"], ["mat-a", "agua"]]) this.textures.exists(k) || L.image(k, `assets/pixel-art/ui/materiais/${f}.png`); L.setPath(op) } catch (e) {} return r } }
/* herói apagado ou jogo novo: o próximo começa sem materiais e com as árvores de pé */
const __mtWipe = (mode, sl) => { const t = (mode === "endless" ? "e" : "") + sl; for (const k of ["depthgate:mat:" + t, "depthgate:story:" + t + ":cabana"]) try { localStorage.removeItem(k) } catch (e) {} };
{ const K0 = Kr; Kr = function (c = 1, i = "campaign") { __mtWipe(i, c); return K0.apply(this, arguments) } }
{ const N0 = $o.prototype.__startNewGame; if (N0) $o.prototype.__startNewGame = function () { try { __mtWipe("campaign", this.game.registry.get("save:slot") ?? 1) } catch (e) {} return N0.apply(this, arguments) } }
/* imagem do material com altura h */
const __mtImg = (S, x, y, k, h) => { const i = S.add.image(x, y, S.textures.exists(k) ? k : "__DEFAULT"); return i.setScale(h / Math.max(i.width, i.height)) };

/* ───── coleta: o material salta do lugar até o herói e mostra o total ───── */
function __mtGain(S, k, n, x, y) {
  const d = __mtGet(S), v = (d[k] | 0) + n; __mtSet(S, { [k]: v }); const P = S.player;
  for (let i = 0; i < n; i++) { const im = __mtImg(S, x + (i - (n - 1) / 2) * 12, y, "mat-" + k, 13).setDepth(9150), x0 = im.x, u = { t: 0 };
    S.tweens.add({ targets: u, t: 1, delay: i * 110, duration: 520, ease: "Sine.easeInOut", onUpdate: () => im.active && im.setPosition(x0 + (P.x - x0) * u.t, y + (P.y - 14 - y) * u.t - Math.sin(u.t * Math.PI) * 26), onComplete: () => { im.destroy(); S.game.audioEngine?.sfx?.("sfx-item-pickup") } }) }
  S.time.delayedCall(520 + n * 110, () => { if (!S.sys.isActive() || !P.active) return; const c = S.add.container(P.x, P.y - 46).setDepth(9210), t = S.add.text(0, 0, `+${n} ${k === "w" ? __L3("Madeira", "Wood", "Wood") : __L3("Água", "Water", "Water")}  (${v})`, { ...Le, fontSize: "10px", color: "#ffe9a8", stroke: "#120c08", strokeThickness: 3 }).setOrigin(0, .5), ic = __mtImg(S, 0, 0, "mat-" + k, 14);
    const w = t.width + 18; ic.setX(-w / 2 + 7); t.setX(-w / 2 + 18); c.add([ic, t]); S.tweens.add({ targets: c, y: c.y - 14, alpha: { from: 1, to: 0 }, delay: 1100, duration: 700, onComplete: () => c.destroy(!0) }) });
  S.requestSave?.(600);
}
/* dormiu: todas as árvores voltam */
function __mtSleep(S) { __mtSet(S, { c: [] }); try { S.__lg?.regrow?.() } catch (e) {} }

/* ───── quadro no Inventário ───── */
function __mtInv(C) {
  const S = C.gs?.(), ui = C.ui, on = !!S && C.__logicalTab === 0 && __mtOn(S) && !!C.root; let M = C.__mt;
  if (!on) { M?.box?.active && M.box.setVisible(!1); return }
  if (!M?.box?.active) {
    const x0 = 336, y0 = 290, box = ui.add.container(0, 0), g = ui.add.graphics(); box.__noPaper = 1; C.root.add(box); box.add(g); M = C.__mt = { box, q: {} };
    box.add(ui.add.text(x0, y0, __L3("MATERIAIS DA FORJA", "FORGE MATERIALS", "FORGE MATERIALS"), { ...Le, fontStyle: "bold", fontSize: "8px", color: "#8a1f1a" }));
    [["w", "mat-w", __L3("Madeira", "Wood", "Wood")], ["a", "mat-a", __L3("Água", "Water", "Water")], ["f", "mat-f", __L3("Ferro", "Iron", "Iron")], ["c", "lj-i-cobalto", __L3("Cobalto", "Cobalt", "Cobalt")]].forEach(([k, tx, nm], i) => {
      const x = x0 + i * 60, y = y0 + 12; g.fillStyle(0xdcc28e, 1).fillRoundedRect(x, y, 56, 28, 4).lineStyle(1, 0xa07a48, 1).strokeRoundedRect(x, y, 56, 28, 4);
      const q = ui.add.text(x + 24, y + 3, "0", { ...Le, fontStyle: "bold", fontSize: "11px", color: "#3a2210" }); box.add([__mtImg(ui, x + 12, y + 14, tx, 18), q, ui.add.text(x + 24, y + 17, nm, { ...Le, fontSize: "7px", color: "#4a2f16" })]); M.q[k] = q });
  }
  const d = __mtGet(S); M.q.w.setText(String(d.w)); M.q.a.setText(String(d.a)); M.q.f.setText(String(d.f)); M.q.c.setText(String(window.__getForgeCoins?.(S) ?? 0)); M.box.setVisible(!0);
}
{ const T0 = __invTab; __invTab = function (C) { const r = T0.apply(this, arguments);
  try { if (!C.__mtR) { C.__mtR = 1; const R0 = C.refresh; C.refresh = function () { const v = R0.apply(this, arguments); try { __mtInv(this) } catch (e) {} return v } } __mtInv(C) } catch (e) { console.warn("[materiais]", e) } return r } }
