/* ══ PONTO DE SALVAMENTO DAS MISSÕES SECUNDÁRIAS e volta ao Coração da Floresta (p216.429) ══
   1) Kagoshima, Floresta Oculta, Mansão, Industrial City, A Maré, Floresta da Cripta e casa da bruxa gravam onde o herói está
      (último lugar calmo, fora da arena do chefe), as salas vencidas, os baús e o que a missão tiver de próprio (válvulas, sino, vitória).
      Fica em save.missoes[fase] = {x, y, rv, salas, baus, ex}; save.missaoAtual diz se o último save foi dentro de uma missão.
      Cair → "VOLTAR AO PONTO DE SALVAMENTO" ou "VOLTAR À FLORESTA" (o ponto continua guardado: entrar de novo pelo portal retoma dali).
      "Continuar" no menu também volta para dentro da missão. Sair pelo portal da própria missão apaga o ponto daquela fase.
      O navio já tinha o seu (navioCp), que agora não se perde mais quando a floresta salva por cima.
   2) Quem já passou do início NUNCA renasce no começo da floresta: qualquer carregamento da floresta sem sala válida vai para o Coração.
      Este módulo é o último a embrulhar Dn/di de propósito: a correção antiga (mira-acerto.js) rodava antes de Kagoshima, mata,
      industrial e coliseu apagarem a sala do save, e por isso não valia para eles.
   Missão nova: acrescente a fase em __PM.FASES. */
const __PM = {
  FASES: {
    kagoshima: { dentro: S => S.__kg?.dentro, arena: (S, x, y) => { const A = __KM.ARENA; return S.__kg?.E?.a < 5 && x > A.x1 * 48 - 60 && x < A.x2 * 48 + 60 && y < A.y2 * 48 + 90 } },
    mata: { dentro: S => S.__mt?.dentro, arena: (S, x, y) => { const A = __MM_.ARENA; return S.__mt?.E?.a < 6 && x > A.x1 * 48 - 60 && x < A.x2 * 48 + 60 && y < A.y2 * 48 + 90 } },
    dunmere: { dentro: S => S.__up?.dentro || S.__up?.guerra || S.__up?.vao || S.__up?.passa, arena: (S, x, y) => { const A = __UPX.ARENA; return S.__up?.E?.a === 5 && x > A.x1 * 48 - 60 && x < A.x2 * 48 + 60 && y > A.y1 * 48 - 200 && y < A.y2 * 48 + 90 } },
    irkal: { dentro: S => S.__ik?.dentro || S.__ik?.passa || S.__ik?.boss || S.__ik?.farolOn || S.__ik?.corr },
    severin: { dentro: S => S.__sv?.dentro || S.__sv?.passa || S.__sv?.boss || S.__sv?.luta || S.__sv?.ritoT || S.__sv?.oculto || S.__sv?.forca1 },
    mansao: { sala: "ms-lab", venceu: S => S.__ms?.done, fim: S => { const l = __MB.rooms.lab.rect; __msWin(S, (l.x + 22) * 32, (l.y + 14) * 32) } },
    industrial: { sala: "ic-fundicao", dentro: S => S.__ic?.dentro, arena: (S, x, y) => { const b = __IC.rooms.fundicao.rect; return !S.__ic?.done && x > b.x * 32 && x < (b.x + b.w) * 32 && y < (b.y + b.h) * 32 }, venceu: S => S.__ic?.done && __DAN.get(S) >= 2,
      fim: S => { const r = __IC.rooms.fundicao.rect; S.__ic.boss = 1; __icWin(S, (r.x + 18) * 32, (r.y + 8) * 32 + 40) },
      guarda: S => ({ v: (S.__ic?.valv || []).map(V => V.on ? 1 : 0), sino: S.__ic?.sino ? 1 : 0 }), volta: (S, o) => __pmIndustrial(S, o) },
    rio2: { arena: (S, x, y) => { const A = __RM.ARENA; return !S.__rm?.done && x > (A.cx - 19) * 32 && y > (A.y - 1) * 32 && y < (A.y + A.h + 1) * 32 }, venceu: S => S.__rm?.done, fim: S => { S.__rm.bolts = 1; __rmWin(S) } },
    cripta: {}, bruxa: { semLugar: 1 },
  },
  fase(S) { return S && !S.level?.endless && !S.isRift && !S.isDorfCave && !S.isNavio && S.game?.registry?.get("mode") !== "endless" ? this.FASES[S.levelId] || null : null },
  todos(g) { let o = g.registry.get("pm:missoes"); o || g.registry.set("pm:missoes", o = {}); return o },
  chefeVivo(S) { return !!(S.boss?.active && !S.boss.dead) },
  /* lugar bom para guardar: em pé, sem conversa, sem inimigo por perto, fora de interior e de arena de chefe */
  calmo(S, F) { const p = S.player; if (!p?.active || p.dead || S.state !== "playing" || S.uiOpen || S.transitioning || F.semLugar || F.dentro?.(S)) return !1;
    if (!F.venceu?.(S) && (this.chefeVivo(S) || F.arena?.(S, p.x, p.y))) return !1; const r = S.roomManager?.activeRoom; if (!F.venceu?.(S) && r && (r.id === F.sala || r.hasBoss || r.def?.interior)) return !1;
    return !(S.enemies?.getChildren?.() || []).some(e => e.active && !e.dead && Math.hypot(e.x - p.x, e.y - p.y) < 240) },
  /* fotografia da missão para o save */
  foto(S) { const F = this.fase(S); if (!F) return null; const v = !!F.venceu?.(S), P = S.__pmPos, T = this.todos(S.game), ant = T[S.levelId], salas = {};
    for (const r of S.roomManager.rooms) salas[r.id] = [r.state === "cleared" && !(r.hasBoss && !v) ? 1 : 0, r.discovered ? 1 : 0];
    return T[S.levelId] = { x: P?.x ?? null, y: P?.y ?? null, rv: +(S.__rv || 0), salas, baus: S.dungeon.objects.filter(a => a.opened && a.def).map(a => `${a.def.col},${a.def.row}`), ex: F.guarda?.(S) || null, fim: v ? 1 : 0, t: Date.now() } },
};
function __pmIndustrial(S, o) { const Z = S.__ic; if (!Z || !o) return;
  (o.v || []).forEach((on, i) => { const V = Z.valv[i]; if (!on || !V || V.on) return; V.on = !0; Z.v++; V.gl.setTint(0x7dffa0); Z.gate.lp[Z.v - 1]?.setFillStyle(0x7dffa0); const L = S.dungeon.objects, k = L.findIndex(q => q.interactLabel && Math.abs(q.x - V.x) < 2 && Math.abs(q.y - V.y - 6) < 2); if (k >= 0) { L[k].interactLabel = null; L.splice(k, 1) } });
  Z.v >= 3 && __icGate(S, !0); if (o.sino) { Z.sino = 1; const L = S.dungeon.objects, k = L.findIndex(q => q.interactLabel === __ID.L("Puxar a alavanca do relógio", "Pull the clock lever")); k >= 0 && L.splice(k, 1) } }
