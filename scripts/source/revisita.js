/* ══ p216.239: a Fenda Desafio sai — a Guardiã reabre os portais já vencidos ═════════════════════════════════════════
   • A Fenda Desafio (masmorra procedural sem save) não é mais oferecida. O código dela fica parado (rift.js / ajustes.js),
     sem nenhuma entrada no jogo; o bestiário não cita mais a Fenda como lugar dos monstros.
   • No fim da conversa com a Guardiã Elyndra (Refúgio), no lugar da oferta da Fenda, ela mostra os portais das regiões
     já concluídas para refazer — serve para buscar itens que ficaram para trás e terminar missões que se perderam ao
     passar por elas.
   • Cada volta à mesma região deixa os inimigos e o chefe mais fortes (por região, guardado no save do herói):
     1ª revisita +30% de vida e +15% de dano; cada nova volta soma o mesmo, até a 5ª (+150% / +75%). Isso vem por cima
     da escala normal pelo nível e equipamento. O menu mostra quantas vezes cada região já foi refeita e o perigo da
     próxima. */
function __rvKey(S) { return __stKey(S) + ":revisitas" }
function __rvGet(S) { try { return JSON.parse(localStorage.getItem(__rvKey(S)) || "{}") } catch (e) { return {} } }
function __rvBump(S, id) { const o = __rvGet(S); o[id] = (o[id] || 0) + 1; try { localStorage.setItem(__rvKey(S), JSON.stringify(o)) } catch (e) {} return o[id] }
const __RV_MAX = 5, __rvHp = n => 1 + .3 * Math.min(n, __RV_MAX), __rvDmg = n => 1 + .15 * Math.min(n, __RV_MAX);
function __rvName(id) { const n = ki?.[id]?.name || id; try { return __T(n) } catch (e) { return n } }
function __revisitMenu(S) {
  if (!S || S.transitioning || S.__riftModalOpen) return;
  const info = id => { try { return window.__rvInfo?.[id]?.(S) || null } catch (e) { return null } }, nova = id => id === "kagoshima" && !__KA.done(S) || !!info(id)?.nova;   /* p216.423: Kagoshima entra na lista antes de ser vencida */
  const done = __HUBD.filter(id => __isPortalDone(S, id)); if (!done.length) return;
  const ui = S.scene.get("UI") || S; if (!ui) return;
  S.__riftModalOpen = !0; S.uiOpen = !0; S.physics?.pause?.(); S.player?.setVelocity?.(0, 0);
  const SER = "Georgia, 'Times New Roman', serif", MONO = "'Courier New', monospace", rv = __rvGet(S);
  const cols = 2, rows = Math.ceil(done.length / cols), bw = 190, bh = 30, gap = 6;
  const W = 430, H = 118 + rows * (bh + gap) + 36, cx = Math.round(_ / 2), cy = Math.round(st / 2), x0 = cx - W / 2, y0 = cy - H / 2;
  const R = ui.add.container(0, 0).setDepth(9970);
  const dim = ui.add.rectangle(cx, cy, _ * 1.5, st * 1.5, 0x050403, .78).setInteractive(); R.add(dim);
  const bg = ui.add.graphics(); bg.fillStyle(0x0e0906, .98).fillRoundedRect(x0, y0, W, H, 10).lineStyle(2, 0xc9a24a, .95).strokeRoundedRect(x0, y0, W, H, 10)
    .lineStyle(1, 0x3d2c18, .85).strokeRoundedRect(x0 + 4, y0 + 4, W - 8, H - 8, 8); R.add(bg);
  const tx = (x, y, s, st2) => { const t = ui.add.text(x, y, s, { fontFamily: SER, fontSize: "9px", color: "#f3e8c8", stroke: "#0a0604", strokeThickness: 2, ...st2 }); R.add(t); return t };
  tx(cx, y0 + 12, __L3("✦ PORTAIS PARA REVISITAR ✦", "✦ PORTALS TO REVISIT ✦", "✦ PORTALES PARA REVISITAR ✦"), { fontStyle: "bold", fontSize: "13px", color: "#ffe9a8", strokeThickness: 3 }).setOrigin(.5, 0);
  tx(cx, y0 + 30, "— GUARDIÃ ELYNDRA —", { fontFamily: MONO, fontStyle: "bold", fontSize: "8.5px", color: "#ffd24a" }).setOrigin(.5, 0);
  tx(cx, y0 + 48, __L3("\"Os portais que você já atravessou ainda me obedecem. Posso reabri-los, para buscar o que ficou para trás ou terminar o que se perdeu no caminho. Mas a Ruptura lembra de quem volta: a cada visita, a região fica mais perigosa.\"",
    "\"The portals you have crossed still obey me. I can reopen them, to fetch what was left behind or finish what was lost on the way. But the Rupture remembers those who return: each visit makes the region more dangerous.\"",
    "\"Los portales que ya cruzaste aún me obedecen. Puedo reabrirlos, para buscar lo que quedó atrás o terminar lo que se perdió en el camino. Pero la Ruptura recuerda a quien vuelve: cada visita hace la región más peligrosa.\""),
    { align: "center", lineSpacing: 3, wordWrap: { width: W - 44 } }).setOrigin(.5, 0);
  const items = []; let sel = 0, closed = !1, ask = null, cs = 0, CB = null, lockT = performance.now() + 450;
  const locked = () => performance.now() < lockT;   // o toque/botão que fechou o diálogo não escolhe nada
  const gx = cx - (cols * bw + (cols - 1) * gap) / 2, gy = y0 + 112;
  done.forEach((id, i) => { const c = i % cols, r = Math.floor(i / cols), bx = gx + c * (bw + gap), by = gy + r * (bh + gap), n = rv[id] || 0;
    const g = ui.add.graphics(), nm = tx(bx + 8, by + 4, __rvName(id), { fontStyle: "bold", fontSize: "9.5px", fixedWidth: bw - 16 });
    const pe = Math.round((__rvHp(n + 1) - 1) * 100);
    const sub = tx(bx + 8, by + 17, nova(id) ? info(id)?.sub || __KA.convite(S) : (info(id)?.sub ? info(id).sub + " · " : "") + (n && !info(id)?.sub ? __L3(`Revisitas: ${n}`, `Revisits: ${n}`, `Revisitas: ${n}`) + " · " : "") + __L3(`Perigo: +${pe}% de vida`, `Danger: +${pe}% health`, `Peligro: +${pe}% de vida`),
      { fontFamily: MONO, fontSize: "7.5px", color: n >= __RV_MAX - 1 ? "#fca5a5" : "#d9c79a", fixedWidth: bw - 16 });
    const z = ui.add.zone(bx + bw / 2, by + bh / 2, bw, bh).setInteractive({ useHandCursor: !0 });
    z.on("pointerover", () => { sel = i; draw() }); z.on("pointerdown", () => ask == null && !locked() && go(i)); R.add([g, z]); R.bringToTop(nm); R.bringToTop(sub);
    items.push({ g, bx, by, w: bw, id }) });
  const nb = { bx: cx - 70, by: y0 + H - 32, w: 140 }, ng = ui.add.graphics(); R.add(ng);
  const nt = tx(cx, nb.by + 12, __L3("AGORA NÃO", "NOT NOW", "AHORA NO"), { fontStyle: "bold", fontSize: "9.5px", color: "#d1c7b7" }).setOrigin(.5, .5);
  const nz = ui.add.zone(cx, nb.by + 12, 140, 24).setInteractive({ useHandCursor: !0 }); nz.on("pointerover", () => { sel = items.length; draw() }); nz.on("pointerdown", () => ask == null && !locked() && close()); R.add(nz);
  function draw() { window.__rvSel = [sel, ask, cs]; items.forEach((it, i) => { const on = i === sel; it.g.clear().fillStyle(on ? 0x3a2a12 : 0x1c140b, .96).fillRoundedRect(it.bx, it.by, it.w, bh, 4)
      .lineStyle(on ? 2 : 1, on ? 0xffffff : 0xc9a24a, .9).strokeRoundedRect(it.bx, it.by, it.w, bh, 4) });
    const on = sel === items.length; ng.clear().fillStyle(on ? 0x3a2c1d : 0x241a10, .95).fillRoundedRect(nb.bx, nb.by, nb.w, 24, 4).lineStyle(on ? 2 : 1, on ? 0xffffff : 0x8a7f66, .9).strokeRoundedRect(nb.bx, nb.by, nb.w, 24, 4);
    nt.setColor(on ? "#ffffff" : "#d1c7b7") }
  function shut() { closed = !0; S.__riftModalOpen = !1; ui.input.keyboard?.off("keydown", key); R.destroy() }
  function close() { if (closed) return; shut(); S.uiOpen = !1; S.physics?.resume?.(); S.__uiClosedAt = performance.now(); S.__uiClosedF = S.game.loop.frame }
  // confirmação: escolher um portal abre "Entrar em …?" com ENTRAR / VOLTAR (VOLTAR também com Esc / B)
  function askOpen(i) { ask = i; cs = 0; lockT = performance.now() + 300; const id = items[i].id, pe = Math.round((__rvHp((rv[id] || 0) + 1) - 1) * 100);
    CB = ui.add.container(0, 0).setDepth(9975); const w = 300, h = 96, x = cx - w / 2, y = cy - h / 2;
    const bk = ui.add.rectangle(cx, cy, _ * 1.5, st * 1.5, 0, .45).setInteractive(); bk.on("pointerdown", () => !locked() && askClose());
    const g = ui.add.graphics().fillStyle(0x140d07, .99).fillRoundedRect(x, y, w, h, 8).lineStyle(2, 0xffd24a, .95).strokeRoundedRect(x, y, w, h, 8);
    const t = ui.add.text(cx, y + 12, __L3(`Entrar em ${__rvName(id)}?`, `Enter ${__rvName(id)}?`, `¿Entrar en ${__rvName(id)}?`), { fontFamily: SER, fontStyle: "bold", fontSize: "11px", color: "#ffe9a8", stroke: "#0a0604", strokeThickness: 2, align: "center", wordWrap: { width: w - 24 } }).setOrigin(.5, 0);
    const t2 = ui.add.text(cx, y + 32, nova(id) ? info(id)?.sub || __KA.convite(S) : info(id)?.ask || __L3(`Inimigos e chefe +${pe}% de vida`, `Enemies and boss +${pe}% health`, `Enemigos y jefe +${pe}% de vida`), { fontFamily: MONO, fontSize: "8px", color: "#fca5a5", stroke: "#0a0604", strokeThickness: 2, align: "center", wordWrap: { width: w - 20 } }).setOrigin(.5, 0);
    CB.add([bk, g, t, t2]); CB.btn = [];
    [[__L3("ENTRAR", "ENTER", "ENTRAR"), cx - 70], [__L3("VOLTAR", "BACK", "VOLVER"), cx + 70]].forEach(([lb, bx], k) => {
      const bg = ui.add.graphics(), tt = ui.add.text(bx, y + h - 22, lb, { fontFamily: SER, fontStyle: "bold", fontSize: "9.5px", color: "#fff", stroke: "#0a0604", strokeThickness: 2 }).setOrigin(.5, .5);
      const zz = ui.add.zone(bx, y + h - 22, 116, 24).setInteractive({ useHandCursor: !0 }); zz.on("pointerover", () => { cs = k; drawAsk() }); zz.on("pointerdown", () => { if (locked()) return; cs = k; askOk() });
      CB.add([bg, tt, zz]); CB.btn.push({ bg, tt, bx, by: y + h - 34 }) });
    R.add(CB); drawAsk() }
  function drawAsk() { window.__rvSel = [sel, ask, cs]; CB?.btn.forEach((b, k) => { const on = k === cs; b.bg.clear().fillStyle(k ? (on ? 0x3a2c1d : 0x241a10) : (on ? 0x5a3a10 : 0x2e2008), .96).fillRoundedRect(b.bx - 58, b.by, 116, 24, 4)
      .lineStyle(on ? 2 : 1, on ? 0xffffff : 0xc9a24a, .9).strokeRoundedRect(b.bx - 58, b.by, 116, 24, 4); b.tt.setColor(on ? "#ffffff" : "#d1c7b7") }) }
  function askClose() { CB?.destroy(); CB = null; ask = null; lockT = performance.now() + 200; draw() }
  function askOk() { if (cs === 0) go2(ask); else askClose() }
  function go(i) { if (closed) return; if (i >= items.length) return close(); askOpen(i) }
  function go2(i) { if (closed) return; const id = items[i].id; shut();
    if (nova(id)) { S.uiOpen = !1; S.physics?.resume?.(); if (id === "irkal" && !__IK.st(S)) return __ikComeca(S); if (id === "severin" && !__SV.st(S)) return __svComeca(S); return id !== "kagoshima" || __KA.st(S) ? __qGo(S, id) : __kgComeca(S, 1) }
    const n = __rvBump(S, id); S.game.events.emit("ui:banner", __L3(`✦ REVISITANDO: ${__rvName(id).toUpperCase()} ✦`, `✦ REVISITING: ${__rvName(id).toUpperCase()} ✦`, `✦ REVISITANDO: ${__rvName(id).toUpperCase()} ✦`), "#ffd24a");
    __goLevel(S, id, { revisit: n }) }
  const mv = (dx, dy) => { if (sel >= items.length) { if (dy < 0) sel = items.length - 1; draw(); return }
    let c = sel % cols + dx, r = Math.floor(sel / cols) + dy; if (dy > 0 && r * cols + Math.max(0, c) >= items.length) { sel = items.length; draw(); return }
    c = Math.max(0, Math.min(cols - 1, c)); r = Math.max(0, r); sel = Math.min(items.length - 1, r * cols + c); draw() };
  function key(ev) { if (closed) return; const k = ev.key; let h = !0;
    if (locked()) { ev.stopImmediatePropagation?.(); return }
    if (ev.isTrusted === !1 && /^[qQeE]$/.test(k)) { ev.stopImmediatePropagation?.(); return }
    if (ask != null) { if (k === "ArrowLeft" || k === "a" || k === "A" || k === "ArrowRight" || k === "d" || k === "D") { cs = 1 - cs; drawAsk() }
      else if (k === "Enter" || k === " " || k === "e" || k === "E") askOk(); else if (k === "Escape" || k === "Backspace" || k === "q" || k === "Q") askClose(); else h = !1;
      h && ev.stopImmediatePropagation?.(); return }
    if (k === "ArrowLeft" || k === "a" || k === "A") mv(-1, 0); else if (k === "ArrowRight" || k === "d" || k === "D") mv(1, 0);
    else if (k === "ArrowUp" || k === "w" || k === "W") mv(0, -1); else if (k === "ArrowDown" || k === "s" || k === "S") mv(0, 1);
    else if (k === "Enter" || k === " " || k === "e" || k === "E") go(sel); else if (k === "Escape" || k === "Backspace" || k === "q" || k === "Q") close(); else h = !1;
    h && ev.stopImmediatePropagation?.() }
  ui.input.keyboard?.on("keydown", key); dim.on("pointerdown", () => ask == null && !locked() && close());
  // controle: o jogo já converte o controle em teclas enquanto há uma janela aberta (D-pad/analógico = setas,
  // A = Enter, B = Esc, LB/RB = q/e). Antes este menu também lia o controle direto → cada aperto contava 2 vezes e
  // LB/RB fechavam ou entravam. Agora só as teclas; q/e vindas do controle (eventos sintéticos) são ignoradas.
  draw() }
