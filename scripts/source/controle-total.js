/* ══ Controle no jogo inteiro (p216.330) ══════════════════════════════════════════════════════════════════════════
   1) Legendas de botão seguem o aparelho em uso: com controle mostram os botões do controle (A/B/LB/RB do Xbox,
      ✕/○/L1/R1 do PlayStation, B/A/L/R do Nintendo); com teclado/mouse mostram Enter/Esc/Q/E. Todo texto do Phaser
      passa por aqui (como o sem-emoji): as dicas escritas para um aparelho são traduzidas para o outro e, quando o
      aparelho muda, as que estão na tela são reescritas. O mouse também conta como "teclado".
   2) LB/RB (L1/R1) trocam as abas em todo menu com abas: Hall da Fama, lojas, painéis do Refúgio.
   3) Pausa e mochila não abrem por baixo da escolha de habilidade, de evento, portal ou pacto.
   4) Tela de fim de run (HTML) e a intro do jogo mostram o botão certo do aparelho.
   5) Vigia da seleção de heróis: se a seleção ficar sem resposta ao controle sem nada na frente (prólogo
      encerrado, vídeo fechado), o controle é devolvido. ══ */
const __CT_DEV = () => { try { return window.__DED_GAME?.inputManager?.device || "keyboard" } catch (e) { return "keyboard" } };
const __ctPad = () => __CT_DEV() === "gamepad";
const __ctG = i => { try { return __padL(i) } catch (e) { return ["A", "B", "X", "Y", "LB", "RB", "LT", "RT", "VIEW", "MENU"][i] } };
/* "ENTER" sozinho também é palavra em inglês (\"ENTER PORTAL?\"): só vira botão em texto com cara de dica */
const __CT_HINTY = /ESC|Esc|↑|↓|←|→|✥|·|\s{3,}|\/|◀|▶|◄|►/;
const __CT_Q = /ENTER|Enter|ESC|Esc|Ⓐ|Ⓑ|Ⓧ|Ⓨ|Q ?\/ ?E|LB|RB|\[E\]|START|CLIQUE|toque|TOQUE/;
function __ctToPad(s) {
  const A = __ctG(0), B = __ctG(1), X = __ctG(2), Y = __ctG(3), LB = __ctG(4), RB = __ctG(5), ST = __ctG(9);
  return s
    .replace(/A ou START no controle · Enter no teclado · ou toque no botão/g, `${A} ou ${ST}`)
    .replace(/A or START on the controller · Enter on the keyboard · or tap the button/g, `${A} or ${ST}`)
    .replace(/A o START en el mando · Enter en el teclado · o toca el botón/g, `${A} o ${ST}`)
    .replace(/\b(?:Enter|ENTER) ?\/ ?A ?\/ ?(?:toque|clique|tap|click|clic|TOQUE|CLIQUE|CLICK|TAP)\b/g, A)
    .replace(/\bA ?\/ ?(?:ENTER|Enter) ?\/ ?(?:CLIQUE|CLICK|CLIC|clique|click)\b/g, A)
    .replace(/\b(?:ENTER|Enter) ?\/ ?A\b/g, A)
    .replace(/\[E\/ENTER\]/g, `[${A}]`).replace(/\[Q\/ESC\]/g, `[${B}]`)
    .replace(/\b(?:Enter|ENTER) ?\/ ?(?:toque|tap|TOQUE|TAP|clique|click)\b/g, A)
    .replace(/\bESC ?\/ ?START\b/g, `${B} / ${ST}`)
    .replace(/\bENTER\b/g, m => __CT_HINTY.test(s) ? A : m).replace(/\bEnter(?=\s*[:·/]|\s*$|\s+(?:para|to|confirm|confirmar|selecionar|select|seleccionar))/g, m => __CT_HINTY.test(s) ? A : m)
    .replace(/\bESC\b/g, B).replace(/\bEsc(?=\s*[:·/]|\s*$)/g, B)
    .replace(/\bQ ?\/ ?E\b/g, `${LB}/${RB}`)
    .replace(/\[E\]/g, `[${A}]`)
    .replace(/Ⓐ/g, A).replace(/Ⓑ/g, B).replace(/Ⓧ/g, X).replace(/Ⓨ/g, Y)
    .replace(/↑ ?↓ ?← ?→|↑ ?↓|← ?→/g, m => __CT_HINTY.test(s) ? "✥" : m)
    .replace(/(^|[\s([])([^\s\d/]{1,5}) ?\/ ?\2(?=[\s:)\]]|$)/g, "$1$2");   // "Esc / B" virava "B / B"
}
function __ctToKb(s) {
  return s
    .replace(/A ou START no controle · /g, "").replace(/A or START on the controller · /g, "").replace(/A o START en el mando · /g, "")
    .replace(/Ⓐ/g, "Enter").replace(/Ⓑ/g, "Esc").replace(/Ⓧ/g, "X").replace(/Ⓨ/g, "Y")
    .replace(/\b(Enter|ENTER) ?\/ ?A ?\/ ?/g, "$1 / ").replace(/\bA ?\/ ?(ENTER|Enter) ?\/ ?/g, "$1 / ")
    .replace(/\b(ENTER|Enter) ?\/ ?A\b/g, "$1").replace(/\b(ESC|Esc) ?\/ ?B\b/g, "$1").replace(/\bLB ?\/ ?RB\b/g, "Q/E").replace(/✥ ?/g, "↑↓←→ ");
}
/* textos inteiros com versão própria por aparelho */
const __ctL3 = (a, e, s) => { try { return __L3(a, e, s) } catch (er) { return a } };
const __CT_FIXED = [
  [/D-Pad Cima\/Baixo\] Navegar Histórico/, d => d === "gamepad" ? __ctL3(`✥ navegar histórico   ${__ctG(1)} voltar`, `✥ browse history   ${__ctG(1)} back`, `✥ navegar historial   ${__ctG(1)} volver`)
    : d === "touch" ? __ctL3("Toque em VOLTAR para sair", "Tap BACK to leave", "Toca VOLVER para salir") : __ctL3("↑↓ navegar histórico   ESC voltar", "↑↓ browse history   ESC back", "↑↓ navegar historial   ESC volver")],
  [/^TOQUE \/ CLIQUE PARA MOVER$/, (d, s) => d === "gamepad" ? __ctL3("✥ ANALÓGICO PARA ANDAR", "✥ STICK TO WALK", "✥ STICK PARA ANDAR") : s],
];
const __ctAlt = new Map();          // texto pronto (de __navH) → [controle, teclado, toque]
const __ctLive = new Set();         // textos na tela com dica de botão (reescritos quando o aparelho muda)
function __ctFix(s, obj) {
  if (typeof s !== "string" || !s) return s;
  const alt = __ctAlt.get(s);
  if (alt) { obj && (obj.__ctRaw = s, obj.__ctAltV = alt, __ctLive.add(obj)); const d = __CT_DEV(); return d === "gamepad" ? alt[0] : d === "touch" && alt[2] ? alt[2] : alt[1] }
  for (const [rx, fn] of __CT_FIXED) if (rx.test(s)) { obj && (obj.__ctRaw = s, obj.__ctAltV = null, __ctLive.add(obj)); return fn(__CT_DEV(), s) }
  if (!__CT_Q.test(s)) { obj && obj.__ctRaw != null && (obj.__ctRaw = null, __ctLive.delete(obj)); return s }
  obj && (obj.__ctRaw = s, obj.__ctAltV = null, __ctLive.add(obj));
  const d = __CT_DEV(); return d === "gamepad" ? __ctToPad(s) : d === "keyboard" ? __ctToKb(s) : s;
}
{const T = j.GameObjects.Text.prototype, S0 = T.setText;
  T.setText = function (v) { try { if (typeof v === "string" && !this.__ctIn) v = __ctFix(v, this) } catch (e) {} return S0.call(this, v) }}