/* ── gravar ── */
{ const D0 = di; di = function (c) { const g = c?.game, F = __PM.fase(c); try { F && __PM.foto(c) } catch (e) { console.warn("[ponto] foto", e) }
    const r = D0.apply(this, arguments);
    try { if (r !== !1 && g && g.registry.get("mode") !== "endless" && !c.isNavio && !c.isRift && c.levelId !== "coliseu") { const k = Wt("campaign", Es(g)), d = JSON.parse(localStorage.getItem(k) || "null");
        if (d?.campaign) { d.missoes = __PM.todos(g); d.missaoAtual = F ? c.levelId : null; const n = g.registry.get("pm:navio"); if (n && !d.navioCp) d.navioCp = { ...n, on: !1 }; localStorage.setItem(k, JSON.stringify(d)) } } } catch (e) { console.warn("[ponto] gravar", e) }
    return r } }
/* ── ler: última palavra sobre onde o save recomeça ── */
__PM.passou = (d, sl) => { try { const it = d?.player?.items || [], has = id => it.some(q => q && q.id === id), P = k => { try { return JSON.parse(localStorage.getItem(k) || "[]").length > 0 } catch (e) { return !1 } }, cls = String(d?.player?.classId || "").toUpperCase();
    return [1, 2, 3].every(i => has("forest_crystal_" + i)) || Object.values(__CRY).some(has) || d?.campaign?.completedDungeons?.length > 0 || Object.keys(d?.missoes || {}).length > 0 || P("depthgate:portals:slot_" + sl) || P("depthgate:portals:" + sl + ":" + cls) } catch (e) { return !1 } };
{ const N0 = Dn; Dn = function (sl = 1) { const r = N0.apply(this, arguments);
    try { const d = r?.ok && r.data, c = d?.campaign; if (!c) return r; const lv = d.missaoAtual, cp = lv && d.missoes?.[lv];
      if (cp && __PM.FASES[lv]) { c.levelId = lv; c.rooms = {}; c.roomId = null; d.world = { ...(d.world || {}), openedChests: [] } }
      else if (c.levelId === "forest" && __PM.passou(d, sl)) c.roomId = "coracao" } catch (e) { console.warn("[ponto] ler", e) }
    return r } }
