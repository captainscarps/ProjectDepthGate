/* ══ Mira, acerto dos projéteis e retorno do save (p216.368) ══
   1) A mira assistida (__aimDir) escolhia o inimigo mais perto SEM olhar paredes: em cenários de salas coladas (a Mansão),
      o alvo ficava na sala do lado e o projétil de mago/arqueiro morria na parede. Agora só vale alvo com linha de visão
      (se nenhum tiver, o tiro sai para onde o herói olha, como sem assistência).
   2) O acerto do projétil usava só o corpo do inimigo (18 px nos fantasmas, que ainda ondulam): ganhou um piso de tolerância
      — a caixa de acerto nunca é menor que 24 px, e o projétil do herói "alcança" um pouco mais (raio mínimo 6).
   3) Save que caía "no início da floresta": sem sala segura registrada (ou vindo de portal/Mansão/Navio/Fenda) o save gravava
      roomId nulo e o jogo reabria na entrada da floresta. Com os 3 cristais da floresta, a sala nula vira o Coração. */
{
  const A0 = __aimDir;
  __aimDir = function (g, spd = 380) {
    const S = g.game.registry.get("settings") ?? {};
    if (S.aimAssist === !1) return null;
    { const pd = g.inputMgr?.pad?.(), ax = pd ? Math.hypot(pd.axes?.[2] ?? 0, pd.axes?.[3] ?? 0) : 0; if (ax > .55 || g.inputMgr?.touch?.aim) return null }
    const P = g.player; if (!P) return null;
    const f = P.facing ?? { x: 1, y: 0 }, fl = Math.hypot(f.x, f.y) || 1, fx = f.x / fl, fy = f.y / fl, D = g.dungeon;
    const E = g.enemies?.getChildren?.().filter(p => p.active && !p.dead) ?? []; g.boss && g.boss.active && !g.boss.dead && E.push(g.boss);
    let b = null, bs = 1e9;
    for (const p of E) {
      const dx = p.x - P.x, dy = p.y - P.y, m = Math.hypot(dx, dy) || 1; if (m > 320) continue;
      if (m > 40 && D?.hasLineOfSight && !D.hasLineOfSight(P.x, P.y, p.x, p.y)) continue;      // parede no caminho: não é alvo
      const c = (dx * fx + dy * fy) / m, sc = m * (c > .34 ? 1 : c > -.2 ? 1.8 : 2.8); sc < bs && (bs = sc, b = p) }
    __aimDir.last = b; if (!b) return null;
    const v = b.body?.velocity ?? { x: 0, y: 0 }, tt = Math.min(.8, Math.hypot(b.x - P.x, b.y - P.y) / Math.max(120, spd));
    const bx = b.body?.center?.x ?? b.x, by = b.body?.center?.y ?? b.y, tx = bx + v.x * tt - P.x, ty = by + v.y * tt - P.y, l = Math.hypot(tx, ty) || 1;
    return { x: tx / l, y: ty / l };
  };
  __aimDir.last = null;
}
{
  const MIN = 24;
  Kh.prototype.overlaps = function (i, t) {
    const e = t.body?.center?.x ?? t.x, d = t.body?.center?.y ?? t.y, r = i.hostile ? i.radius : Math.max(i.radius, 6);
    const o = Math.max(t.body?.width ?? 16, i.hostile ? 0 : MIN) / 2 + r, a = Math.max(t.body?.height ?? 16, i.hostile ? 0 : MIN) / 2 + r;
    return i.x > e - o && i.x < e + o && i.y > d - a && i.y < d + a };
}
{
  const HEART = ["forest_crystal_1", "forest_crystal_2", "forest_crystal_3"];
  /* p216.369: "já passou do início": os 3 cristais da floresta, qualquer cristal de masmorra ou portal concluído no save */
  const heart = d => { try { const it = d?.player?.items || [], has = id => it.some(q => q && q.id === id), C = Object.values(__CRY)
      return HEART.every(has) || C.some(has) || (d?.campaign?.completedDungeons?.length > 0) } catch (e) { return !1 } };
  const N1 = Dn; Dn = function () { const r = N1.apply(this, arguments);
    try { const c = r?.data?.campaign; if (c && c.levelId === "forest" && (!c.roomId || c.roomId === "despertar") && heart(r.data)) c.roomId = "coracao" } catch (e) {}
    return r };
  const SR = __safeRoomId; __safeRoomId = function (c) { const r = SR.apply(this, arguments);
    try { if ((r == null || r === "despertar") && c?.levelId === "forest" && !c.level?.endless && (__forestCount(c) >= 3 || __forestEvidence(c))) return "coracao" } catch (e) {}
    return r };
}

/* p216.369: voltar ao Coração da Floresta SEMPRE cura. A cura de __hubSetup rodava uma vez, no meio do create: coisas que vêm
   depois (recálculo de atributos/equipamento, HUD inicial, estado carregado da fase anterior) podiam deixar a vida pela metade.
   Agora, depois que a cena termina de montar, a vida e o recurso são enchidos de novo (logo, e de novo em 0,4 s e 1,2 s). */
{ const C1 = Sd.prototype.create;
  Sd.prototype.create = function () { const r = C1.apply(this, arguments);
    try { const S = this, d = S.sys.settings.data || {};
      if (S.level?.id === "forest" && d.hubReturn && !d.restore) {
        const heal = () => { try { const P = S.player; if (!S.scene.isActive() || !P || P.dead) return; S.stats?.recompute?.();
          P.hp = P.maxHp; if (S.resource) S.resource.current = S.resource.max;
          S.game.events.emit("hud:hp", P.hp, P.maxHp); S.resource && S.game.events.emit("hud:resource", S.resource.current, S.resource.max) } catch (e) {} };
        heal(); for (const t of [400, 1200]) S.time.delayedCall(t, heal) } } catch (e) { console.warn("[cura] floresta", e) }
    return r } }
