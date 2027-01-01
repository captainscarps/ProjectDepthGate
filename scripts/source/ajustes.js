/* ══ p216.168: Fenda Desafio ════════════════════════════════════════════════════════════════════════════════════
   - Sem portais no meio: o gerador (o mesmo do Abismo) abria o portal de "descer mais fundo" ao limpar a sala de
     saída. Na Fenda só existe o portal de volta ao Refúgio, e só depois dos 3 chefes (sem teleporte automático:
     dá tempo de pegar o saque).
   - Dificuldade pelo herói: além do nível (que o jogo já usava), o equipamento conta — média da raridade das peças
     equipadas (comum 1 … lendário/relíquia 4). Cada ponto acima de comum soma +22% de vida e +15% de dano nos
     inimigos e chefes da Fenda. */
function __riftGear(S) { try { const eq = S.inventory?.equipment || {}, L = Object.values(eq).filter(Boolean); if (!L.length) return 1;
  return L.reduce((a, it) => a + ({ COMMON: 1, UNCOMMON: 1.5, RARE: 2, EPIC: 3, LEGENDARY: 4, RELIC: 4.5, UNIQUE: 4 }[it.rarity] ?? 1), 0) / L.length } catch (e) { return 1 } }
function __riftScale(S, n) { if (!S?.isRift || !n || n.__rfS) return; n.__rfS = 1; const g = Math.max(0, __riftGear(S) - 1);
  n.maxHp = Math.round(n.maxHp * (1 + g * .22)); n.hp = n.maxHp; if (n.damage != null) n.damage = +(n.damage * (1 + g * .15)).toFixed(2); n.bossDamageMult = (n.bossDamageMult ?? 1) * (1 + g * .15) }
{ const SE = Sd.prototype.spawnEnemy; Sd.prototype.spawnEnemy = function () { const n = SE.apply(this, arguments); try { __riftScale(this, n) } catch (e) {} return n } }
{ const SB = Sd.prototype.spawnBoss; Sd.prototype.spawnBoss = function () { const n = SB.apply(this, arguments); try { __riftScale(this, n); __riftScale(this, this.boss2) } catch (e) {} return n } }
{ const P0 = rh.prototype.spawnEndlessPortal; rh.prototype.spawnEndlessPortal = function (i) { if (this.scene?.isRift) return; return P0.apply(this, arguments) } }
{ const K0 = __onRiftBossKilled; __onRiftBossKilled = function (S, boss) {
    // a versão original termina com teleporte automático em 4,5 s: o relógio é interceptado só nessa chamada
    const tm = S.time, d0 = tm.delayedCall; tm.delayedCall = function (ms, fn, ...a) { if (ms === 4500) return null; return d0.call(this, ms, fn, ...a) };
    try { K0.apply(this, arguments) } finally { tm.delayedCall = d0 }
    if ((S.__riftBossesDefeated || 0) >= 3 && !S.__riftExit) { S.__riftExit = 1;
      const z = S.add.zone(boss.x, boss.y + 12, 4, 4); z.interactLabel = __L3("Retornar ao Refúgio", "Return to the Refuge", "Volver al Refugio");
      z.interact = () => { if (S.transitioning) return; __goLevel(S, "forest", { hubReturn: !0 }) }; S.dungeon.objects.push(z) } } }
window.__dbgRift = (S, b) => __onRiftBossKilled(S, b);   // testes (scripts/qa)

/* ══ p216.168: o Curtidor sai do Refúgio (pacote de arte diferente dos outros moradores) ═════════════════════════ */
try { Fl.prototype.__hunter = function () { this.hunter = null } } catch (e) {}
/* p216.173: a cena do Refúgio é reaproveitada — marcas de "já montado" precisam zerar a cada entrada (sem isto o
   Scarps sumia da Doca na segunda visita ao Refúgio na mesma sessão, ex.: voltar do navio pelo menu) */
{ const C0 = Fl.prototype.create; Fl.prototype.create = function () { this.__tb = 0; this.__tbSpr = null; const r = C0.apply(this, arguments); try {
    this.inters = (this.inters || []).filter(o => o.id !== "hunter");
    const tx = __L3("CURTIDOR", "TANNER", "CURTIDOR"); for (const o of this.children.list) if (o.type === "Text" && o.text === tx) o.destroy();
    for (const o of [...(this.labels || [])]) if (o?.text === tx) { o.destroy?.(); this.labels.splice(this.labels.indexOf(o), 1) }
  } catch (e) {} return r } }

/* ══ p216.168: missão do lenço/fita só pelo Farias — história de um herói apagado não passa para o próximo ═══
   O estado das missões fica em depthgate:story:<slot> (Infinito: depthgate:story:e<slot>). O jogo só limpava a chave
   da campanha ao começar um jogo novo; no Infinito, um herói novo no mesmo espaço herdava as missões do anterior
   (a "A Primeira Espada" aparecia ativa sem conversar com o Farias). Agora apagar o herói ou criar um novo limpa. */
function __stWipe(mode, sl) { try { localStorage.removeItem("depthgate:story:" + (mode === "endless" ? "e" : "") + sl) } catch (e) {} }
{ const K0 = Kr; Kr = function (c = 1, i = "campaign") { __stWipe(i, c); return K0.apply(this, arguments) } }
{ const E0 = $o.prototype.startEndlessRun; $o.prototype.startEndlessRun = function () { try { __stWipe("endless", this.game.registry.get("save:slot") ?? 1) } catch (e) {} return E0.apply(this, arguments) } }

/* ══ p216.169: o Capitão Scarps na Doca — escapou do navio, que ficou só com as criaturas da fenda ══════════════
   Ele pede ajuda para retomar o Corvo do Mar (n1_doca + n2_portal, dublados) e vai junto na missão, lutando ao lado do
   herói (__nvMate em navio.js). Ao fechar a fenda o herói volta ao Refúgio e o Scarps fecha a história na Doca
   (n8_volta, +500 de ouro). Arte provisória até o PixelLab. Só na campanha: o navio usa o herói e o espaço da
   campanha. Estado: q_navio (1 = a caminho, 2 = navio salvo, 3 = conversa final feita). */