/* ── a cena ── */
{ const C0 = Sd.prototype.create;
  Sd.prototype.create = function () { const S = this, d = S.sys.settings.data || {}, R = S.game.registry; S.__pmPos = null; S.__retoma = 0; S.__pmSala = null; S.__pmUlt = null;
    let volta = !1;
    try { const camp = !d.endless && !d.restoreEndless && !d.isRift && !d.isDorfCave && !d.isNavio && R.get("mode") !== "endless";
      if (camp) { if (d.restore) { R.set("pm:missoes", { ...(d.restore.missoes || {}) }); R.set("pm:navio", d.restore.navioCp?.p < 9 ? d.restore.navioCp : null) } else if (!d.carry && !d.hubReturn) { R.set("pm:missoes", {}); R.set("pm:navio", null) }
        const lv = d.levelId, cp = d.restore?.missaoAtual === lv && __PM.FASES[lv] && d.restore.missoes?.[lv]; if (cp?.rv) d.revisit = cp.rv;
        /* floresta carregada de um save de quem já passou do início: mesma chegada de quem volta de um portal */
        if (lv === "forest" && d.restore && !d.restore.navioCp?.on && !d.hubReturn && __PM.passou(d.restore, R.get("save:slot") ?? 1)) { const c = d.restore.campaign || {}; if (!c.roomId || c.roomId === "despertar" || c.roomId === "coracao" && !Object.keys(c.rooms || {}).length) { d.hubReturn = !0; d.retreat = !0; volta = !0 } } } } catch (e) { console.warn("[ponto] antes", e) }
    const r = C0.apply(this, arguments);
    try { const F = __PM.fase(S), cp = F && __PM.todos(S.game)[S.levelId]; if (F) { cp && (cp.rv || 0) === +(S.__rv || 0) && __pmRetoma(S, F, cp); __pmVigia(S, F) }
      /* rede de segurança: de volta à floresta, fora do prólogo, ninguém fica na clareira inicial */
      if (S.levelId === "forest" && !S.level?.endless && R.get("mode") !== "endless" && !d.introHandoff && (d.restore || d.carry || d.hubReturn)) { const f = () => { try { const p = S.player, q = S.roomManager?.byId?.get("despertar")?.def?.rect; if (!S.sys.isActive() || !p || p.dead || !q || S.__pmLivre) return; if ((__forestCount(S) >= 3 || __forestEvidence(S)) && p.x > q.x * 32 && p.x < (q.x + q.w) * 32 && p.y > q.y * 32 && p.y < (q.y + q.h) * 32) { p.body.reset(1420, 440); S.cameras.main.centerOn(1420, 440) } } catch (e) {} };
        S.__pmLivre = 0; f(); S.time.delayedCall(80, f); S.time.delayedCall(400, () => { f(); S.__pmLivre = 1 }) } } catch (e) { console.warn("[ponto] cena", e) }
    return r } }
