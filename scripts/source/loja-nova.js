/* ══ Loja nova (p216.328) ════════════════════════════════════════════════════════════════════════════════════════
   Um painel só para as lojas (mercador da masmorra, vendedor do Refúgio com os pets, herborista e a forja do
   ferreiro), no estilo da referência do Rafael: moldura de couro e ouro, abas COMPRAR / VENDER, categorias na
   lateral, grade de itens com o preço, painel de detalhes com atributos, quantidade − / + e total.
   Peças: assets/pixel-art/ui/loja/ (gerar_loja_ui.py → build_loja_ui.py). Cada loja entrega a lista e a ação
   (adaptadores no fim deste arquivo); o painel cuida do desenho, do toque, do teclado e do controle.
   No Refúgio o foco do controle usa o sistema do próprio Refúgio (__fn com ud/lr); na masmorra, bd.handleKey. ══ */
const __LJ_F = "Georgia, 'Times New Roman', serif";
const __LJ_PC = ["moldura", "carta", "carta-sel", "botao", "aba-on", "aba-off", "fita", "pilula", "detalhe"];
const __LJ_IC = ["i-tudo", "i-armas", "i-armaduras", "i-acessorios", "i-consumiveis", "i-materiais", "i-pets", "i-comprar", "i-vender", "i-moeda", "i-fragmento", "i-melhorias",
  "i-encomendas", "i-pocoes", "i-cobalto", "i-fundir", "m-vitality", "m-might", "m-swiftness", "m-precision", "m-fortune", "m-alchemy", "m-satchel", "m-hammer"];
const __ljL = (a, b, c) => { try { return __L3(a, b, c) } catch (e) { return a } };
{const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath("");
  for (const n of [...__LJ_PC, ...__LJ_IC]) this.textures.exists("lj-" + n) || L.image("lj-" + n, `assets/pixel-art/ui/loja/${n}.png`);
  L.setPath(op) } catch (e) {} return r }}
/* categoria de um item do jogo */
function __ljCat(it) {
  const t = it?.type, s = it?.slot;
  if (t === "potion" || t === "consumable") return "con";
  if (t === "material" || t === "gem") return "mat";
  if (s === "weapon" || t === "weapon") return "arm";
  if (s === "accessory" || t === "accessory" || t === "ring" || t === "amulet") return "ace";
  if (s === "armor" || s === "helmet" || s === "boots" || s === "offhand" || t === "armor" || t === "shield") return "def";
  return "mat";
}
const __LJ_CATS = () => ({ arm: [__ljL("Armas", "Weapons", "Armas"), "lj-i-armas"], def: [__ljL("Armaduras", "Armor", "Armaduras"), "lj-i-armaduras"],
  ace: [__ljL("Acessórios", "Accessories", "Accesorios"), "lj-i-acessorios"], con: [__ljL("Consumíveis", "Consumables", "Consumibles"), "lj-i-consumiveis"],
  mat: [__ljL("Materiais", "Materials", "Materiales"), "lj-i-materiais"] });
const __LJ_STN = { attackRangeAdd: ["Alcance", "Range", "Alcance"], cooldownReduction: ["Recarga", "Cooldown", "Recarga"], maxResource: ["Recurso", "Resource", "Recurso"],
  magicDamage: ["Poder mágico", "Magic power", "Poder mágico"], critChance: ["Crítico", "Critical", "Crítico"], critMult: ["Dano crítico", "Crit damage", "Daño crítico"], attackSpeed: ["Velocidade de ataque", "Attack speed", "Vel. de ataque"] };
const __LJ_SLOT = { weapon: ["Arma", "Weapon", "Arma"], armor: ["Armadura", "Armor", "Armadura"], helmet: ["Elmo", "Helmet", "Yelmo"], boots: ["Botas", "Boots", "Botas"], offhand: ["Escudo", "Shield", "Escudo"],
  accessory: ["Acessório", "Accessory", "Accesorio"], potion: ["Poção", "Potion", "Poción"], material: ["Material", "Material", "Material"] };
