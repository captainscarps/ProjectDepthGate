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
{ const C0 = Fl.prototype.create; Fl.prototype.create = function () { const r = C0.apply(this, arguments); try {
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

/* ══ p216.168: Tobias, o pescador da Doca — começa a missão do navio do Capitão Scarps ══════════════════════════
   Arte provisória (um senhor de barba dos aldeões já usados no jogo) até o PixelLab. Fala n1_doca + n2_portal
   (vozes já gravadas) e leva o herói ao navio. Ao fechar a fenda o herói volta ao Refúgio e o Tobias fecha a
   história (n8_volta, sem a linha do traje de corsário, que ainda não existe). Só na campanha: o navio usa o
   herói e o espaço da campanha. Estado: q_navio (1 = a caminho, 2 = navio salvo, 3 = conversa final feita). */
function __tbRows(H, scene, skip) {
  const L = (typeof NV_L !== "undefined" && NV_L?.scenes?.[scene]) || [], cls = String(H.game.registry.get("hub:classId") || H.classDef?.id || "WARRIOR");
  const nm = (w) => { try { return __L3(...(NV_L.speakers[w]?.name || [w.toUpperCase(), w.toUpperCase(), w.toUpperCase()])) } catch (e) { return w.toUpperCase() } };
  return L.filter((r, i) => !(skip || []).includes(i)).map(([w, pt, en, es]) => {
    const t = __L3(pt, en, es);
    if (w === "hero") return { name: String((typeof __HN !== "undefined" && __HN[cls]) || cls).toUpperCase(), por: "hero-" + cls.toLowerCase(), t };
    if (w === "guardia") return { name: typeof __GN !== "undefined" ? __GN : "GUARDIÃ", por: "guardia", t };
    return { name: nm(w), por: "__none", t };
  });
}
function __tbKey(H) { try { return __stKey(H) } catch (e) { return null } }
function __tbSt(H) { try { const o = JSON.parse(localStorage.getItem(__tbKey(H)) || "{}"); return o.q_navio || 0 } catch (e) { return 0 } }
function __tbSet(key, v) { try { const o = JSON.parse(localStorage.getItem(key) || "{}"); o.q_navio = v; localStorage.setItem(key, JSON.stringify(o)) } catch (e) {} }
function __tobias(H) {
  const M = H.M, R = M?.dockRect; if (!R || H.__tb || !H.fromForest) return; H.__tb = 1;
  const FO = M.feetOff || 0, X = R[0] + 215, Y = R[1] + 128 - FO - 10;
  const put = () => {
    if (!H.scene.isActive() || !H.textures.exists("vkv-bram")) return;
    const A = H.anims; A.exists("tb-idle") || A.create({ key: "tb-idle", frames: A.generateFrameNumbers("vkv-bram", { start: 0, end: 6 }), frameRate: 6, repeat: -1 });
    const s = H.add.sprite(X, Y, "vkv-bram", 0).setOrigin(.5, .95).setScale(H.__tbScale || .45).setDepth(Y - FO).setTint(0xe6dccb); s.play("tb-idle");
    const sh = H.add.ellipse(X, Y - 2, 18, 5, 0, .3).setDepth(Y - FO - 1);
    const lb = H.add.text(X, Y - 40, "TOBIAS", { ...Le, fontSize: "8px", color: "#f2d9a0", stroke: "#120c08", strokeThickness: 3 }).setOrigin(.5, 1).setScale(.7).setVisible(!1).setDepth(9100); (H.labels ||= []).push(lb);
    const mk = H.add.text(X, Y - 46, "!", { fontFamily: "Georgia, serif", fontStyle: "bold", fontSize: "16px", color: "#ffd24a", stroke: "#1a120c", strokeThickness: 4 }).setOrigin(.5).setDepth(9101);
    H.tweens.add({ targets: mk, y: mk.y - 4, duration: 500, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" });
    const upd = () => { const st = __tbSt(H); mk.setVisible(H.area === "out" && (st === 0 || st === 1 || st === 2)); s.setFlipX(H.playerX < s.x) };
    H.events.on("update", upd); H.events.once("shutdown", () => H.events.off("update", upd));
    H.__tbSpr = s;
    H.inters.push({ area: "out", id: "tobias", x: X, y: Y - 4, r: 28, label: "TOBIAS", desc: __L3("Conversar", "Talk", "Hablar"), act: () => {
      if (H.__hubDlgO) return; const st = __tbSt(H), key = __tbKey(H), cls = String(H.game.registry.get("hub:classId") || "WARRIOR");
      if (st === 2) { H.__hubDlg(__tbRows(H, "n8_volta", [1]), () => { __tbSet(key, 3); let n = 500; try { n = __pqReward(H, 500) } catch (e) {} H.__say?.(X, Y - 60, __L3(`O CAPITÃO SCARPS TE DEU +${n} DE OURO`, `CAPTAIN SCARPS GAVE YOU +${n} GOLD`, `EL CAPITÁN SCARPS TE DIO +${n} DE ORO`), 3200, "#ffd27a") }); return }
      if (st >= 3) { H.__hubDlg([{ name: "TOBIAS", por: "__none", t: __L3("O Scarps passa o dia contando a história do porão pra quem quiser ouvir. Já virou lenda na doca.", "Scarps spends all day telling the hold story to anyone who'll listen. It's a dock legend now.", "Scarps se pasa el día contando la historia de la bodega. Ya es leyenda en el muelle.") }]); return }
      const go = () => { __tbSet(key, 1); H.game.registry.set("nv:key", key);
        const cam = H.cameras.main; cam.fadeOut(500, 0, 0, 0); cam.once("camerafadeoutcomplete", () => window.__navioNow?.(cls)) };
      if (st === 1) { H.__hubDlg([{ name: "TOBIAS", por: "__none", t: __L3("O bote ainda está aí, e o rapaz não para de tremer. A Guardiã disse que te leva quando você estiver pronto.", "The boat's still here, and the lad won't stop shaking. The Guardian says she'll take you when you're ready.", "El bote sigue aquí y el muchacho no deja de temblar. La Guardiana dice que te lleva cuando estés listo.") }, ...__tbRows(H, "n2_portal", [0, 2])], go); return }
      H.__hubDlg([...__tbRows(H, "n1_doca"), ...__tbRows(H, "n2_portal")], go);
    } });
  };
  if (H.textures.exists("vkv-bram")) put();
  else { H.load.spritesheet("vkv-bram", "assets/pixel-art/valdrak/npc/bram.png", { frameWidth: 128, frameHeight: 128 }); H.load.once("complete", put); H.load.start() }
}
{ const I0 = Fl.prototype.__inters; Fl.prototype.__inters = function () { const r = I0.apply(this, arguments); try { __tobias(this) } catch (e) { console.warn("[tobias]", e) } return r } }
/* fim do navio: a fenda fechada, o herói volta ao Refúgio e o Tobias fecha a história */
{ const G0 = __nvGorgonEnd; __nvGorgonEnd = function (S) { const done = S.__nvSt?.go?.done; const r = G0.apply(this, arguments);
    if (!done) { const t0 = { v: 0 }; const u = (tm, dms) => { if (S.__nvSt?.p !== 9 || S.__nvBack) return; t0.v += dms; if (t0.v < 6500) return;
        S.__nvBack = 1; S.events.off("update", u); const key = S.game.registry.get("nv:key"); key && __tbSet(key, 2);
        try { S.transitioning = !0; const sl = S.game.registry.get("save:slot") || 1; S.game.registry.set("hub:classId", S.classDef?.id || "WARRIOR"); S.game.registry.set("hub:fromForest", { slot: sl });
          S.cameras.main.fadeOut(650, 0, 0, 0); S.cameras.main.once("camerafadeoutcomplete", () => { S.scene.stop("UI"); S.scene.start("Hub", { fromForest: !0, slot: sl }) }) } catch (e) { console.warn("[navio] volta", e) } };
      S.events.on("update", u); S.events.once("shutdown", () => S.events.off("update", u)) }
    return r } }
window.__dbgNvEnd = (S) => __nvGorgonEnd(S);   // testes (scripts/qa)
/* a cena Game é reaproveitada: sem isto, depois do navio qualquer fase seguinte ainda se achava "navio" */
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { this.isNavio = !1; this.__nvBack = 0; return C0.apply(this, arguments) } }
