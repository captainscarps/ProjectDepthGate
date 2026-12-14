/* ══ Vozes das feras (p216.340) ═══════════════════════════════════════════════════════════════════════════════
   A onça e o urso chegavam calados (só o som genérico da habilidade). Agora:
   • Onça-Pintada do Caçador, Forma de Pantera Negra e Forma de Tigre Branco do Druida → o "serrote" da onça
     (grunhidos roucos em série), assets/audio/sfx/fera-onca.mp3
   • Urso-Pardo do Caçador e Forma de Urso do Druida → rosnado que vira rugido, assets/audio/sfx/fera-urso.mp3
   Os dois sons são sintetizados por scripts/build_sons_feras.py (sem serviço externo). */
const __FS_ONCA = { ONCA_COMPANION: 1, PANTERA_FORM: 1, TIGRE_FORM: 1 }, __FS_URSO = { URSO_COMPANION: 1, ET_BEAR: 1 };
function __fsPlay(S, name, g) {
  try { const A = S?.game?.audioEngine || window.__DED_GAME?.audioEngine; if (!A?.ctx || !A.sfxBus) return;
    const c = A.ctx; c.state === "suspended" && c.resume?.();
    (__fsPlay.B ||= {})[name] ||= fetch(`assets/audio/sfx/${name}.mp3`).then(r => r.arrayBuffer()).then(b => c.decodeAudioData(b));
    if (!g) return;
    const now = performance.now(); if (now - ((__fsPlay.T ||= {})[name] || 0) < 600) return; __fsPlay.T[name] = now;
    __fsPlay.B[name].then(buf => { const s = c.createBufferSource(), gn = c.createGain(); s.buffer = buf; s.playbackRate.value = .94 + Math.random() * .12;
      gn.gain.value = g; s.connect(gn); gn.connect(A.sfxBus); s.start() }).catch(() => {});
  } catch (e) {}
}
function __fsFor(S, id, form) {
  if (__FS_ONCA[id] || form === "pantera" || form === "tigre") __fsPlay(S, "fera-onca", .9);
  else if (__FS_URSO[id] || form === "urso") __fsPlay(S, "fera-urso", 1);
}
{ const SU = Yh.prototype.execSummon; Yh.prototype.execSummon = function (i) { const r = SU.apply(this, arguments); try { __fsFor(this.scene, i?.id, i?.form) } catch (e) {} return r } }
{ const SH = Yh.prototype.execShapeshift; Yh.prototype.execShapeshift = function (i) { const r = SH.apply(this, arguments); try { this.scene && !this.scene.__fsLock && __fsFor(this.scene, i?.id, i?.form) } catch (e) {} return r } }
setTimeout(() => { try { const G = window.__DED_GAME; G && ["fera-onca", "fera-urso"].forEach(n => __fsPlay({ game: G }, n, 0)) } catch (e) {} }, 4000);
try { window.__fsDefs = { ONCA_COMPANION: Ye.ONCA_COMPANION, URSO_COMPANION: Ye.URSO_COMPANION, PANTERA_FORM: Ye.PANTERA_FORM } } catch (e) {}