__offerRiftPrompt = function (S) { return __revisitMenu(S) };
// bestiário: a Fenda não é mais lugar de encontro
try { for (const [k, v] of Object.entries(__BK_EXTRA_WHERE)) if (/Fenda Desafio/.test(v)) __BK_EXTRA_WHERE[k] = v.replace(", Fenda Desafio &", " &").replace("Fenda Desafio & ", "") } catch (e) {}
// dificuldade da revisita (por cima da escala normal)
function __rvScale(S, n) { const k = S?.__rv; if (!k || !n || n.__rvS) return; n.__rvS = 1;
  n.maxHp = Math.round(n.maxHp * __rvHp(k)); n.hp = n.maxHp; const d = __rvDmg(k);
  if (n.damage != null) n.damage = +(n.damage * d).toFixed(2); n.dmgScale = (n.dmgScale ?? 1) * d; n.bossDamageMult = (n.bossDamageMult ?? 1) * d }
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const k = +(this.sys.settings.data?.revisit || 0); this.__rv = k > 0 ? k : 0;
    const r = C0.apply(this, arguments);
    if (this.__rv) try { this.time.delayedCall(1800, () => this.game.events.emit("ui:banner", __L3(`REVISITA ${this.__rv} — INIMIGOS +${Math.round((__rvHp(this.__rv) - 1) * 100)}% DE VIDA`, `REVISIT ${this.__rv} — ENEMIES +${Math.round((__rvHp(this.__rv) - 1) * 100)}% HEALTH`, `REVISITA ${this.__rv} — ENEMIGOS +${Math.round((__rvHp(this.__rv) - 1) * 100)}% DE VIDA`), "#fca5a5")) } catch (e) {}
    return r } }
