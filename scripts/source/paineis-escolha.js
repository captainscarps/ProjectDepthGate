/* ══ p216.265: painéis de escolha refeitos ═══════════════════════════════════════════════════════════════════════════
   • Relicário Selado ("Examinar"): em vez da tela de história com uma lista de texto (que passava por trás do botão
     Continuar), um cartão próprio — introdução, uma linha por selo com a gema na cor do selo (acesa ou apagada), o nome
     e onde ele está, e a barra de progresso dos selos.
   • Eventos com escolha (Estátua Antiga, altares…): painel novo com moldura dourada e botões de verdade, 100%
     navegáveis por teclado e controle — ←/→ (ou ↑/↓) passam por TODOS os botões, inclusive "Sair"; o selecionado fica
     dourado com texto escuro (bem visível); ENTER/A confirma; o mouse/toque também seleciona.
   • A dica de teclas vira uma linha curta embaixo (sem repetir as opções). */
const __PE = { gold: "#e8c060", dark: "#140e08", txt: "#e8dcc0", sub: "#a8987a" };
try { const OS = Vd.prototype.onStoryShow;
  Vd.prototype.onStoryShow = function (d) {
    try { this.__relicBox?.destroy(); this.__relicBox = null; this.storyText?.setVisible(!0) } catch (e) {}
    if (!d?.relic) return OS.apply(this, arguments);
    const r = OS.call(this, { ...d, lines: [] });
    try { this.storyText.setVisible(!1); this.__relicBox = __peRelic(this, d.relic); this.storyPanel.add(this.__relicBox); this.storyPanel.bringToTop(this.storyBtn) } catch (e) { console.warn("[relicário]", e); this.storyText.setVisible(!0); this.storyText.setText((d.lines || []).join("\n\n")) }
    return r } } catch (e) {}
function __peRelic(U, R) {
  const W = 640, cx = W / 2, cw = 470, top = 96, rowH = 29, n = R.seals.length, ch = 50 + n * rowH + 36, C = U.add.container(0, 0);
  const g = U.add.graphics();
  g.fillStyle(0x120c08, .94).fillRoundedRect(cx - cw / 2, top, cw, ch, 10);
  g.lineStyle(2, 0xc9a24a, 1).strokeRoundedRect(cx - cw / 2, top, cw, ch, 10);
  g.lineStyle(1, 0x5a4424, .9).strokeRoundedRect(cx - cw / 2 + 4, top + 4, cw - 8, ch - 8, 8);
  C.add(g);
  C.add(U.add.text(cx, top + 14, R.intro, { fontFamily: "Georgia, serif", fontStyle: "italic", fontSize: "12px", color: "#d8cdb4", align: "center", wordWrap: { width: cw - 40 } }).setOrigin(.5, 0));
  R.seals.forEach((q, i) => { const y = top + 50 + i * rowH, x0 = cx - cw / 2 + 26;
    i && g.lineStyle(1, 0x3a2c18, .9).lineBetween(cx - cw / 2 + 18, y - rowH / 2 - 1, cx + cw / 2 - 18, y - rowH / 2 - 1);
    const col = q.col ?? 0xbff4ff;
    g.fillStyle(0x000000, .5).fillCircle(x0 + 8, y + 1, 9);
    if (q.ok) { g.fillStyle(col, .25).fillCircle(x0 + 8, y, 13); g.fillStyle(col, 1).fillCircle(x0 + 8, y, 7); g.fillStyle(0xffffff, .85).fillCircle(x0 + 6, y - 2, 2.2) }
    else { g.lineStyle(2, 0x6a5a40, 1).strokeCircle(x0 + 8, y, 7) }
    C.add(U.add.text(x0 + 26, y - 6, q.name, { fontFamily: "Georgia, serif", fontStyle: "bold", fontSize: "12px", color: q.ok ? "#f3e6c4" : "#bcae90" }).setOrigin(0, .5));
    C.add(U.add.text(x0 + 26, y + 8, q.room, { fontFamily: "'Courier New', monospace", fontSize: "10px", color: __PE.sub }).setOrigin(0, .5));
    C.add(U.add.text(cx + cw / 2 - 24, y, q.ok ? "DESPERTO" : "ADORMECIDO", { fontFamily: "'Courier New', monospace", fontStyle: "bold", fontSize: "10px", color: q.ok ? "#9fe8a8" : "#8a7f66" }).setOrigin(1, .5)) });
  const by = top + ch - 14, bw = cw - 120, bx = cx - bw / 2;
  g.fillStyle(0x2a2016, 1).fillRoundedRect(bx, by - 5, bw, 10, 5); g.fillStyle(0xc9a24a, 1).fillRoundedRect(bx, by - 5, Math.max(10, bw * R.c / Math.max(1, R.N)), 10, 5);
  C.add(U.add.text(cx, by - 14, `${R.c} de ${R.N} selos despertos`, { fontFamily: "'Courier New', monospace", fontStyle: "bold", fontSize: "10px", color: __PE.gold }).setOrigin(.5));
  return C }
// ── eventos com escolha ─────────────────────────────────────────────────────────────────────────────────────────────
function __peN(U) { return U.eventBtns?.length || 0 }
function __peSel(U) { (U.eventBtns || []).forEach((b, i) => { const on = i === U.eventSel;
    b.setColor(on ? __PE.dark : __PE.txt).setBackgroundColor(on ? "#e8c060" : "#2a1f14").setStroke(on ? "#e8c060" : "#2a1f14", 0);
    b.setText((on ? "▶ " : "") + b.__lbl) }) }
