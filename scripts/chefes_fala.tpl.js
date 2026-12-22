/* p216.355 — Fala do chefe antes da batalha.
   Quando o chefe aparece, o jogo pausa (como numa conversa), a barra de cinema desce, o chefe fala uma vez num balão com a voz
   monstruosa dele (saindo da posição dele — dialogo-espacial.js) e a luta começa. Toque/Espaço/Enter/botão pula.
   Uma vez por chefe e por save (nas mortes seguintes ele não repete). A Elyndra mantém as falas dela (ajustes.js).
   Dados e vozes: scripts/build_chefes_fala.py + scripts/chefes_falas.json. window.__noBossSpeech=1 desliga. */
{
  const DATA = /*__DATA__*/null;
  if (DATA && !window.__bsOn) {
    window.__bsOn = 1;
    const seen = (window.__bsSeen = window.__bsSeen || {});
    const SLOW = { DRAGON_ANCIENT: 1, PALE_DRAGON: 1, FROST_WARDEN: 1 };     // têm cena de chegada: esperam o aviso "boss:spawned"
    const L3 = (d) => { try { return __L3(d.pt, d.en, d.es) } catch (e) { return d.pt } };
    const idOf = (S, b) => String(S.slot ?? S.game?.registry?.get?.("slot") ?? "") + "|" + String(S.game?.registry?.get?.("mode") || "") + "|" + b.typeKey;
    const live = (S) => !!(S?.sys?.isActive?.() && S.state === "playing" && S.player && !S.player.dead && !S.game?.registry?.get?.("cutscene"));

    function speakOne(S, b, done) {
      const d = DATA[b.typeKey], text = L3(d), col = d.col || "#ffd2a8";
      let fin = false, bub = null, upd = null, tmr = null, keyH = null, ptrH = null, padPrev = false;
      const name = String(b.data_?.name || "");
      const cleanup = () => {
        try { S.events.off("update", upd) } catch (e) {}
        try { S.input.keyboard.off("keydown", keyH) } catch (e) {}
        try { S.input.off("pointerdown", ptrH) } catch (e) {}
        clearTimeout(tmr);
        try { const t = bub; bub = null; t && S.tweens.add({ targets: t, alpha: 0, duration: 260, onComplete: () => t.destroy() }) } catch (e) {}
      };
      const finish = (skip) => {
        if (fin) return; fin = true;
        if (skip) { try { window.__dubStop?.() } catch (e) {} }
        try { window.__spk?.end?.(skip ? "pular" : "fim") } catch (e) {}
        cleanup(); setTimeout(() => done(), skip ? 80 : 420);
      };
      /* balão: nome + texto que aparece junto com a voz */
      try {
        const bg = S.add.graphics(), nm = S.add.text(0, 0, name.toUpperCase(), { fontFamily: "Georgia, serif", fontStyle: "bold", fontSize: "8px", color: col, stroke: "#0a0608", strokeThickness: 3 }).setResolution(2);
        const tx = S.add.text(0, 0, text, { fontFamily: "Georgia, 'Times New Roman', serif", fontStyle: "italic", fontSize: "9px", color: "#f6ecd8", stroke: "#0a0608", strokeThickness: 3, wordWrap: { width: 196 }, lineSpacing: 2 }).setResolution(2);
        const w = Math.max(tx.width, nm.width) + 16, h = tx.height + nm.height + 16;
        bg.fillStyle(0x0a0608, .82).fillRoundedRect(0, 0, w, h, 6).lineStyle(1.5, Phaser.Display.Color.HexStringToColor(col).color, .9).strokeRoundedRect(0, 0, w, h, 6);
        nm.setPosition(8, 6); tx.setPosition(8, 8 + nm.height); tx.setText("");
        bub = S.add.container(0, 0, [bg, nm, tx]).setDepth(9600).setAlpha(0); bub.__w = w; bub.__h = h;
        S.tweens.add({ targets: bub, alpha: 1, duration: 260 });
        let cur = 0, t0 = performance.now();
        upd = () => {
          if (fin || !bub) return;
          const cam = S.cameras.main, v = cam.worldView, hh = b.displayHeight ?? 60;
          let x = v.x + (v.width - w) / 2, y = v.bottom - h - v.height * .26;   // faixa de legenda embaixo: nunca cobre o HUD de cima nem a cabeça de chefes enormes
          x = Math.max(v.x + 6, Math.min(v.right - w - 6, x)); y = Math.max(v.y + v.height * .3, Math.min(v.bottom - h - v.height * .2, y));
          bub.setPosition(x, y);
          const step = Math.max(1, Math.round((performance.now() - t0) / 1000 * 22) - cur);
          cur = window.__dubType ? window.__dubType(text, cur, 1 + Math.floor(step / 3)) : Math.min(text.length, cur + 1);
          tx.setText(text.slice(0, cur));
          try { const gp = (navigator.getGamepads?.() || [])[0], pr = !!gp?.buttons?.some(q => q.pressed); if (pr && !padPrev && performance.now() - t0 > 700) finish(true); padPrev = pr } catch (e) {}
        };
        S.events.on("update", upd);
      } catch (e) { console.warn("[chefe-fala] balão", e) }
      /* pular */
      const t0 = performance.now();
      keyH = (ev) => { if (performance.now() - t0 > 500 && /^(Space|Enter|Escape|KeyE)$/.test(ev?.code || "")) finish(true) };
      ptrH = () => { if (performance.now() - t0 > 700) finish(true) };
      try { S.input.keyboard.on("keydown", keyH); S.input.on("pointerdown", ptrH) } catch (e) {}
      /* voz: sai da posição do chefe (cine = a distância não corta, só o pan) */
      let voiced = false;
      try {
        if (window.__dubHas?.(text)) {
          voiced = true; window.__spk?.begin({ scene: S, id: "boss:" + b.typeKey, get: () => b, cine: true });
          __dub(text, (ok) => { if (!ok) { voiced = false; tmr = setTimeout(() => finish(false), Math.min(9000, 1800 + text.length * 55)) } else finish(false) });
        }
      } catch (e) { voiced = false }
      const dur = (window.__dubDur?.(text) || 0) * 1000;
      tmr = setTimeout(() => finish(false), voiced ? Math.max(4000, dur + 3500) : Math.min(9000, 1800 + text.length * 55));
      S.events.once("shutdown", () => { if (!fin) { fin = true; try { window.__dubStop?.() } catch (e) {} cleanup(); done(true) } });
    }

    /* o chefe precisa aparecer ANTES de falar: espera ele ficar visível e leva a câmera até ele; depois devolve ao herói */
    function focus(S, b, cb) {
      try {
        const cam = S.cameras.main; let tries = 0;
        if (!S.__bsCam) S.__bsCam = { f: cam._follow, lx: cam.lerp.x, ly: cam.lerp.y, ox: cam.followOffset.x, oy: cam.followOffset.y };
        const go = () => {
          if (!S.sys?.isActive?.() || !b.active || b.dead) return cb();
          if ((b.visible === false || b.alpha < .5) && tries++ < 24) return setTimeout(go, 150);
          const v = cam.worldView, mx = v.width * .2, my = v.height * .2;
          if (b.x > v.x + mx && b.x < v.right - mx && b.y > v.y + my && b.y < v.bottom - my) return intro(S, b, cb);
          cam.stopFollow(); cam.pan(b.x, b.y, 700, "Sine.easeInOut", true);
          setTimeout(() => intro(S, b, cb), 800);
        };
        go();
      } catch (e) { cb() }
    }
    /* rugido de entrada (chefes HD): toca a animação "intro" e só então começa a fala */
    function intro(S, b, cb) {
      try {
        const a = S.anims.get(`${b.data_?.texture}-intro`);
        if (!a || !a.frames.length || b.dead) return setTimeout(cb, 250);
        const ms = a.frames.length / a.frameRate * 1e3;
        b.play(a.key, true); b.__bgUntil = S.time.now + ms + 150;
        setTimeout(cb, ms + 200);
      } catch (e) { cb() }
    }
    function unfocus(S) {
      try {
        const c = S.__bsCam; if (!c) return; S.__bsCam = null;
        const cam = S.cameras.main; cam.stopFollow(); cam.pan(S.player.x, S.player.y, 450, "Sine.easeInOut", true);
        setTimeout(() => { try { cam.startFollow(c.f || S.player, cam.roundPixels, c.lx, c.ly, c.ox, c.oy) } catch (e) {} }, 480);
      } catch (e) {}
    }

    function run(S, list) {
      S.__bsBusy = true;
      const was = { ui: !!S.uiOpen, ph: !!S.physics?.world?.isPaused };
      const ui = S.scene.get?.("UI"); let bars = [];
      try {
        const w = _, h = st, bh = Math.round(h * .085);
        for (const top of [true, false]) { const r = ui.add.rectangle(w / 2, top ? -bh / 2 : h + bh / 2, w * 1.1, bh, 0, 1).setDepth(9650); bars.push(r); ui.tweens.add({ targets: r, y: top ? bh / 2 : h - bh / 2, duration: 380, ease: "Sine.easeOut" }) }
      } catch (e) { bars = [] }
      S.uiOpen = true; try { S.physics.pause(); S.player.setVelocity(0, 0); list.forEach(b => b.setVelocity?.(0, 0)) } catch (e) {}
      try { S.game.events.emit("boss:speech", true) } catch (e) {}
      const end = (gone) => {
        S.__bsBusy = false; unfocus(S);
        try { bars.forEach(r => { const up = r.y < 100; ui.tweens.add({ targets: r, y: up ? -r.height : r.y + r.height, duration: 300, onComplete: () => r.destroy() }) }) } catch (e) {}
        if (gone) return;
        S.uiOpen = was.ui; try { was.ph || S.physics.resume() } catch (e) {}
        try { S.game.events.emit("boss:speech", false) } catch (e) {}
      };
      const next = (i) => {
        if (i >= list.length) return end(false);
        const b = list[i]; if (!b || b.dead || !S.sys?.isActive?.()) return next(i + 1);
        focus(S, b, () => speakOne(S, b, (gone) => gone ? end(true) : next(i + 1)));
      };
      next(0);
    }

    function trigger(S, tries) {
      try {
        if (window.__noBossSpeech || !S?.sys?.isActive?.() || S.__bsBusy) return;
        const L = (S.__bsL || []).filter(b => b && b.active !== false && !b.dead && DATA[b.typeKey] && !seen[idOf(S, b)]);
        if (!L.length) return;
        if (!live(S) || S.uiOpen) { if ((tries | 0) < 8) S.time.delayedCall(600, () => trigger(S, (tries | 0) + 1)); return }
        S.__bsL = []; L.forEach(b => seen[idOf(S, b)] = 1);
        run(S, L);
      } catch (e) { console.warn("[chefe-fala]", e) }
    }

    /* registra os chefes que nascem e espera o aviso de início da luta */
    { const SB = Sd.prototype.spawnBoss; Sd.prototype.spawnBoss = function (key) {
        const r = SB.apply(this, arguments);
        try { const S = this; (S.__bsL ||= []);
          for (const b of [S.boss, S.boss2]) if (b && DATA[b.typeKey] && !S.__bsL.includes(b)) S.__bsL.push(b);
          if (!S.__bsHook) { S.__bsHook = 1;
            const on = () => S.time.delayedCall(450, () => trigger(S)); S.game.events.on("boss:spawned", on);
            S.events.once("shutdown", () => { S.game.events.off("boss:spawned", on); S.__bsHook = 0; S.__bsBusy = false; S.__bsL = [] }) }
          S.time.delayedCall(SLOW[key] ? 11000 : 1800, () => trigger(S));
        } catch (e) { console.warn("[chefe-fala] spawn", e) }
        return r } }

    /* as falas curtas antigas (só texto) dos chefes que ganharam fala completa saem; as últimas palavras ficam */
    try { if (typeof __bossLine === "function" && !__bossLine.__bs) { const BL0 = __bossLine;
        __bossLine = function (S, key, k) { if (k === 0 && DATA[key] && !window.__noBossSpeech && typeof __BLINES === "object" && __BLINES[key]) { const L = __BLINES[key], sv = L[0]; L[0] = null; try { return BL0.apply(this, arguments) } finally { L[0] = sv } } return BL0.apply(this, arguments) };
        __bossLine.__bs = 1 } } catch (e) {}
  }
}