function __pmRetoma(S, F, cp) {
  if (!(cp.x != null || cp.fim || Object.values(cp.salas || {}).some(q => q[0]))) return; S.__retoma = 1; const rm = S.roomManager;
  for (const [id, [v, d]] of Object.entries(cp.salas || {})) { const a = rm.byId.get(id); if (!a) continue; d && (a.discovered = !0); if (v && a.state !== "cleared") { a.state = "cleared"; a.hasChallenge && rm.clearedCount++ } }
  const B = new Set(cp.baus || []); for (const o of S.dungeon.objects) if (o instanceof ms && B.has(`${o.def.col},${o.def.row}`)) { o.opened = !0; try { o.setTexture(o.texture.key === "chest" ? "chest-open" : o.texture.key + "-open") } catch (e) {} S.textures.exists(o.texture.key) || o.setTexture("chest-open") }
  try { F.volta?.(S, cp.ex) } catch (e) { console.warn("[ponto] missão", e) }
  const poe = () => { const p = S.player; if (!S.sys.isActive() || !p || p.dead || cp.x == null || S.__pmSolto) return; p.setPosition(cp.x, cp.y); p.body?.reset?.(cp.x, cp.y); S.cameras.main.centerOn(cp.x, cp.y); S.__pmPos = { x: cp.x, y: cp.y } };
  S.__pmSolto = 0; poe(); S.time.delayedCall(60, poe); S.time.delayedCall(260, () => { poe(); S.__pmSolto = 1 });
  const cheio = () => { try { const p = S.player; if (!S.sys.isActive() || !p || p.dead) return; p.hp = p.maxHp; S.game.events.emit("hud:hp", p.hp, p.maxHp) } catch (e) {} }; cheio(); S.time.delayedCall(500, cheio);
  S.game.events.emit("hud:progress", rm.clearedCount, rm.totalCombatRooms);
  S.time.delayedCall(1500, () => S.sys.isActive() && S.game.events.emit("ui:banner", __L3("DE VOLTA AO PONTO DE SALVAMENTO", "BACK AT THE SAVE POINT", "DE VUELTA AL PUNTO DE GUARDADO"), "#9cf29c"));
  cp.fim && F.fim && S.time.delayedCall(700, () => { try { S.sys.isActive() && F.fim(S) } catch (e) { console.warn("[ponto] vitória", e) } });
}
/* de olho no herói: guarda o último lugar calmo e salva ao entrar em sala nova, ao se afastar bastante ou a cada minuto */
function __pmVigia(S, F) {
  let t0 = -1e9; const ev = S.time.addEvent({ delay: 400, loop: !0, callback: () => { try { if (!__PM.calmo(S, F)) return; const p = S.player, n = S.time.now, id = S.roomManager?.activeRoom?.id ?? null, u = S.__pmUlt; S.__pmPos = { x: Math.round(p.x), y: Math.round(p.y) };
      if (n - t0 < 9000) return; const novo = id !== S.__pmSala, longe = !u || Math.hypot(u.x - p.x, u.y - p.y) > 620; if (novo || longe || n - t0 > 60000 && Math.hypot(u.x - p.x, u.y - p.y) > 60) { t0 = n; S.__pmSala = id; S.__pmUlt = S.__pmPos; S.requestSave?.(60) } } catch (e) {} } });
  S.events.once("shutdown", () => ev.remove()) }
/* sair pelo portal da missão apaga o ponto dela (cair e recuar para a floresta, não) */
{ const G0 = __goLevel; __goLevel = function (S, id, extra = {}) { try { const T = S?.game && __PM.todos(S.game), f = extra?.fromLevel; if (T && id === "forest" && f && !extra.retreat) { delete T[f]; f === "rio" && delete T.rio2 } } catch (e) {} return G0.apply(this, arguments) } }
/* ── a tela de derrota diz para onde vai ── */
{ const G0 = Vd.prototype.onGameOver; Vd.prototype.onGameOver = function () { const g = this.scene.get("Game"), R = this.result, F = __PM.fase(g); if (!F || !R?.show) return G0.apply(this, arguments);
    const own = Object.prototype.hasOwnProperty.call(R, "show"), sh = R.show, ult = __L3("VOLTAR AO ÚLTIMO SAVE", "LOAD LAST SAVE", "CARGAR ÚLTIMO GUARDADO");
    R.show = function (o) { try { let d = null; try { d = Dn(Es(g.game)).data } catch (e) {} for (const b of o?.buttons || []) if (b.label === ult && d?.missaoAtual === g.levelId) b.label = __L3("VOLTAR AO PONTO DE SALVAMENTO", "RETURN TO SAVE POINT", "VOLVER AL PUNTO DE GUARDADO") } catch (e) {} return sh.apply(this, arguments) };
    try { return G0.apply(this, arguments) } finally { if (own) R.show = sh; else delete R.show } } }
/* recomeço forçado (tela que não abriu, "tentar de novo"): na campanha volta ao save ou ao Coração, nunca à escolha de herói se já há jornada */
{ const R0 = Sd.prototype.onRestart; Sd.prototype.onRestart = function () { try { if (this.game.registry.get("mode") !== "endless" && !this.level?.endless) { const U = this.scene.get("UI"); if (Dn(Es(this.game)).ok && U?.loadLastSave) { U.result?.hide?.(); return U.loadLastSave() } } } catch (e) { console.warn("[ponto] recomeço", e) } return R0.apply(this, arguments) } }
/* botões das telas de resultado: espaço igual entre eles, medido pela largura de verdade de cada rótulo (vão fixo encostava os longos) */
{ const H0 = Td.prototype.show; Td.prototype.show = function () { const r = H0.apply(this, arguments);
    try { const B = this.focusables.map(q => q.btn).filter(b => b?.active), V = 12, soma = B.reduce((a, b) => a + b.width, 0) + V * (B.length - 1), k = Math.min(1, (_ - 24) / soma); let x = _ / 2 - soma * k / 2; if (k < 1) B.forEach(b => b.setFontSize(10 * k)); for (const b of B) { b.x = x + b.width / 2; x += b.width + V * k } } catch (e) {}
    return r } }
