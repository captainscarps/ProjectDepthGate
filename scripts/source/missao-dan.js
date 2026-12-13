/* ══ p216.335: Missão do Engenheiro — salvar o Dan na Cidade das Engrenagens ════════════════════════════════════════
   • Depois do 3º cristal (ou na próxima volta à floresta, em saves que já passaram disso) a Guardiã chama o herói:
     Dan, o engenheiro do castelo, voltou para a terra dele para fechar um portal e não voltou.
   • Enquanto a missão está aberta (q_dan = 1) os portais do Coração da Floresta ficam adormecidos; o portal aberto
     fica na praia do Refúgio, à esquerda, e leva à Cidade das Engrenagens (com o save da campanha).
   • Dan está preso por correntes da fenda no Salão da Fornalha; ao vencer o Golem de Ferro ele é solto, conversa
     com o herói e fica liberado no modo Infinito (window.__danLiberar, herois-infinito.js). q_dan = 2.
   • Na volta à floresta a Guardiã agradece e os portais despertam de novo. */
const __DQ = {
  get: S => { try { return __Q.get(S, "dan", 0) } catch (e) { return 0 } },
  set: (S, v) => { try { __Q.set(S, "dan", v) } catch (e) {} },
  camp: S => S?.game?.registry?.get("mode") === "campaign" && !S.level?.endless && !S.isEndless,
};
const __DL = (pt, en, es) => (typeof __L3 === "function" ? __L3(pt, en, es) : pt);
const __DG = (t, e = "talk") => ({ who: "guardia", expr: e, name: __GN, text: t });
const __DD = (t, e = "talk") => ({ name: "DAN", expr: e, text: t });
const __dSay = (S, L, done) => { try { (S.__guard ? __gSay : __dlg)(S, L, done) } catch (e) { done?.() } };

/* ── Coração da Floresta: a Guardiã chama, e os portais adormecem até o Dan voltar ── */
function __dnRingLock(S) {
  for (const p of S.__hubPortals || []) {
    if (p.__level === "__refugio" || p.__danLock) continue;
    p.__danLock = 1; p.__danLbl = p.__label;
    p.setAlpha?.(.35); p.__glow?.setVisible?.(!1); p.__ov?.setVisible?.(!1);
    p.__label = () => __DL("Portal adormecido — vá ao Refúgio ajudar o Dan", "Dormant portal — go to the Refuge and help Dan", "Portal dormido — ve al Refugio a ayudar a Dan");
  }
}
function __dnCall(S) {
  __dSay(S, [
    __DG("Herói, espere. Antes dos selos, preciso de você para outra coisa.", "calm"),
    __DG("Dan, o engenheiro do castelo, voltou para a terra dele para fechar um portal que se abriu por lá. Já devia ter voltado.", "sadness"),
    __DG("Algo o segurou. Sinto uma fenda aberta ao lado da dele, e ela está puxando a força dos meus portais.", "talk"),
    __DG("Vá ao Refúgio. Na praia, à esquerda, deixei um portal aberto para a terra dele. Os portais da floresta vão dormir até vocês voltarem.", "talk"),
  ], () => { __DQ.set(S, 1); __dnRingLock(S); S.requestSave?.(50);
    S.game.events.emit("ui:banner", __DL("MISSÃO: SALVE O ENGENHEIRO — PORTAL NA PRAIA DO REFÚGIO", "QUEST: SAVE THE ENGINEER — PORTAL ON THE REFUGE BEACH", "MISIÓN: SALVA AL INGENIERO — PORTAL EN LA PLAYA DEL REFUGIO"), "#ffcf7a") });
}
{const C0 = Sd.prototype.create; Sd.prototype.create = function (...a) { const r = C0.apply(this, a);
  try { const S = this;
    if (__DQ.camp(S) && S.levelId === "forest") {
      let tries = 0;
      const ev = S.time.addEvent({ delay: 300, loop: !0, callback: () => {
        if (!S.__hubPortals) { if (++tries > 40) ev.remove(); return }
        ev.remove(); const st = __DQ.get(S);
        if (st === 1) __dnRingLock(S);
        else if (st === 0 && __Q.n(S) >= 3) S.time.delayedCall(1800, () => { if (S.scene.isActive() && __DQ.get(S) === 0 && !S.__dnCalling) { S.__dnCalling = 1; __dnCall(S) } });
      } });
    }
  } catch (e) { console.warn("[missão dan]", e) }
  return r }}
