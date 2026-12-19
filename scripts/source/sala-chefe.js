/* p216.357 — A sala do chefe só ativa depois de TODAS as salas de combate concluídas.
   Antes, a porta do chefe abria assim que UMA sala vizinha era vencida (e nas fases em grade nem havia porta). Agora:
   • enquanto faltar sala, a sala do chefe fica selada: névoa escura em cima (a mesma das salas secretas), portas trancadas
     (inclusive as que a fase destrancava sozinha) e, se o herói encostar, volta para fora com aviso "SALA DO CHEFE SELADA (x/y)";
   • quando a última sala é vencida, o selo se desfaz (névoa some, portas destrancam) com o aviso "SALA DO CHEFE LIBERADA";
   • conta salas com inimigos (inclusive a do chefe do meio / midBoss); NÃO conta salas secretas nem as sem combate;
   • não vale no andar do castelo (castle2), que tem chaves e selos próprios (portas cdSeal).
   window.__noBossGate=1 desliga. window.__bossGate.info(rm) mostra {on,total,feitas,faltam:[ids]}. */
{
  const L3 = (a, b, c) => { try { return __L3(a, b, c) } catch (e) { return a } };
  const gated = (r) => !!(r.hasBoss && !r.def?.midBoss);                                  // sala do chefe final (a "do meio" é sala comum)
  const optional = (r) => !!(r.isSecretRoom || r.def?.secret || r.def?.roomType === "SECRET");
  const mine = (rm) => rm.rooms.filter((r) => r.hasChallenge && !gated(r) && !optional(r));
  const pend = (rm) => mine(rm).filter((r) => r.state !== "cleared");
  const on = (rm) => !window.__noBossGate && !rm.__fsSeen?.has("bossgate") && !rm.scene?.level?.castle2 && rm.rooms.some(gated);
  window.__bossGate = { on, info: (rm) => ({ on: on(rm), total: mine(rm).length, feitas: mine(rm).length - pend(rm).length, faltam: pend(rm).map((r) => r.id) }) };

  const say = (S, txt, col) => { try { S.game.events.emit("ui:banner", txt, col) } catch (e) {} };
  const sealedTxt = (rm) => { const t = mine(rm).length, f = t - pend(rm).length;
    return L3(`SALA DO CHEFE SELADA · CONCLUA AS OUTRAS SALAS (${f}/${t})`, `BOSS ROOM SEALED · CLEAR THE OTHER ROOMS (${f}/${t})`, `SALA DEL JEFE SELLADA · COMPLETA LAS DEMÁS SALAS (${f}/${t})`) };

  function fogOf(rm, g) {
    if (rm.__bgF.has(g)) return;
    const q = g.def.rect, f = __fogShroud(rm.scene, (q.x - .5) * dt, (q.y - .5) * dt, (q.w + 1) * dt, (q.h + 1) * dt);
    rm.__bgF.set(g, f);
  }
  function unfog(rm, g, anim) {
    const f = rm.__bgF.get(g); if (!f) return; rm.__bgF.delete(g);
    if (anim && rm.scene.tweens) rm.scene.tweens.add({ targets: f, alpha: 0, duration: 650, ease: "Cubic.easeOut", onComplete: () => f.destroy() }); else f.destroy();
  }
  /* devolve o herói para fora da sala selada (último ponto seguro, um pouco afastado do centro dela) */
  function back(rm, S, g, why) {
    const P = S.player, sf = rm.__bgSafe; if (!P || !sf) return;
    const c = g.centerPx(); let dx = sf.x - c.x, dy = sf.y - c.y; const n = Math.hypot(dx, dy) || 1;
    const x = sf.x + dx / n * 14, y = sf.y + dy / n * 14;
    P.setPosition(x, y); P.body?.reset?.(x, y); P.setVelocity?.(0, 0);
    const now = S.time.now;
    if (now - (rm.__bgMsg || 0) > 3200) { rm.__bgMsg = now; say(S, sealedTxt(rm), "#ff6a5a"); try { S.audioRef?.play(Ct.DOOR_LOCKED) } catch (e) {} try { S.cameraSys?.shake?.(.004, 140) } catch (e) {} }
  }
  function partnerDone(rm, d, g) {
    const o = (d.def?.rooms || []).find((id) => id !== g.id), r = o && rm.byId.get(o);
    return !r || !r.hasChallenge || r.state === "cleared";
  }
  function guard(rm) {
    const S = rm.scene; if (!S?.sys?.isActive?.() || !S.player || !on(rm)) return;
    rm.__bgF ??= new Map();
    const P = S.player, left = pend(rm), closed = left.length > 0, G = rm.rooms.filter(gated), now = S.time.now;
    let inside = null;
    for (const g of G) {
      if (g.state !== "unvisited") { unfog(rm, g, false); continue }
      if (closed) {
        fogOf(rm, g);
        if (now - (rm.__bgT || 0) > 180) for (const d of g.doors) if (d.state !== "locked" && d.state !== "secret" && !d.cdSeal && !d.def?.secret) { d.setLocked(!0); d.__bgHold = 1 }
        if (g.containsPoint(P.x, P.y)) inside = g;
      }
    }
    if (now - (rm.__bgT || 0) > 180) rm.__bgT = now;
    if (inside) back(rm, S, inside);
    else if (closed) rm.__bgSafe = { x: P.x, y: P.y };
    /* última sala vencida: libera */
    if (!closed && rm.__bgWas === true) {
      for (const g of G) { if (g.state !== "unvisited") continue;
        for (const d of g.doors) if (d.state === "locked" && !d.cdSeal && !d.def?.secret && (d.__bgHold || partnerDone(rm, d, g))) d.setLocked(!1);
        unfog(rm, g, !0); const c = g.centerPx();
        try { S.audioRef?.play?.("sfx-secret-reveal"); S.effectsRef?.shockwaveRing?.(c.x, c.y, 90); S.effectsRef?.burstTinted?.(c.x, c.y, 0xffd24a, 22) } catch (e) {} }
      try { window.__fogSeenAdd?.(S, "bossgate"); (rm.__fsSeen ??= new Set()).add("bossgate") } catch (e) {}
      if (G.some((g) => g.state === "unvisited")) say(S, L3("A SALA DO CHEFE FOI LIBERADA!", "THE BOSS ROOM IS OPEN!", "¡LA SALA DEL JEFE ESTÁ ABIERTA!"), "#ffd24a");
    }
    rm.__bgWas = closed;
  }

  { const U0 = rh.prototype.update;
    rh.prototype.update = function () { try { guard(this) } catch (e) { console.warn("[sala-chefe]", e) } return U0.apply(this, arguments) } }
  /* rede de segurança: qualquer outro caminho que tente ativar o chefe (portal, depuração, script) também é barrado */
  { const A0 = rh.prototype.activateBossRoom;
    rh.prototype.activateBossRoom = function (i) {
      try { if (on(this) && gated(i) && pend(this).length) { back(this, this.scene, i); this.activeRoom = null; return } } catch (e) {}
      return A0.apply(this, arguments) } }
}