function __tbRows(H, scene, skip) {
  const L = (typeof NV_L !== "undefined" && NV_L?.scenes?.[scene]) || [], cls = String(H.game.registry.get("hub:classId") || H.classDef?.id || "WARRIOR");
  const nm = (w) => { try { return __L3(...(NV_L.speakers[w]?.name || [w.toUpperCase(), w.toUpperCase(), w.toUpperCase()])) } catch (e) { return w.toUpperCase() } };
  return L.filter((r, i) => !(skip || []).includes(i)).map(([w, pt, en, es]) => {
    const t = __L3(pt, en, es);
    if (w === "hero") return { name: String((typeof __HN !== "undefined" && __HN[cls]) || cls).toUpperCase(), por: "hero-" + cls.toLowerCase(), t };
    if (w === "guardia") return { name: typeof __GN !== "undefined" ? __GN : "GUARDIÃ", por: "guardia", t };
    return { name: nm(w), por: w === "scarps" ? "scarps" : "__none", t };
  });
}
function __tbKey(H) { try { return __stKey(H) } catch (e) { return null } }
function __tbSt(H) { try { const o = JSON.parse(localStorage.getItem(__tbKey(H)) || "{}"); return o.q_navio || 0 } catch (e) { return 0 } }
function __tbSet(key, v) { try { const o = JSON.parse(localStorage.getItem(key) || "{}"); o.q_navio = v; localStorage.setItem(key, JSON.stringify(o)) } catch (e) {} }
function __scarpsDock(H) {
  const M = H.M, R = M?.dockRect; if (!R || H.__tb || !H.fromForest) return; H.__tb = 1;
  const FO = M.feetOff || 0, X = R[0] + 215, Y = R[1] + 128 - FO - 10;
  const SC = (t, e = "talk") => ({ name: __L3("CAPITÃO SCARPS", "CAPTAIN SCARPS", "CAPITÁN SCARPS"), por: "scarps", e, t });
  const put = () => {
    if (!H.sys.displayList || !H.textures.exists("nv-scarps")) return;
    const s = H.add.image(X, Y, "nv-scarps").setOrigin(.5, .95).setScale(.35).setDepth(Y - FO);
    H.tweens.add({ targets: s, scaleY: s.scaleY * 1.015, duration: 900, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" });
    const som = H.add.ellipse(X, Y - 2, 20, 5, 0, .3).setDepth(Y - FO - 1); H.__tbTudo = [s, som];
    const mk = H.add.text(X, Y - 46, "!", { fontFamily: "Georgia, serif", fontStyle: "bold", fontSize: "16px", color: "#ffd24a", stroke: "#1a120c", strokeThickness: 4 }).setOrigin(.5).setDepth(9101);
    H.tweens.add({ targets: mk, y: mk.y - 4, duration: 500, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" });
    const upd = () => { const st = __tbSt(H); mk.setVisible(H.area === "out" && st <= 2 && s.visible); s.setFlipX(H.playerX < s.x) };
    H.events.on("update", upd); H.events.once("shutdown", () => H.events.off("update", upd));
    H.__tbSpr = s;
    H.inters.push({ area: "out", id: "scarps", x: X, y: Y - 4, r: 28, label: __L3("CAPITÃO SCARPS", "CAPTAIN SCARPS", "CAPITÁN SCARPS"), desc: __L3("Conversar", "Talk", "Hablar"), act: () => {
      if (H.__hubDlgO) return; const st = __tbSt(H), key = __tbKey(H), cls = String(H.game.registry.get("hub:classId") || "WARRIOR");
      if (st === 2) { H.__hubDlg(__tbRows(H, "n8_volta"), () => { __tbSet(key, 3); let n = 500; try { n = __pqReward(H, 500) } catch (e) {} H.__say?.(X, Y - 60, __L3(`O CAPITÃO SCARPS TE DEU +${n} DE OURO`, `CAPTAIN SCARPS GAVE YOU +${n} GOLD`, `EL CAPITÁN SCARPS TE DIO +${n} DE ORO`), 3200, "#ffd27a") }); return }
      if (st >= 3) { H.__hubDlg([SC(__L3("O Corvo está inteiro e a tripulação de volta a bordo. Se o mar te chamar, é só dizer.", "The Raven is whole and the crew is back aboard. If the sea ever calls you, just say the word.", "El Cuervo está entero y la tripulación de vuelta a bordo. Si el mar te llama, solo dilo."), "smile")]); return }
      const go = () => { __tbSet(key, 1); H.game.registry.set("nv:key", key);
        const cam = H.cameras.main; cam.fadeOut(500, 0, 0, 0); cam.once("camerafadeoutcomplete", () => { const sl = H.retSlot || H.game.registry.get("save:slot") || 1; H.game.registry.set("save:slot", sl); H.scene.stop("HubUI"); window.__navioNow?.(cls) }) };
      if (st === 1) { H.__hubDlg([SC(__L3("O Corvo ainda está lá fora, cheio daquelas coisas. Quando estiver pronto, a Guardiã abre a passagem.", "The Raven is still out there, full of those things. When you're ready, the Guardian opens the way.", "El Cuervo sigue allá afuera, lleno de esas cosas. Cuando estés listo, la Guardiana abre el paso."))], go); return }
      H.__hubDlg([...__tbRows(H, "n1_doca"), ...__tbRows(H, "n2_portal")], go);
    } });
  };
  if (H.textures.exists("nv-scarps") && H.textures.exists("scarps-p-talk")) put();
  else { H.textures.exists("nv-scarps") || H.load.image("nv-scarps", "assets/pixel-art/navio/scarps-prov.png"); H.textures.exists("scarps-p-talk") || H.load.image("scarps-p-talk", "assets/pixel-art/navio/scarps-p-talk.png"); H.load.once("complete", put); H.load.start() }
}
{ const I0 = Fl.prototype.__inters; Fl.prototype.__inters = function () { const r = I0.apply(this, arguments); try { __scarpsDock(this) } catch (e) { console.warn("[scarps-doca]", e) } return r } }
/* fim do navio: a fenda fechada, o herói volta ao Refúgio e o Scarps fecha a história na Doca */
{ const G0 = __nvGorgonEnd; __nvGorgonEnd = function (S) { const done = S.__nvSt?.go?.done; const r = G0.apply(this, arguments);
    if (!done) { const t0 = { v: 0 }; const u = (tm, dms) => { if (S.__nvSt?.p !== 9 || S.__nvBack) return; t0.v += dms; if (t0.v < 6500) return;
        S.events.off("update", u); const key = S.game.registry.get("nv:key"); key && __tbSet(key, 2); __nvSave(S); __nvToDock(S, 0) };
      S.events.on("update", u); S.events.once("shutdown", () => S.events.off("update", u)) }
    return r } }
window.__dbgNvEnd = (S) => __nvGorgonEnd(S);   // testes (scripts/qa)
/* a cena Game é reaproveitada: sem isto, depois do navio qualquer fase seguinte ainda se achava "navio" */
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { this.isNavio = !1; this.__nvBack = 0; this.__riftExit = 0;
    /* p216.174: "Continuar" com o herói no meio do navio volta para o navio, no último ponto de controle */
    try { const d = this.scene.settings.data; if (d && !d.isNavio && !d.isDorfCave && !d.isRift && !d.endless && d.restore?.navioCp?.on && d.restore.navioCp.p < 9) {
      Object.assign(d, { isNavio: !0, originMode: "campaign", endless: !1, depth: 1, slot: d.slot || this.game.registry.get("save:slot") || 1 }); this.game.registry.set("mode", "campaign") } } catch (e) {}
    const r = C0.apply(this, arguments);
    /* sai do Refúgio descansado: o navio começa com a vida cheia */
    if (this.isNavio) { const full = () => { try { const P = this.player; if (P?.maxHp && !P.dead) { P.hp = P.maxHp; this.game.events.emit("hud:hp", P.hp, P.maxHp) } } catch (e) {} };
      full(); this.time.delayedCall(60, full); this.time.delayedCall(600, full) }
    return r } }

/* ══ p216.170: navio — o herói entra com o nível e o equipamento da campanha (__navioNow passa o save); o salvamento
   automático dentro do navio só atualiza ouro, inventário e experiência no save da campanha (como nas Cavernas Dorf),
   sem gravar a fase "navio" como lugar de volta; morrer no navio leva de volta à Doca (o Scarps oferece de novo).
   Saves já gravados com a fase "navio" voltam para o Coração da Floresta. */
function __nvSave(S) {
  try { const sl = S.game.registry.get("save:slot") || 1, r = Dn(sl); if (!r.ok || !r.data) return !1;
    let pl = null; try { pl = Wr(S).player } catch (e) {}
    if (pl) r.data.player = { ...r.data.player, ...pl };
    /* p216.174: ponto de controle do navio (some quando a missão termina) */
    const nst = S.__nvSt; if (nst) { if (nst.p >= 9) delete r.data.navioCp; else if (nst.cp) r.data.navioCp = { p: nst.cp, on: !S.__nvBack, t: Date.now() } }
    else { const st = S.stats || {}; for (const k of ["level", "xp", "gold"]) if (st[k] != null) r.data.player[k] = st[k]; if (S.inventory?.serialize) r.data.player.inventory = S.inventory.serialize() }
    localStorage.setItem(Wt("campaign", sl), JSON.stringify(r.data)); return !0 } catch (e) { return !1 }
}
{ const D0 = di; di = function (c) { if (c?.isNavio) return __nvSave(c); return D0.apply(this, arguments) } }
{ const N0 = Dn; Dn = function () { const r = N0.apply(this, arguments); try { const c = r?.data?.campaign; if (c && (c.levelId === "navio" || c.levelId === "rift")) { c.levelId = "forest"; c.rooms = {}; c.roomId = null } } catch (e) {} return r } }
function __nvToDock(S, ms) {
  if (S.__nvBack) return; S.__nvBack = 1;
  /* caiu no navio: o ponto de controle fica, mas "Continuar" volta para a Doca (o Scarps leva de volta ao ponto) */
  try { if ((S.__nvSt?.p ?? 9) < 9) { const sl = S.game.registry.get("save:slot") || 1, r = Dn(sl); if (r?.ok && r.data?.navioCp) { r.data.navioCp.on = !1; localStorage.setItem(Wt("campaign", sl), JSON.stringify(r.data)) } } } catch (e) {}
  S.time.delayedCall(ms, () => { try { S.transitioning = !0; const sl = S.game.registry.get("save:slot") || 1; S.game.registry.set("hub:classId", S.classDef?.id || "WARRIOR"); S.game.registry.set("hub:fromForest", { slot: sl });
    S.cameras.main.fadeOut(650, 0, 0, 0); S.cameras.main.once("camerafadeoutcomplete", () => { S.scene.stop("UI"); S.scene.start("Hub", { fromForest: !0, slot: sl }) }) } catch (e) { console.warn("[navio] doca", e) } });
}
{ const G0 = Sd.prototype.onGameOver; Sd.prototype.onGameOver = function () {
    if (!this.isNavio) return G0.apply(this, arguments);
    this.state = "navio_defeat";
    this.game.events.emit("ui:banner", __L3("VOCÊ CAIU! O SCARPS TE ARRASTA DE VOLTA AO BOTE...", "YOU FELL! SCARPS DRAGS YOU BACK TO THE BOAT...", "¡CAÍSTE! SCARPS TE ARRASTRA DE VUELTA AL BOTE..."), "#e05a4a");
    __nvToDock(this, 1800) } }
window.__dbgNvSave = (S) => __nvSave(S);   // testes (scripts/qa)

/* ══ p216.173: cópia de segurança dos heróis da campanha (só neste aparelho, chave "dg-bak:camp", fora da nuvem) ══
   Cada save "dungeon-crawler:save:cN" atualiza a cópia do herói daquela classe (a de maior nível). Se um herói some
   dos espaços sem ter sido apagado pela lixeira nem trocado por "Novo jogo" — como aconteceu quando o navio antigo
   gravou um herói de nível 1 por cima do save —, ao abrir o menu principal ele volta para um espaço vazio. */
{
  const SP = Storage.prototype, S0 = SP.setItem, RX = /^dungeon-crawler:save:c(\d)$/, BK = "dg-bak:camp";
  const getB = () => { try { return JSON.parse(localStorage.getItem(BK) || "{}") || {} } catch (e) { return {} } };
  const putB = b => { try { S0.call(localStorage, BK, JSON.stringify(b)) } catch (e) {} };
  SP.setItem = function (k, v) {
    const r = S0.apply(this, arguments);
    try { const m = this === window.localStorage && typeof k === "string" && k.match(RX); if (m) { const d = JSON.parse(v), c = d?.player?.classId, lv = +d?.player?.level || 1;
      if (c) { const b = getB(), e = b[c]; if (!e || lv >= e.lvl) { b[c] = { slot: +m[1], lvl: lv, t: Date.now(), v }; putB(b) } } } } catch (e) {}
    return r;
  };
  const forget = sl => { try { const d = JSON.parse(localStorage.getItem(Wt("campaign", sl)) || "null"), c = d?.player?.classId; if (c) { const b = getB(); delete b[c]; putB(b) } } catch (e) {} };
  { const K0 = Kr; Kr = function (c = 1, i = "campaign") { i === "campaign" && forget(c); return K0.apply(this, arguments) } }
  { const N0 = $o.prototype.__startNewGame; if (N0) $o.prototype.__startNewGame = function () { try { forget(this.game.registry.get("save:slot") ?? 1) } catch (e) {} return N0.apply(this, arguments) } }
  window.__campBakRestore = function () {
    const out = []; try { const b = getB(), have = new Set(), empty = [];
      for (const n of __kC) { const raw = localStorage.getItem(Wt("campaign", n)); if (!raw) { empty.push(n); continue }
        try { const d = JSON.parse(raw), c = d?.player?.classId, e = c && b[c];
          /* mesmo herói, mas com 2+ níveis a menos sem "Novo jogo": foi gravado por cima — volta a cópia */
          if (e?.v && e.slot === n && (+d.player.level || 1) + 2 <= e.lvl) { S0.call(localStorage, Wt("campaign", n), e.v); out.push([c, n, e.lvl]) }
          c && have.add(c) } catch (e) {} }
      for (const [c, e] of Object.entries(b)) { if (have.has(c) || !e?.v) continue; const n = empty.shift(); if (!n) break;
        S0.call(localStorage, Wt("campaign", n), e.v); out.push([c, n, e.lvl]); console.warn(`[DEPTHGATE] herói ${c} (nível ${e.lvl}) tinha sumido dos saves da campanha — recuperado no espaço ${n}`) }
    } catch (e) {} return out };
  const C0 = $o.prototype.create;
  $o.prototype.create = function () { let r0 = []; try { r0 = window.__campBakRestore() } catch (e) {} const r = C0.apply(this, arguments);
    try { if (r0.length) this.time.delayedCall(600, () => { try { this.showModal?.(__L3("HERÓI RECUPERADO", "HERO RECOVERED", "HÉROE RECUPERADO"), r0.map(([c, n, l]) => __L3(`${__HN?.[c] || c} (nível ${l}) voltou para o espaço ${n} da campanha.`, `${__HN?.[c] || c} (level ${l}) is back in campaign slot ${n}.`, `${__HN?.[c] || c} (nivel ${l}) volvió al espacio ${n} de la campaña.`)).join("\n"), [{ label: "OK", action: () => {} }]) } catch (e) {} }) } catch (e) {}
    return r }
}
/* ══ p216.175: a missão do navio no diário e no painel do canto ═════════════════════════════════════════════════════
   Dentro do navio ela é a missão "do lugar" (here): o painel mostra o objetivo da etapa, e não outra missão qualquer. */
try { typeof __QLIST !== "undefined" && !__QLIST.some(q => q.id === "navio") && __QLIST.push({ id: "navio",
  get title() { return __L3("O Corvo do Mar", "The Sea Raven", "El Cuervo del Mar") },
  here: (S) => !!(S?.isNavio && S.__nvSt && (S.__nvSt.p | 0) < 9),
  st: (S) => {
    if (S?.isNavio && S.__nvSt && (S.__nvSt.p | 0) < 9) return ["on", S.__nvArea || __L3("Retome o Corvo do Mar das criaturas da fenda.", "Take the Sea Raven back from the rift creatures.", "Recupera el Cuervo del Mar de las criaturas de la grieta.")];
    let v = 0; try { const k = S?.game?.registry?.get?.("nv:key"); v = k ? (JSON.parse(localStorage.getItem(k) || "{}").q_navio || 0) : __tbSt(S) } catch (e) {}
    return !v ? null : v >= 3 ? ["done", __L3("O Corvo do Mar está livre e o Capitão Scarps voltou ao leme.", "The Sea Raven is free and Captain Scarps is back at the helm.", "El Cuervo del Mar está libre y el Capitán Scarps volvió al timón.")]
      : v === 2 ? ["on", __L3("Volte à Doca do Refúgio e fale com o Capitão Scarps.", "Go back to the Refuge Dock and talk to Captain Scarps.", "Vuelve al Muelle del Refugio y habla con el Capitán Scarps.")]
      : ["on", __L3("Fale com o Capitão Scarps na Doca do Refúgio para voltar ao Corvo do Mar.", "Talk to Captain Scarps at the Refuge Dock to return to the Sea Raven.", "Habla con el Capitán Scarps en el Muelle del Refugio para volver al Cuervo del Mar.")];
  } }) } catch (e) { console.warn("[navio] missão", e) }

/* ══ p216.267: músicas novas de luta contra chefe (ElevenLabs Music, scripts/gerar_musica_chefes.py) ══════════════
   boss_chefes      todos os chefes comuns (no lugar de dungeon_boss / dungeon_boss_2 e das versões de gelo/dragão)
   boss_guardia     a Guardiã transformada (GUARDIAN_FALLEN) — começa quando ela aparece no Castelo de Valdrak
   boss_observador  o Observador, chefe final ("observer-boss"; entra sozinho quando o chefe existir em Yt)
   As três são mais fortes (-11 LUFS) que as de exploração e emendam sem corte quando voltam ao início. */
/* p216.268: chefes comuns trocados pela versão mais sombria (boss_chefes_dark); boss_chefes fica guardada */
Object.assign(__MUSMAP, { "boss-ambience": "boss_chefes_dark", "frost-boss-ambience": "boss_chefes_dark", "dragon-boss-ambience": "boss_chefes_dark",
  "dragon-final-ambience": "boss_chefes_dark", "guardia-boss": "boss_guardia", "observer-boss": "boss_observador", "observador-boss": "boss_observador" });
try { Yt.GUARDIAN_FALLEN && (Yt.GUARDIAN_FALLEN.music = "guardia-boss"); for (const k of Object.keys(Yt)) if (/^(THE_)?OBSERV/.test(k)) Yt[k].music = "observer-boss" } catch (e) {}
{ const SB0 = Sd.prototype.spawnBoss; Sd.prototype.spawnBoss = function (key) { const b = SB0.apply(this, arguments);
    try { const m = key === "GUARDIAN_FALLEN" ? "guardia-boss" : /^(THE_)?OBSERV/.test(String(key)) ? "observer-boss" : null; if (m) { Yt[key] && (Yt[key].music = m); this.audioRef?.bossEntrance?.(m) } } catch (e) {}
    return b } }

/* ══ p216.269: música calma do começo (musica_prologo.mp3, -21 LUFS, bem abaixo dos sons da mata) ══════════════════
   Toca no prólogo do rio e na Floresta de Eldervale até o fim do Bosque Umbrío (p216.296; antes até o Coração) na
   primeira vez; a partir daí (marca "musProl" na história do herói) a floresta volta à música de exploração de antes. */
__MUSMAP.prologo = "musica_prologo";
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { if (this.level?.id === "forest" && !this.isNavio && this.game.registry.get("mode") !== "endless") {
      const K = (() => { try { return __stKey(this) } catch (e) { return null } })();
      const got = () => { try { return !!JSON.parse(localStorage.getItem(K) || "{}").musProl } catch (e) { return !1 } };
      const mark = () => { try { const o = JSON.parse(localStorage.getItem(K) || "{}"); o.musProl = 1; localStorage.setItem(K, JSON.stringify(o)) } catch (e) {} };
      // p216.296: a música do prólogo vai só até o fim do Bosque Umbrío (despertar → clareira → bosque); a 1ª sala
      // depois dele marca o fim do prólogo (antes ia até o Coração da Floresta)
      const PROL = typeof __PROL_ROOMS !== "undefined" ? __PROL_ROOMS : new Set(["despertar", "clareira", "bosque"]);
      this.__prolOn = !got();
      this.__prolFim = () => { K && mark(); this.__prolOn = !1; last = "__fim"; this.audioRef?.playMusic?.("forest") };
      let last = null; const tick = () => { if (!this.sys.isActive() || this.state === "boss") return;
        const id = this.roomManager?.activeRoom?.id ?? null; if (id == null || id === last) return; last = id;
        if (!PROL.has(id) && K) mark();
        this.__prolOn = PROL.has(id) && !got();
        /* p216.340: no prólogo (despertar → clareira → bosque) só o som ambiente, sem música */
        this.__prolOn ? this.game.audioEngine?.stopMusic?.(1.2) : this.audioRef?.playMusic?.("forest") };
      this.time.addEvent({ delay: 400, loop: !0, callback: tick }); this.time.delayedCall(50, tick) } } catch (e) {}
    return r } }

/* ══ p216.270: música do vídeo de abertura (logo) — abertura.mp3, 10 s sincronizados às cenas (heróis → portal →
   monstros → logo). Só começa depois do toque/tecla em "CLIQUE OU PRESSIONE QUALQUER TECLA" e some junto com o vídeo:
   no fim dele ou quando o jogador pula (usa o próprio o.music de __playVideos: toca em go(), desce em close()). */
{ const PV0 = __playVideos; __playVideos = function (list, o = {}) {
    try { if (Array.isArray(list) && list[0] === "assets/video/intro" && o.gate && !o.music) o = { ...o, music: "assets/audio/music/abertura.mp3", preferMp3: !0, musicLoop: !1, fadeOut: 650 } } catch (e) {}
    return PV0.call(this, list, o) } }

/* ══ p216.271: prólogo do rio com as folhas de andar em todas as direções do herói ═════════════════════════════
   O prólogo já sabia usar <herói>-dirs (andar para cima/baixo/diagonais), mas ninguém pedia essas folhas nele: elas
   só são baixadas sob demanda pela fase (__heroNeed + __mmNeed). Num jogo novo o prólogo vem antes de qualquer fase,
   então o herói andava sempre de perfil. Agora o prólogo (e a volta pelo rio) pede as folhas ao abrir. */
/* o bloco do prólogo vem depois deste no pacote: instala no próximo ciclo, quando a classe já existe */
setTimeout(() => { try { const AC0 = __ArcticPrologue.prototype.create; __ArcticPrologue.prototype.create = function () { const r = AC0.apply(this, arguments);
    try { const cls = String(this.classId || this.scene.settings.data?.classId || "WARRIOR"), c = cls.toLowerCase();
      window.__heroNeed?.(this, [cls.toUpperCase()]); __mmNeed(this, c); this.load.isLoading() || this.load.start() } catch (e) { console.warn("[prólogo] folhas", e) }
    /* p216.272: a música do prólogo não chegava a tocar em alguns celulares (o contexto de áudio ficava parado depois dos
       vídeos, ou a música era trocada). Vigia: retoma o áudio e repete o pedido da música enquanto o prólogo está aberto;
       no primeiro toque/tecla também retoma o áudio (exigência do iOS). Na volta pelo rio não mexe. */
    try { if (this.scene.key === "ArcticPrologue") { const E = this.game.audioEngine;
      const wake = () => { try { const st = E?.ctx?.state; st && st !== "running" && st !== "closed" && E.ctx.resume?.() } catch (e) {} };
      const ensure = () => { if (!this.sys.isActive() || this.time.paused) return; wake(); try { if (E && !E.__holdMusic && (E.__fm || E.currentMusic)) E.stopMusic?.(1.2) } catch (e) {} };   /* p216.340: só som ambiente */
      this.time.addEvent({ delay: 1500, loop: !0, callback: ensure }); this.time.delayedCall(400, ensure);
      const tap = () => wake(); window.addEventListener("pointerdown", tap, !0); window.addEventListener("keydown", tap, !0); window.addEventListener("touchend", tap, !0);
      this.events.once("shutdown", () => { window.removeEventListener("pointerdown", tap, !0); window.removeEventListener("keydown", tap, !0); window.removeEventListener("touchend", tap, !0) }) } } catch (e) {}
    return r } } catch (e) { console.warn("[prólogo] gancho", e) } }, 0);

/* ══ p216.273: a música calma do começo ficava abafada pelos sons do rio (correnteza até 0,95, vento, deslize do
   barco no barramento de ambiente, bem mais alto que o da música). A faixa toca com ganho 1,0 (as outras 0,55) e,
   no prólogo de ida, os sons do rio ficam em 60% — continuam presentes, mas a música aparece. ═════════════════ */
{ const MP0 = __musPlay; __musPlay = function (e, key) { const r = MP0.apply(this, arguments);
    try { if (__MUSMAP[key] === "musica_prologo") { const tok = e.__fm; let n = 0; const up = () => { if (e.__fm !== tok) return; if (tok?.g) { tok.g.gain.cancelScheduledValues(e.ctx.currentTime); tok.g.gain.setTargetAtTime(1, e.ctx.currentTime, .4); return } ++n < 60 && setTimeout(up, 250) }; setTimeout(up, 300) } } catch (er) {}
    return r } }
setTimeout(() => { try { const G0 = __ArcticPrologue.prototype.gain; __ArcticPrologue.prototype.gain = function (n, v, tc) { return G0.call(this, n, v, tc) } } catch (e) {} }, 0);

/* ══ p216.274: chefes mais desafiadores e o Castelo de Valdrak no pico do poder do Observador ═══════════════════
   Chefe comum (campanha): vida ×1,5 · dano ×1,35 · ataques 13% mais seguidos.
   Modo infinito: vida ×1,9 · dano ×1,5 · ataques 18% mais seguidos, e ainda +4% de vida e +2,5% de dano por andar
   (até ×1,8 e ×1,5 a mais).
   Últimos chefes (Guardiã transformada, Senhor do Castelo, Dragão Ancião, Dragão Pálido, o Observador e qualquer
   chefe dentro do Castelo de Valdrak): mais ×1,35 de vida, ×1,2 de dano e ataques 10% mais seguidos.
   Inimigos comuns dentro do Castelo de Valdrak: vida e dano em dobro. */
const __BOSS_LAST = new Set(["GUARDIAN_FALLEN", "CASTLE_LORD", "DRAGON_ANCIENT", "PALE_DRAGON"]);
function __bossHarden(S, b, key) {
  if (!b || b.__hard) return; b.__hard = 1;
  const endless = S.game.registry.get("mode") === "endless", castle = S.level?.id === "castle";
  const last = __BOSS_LAST.has(key) || /^(THE_)?OBSERV/.test(String(key)) || castle;
  let hp = 1.5, dmg = 1.35, cd = .87;
  if (endless) { const dp = Math.max(0, (+(S.game.registry.get("endless:run")?.depth ?? S.depth) || 1) - 1); hp = 1.9 * Math.min(1.8, 1 + .04 * dp); dmg = 1.5 * Math.min(1.5, 1 + .025 * dp); cd = .82 }
  if (last) { hp *= 1.35; dmg *= 1.2; cd *= .9 }
  /* p216.275: chefe final (a Guardiã transformada; o Observador quando existir): mais ×1,6 de vida, ×1,3 de dano e
     ataques 15% mais seguidos, e anda 15% mais rápido */
  /* p216.306: a Elyndra sai do "chefe final" (×1,3 de dano, ataques 15% mais seguidos, +15% de velocidade): os números
     dela já são próprios (elyndra.js) e, empilhados, viravam golpes de 8–10 a cada ~0,5 s. Continua com chefe de campanha
     e "últimos chefes" (×1,62 de dano no total, ~0,9 s entre ataques). O Observador segue como antes. */
  const fin = /^(THE_)?OBSERV/.test(String(key));
  if (fin) { hp *= 1.6; dmg *= 1.3; cd *= .85 }
  b.maxHp = Math.round(b.maxHp * hp); b.hp = b.maxHp;
  b.bossDamageMult = (b.bossDamageMult || 1) * dmg;
  b.data_ = { ...b.data_, contactDamage: Math.max(1, Math.round((b.data_.contactDamage || 1) * dmg)), attackCooldownMs: Math.round((b.data_.attackCooldownMs || 2000) * cd) };
  b.attackCooldown = (b.attackCooldown || 0) * cd;
  if (fin && b.data_.speed) b.data_.speed = Math.round(b.data_.speed * 1.15);
  try { S.game.events.emit("boss:hp", b.hp, b.maxHp, b.phase || 1) } catch (e) {}
}
{ const SB1 = Sd.prototype.spawnBoss; Sd.prototype.spawnBoss = function (key) { const b = SB1.apply(this, arguments);
    try { __bossHarden(this, this.boss, key); this.boss2 && __bossHarden(this, this.boss2, key) } catch (e) { console.warn("[chefes] dificuldade", e) }
    return b } }
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { if (this.level?.id === "castle") { let acc = 0; const U = (t, dms) => { if ((acc += dms) < 250) return; acc = 0;
        for (const e of this.enemies?.getChildren?.() || []) { if (!e || e.__vk2 || e.dead || !(e.maxHp > 0)) continue; e.__vk2 = 1;
          e.maxHp = Math.round((e.maxHp || 1) * 2); e.hp = Math.round((e.hp || 1) * 2); e.damage = Math.round((e.damage || 1) * 2 * 10) / 10 } };
        this.events.on("update", U); this.events.once("shutdown", () => this.events.off("update", U)); U(0, 999) } } catch (e) {}
    return r } }