/* as dicas montadas por __navH guardam as três versões, para trocar sem recriar o painel */
{const N0 = __navH; __navH = function (pad, kb, touch) { const r = N0.apply(this, arguments); try { const v = [pad, kb, touch]; __ctAlt.set(pad, v); __ctAlt.set(kb, v); touch && __ctAlt.set(touch, v); __ctAlt.size > 400 && __ctAlt.clear() } catch (e) {} return r }}
function __ctRefresh() {
  for (const t of [...__ctLive]) {
    if (!t || !t.scene || !t.active && t.active !== void 0 && !t.visible) { __ctLive.delete(t); continue }
    if (t.__ctRaw == null) { __ctLive.delete(t); continue }
    try { t.__ctIn = 0; t.setText(t.__ctRaw) } catch (e) { __ctLive.delete(t) }
  }
  __ctDomGlyphs();
}
{let tm = 0; const hook = () => { const g = window.__DED_GAME; if (!g?.events) return setTimeout(hook, 500); g.events.on("input:device", () => { clearTimeout(tm); tm = setTimeout(__ctRefresh, 60) }) }; setTimeout(hook, 500)}
/* o mouse também é "teclado/mouse": clicar ou mexer bastante o mouse troca as legendas */
{let mx = null, my = null;
  window.addEventListener("pointerdown", e => { if (e.pointerType === "mouse") try { window.__DED_GAME?.inputManager?.setDevice?.("keyboard") } catch (er) {} }, !0);
  window.addEventListener("pointermove", e => { if (e.pointerType !== "mouse") return; if (mx == null) { mx = e.clientX; my = e.clientY; return }
    if (Math.hypot(e.clientX - mx, e.clientY - my) > 24) { mx = e.clientX; my = e.clientY; const im = window.__DED_GAME?.inputManager; im?.device === "gamepad" && im.setDevice?.("keyboard") } }, { passive: !0 });
  window.addEventListener("gamepadconnected", () => { mx = null })}

