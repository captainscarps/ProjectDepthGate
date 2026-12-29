/* FINAL NARRADO (p216.351): o epílogo agora conta o caminho até ali e o reflexo da escolha, um parágrafo por vez,
   com narração em INGLÊS (voz do narrador) e legenda no idioma do jogo. O vídeo/foto final do herói foi retirado:
   depois do epílogo vem só o "Caminho de Volta" e o jogo termina. Gerado por scripts/build_final_narrado.py. */
{ const __FN = /*DATA*/;
  Object.assign(__TR.en, /*EN*/); Object.assign(__TR.es, /*ES*/);
  for (const k of ["seal", "break", "fight"]) __ENDINGS[k].lines = [...__FN.recap, ...__FN[k]];
  __epilogue = function (ui, S, choice, done) {
    const E = __ENDINGS[choice], cid = S.classDef?.id, H = __HN[cid] ?? "O herói", F = "Georgia, 'Times New Roman', serif";
    const R = ui.add.container(0, 0).setDepth(9900), bg = ui.add.rectangle(_ / 2, st / 2, _ * 1.3, st * 1.3, 0, 1).setInteractive().setAlpha(0);
    R.add(bg); ui.tweens.add({ targets: bg, alpha: 1, duration: 900 });
    try { localStorage.setItem("depthgate:campaignDone", choice); localStorage.setItem(__svK("depthgate:campaignDone"), choice); S.game.registry.set("campaign:ending", choice); S.requestSave?.(10) } catch (e) {}
    const head = ui.add.text(_ / 2, 34, __L3("EPÍLOGO — ", "EPILOGUE — ", "EPÍLOGO — ") + __T(E.title), { fontFamily: F, fontStyle: "bold", fontSize: "16px", color: "#d8b878", stroke: "#000", strokeThickness: 3 }).setOrigin(.5).setAlpha(0);
    const body = ui.add.text(_ / 2, st / 2 - 6, "", { fontFamily: F, fontStyle: "italic", fontSize: "14px", color: "#e8dcc4", align: "center", wordWrap: { width: Math.min(560, _ - 80) }, lineSpacing: 7 }).setOrigin(.5).setAlpha(0);
    const cnt = ui.add.text(_ / 2, st - 20, "", { fontFamily: F, fontSize: "9px", color: "#6f6652" }).setOrigin(.5).setAlpha(0);
    const st_ = S.stats, sum = `${H.toUpperCase()} · ${St(`cls.${cid}`, S.classDef?.name ?? "")} · ${__L3("NÍVEL", "LEVEL", "NIVEL")} ${st_?.level ?? 1}`;
    const s2 = ui.add.text(_ / 2, st / 2 + 16, sum, { fontFamily: F, fontStyle: "bold", fontSize: "11px", color: "#a89878" }).setOrigin(.5).setAlpha(0);
    const fim = ui.add.text(_ / 2, st / 2 - 24, "FIM", { fontFamily: F, fontStyle: "bold", fontSize: "26px", color: "#f2e2c4", stroke: "#000", strokeThickness: 4 }).setOrigin(.5).setAlpha(0);
    const hint = ui.add.text(_ / 2, st - 38, /*__PADAUD__*/"A / ENTER / CLIQUE PARA CONTINUAR"/*§IkVOVEVSIC8gQ0xJUVVFIFBBUkEgQ09OVElOVUFSIg==*//*__PADAUD__*/, { fontFamily: F, fontSize: "8px", color: "#7a7060" }).setOrigin(.5).setAlpha(0);
    R.add([head, body, cnt, s2, fim, hint]);
    ui.tweens.add({ targets: head, alpha: 1, duration: 900, delay: 700 });
    const lines = E.lines; let i = -1, tok = 0, fin = false, gone = false, timer = null;
    const next = () => {
      if (gone) return; clearTimeout(timer); const my = ++tok; try { window.__dubStop?.() } catch (e) {}
      i++;
      if (i >= lines.length) { finish(my); return }
      const pt = lines[i], first = i === 0;
      ui.tweens.add({ targets: body, alpha: 0, duration: first ? 1 : 380, onComplete: () => {
        if (my !== tok || gone) return;
        body.setText(__T(pt).replace("{H}", H)); cnt.setText(`${i + 1} / ${lines.length}`);
        ui.tweens.add({ targets: body, alpha: 1, duration: 800 }); ui.tweens.add({ targets: cnt, alpha: 1, duration: 800 });
        let armed = false; const wait = ms => { if (armed) return; armed = true; timer = setTimeout(() => { if (my === tok) next() }, ms) };
        const read = 4200 + 60 * pt.length;
        try { window.__dub ? __dub(pt, ok => { if (my === tok) wait(ok ? 1200 : read) }) : wait(read) } catch (e) { window.__epiErr = String(e); wait(read) }
      } });
    };
    const finish = my => {
      ui.tweens.add({ targets: [body, cnt], alpha: 0, duration: 500 });
      ui.tweens.add({ targets: fim, alpha: 1, duration: 900, delay: 600 });
      ui.tweens.add({ targets: s2, alpha: 1, duration: 900, delay: 1300 });
      ui.tweens.add({ targets: hint, alpha: 1, duration: 700, delay: 1900, onComplete: () => { fin = true } });
      timer = setTimeout(() => { fin = true }, 2200);
    };
    const close = () => {
      if (gone) return; gone = true; clearTimeout(timer); try { window.__dubStop?.() } catch (e) {}
      /*__PADAUD__*/window.removeEventListener("keydown", key), window.__padUI = Math.max(0, (window.__padUI || 0) - 1);/*__PADAUD__*/
      bg.off("pointerdown");
      ui.tweens.add({ targets: R, alpha: 0, duration: 700, onComplete: () => { R.destroy(); __retJourney(S, choice, () => { done && done() }) } });
    };
    const adv = () => { if (gone) return; if (i >= lines.length) { if (fin) close() } else next() };
    const key = e => { (e.key === "Enter" || e.key === " " || e.key === "Escape") && adv() };
    /*__PADAUD__*/window.addEventListener("keydown", key); window.__padUI = (window.__padUI || 0) + 1;/*__PADAUD__*/
    bg.on("pointerdown", adv);
    ui.time.delayedCall(1700, next);
  };
  window.__epilogueNow = (choice = "seal") => { const g = window.__DED_GAME; return __epilogue(g.scene.getScene("UI"), g.scene.getScene("Game"), choice, () => { window.__epiDone = 1 }) };
}
