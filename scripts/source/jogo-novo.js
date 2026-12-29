/* ══ p216.421: jogo novo é novo em TUDO ═══════════════════════════════════════════════════════════════════════════
   Cada sistema (pesca do lago e do píer, Mansão, Industrial, Maré, animais, martelo, madeira, encomendas, névoa do mapa, cabana…)
   guarda o progresso em uma chave com o número do espaço. O "Novo jogo" apagava uma lista fixa e as chaves criadas depois dela
   ficavam de fora: o jogo novo nascia com peixes no quadro e a Mansão concluída. Agora a regra é a inversa: apaga TODA chave que
   pertence ao espaço, seja qual for o sistema (os futuros já entram). Fica de fora só o que é do jogador, não da campanha:
   conquistas, ajustes, ranking, heróis e trajes desbloqueados, amigos e o Modo Infinito. */
const __NV_FORA = /^depthgate:(ach(:st)?$|daily|skin|forgeDur|forgeBroken|scarps:inf|dan:inf|cloud|eco|friends|refugio:lite|erros|trava|player-name|sb-auth|user_|auth_)/;
/* espaço dono da chave: "1".."4" (campanha), "e1".."e4" (infinito) ou null */
function __nvDono(k) {
  if (__NV_FORA.test(k)) return null; let m;
  if ((m = /guardian_magic_slot_(e?\d)$/.exec(k))) return m[1];
  if ((m = /^depthgate:pesca:([ce])(\d)$/.exec(k))) return (m[1] === "e" ? "e" : "") + m[2];
  if (/^depthgate:pz:/.test(k)) return (m = /:(e?\d)$/.exec(k)) ? m[1] : null;
  if (!/^(hkq:)?(depthgate:|ded-castle2:|dungeon-crawler:meta:)/.test(k)) return null;
  for (const p of k.split(":").slice(1)) if ((m = /^(?:slot_)?(e?\d)$/.exec(p))) return m[1];
  return null }
function __nvLimpa(tag) {
  tag = String(tag); let n = 0;
  try { for (const k of Object.keys(localStorage)) if (__nvDono(k) === tag) { localStorage.removeItem(k); n++ } } catch (e) {}
  return n }
window.__nvDono = __nvDono;
/* o que era guardado uma vez só para todos os jogos (códice, bestiário, relíquias, a Sarah já conhecida, o final visto) passa a ser de
   cada campanha nova; as campanhas começadas antes continuam lendo o que já tinham */
function __svK(base) {
  try { const g = window.__DED_GAME, S = ["Game", "Hub"].map(k => g.scene.getScene(k)).find(s => s?.sys?.isActive() || s?.sys?.isPaused()); if (!S) return base;
    const t = String(__heroTag(g.registry, 1, S)); return t[0] !== "e" && localStorage.getItem("depthgate:novo:" + t) ? base + ":" + t : base } catch (e) { return base } }
{ const R0 = __cReset; __cReset = function (g, sl) { const r = R0.apply(this, arguments);
    try { __nvLimpa(sl); localStorage.setItem("depthgate:novo:" + sl, "1"); window.__hasGuardianMagic = !1;
      for (const k of Object.keys(g.registry.getAll())) if (/^(campaign:ending$|story:)/.test(k)) g.registry.remove(k) } catch (e) { console.warn("[jogo-novo]", e) }
    return r } }
/* apagar um espaço leva junto tudo o que era dele */
{ const K0 = Kr; Kr = function (c = 1, i = "campaign") { const r = K0.apply(this, arguments); __nvLimpa((i === "endless" ? "e" : "") + c); return r } }