/* ── telas em HTML: fim de run (dm-ov) e a intro ── */
function __ctDomGlyphs() {
  try {
    const d = __CT_DEV(), b = document.querySelector("#dm-btn i"), h = document.getElementById("dm-hint");
    if (b) { if (d === "gamepad") { b.textContent = __ctG(0); b.style.display = ""; b.style.fontSize = ""; b.style.width = "" } else if (d === "keyboard") { b.textContent = "ENTER"; b.style.display = ""; b.style.fontSize = "9px"; b.style.width = "auto"; b.style.padding = "0 5px" } else b.style.display = "none" }
    if (h) { const L = (a, e, s) => { try { return __L3(a, e, s) } catch (er) { return a } };
      h.textContent = d === "gamepad" ? L(`${__ctG(0)} para continuar`, `${__ctG(0)} to continue`, `${__ctG(0)} para continuar`)
        : d === "keyboard" ? L("Enter ou clique no botão para continuar", "Enter or click the button to continue", "Enter o haz clic en el botón para continuar") : "" }
    const ov = document.getElementById("depthgate-cinematic-overlay");
    if (ov) { const L = (a, e, s) => { try { return __L3(a, e, s) } catch (er) { return a } };
      for (const el of ov.querySelectorAll("div")) {
        if (el.children.length) continue; const t = el.__ctRaw ??= el.textContent;
        if (/CLIQUE OU TOQUE PARA AVANÇAR/.test(t)) el.textContent = d === "gamepad" ? L(`${__ctG(0)} AVANÇAR   ·   ${__ctG(1)} PULAR`, `${__ctG(0)} NEXT   ·   ${__ctG(1)} SKIP`, `${__ctG(0)} AVANZAR   ·   ${__ctG(1)} SALTAR`) : d === "keyboard" ? L("ENTER AVANÇAR   ·   ESC PULAR", "ENTER NEXT   ·   ESC SKIP", "ENTER AVANZAR   ·   ESC SALTAR") : t;
        else if (/PULAR INTRO/.test(t)) el.innerHTML = d === "gamepad" ? L(`PULAR INTRO (${__ctG(1)})`, `SKIP INTRO (${__ctG(1)})`, `SALTAR INTRO (${__ctG(1)})`) : d === "keyboard" ? L("PULAR INTRO (ESC)", "SKIP INTRO (ESC)", "SALTAR INTRO (ESC)") : "PULAR INTRO &#10005;";
      } }
  } catch (e) {}
}
setInterval(() => { (document.getElementById("dm-ov") || document.getElementById("depthgate-cinematic-overlay")) && __ctDomGlyphs() }, 400);