/* p216.276 — Guardiã transformada e Observador mais resistentes (recebem 35% menos dano, quase não recuam).
   Na luta contra a Guardiã ela sela as habilidades do herói e bloqueia as poções, e avisa com fala dublada. */
const __GS_L1 = "Esses poderes que você usa nasceram da minha magia… e eu os tomo de volta. Agora lute só com o seu aço.",
  __GS_L2 = "E não procure suas poções. Aqui dentro, nada cura você.";
try {
  Object.assign(__TR.en, { [__GS_L1]: "The powers you wield were born of my magic… and I take them back. Now fight with nothing but your steel.", [__GS_L2]: "And don't reach for your potions. In here, nothing heals you." });
  __TR.es && Object.assign(__TR.es, { [__GS_L1]: "Esos poderes nacieron de mi magia… y te los arrebato. Ahora lucha solo con tu acero.", [__GS_L2]: "Y no busques tus pociones. Aquí dentro, nada te cura." });
} catch (e) {}
function __gsDeny(S, potion) {
  const P = S?.player; if (!P || (S.__gsDenT || 0) > S.time.now) return !1; S.__gsDenT = S.time.now + 900;
  S.effects?.floatText?.(P.x, P.y - 24, potion ? __L3("Poções bloqueadas pela Guardiã", "Potions blocked by the Guardian", "Pociones bloqueadas por la Guardiana") : __L3("Selado pela Guardiã", "Sealed by the Guardian", "Sellado por la Guardiana"), "#b07cff");
  return !1;
}
function __gsBanner(S, on, txt, col) {
  try { S.__gsBan?.destroy(); S.__gsBan = null; if (!on) return;
    const cam = S.cameras.main, z = cam.zoom || 1, t = S.add.text(cam.width / 2, (150 - cam.height / 2) / z + cam.height / 2, txt || __L3("HABILIDADES SELADAS PELA GUARDIÃ", "ABILITIES SEALED BY THE GUARDIAN", "HABILIDADES SELLADAS POR LA GUARDIANA"),
      { fontFamily: "Georgia, serif", fontStyle: "bold", fontSize: "11px", color: col || "#d9b8ff", stroke: "#12061c", strokeThickness: 4 }).setOrigin(.5).setScrollFactor(0).setDepth(9500).setScale(1.75 / z).setResolution(2);
    S.tweens.add({ targets: t, alpha: { from: 1, to: .55 }, duration: 900, yoyo: !0, repeat: -1 }); S.__gsBan = t } catch (e) {}
}
function __gsEnd(S) { if (!S?.__guardSeal && !S?.__gsPot) return; S.__guardSeal = !1; S.__gsPot = !1; clearInterval(S.__gsFreeT); __gsBanner(S, !1);
  const P = S.player; P && !P.dead && S.effects?.floatText?.(P.x, P.y - 28, __L3("O selo se desfez", "The seal is broken", "El sello se rompió"), "#8ae0b0") }
