/* ══ Conquistas (p216.307) ══
   24 conquistas (p216.308: + Coração de Pedra e Feito Sob Encomenda; p216.385: + Senhor do Lago Sereno), guardadas no navegador para o jogador inteiro (vale para todos os saves): depthgate:ach.
   Contadores que somam entre saves (heróis que terminaram a campanha, poções usadas, descidas no Infinito):
   depthgate:ach:st. Os códigos (ACH_…) são os mesmos que serão cadastrados na Steam; quando o jogo rodar no app
   de computador, window.__achSteam(id) é chamado a cada conquista.
   Como cada uma é detectada:
   · campanha concluída: registry "campaign:completed" (o jogo grava ao vencer) + o final escolhido (__choice)
   · missões: o próprio Diário (__QLIST: estado "done" de cada missão)
   · colecionáveis: __getCollectedRelics × __CAMPAIGN_RELICS · enigmas: Relicário de cada fase aberto
   · peixes: Diário de Pesca completo · poções: Sd.usePotion e __hbUse2 · nível, equipamento: no jogo
   · Infinito: profundidade da run (endless:run.depth), somando só as descidas novas de cada run
   Aviso na tela (canto de cima) ao desbloquear; lista em CONQUISTAS no menu principal. */
const __ACH = [
  { id: "ACH_CAMPAIGN", g: "c", n: ["Além do Portão", "Beyond the Gate"], d: ["Termine a campanha.", "Finish the campaign."] },
  { id: "ACH_END_SEAL", g: "c", h: 1, n: ["O Ciclo Continua", "The Cycle Endures"], d: ["Sele Aelric de novo e mantenha Valdrak adormecida.", "Seal Aelric again and keep Valdrak asleep."] },
  { id: "ACH_END_BREAK", g: "c", h: 1, n: ["Coroa Sem Correntes", "Crown Without Chains"], d: ["Liberte o Rei de Valdrak.", "Free the King of Valdrak."] },
  { id: "ACH_END_FIGHT", g: "c", h: 1, n: ["Devoradora de Selos", "Devourer of Seals"], d: ["Enfrente Elyndra e vença a Guardiã caída.", "Face Elyndra and defeat the fallen Guardian."] },
  { id: "ACH_HARD", g: "c", n: ["Forjado na Escuridão", "Forged in Darkness"], d: ["Termine a campanha no modo Difícil.", "Finish the campaign on Hard."] },
  { id: "ACH_NINE_FATES", g: "c", n: ["Nove Destinos", "Nine Fates"], d: ["Termine a campanha com cada um dos nove heróis.", "Finish the campaign with each of the nine heroes."] },
  { id: "ACH_ALL_HEROES", g: "c", n: ["A Companhia Completa", "The Full Company"], d: ["Libere todos os heróis.", "Unlock every hero."] },
  { id: "ACH_SIDEQUESTS", g: "q", n: ["Nenhuma Ponta Solta", "No Loose Ends"], d: ["Conclua todas as missões secundárias.", "Complete every side quest."] },
  { id: "ACH_CATS", g: "q", n: ["Patas a Salvo", "Safe Paws"], d: ["Resgate todos os gatos.", "Rescue every cat."] },
  { id: "ACH_KID_ALIVE", g: "q", h: 1, n: ["O Menino Voltou para Casa", "The Boy Came Home"], d: ["Termine a missão do menino perdido com ele vivo.", "Finish the lost boy's quest with him alive."] },
  { id: "ACH_BROKK", g: "q", n: ["O Veio Mais Puro", "The Purest Vein"], d: ["Resgate Brokk nas cavernas.", "Rescue Brokk from the caves."] },
  { id: "ACH_FIRST_BLADE", g: "q", n: ["A Primeira Espada", "The First Blade"], d: ["Resolva o enigma da Primeira Espada.", "Solve the riddle of the First Blade."] },
  { id: "ACH_NUN", g: "q", h: 1, n: ["Fé na Escuridão", "Faith in the Dark"], d: ["Confie na freira.", "Trust the nun."] },
  { id: "ACH_SHIP", g: "q", n: ["Mar Revolto", "Rough Waters"], d: ["Conclua a missão do navio do Capitão Scarps.", "Complete Captain Scarps' ship quest."] },
  { id: "ACH_RELICS", g: "x", n: ["Guardião de Relíquias", "Keeper of Relics"], d: ["Encontre todos os colecionáveis.", "Find every collectible."] },
  { id: "ACH_PUZZLES", g: "x", n: ["Mente Afiada", "Sharp Mind"], d: ["Resolva todos os quebra-cabeças.", "Solve every puzzle."] },
  { id: "ACH_FISH", g: "x", n: ["Mestre Pescador", "Master Angler"], d: ["Complete o Diário de Pesca da doca do Refúgio.", "Complete the Fishing Journal at the Refuge dock."] },
  { id: "ACH_LAKE", g: "x", n: ["Senhor do Lago Sereno", "Lord of Serene Lake"], d: ["Pesque os 16 peixes mágicos do Lago Sereno.", "Catch the 16 magic fish of Serene Lake."] },
  { id: "ACH_POTIONS", g: "x", n: ["Provador de Alquimia", "Alchemy Taster"], d: ["Use cada tipo de poção pelo menos uma vez.", "Use every kind of potion at least once."] },
  { id: "ACH_CAVE_DANGER5", g: "x", n: ["Coração de Pedra", "Heart of Stone"], d: ["Sobreviva até o perigo 5 nas Cavernas Dorf.", "Survive until danger 5 in the Dorf Caves."] },
  { id: "ACH_LEVEL15", g: "p", n: ["Veterano", "Veteran"], d: ["Chegue ao nível 15.", "Reach level 15."] },
  { id: "ACH_LEGENDARY", g: "p", n: ["Lenda Encarnada", "Living Legend"], d: ["Equipe itens lendários em todos os espaços de equipamento.", "Equip legendary items in every equipment slot."] },
  { id: "ACH_FORGE_UNIQUE", g: "p", n: ["Feito Sob Encomenda", "Made to Order"], d: ["Compre uma arma ou armadura única do ferreiro.", "Buy a unique weapon or armor from the blacksmith."] },
  { id: "ACH_ENDLESS300", g: "e", n: ["Abismo Sem Fim", "Endless Abyss"], d: ["Desça 300 andares no Modo Infinito, somando todas as partidas.", "Descend 300 floors in Endless Mode, across all runs."] },
];
const __ACH_POT = ["c", "p", "v", "d", "a"];   // comum, Vida Plus, Invulnerabilidade, Fúria, Arcana
const __achT = (a) => { try { return __L3(a[0], a[1], a[1]) } catch (e) { return a[0] } };
function __achGet() { try { return JSON.parse(localStorage.getItem("depthgate:ach") || "{}") || {} } catch (e) { return {} } }
function __achSt() { let o = {}; try { o = JSON.parse(localStorage.getItem("depthgate:ach:st") || "{}") || {} } catch (e) {} o.heroes ??= []; o.pots ??= []; o.desc ??= 0; return o }
function __achStSet(o) { try { localStorage.setItem("depthgate:ach:st", JSON.stringify(o)) } catch (e) {} }
function __achHas(id) { return !!__achGet()[id] }
function __achUnlock(id) {
  const A = __achGet(); if (A[id]) return !1; const def = __ACH.find(a => a.id === id); if (!def) return !1;
  A[id] = Date.now(); try { localStorage.setItem("depthgate:ach", JSON.stringify(A)) } catch (e) {}
  try { window.__achSteam?.(id) } catch (e) {}
  __achToast(def); return !0;
}
window.__achUnlock = __achUnlock;
/* aviso na tela: entra por cima, fica 4,5 s; vários em fila */
const __achQ = []; let __achBusy = 0;
function __achToast(def) { __achQ.push(def); __achNext() }
function __achNext() {
  if (__achBusy || !__achQ.length) return; __achBusy = 1; const def = __achQ.shift();
  try {
    if (!document.getElementById("ach-css")) { const st = document.createElement("style"); st.id = "ach-css"; st.textContent = `
      .ach-toast{position:fixed;left:50%;top:14px;transform:translate(-50%,-140%);z-index:99999;display:flex;gap:12px;align-items:center;min-width:300px;max-width:min(92vw,460px);
        padding:10px 16px 10px 12px;background:linear-gradient(180deg,#1b140d,#0d0907);border:2px solid #c9a24a;border-radius:10px;box-shadow:0 8px 28px #000c,inset 0 0 18px #c9a24a22;
        font-family:PixelifySans,Georgia,serif;color:#f1e4c6;transition:transform .45s cubic-bezier(.2,1.4,.4,1);pointer-events:none}
      .ach-toast.on{transform:translate(-50%,0)} .ach-ic{width:42px;height:42px;flex:0 0 42px;border-radius:8px;display:grid;place-items:center;font-size:24px;
        background:radial-gradient(circle,#5a3c12,#1a1006);border:1px solid #e9c46a;box-shadow:0 0 14px #e9c46a66}
      .ach-k{font-size:11px;letter-spacing:.14em;color:#e9c46a} .ach-n{font-size:17px;font-weight:bold;margin:1px 0} .ach-d{font-size:12px;color:#c8b896}` ; document.head.appendChild(st) }
    const el = document.createElement("div"); el.className = "ach-toast";
    el.innerHTML = `<div class="ach-ic"><img src="assets/pixel-art/ui/icon-trofeu.png" alt="" style="width:24px;height:24px;image-rendering:pixelated"></div><div><div class="ach-k">${__achT(["CONQUISTA DESBLOQUEADA", "ACHIEVEMENT UNLOCKED"])}</div><div class="ach-n"></div><div class="ach-d"></div></div>`;
    el.querySelector(".ach-n").textContent = __achT(def.n); el.querySelector(".ach-d").textContent = __achT(def.d);
    document.body.appendChild(el); requestAnimationFrame(() => requestAnimationFrame(() => el.classList.add("on")));
    try { window.__DED_GAME?.audioEngine?.sfx?.("sfx-level-up") } catch (e) {}
    setTimeout(() => { el.classList.remove("on"); setTimeout(() => { el.remove(); __achBusy = 0; __achNext() }, 500) }, 4500);
  } catch (e) { __achBusy = 0 }
}
/* ── conferências ── */
function __achSlot(S) { try { return S.game.registry.get("save:slot") ?? 1 } catch (e) { return 1 } }
function __achCamp(S) { try { return S.game.registry.get("mode") === "campaign" && !S.level?.endless } catch (e) { return !1 } }
function __achQuests(S) {
  if (typeof __QLIST === "undefined") return;
  const st = id => { try { return __QLIST.find(q => q.id === id)?.st(S) || null } catch (e) { return null } };
  const done = id => st(id)?.[0] === "done";
  done("gatos") && __achUnlock("ACH_CATS");
  done("navio") && __achUnlock("ACH_SHIP");
  done("espada") && __achUnlock("ACH_FIRST_BLADE");
  try { (window.__apzGet?.(S) || {}).s === 3 && __achUnlock("ACH_BROKK") } catch (e) {}
  try { __Q.get(S, "ck") === 3 && __achUnlock("ACH_KID_ALIVE") } catch (e) {}       // o menino voltou para casa vivo
  try { __Q.get(S, "bp") === 9 && __achUnlock("ACH_NUN") } catch (e) {}            // confiou na freira (o bispo se revelou)
  // todas as missões: as que valem para este herói (Laço dos Irmãos só Samurai/Arqueiro; Último Pajé só a Xamã)
  try { const cls = S.classDef?.id || ""; const L = __QLIST.filter(q => !(q.id === "irmaos" && !(cls === "BERSERKER" || cls === "ARCHER")) && !(q.id === "paje" && cls !== "SHAMAN"));
    L.length && L.every(q => done(q.id)) && __achUnlock("ACH_SIDEQUESTS") } catch (e) {}
}
function __achWorld(S) {
  try { if (typeof __getCollectedRelics === "function" && typeof __CAMPAIGN_RELICS !== "undefined") { const C = __getCollectedRelics() || {};
      __CAMPAIGN_RELICS.length && __CAMPAIGN_RELICS.every(r => C[r.id]) && __achUnlock("ACH_RELICS") } } catch (e) {}
  try { const sl = __achSlot(S), ok = k => { try { return !!JSON.parse(localStorage.getItem(k) || "{}").relic } catch (e) { return !1 } };
    ["temple", "catacombs", "ruins", "fortress", "bosque", "rio", "morta", "vulcao"].every(l => ok(`depthgate:pz:${l}:${sl}`)) && ok("depthgate:gspz:" + sl) && __achUnlock("ACH_PUZZLES") } catch (e) {}
  try { if (typeof __PZ_SPECIES !== "undefined") for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (!/^depthgate:pesca:/.test(k)) continue;
      const f = (JSON.parse(localStorage.getItem(k) || "{}") || {}).f || {}; if (__PZ_SPECIES.every(s => f[s[0]])) { __achUnlock("ACH_FISH"); break } } } catch (e) {}
  try { const o = __achSt(); __ACH_POT.every(p => o.pots.includes(p)) && __achUnlock("ACH_POTIONS") } catch (e) {}
  try { typeof fe !== "undefined" && typeof Ki === "function" && fe.every(c => Ki(c)) && __achUnlock("ACH_ALL_HEROES") } catch (e) {}
  try { const o = __achSt(), W = (typeof qn === "function" ? qn().completedWith : null) || {};
    typeof fe !== "undefined" && fe.every(c => W[c] || o.heroes.includes(c)) && __achUnlock("ACH_NINE_FATES") } catch (e) {}
}
function __achHero(S) {
  try { (S.stats?.level ?? 0) >= 15 && __achUnlock("ACH_LEVEL15") } catch (e) {}
  try { const E = S.inventory?.equipment; if (E) { const top = it => it && /^(LEGENDARY|RELIC|UNIQUE)$/.test(String(it.rarity || "").toUpperCase());
      const req = Object.keys(E).filter(k => k !== "offhand");
      req.length && req.every(k => top(E[k])) && (!E.offhand || top(E.offhand)) && __achUnlock("ACH_LEGENDARY") } } catch (e) {}
}
/* p216.308: peça única do ferreiro (armaduras da forja, Arsenal, Encomendas…) na mochila ou equipada — o Martelo
   Rúnico do Brokk não conta (é recompensa de missão, não compra) · perigo 5 das Cavernas Dorf com o herói vivo */
