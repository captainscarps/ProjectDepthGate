/* ══ p216.395 — O clima também vale no Refúgio ══════════════════════════════════════════════════════════════════════════
   Antes o Refúgio só tinha uma chuva fina sorteada por dia. Agora usa o MESMO clima das fases:
   · natural (tempestade com raios, garoa, neblina, céu limpo): quem sai da Floresta encontra no Refúgio o tempo que deixou lá
     fora — e leva o do Refúgio de volta; no modo infinito ele é sorteado e muda sozinho;
   · magia do clima da cabana (Sol, Tempestade, Outono, Inverno): céu, folhas/neve caindo e chão, árvores e plantas repintados;
   · noite da cabana continua valendo (menos com a magia do Sol e do Outono, como nas fases).
   Dentro da forja e da taverna não chove: o som para e a chuva some. */
const __RC_KEY = "clima:fora";
const __rcSave = (S, w) => S.game.registry.set(__RC_KEY, { w, t: Date.now() });
const __rcLoad = S => { const d = S.game.registry.get(__RC_KEY); return d && Date.now() - d.t < 9e5 ? d.w : null };
const __RC_PAINT = /^(rf-ground|rf-deco|vh-props|vh-herb-bed|vh-herb-hut|vh-house)$/;
function __rcSeason(H, mode) {
  mode = mode === "outono" || mode === "inverno" ? mode : null; if (H.__rcSe === mode) return; H.__rcSe = mode;
  const T = H.textures;
  for (const o of H.children.list) { const k = o.__rc0 || o.texture?.key; if (!k || !__RC_PAINT.test(k)) continue;
    const nk = mode ? __cbPaint(H, k, mode) : k; if (!nk || !T.exists(nk)) continue;
    const an = o.anims?.currentAnim?.key; if (an && mode) o.anims.stop();
    const fr = o.frame.name; o.setTexture(nk, fr); if (mode) { o.__rc0 = k; an && (o.__rcAn = an) } else { o.__rc0 = null; o.__rcAn && o.play(o.__rcAn) } }
  for (const k of T.getTextureKeys()) if (/~(outono|inverno)$/.test(k) && !k.endsWith("~" + mode)) try { T.remove(k) } catch (e) {}
}
function __rcTick(H) {
  const W = H.__weatherManager, ins = H.area !== "out", m = __cbMagic(H); if (!W) return;
  __cbSky(H);
  if (!ins) __rcSeason(H, m);
  if (!ins && !m && !H.__cbK?.f) __rcSave(H, W.weather);
  // luz do dia pelo relógio do mundo (rotina.js); a magia do Sol e a do Outono mantêm o dia
  const h = __REL.h(H), dia = m === "sol" || m === "outono", esc = dia ? 0 : __REL.escuro(h), cor = dia ? 0xffffff : __REL.cor(h), on = cor !== 0xffffff;
  H.__rfSkyA = 0; H.shade?.setFillStyle(0x0c1430, 1).setAlpha(ins ? .08 + .2 * esc : 0).setVisible(ins);
  if (on && !H.__rcN) H.__rcN = { v: __cbVeil(H, cor), l: __cbLamp(H) };
  if (H.__rcN) { H.__rcN.v.setFillStyle(cor, 1).setVisible(on && !ins); H.__rcN.l.setVisible(esc > .2).setAlpha(.3 * esc) }
}
{ const C0 = Fl.prototype.create; Fl.prototype.create = function () {
  const r = C0.apply(this, arguments), H = this;
  try {
    H.__rcSe = null; H.__rcN = null; H.__rcA = null; H.__cbK = null;
    const had = H.levelId; H.levelId = "forest"; window.__initGameWeather(H); had === void 0 ? delete H.levelId : H.levelId = had;
    const W = H.__weatherManager; if (W) {
      W.groundGfx?.setDepth(-10);
      // a câmera do Refúgio é bem mais fechada que a das fases: o clima é desenhado só no pedaço visível, com gotas e flocos do mesmo tamanho das fases
      const c = H.cameras.main, q = 2; W.cam = { get width() { return c.width / c.zoom * q }, get height() { return c.height / c.zoom * q }, get scrollX() { return c.worldView.x * q }, get scrollY() { return c.worldView.y * q }, flash: (...a) => c.flash(...a), shake: (...a) => c.shake(...a) };
      W.place = o => o.setScale(1 / q).setPosition(c.width / 2 * (1 - 1 / c.zoom), c.height / 2 * (1 - 1 / c.zoom));
      for (const o of [W.darkOverlay, W.cloudContainer, W.rainGraphics]) W.place(o); W.groundGfx?.setScale(1 / q);
      { const A0 = W.applyWeatherState; W.applyWeatherState = function () { const z = A0.apply(this, arguments);   // névoa de verdade (véu claro) em vez de brilho somado, que estourava perto da fogueira
          for (const c of this.clouds) { c.spr.setBlendMode(j.BlendModes.NORMAL).setTint(0xc4cede); c.baseAlpha *= 1.7 } return z } }
      const w = H.fromForest && !__cbMagic(H) ? __rcLoad(H) : null; W.applyWeatherState(w || W.weather);
      let a = 0; const up = (t, ms) => { try {
        if (H.area === "out") window.__updateGameWeather(H, Math.min(.05, ms / 1e3));
        const K = H.__cbK; if (K?.em) { const v = H.cameras.main.worldView; K.em.setPosition(v.x - 20, v.y - 90) }
        H.__rcN?.l.setPosition(H.playerX, H.playerY - 6);
        if ((a += ms) > 250) { a = 0; __rcTick(H) } } catch (e) { H.__rcErr || (H.__rcErr = 1, console.warn("[clima refugio]", e)) } };
      __rcTick(H); H.events.on("update", up);
      H.events.once("shutdown", () => { H.events.off("update", up); H.__weatherManager = null; try { for (const k of H.textures.getTextureKeys()) /~(outono|inverno)$/.test(k) && H.textures.remove(k) } catch (e) {} });
    }
  } catch (e) { console.warn("[clima refugio]", e) }
  return r } }
/* nas fases ao ar livre: guarda o tempo que está fazendo e, na Floresta, continua o que estava no Refúgio */
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
  try { if (this.levelId === "forest" && !this.level?.endless) { const S = this, W = S.__weatherManager, w = __rcLoad(S);
      if (W && w && w !== W.weather && !__cbMagic(S)) W.applyWeatherState(w);
      const ev = S.time.addEvent({ delay: 500, loop: !0, callback: () => { const M = S.__weatherManager; M && !__cbIn(S) && !S.__cbK?.f && __rcSave(S, M.weather) } }); S.events.once("shutdown", () => ev.remove()) } } catch (e) { console.warn("[clima]", e) }
  return r } }