function __gsStart(S, b) {
  if (S.__guardSeal || S.__gsStarted) return; S.__gsStarted = 1; S.__gsGone = 0;
  const say = (txt, next) => { if (!S.sys?.isActive?.() || b.dead || S.__gsGone) return; try { __say(S, b.x, b.y - 46, txt, "#d9b8ff", 6500, b) } catch (e) {}
    let done = !1; const go = () => { if (done) return; done = !0; next && next() };
    try { window.__spk?.begin({ scene: S, id: "boss", get: () => b }); __dub(txt, go) } catch (e) { go() } setTimeout(go, 9500) };
  setTimeout(() => {
    if (!S.sys?.isActive?.() || b.dead || S.__gsGone) return;
    S.__guardSeal = !0; S.__gsPot = !0; __gsBanner(S, !0);
    try { S.effects.burstTinted(S.player.x, S.player.y - 6, 0xa060ff, 22); S.effects.shockwaveRing?.(S.player.x, S.player.y, 26); S.cameras.main.flash(260, 120, 60, 200) } catch (e) {}
    S.__cl || S.levelId === "coliseu" || S.level?.endless || say(__GS_L1);   // sem fala no coliseu e no Infinito (o selo e o aviso continuam) · p216.286: poções liberadas — saiu a fala "E não procure suas poções…"
  }, 3200);
  // p216.283: a cada fase vencida ela enfraquece (recebe +15% de dano, causa −10%) e o selo afrouxa — habilidades
  // livres por 8 s com contagem na faixa; depois ela sela de novo. As poções seguem bloqueadas a luta inteira.
  const live = () => S.sys?.isActive?.() && !S.__gsGone && S.boss === b && !b.dead && !S.player?.dead && S.__gsPot;
  const onPh = (ph) => { ph = ph | 0; if (!live() || ph <= (b.__gsPh || 1)) return; b.__gsPh = ph;
    b.damageTakenMult = (b.damageTakenMult || 1) * 1.15; b.bossDamageMult = (b.bossDamageMult || 1) * .9;
    S.__guardSeal = !1; clearInterval(S.__gsFreeT); let n = 8;
    const show = () => __gsBanner(S, !0, __L3(`O SELO ENFRAQUECEU · HABILIDADES LIVRES: ${n}s`, `THE SEAL WEAKENS · ABILITIES FREE: ${n}s`, `EL SELLO SE DEBILITA · HABILIDADES LIBRES: ${n}s`), "#9ff0b8");
    show(); try { const P = S.player; S.effects.floatText(P.x, P.y - 30, __L3("Habilidades de volta!", "Abilities back!", "¡Habilidades de vuelta!"), "#9ff0b8"); S.effects.burstTinted(P.x, P.y - 6, 0x8ae0b0, 18); S.cameras.main.flash(200, 80, 200, 140) } catch (e) {}
    S.__gsFreeT = setInterval(() => { if (!live()) { clearInterval(S.__gsFreeT); return } if (--n > 0) { show(); return } clearInterval(S.__gsFreeT);
      S.__guardSeal = !0; __gsBanner(S, !0);
      try { const P = S.player; S.effects.floatText(P.x, P.y - 30, __L3("A Guardiã sela você de novo", "The Guardian seals you again", "La Guardiana te sella de nuevo"), "#b07cff"); S.effects.burstTinted(P.x, P.y - 6, 0xa060ff, 18); S.cameras.main.flash(200, 120, 60, 200) } catch (e) {} }, 1000) };
  S.game.events.on("boss:phase", onPh);
  const off = () => __gsEnd(S), onDef = bb => { if (bb === b || bb?.typeKey === "GUARDIAN_FALLEN") off() };
  S.game.events.on("boss:defeated", onDef);
  const chk = () => { if (S.__gsPot && !b.dead && !b.__gs30 && b.hp / b.maxHp <= .3 && (b.__gsPh || 1) >= 2) { b.__gs30 = 1; onPh((b.__gsPh || 1) + 1) }   // 2ª janela aos 30% (ela só tem a fase 2 aos 60%)
    if ((S.__guardSeal || S.__gsPot) && (b.dead || S.player?.dead || S.boss !== b && !S.boss2)) off() };
  S.events.on("update", chk);
  S.events.once("shutdown", () => { S.game.events.off("boss:defeated", onDef); S.game.events.off("boss:phase", onPh); clearInterval(S.__gsFreeT); S.events.off("update", chk); S.__guardSeal = !1; S.__gsPot = !1; S.__gsStarted = 0; S.__gsBan = null; S.__gsGone = 1 });
}
{ const SB2 = Sd.prototype.spawnBoss; Sd.prototype.spawnBoss = function (key) { const b = SB2.apply(this, arguments);
    try { const k = String(key);
      for (const bb of [this.boss, this.boss2]) if (bb && (k === "GUARDIAN_FALLEN" || /^(THE_)?OBSERV/.test(k)) && !bb.__resist) {
        bb.__resist = 1; bb.damageTakenMult = (bb.damageTakenMult || 1) * (k === "GUARDIAN_FALLEN" ? 1.15 : .65); bb.knockbackResist = Math.max(bb.knockbackResist || 0, .95);
        bb.data_ && (bb.data_ = { ...bb.data_, knockbackResist: Math.max(bb.data_.knockbackResist || 0, .95) }) }
      if (k === "GUARDIAN_FALLEN" && this.boss) __gsStart(this, this.boss);
    } catch (e) { console.warn("[guardiã] selo", e) }
    return b } }
{ const TU = Yh.prototype.tryUse; Yh.prototype.tryUse = function () { const S = this.scene; if (S?.__guardSeal) return __gsDeny(S, !1); return TU.apply(this, arguments) } }
{ const UP = Sd.prototype.usePotion; Sd.prototype.usePotion = function () { if (!1) return __gsDeny(this, !0); return UP.apply(this, arguments) } }
/* p216.306 — teto da Elyndra: as camadas de dificuldade se multiplicam (escala pelo nível/equipamento do herói até ×1,9,
   balanço de campanha ×1,08, chefe de campanha ×1,35, últimos chefes ×1,2) e chegavam a ×3,3 de dano e ~900 de vida —
   um golpe de 4 virava 13. Depois de todas elas, a Elyndra fica com no máximo ×1,5 de dano (golpe ≈ 6, ≈ 7 na 2ª fase)
   e no máximo 520 de vida. (Roda no quadro seguinte, quando todas as camadas já foram aplicadas.) */
{ const SB3 = Sd.prototype.spawnBoss; Sd.prototype.spawnBoss = function (key) { const r = SB3.apply(this, arguments);
    try { if (String(key) === "GUARDIAN_FALLEN") { const S = this, b = this.boss;
        const cap = () => { if (!b || b.dead || b.__elyCap) return; b.__elyCap = 1;
          b.bossDamageMult = Math.min(b.bossDamageMult ?? 1, 1.5);
          if (b.maxHp > 520) { const f = b.hp / b.maxHp; b.maxHp = 520; b.hp = Math.max(1, Math.round(520 * f)); S.game.events.emit("boss:hp", b.hp, b.maxHp, b.phase || 1) } };
        S.time.delayedCall(1, cap); S.time.delayedCall(400, () => { b && (b.__elyCap = 0); cap() }) } } catch (e) { console.warn("[elyndra] teto", e) }
    return r } }