/* ── LB/RB nas abas ── */
/* Refúgio: o laço do controle do Refúgio não lia LB/RB; o painel aberto pode ter __fn.tab(d) */
{const PP = Fl.prototype.__padPanel; Fl.prototype.__padPanel = function () {
  try { let g = null; try { g = Array.from(navigator.getGamepads?.() ?? []).find(p => p && p.connected) } catch (e) {}
    if (g) { const b = k => !!(g.buttons[k]?.pressed || g.buttons[k]?.value > .5), l = b(4), r = b(5), pv = this.__ctLR || {};
      this.__ctLR = { l, r };
      if (this.__fn?.tab && this.__fn.o?.active) { if (l && !pv.l) { this.__fn.tab(-1); window.__DED_GAME?.inputManager?.setDevice?.("gamepad") } if (r && !pv.r) { this.__fn.tab(1); window.__DED_GAME?.inputManager?.setDevice?.("gamepad") } } } } catch (e) {}
  return PP.apply(this, arguments) }}
{const C0 = Fl.prototype.create; Fl.prototype.create = function () { const r = C0.apply(this, arguments);
  try { const kb = this.input.keyboard, f = d => () => { this.__fn?.tab && this.__fn.o?.active && this.__fn.tab(d) }; kb?.on("keydown-Q", f(-1)); kb?.on("keydown-E", f(1)) } catch (e) {}
  return r }}
/* Hall da Fama do menu: SOLO · ONLINE · DESAFIO com LB/RB (Q/E) */
{const HF = $o.prototype.showHallOfFame; $o.prototype.showHallOfFame = function () { const r = HF.apply(this, arguments); this.__ctHofOn = 1;
    this.__ctHofN = window.__OFFLINE_BUILD || location.protocol === "file:" || window.Capacitor || window.isElectron ? 1 : 3; return r }
  const C0 = $o.prototype.create; $o.prototype.create = function () { const r = C0.apply(this, arguments);
    try { const step = d => { if (!this.__ctHofOn || !this.subPanel || this.modal || this.settingsPanel?.open) return; const n = this.__ctHofN || 3; if (n < 2) return;
        this.showHallOfFame((((this.__hofTab ?? 0) + d) % n + n) % n) };
      this.input.keyboard?.on("keydown-Q", () => step(-1)); this.input.keyboard?.on("keydown-E", () => step(1)) } catch (e) {}
    return r }
  const CS = $o.prototype.closeSubPanel; $o.prototype.closeSubPanel = function () { this.__ctHofOn = 0; return CS.apply(this, arguments) }}

/* ── pausa e mochila não abrem por baixo de escolhas que pedem resposta ── */
const __ctBlocked = u => { try { return !!(u?.__etp?.open || u?.eventPanel?.visible || u?.__portalChoiceUI?.open || u?.__pactsUI?.open || u?.shopUI?.__lj?.open || u?.__hallOfFameUI?.open) } catch (e) { return !1 } };
{const T0 = Bd.prototype.toggle; Bd.prototype.toggle = function () { if (!this.open && __ctBlocked(this.ui)) return; return T0.apply(this, arguments) }}
{const T0 = Cd.prototype.toggle; Cd.prototype.toggle = function () { if (!this.open && __ctBlocked(this.ui)) return; return T0.apply(this, arguments) }}

