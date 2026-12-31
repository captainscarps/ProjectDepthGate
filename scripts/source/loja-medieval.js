/* ══ Loja medieval (p216.376) ═══════════════════════════════════════════════════════════════════════════════
   Visual novo para as lojas do Refúgio (por enquanto, a botica da Sarah): moldura de carvalho e ferro, cartas de
   pergaminho numa prateleira que desliza, pergaminho de detalhes, botão de madeira com lacre e a placa de pedra com o
   rosto do vendedor, que fala e muda de expressão. Peças: assets/pixel-art/ui/loja-med/ (PixelLab; scripts/gerar_loja_med.py
   → build_loja_med.py). Usa a mesma configuração do painel antigo (C.buy / C.sell / C.act / C.money), chamado por
   __lojaAbrir quando C.med está ligado. Controle: o foco é o __fn do Refúgio (setas/D-pad/analógico, ENTER/A, ESC/B,
   Q-E/LB-RB para as abas); o mouse clica e rola com a roda. Tudo é desenhado numa grade de 384×216 e ampliado. ══ */
const __LM_PC = ["moldura", "carta", "carta-sel", "detalhe", "botao", "placa", "fala", "lacre", "i-vida", "i-escudo", "i-furia", "i-arcana"];
{ const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath("");
  for (const n of __LM_PC) this.textures.exists("lm-" + n) || L.image("lm-" + n, `assets/pixel-art/ui/loja-med/${n}.png`);
  for (const n of ["ferreiro"]) for (const x of ["talk", "smile", "calm", "aggression", "sadness", "special"]) this.textures.exists(`${n}-p-${x}`) || L.image(`${n}-p-${x}`, `assets/pixel-art/npc/${n}-p-${x}.png`);
  L.setPath(op) } catch (e) {} return r } }