/* p216.306 — heróis de corpo a corpo levam 20% menos dano enquanto lutam com a Elyndra ou o Observador (os ataques em área
   em volta dela pegavam sempre quem estava colado nela): Guerreiro, Samurai, Ladina e o Druida em forma animal. */
{ const TD = oh.prototype.takeDamage; oh.prototype.takeDamage = function (i) {
    try { const S = this.scene, b = S?.boss, k = String(b?.typeKey || ""), c = this.__cls || S?.classDef?.id;
      if (i > 0 && b && !b.dead && (k === "GUARDIAN_FALLEN" || /^(THE_)?OBSERV/.test(k)) &&
        (c === "WARRIOR" || c === "BERSERKER" || c === "ROGUE" || (c === "DRUID" && S.__form))) arguments[0] = i * .8 } catch (e) {}
    return TD.apply(this, arguments) } }
try { const HU = __hbUse2; __hbUse2 = function (S) { if (!1) return __gsDeny(S, !0); return HU.apply(this, arguments) } } catch (e) { console.warn("[guardiã] hotbar", e) }
try { window.__Yt = Yt; window.__codexOpenG = __codexOpen; window.__CODEX_H = __CODEX_HEROES; window.__CODEX_B = __CODEX_BIOMES } catch (e) {}
try { window.__BKL = __BK_LORE } catch (e) {}
/* p216.277 — Bestiário: criaturas que estavam sem descrição (página com o espaço vazio) */
try { const NL = {
  CURSED_SAPLING: "Brotos que nasceram onde o sangue do Abismo tocou a terra das Ruínas. Pequenos e rápidos, cercam o viajante em bando e mordem os tornozelos com raízes afiadas.",
  CURSED_ENT: "Uma árvore antiga que a maldição acordou à força. Anda arrastando as raízes e bate com galhos pesados como troncos; a casca grossa aguenta muitos golpes.",
  CURSED_ELDER: "O mais velho dos troncos corrompidos das Ruínas. Carrega no miolo a seiva negra que alimenta as mudas e protege o bosque doente como se ainda fosse o seu.",
  SHADOW_DEMON_1: "Criatura feita da sombra que escorre das fendas do Abismo. Some no escuro e reaparece colado ao herói; luz e golpes rápidos a desfazem.",
  SHADOW_DEMON_2: "Um demônio das sombras que se fartou de almas e cresceu. Mais forte e mais faminto, persegue sem descanso quem tenta fugir dele.",
  SKELETON_LEGIONARY: "Soldado de uma legião antiga que o Abismo pôs de pé outra vez. Ainda marcha em formação, com gládio e escudo, e protege os companheiros da linha.",
  SKELETON_SPEARMAN: "Lanceiro esquelético que mantém a distância de uma lança. Avança em estocadas longas e prefere atacar por trás das fileiras de escudos.",
  SKELETON_SHARPSHOOTER: "Arqueiro de ossos que nunca piscou na vida nem na morte. Fica longe da briga e solta flechas certeiras; vale derrubá-lo primeiro.",
  PYRO_CULTIST: "Seguidor do culto do fogo que acredita que as chamas do Abismo purificam. Lança bolas de fogo de longe e foge quando o inimigo se aproxima.",
  PYRO_ZEALOT: "O fanático mais devoto do culto piromante. Entra na briga coberto de brasas e deixa o chão em chamas por onde passa.",
  PYRO_ASHBLADE: "Espadachim do culto do fogo que tempera a lâmina nas cinzas dos sacrifícios. Ataca de perto com cortes rápidos que queimam.",
  ANUBIS_WARDEN: "Sentinela de cabeça de chacal que guarda os túmulos do Deserto Esquecido. Pesa a alma de quem entra e castiga os saqueadores com a sua lança.",
  MANTICORE: "Fera do deserto com corpo de leão, asas de couro e cauda de escorpião. Salta sobre a presa e envenena com o ferrão.",
  REVIVED_STATUE: "Estátua de pedra do templo solar que voltou a se mover. Lenta, mas quase impossível de quebrar; cada golpe dela faz o chão tremer.",
  SPY_EYE_PALE: "Um dos olhos do Observador. Aparece sem aviso para vigiar os heróis e foge se não for abatido a tempo, levando o que viu ao seu senhor.",
  SPY_EYE_CRIMSON: "Olho espião vermelho como sangue, mais resistente que o pálido. Dizem que o que ele vê, o Observador sente.",
  SPY_EYE_VOID: "O mais raro e mais forte dos olhos espiões, escuro como o vazio entre as estrelas. Poucos heróis conseguiram fechá-lo antes que fugisse.",
  BONE_GOLEM: "Gigante montado com os ossos de muitos mortos, unido por magia necromântica. Lento e pesado, esmaga quem fica ao seu alcance.",
  HUNTER_ONCA: "A onça-pintada das matas, rainha da floresta. Ataca de emboscada, com um salto rápido e mordida forte.",
  HUNTER_URSO: "Urso-pardo grande e teimoso. Fica em pé para assustar e golpeia com as garras quando se sente ameaçado."
};
for (const k in NL) __BK_LORE[k] || (__BK_LORE[k] = NL[k]) } catch (e) { console.warn("[bestiário] lore", e) }
/* p216.281 — Cérbero (da Podridão e Infernal) 20% maior; a hitbox cresce junto (o corpo físico segue a escala) */
{ const SB3 = Sd.prototype.spawnBoss; Sd.prototype.spawnBoss = function (key) {
    try { if (key === "CERBERUS_ROT" || key === "CERBERUS") { const d = Yt[key]; d && !d.__big && (d.scale = +((d.scale || .75) * 1.2).toFixed(3), d.__big = 1) } } catch (e) {}
    return SB3.apply(this, arguments) } }

/* p216.282 — Elyndra transformada maior (estava do tamanho do herói) e com som na transformação */
{ const SB4 = Sd.prototype.spawnBoss; Sd.prototype.spawnBoss = function (key) {
    try { if (key === "GUARDIAN_FALLEN") { const d = Yt[key]; d && (d.scale = .82); __elySfx(this, "ely-burst", 1) } } catch (e) {}
    const b = SB4.apply(this, arguments);
    // a animação de surgimento (escala de 35% até 100%) era interrompida e ela ficava minúscula: cresce até o tamanho certo
    if (key === "GUARDIAN_FALLEN" && b) { const S = this, t0 = performance.now();
      const U = (tt, dt) => { if (!b.active || b.dead) { S.events.off("update", U); return } const t = Yt.GUARDIAN_FALLEN?.scale || .82;
        if (performance.now() - t0 < 700) return; if (b.scaleX >= t - .001) { S.events.off("update", U); return }
        const v = Math.min(t, b.scaleX + t * dt / 450); b.setScale(v); b.alpha < 1 && b.setAlpha(Math.min(1, b.alpha + dt / 400)) };
      S.events.on("update", U); S.events.once("shutdown", () => S.events.off("update", U))
      // p216.293: rede de segurança — se algo a deixar menor que 70% do tamanho certo (sem animação de escala rodando,
      // fora da morte), volta ao tamanho certo
      const G = () => { if (!b.active || b.dead) { S.events.off("update", G); return } const t = Yt.GUARDIAN_FALLEN?.scale || .82;
        if (Math.abs(b.scaleX) < t * .7 && performance.now() - t0 > 2500 && !S.tweens.getTweensOf(b).some(w => w.isPlaying?.() && w.data?.some?.(d => d.key === "scaleX" || d.key === "scaleY"))) b.setScale(t) };
      S.events.on("update", G); S.events.once("shutdown", () => S.events.off("update", G)) }
    return b } }