/* ── vigia da seleção de heróis ── */
setInterval(() => {
  try {
    const g = window.__DED_GAME, C = g?.scene?.getScene("ClassSelect"); if (!C?.sys?.isActive?.()) { __ctCs.t = 0; return }
    const cover = !!document.getElementById("depthgate-cinematic-overlay") || [...document.body.children].some(e => e.tagName === "DIV" && e.id !== "game" && +getComputedStyle(e).zIndex >= 9999 && e.offsetWidth > 200 && +getComputedStyle(e).opacity > .05);
    const panels = C.children?.list?.some(o => (o.depth ?? 0) >= 19000 && o.active && o.visible);
    const stuck = !cover && !panels && (C.__prologueOn || C.input?.enabled === !1 || C.input?.keyboard?.enabled === !1);
    if (!stuck) { __ctCs.t = 0; return }
    __ctCs.t ||= performance.now();
    if (performance.now() - __ctCs.t > 1200) {
      C.__prologueOn = !1; C.input.enabled = !0; C.input.keyboard && (C.input.keyboard.enabled = !0, C.input.keyboard.resetKeys?.());
      try { const L = window.__vlk; L && !document.querySelector("video") && (L.n = 0, L.sc = []) } catch (e) {}
      console.warn("[controle] seleção de heróis destravada"); __ctCs.t = 0;
    }
  } catch (e) {}
}, 400);
const __ctCs = { t: 0 };

/* ── HABILIDADES da pausa abre a aba certa da mochila (o atalho apontava para a 5ª aba, que hoje é POÇÕES) ── */
{const C0 = Vd.prototype.create; Vd.prototype.create = function () { const r = C0.apply(this, arguments);
  try { const T = this.skillTree, I = this.inventoryUI, S0 = T?.show; if (S0 && !T.__ctSk) { T.__ctSk = 1;
    T.show = function () { const r2 = S0.apply(this, arguments);
      try { const k = (I.__tabT || []).findIndex(t => /HABILIDADES|SKILLS/i.test(t.text)); k >= 0 && I.__tab !== k && typeof __invTab === "function" && __invTab(I, k) } catch (e) {}
      return r2 } } } catch (e) {}
  return r }}

/* ── Refúgio: dica de botões embaixo de todo painel (segue o aparelho) e LB/RB no Hall da Fama ── */
function __ctHubHint(H) {
  try {
    const on = !!(H.panel || H.__pz) && !H.panel?.__ownHint && H.panel?.active !== !1, d = __CT_DEV();
    if (!on || d === "touch") { H.__ctHint?.setVisible(!1); return }
    if (!H.__ctHint?.active) { const c = H.add.container(0, 0).setDepth(9960).setScrollFactor(0); const t = H.add.text(_ / 2, st - 4, "", { fontFamily: "Georgia, serif", fontStyle: "bold", fontSize: "8px", color: "#f1e4c6", backgroundColor: "#1a120bd8", padding: { x: 8, y: 3 } }).setOrigin(.5, 1).setScrollFactor(0); c.add(t); c.__t = t; H.__ctHint = c }
    const c = H.__ctHint, tab = !!H.__fn?.tab, L = __ctL3;
    c.setPosition(H.__ox || 0, H.__oy || 0).setScale(H.__us || 1).setVisible(!0); H.children.bringToTop(c);
    const s = d === "gamepad" ? `✥ ${L("navegar", "navigate", "navegar")}    ${__ctG(0)} ${L("escolher", "choose", "elegir")}    ${__ctG(1)} ${L("voltar", "back", "volver")}${tab ? `    ${__ctG(4)}/${__ctG(5)} ${L("abas", "tabs", "pestañas")}` : ""}`
      : `↑↓ ${L("navegar", "navigate", "navegar")}    ENTER ${L("escolher", "choose", "elegir")}    ESC ${L("voltar", "back", "volver")}${tab ? `    Q/E ${L("abas", "tabs", "pestañas")}` : ""}`;
    c.__t.__ctIn = 1; c.__t.text !== s && c.__t.setText(s); c.__t.__ctIn = 0;
  } catch (e) {}
}
{const C0 = Fl.prototype.create; Fl.prototype.create = function () { const r = C0.apply(this, arguments);
  try { this.time.addEvent({ delay: 150, loop: !0, callback: () => __ctHubHint(this) }) } catch (e) {}
  return r }}
{const HB = Fl.prototype.__hallBoard; Fl.prototype.__hallBoard = function () { const r = HB.apply(this, arguments);
  try { const f = () => { if (this.__fn && this.panel) this.__fn.tab = d => { const k = this.__hallTab === "friends" ? "local" : "friends"; this.__hallBoard(k) } };
    f(); this.time.delayedCall(60, f); this.time.delayedCall(250, f) } catch (e) {}
  return r }}