/* atributos de um item do jogo (e a diferença para o que está equipado no mesmo espaço) */
function __ljStats(it, eq) {
  const o = [], st = it?.stats || {}, cur = eq?.stats || {};
  for (const [k, v] of Object.entries(st)) { if (!v) continue; let lb = k; try { lb = Ca(k) } catch (e) {} const d = eq ? v - (cur[k] || 0) : 0;
    if (/[a-z][A-Z]/.test(String(lb)) || lb === k) lb = __LJ_STN[k] ? __ljL(...__LJ_STN[k]) : String(lb);
    o.push([String(lb).toUpperCase(), `+${v}`, d > 0 ? `▲${d}` : d < 0 ? `▼${-d}` : ""]) }
  if (it?.heal) o.push([__ljL("CURA", "HEALS", "CURA"), `+${it.heal}`, ""]);
  return o.slice(0, 4);
}
function __ljIcon(S, it) {   // [textura, quadro] do ícone de um item do jogo (o desenho em alta quando existe)
  try { if (S.textures.exists("items-hd") && S.textures.get("items-hd").has(it.id)) return ["items-hd", it.id] } catch (e) {}
  return [S.textures.exists(it?.icon) ? it.icon : "lj-i-tudo", void 0];
}
/* ── o painel ── */
function __lojaAbrir(S, C) {
  if (C.med && typeof __lojaMed === "function") { try { return __lojaMed(S, C) } catch (e) { console.warn("[loja-med]", e) } }
  const HUB = !!C.hub, W0 = 600, H0 = 336, PX = Math.round(_ / 2 - W0 / 2), PY = Math.round((st - H0) / 2);
  const o = HUB ? S.add.container(S.__ox || 0, S.__oy || 0).setDepth(9800).setScrollFactor(0).setScale(S.__us || 1) : S.add.container(0, 0).setDepth(730);
  const add = (...a) => { for (const x of a) { HUB && x.setScrollFactor?.(0); o.add(x) } return a[0] };   // na masmorra a câmera da interface já cuida (sem fixar)
  const T = (x, y, s, sz = 10, col = "#3b2416", ex = {}) => add(S.add.text(x, y, s, { fontFamily: __LJ_F, fontStyle: "bold", fontSize: sz + "px", color: col, ...ex }));
  const IM = (x, y, k, f) => add(S.add.image(x, y, S.textures.exists(k) ? k : "__DEFAULT", f));
  const NS = (x, y, k, w, h, a, b) => { let n; try { n = S.add.nineslice(x, y, k, void 0, w * 2, h * 2, a, a, b ?? a, b ?? a).setOrigin(0).setScale(.5) } catch (e) { n = S.add.image(x, y, k).setOrigin(0).setDisplaySize(w, h) } return add(n) };
  const L = window.__ljLast = { o, C, tab: "buy", cat: C.cat0 || "all", sel: 0, top: 0, q: 1, zone: "grid", zi: 0, ask: null, open: !0 };
  const bg = add(S.add.rectangle(_ / 2, st / 2, _ * 1.4, st * 1.4, 0x0a0604, .72).setInteractive());
  NS(PX, PY, "lj-moldura", W0, H0, 34);
  // ── abas e dinheiro ──
  const tabs = [];
  const MX0 = PX + W0 - (HUB ? 262 : 196), NT = 1 + (C.sell ? 1 : 0) + (C.tabs || []).length, TW = Math.min(108, Math.floor((MX0 - PX - 20) / NT) - 4);
  const mkTab = (id, lbl, ic, fn) => { const i = tabs.length, x = PX + 16 + i * (TW + 4), y = PY - 2;
    const on = IM(x, y, "lj-aba-on").setOrigin(0).setDisplaySize(TW, 26), off = IM(x, y, "lj-aba-off").setOrigin(0).setDisplaySize(TW, 26);
    const im = IM(x + 17, y + 13, ic).setDisplaySize(19, 19), t = T(x + 30, y + 13, lbl, TW < 100 ? 10 : 11, "#3b2416").setOrigin(0, .5); try { __fit(t, TW - 35) } catch (e) {}
    const z = add(S.add.zone(x, y, TW, 26).setOrigin(0).setInteractive({ useHandCursor: !0 }));
    z.on("pointerdown", () => fn()); tabs.push({ id, on, off, t, z }); return z };
  mkTab("buy", C.buyLabel || __ljL("Comprar", "Buy", "Comprar"), "lj-i-comprar", () => L.setTab("buy"));
  C.sell && mkTab("sell", __ljL("Vender", "Sell", "Vender"), "lj-i-vender", () => L.setTab("sell"));
  for (const e of C.tabs || []) mkTab("x", e.label, e.ic, () => { L.close(); e.fn() });
  /* o botão START do Refúgio fica no canto de cima à direita: dinheiro e ✕ ficam antes dele */
  IM(MX0, PY - 1, "lj-pilula").setOrigin(0).setDisplaySize(140, 26);
  const mIc = IM(MX0 + 20, PY + 12, "lj-i-moeda").setDisplaySize(20, 20), mTx = T(MX0 + 128, PY + 5, "", 13, "#f6e7c8").setOrigin(1, 0);
  const xB = T(MX0 + 160, PY + 12, "✕", 14, "#e8c872", { backgroundColor: "#2b1810", padding: { x: 7, y: 3 } }).setOrigin(.5).setInteractive({ useHandCursor: !0 });
  xB.on("pointerdown", () => L.close()); xB.on("pointerover", () => xB.setColor("#ffffff")); xB.on("pointerout", () => xB.setColor("#e8c872"));
  // ── lateral: título e categorias ──
  const SX = PX + 20, SW = 132;
  T(SX + SW / 2, PY + 30, C.title || "", 12, "#ffd24a").setOrigin(.5, 0);
  C.sub && T(SX + SW / 2, PY + 46, C.sub, 8, "#c8b48a", { fontStyle: "italic", align: "center", wordWrap: { width: SW - 6 } }).setOrigin(.5, 0);
  /* categorias: só as que têm algo na aba aberta (mais "Tudo" quando há mais de uma) */
  const CY0 = PY + (C.sub ? 76 : 56); let cats = [], catUi = [];
  const rawList = () => (L.tab === "sell" ? C.sell?.list?.() : C.buy.list()) || [];
  const mkCats = () => {
    for (const u of catUi) for (const x of [u.rib, u.ln, u.im, u.t, u.z]) x.destroy();
    const has = new Set(rawList().map(e => e.cat)), C0 = (C.cats || []).filter(c => has.has(c.id));
    cats = C0.length > 1 ? [{ id: "all", label: __ljL("Tudo", "All", "Todo"), ic: "lj-i-tudo" }, ...C0] : C0;
    if (!cats.some(c => c.id === L.cat)) L.cat = cats[0]?.id ?? "all";
    const RH = Math.min(26, Math.floor((PY + 226 - CY0) / Math.max(1, cats.length)));
    catUi = cats.map((c, i) => { const y = CY0 + i * RH;
      const rib = IM(SX - 4, y, "lj-fita").setOrigin(0).setDisplaySize(SW + 8, RH - 2), ln = add(S.add.rectangle(SX + 6, y + RH - 1, SW - 12, 1, 0x8a6a3a, .5).setOrigin(0));
      const im = IM(SX + 15, y + (RH - 2) / 2, c.ic).setDisplaySize(20, 20), t = T(SX + 30, y + (RH - 2) / 2, c.label, RH < 22 ? 10 : 11, "#e8dcc0").setOrigin(0, .5);
      const z = add(S.add.zone(SX - 4, y, SW + 8, RH - 2).setOrigin(0).setInteractive({ useHandCursor: !0 }));
      z.on("pointerdown", () => { L.cat = c.id; L.sel = 0; L.top = 0; L.focus("cats", i); L.draw() });
      return { c, rib, ln, im, t, z } });
    HUB && S.__fixScroll?.(o);
  };
  add(S.add.rectangle(PX + 160, PY + 30, 1, 192, 0x8a6a3a, .6).setOrigin(0));
  // ── grade ──
  const GX = PX + 170, GY = PY + 30, CS = 62, GP = 5, COLS = 6, ROWS = 3, ICM = 44;   // p216.329: cartas e ícones maiores, como na referência
  const empty = T(GX + (COLS * (CS + GP)) / 2, GY + 80, "", 11, "#c8b48a", { fontStyle: "italic" }).setOrigin(.5);
  const cells = [];
  for (let r = 0; r < ROWS; r++) for (let c = 0; c < COLS; c++) { const x = GX + c * (CS + GP), y = GY + r * (CS + GP), k = cells.length;
    const cd = IM(x + CS / 2, y + CS / 2, "lj-carta").setDisplaySize(CS, CS), cs = IM(x + CS / 2, y + CS / 2, "lj-carta-sel").setDisplaySize(CS * 1.13, CS * 1.11);
    const ic = IM(x + CS / 2, y + CS / 2 - 6, "lj-i-tudo"), pi = IM(x + 14, y + CS - 10, "lj-i-moeda").setDisplaySize(11, 11);
    const pt = T(x + 21, y + CS - 16, "", 9, "#3b2416"), bd = T(x + CS - 4, y + 3, "", 7, "#2f5a2a").setOrigin(1, 0);
    const z = add(S.add.zone(x, y, CS, CS).setOrigin(0).setInteractive({ useHandCursor: !0 }));
    z.on("pointerdown", () => { const n = L.top * COLS + k; if (n >= L.list().length) return; const pad = S.__fnByPad; L.sel = n; L.q = 1; L.ask = null; L.focus(pad ? "det" : "grid", pad ? 99 : k); L.draw() });
    z.on("pointerover", () => cd.setAlpha(.86)); z.on("pointerout", () => cd.setAlpha(1));
    cells.push({ cs, cd, ic, pi, pt, bd, z }) }
  const sbT = add(S.add.graphics()), sbH = add(S.add.graphics());
  // ── detalhes ──
  const DX = PX + 18, DY = PY + 232, DW = W0 - 36, DH = 92;
  NS(DX, DY, "lj-detalhe", DW, DH, 26);
  const dBox = IM(DX + 46, DY + DH / 2, "lj-carta").setDisplaySize(72, 72);
  const dIc = IM(DX + 46, DY + DH / 2 - 1, "lj-i-tudo"), dNm = T(DX + 90, DY + 10, "", 13), dTp = T(DX + 366, DY + 12, "", 9, "#5a4030", { fontStyle: "normal" }).setOrigin(1, 0);
  add(S.add.rectangle(DX + 90, DY + 28, 278, 1, 0x8a6a3a, .7).setOrigin(0));
  const dDs = T(DX + 90, DY + 32, "", 9, "#4a3020", { fontStyle: "normal", wordWrap: { width: 276 }, lineSpacing: 1 });
  add(S.add.rectangle(DX + 90, DY + 66, 278, 1, 0x8a6a3a, .5).setOrigin(0));
  const dSt = T(DX + 90, DY + 70, "", 9, "#2f5a2a"), dCmp = T(DX + 368, DY + 70, "", 9, "#2f6a2a").setOrigin(1, 0);
  add(S.add.rectangle(DX + 378, DY + 10, 1, DH - 20, 0x8a6a3a, .6).setOrigin(0));
  const RX = DX + 388, RW = DW - 398;
  const qLb = T(RX, DY + 8, __ljL("Quantidade", "Quantity", "Cantidad"), 10);
  const sq = (x, s, fn) => { const b = T(x, DY + 34, s, 13, "#3b2416", { backgroundColor: "#e8cf9a", padding: { x: 7, y: 0 } }).setOrigin(.5).setInteractive({ useHandCursor: !0 }); b.on("pointerdown", fn); return b };
  const qBg = add(S.add.rectangle(RX + RW / 2, DY + 34, 52, 18, 0x2b1810).setStrokeStyle(1, 0xb8862f)), qTx = T(RX + RW / 2, DY + 34, "1", 12, "#f6e7c8").setOrigin(.5);
  const mB = sq(RX + 14, "−", () => L.setQ(L.q - 1)), pB = sq(RX + RW - 14, "+", () => L.setQ(L.q + 1));
  const tLb = T(RX, DY + 48, __ljL("Total", "Total", "Total"), 10), tIc = IM(RX + RW - 60, DY + 55, "lj-i-moeda").setDisplaySize(12, 12), tTx = T(RX + RW, DY + 48, "", 12).setOrigin(1, 0);
  const bBg = IM(RX + RW / 2, DY + 77, "lj-botao").setDisplaySize(RW + 6, 22), bIc = IM(RX + 20, DY + 77, "lj-i-comprar").setDisplaySize(14, 14);
  const bTx = T(RX + RW / 2 + 8, DY + 77, "", 11).setOrigin(.5), bZ = add(S.add.zone(RX - 3, DY + 66, RW + 6, 22).setOrigin(0).setInteractive({ useHandCursor: !0 }));
  bZ.on("pointerdown", () => L.ok()); bZ.on("pointerover", () => bBg.setTint(0xfff0c0)); bZ.on("pointerout", () => bBg.clearTint());
  const msg = T(GX + (COLS * (CS + GP)) / 2, GY + ROWS * (CS + GP) - 4, "", 10, "#8ae0b0", { backgroundColor: "#1a120bcc", padding: { x: 8, y: 2 } }).setOrigin(.5, 0).setVisible(!1);
  const hl = add(S.add.graphics());
  /* ── lógica ── */
  L.list = () => { const a = rawList(); return L.cat === "all" || !cats.length ? a : a.filter(e => e.cat === L.cat) };
  L.cur = () => L.list()[L.sel] || null;
  L.setTab = t => { if (L.tab === t) return; L.tab = t; L.sel = 0; L.top = 0; L.q = 1; L.ask = null; L.cat = "all"; mkCats(); L.draw(); S.game.audioEngine?.sfx?.("sfx-ui-tab") };
  L.tabStep = d => { const ids = tabs.filter(t => t.id !== "x").map(t => t.id); if (ids.length < 2) return; const i = ids.indexOf(L.tab); L.setTab(ids[((i + d) % ids.length + ids.length) % ids.length]); L.focus("grid", 0); L.draw() };
  L.setQ = v => { const e = L.cur(); if (!e) return; L.q = Math.max(1, Math.min(e.q || 1, v)); L.ask = null; L.draw() };
  L.say = (s, col = "#8ae0b0") => { msg.setText(s).setColor(col).setVisible(!!s); S.tweens.killTweensOf(msg); msg.setAlpha(1); s && S.tweens.add({ targets: msg, alpha: 0, delay: 1800, duration: 400, onComplete: () => msg.setVisible(!1) }) };
  L.ok = () => {
    const e = L.cur(); if (!e) return;
    if (e.lock) { L.say(e.lock, "#e08a7a"); S.game.audioEngine?.sfx?.("sfx-door-locked"); return }
    if (e.confirm && L.ask !== e.k) { L.ask = e.k; L.draw(); S.game.audioEngine?.sfx?.("sfx-ui-tab"); return }
    L.ask = null; let r = null;
    try { r = C.act(e, L.q, L.tab) } catch (err) { console.warn("[loja]", err); r = { ok: !1, msg: "!" } }
    if (r?.msg) L.say(r.msg, r.ok ? "#8ae0b0" : "#e08a7a");
    S.game.audioEngine?.sfx?.(r?.ok ? "sfx-item-pickup" : "sfx-event-refuse");
    if (r?.ok) { mkCats(); const n = L.list().length; L.sel = Math.min(L.sel, Math.max(0, n - 1)); L.q = 1; C.after?.(e) }
    L.draw();
  };
  L.close = () => { if (!L.open) return; L.open = !1; try { o.destroy() } catch (e) {} if (HUB) { S.panel === o && (S.panel = null); S.__fn = null; S.__busy = !1; S.__hs = null; S.refreshFragments?.() } C.onClose?.() };
  /* foco (teclado / controle): abas · categorias · grade · detalhes */
  const zoneItems = () => ({ tabs: [...tabs.map(t => t.z), xB], cats: catUi.map(c => c.z), grid: cells.map(c => c.z), det: [mB, pB, bZ].filter(b => b.visible) });
  L.focus = (z, i) => { const Z = zoneItems()[z]; if (!Z?.length) return; L.zone = z; L.zi = Math.max(0, Math.min(Z.length - 1, i)) };
  L.nav = (dx, dy) => {
    const n = L.list().length, Z = zoneItems();
    if (L.zone === "grid") {
      if (!n) { if (dy < 0) L.focus("tabs", 0); else if (dx < 0 && cats.length) L.focus("cats", cats.findIndex(c => c.id === L.cat)); return L.draw() }
      let s = L.sel, c = s % COLS;
      if (dx < 0 && c === 0) { if (cats.length) L.focus("cats", Math.max(0, cats.findIndex(q => q.id === L.cat))); return L.draw() }
      if (dy < 0 && s < COLS) { L.focus("tabs", tabs.findIndex(t => t.id === L.tab)); return L.draw() }
      if (dy > 0 && s + COLS >= n && Math.floor(s / COLS) === Math.floor((n - 1) / COLS)) { L.focus("det", 99); return L.draw() }
      s = Math.max(0, Math.min(n - 1, s + dx + dy * COLS)); s !== L.sel && (L.sel = s, L.q = 1, L.ask = null);
      L.zi = s - L.top * COLS; return L.draw();
    }
    if (L.zone === "cats") { if (dx > 0) { L.focus("grid", 0); return L.draw() } if (dy < 0 && L.zi === 0) { L.focus("tabs", 0); return L.draw() }
      if (dy) { const i = Math.max(0, Math.min(Z.cats.length - 1, L.zi + dy)); L.zi = i; L.cat = cats[i].id; L.sel = 0; L.top = 0 } return L.draw() }
    if (L.zone === "tabs") { if (dy > 0) { L.focus("grid", 0); return L.draw() } if (dx) L.zi = (L.zi + dx + Z.tabs.length) % Z.tabs.length; return L.draw() }
    if (L.zone === "det") { if (dy < 0) { L.focus("grid", 0); return L.draw() } if (dx) { const d0 = Z.det[L.zi]; if ((d0 === mB || d0 === pB) && dy === 0 && false) {} L.zi = Math.max(0, Math.min(Z.det.length - 1, L.zi + dx)) } return L.draw() }
  };
  L.enter = () => { const it = zoneItems()[L.zone]?.[L.zi]; if (!it) return; if (L.zone === "grid") { L.focus("det", 99); return L.draw() } it.emit("pointerdown", { x: it.x, y: it.y }, 0, 0, { stopPropagation() {} }) };
  /* no Refúgio: o foco do controle/teclado é o __fn do próprio Refúgio, com ud/lr chamando a navegação daqui */
  const syncFn = () => { if (!HUB || !L.open) return; const all = [], Z = zoneItems(); for (const k of ["tabs", "cats", "grid", "det"]) all.push(...Z[k]);
    const cur = Z[L.zone]?.[L.zi]; S.__fn = { o, items: all, sel: Math.max(0, all.indexOf(cur)), close: xB, lr: d => L.nav(d, 0), ud: d => L.nav(0, d), tab: d => L.tabStep(d) };
    if (!S.__fnHl?.active || S.__fnHl.parentContainer !== o) { S.__fnHl = S.add.graphics().setScrollFactor(0); o.add(S.__fnHl) } else o.bringToTop(S.__fnHl);
    S.__padPv = { a: !0, x: !0, s: !0, u: !0, d: !0, l: !0, r: !0 }; S.__fnDraw?.() };
  L.key = k => { if (!L.open) return !1;
    if (k === "ArrowUp") L.nav(0, -1); else if (k === "ArrowDown") L.nav(0, 1); else if (k === "ArrowLeft") L.nav(-1, 0); else if (k === "ArrowRight") L.nav(1, 0);
    else if (k === "Enter") L.enter(); else if (k === "Escape") L.close(); else if (k === "q" || k === "Q") L.tabStep(-1); else if (k === "e" || k === "E") L.tabStep(1); else return !1; return !0 };
  /* dica de botões (segue o aparelho: controle, teclado ou toque) */
  const hint = T(PX + W0 / 2, PY + H0 + 2, "", 8, "#c8b48a", { fontStyle: "normal" }).setOrigin(.5, 0);
  const hintTxt = () => { try { return __navH(`✥ ${__ljL("navegar", "navigate", "navegar")}   ${__padL(0)} ${__ljL("escolher", "choose", "elegir")}   ${__padL(1)} ${__ljL("fechar", "close", "cerrar")}${tabs.length > 1 ? `   ${__padL(4)}/${__padL(5)} ${__ljL("abas", "tabs", "pestañas")}` : ""}`,
      `↑↓←→ ${__ljL("navegar", "navigate", "navegar")}   ENTER ${__ljL("escolher", "choose", "elegir")}   ESC ${__ljL("fechar", "close", "cerrar")}${tabs.length > 1 ? `   Q/E ${__ljL("abas", "tabs", "pestañas")}` : ""}`,
      __ljL("Toque num item para ver; toque no botão para comprar", "Tap an item to view; tap the button to buy", "Toca un objeto para verlo; toca el botón para comprar")) } catch (e) { return "" } };
  hint.setText(hintTxt());
  if (!HUB) { const kq = () => L.open && L.tabStep(-1), ke = () => L.open && L.tabStep(1); S.input.keyboard?.on("keydown-Q", kq); S.input.keyboard?.on("keydown-E", ke); o.once("destroy", () => { S.input.keyboard?.off("keydown-Q", kq); S.input.keyboard?.off("keydown-E", ke) }) }
  L.draw = () => {
    if (!L.open) return;
    const all = L.list(), n = all.length; L.sel = Math.max(0, Math.min(L.sel, n - 1));
    const sr = Math.floor(L.sel / COLS); if (sr < L.top) L.top = sr; if (sr >= L.top + ROWS) L.top = sr - ROWS + 1; L.top = Math.max(0, Math.min(L.top, Math.max(0, Math.ceil(n / COLS) - ROWS)));
    if (L.zone === "grid") L.zi = L.sel - L.top * COLS;
    for (const t of tabs) { const on = t.id === L.tab; t.on.setVisible(on); t.off.setVisible(!on); t.t.setColor(on ? "#3b2416" : "#e8dcc0") }
    const m = C.money?.() || { n: 0 }; mTx.setText(String(m.n)); m.ic && mIc.setTexture(m.ic); mIc.setDisplaySize(20, 20).setTint(m.tint ?? 0xffffff);
    catUi.forEach(u => { const on = u.c.id === L.cat; u.rib.setVisible(on); u.ln.setVisible(!on); u.t.setColor(on ? "#3b2416" : "#e8dcc0") });
    cells.forEach((c, k) => { const i = L.top * COLS + k, e = all[i];
      for (const x of [c.cd, c.ic, c.pi, c.pt, c.bd]) x.setVisible(!!e); c.cs.setVisible(!!e && i === L.sel); c.z.input && (c.z.input.enabled = !!e);
      if (!e) return;
      c.ic.setTexture(S.textures.exists(e.ic) ? e.ic : "lj-i-tudo", e.fr); const sc = Math.min(ICM / c.ic.width, ICM / c.ic.height); c.ic.setScale(e.ics ? e.ics * ICM / 30 : sc);
      e.tint != null ? c.ic.setTint(e.tint) : c.ic.clearTint(); c.ic.setAlpha(e.lock ? .45 : 1);
      const hasP = e.price != null && e.price !== ""; c.pi.setVisible(hasP).setTexture(e.pic || m.ic || "lj-i-moeda").setDisplaySize(11, 11).setTint(e.pict ?? m.tint ?? 0xffffff);
      c.pt.setText(hasP ? String(e.price) : (e.tag || "")).setColor(e.dim ? "#a0402a" : "#3b2416").setFontSize(hasP ? 9 : 8).setX(hasP ? c.pi.x + 7 : c.cd.x - 27); try { __fit(c.pt, hasP ? 40 : 54) } catch (er) {}
      c.bd.setText(e.badge || "").setColor(e.badgeCol || "#2f5a2a") });
    empty.setText(n ? "" : L.tab === "sell" ? __ljL("Nada para vender.", "Nothing to sell.", "Nada que vender.") : __ljL("Nada por aqui.", "Nothing here.", "Nada por aquí."));
    sbT.clear(); sbH.clear(); const rowsN = Math.ceil(n / COLS);
    if (rowsN > ROWS) { const tx = GX + COLS * (CS + GP) - 1, th = ROWS * (CS + GP) - GP, hh = Math.max(14, th * ROWS / rowsN), hy = GY + (th - hh) * L.top / (rowsN - ROWS);
      sbT.fillStyle(0x1a120b, .6).fillRoundedRect(tx, GY, 4, th, 2); sbH.fillStyle(0xd8a64a, 1).fillRoundedRect(tx, hy, 4, hh, 2) }
    const e = L.cur();
    for (const x of [dBox, dIc, dNm, dTp, dDs, dSt, dCmp, qLb, qBg, qTx, mB, pB, tLb, tIc, tTx, bBg, bIc, bTx, bZ]) x.setVisible(!!e);
    if (e) {
      dIc.setTexture(S.textures.exists(e.ic) ? e.ic : "lj-i-tudo", e.fr); dIc.setScale(Math.min(56 / dIc.width, 56 / dIc.height)); e.tint != null ? dIc.setTint(e.tint) : dIc.clearTint(); dIc.setAlpha(e.lock ? .5 : 1);
      dNm.setText(e.name || "").setColor(e.col || "#3b2416"); try { __fit(dNm, 270 - Math.min(140, dTp.width)) } catch (er) {}
      dTp.setText(e.type || ""); dDs.setText(e.desc || "");
      const s = (e.stats || []).slice(0, 3); dSt.setText(s.map(q => `${q[0]} ${q[1]}${q[2] ? " " + q[2] : ""}`.trim()).join("   ")); dCmp.setText(""); try { __fit(dSt, 276) } catch (er) {}
      const qm = Math.max(1, e.q || 1); L.q = Math.min(L.q, qm);
      const multi = qm > 1; qLb.setVisible(multi); qBg.setVisible(multi); qTx.setVisible(multi).setText(String(L.q)); mB.setVisible(multi); pB.setVisible(multi);
      mB.setAlpha(L.q > 1 ? 1 : .4); pB.setAlpha(L.q < qm ? 1 : .4);
      const has = e.price != null && e.price !== "" && !isNaN(+e.price);
      tLb.setVisible(has); tIc.setVisible(has).setTexture(e.pic || m.ic || "lj-i-moeda").setDisplaySize(12, 12).setTint(e.pict ?? m.tint ?? 0xffffff); tTx.setVisible(has).setText(has ? String(+e.price * L.q) : "");
      tIc.setX(tTx.x - tTx.width - 9);
      const asking = L.ask === e.k;
      bTx.setText(asking ? __ljL("Confirmar?", "Confirm?", "¿Confirmar?") : e.btn || (L.tab === "sell" ? __ljL("Vender", "Sell", "Vender") : C.buyLabel || __ljL("Comprar", "Buy", "Comprar")));
      bIc.setTexture(L.tab === "sell" ? "lj-i-vender" : "lj-i-comprar").setDisplaySize(14, 14).setVisible(!e.btn);
      bBg.setAlpha(e.lock || e.done ? .55 : 1); asking ? bBg.setTint(0xffb08a) : bBg.clearTint();
    }
    // destaque do foco fora do Refúgio (no Refúgio quem desenha é o __fnDraw)
    hl.clear();
    if (!HUB && !(L.zone === "grid" && !n)) { const it = zoneItems()[L.zone]?.[L.zi]; if (it) { const w = it.displayWidth || it.width, h = it.displayHeight || it.height, x = it.x - w * (it.originX ?? 0), y = it.y - h * (it.originY ?? 0);
      hl.lineStyle(2, 0xffe08a, 1).strokeRoundedRect(x - 2, y - 2, w + 4, h + 4, 4) } }
    if (L.zone === "det") { const Z = zoneItems().det; L.zi = Math.min(L.zi, Z.length - 1) }
    syncFn();
  };
  /* rolagem: roda do mouse e arrastar o dedo na grade */
  const wheel = (p, ob, dx, dyw) => { if (!L.open) return; const n = L.list().length, rowsN = Math.ceil(n / COLS); if (rowsN <= ROWS) return;
    L.top = Math.max(0, Math.min(rowsN - ROWS, L.top + Math.sign(dyw))); L.sel = Math.max(L.top * COLS, Math.min(L.sel, (L.top + ROWS) * COLS - 1, n - 1)); L.draw() };
  S.input.on("wheel", wheel); o.once("destroy", () => S.input.off("wheel", wheel));
  if (HUB) { S.__fixScroll?.(o); S.panel = o; S.panelRows = null; S.__busy = !0 }
  mkCats(); o.bringToTop(hl);
  L.focus("grid", 0); L.draw(); S.game.audioEngine?.sfx?.("sfx-ui-open");
  return L;
}