const __LM_IC = { p: "lm-i-vida", v: "lm-i-escudo", d: "lm-i-furia", a: "lm-i-arcana" };
const __LM_INK = "#2a1a10", __LM_GOLD = "#ffd978", __LM_PX = "PixelifySans, Georgia, serif", __LM_SF = 'Georgia, "Times New Roman", serif', __LM_ST = { stroke: "#140a05", strokeThickness: 2 }, __LM_DIM = "#e3d3aa";
function __lojaMed(S, C) {
  const __cv = document.createElement("canvas").getContext("2d");
  const __fit = (t, w) => { const full = String(t.text); t.setScale(1); let tx = full; while (tx.length > 3 && w / t.width < .64) { tx = tx.slice(0, -1); t.setText(tx.replace(/\s+$/, "") + "…") } t.width > w && t.setScale(w / t.width) };
  const L3 = __ljL, K = Math.min(_ / 392, st / 228), U = 384 * K, V = 216 * K, RES = Math.max(2, Math.ceil(K * (S.__us || 1) * 1.6));
  const DGN = !!C.dgn;   // p216.378: mercador da masmorra (cena de interface; sem o foco __fn do Refúgio)
  const o = S.add.container(S.__ox || 0, S.__oy || 0).setDepth(DGN ? 730 : 9800).setScale(S.__us || 1); DGN || o.setScrollFactor(0);   // na masmorra a câmera da interface (zoom 2) já cuida: sem fixar
  const u = S.add.container((_ - U) / 2, (st - V) / 2).setScale(K); o.add(u);
  const add = x => { u.add(x); return x };
  const T = (x, y, s, sz = 8, col = __LM_INK, ex = {}) => add(S.add.text(x, y, s, { fontFamily: ex.px ? __LM_PX : __LM_SF, fontStyle: ex.px ? "normal" : "bold", fontSize: sz + "px", color: col, ...ex }).setResolution(RES));
  const IM = (x, y, k, f) => add(S.add.image(x, y, S.textures.exists(k) ? k : "__DEFAULT", f));
  const NS = (x, y, k, w, h, b) => { let n; try { n = S.add.nineslice(x, y, k, void 0, w, h, b, b, b, b).setOrigin(0) } catch (e) { n = S.add.image(x, y, k).setOrigin(0).setDisplaySize(w, h) } return add(n) };
  const sfx = n => { try { S.game.audioEngine?.sfx?.(n) } catch (e) {} };
  const N0 = 3, CX = j => 27 + j * 74, CY = 50, CW = 68, CH = 72;
  const L = window.__ljLast = { o, C, tab: "buy", cat: C.cat0 || "all", sel: 0, off: 0, q: 1, zone: "grid", zi: 0, ask: null, open: !0, shown: null };
  const bg = add(S.add.rectangle(192, 108, 384 * 3, 216 * 3, 0x0a0604, .74).setInteractive());
  // ── moldura, placa, dinheiro, abas, fechar ──
  const mol = NS(8, 24, "lm-moldura", 262, 122, 20);
  const plc = IM(70, -14, "lm-placa").setOrigin(0).setDisplaySize(116, 53); const pTx = T(70 + 58, 12, C.medTitle || String(C.title || ""), 10, __LM_GOLD, { px: 1, ...__LM_ST }).setOrigin(.5, 0); __fit(pTx, 100);
  const mny = NS(4, 4, "lm-botao", 62, 20, 10); const mIc = IM(16, 14, "lj-i-moeda").setDisplaySize(9, 9), mTx = T(60, 7, "0", 10, __LM_GOLD, { px: 1, ...__LM_ST }).setOrigin(1, 0);
  const rawList = () => (L.tab === "sell" ? C.sell?.list?.() : C.buy.list()) || [];
  const tabs = [];
  let tx0 = (C.tabs || []).length > 1 ? 183 : 190;   // com duas abas extras a última ficava por baixo do ✕
  const mkTab = (id, lbl, x, w, ic, fn) => { const bgp = NS(x, 3, "lm-botao", w, 20, 10), t = ic ? IM(x + w / 2, 13, S.textures.exists(ic) ? ic : "lj-i-melhorias").setDisplaySize(13, 13) : T(x + w / 2, 6, lbl, 8, __LM_DIM, __LM_ST).setOrigin(.5, 0), z = add(S.add.zone(x, 3, w, 20).setOrigin(0).setInteractive({ useHandCursor: !0 }));
    ic || __fit(t, w - 8); z.on("pointerdown", fn); const t0 = { id, bgp, t, z, lbl, ic }; tabs.push(t0); return t0 };
  mkTab("buy", C.buyLabel || L3("Comprar", "Buy", "Comprar"), tx0, 38, 0, () => L.setTab("buy")); tx0 += 40;
  if (C.sell) { mkTab("sell", L3("Vender", "Sell", "Vender"), tx0, 38, 0, () => L.setTab("sell")); tx0 += 40 }
  for (const e of C.tabs || []) { mkTab("x", e.label, tx0, 18, e.ic, () => { L.close(); e.fn() }); tx0 += 20 }
  const xB = add(S.add.zone(304, 4, 18, 18).setOrigin(0).setInteractive({ useHandCursor: !0 })); const xBg = NS(304, 4, "lm-botao", 18, 18, 8), xT = T(313, 6, "✕", 10, __LM_GOLD, __LM_ST).setOrigin(.5, 0);
  xB.on("pointerdown", () => L.close());
  // categorias (filtros) sobre a borda de cima da moldura
  let catUi = [], cats = [];
  const mkCats = () => { for (const c of catUi) { c.bg.destroy(); c.t.destroy(); c.z.destroy() } catUi = [];
    const has = new Set(rawList().map(e => e.cat)), C0 = (C.cats || []).filter(c => has.has(c.id));
    cats = C0.length > 1 ? [{ id: "all", label: L3("Tudo", "All", "Todo") }, ...C0] : [];
    if (!cats.some(c => c.id === L.cat)) L.cat = cats[0]?.id ?? "all";
    const cw = Math.min(50, Math.floor(236 / Math.max(1, cats.length)) - 2);
    catUi = cats.map((c, i) => { const x = 18 + i * (cw + 2), bg2 = NS(x, 29, "lm-botao", cw, 14, 6), t = T(x + cw / 2, 31, c.label, 8, __LM_DIM, __LM_ST).setOrigin(.5, 0), z = add(S.add.zone(x, 29, cw, 14).setOrigin(0).setInteractive({ useHandCursor: !0 }));
      __fit(t, cw - 6); z.on("pointerdown", () => L.setCat(c.id)); return { c, bg: bg2, t, z } }) };
  // ── pergaminho de detalhes ──
  const scr = NS(274, 22, "lm-detalhe", 108, 126, 12), X = 292;
  const dNm = T(X, 36, "", 10, "#24150e"), dLn = add(S.add.rectangle(X, 49, 74, 1, 0x785a37).setOrigin(0));
  const dBox = IM(X + 11, 62, "lm-carta").setDisplaySize(22, 26), dIc = IM(X + 11, 62, "lm-i-vida"), dTp = T(X + 26, 49, "", 8, "#5a3a1a"), dSt = T(X + 26, 58, "", 8, "#1f4a1c", { wordWrap: { width: 52 } });
  const dDs = T(X, 75, "", 8, "#24150e", { wordWrap: { width: 84 }, lineSpacing: -1, maxLines: 3 });
  const qLb = T(X, 93, L3("Qtd.", "Qty", "Cant."), 8, "#24150e"), qTx = T(X + 46, 90, "1", 9).setOrigin(.5, 0);
  const mB = add(S.add.zone(X + 26, 89, 12, 12).setOrigin(0).setInteractive({ useHandCursor: !0 })), mBt = T(X + 32, 89, "−", 10, "#5a3a1a").setOrigin(.5, 0);
  const pB = add(S.add.zone(X + 52, 89, 12, 12).setOrigin(0).setInteractive({ useHandCursor: !0 })), pBt = T(X + 58, 89, "+", 10, "#5a3a1a").setOrigin(.5, 0);
  const tLb = T(X, 105, L3("Total", "Total", "Total"), 8, "#24150e"), tIc = IM(X + 40, 110, "lj-i-moeda").setDisplaySize(8, 8), tTx = T(X + 46, 103, "", 9);
  /* madeira e água: o custo da peça ao lado do preço, e o que o herói tem numa placa sob a prateleira (materiais.js) */
  const mk = [["w", "mat-w", 19], ["a", "mat-a", 37], ["f", "mat-f", 54]].map(([k, tx, dx]) => ({ k, i: add(__mtImg(S, X + dx + 4, 109, tx, 10)).setVisible(!1), t: T(X + dx + 11, 103, "", 9).setVisible(!1) }));
  const mb = C.mats && [NS(14, 144, "lm-botao", 122, 16, 10), add(S.add.rectangle(75, 152, 92, 9, 0x140d09, 1)), ...[["w", "mat-w", 38], ["a", "mat-a", 68], ["f", "mat-f", 98]].map(([k, tx, x]) => { add(__mtImg(S, x, 152, tx, 10)); const t = T(x + 8, 146.5, "0", 8.5, "#ffe9a8"); t.__k = k; return t })];
  const bBg = NS(X - 4, 116, "lm-botao", 76, 26, 10), bTx = T(X + 34, 123, "", 10, __LM_GOLD, { px: 1, ...__LM_ST }).setOrigin(.5, 0), bZ = add(S.add.zone(X - 4, 116, 76, 26).setOrigin(0).setInteractive({ useHandCursor: !0 }));
  const seal = IM(365, 121, "lm-lacre").setOrigin(.5);
  // ── herói de prévia: veste a armadura selecionada (ferreiro) ──
  let pv = null; const PVX = X + 64, PVY = 72;
  if (C.medPrev) try { const cd = S.classDef || pe?.[S.heroId]; if (cd) { pv = new Qe(S, cd, { x: 0, y: 0, scale: C.medPvScale || .82, isPreview: !0 }); pv.container.__noPaper = 1; pv.container.setPosition(PVX, PVY).setVisible(!1); u.add(pv.container);
    const tick = (t, dt) => { try { pv && pv.container?.active && pv.update(dt / 1e3, null) } catch (er) {} }; S.events.on("update", tick); o.once("destroy", () => { S.events.off("update", tick); pv = null }) } } catch (er) { pv = null }
  mB.on("pointerdown", () => L.setQ(L.q - 1)); pB.on("pointerdown", () => L.setQ(L.q + 1)); bZ.on("pointerdown", () => L.ok());
  bZ.on("pointerover", () => bBg.setTint(0xfff0c0)); bZ.on("pointerout", () => bBg.clearTint());
  // ── placa de fala com o rosto ──
  NS(6, 154, "lm-fala", 372, 56, 14);
  add(S.add.rectangle(18, 163, 46, 42, 0x18100a).setOrigin(0).setStrokeStyle(1, 0xc9a24a));
  const POR = C.medPor || "herborista", PS = typeof POR === "object";
  const porTex = ex => { if (PS) return S.textures.exists(POR.tex) ? [POR.tex, POR.frame] : null; const m = { doubt: "calm", smug: "smile", worry: "sadness", shout: "aggression" };
    for (const k of [ex, m[ex], "talk"]) if (k && S.textures.exists(`${POR}-p-${k}`)) return [`${POR}-p-${k}`, void 0]; return null };
  const porSet = ex => { const t = porTex(ex); if (!t) return por.setVisible(!1); por.setVisible(!0).setTexture(t[0], t[1]);
    if (PS) { const c = POR.crop, sc = Math.min(44 / c[2], 40 / c[3]); por.setScale(sc).setCrop(c[0], c[1], c[2], c[3]).setPosition(19 - c[0] * sc + (44 - c[2] * sc) / 2, 164 - c[1] * sc + (40 - c[3] * sc) / 2) } else por.setScale(.375).setCrop(8, 4, 112, 112).setPosition(PX0, PY0) };
  const por = IM(0, 0, "lm-lacre").setOrigin(0).setScale(.5); const PX0 = 19 - 8 * .375, PY0 = 164 - 4 * .375; PS ? porSet() : porSet("talk");
  const pnm = T(72, 164, C.medName || "SARAH", 10, __LM_GOLD, { px: 1, ...__LM_ST }), pTxt = T(72, 178, "", 9, "#fff3d6", { wordWrap: { width: 298 }, lineSpacing: 2, ...__LM_ST });
  const hint = T(192, 210, "", 7, __LM_DIM, __LM_ST).setOrigin(.5, 0);
  const arL = T(14, 80, "◀", 10, __LM_GOLD, __LM_ST).setOrigin(.5), arR = T(264, 80, "▶", 10, __LM_GOLD, __LM_ST).setOrigin(.5), dots = add(S.add.graphics());
  const msgFx = [];
  // ── prateleira (slots fixos + cartas que deslizam) ──
  const slots = []; let DR = null;
  for (let j = 0; j < N0; j++) { const z = add(S.add.zone(CX(j), CY, CW, CH).setOrigin(0).setInteractive({ useHandCursor: !0 })); z.on("pointerdown", (p, lx) => { if (S.__fnByPad) { L.pick(L.off + j); return } /* Enter e botão A: a carta só respondia ao soltar do toque */ DR = { x0: CX(j) + lx, last: CX(j) + lx, moved: !1 } });
    z.on("pointermove", (p, lx) => { if (!DR || !p.isDown || !L.open) return; const x = CX(j) + lx; if (Math.abs(x - DR.x0) > 7) DR.moved = !0; if (Math.abs(x - DR.last) >= 30) { L.scroll(x < DR.last ? 1 : -1); DR.last = x } });
    z.on("pointerup", () => { const mv = DR && DR.moved; DR = null; if (!mv) L.pick(L.off + j) }); slots.push(z) }
  let cards = [];
  L.list = () => L.cache || (L.cache = (a => L.cat === "all" || !cats.length ? a : a.filter(e => e.cat === L.cat))(rawList())); L.cur = () => L.list()[L.sel] || null;
  const icOf = e => (e.k in __LM_IC && S.textures.exists(__LM_IC[e.k])) ? [__LM_IC[e.k], void 0] : [S.textures.exists(e.ic) ? e.ic : "lm-i-vida", e.fr];
  const money = () => C.money?.() || { n: 0 };
  const buildCards = (anim) => {
    for (const c of cards) { S.tweens.killTweensOf(c); c.destroy() } cards = [];
    const all = L.list(), m = money();
    all.forEach((e, i) => { const c = S.add.container(0, 0); u.add(c); const sel = i === L.sel, H = CW / 2;
      const cd = S.add.image(H, CH / 2, "lm-carta").setDisplaySize(CW, CH), cs = S.add.image(H, CH / 2, "lm-carta-sel").setDisplaySize(CW + 2, CH + 2).setVisible(sel);
      const [k, f] = icOf(e), ic = S.add.image(H, 19, S.textures.exists(k) ? k : "__DEFAULT", f); const sc = e.ics ? e.ics * .9 : Math.min(30 / ic.width, 30 / ic.height); ic.setScale(Math.min(sc, 1.8)); e.tint != null && ic.setTint(e.tint); ic.setAlpha(e.lock ? .45 : 1);
      const nm = S.add.text(H, 33, String(e.name || "").replace(/^Poção de /i, ""), { fontFamily: __LM_SF, fontStyle: "bold", fontSize: "9px", color: "#24150e", align: "center", wordWrap: { width: CW - 16 }, lineSpacing: -2 }).setOrigin(.5, 0).setResolution(RES);
      nm.height > 21 && nm.setFontSize("8px"); nm.height > 21 && (nm.setFontSize("7px"), nm.setMaxLines(3)); nm.width > CW - 23 && nm.setScale((CW - 23) / nm.width); nm.displayHeight > 21 && nm.setScale(nm.scaleX * 21 / nm.displayHeight).setY(32.5);
      const hasP = e.price != null && e.price !== "" && !isNaN(+e.price);
      const pt = S.add.text(0, 54, hasP ? String(e.price) : (e.tag || ""), { fontFamily: __LM_PX, fontSize: "10px", color: e.dim ? "#9a2f1c" : "#24150e" }).setResolution(RES);
      const tw0 = pt.width + (hasP ? 11 : 0), x0 = H - tw0 / 2; pt.setX(x0 + (hasP ? 11 : 0));
      const pi = S.add.image(x0 + 4, 59.5, e.pic || m.ic || "lj-i-moeda").setDisplaySize(8, 8).setVisible(hasP);
      const bd = S.add.text(CW - 6, 5, e.badge || "", { fontFamily: __LM_PX, fontSize: "8px", color: "#2f5a2a" }).setOrigin(1, 0).setResolution(RES);
      c.add([cd, cs, ic, nm, pi, pt, bd]); c.cs = cs; c.ic = ic; c.__i = i; cards.push(c) });
    place(anim);
  };
  const place = (anim) => {
    cards.forEach((c, i) => { const j = i - L.off, vis = j >= 0 && j < N0, tx = CX(j), ty = CY + (i === L.sel && vis ? -3 : 0);
      c.cs.setVisible(i === L.sel); c.__vis = vis;
      if (anim === "pop") { c.setPosition(tx, ty + 10).setAlpha(0).setScale(.8); S.tweens.add({ targets: c, y: ty, alpha: vis ? 1 : 0, scale: 1, duration: 260, delay: 80 + Math.max(0, j) * 55, ease: "Back.easeOut" }) }
      else if (anim) S.tweens.add({ targets: c, x: tx, y: ty, alpha: vis ? 1 : 0, duration: 150, ease: "Cubic.easeOut" });
      else c.setPosition(tx, ty).setAlpha(vis ? 1 : 0).setScale(1) });
    const n = L.list().length; arL.setVisible(L.off > 0); arR.setVisible(L.off + N0 < n);
    dots.clear(); if (n > N0) { const pages = n, w = Math.min(120, pages * 5), x0 = 139 - w / 2; for (let i = 0; i < pages; i++) { dots.fillStyle(i === L.sel ? 0xecc460 : 0x6b4a2a, 1).fillRect(x0 + i * (w / pages), 133, Math.max(2, w / pages - 1), 3) } }
    for (let j = 0; j < N0; j++) slots[j].input && (slots[j].input.enabled = L.off + j < n);
  };
  // ── fala do vendedor ──
  let tw = null;
  L.say = (s, expr) => {
    expr && (PS ? 0 : (porSet(expr), por.setPosition(PX0, PY0)))
    tw?.remove(); const full = String(s || ""); let n = 0;
    pTxt.setWordWrapWidth(292).setFontSize("9px").setLineSpacing(2).setY(178).setText(full); if (pTxt.height > 16) pTxt.setFontSize("7px").setLineSpacing(-3).setY(175).setWordWrapWidth(284); pTxt.setText("");
    const ev = S.time.addEvent({ delay: 18, loop: !0, callback: () => { n = Math.min(full.length, n + 2); pTxt.setText(full.slice(0, n)); if (n >= full.length) { ev.remove(); tw === ev && (tw = null) } } }); tw = ev;
    if (!PS) { S.tweens.killTweensOf(por); por.setPosition(PX0, PY0 + 3); S.tweens.add({ targets: por, y: PY0, duration: 200, ease: "Back.easeOut", onComplete: () => S.tweens.add({ targets: por, y: PY0 + 1.2, duration: 1200, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" }) }) }
  };
  const hello = () => C.medHello ? L3(...C.medHello) : L3("Do que você precisa?", "What do you need?", "¿Qué necesitas?");
  const LINES = { c: ["A poção comum vai direto para o seu slot 1.", "The normal potion goes straight to your slot 1.", "La poción normal va directo a tu ranura 1.", "calm"],
    p: ["A de vida plus cura o triplo da comum. Boa para emergências.", "The life plus heals triple the normal one. Great for emergencies.", "La de vida plus cura el triple de la normal. Ideal para emergencias.", "smile"],
    v: ["A dourada protege, mas não dura. Use na hora certa.", "The golden one protects, but it doesn't last. Use it at the right moment.", "La dorada protege, pero no dura. Úsala en el momento justo.", "smug"],
    d: ["A laranja acende a fúria. Cuidado para não se queimar.", "The orange one kindles fury. Careful not to get burned.", "La naranja enciende la furia. Cuidado con quemarte.", "aggression"],
    a: ["A azul devolve a magia na hora. É o meu orgulho.", "The blue one restores your magic at once. My pride and joy.", "La azul devuelve la magia al instante. Mi orgullo.", "smile"] };
  const entryLine = e => { if (!e) return [C.medVazio ? L3(...C.medVazio) : L.tab === "sell" ? L3("Nada para vender por aqui.", "Nothing to sell here.", "Nada que vender aquí.") : L3("Hoje não sobrou nada, desculpe.", "Nothing left today, sorry.", "Hoy no queda nada, perdón."), "sadness"];
    if (L.tab === "sell") return [L3(`Hmm, ${e.name}... posso dar ${e.price} por isso.`, `Hmm, ${e.name}... I can give ${e.price} for it.`, `Hmm, ${e.name}... puedo darte ${e.price}.`), "doubt"];
    const l = !C.medNoLines && LINES[e.k]; if (l) return [L3(l[0], l[1], l[2]), l[3]];
    if (e.lock) return [e.lock, "calm"];
    const st = (e.stats || []).map(q => `${q[0]}${q[1] ? " " + q[1] : ""}`).slice(0, 3).join(" · ");
    return [e.pitch || String(e.desc || e.type || "").trim() + (st ? "  " + st : ""), "talk"] };
  L.speakEntry = () => { const [s, ex] = entryLine(L.cur()); L.say(s, ex) };
  // ── ações ──
  L.setTab = t => { if (L.tab === t || !tabs.some(x => x.id === t)) return; L.tab = t; L.sel = 0; L.off = 0; L.q = 1; L.ask = null; L.cache = null; L.cat = "all"; mkCats(); L.cache = null; sfx("sfx-ui-tab"); buildCards("pop"); L.focus("grid", 0); L.list().length || L.focus("tabs", tabs.findIndex(x => x.id === t));
    L.say(t === "sell" ? L3("Tem algo para me vender? Pago em fragmentos.", "Got something to sell? I pay in fragments.", "¿Algo que venderme? Pago en fragmentos.") : hello(), t === "sell" ? "smug" : "smile"); L.draw() };
  L.setCat = id => { if (L.cat === id) return; L.cat = id; L.sel = 0; L.off = 0; L.q = 1; L.ask = null; L.cache = null; sfx("sfx-ui-tab"); buildCards("pop"); L.speakEntry(); L.draw() };
  L.tabStep = d => { const ids = tabs.filter(t => t.id !== "x").map(t => t.id); if (ids.length < 2) return; L.setTab(ids[((ids.indexOf(L.tab) + d) % ids.length + ids.length) % ids.length]) };
  L.setQ = v => { const e = L.cur(); if (!e) return; const nq = Math.max(1, Math.min(e.q || 1, v)); if (nq !== L.q) { L.q = nq; L.ask = null; sfx("sfx-ui-move") } L.draw() };
  L.pick = i => { const n = L.list().length; if (i < 0 || i >= n) return;
    if (i === L.sel && L.zone === "grid") return L.ok();
    const ch = i !== L.sel; L.sel = i; L.q = 1; L.ask = null; if (i < L.off) L.off = i; else if (i >= L.off + N0) L.off = i - N0 + 1;
    L.focus("grid", i - L.off); place(!0); ch && sfx("sfx-ui-move"); ch && L.speakEntry(); L.draw(); if (S.__fnByPad) L.ok() };
  L.burst = (c, col) => { for (let i = 0; i < 9; i++) { const a = Math.random() * 6.28, d = 10 + Math.random() * 16, p = S.add.rectangle(CX(L.sel - L.off) + CW / 2, CY + 26, 2, 2, col); u.add(p);
      S.tweens.add({ targets: p, x: p.x + Math.cos(a) * d, y: p.y + Math.sin(a) * d - 6, alpha: 0, duration: 500, ease: "Cubic.easeOut", onComplete: () => p.destroy() }) } };
  L.ok = () => {
    const e = L.cur(); if (!e) return; const card = cards[L.sel];
    if (e.lock) { L.say(e.lock, "calm"); sfx("sfx-door-locked"); card && S.tweens.add({ targets: card, x: card.x + 2, duration: 40, yoyo: !0, repeat: 3 }); return }
    if (e.confirm && L.ask !== e.k) { L.ask = e.k; L.draw(); sfx("sfx-ui-tab"); return }
    L.ask = null; let r = null; const q = L.q;
    try { r = C.act(e, L.q, L.tab) } catch (err) { console.warn("[loja]", err); r = { ok: !1, msg: "!" } }
    if (r?.forja) { L.close(); r.forja(); return }   // ferreiro: abre o minijogo (forja-mini.js)
    if (r?.ok) { sfx("sfx-item-pickup"); L.burst(card, L.tab === "sell" ? 0xffd24a : 0xc08cf0);
      if (card) { S.tweens.add({ targets: card.ic, scale: card.ic.scale * 1.5, y: card.ic.y - 8, alpha: .2, duration: 260, yoyo: !0, ease: "Cubic.easeOut" }) }
      S.tweens.add({ targets: [seal], scale: 1.5, duration: 120, yoyo: !0 }); S.tweens.add({ targets: mny, scaleX: 1.08, scaleY: 1.08, duration: 110, yoyo: !0 });
      const ok = L3(["Boa escolha!", "Leve com cuidado.", "Que isso te mantenha de pé."][Math.floor(Math.random() * 3)], ["Good choice!", "Handle with care.", "May it keep you standing."][Math.floor(Math.random() * 3)], ["¡Buena elección!", "Llévalo con cuidado.", "Que te mantenga en pie."][Math.floor(Math.random() * 3)]);
      L.say(C.medMsg && r.msg ? r.msg : q >= 5 ? L3("Tudo isso?! Você vai acabar com o meu estoque!", "All that?! You'll empty my stock!", "¡¿Todo eso?! ¡Vas a vaciar mi inventario!") : (L.tab === "sell" ? L3("Fechado. Foi um prazer negociar.", "Deal. A pleasure doing business.", "Trato hecho. Un placer.") : ok), q >= 5 ? "special" : "smile");
      C.after?.(e); L.cache = null; const n = L.list().length; L.sel = Math.min(L.sel, Math.max(0, n - 1)); L.off = Math.max(0, Math.min(L.off, Math.max(0, n - N0))); if (L.sel < L.off) L.off = L.sel; if (L.sel >= L.off + N0) L.off = L.sel - N0 + 1; L.q = 1; buildCards(); L.zone === "grid" && (L.zi = L.sel - L.off);
    } else { sfx("sfx-event-refuse"); card && S.tweens.add({ targets: card, x: card.x + 2, duration: 40, yoyo: !0, repeat: 3 }); L.say(r?.msg || L3("Não deu.", "Not this time.", "Esta vez no."), "sadness") }
    L.draw();
  };
  L.close = () => { if (!L.open) return; L.open = !1; tw?.remove(); try { S.tweens.killTweensOf(por) } catch (e) {} S.tweens.add({ targets: o, alpha: 0, duration: 120, onComplete: () => { try { o.destroy() } catch (e) {} } });
    S.panel === o && (S.panel = null); S.__fn = null; S.__busy = !1; S.__hs = null; S.refreshFragments?.(); C.onClose?.() };
  // ── foco (teclado, controle, toque) ──
  const zones = () => ({ tabs: [...tabs.map(t => t.z), xB], cats: catUi.map(c => c.z), grid: slots.filter((z, j) => L.off + j < L.list().length), det: [mB, pB, bZ].filter(z => (z === bZ) || L.cur()?.q > 1) });
  L.focus = (z, i) => { const Z = zones()[z]; if (!Z?.length) return; L.zone = z; L.zi = Math.max(0, Math.min(Z.length - 1, i)) };
  L.lr = d => { const Z = zones(), n = L.list().length;
    if (L.zone === "grid") { const t = L.sel + d; if (t < 0 || t >= n) { const c = cards[L.sel]; c && S.tweens.add({ targets: c, x: c.x + 2 * d, duration: 50, yoyo: !0 }); return } L.pick2(t); return }
    if (L.zone === "cats") { const i = Math.max(0, Math.min(Z.cats.length - 1, L.zi + d)); if (i === L.zi) return; L.zi = i; L.setCat(cats[i].id); return }
    if (L.zone === "tabs") L.zi = (L.zi + d + Z.tabs.length) % Z.tabs.length; else L.zi = Math.max(0, Math.min(Z.det.length - 1, L.zi + d)); sfx("sfx-ui-move"); L.draw() };
  L.pick2 = t => { L.sel = t; L.q = 1; L.ask = null; if (t < L.off) L.off = t; else if (t >= L.off + N0) L.off = t - N0 + 1; L.zi = t - L.off; place(!0); sfx("sfx-ui-move"); L.speakEntry(); L.draw() };
  L.ud = d => { const Z = zones();
    const toGrid = () => L.list().length ? L.focus("grid", L.sel - L.off) : L.focus("tabs", Math.max(0, tabs.findIndex(t => t.id === L.tab)));
    if (L.zone === "grid") { if (d < 0) { Z.cats.length ? L.focus("cats", Math.max(0, cats.findIndex(c => c.id === L.cat))) : L.focus("tabs", Math.max(0, tabs.findIndex(t => t.id === L.tab))) } else if (L.cur()) L.focus("det", 99); else return }
    else if (L.zone === "cats") { if (d < 0) L.focus("tabs", Math.max(0, tabs.findIndex(t => t.id === L.tab))); else toGrid() }
    else if (L.zone === "tabs") { if (d > 0) { Z.cats.length ? L.focus("cats", Math.max(0, cats.findIndex(c => c.id === L.cat))) : toGrid() } else return } else if (L.zone === "det") { if (d < 0) L.focus("grid", L.sel - L.off); else return }
    sfx("sfx-ui-move"); L.draw() };
  const dgnHl = () => { const Z = zones(), t = Z[L.zone]?.[L.zi]; if (!L.hl?.active) { L.hl = S.add.graphics(); u.add(L.hl) } L.hl.clear(); if (!t) return;
    L.hl.lineStyle(1.5, 0xffd978, 1).strokeRect(t.x - 1, t.y - 1, t.width + 2, t.height + 2); u.bringToTop(L.hl) };
  const syncFn = () => { if (!L.open) return; if (DGN) return dgnHl(); const Z = zones(), all = [...Z.tabs, ...Z.cats, ...Z.grid, ...Z.det], cur = Z[L.zone]?.[L.zi];
    S.__fn = { o, items: all, sel: Math.max(0, all.indexOf(cur)), close: xB, lr: L.lr, ud: L.ud, tab: d => L.tabStep(d) };
    if (!S.__fnHl?.active || S.__fnHl.parentContainer !== u) { try { S.__fnHl?.destroy() } catch (e) {} S.__fnHl = S.add.graphics().setScrollFactor(0); u.add(S.__fnHl) } else u.bringToTop(S.__fnHl);
    S.__padPv = { a: !0, x: !0, s: !0, u: !0, d: !0, l: !0, r: !0 }; S.__fnDraw?.() };
  const hintTxt = () => { try { return __navH(`✥ ${L3("navegar", "navigate", "navegar")}   ${__padL(0)} ${L3("comprar", "buy", "comprar")}   ${__padL(1)} ${L3("fechar", "close", "cerrar")}   ${__padL(4)}/${__padL(5)} ${L3("abas", "tabs", "pestañas")}`,
      `←→ ${L3("escolher", "choose", "elegir")}   ENTER ${L3("comprar", "buy", "comprar")}   ESC ${L3("fechar", "close", "cerrar")}   Q/E ${L3("abas", "tabs", "pestañas")}`, L3("Toque num item para ver; de novo para comprar", "Tap an item to view; again to buy", "Toca un objeto para verlo; otra vez para comprar")) } catch (e) { return "" } };
  hint.setText(hintTxt());
  L.enter = () => { const Z = zones(), t = Z[L.zone]?.[L.zi]; if (!t) return; if (L.zone === "grid") return L.ok(); t.emit("pointerdown", { x: t.x, y: t.y }, 0, 0, { stopPropagation() {} }) };
  L.key = k => { if (!L.open) return !1;
    if (k === "ArrowUp") L.ud(-1); else if (k === "ArrowDown") L.ud(1); else if (k === "ArrowLeft") L.lr(-1); else if (k === "ArrowRight") L.lr(1);
    else if (k === "Enter") L.enter(); else if (k === "Escape") L.close(); else if (k === "q" || k === "Q") L.tabStep(-1); else if (k === "e" || k === "E") L.tabStep(1); else return !1; return !0 };
  if (DGN) { const kq = () => L.open && L.tabStep(-1), ke = () => L.open && L.tabStep(1); S.input.keyboard?.on("keydown-Q", kq); S.input.keyboard?.on("keydown-E", ke); o.once("destroy", () => { S.input.keyboard?.off("keydown-Q", kq); S.input.keyboard?.off("keydown-E", ke) }) }
  // ── desenho do que muda ──
  L.draw = () => {
    if (!L.open) return;
    const m = money(); if (L.shown === null) { L.shown = m.n; mTx.setText(String(m.n)) } else if (L.shown !== m.n) { const from = L.shown ?? m.n; L.shown = m.n; S.tweens.addCounter({ from, to: m.n, duration: 350, onUpdate: tw2 => mTx.setText(String(Math.round(tw2.getValue()))) }) }
    m.ic && mIc.setTexture(m.ic); mIc.setDisplaySize(9, 9).setTint(m.tint ?? 0xffffff);
    for (const t of tabs) { const on = t.id === L.tab; t.ic ? t.t.setAlpha(.95) : t.t.setColor(on ? __LM_GOLD : __LM_DIM); t.bgp.setAlpha(on || t.ic ? 1 : .8) }
    for (const c of catUi) { const on = c.c.id === L.cat; c.t.setColor(on ? __LM_GOLD : __LM_DIM); c.bg.setAlpha(on ? 1 : .8) }
    { const ft = L.zone === "tabs" ? tabs[L.zi] : null; hint.setText(ft?.ic ? ft.lbl : hintTxt()) }
    const e = L.cur(), has = !!e;
    for (const x of [dNm, dLn, dBox, dIc, dTp, dDs, dSt, qLb, qTx, mB, mBt, pB, pBt, tLb, tIc, tTx, bBg, bTx, bZ, seal]) x.setVisible(has);
    if (has) {
      const [k, f] = icOf(e); dIc.setTexture(S.textures.exists(k) ? k : "lm-i-vida", f); dIc.setScale(Math.min(20 / dIc.width, 22 / dIc.height, 1.2)); e.tint != null ? dIc.setTint(e.tint) : dIc.clearTint();
      const pid = pv && L.tab === "buy" && !e.lock ? C.medPrev(e) : null;
      if (pid) { dBox.setPosition(X + 9, 58).setDisplaySize(18, 21); dIc.setPosition(X + 9, 58); dTp.setPosition(X + 22, 51).setWordWrapWidth(44); dSt.setPosition(X, 74).setWordWrapWidth(null).setFontSize("7px"); dDs.setVisible(!1) }
      else { dBox.setPosition(X + 11, 62).setDisplaySize(22, 26); dIc.setPosition(X + 11, 62); dTp.setPosition(X + 26, 50).setWordWrapWidth(400); dSt.setPosition(X + 26, 59).setWordWrapWidth(60).setFontSize("8px") }
      if (pv) { pv.container.setVisible(!!pid); if (pid && L.pvId !== pid) { L.pvId = pid; try { const eq = { ...(C.medEq?.() || {}) }; eq.armor = { id: pid, rarity: "UNIQUE", uid: "pv-" + pid, seed: 1 }; pv.refreshEquipment({ equipment: eq }) } catch (er) {} } }
      dNm.setText(String(e.name || "")); dNm.setFontSize("10px"); __fit(dNm, 76); dTp.setText(String(e.type || "").slice(0, 40)); pid || __fit(dTp, 50); dDs.setText(String(e.desc || "").slice(0, 58));
      dSt.setText((e.stats || []).slice(0, pid ? 3 : 4).map(q => `${q[0]} ${q[1]}`.trim()).join("\n")); dIc.setScale(Math.min((pid ? 14 : 20) / dIc.width, (pid ? 16 : 22) / dIc.height, 1.2));
      const qm = Math.max(1, e.q || 1), multi = qm > 1, nst = pid ? 0 : Math.min(4, (e.stats || []).length), few = nst < 3; pid || dSt.setFontSize(few ? "8px" : "7px").setLineSpacing(few ? 0 : -1); dDs.setFontSize(few ? "8px" : "7px").setScale(1).setWordWrapWidth(few ? 84 : 400).setY(few ? Math.max(75, 59 + nst * 10 + 3) : nst > 3 ? 92 : 86); L.q = Math.min(L.q, qm); dDs.setMaxLines(!few ? 1 : multi ? (nst > 1 ? 1 : 2) : (nst > 1 ? 2 : 3)); dDs.setText(String(e.desc || "").trim().slice(0, 90)); if (!few) { dDs.setText(dDs.text.trim()); dDs.setScale(Math.min(1, 76 / dDs.width)); dSt.setWordWrapWidth(400).setScale(Math.min(1, 52 / dSt.width)) } else dSt.setScale(Math.min(1, (pid ? 45 : 49) / Math.max(1, dSt.width))); for (const x of [qLb, qTx, mB, mBt, pB, pBt]) x.setVisible(multi);
      if (e.curto) dDs.setFontSize("7px").setScale(1).setWordWrapWidth(80).setMaxLines(2).setY(86).setText(e.curto);   // pets: resumo legível em duas linhas (o texto todo é dito embaixo)
      qTx.setText(String(L.q)); mBt.setAlpha(L.q > 1 ? 1 : .4); pBt.setAlpha(L.q < qm ? 1 : .4);
      const hp = e.price != null && e.price !== "" && !isNaN(+e.price); for (const x of [tLb, tIc, tTx]) x.setVisible(hp && !pid); tTx.setText(hp ? String(+e.price * L.q) : ""); tIc.setTexture(e.pic || m.ic || "lj-i-moeda").setDisplaySize(8, 8).setTint(e.pict ?? m.tint ?? 0xffffff); tIc.setX(tTx.x - 7);
      if (!pid && dSt.y + dSt.displayHeight > dDs.y + 1) dDs.setVisible(!1);   // texto longo (peça trancada): sem a segunda linha por cima
      const mt = hp && e.mats && L.tab === "buy" ? e.mats : null, own = mt && C.mats?.(); for (const q of mk) { const v = mt ? mt[{ w: 0, a: 1, f: 2 }[q.k]] || 0 : 0; q.i.setVisible(v > 0); q.t.setVisible(v > 0); if (v) { q.t.setText(String(v)).setColor((own?.[q.k] ?? 0) < v ? "#9a2f1c" : "#24150e") } }
      if (mt) { tLb.setVisible(!1); tIc.setVisible(!0).setX(X + 1); tTx.setVisible(!0).setX(X + 6).setFontSize("8px").setY(103.5) } else tTx.setX(X + 46).setFontSize("9px").setY(103);
      /* p216.421: nada pode passar por cima da linha do preço (y 102): atributos e descrição encolhem ou saem */
      if (dTp.y + dTp.displayHeight > dSt.y && pid) dSt.setY(Math.min(78, dTp.y + dTp.displayHeight + 1));
      for (const x of [dSt, dDs]) if (x.visible && x.y + x.displayHeight > (multi ? 92 : 102.5)) { const k = ((multi ? 92 : 102.5) - x.y) / x.displayHeight; k > .72 ? x.setScale(x.scaleX * k, x.scaleY * k) : x === dDs ? x.setVisible(!1) : x.setText(x.text.split("\n").slice(0, Math.max(1, Math.floor(x.text.split("\n").length * k / .8))).join("\n")).setScale(x.scaleX * .8) }
      const asking = L.ask === e.k; bTx.setText(asking ? L3("Confirmar?", "Confirm?", "¿Confirmar?") : e.btn || (L.tab === "sell" ? L3("VENDER", "SELL", "VENDER") : L3("COMPRAR", "BUY", "COMPRAR"))); bBg.setAlpha(e.lock || e.done ? .55 : 1); asking ? bBg.setTint(0xffb08a) : bBg.clearTint();
    } else { for (const q of mk) { q.i.setVisible(!1); q.t.setVisible(!1) } pv?.container.setVisible(!1); L.speakEntry() }
    if (mb) { const d = C.mats(); for (const t of mb.slice(2)) t.setText(String(d[t.__k] ?? 0)) }
    if (L.zone === "det") { const Z = zones().det; L.zi = Math.min(L.zi, Z.length - 1) } if (L.zone === "grid" && !L.list().length) L.focus("tabs", Math.max(0, tabs.findIndex(t => t.id === L.tab)));
    syncFn();
  };
  // ── toque: arrastar a prateleira e setas clicáveis (p216.378) ──
  L.scroll = d => { const n = L.list().length; if (n <= N0) return; const o2 = Math.max(0, Math.min(n - N0, L.off + d)); if (o2 === L.off) return; L.off = o2;
    if (L.sel < L.off || L.sel >= L.off + N0) { L.sel = L.sel < L.off ? L.off : L.off + N0 - 1; L.q = 1; L.ask = null; L.speakEntry() }
    L.zone === "grid" && L.focus("grid", L.sel - L.off); place(!0); sfx("sfx-ui-move"); L.draw() };
  for (const [x, d] of [[2, -1], [256, 1]]) { const z = add(S.add.zone(x, 40, 18, 90).setOrigin(0).setInteractive({ useHandCursor: !0 })); z.on("pointerdown", () => L.scroll(d)); (d < 0 ? arL : arR).setFontSize("14px") }
  const wheel = (p, ob, dx, dy) => { if (!L.open) return; const n = L.list().length; if (n <= N0) return; L.off = Math.max(0, Math.min(n - N0, L.off + Math.sign(dy))); place(!0); sfx("sfx-ui-move") };
  S.input.on("wheel", wheel); o.once("destroy", () => S.input.off("wheel", wheel));
  // ── abertura animada ──
  S.panel = o; S.panelRows = null; S.__busy = !0;
  mkCats(); L.cache = null; buildCards("pop"); L.focus("grid", 0);
  bg.setAlpha(0); S.tweens.add({ targets: bg, alpha: .74, duration: 200 });
  mol.setAlpha(0).setScale(.96); S.tweens.add({ targets: mol, alpha: 1, scale: 1, duration: 220, ease: "Cubic.easeOut" });
  const py = plc.y, ptx = pTx.y; plc.y = py - 30; pTx.y = ptx - 30; S.tweens.add({ targets: plc, y: py, duration: 420, ease: "Bounce.easeOut", delay: 60 }); S.tweens.add({ targets: pTx, y: ptx, duration: 420, ease: "Bounce.easeOut", delay: 60 });
  L.draw();   // antes da entrada animada: ela guarda a posição final de cada texto (aberta direto em Armaduras, os atributos voltavam para trás do herói)
  for (const x of [scr, dNm, dLn, dBox, dIc, dTp, dDs, dSt, qLb, qTx, mBt, pBt, tLb, tIc, tTx, bBg, bTx, seal]) { if (C.mats && (x === tIc || x === tTx)) continue; x.__dx = x.x; x.setX(x.x + 24); x.setAlpha(0); S.tweens.add({ targets: x, x: x.__dx, alpha: 1, duration: 300, delay: 120, ease: "Cubic.easeOut" }) }
  S.__fixScroll?.(o);
  L.say(hello(), "smile"); sfx("sfx-ui-open"); L.draw();
  return L;
}
