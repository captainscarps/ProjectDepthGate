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
  const items = []; let sel = 0, closed = !1;
  const gx = cx - (cols * bw + (cols - 1) * gap) / 2, gy = y0 + 112;
  done.forEach((id, i) => { const c = i % cols, r = Math.floor(i / cols), bx = gx + c * (bw + gap), by = gy + r * (bh + gap), n = rv[id] || 0;
    const g = ui.add.graphics(), nm = tx(bx + 8, by + 4, __rvName(id), { fontStyle: "bold", fontSize: "9.5px", fixedWidth: bw - 16 });
    const pe = Math.round((__rvHp(n + 1) - 1) * 100);
    const sub = tx(bx + 8, by + 17, (n ? __L3(`Revisitas: ${n}`, `Revisits: ${n}`, `Revisitas: ${n}`) + " · " : "") + __L3(`Perigo: +${pe}% de vida`, `Danger: +${pe}% health`, `Peligro: +${pe}% de vida`),
      { fontFamily: MONO, fontSize: "7.5px", color: n >= __RV_MAX - 1 ? "#fca5a5" : "#d9c79a", fixedWidth: bw - 16 });
    const z = ui.add.zone(bx + bw / 2, by + bh / 2, bw, bh).setInteractive({ useHandCursor: !0 });
    z.on("pointerover", () => { sel = i; draw() }); z.on("pointerdown", () => go(i)); R.add([g, z]); R.bringToTop(nm); R.bringToTop(sub);
    items.push({ g, bx, by, w: bw, id }) });
  const nb = { bx: cx - 70, by: y0 + H - 32, w: 140 }, ng = ui.add.graphics(); R.add(ng);
  const nt = tx(cx, nb.by + 12, __L3("AGORA NÃO", "NOT NOW", "AHORA NO"), { fontStyle: "bold", fontSize: "9.5px", color: "#d1c7b7" }).setOrigin(.5, .5);
  const nz = ui.add.zone(cx, nb.by + 12, 140, 24).setInteractive({ useHandCursor: !0 }); nz.on("pointerover", () => { sel = items.length; draw() }); nz.on("pointerdown", () => close()); R.add(nz);
  function draw() { items.forEach((it, i) => { const on = i === sel; it.g.clear().fillStyle(on ? 0x3a2a12 : 0x1c140b, .96).fillRoundedRect(it.bx, it.by, it.w, bh, 4)
      .lineStyle(on ? 2 : 1, on ? 0xffffff : 0xc9a24a, .9).strokeRoundedRect(it.bx, it.by, it.w, bh, 4) });
    const on = sel === items.length; ng.clear().fillStyle(on ? 0x3a2c1d : 0x241a10, .95).fillRoundedRect(nb.bx, nb.by, nb.w, 24, 4).lineStyle(on ? 2 : 1, on ? 0xffffff : 0x8a7f66, .9).strokeRoundedRect(nb.bx, nb.by, nb.w, 24, 4);
    nt.setColor(on ? "#ffffff" : "#d1c7b7") }
  function shut() { closed = !0; S.__riftModalOpen = !1; ui.input.keyboard?.off("keydown", key); R.destroy() }
  function close() { if (closed) return; shut(); S.uiOpen = !1; S.physics?.resume?.() }
  function go(i) { if (closed) return; if (i >= items.length) return close(); const id = items[i].id; shut();
    const n = __rvBump(S, id); S.game.events.emit("ui:banner", __L3(`✦ REVISITANDO: ${__rvName(id).toUpperCase()} ✦`, `✦ REVISITING: ${__rvName(id).toUpperCase()} ✦`, `✦ REVISITANDO: ${__rvName(id).toUpperCase()} ✦`), "#ffd24a");
    __goLevel(S, id, { revisit: n }) }
  const mv = (dx, dy) => { if (sel >= items.length) { if (dy < 0) sel = items.length - 1; draw(); return }
    let c = sel % cols + dx, r = Math.floor(sel / cols) + dy; if (dy > 0 && r * cols + Math.max(0, c) >= items.length) { sel = items.length; draw(); return }
    c = Math.max(0, Math.min(cols - 1, c)); r = Math.max(0, r); sel = Math.min(items.length - 1, r * cols + c); draw() };
  function key(ev) { if (closed) return; const k = ev.key; let h = !0;
    if (k === "ArrowLeft" || k === "a" || k === "A") mv(-1, 0); else if (k === "ArrowRight" || k === "d" || k === "D") mv(1, 0);
    else if (k === "ArrowUp" || k === "w" || k === "W") mv(0, -1); else if (k === "ArrowDown" || k === "s" || k === "S") mv(0, 1);
    else if (k === "Enter" || k === " " || k === "e" || k === "E") go(sel); else if (k === "Escape" || k === "Backspace" || k === "q" || k === "Q") close(); else h = !1;
    h && ev.stopImmediatePropagation?.() }
  ui.input.keyboard?.on("keydown", key); dim.on("pointerdown", () => close());
  let prev = {}; const poll = () => { if (closed) return; try { const p = [...(navigator.getGamepads?.() || [])].find(p => p && p.connected);
      if (p) { const b = i => !!p.buttons[i]?.pressed, ax = p.axes[0] || 0, ay = p.axes[1] || 0;
        const s = { l: b(14) || ax < -.5, r: b(15) || ax > .5, u: b(12) || ay < -.5, d: b(13) || ay > .5, ok: b(0), no: b(1) || b(9) };
        s.l && !prev.l ? mv(-1, 0) : s.r && !prev.r ? mv(1, 0) : s.u && !prev.u ? mv(0, -1) : s.d && !prev.d ? mv(0, 1) : s.ok && !prev.ok ? go(sel) : s.no && !prev.no && close(); prev = s } } catch (e) {}
    closed || requestAnimationFrame(poll) }; requestAnimationFrame(poll);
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
{ const SE = Sd.prototype.spawnEnemy; Sd.prototype.spawnEnemy = function () { const n = SE.apply(this, arguments); try { __rvScale(this, n) } catch (e) {} return n } }
{ const SB = Sd.prototype.spawnBoss; Sd.prototype.spawnBoss = function () { const n = SB.apply(this, arguments); try { __rvScale(this, this.boss); __rvScale(this, this.boss2) } catch (e) {} return n } }
window.__rvDbg = { menu: S => __revisitMenu(S), get: S => __rvGet(S) };