/* ══ adaptadores ══════════════════════════════════════════════════════════════════════════════════════════════ */
/* item do save (id, raridade, semente) → item completo, para mostrar e vender no Refúgio */
function __ljFull(s) { try { const it = Bh.prototype.__mk0.call({ scene: null }, s.id, s.rarity || "COMMON"); try { const u = __itemUnique(it, s.seed); return { ...u, ...s, stats: s.stats || u.stats } } catch (e) { return { ...it, ...s } } } catch (e) { return { ...s, name: Xt[s.id]?.name || s.id, icon: Xt[s.id]?.icon, value: Xt[s.id]?.value || 1 } } }
const __ljRarCol = r => { try { return es(bt[r].color) } catch (e) { return "#3b2416" } };
const __ljRarNm = r => { try { return St(`rar.${r}`, bt[r].name) } catch (e) { return r || "" } };
const __ljDark = c => { try { const n = parseInt(String(c).slice(1), 16), rgb = [n >> 16 & 255, n >> 8 & 255, n & 255], lum = rgb[0] * .3 + rgb[1] * .59 + rgb[2] * .11, k = Math.min(.62, 95 / Math.max(1, lum));
  return "#" + rgb.map(v => Math.round(v * k).toString(16).padStart(2, "0")).join("") } catch (e) { return c } };   // escurece a cor da raridade até dar para ler no pergaminho