try { const E0 = __hubEnter; __hubEnter = function (S, p) {
  if (p?.__danLock) { S.effects?.floatText?.(p.x, p.y - 40, __DL("Adormecido — o Dan precisa de você (praia do Refúgio)", "Dormant — Dan needs you (Refuge beach)", "Dormido — Dan te necesita (playa del Refugio)"), "#ffcf7a"); return }
  return E0.apply(this, arguments) } } catch (e) {}
try { const T0 = __guardianTalk; __guardianTalk = function (S) {
  try { if (__DQ.camp(S) && !S.__guard?.intro && __DQ.get(S) === 1) { __gSay(S, [__DG("O portal para a terra do Dan está na praia do Refúgio, à esquerda. Os outros só despertam quando ele estiver a salvo.", "calm")]); return } } catch (e) {}
  return T0.apply(this, arguments) } } catch (e) {}
try { const R0 = __hubReturnTalk; __hubReturnTalk = function (S, from) {
  if (from === "engrenagem") { if (!S.__guard || S.__guard.intro) return;
    __gSay(S, [__DG("Você o trouxe de volta… Dan sempre foi teimoso.", "smile"), __DG("A fenda da terra dele se fechou, e os portais da floresta despertaram de novo. Agora, de volta aos selos.", "talk")]); return }
  return R0.apply(this, arguments) } } catch (e) {}

/* ── Refúgio: portal aberto na praia, à esquerda ── */
const __DN_PX = 118, __DN_PY = 812;
{const I0 = Fl.prototype.__inters; Fl.prototype.__inters = function () {
  const r = I0.apply(this, arguments);
  try { if (this.fromForest && __DQ.get(this) === 1) __dnBeachPortal(this) } catch (e) { console.warn("[missão dan: portal]", e) }
  return r }}