function __achForge(S) {
  try { const I = S.inventory; if (!I) return; const all = [...Object.values(I.equipment || {}), ...(I.items || [])].filter(Boolean);
    all.some(it => it.id !== "unique_forge_brokk" && (typeof Xt !== "undefined" && Xt[it.id]?.uniqueForge)) && __achUnlock("ACH_FORGE_UNIQUE") } catch (e) {}
  try { (S.__dorfDanger | 0) >= 4 && S.player && !S.player.dead && __achUnlock("ACH_CAVE_DANGER5") } catch (e) {}
}
function __achCampaign(S) {
  try { if (!S.game.registry.get("campaign:completed")) return; __achUnlock("ACH_CAMPAIGN");
    const sl = __achSlot(S), end = localStorage.getItem("depthgate:ach:end:" + sl);
    end && __achUnlock({ seal: "ACH_END_SEAL", break: "ACH_END_BREAK", fight: "ACH_END_FIGHT" }[end]);
    S.game.registry.get("campaign:difficulty") === "hard" && __achUnlock("ACH_HARD");
    const c = S.classDef?.id; if (c) { const o = __achSt(); o.heroes.includes(c) || (o.heroes.push(c), __achStSet(o)) } } catch (e) {}
}
function __achEndless(S) {
  try { const r = S.game.registry.get("endless:run"); if (!r || !r.startTime) return; const d = r.depth | 0, o = __achSt();
    if (o.runT === r.startTime) { if (d > (o.runD | 0)) { o.desc += d - (o.runD | 0); o.runD = d; __achStSet(o) } }
    else { o.runT = r.startTime; o.runD = d; __achStSet(o) }
    o.desc >= 300 && __achUnlock("ACH_ENDLESS300") } catch (e) {}
}
/* o final escolhido fica guardado por save (o desbloqueio vem quando a campanha é dada como concluída) */
try { const CH = __choice; __choice = function (ui, S, cb) { return CH.call(this, ui, S, function (c) {
    try { localStorage.setItem("depthgate:ach:end:" + __achSlot(S), String(c)) } catch (e) {} return cb.apply(this, arguments) }) } } catch (e) { console.warn("[conquistas] final", e) }