/* entrada da grade para um item do jogo */
function __ljItemEntry(S, it, price, eq, extra = {}) {
  const [ic, fr] = __ljIcon(S, it), sk = it.slot || it.type, slotNm = __LJ_SLOT[sk] ? __ljL(...__LJ_SLOT[sk]) : (sk || "");
  let lock = null; try { const c = S.classDef?.id ?? S.heroId; c && it.slot && !Ee(c, it) && (lock = yi(it)) } catch (e) {}
  return { k: it.uid ?? it.seed ?? it.id, it, cat: __ljCat(it), ic, fr, name: _t(it) || it.name, col: __ljDark(__ljRarCol(it.rarity)), type: `${__ljRarNm(it.rarity)} · ${String(slotNm)}`,
    desc: (it.desc ? St(`idesc.${it.id}`, it.desc) : "") || "", stats: __ljStats(it, eq), price, badge: lock && !extra.sell ? "!" : "", badgeCol: "#a0402a", ...extra, lock: extra.sell ? null : (extra.lock ?? null), lockNote: lock };
}
/* ── 1) mercador da masmorra (bd) ── */
{const SH = bd.prototype.show; bd.prototype.show = function (m) {
  const UIs = this.ui, G = this.gs?.(); if (!G?.inventory || this.__ljOld) return SH.apply(this, arguments);
  this.built || this.build(); this.merchant = m; this.stock = this.buildStock(m); this.open = !0; this.root.setVisible(!1); UIs.game.events.emit("ui:inventory", !0);
  const self = this, eqOf = it => it.slot ? G.inventory.equipment?.[it.slot] : null;
  this.__lj = __lojaAbrir(UIs, { med: 1, dgn: 1, medMsg: 1, medNoLines: 1, medPor: { tex: "merchant-npc", frame: 0, crop: [40, 47, 40, 28] }, medName: String(W("hub.vendor")).toUpperCase(), medTitle: __ljL("MERCADOR", "MERCHANT", "MERCADER"), title: __ljL("MERCADOR", "MERCHANT", "MERCADER"), sub: W("shop.quote"), cats: Object.entries(__LJ_CATS()).map(([id, [label, ic]]) => ({ id, label, ic })),
    money: () => ({ n: G.stats.gold, ic: "lj-i-moeda" }),
    buy: { list: () => (self.stock || []).map(it => __ljItemEntry(G, it, is(it), eqOf(it), { q: 1 })) },
    sell: { list: () => G.inventory.items.filter(q => q && q.type !== "quest").map(it => { const forge = window.__isForgeItem?.(it); return __ljItemEntry(G, it, forge ? "" : wa(it), eqOf(it), { sell: 1, tag: forge ? "—" : "", lock: forge ? __ljL("A forja não compra de volta.", "The forge piece can't be sold.", "La pieza de forja no se vende.") : null }) }) },
    tabs: [{ label: (s => s.charAt(0) + s.slice(1).toLowerCase())(String(W("shop.fuse"))), ic: "lj-i-fundir", fn: () => { self.__ljOld = 1; try { SH.call(self, m); self.setTab("fuse") } finally { self.__ljOld = 0 } } }],
    act: (e, q, tab) => {
      const it = e.it;
      if (tab === "sell") { const v = wa(it); const i = G.inventory.items.indexOf(it); if (i < 0) return { ok: !1 };
        G.inventory.items.splice(i, 1); G.stats.addGold(v); G.inventory.emitChanged?.(); G.requestSave?.(600); return { ok: !0, msg: W("shop.soldFor", { n: v }) } }
      const c = is(it); if (G.stats.gold < c) return { ok: !1, msg: W("g.goldInsufficient") };
      if (it.type === "potion") { if (!G.gainPotion(1)) return { ok: !1, msg: W("g.potionsMax") } }
      else { if (G.inventory.isFull) return { ok: !1, msg: W("g.invFull") }; G.inventory.add(it) }
      G.stats.addGold(-c); self.merchant?.approve?.(); self.stock.splice(self.stock.indexOf(it), 1); G.requestSave?.(600);
      return { ok: !0, msg: it.type === "potion" ? W("g.potionPlus") : W("shop.bought", { name: _t(it) }) } },
    onClose: () => { self.__lj = null; self.open = !1; self.root?.setVisible(!1); UIs.game.events.emit("ui:inventory", !1); try { G.inventory && fi(G) } catch (e) {} } });
  G.audioRef?.play?.("sfx-treasure-room");
}}
{const HK = bd.prototype.handleKey; bd.prototype.handleKey = function (k) { if (this.__lj?.open) return this.__lj.key(k) || !0; return HK.apply(this, arguments) }}
{const CL = bd.prototype.close; bd.prototype.close = function () { if (this.__lj?.open) { this.__lj.close(); return } return CL.apply(this, arguments) }}