function __elySfx(S, name, g = 1) {
  try { const A = S?.game?.audioEngine || window.__DED_GAME?.audioEngine; if (!A?.ctx || !A.sfxBus) return;
    const c = A.ctx; c.state === "suspended" && c.resume?.();
    (__elySfx.B ||= {})[name] ||= fetch(`assets/audio/sfx/${name}.mp3`).then(r => r.arrayBuffer()).then(b => c.decodeAudioData(b));
    __elySfx.B[name].then(buf => { const s = c.createBufferSource(), gn = c.createGain(); s.buffer = buf; gn.gain.value = g; s.connect(gn); gn.connect(A.sfxBus); s.start() }).catch(() => {});
  } catch (e) {}
}
setTimeout(() => { try { const G = window.__DED_GAME; if (!G || G.__elyB) return; G.__elyB = 1;
  ["ely-transform", "ely-burst"].forEach(n => __elySfx({ game: G }, n, 0));   // pré-carrega mudo
  G.events.on("ui:banner", (t) => { if (/CONSOME OS SELOS|DEVOURS THE SEALS|DEVORA LOS SELLOS/.test(String(t))) { const S = G.scene.getScene("Game"); __elySfx(S, "ely-transform", 1) } });
} catch (e) {} }, 2500);

/* p216.282 — morrer depois do chefe do Trono e voltar ao último save deixava o Trono vazio (o andar guarda a sala
   como limpa). Se a campanha ainda não terminou, ao entrar no Trono o desfecho (Rei, Elyndra e a escolha) recomeça. */
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { const S = this;
      if (S.levelId === "castle" && !S.level?.endless && (!S.game.registry.get("campaign:completed") || __finPend(S))) {
        const br = S.roomManager?.byId?.get?.("t-trono") || S.roomManager?.rooms?.find?.(r => r.id === "t-trono");
        if (br && !br.def.boss) {
          const inR = () => { if (S.roomManager?.activeRoom === br) return !0; try { const P = S.player, R = br.def?.rect, T = 32;   // p216.294: sala inteira, não só o centro
              if (R) return P.x > R.x * T + 8 && P.x < (R.x + R.w) * T - 8 && P.y > R.y * T + 8 && P.y < (R.y + R.h) * T - 8;
              const c = br.centerPx(); return Math.abs(P.x - c.x) < 150 && Math.abs(P.y - c.y) < 130 } catch (e) { return !1 } };
          const U = () => { if (S.__finaleOn || S.__finRe || !S.player || S.player.dead || !inR()) return; S.__finRe = 1; S.events.off("update", U);
            const c = br.centerPx(); S.__lastBossX = c.x; S.__lastBossY = c.y - 30;
            S.time.delayedCall(700, () => { if (!S.scene.isActive()) return; try { S.physics?.pause?.() } catch (e) {}
              __finale(S, () => { S.scene.isActive() && (S.audioRef?.play(Ct.VICTORY), S.game.events.emit("state:victory")) }) }) };
          S.events.on("update", U); S.events.once("shutdown", () => S.events.off("update", U));
        }
      } } catch (e) { console.warn("[trono] desfecho", e) }
    return r } }

/* p216.282 — qualquer tela/pop-up por cima (fundo escuro que cobre a tela) trava o resto do jogo até fechar:
   herói, habilidades, poções, atalhos e os outros botões da interface não respondem enquanto ela estiver aberta. */
const __MG = window.__MG = { on: !1, off: [], game: [] };
function __mgFind(sc) {
  const cam = sc.cameras?.main; if (!cam) return null; const W = cam.width / (cam.zoom || 1), H = cam.height / (cam.zoom || 1);
  let best = null;
  for (const o of sc.children.list) {
    if (o.type !== "Container" || !o.visible || o.alpha < .05 || (o.depth ?? 0) < 1200) continue;
    const bg = o.list.find(c => c.type === "Rectangle" && c.input && c.visible && c.displayWidth >= W * .9 && c.displayHeight >= H * .9 && (c.fillAlpha ?? 1) >= .25);
    if (bg && (!best || o.depth >= best.depth)) best = o;
  }
  return best;
}
function __mgInside(o, M) { for (let p = o; p; p = p.parentContainer) if (p === M) return !0; return !1 }
function __mgTick() {
  const G = window.__DED_GAME; if (!G) return;
  const ui = ["UI", "HubUI"].map(k => G.scene.getScene(k)).find(s => s?.sys?.isActive?.());
  const M = ui ? __mgFind(ui) : null;
  if (M && !__MG.on) {
    __MG.on = !0; __MG.M = M; window.__modalOpen = !0;
    // o pop-up vai para cima de tudo e só ele recebe toque/clique
    let top = 0; for (const o of ui.children.list) o !== M && (top = Math.max(top, o.depth ?? 0)); M.depth <= top && M.setDepth(top + 1);
    const walk = (o) => { if (o === M) return; o.input && o.input.enabled && !__mgInside(o, M) && (o.input.enabled = !1, __MG.off.push(o)); o.list && o.list.forEach(walk) };
    ui.children.list.forEach(walk);
    for (const k of ["Game", "Hub"]) { const s = G.scene.getScene(k); if (s?.sys?.isActive?.() && !s.uiOpen) { s.uiOpen = !0; __MG.game.push(s) } }
  } else if (__MG.on && (!M || M !== __MG.M) && !(__MG.M && __MG.M.scene && __MG.M.visible)) {
    __MG.on = !1; __MG.M = null; window.__modalOpen = !1;
    for (const o of __MG.off) o.input && o.scene && (o.input.enabled = !0); __MG.off = [];
    const dl = !!ui?.__dlgOpen; for (const s of __MG.game) s.sys?.isActive?.() && !dl && (s.uiOpen = !1); __MG.game = [];   // uma fala aberta logo depois mantém o jogo parado
  }
}
setInterval(__mgTick, 100);
{ const TU2 = Yh.prototype.tryUse; Yh.prototype.tryUse = function () { if (window.__modalOpen) return !1; return TU2.apply(this, arguments) } }
{ const UP2 = Sd.prototype.usePotion; Sd.prototype.usePotion = function () { if (window.__modalOpen) return !1; return UP2.apply(this, arguments) } }
try { const HU2 = __hbUse2; __hbUse2 = function (S) { if (window.__modalOpen) return !1; return HU2.apply(this, arguments) } } catch (e) {}
try { window.__choiceG = __choice; window.__finaleG = __finale } catch (e) {}
/* p216.282 — nome comprido do chefe ("ELYNDRA, A DEVORADORA DE SELOS") passava por baixo dos números de vida: o ajuste
   antigo só rodava com uma missão em destaque no canto. Agora o nome encolhe sempre que encostaria nos números. */
setInterval(() => { try { const ui = window.__DED_GAME?.scene?.getScene("UI"), bb = ui?.bossBar; if (!bb?.visible) return;
  const nt = bb.nameText, nm = bb.numTxt; if (!nt?.visible || !nm?.visible || !nm.text) return;
  const N = nm.getBounds(), T = nt.getBounds(); if (N.y > T.bottom || N.bottom < T.y) return;   // em linhas diferentes: nada a fazer
  const room = 2 * (N.x - 6 - nt.x); if (room > 30 && T.width > room) nt.setScale(nt.scaleX * room / T.width);
  bb.emblem && bb.emblem.setPosition(nt.x - nt.displayWidth / 2 - 8, bb.emblem.y) } catch (e) {} }, 250);
/* p216.284 — Elyndra transformada recebe +30% de dano de arma física (golpes e flechas comuns, sem habilidade) */
{ const TD = hh.prototype.takeDamage; hh.prototype.takeDamage = function (i, t, e = "physical", d) {
    if (this.typeKey === "GUARDIAN_FALLEN" && e === "physical" && typeof i === "number") i = i * 1.3;
    return TD.call(this, i, t, e, d) } }

/* p216.285 — o Trono voltava vazio para quem já tinha terminado a campanha antes no mesmo save (a regra acima exigia
   campanha não concluída). Agora o desfecho fica marcado como "pendente" do início até a vitória; morrer no meio e
   voltar ao último save recomeça o desfecho mesmo com a campanha já concluída. */
function __finKey(S) { return "depthgate:finPend:" + (S?.game?.registry?.get("save:slot") ?? 1) }
function __finPend(S, v) { try { const k = __finKey(S); if (v === undefined) return localStorage.getItem(k) !== "0"; localStorage.setItem(k, v ? "1" : "0") } catch (e) { return !1 } }   // "0" = desfecho concluído; sem marca = pendente
try { const F0 = __finale; __finale = function (S, done) { if (S && !S.__finaleOn && !S.level?.endless) __finPend(S, !0);
    return F0.call(this, S, function () { try { __finPend(S, !1) } catch (e) {} return done && done.apply(this, arguments) }) } } catch (e) { console.warn("[trono] pendente", e) }
setTimeout(() => { try { const G = window.__DED_GAME; G && !G.__finPV && (G.__finPV = 1, G.events.on("state:victory", () => { const S = G.scene.getScene("Game"); S?.levelId === "castle" && S.__finaleOn && __finPend(S, !1) })   /* p216.294: só se o desfecho rodou nesta cena */) } catch (e) {} }, 2500);

/* p216.287 — aviso de versão nova + botão Novidades no menu.
   O jogo aberto consulta version.json (gerado por scripts/build_versao.py na publicação) a cada 90 s e quando volta
   para a tela; se a versão publicada for outra, aparece no topo "Nova versão disponível — toque para atualizar".
   Atualizar salva (se estiver jogando) e recarrega pedindo a página com ?v=<versão> (fura o cache do servidor). */