/* poções: a comum (Q) e as da Herborista */
{ const UP = Sd.prototype.usePotion; Sd.prototype.usePotion = function () { const c0 = this.potionCooldown || 0, r = UP.apply(this, arguments);
    try { (this.potionCooldown || 0) > c0 && __achPot("c") } catch (e) {} return r } }
try { const HU = __hbUse2; __hbUse2 = function (S) { let b = null; try { b = { ...__hbGet(S) } } catch (e) {} const r = HU.apply(this, arguments);
    try { if (b) { const a = __hbGet(S); for (const k of ["p", "v", "d", "a", "c"]) if ((a[k] | 0) < (b[k] | 0)) __achPot(k) } } catch (e) {} return r } } catch (e) {}
function __achPot(k) { const o = __achSt(); if (!o.pots.includes(k)) { o.pots.push(k); __achStSet(o) } }
/* conferência a cada 2 s, na cena que estiver ativa */
setInterval(() => {
  try { const g = window.__DED_GAME; if (!g) return;
    const S = ["Game", "Hub"].map(k => g.scene.getScene(k)).find(s => s?.sys?.isActive?.());
    if (S) {
      if (S.game.registry.get("mode") === "endless" || S.level?.endless) S.scene.key === "Game" && __achEndless(S);
      else if (__achCamp(S) || S.scene.key === "Hub") { __achQuests(S); __achCampaign(S) }
      S.scene.key === "Game" && __achHero(S);
      __achForge(S);
      __achWorld(S);
    } else __achWorld({ game: g });
  } catch (e) {}
}, 2000);
/* ── lista de conquistas (menu principal → CONQUISTAS) ── */
window.__achOpen = function () {
  if (document.getElementById("ach-list")) return;
  const g = window.__DED_GAME, M = g?.scene?.getScene("MainMenu"), wasOn = M?.sys?.isActive?.();
  try { wasOn && M.scene.pause() } catch (e) {}
  const A = __achGet(), n = __ACH.filter(a => A[a.id]).length, st = __achSt();
  const box = document.createElement("div"); box.id = "ach-list";
  box.style.cssText = "position:fixed;inset:0;z-index:99998;background:#050403e6;display:flex;align-items:center;justify-content:center;font-family:PixelifySans,Georgia,serif";
  const G = { c: ["CAMPANHA", "CAMPAIGN"], q: ["MISSÕES E PERSONAGENS", "QUESTS AND CHARACTERS"], x: ["EXPLORAÇÃO E COLEÇÃO", "EXPLORATION AND COLLECTION"], p: ["PROGRESSO DO HERÓI", "HERO PROGRESS"], e: ["MODO INFINITO", "ENDLESS MODE"] };
  let rows = "", last = "";
  for (const a of __ACH) {
    if (a.g !== last) { last = a.g; rows += `<div style="margin:14px 0 6px;color:#e9c46a;font-size:12px;letter-spacing:.16em">${__achT(G[a.g])}</div>` }
    const got = !!A[a.id], hid = a.h && !got;
    let extra = "";
    if (!got && a.id === "ACH_ENDLESS300") extra = ` · ${Math.min(300, st.desc | 0)}/300`;
    if (!got && a.id === "ACH_POTIONS") extra = ` · ${st.pots.length}/${__ACH_POT.length}`;
    rows += `<div style="display:flex;gap:12px;align-items:center;padding:8px 10px;margin:4px 0;border-radius:8px;background:${got ? "#2a1e0e" : "#141010"};border:1px solid ${got ? "#c9a24a" : "#3a2e24"};opacity:${got ? 1 : .72}">
      <div style="width:34px;height:34px;flex:0 0 34px;border-radius:7px;display:grid;place-items:center;font-size:19px;background:${got ? "radial-gradient(circle,#5a3c12,#1a1006)" : "#0b0908"};border:1px solid ${got ? "#e9c46a" : "#2a221c"};filter:${got ? "none" : "grayscale(1)"}">${hid ? '<img src="assets/pixel-art/ui/icon-cadeado.png" alt="" style="width:22px;height:22px;image-rendering:pixelated">' : '<img src="assets/pixel-art/ui/icon-trofeu.png" alt="" style="width:24px;height:24px;image-rendering:pixelated">'}</div>
      <div style="flex:1"><div style="font-size:15px;color:${got ? "#f6e7c4" : "#b9ab90"}">${hid ? __achT(["Conquista oculta", "Hidden achievement"]) : __achT(a.n)}</div>
      <div style="font-size:12px;color:#9e9078">${hid ? __achT(["Continue jogando para descobrir.", "Keep playing to find out."]) : __achT(a.d) + extra}</div></div>
      ${got ? `<div style="font-size:11px;color:#c9a24a">${new Date(A[a.id]).toLocaleDateString()}</div>` : ""}</div>`;
  }
  box.innerHTML = `<div style="width:min(94vw,640px);max-height:88vh;display:flex;flex-direction:column;background:linear-gradient(180deg,#1b140d,#0d0907);border:2px solid #c9a24a;border-radius:12px;box-shadow:0 10px 40px #000">
    <div style="padding:14px 18px 8px;text-align:center"><div style="color:#ffd24a;font-size:20px;letter-spacing:.12em">✦ ${__achT(["CONQUISTAS", "ACHIEVEMENTS"])} ✦</div>
    <div style="color:#c8b896;font-size:13px;margin-top:4px">${n} / ${__ACH.length} ${__achT(["desbloqueadas", "unlocked"])}</div>
    <div style="height:6px;margin:8px auto 0;width:70%;background:#2a221c;border-radius:4px;overflow:hidden"><div style="height:100%;width:${Math.round(n / __ACH.length * 100)}%;background:linear-gradient(90deg,#8a5a14,#e9c46a)"></div></div></div>
    <div id="ach-scroll" style="overflow:auto;padding:0 16px 8px;color:#f1e4c6">${rows}</div>
    <div style="padding:10px;text-align:center;border-top:1px solid #3a2e24"><button id="ach-x" style="font-family:inherit;font-size:14px;color:#1a1006;background:#e9c46a;border:0;border-radius:6px;padding:7px 22px;cursor:pointer">${__achT(["VOLTAR", "BACK"])}</button></div></div>`;
  document.body.appendChild(box);
  const sc = box.querySelector("#ach-scroll");
  let alive = !0, pv = {};
  const close = () => { if (!alive) return; alive = !1; box.remove(); window.removeEventListener("keydown", kd, !0); try { wasOn && M.scene.resume() } catch (e) {} };
  const t0 = performance.now();   // a tecla que abriu a lista não pode fechá-la
  const kd = e => { if (performance.now() - t0 < 300) { e.stopPropagation(); return } if (["Escape", "Backspace", "Enter", " "].includes(e.key)) { e.preventDefault(); e.stopPropagation(); close() }
    else if (e.key === "ArrowDown" || e.key === "s") { sc.scrollTop += 60; e.preventDefault(); e.stopPropagation() } else if (e.key === "ArrowUp" || e.key === "w") { sc.scrollTop -= 60; e.preventDefault(); e.stopPropagation() } };
  window.addEventListener("keydown", kd, !0); box.querySelector("#ach-x").onclick = close;
  box.addEventListener("click", e => { e.target === box && close() });
  const pad = () => { if (!alive) return; try { const p = [...(navigator.getGamepads?.() || [])].find(Boolean);
      if (p) { const b = i => !!p.buttons[i]?.pressed, ay = p.axes[1] || 0;
        if ((b(1) && !pv[1]) || (b(0) && !pv[0])) return close();
        if (b(13) || ay > .5) sc.scrollTop += 9; if (b(12) || ay < -.5) sc.scrollTop -= 9;
        pv = { 0: b(0), 1: b(1) } } } catch (e) {} requestAnimationFrame(pad) };
  setTimeout(() => { try { const p = [...(navigator.getGamepads?.() || [])].find(Boolean); pv = { 0: !!p?.buttons[0]?.pressed, 1: !!p?.buttons[1]?.pressed } } catch (e) {} pad() }, 50);
};