/* ── dinheiro e mochila salvos (Refúgio) ── */
function __ljHubBank(S) {
  if (S.fromForest) { const c = __cData(S); if (!c) return null; c.d.player ??= {};
    return { camp: !0, n: () => c.d.player.gold ?? 0, ic: "lj-i-moeda", pay: v => { if ((c.d.player.gold ?? 0) < v) return !1; c.d.player.gold -= v; return __ljSaveC(S, c) },
      gain: v => { c.d.player.gold = (c.d.player.gold ?? 0) + v; return __ljSaveC(S, c) }, items: () => c.d.player.items ||= [], eq: () => c.d.player.equipment || {}, save: () => __ljSaveC(S, c) } }
  const sl = S.game.registry.get("save:slot") ?? 1;
  return { camp: !1, n: () => Xe().fragments || 0, ic: "lj-i-fragmento", pay: v => { const m = Xe(); if ((m.fragments || 0) < v) return !1; m.fragments -= v; tr(m); S.meta = m; S.fragText?.setText?.(`◆ ${m.fragments}`); return !0 },
    gain: v => { const m = Xe(); m.fragments = (m.fragments || 0) + v; tr(m); S.meta = m; S.fragText?.setText?.(`◆ ${m.fragments}`); return !0 },
    items: () => { const e = Nn(sl); return e.ok ? (e.data.player.items || []) : [] }, eq: () => { const e = Nn(sl); return e.ok ? (e.data.player.equipment || {}) : {} },
    drop: it => { const e = Nn(sl); if (!e.ok) return !1; const L = e.data.player.items || [], i = L.findIndex(q => q.id === it.id && (q.seed ?? 0) === (it.seed ?? 0) && q.rarity === it.rarity); if (i < 0) return !1; L.splice(i, 1);
      try { localStorage.setItem(Wt("endless", sl), JSON.stringify(e.data)) } catch (er) { return !1 } return !0 } };
}
function __ljSaveC(S, c) { try { localStorage.setItem(Wt("campaign", c.sl), JSON.stringify(c.d)); S.refreshFragments?.(); return !0 } catch (e) { return !1 } }
/* aba VENDER do Refúgio: itens da mochila salva (a campanha paga em ouro; o Infinito, em fragmentos) */
function __ljHubSell(S) {
  return { list: () => { const B = __ljHubBank(S); if (!B) return []; const eq = B.eq();
    return B.items().filter(s => s && Xt[s.id] && Xt[s.id].type !== "quest" && !Xt[s.id].questItem && !s.uniqueForge && !Xt[s.id].uniqueForge).map(s => { const it = __ljFull(s), g = wa(it);
      return __ljItemEntry(S, it, B.camp ? g : Math.max(1, Math.round(g / 12)), it.slot ? (eq[it.slot] ? __ljFull(eq[it.slot]) : null) : null, { sell: 1, src: s, k: `${s.id}:${s.seed ?? 0}:${s.rarity}` }) }) },
    act: e => { const B = __ljHubBank(S); if (!B) return { ok: !1 }; const v = +e.price;
      if (B.camp) { const L = B.items(), i = L.indexOf(e.src); if (i < 0) return { ok: !1 }; L.splice(i, 1); B.gain(v) } else { if (!B.drop(e.src)) return { ok: !1 }; B.gain(v) }
      return { ok: !0, msg: __ljL(`Vendido por ${v}`, `Sold for ${v}`, `Vendido por ${v}`) } } };
}
const __ljAct = (buyFn, sell) => (e, q, tab) => tab === "sell" ? sell.act(e, q) : buyFn(e, q);