const __DG_VER = (() => { try { return document.querySelector('meta[name="dg-version"]')?.content || "" } catch (e) { return "" } })();
window.__DG_VER = __DG_VER;
function __verToast(nv) {
  if (document.getElementById("dg-upd")) return;
  const d = document.createElement("div"); d.id = "dg-upd";
  d.style.cssText = "position:fixed;left:50%;top:calc(10px + env(safe-area-inset-top));transform:translateX(-50%);z-index:99999;display:flex;gap:10px;align-items:center;" +
    "background:linear-gradient(#2a1a10,#160d07);border:2px solid #c9a24a;border-radius:12px;padding:9px 12px 9px 16px;box-shadow:0 6px 24px #000c;" +
    "font:600 15px Georgia,serif;color:#f3e6c4;max-width:92vw";
  d.innerHTML = `<span>✦ ${__L3("Nova versão disponível", "New version available", "Nueva versión disponible")} <b style="color:#ffd27a">${nv}</b></span>` +
    `<button id="dg-upd-ok" style="font:700 14px Georgia,serif;background:#c9a24a;color:#1a0f06;border:0;border-radius:8px;padding:7px 12px;cursor:pointer">${__L3("ATUALIZAR", "UPDATE", "ACTUALIZAR")}</button>` +
    `<button id="dg-upd-x" style="font:700 14px Georgia,serif;background:transparent;color:#c9b08a;border:0;padding:6px;cursor:pointer">✕</button>`;
  document.body.appendChild(d);
  d.querySelector("#dg-upd-x").onclick = () => { d.remove(); __verToast.later = Date.now() };
  d.querySelector("#dg-upd-ok").onclick = () => {
    d.querySelector("#dg-upd-ok").textContent = "…";
    try { const S = window.__DED_GAME?.scene?.getScene("Game"); S?.sys?.isActive?.() && S.state === "playing" && S.requestSave?.(0) } catch (e) {}
    setTimeout(async () => { try { const R = await navigator.serviceWorker?.getRegistrations?.(); R && R.forEach(r => r.update?.()) } catch (e) {}
      location.replace(location.pathname + "?v=" + encodeURIComponent(nv)) }, 700);
  };
}
async function __verCheck() {
  try { if (!__DG_VER || (__verToast.later && Date.now() - __verToast.later < 10 * 60e3)) return;
    const r = await fetch("version.json?t=" + Date.now(), { cache: "no-store" }); if (!r.ok) return;
    const j = await r.json(); j?.v && j.v !== __DG_VER && __verToast(j.v) } catch (e) {}
}
setTimeout(__verCheck, 8000); setInterval(__verCheck, 90e3);
try { document.addEventListener("visibilitychange", () => document.visibilityState === "visible" && __verCheck()); window.addEventListener("focus", __verCheck) } catch (e) {}

/* Botão "NOVIDADES" no canto do menu: janela com as 10 últimas atualizações (assets/novidades.json) e o ✕ padrão. */
function __novOpen(M) {
  if (M.__novC) return;
  const W = M.cameras.main.width / (M.cameras.main.zoom || 1), H = M.cameras.main.height / (M.cameras.main.zoom || 1);
  const C = M.add.container(0, 0).setDepth(6000); M.__novC = C;
  const kbOn = M.input.keyboard?.enabled; M.input.keyboard && (M.input.keyboard.enabled = !1);
  const bg = M.add.rectangle(W / 2, H / 2, W * 1.2, H * 1.2, 0x000000, .72).setInteractive(); C.add(bg);
  const pw = Math.min(460, W - 30), ph = Math.min(300, H - 30), px = (W - pw) / 2, py = (H - ph) / 2;
  const g = M.add.graphics(); g.fillStyle(0x000000, .45).fillRoundedRect(px + 3, py + 4, pw, ph, 8);
  g.fillStyle(0x1a110a, .98).fillRoundedRect(px, py, pw, ph, 8); g.lineStyle(2, 0xc9a24a, 1).strokeRoundedRect(px, py, pw, ph, 8);
  g.lineStyle(1, 0xe8c873, .35).strokeRoundedRect(px + 4, py + 4, pw - 8, ph - 8, 6); C.add(g);
  const F = M.buttons?.[0]?.t?.style?.fontFamily || "Georgia, serif";   // a fonte do menu (o tema troca as outras depois e muda as alturas)
  C.add(M.add.text(W / 2, py + 16, __L3("NOVIDADES", "WHAT'S NEW", "NOVEDADES"), { fontFamily: F, fontStyle: "bold", fontSize: "15px", color: "#f3d27a", stroke: "#0a0604", strokeThickness: 3 }).setOrigin(.5).setResolution(2));
  C.add(M.add.text(W / 2, py + 31, __L3("Últimas atualizações", "Latest updates", "Últimas actualizaciones") + (__DG_VER ? `  ·  ${__L3("você está na", "you are on", "estás en")} ${__DG_VER}` : ""), { fontFamily: F, fontStyle: "italic", fontSize: "8px", color: "#b8a57a" }).setOrigin(.5).setResolution(2));
  const close = () => { try { window.removeEventListener("keydown", kd, !0); M.input.off("wheel", wh); C.destroy(!0); L.destroy(!0); mk.destroy() } catch (e) {} M.__novC = null; M.input.keyboard && (M.input.keyboard.enabled = kbOn !== !1) };
  const x = M.add.text(px + pw - 8, py + 8, "✕", { fontFamily: F, fontStyle: "bold", fontSize: "13px", color: "#f3e6c4", backgroundColor: "#5a1a12", padding: { x: 6, y: 3 } }).setOrigin(1, 0).setInteractive({ useHandCursor: !0 }).setResolution(2);
  x.on("pointerdown", close); C.add(x);
  const vx = px + 16, vy = py + 44, vw = pw - 32, vh = ph - 56;
  const L = M.add.container(0, 0).setDepth(6001);   // fora do C: máscara não funciona em container dentro de container
  const mk = { destroy() {} };   // sem máscara (não recortava com o zoom da câmera): o que sai da área fica oculto em clip()
  const clip = () => { for (const o of L.list) { const t = (o.__t ?? o.y) + L.y, b = (o.__b ?? (o.y + (o.height || 0))) + L.y; o.setVisible(t >= vy - 1 && b <= vy + vh + 1) } };
  let y = vy; const load = (d) => {
    for (const it of (d?.itens || []).slice(0, 10)) {
      const cur = it.v === __DG_VER;
      L.add(M.add.text(vx, y, `${it.v}`, { fontFamily: F, fontStyle: "bold", fontSize: "9px", color: cur ? "#9ff0b8" : "#e8c873" }).setResolution(2));
      L.add(M.add.text(vx + vw, y, it.data || "", { fontFamily: F, fontSize: "8px", color: "#8a7a5a" }).setOrigin(1, 0).setResolution(2));
      const t = M.add.text(vx + 52, y, it.titulo || "", { fontFamily: F, fontStyle: "bold", fontSize: "9px", color: "#f3e6c4", wordWrap: { width: vw - 110 } }).setResolution(2); L.add(t);
      y += Math.max(13, t.height + 3);
      for (const ln of it.linhas || []) { const s = M.add.text(vx + 60, y, "•  " + ln, { fontFamily: F, fontSize: "8px", color: "#cbbd99", wordWrap: { width: vw - 64 }, lineSpacing: 1 }).setResolution(2); L.add(s); y += s.height + 2 }
      const sep = M.add.graphics(); sep.lineStyle(1, 0xc9a24a, .25).lineBetween(vx, y + 4, vx + vw, y + 4); sep.__t = y + 3; sep.__b = y + 5; L.add(sep); y += 10;
    }
    clip();
    if (y === vy) L.add(M.add.text(vx + vw / 2, vy + 40, __L3("Não foi possível carregar as novidades.", "Could not load updates.", "No se pudieron cargar las novedades."), { fontFamily: F, fontSize: "9px", color: "#cbbd99" }).setOrigin(.5));
  };
  let off = 0; const maxOff = () => Math.max(0, y - vy - vh + 6);
  const scroll = (dy) => { off = Phaser.Math.Clamp(off + dy, 0, maxOff()); L.y = -off; clip() };
  const wh = (p, o, dx, dy) => scroll(dy * .35); M.input.on("wheel", wh);
  let dragY = null; bg.on("pointerdown", p => dragY = p.y); M.input.on("pointermove", p => { if (dragY != null && p.isDown && M.__novC) { scroll(dragY - p.y); dragY = p.y } }); M.input.on("pointerup", () => dragY = null);
  const kd = (e) => { const k = e.key; if (k === "Escape" || k === "Backspace") { e.preventDefault(); e.stopPropagation(); close() } else if (k === "ArrowDown") { scroll(24); e.preventDefault(); e.stopPropagation() } else if (k === "ArrowUp") { scroll(-24); e.preventDefault(); e.stopPropagation() } else if (k === "Enter" || k === " ") { e.preventDefault(); e.stopPropagation() } };
  window.addEventListener("keydown", kd, !0);
  fetch("assets/novidades.json?v=" + encodeURIComponent(__DG_VER || Date.now()), { cache: "no-store" }).then(r => r.json()).then(d => M.__novC === C && load(d)).catch(() => M.__novC === C && load(null));
}
function __novBtnAdd(M) {
  if (M.__novBtn?.scene) return;
  try { const W = M.cameras.main.width / (M.cameras.main.zoom || 1);
    const ref = M.buttons?.[0]?.t, ff = ref?.style?.fontFamily || "Georgia, serif";
    const b = M.add.text(W - 12, 12, "✦ " + __L3("NOVIDADES", "WHAT'S NEW", "NOVEDADES"), { fontFamily: ff, fontStyle: "bold", fontSize: "10px", color: "#f3e6c4", stroke: "#0a0806", strokeThickness: 3, backgroundColor: "#00000066", padding: { x: 7, y: 4 } })
      .setOrigin(1, 0).setDepth(50).setInteractive({ useHandCursor: !0 }).setResolution(2);
    b.on("pointerover", () => b.setColor("#ffd27a")); b.on("pointerout", () => b.setColor("#f3e6c4")); b.on("pointerdown", (p, lx, ly, ev) => { ev?.stopPropagation?.(); __novOpen(M) });
    M.__novBtn = b;
    __DG_VER && M.children.list.forEach(o => o.type === "Text" && o.text === "v2.0 · MODO INFINITO" && o.setText("v2.0 · " + __DG_VER));
  } catch (e) { console.warn("[novidades]", e) }
}
(function __novInstall() { try { const G = window.__DED_GAME, M = G?.scene?.getScene("MainMenu"); if (!M) return setTimeout(__novInstall, 300);
  const MM = M.constructor; if (!MM.prototype.__novP) { MM.prototype.__novP = 1; const C0 = MM.prototype.create; MM.prototype.create = function () { const r = C0.apply(this, arguments); __novBtnAdd(this); return r } }
  M.sys.isActive() && M.buttons && __novBtnAdd(M) } catch (e) { setTimeout(__novInstall, 500) } })();

/* p216.287 — ponto de salvamento antes do Trono.
   O andar do castelo guarda portas, chaves e salas vencidas num registro próprio (ded-castle2:<slot>:<seed>), separado
   do save. Por isso voltar ao último save trazia o Trono "vencido" mesmo quando o save era de antes. Agora, a cada save
   no castelo, esse registro é copiado junto (depthgate:castleSnap:<slot>) e volta com ele ao carregar.
   Pontos de salvamento automáticos: ao entrar na Antecâmara Real (antes do chefe do Trono) e quando o desfecho começa
   (Rei e Elyndra). Carregar um desses saves põe o herói de volta no mesmo lugar. */
