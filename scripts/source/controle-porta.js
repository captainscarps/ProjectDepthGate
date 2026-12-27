/* ══ Porta única do controle (p216.411) ══════════════════════════════════════════════════════════════════════════════
   Revisão de QA do gamepad. O jogo tem ~20 trechos que leem o controle por conta própria (menus, livros, diálogos,
   minijogos). Todos passam por navigator.getGamepads(), então as regras ficam aqui, num lugar só:
   1) TROCA DE TELA: quando uma janela abre, fecha ou troca, todo botão que estava apertado "some" para o jogo inteiro até
      ser solto. O A que abriu não confirma, o B que fechou não esquiva, o ◀ que fechou o pergaminho não abre o diário.
      Nas janelas o direcional analógico também precisa voltar ao centro. Andar nunca é travado.
   2) ANALÓGICO NOS MENUS: liga em 0,6 e só desliga abaixo de 0,35 (alavanca tremendo contava vários passos) e vale um
      eixo por vez (na diagonal não anda em dois sentidos).
   3) VÁRIOS CONTROLES: vale o último que foi usado; um aparelho "fantasma" na primeira posição não rouba o comando.
   4) B/Esc que fecha uma janela não abre a pausa por trás; pausa e mochila não abrem por cima de fala, diário, pergunta,
      portal ou janela do sistema.
   5) LB/RB só existem onde há abas: viravam as teclas Q/E, que confirmam ou recusam nas perguntas.
   6) Controle desconectado no meio da partida: o jogo pausa sozinho.
   7) ◀ do diário respeita as travas e a troca de botões. Y abre as Novidades no menu. B também avança as falas. ══ */
{
  const now = () => performance.now(), G = () => window.__DED_GAME;
  const dom = () => { const v = []; for (const e of document.body.children) { if (e.tagName !== "DIV" || e.id === "game" || !e.isConnected) continue; const s = e.style; if (s.display === "none" || s.pointerEvents === "none") continue;
      if (/^(hb-scroll|ach-list|dm-ov|dg-acc|depthgate-cinematic-overlay)$/.test(e.id) ? e.offsetWidth > 200 : (+s.zIndex || 0) >= 1000 && e.offsetWidth > 200 && e.offsetHeight > 150) v.push(e.id || "dom") } return v.join() };
  const P = window.__cgPorta = { ctx: "", viva: !1, mudou: 0, ativo: -1, masc: {}, eixo: {}, esc: { t: 0, ov: 0 } };

  /* retrato barato da tela: [é o herói quem está no comando?, assinatura] */
  P.tela = () => {
    const g = G(); if (!g?.scene?.scenes) return [!1, "boot"];
    const A = g.scene.scenes.filter(s => s.sys?.settings?.active && s.sys.settings.visible !== !1).map(s => s.sys.settings.key).filter(k => !/^(LazyMaps|FxOverlay|Lighting|HubUI|UI)$/.test(k)), has = k => A.includes(k), d = dom(), pu = window.__padUI || 0, at = k => { const s = g.scene.getScene(k); return s?.sys?.isActive?.() ? s : null };
    let sig = A.join() + "|" + d + "|" + pu, viva = !d && !pu;
    if (A.some(k => /Book$|SkillTreeScene|HallOfFame/.test(k))) return [!1, sig];
    if (has("ValdrakAntiga")) { const V = at("ValdrakAntiga"); return [!V?.pauseOn && viva, sig + "|" + !!V?.pauseOn] }
    for (const k of ["ArcticPrologue", "ReturnJourney"]) if (has(k)) { const V = at(k); return [!V?.pauseOn && !d, sig + "|" + !!V?.pauseOn] }   // o prólogo e a volta são jogados: alavanca livre
    if (has("Game")) { const S = at("Game"), u = at("UI"); viva = viva && S?.state === "playing" && !S.uiOpen; sig += `|${S?.levelId}|${S?.state}|${S?.uiOpen ? 1 : 0}`;
      if (!viva && u) { let n = 0; for (const o of u.children?.list || []) o.list?.length > 3 && o.visible && (o.depth ?? 0) >= 900 && n++;
        sig += "|" + [n, u.nameEntry, u.__dlgOpen, u.__qDia, u.pauseMenu?.open, u.inventoryUI?.open, u.skillTree?.open, u.shopUI?.open || u.shopUI?.__lj?.open, u.shopUI?.confirmOpen, u.settingsPanel?.open, u.storyPanel?.visible, u.blessingPanel?.visible, u.eventPanel?.visible, u.result?.isVisible?.(), u.__etp?.open].map(v => typeof v === "number" ? v : v ? 1 : 0).join("") }
      return [viva, sig] }
    if (has("Hub")) { const H = at("Hub"), U = at("HubUI"), f = [H?.panel, H?.__pz, H?.__hubDlgO, U?.__hiOpen, U?.__spHub?.open].map(v => v ? 1 : 0).join(""); return [viva && f === "00000", sig + "|" + f + "|" + (H?.area || "")] }
    if (has("Traversal")) { const T = at("Traversal"); return [viva && T?.state === "playing" && !T.uiOpen, sig + `|${T?.state}|${T?.uiOpen ? 1 : 0}`] }
    const M = at("MainMenu") || at("ClassSelect"); return [!1, sig + "|" + [M?.subPanel, M?.modal, M?.settingsPanel?.open, M?.__novC].map(v => v ? 1 : 0).join("")]
  };
  const ap = b => !!b && (b.pressed || b.value > .5);
  const G0 = navigator.getGamepads?.bind(navigator);
  const ler = () => {
    const raw = Array.from(G0() || []), con = raw.filter(p => p && p.connected); if (!con.length) { P.masc = {}; P.eixo = {}; return raw }
    /* controle em uso: o último com botão apertado ou alavanca bem empurrada */
    if (con.length > 1) { const u = con.find(p => p.index !== P.ativo && (p.buttons.some(ap) || Math.abs(p.axes[0] || 0) > .6 || Math.abs(p.axes[1] || 0) > .6)), a = con.find(p => p.index === P.ativo);
      if (u && !(a && a.buttons.some(ap))) { P.ativo = u.index; P.masc = {}; P.eixo = {} } }
    let p = con.find(q => q.index === P.ativo); if (!p) { p = con.find(q => q.mapping === "standard") || con[0]; P.ativo = p.index; P.masc = {}; P.eixo = {} }
    let viva = P.viva, ctx = P.ctx; try { [viva, ctx] = P.tela() } catch (e) {}
    if (ctx !== P.ctx || document.hidden) { const antes = P.viva; P.ctx = ctx; P.viva = viva; P.mudou = now();
      p.buttons.forEach((b, i) => ap(b) && (P.masc[i] = 1)); viva || (P.eixoMasc = Math.hypot(p.axes[0] || 0, p.axes[1] || 0) > .35, P.eixo = {}) }
    const B = p.buttons.map((b, i) => { const on = ap(b); if (P.masc[i]) { if (on) return { pressed: !1, touched: !1, value: 0 }; delete P.masc[i] } return b });
    const X = Array.from(p.axes || []);
    if (!viva) { const ax = X[0] || 0, ay = X[1] || 0;
      if (P.eixoMasc) { Math.hypot(ax, ay) < .35 && (P.eixoMasc = !1); X[0] = X[1] = 0 }
      else { const e = P.eixo, li = (k, v) => { const s = Math.sign(v), m = Math.abs(v); e[k] = e[k] && s === e[k] && m > .35 ? e[k] : m > .6 ? s : 0 }; li("x", ax); li("y", ay);
        if (e.x && e.y) { e.dom ||= Math.abs(ax) > Math.abs(ay) ? "x" : "y" } else e.dom = e.x ? "x" : e.y ? "y" : "";
        X[0] = e.dom === "x" ? e.x : 0; X[1] = e.dom === "y" ? e.y : 0 } }
    const q = { id: p.id, index: p.index, connected: !0, mapping: p.mapping, timestamp: p.timestamp, buttons: B, axes: X, vibrationActuator: p.vibrationActuator, hapticActuators: p.hapticActuators };
    const R = raw.map(r => r && r.index === p.index ? q : null); R[0] ||= q; return R;   // alguns trechos leem só a 1ª posição
  };
  if (G0) { const f = () => { try { return ler() } catch (e) { return G0() } }; try { Object.defineProperty(navigator, "getGamepads", { value: f, configurable: !0, writable: !0 }) } catch (e) { navigator.getGamepads = f } }

  /* ── que janela está na frente? (pausa e mochila não contam: têm regras próprias) ── */
  P.janela = () => { const g = G(), S = g?.scene?.getScene("Game"), u = g?.scene?.getScene("UI"); if (!S?.sys?.isActive?.()) return "";
    if (u?.__dlgOpen) return "fala"; if (u?.__qDia) return "diário"; if (S.__portalModalOpen || S.__riftModalOpen) return "portal"; if (S.__cbOpen) return "painel"; if ((window.__padUI || 0) > 0) return "pergunta";
    const d = dom(); if (d) return d; if (u?.storyPanel?.visible) return "história"; if (u?.blessingPanel?.visible) return "bênção"; return "" };
  /* o Esc (ou B) que fecha uma janela não abre a pausa por trás */
  window.addEventListener("keydown", e => { if (e.key !== "Escape") return; const S = G()?.scene?.getScene("Game"); P.esc = { t: now(), ov: !!(S?.sys?.isActive?.() && (S.uiOpen || P.janela())) } }, !0);
  for (const C of [Bd, Cd]) { const T0 = C.prototype.toggle; C.prototype.toggle = function () {
      if (!this.open) { if (P.janela()) return; if (C === Bd && P.esc.ov && now() - P.esc.t < 450 && !this.ui?.inventoryUI?.open) { P.esc.ov = !1; return } }
      return T0.apply(this, arguments) } }

  /* ── teclas que o controle envia aos menus ── */
  { const U0 = to.prototype.uiPress, abas = () => { const g = G(), on = k => { const s = g.scene.getScene(k); return s?.sys?.isActive?.() ? s : null };
      if (on("Game")) { const u = on("UI"); return !P.janela() && !!(u && (u.inventoryUI?.open || u.settingsPanel?.open || u.shopUI?.open || u.shopUI?.__lj?.open || u.__hallOfFameUI?.open)) }
      return (window.__padUI || 0) === 0 && !dom() };
    to.prototype.uiPress = function (a) {
      if ((a === "UI_LB" || a === "UI_RB") && !abas()) return;
      if (a === "UI_BACK" && this.game.scene.isActive("Game") && this.game.scene.getScene("UI")?.__dlgOpen) a = "UI_CONFIRM";
      if (a === "UI_ALT") { const M = this.game.scene.isActive("MainMenu") && this.game.scene.getScene("MainMenu"); if (M && !M.subPanel && !M.modal && !M.settingsPanel?.open && !M.__novC && !dom() && M.__novBtn) { __novOpen(M); return } }
      return U0.call(this, a) } }

  /* ── ◀ abre o diário (era lido em quests.js sem olhar as travas) ── */
  P.diario = () => { try { const im = G().inputManager; if (__ctHold.max && __ctHolding()) return !1; if (now() - P.mudou < 150) return !1;
      for (const [a, L] of Object.entries(im.bindings?.gamepad || {})) if ((L || []).includes(14)) return !1;   // botão dado a outra ação em Controles
      return !P.janela() } catch (e) { return !0 } };

  /* ── mochila: X descarta só na aba EQUIPAMENTO e pede para apertar de novo (X também é o ataque: sumia item sem querer) ── */
  { const K0 = Cd.prototype.handleKey; Cd.prototype.handleKey = function (k) {
      if (k === "Delete" && this.open && __ctPad() && !this.__dnOf && (this.__tab || 0) === 0) { const it = this.focus?.area === "inv" ? this.focusedItem?.() : null; if (!it || it.type === "quest") return !0;
        const A = this.__cgDel, n = now(); if (A && A.uid === it.uid && n - A.t < 260 || n - (this.__cgDelT || 0) < 700) return !0;
        if (!A || A.uid !== it.uid || n - A.t > 3200) { this.__cgDel = { uid: it.uid, t: n }; this.select({ source: "inv", uid: it.uid }); const b = this.dropBtn; try { b.__ctIn = 1; b.setText(__L3(`${__ctG(2)} DE NOVO`, `${__ctG(2)} AGAIN`)); b.__ctIn = 0; b.setColor("#ffd24a") } catch (e) {} setTimeout(() => { try { b.setColor("#f6e7c8"); this.__cgDel?.t === n && (this.__cgDel = null, this.open && this.refresh()) } catch (e) {} }, 3200); return !0 }
        this.__cgDelT = n }
      this.__cgDel = null; try { this.dropBtn?.setColor("#f6e7c8") } catch (e) {} return K0.apply(this, arguments) } }

  /* ── o Refúgio já fica carregado atrás da tela de fim de run e das janelas da conta: lá dentro ninguém lê o controle ── */
  { const PP = Fl.prototype.__padPanel; Fl.prototype.__padPanel = function () { if (dom()) { this.__padPv = { u: !0, d: !0, l: !0, r: !0, a: !0, x: !0, s: !0 }; return } return PP.apply(this, arguments) } }

  /* ── controle desconectado: pausa ── */
  window.addEventListener("gamepaddisconnected", e => { try { if (e.gamepad && P.ativo >= 0 && e.gamepad.index !== P.ativo) return; const g = G(), im = g.inputManager; im.padButtons = []; im.bridgePrev = {};
      const S = g.scene.getScene("Game"); if (S?.sys?.isActive?.() && S.state === "playing" && !S.uiOpen && !S.player?.dead) { P.esc.ov = !1; g.scene.getScene("UI")?.pauseMenu?.toggle?.() }
      const H = g.scene.getScene("Hub"); if (H?.sys?.isActive?.() && !H.panel && !H.__pz && !H.__busy) H.__pzOpen?.() } catch (x) {} });

  /* ── prólogo do rio e volta: PULAR DIÁLOGO só funcionava no toque/mouse; no controle é o B ── */
  setTimeout(() => { try { const A = __ArcticPrologue.prototype, U0 = A.update; A.update = function () { const r = U0.apply(this, arguments);
      try { const S = this, im = S.game.inputManager, pad = im?.device === "gamepad";
        S.pauseOn && (S.__cgPz = now());
        if (pad && !S.pauseOn && !S.leaving && S.speaking && im.justDown("DASH") && now() - (S.__cgPz || 0) > 350 && now() - (S.__cgSk || 0) > 250) { S.__cgSk = now(); S.skipLine() }
        const b = S.skipBtn, t = b?.setText ? b : b?.list?.find?.(o => o.type === "Text"); if (t) { t.__t0 ??= t.text; const v = pad ? `${t.__t0.replace(/\s*▸$/, "")} (${__ctG(1)})` : t.__t0; t.text !== v && t.setText(v) }
      } catch (e) {} return r } } catch (e) {} }, 50);

  /* ── prólogo e volta: andando, o controle não vira tecla de menu (o B mandava Esc e abria a pausa) ── */
  { const IP = to.prototype, B0 = IP.bridgeActive; IP.bridgeActive = function () { try { if (!(window.__padUI > 0)) for (const k of ["ArcticPrologue", "ReturnJourney"]) { const V = this.game.scene.isActive(k) && this.game.scene.getScene(k); if (V) return !!V.pauseOn } } catch (e) {} return B0.apply(this, arguments) } }

  /* ── menu principal: "Y" ao lado de NOVIDADES quando o controle está em uso ── */
  setInterval(() => { try { const M = G()?.scene?.getScene("MainMenu"), b = M?.sys?.isActive?.() && M.__novBtn; if (!b?.scene) return; b.__t0 ??= b.text; const t = (__ctPad() ? `${__ctG(3)}  ` : "") + b.__t0; b.text !== t && b.setText(t) } catch (e) {} }, 400);
}