/* ── 2) herborista ── */
Fl.prototype.__hsOpen = function () {
  if (this.panel) return; const S = this, END = !this.fromForest, sell = __ljHubSell(S);
  const ks = END ? __HBK : ["c", ...__HBK];
  __lojaAbrir(S, { hub: 1, med: 1, medTitle: __ljL("HERBALISTA", "HERBALIST", "HERBOLARIA"), medName: "SARAH", title: "SARAH", sub: __ljL("Leve quantas precisar. O caldeirão nunca esvazia.", "Take as many as you need. The cauldron never runs dry.", "Lleva cuantas necesites. El caldero nunca se vacía."),
    cats: [{ id: "con", label: __ljL("Poções", "Potions", "Pociones"), ic: "lj-i-pocoes" }, ...Object.entries(__LJ_CATS()).filter(([k]) => k !== "con").map(([id, [label, ic]]) => ({ id, label, ic }))],
    money: () => { const B = __ljHubBank(S); return { n: B?.n() ?? 0, ic: B?.ic || "lj-i-moeda" } },
    buy: { list: () => { const H = S.__hbStore(); return ks.map(k => { const room = k === "c" ? Math.max(0, (H?.max ?? 0) - (H?.run ?? 0)) : 99, own = k === "c" ? H?.run ?? 0 : H?.h?.[k] ?? 0;
      return { k, cat: "con", ic: __hbIcon(k), name: k === "c" ? __ljL("Poção de Vida", "Health Potion", "Poción de Vida") : __hbName(k), col: "#3b2416",
        type: __ljL("Consumível", "Consumable", "Consumible"), desc: k === "c" ? __ljL("Poção normal — vai direto para o slot 1.", "Normal potion — goes straight to slot 1.", "Poción normal — va directo a la ranura 1.") : __hbDesc(k),
        stats: [[__ljL("NA BOLSA", "OWNED", "TIENES"), String(own), ""]], price: S.__hbPrice(k), q: Math.max(1, Math.min(10, room)), badge: own ? "x" + own : "", dim: (H?.money ?? 0) < S.__hbPrice(k),
        lock: k === "c" && room <= 0 ? __ljL("O slot 1 já está cheio.", "Slot 1 is already full.", "La ranura 1 ya está llena.") : null } }) } },
    sell, act: __ljAct((e, Q) => { const H = S.__hbStore(); if (!H) return { ok: !1 }; const k = e.k; if (k === "c") Q = Math.min(Q, H.max - H.run);
      if (Q <= 0) return { ok: !1, msg: __ljL("O slot 1 já está cheio.", "Slot 1 is already full.", "La ranura 1 ya está llena.") };
      const c = S.__hbPrice(k) * Q; if (H.money < c) return { ok: !1, msg: H.end ? __ljL("Fragmentos insuficientes.", "Not enough fragments.", "Fragmentos insuficientes.") : __ljL("Ouro insuficiente.", "Not enough gold.", "Oro insuficiente.") };
      k === "c" ? H.addRun(Q) : H.h[k] = (H.h[k] | 0) + Q; if (!H.pay(c)) return { ok: !1, msg: __ljL("Não foi possível salvar.", "Could not save.", "No se pudo guardar.") };
      try { S.refreshFragments() } catch (er) {} return { ok: !0, msg: `+${Q} ${e.name}` } }, sell) });
};