function __csKey(G) { return "depthgate:castleSnap:" + (G.registry.get("save:slot") ?? 1) }
setTimeout(function __csInstall() { try { const G = window.__DED_GAME; if (!G) return setTimeout(__csInstall, 400); if (G.__csOn) return; G.__csOn = 1;
  G.events.on("save:done", () => { try { const S = G.scene.getScene("Game"); if (!S?.sys?.isActive?.() || S.levelId !== "castle" || S.level?.endless) return;
    const pre = `ded-castle2:${G.registry.get("save:slot") ?? 1}:`, keys = {};
    for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); k && k.startsWith(pre) && (keys[k] = localStorage.getItem(k)) }
    const P = S.player, ck = !!S.__ckptNext; S.__ckptNext = 0;
    localStorage.setItem(__csKey(G), JSON.stringify({ keys, ckpt: ck, x: P?.x, y: P?.y, floor: S.level?.floorId || null, t: Date.now() }));
    ck && P && S.effects?.floatText?.(P.x, P.y - 30, __L3("Ponto de salvamento", "Checkpoint saved", "Punto de guardado"), "#9ff0b8");
  } catch (e) {} });
} catch (e) {} }, 0);
/* p216.299 — a cena da fase é reaproveitada pelo Phaser a cada recomeço: marcas da luta final e do castelo ficavam
   "ligadas" depois de morrer e carregar o save (o desfecho achava que já estava rodando e não recomeçava → Trono vazio).
   Toda vez que a fase (re)começa, essas marcas são zeradas. */
const __RUN_FLAGS = /^__(fin|gs|gd|guard|ely|ck|dead|bkW|unif|choice|lastBoss|fxBoss|petBoss|bossFeet|elySfx|grow)/;   // p216.302: + gd/guard (a luta com a Elyndra ficava "em andamento" depois de carregar)
{ const I9 = Sd.prototype.init; Sd.prototype.init = function () {
    try { for (const k of Object.keys(this)) if (__RUN_FLAGS.test(k) && k !== "__ckptPos" && typeof this[k] !== "function") delete this[k] } catch (e) {}
    return I9 ? I9.apply(this, arguments) : void 0 } }
{ const I0 = Sd.prototype.init; Sd.prototype.init = function (data) {
    try { this.__ckptPos = null;
      if (data?.restore && (data.levelId === "castle" || data.restore?.campaign?.levelId === "castle")) { const G = this.game || window.__DED_GAME, j = JSON.parse(localStorage.getItem(__csKey(G)) || "null");
        if (j?.keys) { const pre = `ded-castle2:${G.registry.get("save:slot") ?? 1}:`;
          for (let i = localStorage.length - 1; i >= 0; i--) { const k = localStorage.key(i); k && k.startsWith(pre) && !(k in j.keys) && localStorage.removeItem(k) }
          for (const k in j.keys) localStorage.setItem(k, j.keys[k]);
          try { window.__castleStReset?.() } catch (e) {}   // p216.294: relê o progresso restaurado (estava em memória)
          Number.isFinite(j.x) && (this.__ckptPos = { x: j.x, y: j.y, floor: j.floor }) } }   // volta ao lugar onde salvou (o andar sempre mandava para a entrada)
    } catch (e) { console.warn("[castelo] snapshot", e) }
    return I0 ? I0.apply(this, arguments) : void 0 } }
{ const C1 = Sd.prototype.create; Sd.prototype.create = function () { const r = C1.apply(this, arguments); const S = this;
    try {
      const cp = S.__ckptPos; if (cp && S.levelId === "castle" && (!cp.floor || cp.floor === S.level?.floorId) && S.player && Number.isFinite(cp.x)) {
        const put = () => { if (!S.sys?.isActive?.() || !S.player) return; S.player.setPosition(cp.x, cp.y); S.player.body?.reset?.(cp.x, cp.y) };
        put(); setTimeout(put, 250); setTimeout(put, 900) }   // o andar reposiciona o herói logo depois de criar
      if (S.levelId === "castle" && !S.level?.endless && S.level?.floorId === "f0") {
        const U = () => { const id = S.roomManager?.activeRoom?.id; if (id === "t-antecamara" && !S.__ckAnte) { S.__ckAnte = 1; S.__ckptNext = 1; S.requestSave?.(300) } };
        S.events.on("update", U); S.events.once("shutdown", () => S.events.off("update", U));
      }
    } catch (e) { console.warn("[castelo] checkpoint", e) }
    return r } }
try { const F1 = __finale; __finale = function (S, done) { const r = F1.apply(this, arguments);
    try { if (S && !S.level?.endless && S.levelId === "castle") { S.__ckptNext = 1; const st = S.state; S.state = "playing"; S.requestSave?.(0); S.time.delayedCall(50, () => { S.state === "playing" && st !== "playing" && (S.state = st) }) } } catch (e) {}
    return r } } catch (e) {}
/* p216.302 — o último save também fica DEPOIS da escolha do final. Escolheu (selar, libertar ou enfrentar a Guardiã):
   o jogo salva ali mesmo e guarda a escolha (depthgate:finChoice:<slot>, presa à semente da campanha). Morrer na luta
   com a Elyndra e voltar ao último save leva direto ao que foi escolhido, sem repetir a conversa do Rei e da Elyndra
   nem a pergunta. Quem escolhe enfrentar a Guardiã entra na luta com a vida cheia. A marca some quando o desfecho termina. */
function __fcKey(S) { return "depthgate:finChoice:" + (S?.game?.registry?.get("save:slot") ?? 1) }
function __fcGet(S) { try { const v = localStorage.getItem(__fcKey(S)) || "", i = v.indexOf("|"); if (i < 0) return null;
    return v.slice(0, i) === String(S.game.registry.get("campaign:seed") ?? "") ? v.slice(i + 1) : null } catch (e) { return null } }
function __fcSet(S, c) { try { c ? localStorage.setItem(__fcKey(S), String(S.game.registry.get("campaign:seed") ?? "") + "|" + c) : localStorage.removeItem(__fcKey(S)) } catch (e) {} }
try { const CH0 = __choice; __choice = function (ui, S, cb) {
    if (S?.__finSkip) { const c = S.__finSkip; S.__finSkip = 0; S.time.delayedCall(80, () => S.scene.isActive() && cb(c)); return }
    return CH0.call(this, ui, S, function (c) {
      try { if (S && !S.level?.endless && S.levelId === "castle") { __fcSet(S, c); c === "fight" && S.player && !S.player.dead && (S.player.hp = S.player.maxHp);
          S.__ckptNext = 1; const st = S.state; S.state = "playing"; S.requestSave?.(0);
          S.time.delayedCall(60, () => { S.state === "playing" && st !== "playing" && (S.state = st) }) } } catch (e) { console.warn("[final] save da escolha", e) }
      return cb.apply(this, arguments) }) } } catch (e) { console.warn("[final] escolha", e) }
try { const D0 = __dlg; __dlg = function (S, list, done) {
    if (S?.__finSkip && /estou livre/.test(String(list?.[0]?.text || ""))) { S.time.delayedCall(60, () => S.scene.isActive() && done && done()); return }
    return D0.apply(this, arguments) } } catch (e) {}
try { const F2 = __finale; __finale = function (S, done) {
    try { if (S && !S.__finaleOn && !S.level?.endless && S.levelId === "castle") { const c = __fcGet(S); if (c && __finPend(S)) S.__finSkip = c } } catch (e) {}
    return F2.call(this, S, function () { try { __fcSet(S, null) } catch (e) {} return done && done.apply(this, arguments) }) } } catch (e) {}
{ const C2 = Sd.prototype.create; Sd.prototype.create = function () { const r = C2.apply(this, arguments); const S = this;
    try { if (S.levelId === "castle" && !S.level?.endless && S.level?.floorId === "f0" && __fcGet(S) && __finPend(S)) {
        /* com a escolha já feita, o herói tem de voltar dentro da Sala do Trono (o andar às vezes o reposiciona depois) */
        const fix = () => { if (!S.sys?.isActive?.() || !S.player || S.player.dead) return; const br = S.roomManager?.byId?.get?.("t-trono"); if (!br) return;
          if (S.roomManager.activeRoom === br) return; const cp = S.__ckptPos, c = br.centerPx(), x = Number.isFinite(cp?.x) ? cp.x : c.x, y = Number.isFinite(cp?.y) ? cp.y : c.y + 60;
          S.player.setPosition(x, y); S.player.body?.reset?.(x, y); try { S.roomManager.enterRoom?.(br) } catch (e) {} };
        [1300, 2200, 3500].forEach(t => setTimeout(fix, t)) } } catch (e) {}
    return r } }

/* p216.294 — menu principal: os botões de um painel já fechado (texto destruído) continuavam na lista e o "refresh"
   quebrava ao recolorir ("Cannot read properties of null (reading 'drawImage'/'glTexture')"). */
try { const R0 = $o.prototype.refreshSubButtons; $o.prototype.refreshSubButtons = function () {
    if (Array.isArray(this.subButtons)) this.subButtons = this.subButtons.filter(b => b?.t?.scene && b.t.active !== !1);
    return R0.apply(this, arguments) } } catch (e) {}

/* p216.297 — sala "Resista à horda" (SURVIVE) com menos inimigos. Antes: 22–32 s, uma onda a cada 6 s de
   2 + profundidade/3 inimigos, sem limite (até ~20 inimigos somados aos da sala). Agora: 20–28 s, uma onda a cada
   8 s de 1 + profundidade/4 inimigos (máx. 3) e a onda só vem se houver menos de 5 inimigos vivos. */
try { const CA0 = __cdActivate; __cdActivate = function (sc, r) {
    const t = r?.def?.cdObj; if (t !== "SURVIVE" || r.cdDone) return CA0.apply(this, arguments);
    r.cdProg = 0; const P = sc.__cdP, dp = P?.depth ?? 1, D = Math.min(r.def.cdDur || 25, 20 + Math.min(8, Math.round(dp * 1.5))),
      n = Math.min(3, 1 + Math.floor(dp / 4)), CAP = 5;
    r.cdUntil = sc.time.now + D * 1e3; let k = 0;
    r.cdTimer = sc.time.addEvent({ delay: 1e3, loop: !0, callback: () => { if (r.cdDone || !sc.scene.isActive()) return; k++;
      const left = Math.ceil((r.cdUntil - sc.time.now) / 1e3);
      if (left <= 0) return __cdObjDone(sc, r);
      if (k % 8 === 0 && left > 4) { const vivos = sc.aliveEnemies?.() ?? 0; vivos < CAP && __cdWave(sc, r, Math.min(n, CAP - vivos)) } } }) };
  window.__dbgTab && (window.__dbgTab.cdA = __cdActivate) } catch (e) { console.warn("[horda]", e) }