function __dnBeachPortal(H) {
  const x = __DN_PX, y = __DN_PY, ADD = j.BlendModes.ADD, A = H.anims;
  if (!H.textures.exists("hub-portal")) return;
  A.exists("cave-portal-w") || A.create({ key: "cave-portal-w", frames: A.generateFrameNumbers("hub-portal", { start: 0, end: 8 }), frameRate: 11, repeat: -1 });
  H.add.ellipse(x, y - 1, 36, 10, 0, .34).setDepth(y - .3);
  const p1 = H.add.sprite(x, y, "hub-portal", 0).setOrigin(.5, 1).setDepth(y - .1).setTint(0xffb860).play("cave-portal-w");
  const p2 = H.add.sprite(x, y, "hub-portal", 0).setOrigin(.5, 1).setDepth(y - .05).setTint(0x9a5cff).setBlendMode(ADD).setAlpha(.45).play("cave-portal-w");
  H.tweens.add({ targets: p2, alpha: .8, duration: 900, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" });
  H.__glow?.(x, y - 34, .55, 0xffa040, .34, 1000);
  // engrenagens de latão girando em volta (a terra do Dan do outro lado)
  const g = H.add.graphics().setDepth(y + .2);
  const gear = (cx, cy, rr, n, rot) => { g.fillStyle(0xc98a3a, 1); g.beginPath();
    for (let i = 0; i < n * 2; i++) { const a = rot + i * Math.PI / n, R = i % 2 ? rr : rr + 3; g.lineTo(cx + Math.cos(a) * R, cy + Math.sin(a) * R) }
    g.closePath(); g.fillPath(); g.fillStyle(0x5a3416, 1); g.fillCircle(cx, cy, rr * .38) };
  let t = 0; H.time.addEvent({ delay: 60, loop: !0, callback: () => { t += .08; g.clear(); gear(x - 26, y - 10, 6, 8, t); gear(x + 26, y - 12, 5, 7, -t * 1.2) } });
  const sp = H.time.addEvent({ delay: 180, loop: !0, callback: () => {
    const q = H.add.rectangle(x + (Math.random() - .5) * 30, y - 20 - Math.random() * 40, 2, 2, Math.random() < .5 ? 0xd8a0ff : 0xffd080).setBlendMode(ADD).setDepth(y + 1);
    H.tweens.add({ targets: q, y: q.y - 24, alpha: 0, duration: 900, onComplete: () => q.destroy() }) } });
  H.events.once("shutdown", () => sp.remove());
  const lab = H.add.text(x, y - 86, __DL("TERRA DO DAN", "DAN'S HOMELAND", "TIERRA DE DAN"), { fontFamily: "'Courier New', monospace", fontSize: "8px", fontStyle: "bold", color: "#ffcf7a", stroke: "#1a0e06", strokeThickness: 3 }).setOrigin(.5).setDepth(9e3);
  H.inters.push({ area: "out", id: "dan_portal", x, y: y - 8, ay: y + 6, r: 38, tap: 44, label: __DL("TERRA DO DAN", "DAN'S HOMELAND", "TIERRA DE DAN"),
    desc: __DL("Cidade das Engrenagens — salvar o engenheiro", "City of Gears — save the engineer", "Ciudad de los Engranajes — salvar al ingeniero"), act: () => __dnEnter(H) });
}
function __dnEnter(H) {
  if (H.__busy) return; H.__busy = !0;
  const sl = H.retSlot || H.game.registry.get("save:slot") || 1;
  H.game.audioEngine?.stinger?.("portal") || H.game.audioEngine?.sfx?.("portal");
  try { H.__hubSave?.() } catch (e) {}
  const SP = H.scene, st = SP.start;
  SP.start = function (k, d) { SP.start = st; if (k === "Game") { try { H.scene.stop("HubUI") } catch (e) {} d = { ...d, levelId: "engrenagem" } } return st.call(SP, k, d) };
  try { $o.prototype.continueGame.call(H, sl) } catch (e) { SP.start = st; H.__busy = !1; console.warn("[missão dan]", e) }
  H.time.delayedCall(2500, () => { if (SP.start !== st) { SP.start = st; H.__busy = !1 } });
}

/* ── Cidade das Engrenagens: Dan preso na fornalha, solto ao vencer o Golem ── */
const __DN_SPOT = [26.5 * 32, 12.4 * 32];
function __dnNeed(S, cb) {
  if (S.textures.exists("mk4b-dan")) return cb();
  try { const d = __HDEF.get("mk4b-dan"), L = S.load; if (!d) return cb(); __hBypass++;
    try { L.spritesheet("mk4b-dan", d.url, d.cfg) } finally { __hBypass-- }
    L.once("complete", () => S.scene.isActive() && cb()); L.start() } catch (e) { cb() }
}
function __dnNpc(S) {
  if (!S.textures.exists("mk4b-dan")) return null;
  try { __hiAnims(S, "mk4b-dan", "dan") } catch (e) {}
  const [x, y] = __DN_SPOT, sc = S.player?.scaleX || .5;
  const d = S.add.sprite(x, y, "mk4b-dan", 0).setOrigin(.5, .82).setScale(sc).setDepth(y).setFlipX(!0);
  S.anims.exists("mk4b-dan-idle") && d.play("mk4b-dan-idle");
  const sh = S.add.ellipse(x, y + 4, 18, 6, 0, .3).setDepth(y - 1);
  // correntes roxas da fenda presas nas paredes
  const g = S.add.graphics().setDepth(y + 1), pins = [[x - 30, y - 30], [x + 22, y - 34], [x - 26, y + 8], [x + 24, y + 6]];
  const glow = S.add.image(x, y - 14, "light").setBlendMode(j.BlendModes.ADD).setTint(0x9a5cff).setScale(.35).setAlpha(.45).setDepth(y + 2);
  S.tweens.add({ targets: glow, alpha: .2, duration: 800, yoyo: !0, repeat: -1 });
  let t = 0; const ev = S.time.addEvent({ delay: 70, loop: !0, callback: () => { t += .15; g.clear();
    for (const [px_, py_] of pins) { g.lineStyle(2.2, 0x4a2280, 1); g.lineBetween(px_, py_, x, y - 14); g.lineStyle(1, 0xc89aff, .55 + .35 * Math.sin(t + px_)); g.lineBetween(px_, py_, x, y - 14);
      g.fillStyle(0x2a1a30, 1); g.fillRect(px_ - 2, py_ - 2, 4, 4) } } });
  return { d, sh, g, glow, ev, x, y };
}
function __dnFree(S, N) {
  if (!N || N.freed) return; N.freed = 1;
  N.ev.remove(); N.g.clear();
  S.effects?.burstTinted?.(N.x, N.y - 14, 0x9a5cff, 26); S.effects?.shockwaveRing?.(N.x, N.y - 6, 50); S.cameraSys?.shake?.(.004, 200);
  S.tweens.add({ targets: N.glow, alpha: 0, duration: 500, onComplete: () => N.glow.destroy() });
  const P = S.player, tx = P ? P.x + (P.x < N.x ? 26 : -26) : N.x, ty = P ? P.y : N.y;
  N.d.setFlipX(tx < N.x); S.anims.exists("mk4b-dan-walk") && N.d.play("mk4b-dan-walk");
  const dist = Math.hypot(tx - N.x, ty - N.y);
  S.tweens.add({ targets: [N.d], x: tx, y: ty, duration: Math.min(2600, dist * 14 + 200), onUpdate: () => { N.sh.setPosition(N.d.x, N.d.y + 4); N.d.setDepth(N.d.y) },
    onComplete: () => { S.anims.exists("mk4b-dan-idle") && N.d.play("mk4b-dan-idle"); P && N.d.setFlipX(P.x < N.d.x);
      __dlg(S, [
        __DD("Achei que ia virar peça de reposição daquela lata velha. Obrigado. De verdade."),
        __Q.H(S, "A Guardiã me mandou. Ela estava preocupada com você."),
        __DD("Ela sempre está. Eu fechei a brecha por dentro, mas o Golem roubou a força da fornalha para segurar a fenda aberta."),
        __DD("Sem ele, a fenda não se sustenta. Vou ficar um tempo para consertar a cidade."),
        __DD("Mas quando o abismo chamar de novo, pode contar comigo. Eu levo as ferramentas."),
      ], () => {
        __DQ.set(S, 2); window.__danLiberar?.(); S.requestSave?.(50);
        S.game.events.emit("ui:banner", __DL("DAN, O TINKERER, LIBERADO NO MODO INFINITO!", "DAN THE TINKERER UNLOCKED IN ENDLESS MODE!", "¡DAN, EL TINKERER, DESBLOQUEADO EN EL MODO INFINITO!"), "#ffd27a");
        S.time.delayedCall(1400, () => { if (!S.scene.isActive()) return; S.effects?.burstTinted?.(N.d.x, N.d.y - 14, 0xffc060, 16);
          S.tweens.add({ targets: [N.d, N.sh], alpha: 0, duration: 700, onComplete: () => { N.d.destroy(); N.sh.destroy() } }) });
      }) } });
}
{const C0 = Sd.prototype.create; Sd.prototype.create = function (...a) { const r = C0.apply(this, a);
  try { const S = this;
    if (__DQ.camp(S) && (S.level?.id ?? S.levelId) === "engrenagem" && __DQ.get(S) < 2) {
      S.time.delayedCall(400, () => S.scene.isActive() && __dnNeed(S, () => {
        const N = S.__dnN = __dnNpc(S); if (!N) return;
        const U = () => { if (!S.__dnSeen && S.__egIn && !S.uiOpen) { S.__dnSeen = 1; S.time.delayedCall(700, () => S.scene.isActive() && __dlg(S, [
          __DD("Quem está aí?! Cuidado… ele volta pela fenda!", "angry"), __Q.H(S, "Dan! A Guardiã me mandou. Aguenta firme."), __DD("Não se preocupe comigo. Desliga essa lata primeiro!")])) } };
        S.events.on("update", U); S.events.once("shutdown", () => S.events.off("update", U));
        const onB = () => { if (!S.scene.isActive()) return; S.time.delayedCall(1400, () => S.scene.isActive() && __dnFree(S, N)) };
        S.game.events.on("boss:defeated", onB); S.events.once("shutdown", () => S.game.events.off("boss:defeated", onB));
      }));
    }
  } catch (e) { console.warn("[missão dan]", e) }
  return r }}
window.__dgDan = { get: S => __DQ.get(S), set: (S, v) => __DQ.set(S, v), call: __dnCall };