/* ── 3) vendedor do Refúgio: melhorias e pets ── */
const __LJ_MIC = { VITALITY: "lj-m-vitality", MIGHT: "lj-m-might", SWIFTNESS: "lj-m-swiftness", PRECISION: "lj-m-precision", FORTUNE: "lj-m-fortune", ALCHEMY: "lj-m-alchemy", SATCHEL: "lj-m-satchel", HAMMER: "lj-m-hammer" };
function __ljUpgEntries(S, ids) {
  S.meta = S.fromForest ? (__cmeta?.(S) || S.meta) : Xe();
  return ids.filter(id => Ms[id]).map(id => { const t = Ms[id], lv = S.meta?.upgrades?.[id] ?? 0, max = lv >= t.max, w = W(`meta.${id}`), [nm, ds] = w !== `meta.${id}` ? w.split("|") : [t.name, t.desc];
    const pr = max ? "" : S.fromForest ? __cCost(t, lv) : er(t, lv);
    return { k: "u:" + id, id, cat: "upg", ic: __LJ_MIC[id] || "lj-i-melhorias", name: nm, col: "#3b2416", type: __ljL("Melhoria permanente", "Permanent upgrade", "Mejora permanente"), desc: ds,
      stats: [[__ljL("NÍVEL", "LEVEL", "NIVEL"), `${lv} / ${t.max}`, ""]], price: pr, tag: max ? "MAX" : "", badge: "▰".repeat(lv), badgeCol: "#8a5a10", done: max,
      lock: max ? W("hub.maxed") : null } });
}
function __ljUpgBuy(S, e) {
  if (S.fromForest ? __cBuy(S, e.id) : Ol(e.id)) { S.meta = S.fromForest ? (__cmeta?.(S) || S.meta) : Xe(); try { S.refreshFragments() } catch (er) {}
    return { ok: !0, msg: e.id === "HAMMER" ? __ljL("Martelo comprado! Agora você pode forjar e desmontar itens.", "Hammer bought! You can now forge and dismantle items.", "¡Martillo comprado! Ya puedes forjar y desmontar objetos.") : W("hub.upgraded", { name: e.name }) } }
  return { ok: !1, msg: S.fromForest ? __ljL("Ouro da campanha insuficiente.", "Not enough campaign gold.", "Oro de campaña insuficiente.") : W("hub.noFrags") };
}
/* p216.398: a mesma lista serve à Fazenda do Ziel (S = fase): ids = as raças do cercado, bank = o ouro que o herói carrega */
const __ljPetEnd = S => S.stats ? !1 : !S.fromForest;
function __ljPetEntries(S, ids, bank) {
  const END = __ljPetEnd(S), price = id => END ? __PET_FRAG[id] : __PETS[id].price, B = bank || __ljHubBank(S), money = B?.n() ?? 0, own0 = __petOwned(S);
  return (ids || ["oll", ...__PET_SHOP, ...__PET_FARM.filter(id => own0.includes(id))]).filter(id => __PETS[id]).map(id => { const D = __PETS[id], ps = __petSt(S), own = id === "oll" ? __petHasOll(S) : !!ps.own[id], fall = own && !!ps.fall?.[id],
    act = !fall && __petAct(S, ps) === id, tr0 = __petTrain(ps.mis[id] | 0), quest = D.quest && !own && !END;
    let fr = 0; try { fr = D.keys ? 0 : D.a.idle[0] } catch (e) {}
    return { k: "p:" + id, id, cat: "pet", ic: D.tex, fr, ics: S.textures.exists(D.tex) ? Math.min(36 / (D.fw * .7), 32 / (D.fh * .7)) * .8 : null, tint: quest ? 0x202020 : null,
      name: D.nm, col: D.rar === "LEGENDARY" ? "#a0581a" : "#3b2416", type: `${__PL3(D.kind)} · ${__PL3(D.rl)}`,
      desc: fall ? __ljL("Caiu em combate: recrute para ele voltar a te acompanhar.", "Fell in battle: recruit it so it can travel with you again.", "Cayó en combate: recluta para que vuelva contigo.") : __petEff(id, own ? tr0.L : 1),
      stats: [[__ljL("FORÇA", "POWER", "FUERZA"), __petPip(__petStt(id)[1]), ""], [__ljL("AGILIDADE", "AGILITY", "AGILIDAD"), __petPip(__petStt(id)[2]), ""],
        [__ljL("VIDA", "HEALTH", "VIDA"), __PET_SAFE.has(id) ? __ljL("não é atacado", "never attacked", "no es atacado") : `${__petPip(__petStt(id)[0])} ${__petMaxHp(id, own ? tr0.L : 1)}`, ""]],
      curto: own ? tr0.txt : __petCurto(id),
      price: own || quest ? "" : price(id), tag: quest ? __ljL("MISSÃO", "QUEST", "MISIÓN") : act ? __ljL("COM VOCÊ", "WITH YOU", "CONTIGO") : fall ? __ljL("CAÍDO", "FALLEN", "CAÍDO") : own ? `${__ljL("Nv", "Lv", "Nv")} ${tr0.L}` : "",
      badge: act ? "✓" : "", dim: !own && !quest && money < price(id), confirm: !own && !quest, done: act,
      btn: fall ? __ljL("Recrutar", "Recruit", "Reclutar") : act ? __ljL("Com você", "With you", "Contigo") : own ? __ljL("Levar comigo", "Take with me", "Llevar conmigo") : quest ? __ljL("Missão", "Quest", "Misión") : __ljL("Adotar", "Adopt", "Adoptar"),
      lock: quest ? (D.qTxt ? __ljL("Lendário e único: " + D.qTxt[0].toLowerCase(), "Legendary and unique: " + D.qTxt[1].toLowerCase(), "Legendario y único: " + D.qTxt[2].toLowerCase()) : __ljL("Lendário e único: recompensa da missão Os Gatos da Alline.", "Legendary and unique: reward of the quest Alline's Cats.", "Legendario y único: recompensa de la misión Los Gatos de Alline.")) : act ? __ljL("Já está com você.", "Already with you.", "Ya está contigo.") : null } });
}
function __ljPetAct(S, e, bank) {
  const id = e.id, D = __PETS[id], ps = __petSt(S), END = __ljPetEnd(S), own = id === "oll" ? __petHasOll(S) : !!ps.own[id];
  const fin = t => { __petSave(S, ps); S.__petPenSpot && __petPenFill(S); try { S.__glow?.(S.playerX, S.playerY - 10, .4, 0xffd24a, .5, 500) } catch (er) {} return { ok: !0, msg: t } };
  if (own && ps.fall?.[id]) { delete ps.fall[id]; ps.act = id; return fin(__ljL(`${D.nm} está recuperado e vai com você na próxima saída!`, `${D.nm} has recovered and will go with you on your next trip!`, `¡${D.nm} se recuperó e irá contigo!`)) }
  if (own) { ps.act = id; return fin(__ljL(`${D.nm} vai com você na próxima saída.`, `${D.nm} will go with you on your next trip.`, `${D.nm} irá contigo en la próxima salida.`)) }
  const B = bank || __ljHubBank(S), pr = END ? __PET_FRAG[id] : D.price;
  if (!B || !B.pay(pr)) return { ok: !1, msg: END ? __ljL("Fragmentos insuficientes.", "Not enough fragments.", "Fragmentos insuficientes.") : __ljL("Ouro da campanha insuficiente.", "Not enough campaign gold.", "Oro de campaña insuficiente.") };
  const p2 = __petSt(S); p2.own[id] = 1; p2.mis[id] ??= 0; p2.act = id; __petSave(S, p2); S.__petPenSpot && __petPenFill(S);
  return { ok: !0, msg: __ljL(`${D.nm} agora é seu e vai com você na próxima saída!`, `${D.nm} is yours and will go with you on your next trip!`, `¡${D.nm} es tuyo e irá contigo!`) };
}
function __ljVendor(S, ids, cat0) {
  const sell = __ljHubSell(S), hasPets = typeof __PETS !== "undefined";
  __lojaAbrir(S, { hub: 1, med: 1, medMsg: 1, medNoLines: 1, medPor: { tex: "merchant-npc", frame: 0, crop: [40, 47, 40, 28] }, medName: String(W("hub.vendor")).toUpperCase(), medHello: ["Fortuna e suprimentos. O que vai ser?", "Fortune and supplies. What will it be?", "Fortuna y suministros. ¿Qué será?"], cat0, title: W("hub.vendor") !== "hub.vendor" ? String(W("hub.vendor")).toUpperCase() : __ljL("VENDEDOR", "MERCHANT", "VENDEDOR"),
    sub: S.fromForest ? __ljL("Ouro da sua campanha, mercadoria da boa.", "Your campaign gold, fine goods.", "Oro de tu campaña, buena mercancía.") : W("hub.vendorQuote"),
    cats: [{ id: "upg", label: __ljL("Melhorias", "Upgrades", "Mejoras"), ic: "lj-i-melhorias" }, ...(hasPets ? [{ id: "pet", label: __ljL("Pets", "Pets", "Mascotas"), ic: "lj-i-pets" }] : []),
      ...Object.entries(__LJ_CATS()).map(([id, [label, ic]]) => ({ id, label, ic }))],
    money: () => { const B = __ljHubBank(S); return { n: B?.n() ?? 0, ic: B?.ic || "lj-i-moeda" } },
    buy: { list: () => [...__ljUpgEntries(S, ids), ...(hasPets ? __ljPetEntries(S) : [])] },
    sell, act: __ljAct((e) => e.cat === "pet" ? __ljPetAct(S, e) : __ljUpgBuy(S, e), sell) });
}
{const OM = Fl.prototype.openMetaPanel; Fl.prototype.openMetaPanel = function (title, quote, ids) {
  if (Array.isArray(ids) && ids.includes("SATCHEL") && !this.__ljOld) { this.closePanel(); this.__vendArgs = [title, quote, ids]; return __ljVendor(this, ids, "all") }
  return OM.apply(this, arguments) }}