// p216.244: numa revisita o cristal já é do herói e não cai de novo — antes a fase não voltava ao Refúgio. Agora, ao
// derrotar o chefe, a Guardiã abre um portal de volta ao lado do herói (dá tempo de pegar o saque; entra com E/toque).
function __rvExitPortal(S) {
  if (!S?.__rv || S.__rvExit || !S.scene.isActive()) return; S.__rvExit = 1;
  const P = S.player, W = S.dungeon?.wallLayer, ok = (x, y) => !W?.getTileAt(Math.floor(x / dt), Math.floor(y / dt))?.collides;
  let x = P.x, y = P.y; for (const [dx, dy] of [[0, -44], [44, 0], [-44, 0], [0, 44], [34, -34], [-34, -34]]) if (ok(P.x + dx, P.y + dy) && ok(P.x + dx, P.y + dy + 20)) { x = P.x + dx; y = P.y + dy; break }
  // redemoinho branco da Guardiã (mesmo dos outros portais que ela abre — pack PixelPortal, portals.js)
  try { const o = __PP.make(S, x, y + 20, "w", 1.2, 0xf2f7ff, y + 2);
    if (o) { o.ov.setAlpha(.42); o.s.setAlpha(0); S.tweens.add({ targets: o.s, alpha: 1, duration: 420 });
      const gl = S.add.image(x, y - 16, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffffff).setScale(.05).setAlpha(.5).setDepth(y + 3);
      S.tweens.add({ targets: gl, scale: .42, alpha: .3, duration: 500, ease: "Quad.easeOut" }) } } catch (e) {}
  S.effectsRef?.burstTinted?.(x, y, 13214282, 18); S.audioRef?.play?.("sfx-endless-depth-up");
  S.game.events.emit("ui:banner", __L3("A GUARDIÃ ABRIU UM PORTAL DE VOLTA AO REFÚGIO", "THE GUARDIAN OPENED A PORTAL BACK TO THE REFUGE", "LA GUARDIANA ABRIÓ UN PORTAL DE VUELTA AL REFUGIO"), "#ffd24a");
  const z = S.add.zone(x, y, 4, 4); z.interactLabel = __L3("Voltar ao Refúgio", "Return to the Refuge", "Volver al Refugio");
  z.interact = () => { if (S.transitioning) return; __goLevel(S, "forest", { hubReturn: !0, fromLevel: S.levelId }) }; S.dungeon.objects.push(z) }
{ const C1 = Sd.prototype.create; Sd.prototype.create = function () { const r = C1.apply(this, arguments);
    if (this.__rv) try { const f = () => this.time.delayedCall(1600, () => __rvExitPortal(this)); this.game.events.on("boss:defeated", f);
      this.events.once("shutdown", () => this.game.events.off("boss:defeated", f)) } catch (e) {}
    return r } }
window.__rvDbg2 = S => __rvExitPortal(S);
{ const SE = Sd.prototype.spawnEnemy; Sd.prototype.spawnEnemy = function () { const n = SE.apply(this, arguments); try { __rvScale(this, n) } catch (e) {} return n } }
{ const SB = Sd.prototype.spawnBoss; Sd.prototype.spawnBoss = function () { const n = SB.apply(this, arguments); try { __rvScale(this, this.boss); __rvScale(this, this.boss2) } catch (e) {} return n } }
window.__rvDbg = { menu: S => __revisitMenu(S), get: S => __rvGet(S) };
// p216.244: diálogo que reabria sozinho — o mesmo toque/tecla que fechava a última fala era lido como "conversar"
// de novo (laço infinito). Ao fechar qualquer diálogo, a interação fica travada por ~0,45 s (mesma trava do inventário).
{ const C2 = Sd.prototype.create; Sd.prototype.create = function () { const r = C2.apply(this, arguments);
    try { const f = () => { this.__uiClosedAt = performance.now() + 100; this.__uiClosedF = this.game.loop.frame };
      this.game.events.on("dlg:closed", f); this.events.once("shutdown", () => this.game.events.off("dlg:closed", f)) } catch (e) {}
    return r } }