try { const OO = Vd.prototype.onEventOffer, RP = Vd.prototype.refreshEventPrompt, AD = Vd.prototype.adjustEventBox, HK = Vd.prototype.handleEventKey;
  Vd.prototype.onEventOffer = function (ev) { const r = OO.apply(this, arguments);
    try { (this.eventBtns || []).forEach((b, i) => { b.__lbl = b.text; b.setFontFamily("Georgia, serif").setFontSize(12).setPadding(16, 8, 16, 8); b.removeAllListeners("pointerover"); b.on("pointerover", () => { this.eventSel = i; __peSel(this) }) });
      this.eventSel = 0; this.refreshEventPrompt() } catch (e) {}
    return r };
  Vd.prototype.refreshEventPrompt = function () {
    try { if (this.eventBtns?.[0]?.__lbl === undefined) return RP.apply(this, arguments);
      const t = __isTouch();
      this.eventPrompt.setText(t ? "Toque numa opção" : "← → escolher   ·   ENTER confirmar   ·   ESC sair").setColor(__PE.sub).setFontSize(9).setFontStyle("normal");
      __peSel(this); this.adjustEventBox() } catch (e) { return RP.apply(this, arguments) } };
  Vd.prototype.adjustEventBox = function () { const r = AD.apply(this, arguments);
    try { if (!this.eventBg || !this.eventBtns?.length) return r;
      const bws = this.eventBtns.map(b => { const l = b.text; b.setText("▶ " + b.__lbl); const w = b.width; b.setText(l); return w }), gap = 10, tot = bws.reduce((a, b) => a + b, 0) + gap * (bws.length - 1);
      const tw = Math.max(this.eventTitle.width, this.eventText.width), boxW = Math.min(620, Math.max(360, tot + 48, tw + 60)), boxH = (this.eventText.height || 30) + 132;
      const G = this.eventBg; G.clear();
      G.fillStyle(0x000000, .35).fillRoundedRect(-boxW / 2 + 4, -boxH / 2 + 6, boxW, boxH, 10);
      G.fillStyle(0x15100a, .97).fillRoundedRect(-boxW / 2, -boxH / 2, boxW, boxH, 10);
      G.lineStyle(2, 0xc9a24a, 1).strokeRoundedRect(-boxW / 2, -boxH / 2, boxW, boxH, 10);
      G.lineStyle(1, 0x5a4424, .9).strokeRoundedRect(-boxW / 2 + 4, -boxH / 2 + 4, boxW - 8, boxH - 8, 8);
      G.lineStyle(1, 0xc9a24a, .5).lineBetween(-boxW / 2 + 40, -boxH / 2 + 38, boxW / 2 - 40, -boxH / 2 + 38);
      this.eventTitle.setY(-boxH / 2 + 20).setColor("#e8c060").setFontSize(16);
      this.eventText.setY(-boxH / 2 + 46).setOrigin(.5, 0).setColor("#e6dcc6").setFontFamily("Georgia, serif").setFontSize(12);
      let x = -tot / 2; const by = boxH / 2 - 52;
      this.eventBtns.forEach((b, i) => { b.setOrigin(.5).setPosition(x + bws[i] / 2, by); x += bws[i] + gap });
      this.eventPrompt.setOrigin(.5).setY(boxH / 2 - 18) } catch (e) {}
    return r };
  Vd.prototype.handleEventKey = function (k) {
    const n = __peN(this); if (!n || this.eventBtns[0].__lbl === undefined) return HK.apply(this, arguments);
    if (k === "ArrowLeft" || k === "ArrowUp") { this.eventSel = (this.eventSel + n - 1) % n; __peSel(this) }
    else if (k === "ArrowRight" || k === "ArrowDown" || k === "Tab") { this.eventSel = (this.eventSel + 1) % n; __peSel(this) }
    else if (k === "Enter" || k === " " || k === "e" || k === "E") { const b = this.eventBtns[this.eventSel]; b && b.emit("pointerdown") }
    else return HK.apply(this, arguments) } } catch (e) { console.warn("[painéis]", e) }
// ── loja: o item selecionado agora se destaca de verdade (faixa âmbar com borda escura e uma seta);
//    antes era um dourado a 12% sobre o pergaminho, quase invisível ──────────────────────────────────────────────────
try { const RF = bd.prototype.refresh;
  bd.prototype.refresh = function () { const r = RF.apply(this, arguments);
    try { for (const row of this.rows || []) { const on = row.bg.visible;
        if (!row.__pe) { row.__pe = 1; row.__nc = row.name.style.color; row.__pc = row.price.style.color;
          row.arrow = this.ui.add.text(row.bg.x - 4, row.bg.y + 12, "▶", { fontFamily: "Georgia, serif", fontSize: "11px", color: "#7a2a10" }).setOrigin(1, .5); this.root.add(row.arrow) }
        // faixa âmbar forte com borda marrom escura: contrasta com o pergaminho e o texto (escuro/da raridade) continua legível
        row.bg.setFillStyle(0xffc14d, on ? .78 : 0).setStrokeStyle(on ? 2 : 0, 0x5a2a10, 1);
        row.arrow.setVisible(on && row.name.visible) } } catch (e) {}
    return r } } catch (e) { console.warn("[loja]", e) }