Fl.prototype.__petShop = function () { if (this.panel) return; const a = this.__vendArgs || [W("hub.vendor"), "", this.fromForest ? ["SATCHEL", "ALCHEMY"] : ["FORTUNE", "SATCHEL"]]; __ljVendor(this, a[2], "pet") };

/* ── 4) ferreiro: a loja da forja (armas, armaduras e encomendas); consertar e melhorias abrem os painéis de sempre ── */
{const FW = Fl.prototype.__forgeWeaponsShop; Fl.prototype.__forgeWeaponsShop = function (fromSmith, mode) {
  if (this.__ljOld || this.panel || this.__busy) return FW.apply(this, arguments);
  const S = this; let D = null;
  this.__ljMode0 = mode; this.__ljCat0 = mode;
  /* p216.356: o painel antigo monta o livro da forja só para entregar as listas (modo "__data") e deixava esse livro vazio na tela;
     ao fechar a loja nova ele aparecia por cima do Refúgio, sem saída. Tudo que ele criar nesse pedido é destruído na hora. */
  const was = new Set(this.children.list);
  try { D = FW.call(this, fromSmith, "__data") } catch (e) { console.warn("[loja] forja", e) }
  try { for (const c of this.children.list.slice()) if (!was.has(c) && c.type === "Container" && c.depth === 9800) c.destroy() } catch (e) {}
  if (!D?.weaponsList) return; mode = this.__ljCat0;
  const cob = 0x7fb2ff, sell = __ljHubSell(S);
  const custo = wp => __mtCost(wp.price, Xt[wp.id]?.type === "armor");   // armadura também pede ferro (forja-mini.js)
  const ent = (wp, cat) => ({ k: cat + ":" + wp.id, wp, cat, ic: S.textures.exists("items-hd") && S.textures.get("items-hd").has(wp.id) ? "items-hd" : (S.textures.exists(wp.icon) ? wp.icon : "icon-sword"),
    fr: S.textures.exists("items-hd") && S.textures.get("items-hd").has(wp.id) ? wp.id : void 0, tint: wp.locked ? 0x000000 : (wp.tint != null && !/^farm-ic-/.test(wp.icon) ? wp.tint : null),
    name: wp.locked && wp.secret ? "???" : wp.name, col: __ljDark(wp.color || "#3b2416"), type: cat === "enc" ? __ljL("Encomenda", "Commission", "Encargo") : cat === "def" ? __ljL("Armadura da forja", "Forge armor", "Armadura de forja") : __ljL("Arma da forja", "Forge weapon", "Arma de forja"),
    pitch: window.__ARS?.[wp.id]?.d ? __ljL(...window.__ARS[wp.id].d) : null,
    desc: (D.ownTxt?.(wp)?.[0] || "") + (D.isCamp ? "  " + __ljL("Quebra se morrer na run.", "Breaks if you die in the run.", "Se rompe si mueres.") : ""),
    stats: String(wp.stats || "").split(" · ").slice(0, 4).map(s => [s, "", ""]), price: wp.locked || wp.special ? "" : S.__alPrice(wp.price), pic: "lj-i-cobalto",
    tag: wp.locked ? "?" : wp.special ? "✓" : "", lock: wp.locked ? __ljL("Ainda não. Cumpra o feito e eu forjo.", "Not yet. Accomplish the deed and I'll forge it.", "Aún no. Cumple la hazaña y la forjo.") : wp.special ? __ljL("Já entregue pelo ferreiro.", "Already delivered by the blacksmith.", "Ya entregado por el herrero.") : null,
    confirm: !wp.locked && !wp.special, btn: wp.locked ? __ljL("Trancada", "Locked", "Locked") : wp.special ? __ljL("Entregue", "Delivered", "Delivered") : __ljL("Forjar", "Forge", "Forjar"), mats: D.isCamp && !wp.locked && !wp.special ? custo(wp) : null, dim: D.getCoins() < S.__alPrice(wp.price) || D.isCamp && !wp.locked && !wp.special && !__mtHas(S, custo(wp)) });
  const tabs = [];
  !D.isCamp && tabs.push({ label: __ljL("Consertar", "Repair", "Reparar"), ic: "lj-i-cobalto", fn: () => S.__forgeRepairPanel(D.slot, [...D.weaponsList, ...D.armorsList, ...D.encList.filter(e => !e.special && !e.locked)], D.getCoins, D.setCoins) });
  D.isCamp && tabs.push({ label: __ljL("Desmontar", "Dismantle", "Desmontar"), ic: "mat-f", fn: () => __fjDesmonta(S) });
  tabs.push({ label: __ljL("Melhorias", "Upgrades", "Mejoras"), ic: "lj-i-melhorias", fn: () => S.openBlacksmith() });
  __lojaAbrir(S, { hub: 1, med: 1, medMsg: 1, medNoLines: 1, medPor: "ferreiro", medName: __ljL("FERREIRO", "BLACKSMITH", "HERRERO"), medHello: ["Aço bom pede fogo paciente. Em que posso ajudar?", "Good steel needs patient fire. How can I help?", "El buen acero pide fuego paciente. ¿En qué te ayudo?"],
    medPrev: e => e.cat === "def" && e.wp && !e.wp.locked ? e.wp.id : null, medEq: () => { try { if (D.isCamp) { const c = __cData(S); return { ...(c?.d?.player?.equipment || {}) } } const r = Nn(D.slot); return r.ok ? { ...(r.data.player?.equipment || {}) } : {} } catch (er) { return {} } },
    cat0: mode === "arm" ? "def" : mode === "enc" ? "enc" : "all", title: __ljL("FORJA ANCESTRAL", "ANCIENT FORGE", "FORJA ANCESTRAL"),
    sub: __ljL("Forjadas em Pedra Cobalto, das Cavernas Dorf.", "Forged from Cobalt Stone, from the Dorf Caves.", "Forjadas en Piedra Cobalto de las Cavernas Dorf."),
    buyLabel: __ljL("Forjar", "Forge", "Forjar"), tabs,
    cats: [{ id: "arm", label: __ljL("Armas", "Weapons", "Armas"), ic: "lj-i-armas" }, ...(D.armorsList.length ? [{ id: "def", label: __ljL("Armaduras", "Armor", "Armaduras"), ic: "lj-i-armaduras" }] : []),
      ...(D.encList.length ? [{ id: "enc", label: __ljL("Encomendas", "Commissions", "Encargos"), ic: "lj-i-encomendas" }] : [])],
    money: () => ({ n: D.getCoins(), ic: "lj-i-cobalto" }), mats: D.isCamp ? () => __mtGet(S) : null,
    buy: { list: () => [...D.weaponsList.map(w => ent(w, "arm")), ...D.armorsList.map(w => ent(w, "def")), ...D.encList.map(w => ent(w, "enc"))] },
    sell, act: __ljAct(e => { if (e.mats && D.getCoins() >= S.__alPrice(e.wp.price) && !__mtHas(S, e.mats)) return { ok: !1, msg: __mtMiss(S, e.mats) }; if (D.getCoins() < S.__alPrice(e.wp.price)) { const r = D.doBuy(e.wp); return { ok: !1, msg: r?.msg || __ljL("Pedra Cobalto insuficiente!", "Not enough Cobalt Stone!", "¡Piedra Cobalto insuficiente!") } }
      /* p216.446: a compra virou o minijogo da forja; a peça sai com a qualidade que o jogador conseguiu */
      return { forja: () => __fjAbrir(S, { e, mats: e.mats, cob: D.getCoins(), preco: S.__alPrice(e.wp.price), entrega: sd => { window.__fjSd = sd; try { return D.doBuy(e.wp) } finally { window.__fjSd = 0 } }, fim: () => S.__forgeWeaponsShop(!0, e.cat === "def" ? "arm" : e.cat === "enc" ? "enc" : "wpn") }) } }, sell) });
}}