/* loja nova já tem a própria dica */
{const LA = __lojaAbrir; __lojaAbrir = function () { const L = LA.apply(this, arguments); try { L.o.__ownHint = 1 } catch (e) {} return L }}

/* ── menu principal: com um painel aberto (Modo Infinito, saves, Hall da Fama) a dica de botões fica por cima ── */
{const C0 = $o.prototype.create; $o.prototype.create = function () { const r = C0.apply(this, arguments);
  try { this.time.addEvent({ delay: 200, loop: !0, callback: () => { try {
    const h = this.__ctNavT?.active ? this.__ctNavT : (this.__ctNavT = this.children.list.find(o => typeof o.text === "string" && /NAVEGAR|NAVIGATE|SELECIONAR|SELECT|TOQUE PARA SELECIONAR|TAP TO SELECT/.test(o.text)));
    if (!h) return; const up = !!(this.subPanel || this.modal);
    h.setDepth(up ? 950 : (h.__d0 ??= h.depth)); up && this.children.bringToTop(h);
    if (this.__ctHofOn && this.subPanel && __CT_DEV() !== "touch") { const extra = __CT_DEV() === "gamepad" ? `    ${__ctG(4)}/${__ctG(5)} ${__ctL3("ABAS", "TABS", "PESTAÑAS")}` : `    Q/E ${__ctL3("ABAS", "TABS", "PESTAÑAS")}`;
      if (!h.text.includes(extra.trim())) { h.__ctIn = 1; h.setText(h.text.replace(/ {4}(?:\S+\/\S+ )?(?:ABAS|TABS|PESTAÑAS)$/, "") + extra); h.__ctIn = 0 } }
  } catch (e) {} } }) } catch (e) {}
  return r }}

/* ══ p216.331 — PAUSA GERAL: com qualquer menu ou janela aberta o jogo para (não há online ainda) ══════════════════
   • Partida: se uma janela está aberta e a fase ainda corre (configurações, Hall da Fama, conquistas, conta, livro,
     tela HTML…), a fase congela — física, relógio, animações — e só volta quando tudo fecha. As janelas que já
     pausavam sozinhas (pausa, mochila, loja, escolhas) não são tocadas.
   • Refúgio: com janela HTML (conquistas, conta) ou a mochila aberta o herói fica parado.
   • O botão que fecha a janela (B, A, Esc, Enter) não vaza para o jogo: depois de fechar, as ações ficam bloqueadas
     até soltar os botões (no mínimo 0,15 s, no máximo 0,9 s). Andar continua livre. ══ */
