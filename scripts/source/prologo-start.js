/* ── p216.296: START do controle só abre/fecha o menu START · "Pular prólogo" no menu START ─────────────────────
   1) A "ponte" do controle convertia o START em Enter nas telas fora da fase (confirmava escolhas, avançava falas,
      pulava vídeos). Agora o START não faz nada fora do próprio menu START (na fase, ele não fecha mais inventário,
      loja, árvore de habilidades nem história: isso é do B/Esc — scripts/patch_start_menu.py).
   2) Durante o prólogo (prólogo do rio e a Floresta de Eldervale até o fim do Bosque Umbrío) o menu START tem
      "PULAR PRÓLOGO", que leva direto ao Coração da Floresta. No prólogo do rio o menu também ganhou navegação
      pelo controle/teclado (↑/↓, A/Enter, B/Esc). */
{ const U0 = to.prototype.uiPress; to.prototype.uiPress = function (i) { if (i === "UI_START") return; return U0.apply(this, arguments) } }

const __PROL_ROOMS = new Set(["despertar", "clareira", "bosque"]);   // a música do prólogo vale até o fim do Bosque Umbrío
function __prolAtivo(S) {
  try { return !!S?.sys?.isActive?.() && S.level?.id === "forest" && !S.isNavio && S.game.registry.get("mode") !== "endless" && !!S.__prolOn } catch (e) { return !1 }
}
function __prolPorNoCoracao(S, fade) {
  const br = S.roomManager?.byId?.get?.("coracao") || S.roomManager?.rooms?.find?.(r => r.id === "coracao"); if (!br) return;
  const put = () => { if (!S.sys?.isActive?.() || !S.player) return; const c = br.centerPx(), x = c.x, y = c.y + 40;
    S.player.setPosition(x, y); S.player.body?.reset?.(x, y); try { S.cameras.main.centerOn(x, y) } catch (e) {} };
  try { S.__prolFim?.() } catch (e) {}
  if (!fade) { put(); setTimeout(put, 250); setTimeout(put, 900); return }
  const cam = S.cameras.main; cam.fadeOut(260, 0, 0, 0);
  S.time.delayedCall(280, () => { put(); cam.fadeIn(420, 0, 0, 0) });
}
// menu START da fase: na Floresta, durante o prólogo, "HALL DA FAMA" (sem uso nesse momento) vira "PULAR PRÓLOGO"
{ const SH0 = Bd.prototype.show; Bd.prototype.show = function () { const r = SH0.apply(this, arguments);
    try { const b = this.buttons?.[5]; if (this.open && b) { const S = this.gs();
        b.__orig ||= { label: b.t.text, action: b.action };
        if (__prolAtivo(S)) { b.t.setText(__L3("PULAR PRÓLOGO", "SKIP PROLOGUE", "SALTAR PRÓLOGO")); b.action = () => { this.close(); __prolPorNoCoracao(S, !0) } }
        else { b.t.setText(b.__orig.label); b.action = b.__orig.action }
        b.fitK = Math.min(1, 164 / Math.max(1, b.t.width)); this.refresh() } } catch (e) {}
    return r } }
// chegou do prólogo do rio pelo "PULAR PRÓLOGO": a Floresta abre já no Coração
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { const R = this.game.registry; if (R.get("prol:skipHeart") && this.level?.id === "forest") { R.remove("prol:skipHeart"); __prolPorNoCoracao(this, !1) } } catch (e) {}
    return r } }
// prólogo do rio: botão no menu de pausa + navegação por controle/teclado
setTimeout(() => { try { const AC = __ArcticPrologue.prototype.create; __ArcticPrologue.prototype.create = function () { const r = AC.apply(this, arguments);
    try { const S = this; if (S.scene.key !== "ArcticPrologue" || S.ret || !S.pz) return r;
      const PZ = S.pz, pb = PZ.list.find(o => o.type === "Graphics"), bs = PZ.list.filter(o => o.type === "Text" && o.input);
      const cont = bs[0], menu = bs[bs.length - 1]; if (!cont || !menu || cont === menu) return r;
      pb?.clear().fillStyle(0x0f141c, .95).fillRoundedRect(_ / 2 - 130, st / 2 - 84, 260, 214, 10).lineStyle(1.5, 0xc9a24a, .85).strokeRoundedRect(_ / 2 - 130, st / 2 - 84, 260, 214, 10);
      menu.setY(st / 2 + 80);
      const sk = S.add.text(_ / 2, st / 2 + 34, __L3("PULAR PRÓLOGO ▸", "SKIP PROLOGUE ▸", "SALTAR PRÓLOGO ▸"), { fontFamily: cont.style.fontFamily, fontStyle: "bold", fontSize: "14px", color: "#ece2cc", backgroundColor: "#2a2116", padding: { x: 18, y: 8 }, fixedWidth: 200, align: "center" }).setOrigin(.5).setInteractive({ useHandCursor: !0 });
      try { typeof Gt === "function" && Gt(sk, 12, 6) } catch (e) {}
      const pular = () => { S.uiTap = !0; S.togglePause(!1); S.game.registry.set("prol:skipHeart", 1); S.finish(!0) };
      sk.on("pointerover", () => sk.setColor("#ffd24a")); sk.on("pointerout", () => sk.setColor("#ece2cc")); sk.on("pointerdown", pular);
      PZ.addAt(sk, PZ.getIndex(menu));
      const L = [cont, sk, menu]; let sel = 0;
      const pinta = () => L.forEach((b, k) => b.setColor(k === sel ? "#ffd24a" : "#ece2cc"));
      const TP = S.togglePause; S.togglePause = function (on) { const v = TP.apply(this, arguments); if (S.pauseOn) { sel = 0; pinta() } return v };
      const kd = (ev) => { if (!S.pauseOn || S.leaving) return; const k = ev.key;
        if (k === "ArrowDown" || k === "s" || k === "S") { sel = (sel + 1) % L.length; pinta() }
        else if (k === "ArrowUp" || k === "w" || k === "W") { sel = (sel + L.length - 1) % L.length; pinta() }
        else if (k === "Enter" || k === " " || k === "z" || k === "Z") { ev.preventDefault?.(); L[sel].emit("pointerdown") }
        else if (k === "Escape" || k === "Backspace") S.togglePause(!1);
        else return; ev.stopImmediatePropagation?.() };
      window.addEventListener("keydown", kd, !0); S.events.once("shutdown", () => window.removeEventListener("keydown", kd, !0));
    } catch (e) { console.warn("[prólogo] pular", e) }
    return r } } catch (e) { console.warn("[prólogo] gancho start", e) } }, 0);
