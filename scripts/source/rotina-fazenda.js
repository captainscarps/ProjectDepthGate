/* ══ Rotina dos moradores: Fazenda do Ziel (p216.447) ═══════════════════════════════════════════════════════════════
   Ziel e Dona Yonne saem de casa pela porta, cuidam dos bichos e da horta, almoçam, voltam e dormem. À noite a fazenda fecha, os bichos dormem, a luz
   do quarto apaga e só a da cozinha fica. Motor: rotina.js; horários e lugares: rotina-dados.js. */
function __rtFazenda(S, Z, G) {
  const L3 = __cbL, SO = __FZ.solid, [RX, RY, RW, RH] = __FZ.rect, T = 32, D = __RT_REG.fazenda; let nav = null;
  const livre = (x, y) => { for (const [a, b, w, h] of SO) if (Math.abs(x - a) < w / 2 + 11 && Math.abs(y - b) < h / 2 + 7) return !1; for (const [a, b, w, h] of __FZ.walls) if (x > a * T - 8 && x < (a + w) * T + 8 && y > b * T - 4 && y < (b + h) * T + 8) return !1; return !0 };
  nav = __rtNav((RX + 1) * T, (RY + 1) * T, (RW - 2) * T, (RH - 2) * T, 16, livre);
  const dentro = () => S.roomManager?.activeRoom?.id === "fazenda" || S.player?.x > (RX - 2) * T, MV = (z, x, y) => { z.setPosition(x, y); z.body?.reset ? z.body.reset(x, y) : z.body?.updateFromGameObject?.() };
  const ad = { recuo: 14, corpo: 15, brilho: .3, prof: y => y, nav: () => nav, fora: () => !0, ocupado: () => S.uiOpen, heroi: () => [S.player.x, S.player.y + 14, "fora"],
    somPorta: (a, p) => { const d = Math.hypot(S.player.x - p.x, S.player.y - p.y); d < 420 && S.game.audioEngine?.sfx?.("sfx-door-open") },
    mostra(a, R) { const N = Z.np[a.id]; if (!N) return; const l = D.lugares[a.k], pose = a.st === "fica" && !l?.v; if (a.on !== pose) { a.on = pose; N.spr.setVisible(pose); N.sh.setVisible(pose); if (pose) { N.x = a.x; N.y = a.y; N.spr.setPosition(a.x, a.y).setDepth(a.y); N.sh.setPosition(a.x, a.y).setDepth(a.y - 1) } N.rua = pose ? null : () => fala(a) }
      R.desenha(a, !pose && a.st !== "casa", a.y); const em = a.st !== "casa" && !a.pt; N.x = a.x; N.y = a.y; N.sp.setPosition(em ? a.x : -9999, em ? a.y + 10 : -9999); const k = a.st === "fica" ? a.k : "-"; if (a.solo !== k) { a.solo = k; k === "-" || a.k === "casa" ? MV(N.sol, -9999, -9999) : MV(N.sol, a.x, a.y - 4) } },
    est(R) { const ab = R.aberto("fazenda"); for (const i of Z.icones || []) i.setAlpha(ab ? 1 : .25) },
    noite(nt, R) { Z.sono(nt, R.ja); const canta = !nt && R.ja === !1; R.ja = !1; __rtSom(S, nt && dentro()); if (canta) try { __nvAmbC(S, "fz-galo.mp3", .3) } catch (e) {} } };
  const R = __rtMotor(S, "fazenda", ad); R.ja = !0;
  const fala = a => { if (S.uiOpen) return; const P = S.player; a.fala = 1; a.v = Math.abs(P.x - a.x) > Math.abs(P.y - a.y) ? "lado" : P.y < a.y - 20 ? "costas" : "frente"; a.v === "lado" && (a.fx = P.x > a.x ? -1 : 1); __dlg(S, [{ who: a.id, expr: "talk", name: a.nome, text: R.conversa(a) }], () => { a.fala = 0; a.esp = .4 }) };
  R.fechado = e => { if (S.uiOpen) return; S.game.audioEngine?.sfx?.("sfx-door-locked"); __dlg(S, [{ who: "rt-fechado", expr: "talk", name: __rtNome(D.est[e].n), text: R.recado(e) }]) };
  const p = R.casa.c_fazenda; if (p) G.spot(p.x, p.frente[1], () => L3("Bater na porta", "Knock on the door"), () => { S.game.audioEngine?.sfx?.("sfx-door-locked"); __dlg(S, [{ who: "rt-fechado", expr: "talk", name: __rtNome(p.o.n).toUpperCase(), text: R.batida("c_fazenda") }]) });
  /* fora da fazenda nada roda; ao voltar, cada um está onde a hora manda */
  const T0 = R.tick; let ult = 0; R.tick = ms => { const n = S.time.now; if (n - ult > 2500) { R.ja = !0; R.t0 = null } ult = n; T0(ms) };
  const som = S.time.addEvent({ delay: 1200, loop: !0, callback: () => __rtSom(S, !!R.noite && dentro()) }); S.events.once("shutdown", () => { som.remove(); __rtSom(S, !1) }); window.__rtFz = R; return R }