const __CT_OVSC = ["BestiaryBook", "CollectiblesBook", "CodexBook", "ValdrakAntiga", "SkillTreeScene", "HallOfFame"];
function __ctDomOv() {
  try { for (const e of document.body.children) { if (e.tagName !== "DIV" || e.id === "game") continue; const c = getComputedStyle(e);
    if (c.position === "fixed" && c.display !== "none" && c.visibility !== "hidden" && +c.opacity > .05 && e.offsetWidth > 200 && e.offsetHeight > 150 && (+c.zIndex || 0) >= 1000) return e.id || "dom" } } catch (e) {}
  return "";
}
function __ctUiOv(u) {
  try { if (!u?.sys?.isActive?.()) return "";
    return u.nameEntry ? "nome" : u.__dlgOpen ? "fala" : u.pauseMenu?.open ? "pausa" : u.inventoryUI?.open ? "mochila" : u.skillTree?.open ? "árvore" : u.shopUI?.open || u.shopUI?.__lj?.open ? "loja"
      : u.settingsPanel?.open ? "config" : u.storyPanel?.visible ? "história" : u.blessingPanel?.visible ? "bênção" : u.eventPanel?.visible ? "evento" : u.result?.isVisible?.() ? "resultado"
      : u.__portalChoiceUI?.open ? "portal" : u.__pactsUI?.open ? "pacto" : u.__hallOfFameUI?.open ? "hall" : u.__etp?.open ? "escolha" : u.__hiInv?.open ? "mochila"
      : (u.children?.list || []).some(o => o.active && o.visible && (o.depth ?? 0) >= 9000 && o.list?.length > 3) ? "painel" : "" } catch (e) { return "" }
}
const __ctOv = { game: "", hub: "", t: 0 };
setInterval(() => {
  try {
    const g = window.__DED_GAME; if (!g?.scene) return;
    const dom = __ctDomOv(), other = g.scene.getScenes(!0).find(s => __CT_OVSC.includes(s.sys.settings.key))?.sys.settings.key || "";
    __ctOv.game = dom || other || __ctUiOv(g.scene.getScene("UI"));
    const H = g.scene.getScene("Hub"), HU = g.scene.getScene("HubUI");
    __ctOv.hub = dom || other || (HU?.__hiOpen ? "mochila" : "");
  } catch (e) {}
}, 80);
/* segura as ações depois de fechar uma janela, até soltar os botões */
const __ctHold = { t0: 0, max: 0 };
function __ctHoldStart() { const n = performance.now(); __ctHold.t0 = n; __ctHold.max = n + 900 }
function __ctAnyDown() {
  try { const im = window.__DED_GAME?.inputManager, p = im?.pad?.(); if (p && p.buttons.some((b, i) => i < 12 && (b.pressed || b.value > .5))) return !0; return (im?.keysDown?.size || 0) > 0 } catch (e) { return !1 }
}
function __ctHolding() { const n = performance.now(); if (n > __ctHold.max) return !1; if (n - __ctHold.t0 < 150) return !0; if (__ctAnyDown()) return !0; __ctHold.max = 0; return !1 }
{const JD = to.prototype.justDown, ID = to.prototype.isDown;
  to.prototype.justDown = function (a) { if (__ctHold.max && !/^MOVE_/.test(a) && __ctHolding()) return !1; return JD.call(this, a) };
  to.prototype.isDown = function (a) { if (__ctHold.max && !/^MOVE_/.test(a) && __ctHolding()) return !1; return ID.call(this, a) }}
/* partida */
{const U0 = Sd.prototype.update; Sd.prototype.update = function () {
  const S = this;
  try {
    const ov = __ctOv.game;
    if (ov && !S.__ctFz && S.state === "playing" && !S.uiOpen && S.player && !S.player.dead) {
      S.__ctFz = { ov }; S.uiOpen = !0; try { S.physics?.pause?.() } catch (e) {} S.time.paused = !0; try { S.tweens?.pauseAll?.() } catch (e) {} try { S.anims?.pauseAll?.() } catch (e) {}
      try { S.player.body?.setVelocity?.(0, 0) } catch (e) {}
    } else if (S.__ctFz && !ov) {
      S.__ctFz = null; S.uiOpen = !1; try { S.physics?.resume?.() } catch (e) {} S.time.paused = !1; try { S.tweens?.resumeAll?.() } catch (e) {} try { S.anims?.resumeAll?.() } catch (e) {}
      __ctHoldStart();
    }
    if (S.__ctOvPrev && !ov) __ctHoldStart();          // qualquer janela que fechou (as que pausam sozinhas também)
    S.__ctOvPrev = ov;
  } catch (e) {}
  return U0.apply(this, arguments) }}
/* Refúgio */
{const U0 = Fl.prototype.update; Fl.prototype.update = function () {
  const H = this;
  try {
    const ov = __ctOv.hub || (H.panel || H.__pz || H.__hubDlgO ? "painel" : "");
    if (__ctOv.hub && !H.__ctBz) { H.__ctBz = { busy: H.__busy }; H.__busy = !0; H.path = null; H.pending = null }
    else if (!__ctOv.hub && H.__ctBz) { H.__busy = !!H.__ctBz.busy && !!(H.panel || H.__pz); H.__ctBz = null; H.__slPv = !0; H.__stPv = !0 }
    if (H.__ctOvPrev && !ov) __ctHoldStart();          // as ações do herói passam pelo inputManager (justDown/isDown seguram)
    H.__ctOvPrev = ov;
  } catch (e) {}
  return U0.apply(this, arguments) }}