/* p216.358 — áreas de névoa já reveladas não voltam a ficar ocultas.
   A névoa das salas secretas (e a da sala do chefe selada) era recriada toda vez que a fase recomeçava (morrer, carregar o
   save, voltar à fase). Agora cada revelação é gravada por slot+fase (depthgate:fogseen:<slot>:<fase>) e, ao recriar a fase,
   essas salas já nascem sem névoa. Some junto com o slot (excluir herói / campanha nova). Não vale para infinito/fenda. */
{
  const fsKey = (S) => { const G = S.game; return "depthgate:fogseen:" + (G.registry.get("save:slot") ?? 1) + ":" + (S.levelId || "") + ":" + (S.level?.floorId || "") };
  const fsOk = (S) => !!S && !S.level?.endless && !S.level?.isRift && !!S.levelId;
  const fsGet = (S) => { try { return new Set(JSON.parse(localStorage.getItem(fsKey(S)) || "[]")) } catch (e) { return new Set() } };
  const fsAdd = (S, id) => { try { if (!fsOk(S)) return; const a = fsGet(S); if (a.has(id)) return; a.add(id); localStorage.setItem(fsKey(S), JSON.stringify([...a])) } catch (e) {} };
  window.__fogSeenAdd = fsAdd;
  const fsWipe = (slot) => { try { const p = "depthgate:fogseen:" + slot + ":"; for (let i = localStorage.length - 1; i >= 0; i--) { const k = localStorage.key(i); k && k.startsWith(p) && localStorage.removeItem(k) } } catch (e) {} };

  /* ao entrar numa sala secreta (a névoa abre) grava; na 1ª atualização da fase, apaga a névoa das já gravadas */
  { const E0 = rh.prototype.enterRoom;
    rh.prototype.enterRoom = function (i) { const had = !!i?.__darknessShroud; const r = E0.apply(this, arguments); try { had && !i.__darknessShroud && fsAdd(this.scene, i.id) } catch (e) {} return r } }
  { const U1 = rh.prototype.update;
    rh.prototype.update = function () {
      if (!this.__fsInit) { this.__fsInit = 1;
        try { const S = this.scene; if (fsOk(S)) { const seen = fsGet(S);
          for (const r of this.rooms) if (seen.has(r.id) && r.__darknessShroud) { try { r.__darknessShroud.destroy() } catch (e) {} r.__darknessShroud = null; r.discovered = !0 }
          this.__fsSeen = seen } } catch (e) {}
      }
      return U1.apply(this, arguments) } }
  try { const K1 = Kr; Kr = function (c = 1, i = "campaign") { if (i !== "endless") fsWipe(c); return K1.apply(this, arguments) } } catch (e) {}
  try { const R1 = __cReset; __cReset = function (g, sl) { fsWipe(sl); return R1.apply(this, arguments) } } catch (e) {}
}
