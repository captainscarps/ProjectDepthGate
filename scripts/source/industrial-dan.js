/* ══ "O Engenheiro da Industrial City" — a missão do Dan (p216.404) ═══════════════════════════════════════════════════
   • Depois do 3º cristal (ou mais tarde, se houver outra missão que ocupe o herói) o Dan aparece no centro do Coração da
     Floresta pedindo ajuda. Depois vai sozinho para a frente do portal do Jardim Escondido e espera: o herói decide quando ir.
   • Na cidade ele GUIA: vai na frente até cada ponto (praça → usina → porto → casa dele → fábricas → portão → Fundição),
     espera o herói, comenta o caminho e luta ao lado dele. Quem entrar sem ter falado com ele o encontra na Estação.
   • Com metade da vida o Golem prende o Dan numa garra; vencer o Golem o solta e o libera no Modo Infinito (q_dan = 2).
   q_dan: 0 nada · 1 já pediu ajuda (espera no portal) · 2 cidade salva. Antes disso o Dan vinha da missão do Brokk (quem já tinha, continua com ele). */
const __DAN = {
  get(S) { try { return __Q.get(S, "dan", 0) || 0 } catch (e) { return 0 } }, set(S, v) { try { __Q.set(S, "dan", v) } catch (e) {} },
  D: (t, e = "talk") => ({ who: "hero-dan", name: "DAN", expr: e, text: t }), H: (S, t, e) => __Q.H(S, t, e || "talk"),
  /* missões que levam o herói para outro lugar: o Dan espera terminarem */
  ocupado(S) { try { if (__Q.n(S) >= 6) return !1; const f = k => __WQ.f(S, k); if (f("wqCrQ") && !f("wqCrDone")) return !0; if (f("wqRev") && !f("wqCure")) return !0; if (__Q.get(S, "irm") === 1) return !0; if ([1].includes(__Q.get(S, "navio"))) return !0; return !1 } catch (e) { return !1 } },
};
/* ── caminho: grade de 16 px + campo de distância a partir do destino ── */
function __navGrade(S, mx = 8, my = 6, sem = null) { const D = S.dungeon, W = D.cols * 2, H = D.rows * 2, B = new Uint8Array(W * H);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) D.isWallAtWorld(x * 16 + 8, y * 16 + 8) && (B[y * W + x] = 1);
  for (const z of D.solids?.getChildren?.() || []) { const b = z.body; if (!b || !b.enable || b.width > 1200) continue; for (let y = Math.max(0, Math.floor((b.y - my + 1) / 16)); y <= Math.min(H - 1, Math.floor((b.bottom + my - 1) / 16)); y++) for (let x = Math.max(0, Math.floor((b.x - mx + 1) / 16)); x <= Math.min(W - 1, Math.floor((b.right + mx - 1) / 16)); x++) { const cx = x * 16 + 8, cy = y * 16 + 8; if (cx > b.x - mx && cx < b.right + mx && cy > b.y - my && cy < b.bottom + my) B[y * W + x] = 1 } }
  if (sem) { /* só vale o chão ligado a estes pontos: o miolo da água e os vãos fechados ficam de fora (ninguém nasce nem anda lá) */
    const V = new Uint8Array(W * H), Q = new Int32Array(W * H); let h = 0, t = 0; for (const [x, y] of sem) { const c = x / 16 | 0, r = y / 16 | 0; for (let k = 0, ok = 0; k < 25 && !ok; k++) { const X = c + [0, 1, -1, 2, -2][k % 5], Y = r - [0, 1, -1, 2, -2][k / 5 | 0]; if (X < 0 || Y < 0 || X >= W || Y >= H) continue; const i = Y * W + X; if (!B[i]) { ok = 1; V[i] || (V[i] = 1, Q[t++] = i) } } }
    while (h < t) { const c = Q[h++], x0 = c % W; for (const [n, ok] of [[c - 1, x0 > 0], [c + 1, x0 < W - 1], [c - W, c >= W], [c + W, c < W * H - W]]) ok && !B[n] && !V[n] && (V[n] = 1, Q[t++] = n) } if (t > 60) for (let i = 0; i < W * H; i++) V[i] || (B[i] = 1) }
  const livre = (x, y) => { const c = x / 16 | 0, r = y / 16 | 0; return c >= 0 && r >= 0 && c < W && r < H && !B[r * W + c] };
  const perto = (x, y, R = 6) => { if (livre(x, y)) return [x, y]; for (let k = 1; k <= R; k++) for (let a = 0; a < 16; a++) { const X = x + Math.cos(a * .3927) * k * 16, Y = y + Math.sin(a * .3927) * k * 16; if (livre(X, Y)) return [X, Y] } return null };
  const campo = (x, y) => { const g = perto(x, y); if (!g) return null; const F = new Int32Array(W * H).fill(-1), Q = new Int32Array(W * H); let h = 0, t = 0; const s = (g[1] / 16 | 0) * W + (g[0] / 16 | 0); F[s] = 0; Q[t++] = s;
    while (h < t) { const c = Q[h++], x0 = c % W; for (const [n, ok] of [[c - 1, x0 > 0], [c + 1, x0 < W - 1], [c - W, c >= W], [c + W, c < W * H - W]]) if (ok && !B[n] && F[n] < 0) { F[n] = F[c] + 1; Q[t++] = n } }
    return { F, x: g[0], y: g[1], em: (px, py) => { const q = perto(px, py, 3); return q ? F[(q[1] / 16 | 0) * W + (q[0] / 16 | 0)] : -1 }, passo: (px, py) => { const q = perto(px, py, 3); if (!q) return null; const c = q[0] / 16 | 0, r = q[1] / 16 | 0; let b = F[r * W + c], bx = c, by = r; if (b < 0) return null; if (b === 0) return [g[0], g[1]];
      let mx = c, my = r; for (let k = 0; k < 5; k++) { let m = b, nx = mx, ny = my; for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) { const X = mx + dx, Y = my + dy; if (X < 0 || Y < 0 || X >= W || Y >= H) continue; const v = F[Y * W + X]; if (v < 0 || v >= m) continue; if (dx && dy && (B[my * W + X] || B[Y * W + mx])) continue; m = v; nx = X; ny = Y } if (m >= b) break; b = m; mx = nx; my = ny; if (k === 1) { bx = mx; by = my } } if (bx === c && by === r) { bx = mx; by = my } return [bx * 16 + 8, by * 16 + 8] } } };
  return { livre, perto, campo } }
/* ── o Dan em cena: corpo, sombra pela silhueta, luta e guia ── */
function __danNasce(S, x, y, pronto) {
  const cria = () => { if (!S.sys?.isActive?.() || S.__danN) return; try { __hiAnims(S, "mk4b-dan", "dan") } catch (e) {}
    const A = S.anims, T = "mk4b-dan", mk = (k, f, r, rp) => A.exists(k) || A.create({ key: k, frames: f.map(frame => ({ key: T, frame })), frameRate: r, repeat: rp }); mk("dan-preso", [27, 28], 3, -1);
    const K = "mk4b-dan-t0-sk", mg = (k, f, r, rp) => A.exists(k) || A.create({ key: k, frames: f.map(frame => S.textures.exists(K) ? { key: K, frame } : { key: T, frame: frame < 8 ? 18 + Math.min(4, frame) : 31 + Math.min(2, frame - 8) }), frameRate: r, repeat: rp }); mg("dan-golpe", [0, 1, 2, 3, 4, 5], 15, 0); mg("dan-pesado", [1, 8, 9, 10, 11, 12, 13], 15, 0); mg("dan-conserta", [8, 9, 10, 11, 12, 11, 10, 11, 12], 8, -1);
    const sc = .488, s = S.add.sprite(x, y, T, 0).setOrigin(.5, 118 / 128).setScale(sc).setDepth(y), sh = S.add.sprite(x, y, T, 0).setOrigin(.5, 118 / 128).setScale(sc, -sc * .42).setTint(0x000000).setAlpha(.3).setAngle(-9).setDepth(1);
    const N = S.__danN = { s, sh, nav: __navGrade(S), alvo: null, campo: null, modo: "espera", cd: 0, v: 0, x, y, mira: null };
    const z = N.z = S.add.zone(x, y, 40, 40); z.interactLabel = null; z.hintUp = 66; z.interact = () => { if (!S.uiOpen && !S.player?.dead) N.conversa?.() }; S.dungeon.objects.push(z);
    N.toca = k => { const q = k.startsWith("dan-") ? k : "mk4b-dan-" + k; N.hd = null; s.anims.timeScale = 1; (s.anims.currentAnim?.key !== q || !s.anims.isPlaying) && A.exists(q) && s.play(q) }; N.toca("idle");
    N.olha = (px, py) => { const t = S.time.now; if (t > (N.olhaT || 0)) { N.olhaT = t + 220; N.rumo = __danRumo(N.rumo, px - N.x, py - N.y) } __danPara(N) };
    N.vai = (gx, gy, ao) => { N.campo = N.nav.campo(gx, gy); N.alvo = N.campo ? { x: N.campo.x, y: N.campo.y, ao } : null; N.modo = "guia"; N.chegou = 0 };
    N.poe = (px, py) => { const q = N.nav.perto(px, py, 8) || [px, py]; N.x = q[0]; N.y = q[1]; s.setPosition(N.x, N.y) };
    N.some = () => { S.events.off("update", U); for (const q of [s, sh, z]) q.destroy(); N.mira?.destroy(); const i = S.dungeon?.objects?.indexOf(z) ?? -1; i >= 0 && S.dungeon.objects.splice(i, 1); S.__danN = null };
    const U = (t, dt) => { try { __danTick(S, N, Math.min(dt || 16, 50)) } catch (e) { console.warn("[dan]", e) } }; S.events.on("update", U); S.events.once("shutdown", () => { S.events.off("update", U); S.__danN = null }); pronto?.(N) };
  const F = ["mk4b-dan", "mk4b-dan-t0-dirs", "mk4b-dan-t0-sk"], falta = F.filter(k => !S.textures.exists(k));
  if (!falta.length) return void S.time.delayedCall(80, cria);   // dentro do create a cena ainda não está ativa: vindo da floresta, a folha já carregada fazia o Dan não aparecer na cidade
  try { __hBypass++; try { for (const k of falta) { const d = __HDEF.get(k); S.load.spritesheet(k, d.url, d.cfg) } } finally { __hBypass-- } S.load.once("complete", cria); S.load.start() } catch (e) { console.warn("[dan] folha", e) }
}
function __danAnda(N, tx, ty, v, dt) { const dx = tx - N.x, dy = ty - N.y, d = Math.hypot(dx, dy); if (d < 2) return !1; const m = Math.min(d, v * dt / 1e3), sx = dx / d * m, sy = dy / d * m, L = N.nav.livre, preso = !L(N.x, N.y), X0 = N.x, Y0 = N.y; let ok = !1;
  if (preso || L(N.x + sx, N.y + sy)) { N.x += sx; N.y += sy; ok = !0 } else if (L(N.x + sx, N.y)) { N.x += sx; ok = Math.abs(sx) > .1 } else if (L(N.x, N.y + sy)) { N.y += sy; ok = Math.abs(sy) > .1 }
  const ax = N.x - X0, ay = N.y - Y0, pd = Math.hypot(ax, ay); if (ok && pd > .05) { const k = Math.min(1, dt / 110); N.vx = (N.vx || 0) + (ax / pd - (N.vx || 0)) * k; N.vy = (N.vy || 0) + (ay / pd - (N.vy || 0)) * k; N.rumo = __danRumo(N.rumo, N.vx, N.vy); __danPasso(N, pd, v) }
  return ok }
/* direções (folha dan-pack-dirs, a mesma do Dan jogável): linhas 0 frente, 1 costas, 2 diagonal de frente, 3 diagonal de costas; +4 correndo.
   row null = perfil. As folgas evitam que ele pisque entre duas direções. */
function __danRumo(R, vx, vy) { const n = Math.hypot(vx, vy); if (n < .2) return R || { row: null, sg: 1 }; const ax = Math.abs(vx) / n, pr = R ? R.row : null, wV = pr === 0 || pr === 1, wD = pr === 2 || pr === 3, vert = ax < (wV ? .47 : .36), side = ax > (wD ? .95 : R && pr == null ? .84 : .9);
  return vert ? { row: vy > 0 ? 0 : 1, sg: R?.sg ?? 1 } : { row: side ? null : vy > 0 ? 2 : 3, sg: ax < .12 ? R?.sg ?? 1 : vx < 0 ? -1 : 1 } }
const __danDirs = (N, f) => { const s = N.s, k = "mk4b-dan-t0-dirs"; if (!s.scene.textures.exists(k)) return !1; s.anims.stop(); s.setTexture(k, f); s.setFlipX(N.rumo.sg < 0); return !0 };
function __danPasso(N, pd, v) { const corre = v > (N.corre ? 128 : 136), R = N.rumo; N.corre = corre;
  if (R.row == null || !N.s.scene.textures.exists("mk4b-dan-t0-dirs")) { N.toca(corre ? "run" : "walk"); N.s.anims.timeScale = corre ? v / 215 : v / 118; N.s.setFlipX(R.sg < 0); return }
  if (N.hd !== R.row) { N.hd == null && (N.passo = 0); N.hd = R.row } N.passo = (N.passo || 0) + pd; __danDirs(N, (R.row + (corre ? 4 : 0)) * 9 + 1 + Math.floor(N.passo / (corre ? 15 : 10)) % 8) }
function __danPara(N) { const R = N.rumo ||= { row: null, sg: 1 }; N.vx = N.vy = 0; if (R.row == null) { N.toca("idle"); N.s.setFlipX(R.sg < 0); return } N.hd = R.row; __danDirs(N, R.row * 9) || N.toca("idle") }
function __danTick(S, N, dt) {
  const P = S.player, s = N.s; if (!P || !s.active) return; const dH = Math.hypot(P.x - N.x, P.y - N.y), sinc = () => { s.setPosition(N.x, N.y - (N.alto || 0)).setDepth(N.y); N.sh.setPosition(N.x, N.y - 5).setTexture(s.texture.key, s.frame.name).setFlipX(s.flipX).setVisible(s.visible); N.sh.alpha = .3 * s.alpha; N.z.setPosition(N.x, N.y); N.z.interactLabel = N.conversa && N.modo !== "preso" ? __ID.L("Falar com o Dan", "Talk to Dan") : null };
  N.mira?.setVisible(!1); if (N.modo === "preso") { N.toca("dan-preso"); return sinc() } if (S.uiOpen || P.dead) { N.bate > 0 || N.olha(P.x, P.y); return sinc() }
  if (N.bate > 0) { N.bate -= dt; return sinc() } N.cd -= dt;
  /* luta */
  let tg = null, bd = 1e9; for (const e of [...(S.enemies?.getChildren?.() || []), S.boss]) { if (!e?.active || e.dead || (e.hp ?? 1) <= 0) continue; const a = Math.hypot(e.x - P.x, e.y - P.y), d = Math.hypot(e.x - N.x, e.y - N.y); if (a < 230 && d < 260 && d < bd) { bd = d; tg = e } }
  if (tg) { const al = tg === S.boss ? 62 : 44, ld = N.x < tg.x ? -1 : 1, ex = tg.x, ey = tg.y + (tg.isFlying ? 10 : 6); if (Math.abs(ex - N.x) < al && Math.abs(ey - N.y) < 26) { N.rumo = { row: null, sg: ex < N.x ? -1 : 1 }; if (N.cd > 0) { __danPara(N); return sinc() }
      N.cd = 950; N.golpes = (N.golpes || 0) + 1; const forte = N.golpes % 3 === 0; N.bate = forte ? 470 : 400; N.hd = null; s.anims.timeScale = 1; s.setFlipX(ex < N.x); s.play(forte ? "dan-pesado" : "dan-golpe"); S.time.delayedCall(170, () => { if (!s.active || !tg.active || tg.dead || Math.abs(tg.x - N.x) > al + 22) return; const bs = tg === S.boss, dm = Math.max(1, Math.round(Math.max(2, (S.stats?.total?.damage || 3) * .7) * (bs ? .5 : 1))); try { tg.takeDamage(dm, null, 0) } catch (e) {} S.effects?.burstTinted?.(tg.x, tg.y - 6, 0xffd070, 8); S.effects?.floatText?.(tg.x, tg.y - 30, `${dm}`, "#f0c070", 11); S.game.audioEngine?.sfx?.("sfx-hit") }); return sinc() }
    __danAnda(N, ex + ld * (al - 10), ey, 178, dt); return sinc() }
  if (N.modo === "guia" && S.boss?.active && !S.boss.dead) N.modo = "segue";
  /* na floresta, depois do pedido: segue para o portal sem esperar o herói, e fica */
  if (N.so && N.alvo) { if (Math.hypot(N.alvo.x - N.x, N.alvo.y - N.y) < 20) { N.so = 0; N.modo = "espera"; N.conversa = () => __danDiz(S, "jardim") } else { const q = N.campo.passo(N.x, N.y); q ? __danAnda(N, q[0], q[1], 128, dt) : N.poe(N.alvo.x, N.alvo.y) } return sinc() }
  /* ficou para trás */
  if ((N.modo === "guia" || N.modo === "segue") && dH > (N.modo === "guia" ? 620 : 420)) { const q = N.nav.perto(P.x + (P.flipX ? 44 : -44), P.y + 6, 5); if (q) { N.x = q[0]; N.y = q[1]; s.setAlpha(0); S.tweens.add({ targets: s, alpha: 1, duration: 260 }) } return sinc() }
  if (N.modo === "guia" && N.alvo) { const a = N.alvo, dA = Math.hypot(a.x - N.x, a.y - N.y);
    if (dA < 20) { a.conserta ? (N.toca("dan-conserta"), s.setFlipX(P.x < N.x), N.rumo = { row: null, sg: P.x < N.x ? -1 : 1 }) : N.olha(P.x, P.y); if (dH < 150 && !N.chegou) { N.chegou = 1; a.ao?.() } }
    else { const fD = N.campo.em(N.x, N.y), fP = N.campo.em(P.x, P.y), atras = fP >= 0 && fD >= 0 && fP < fD - 4; if (dH > 230 && !atras) N.olha(P.x, P.y); else { const q = N.campo.passo(N.x, N.y); q ? __danAnda(N, q[0], q[1], atras ? 205 : dH > 150 ? 104 : 142, dt) || __danPara(N) : __danPara(N) } }
    /* seta dourada em volta do herói quando o Dan ou o destino estão longe da vista */
    if (dH > 190 || dA < 20 && dH > 150) { const m = N.mira ??= S.add.graphics().setDepth(8950), q = N.campo.passo(P.x, P.y) || [N.x, N.y], an = Math.atan2(q[1] - P.y, q[0] - P.x), R = 40 + Math.sin(S.time.now * .008) * 3; m.setVisible(!0).clear().setPosition(P.x + Math.cos(an) * R, P.y - 6 + Math.sin(an) * R).setRotation(an); m.fillStyle(0x3a1e08, .9).fillTriangle(10, 0, -6, -8, -6, 8); m.fillStyle(0xffc860, 1).fillTriangle(7, 0, -4, -5, -4, 5) }
    return sinc() }
  /* segue */
  if (N.modo === "segue") { if (dH > 62) { const lado = P.flipX ? 1 : -1, v = dH > 120 ? 190 : 128, x0 = N.x, y0 = N.y; let q = [P.x + lado * 40, P.y + 6];
      /* obstáculo no meio (banco, muro): contorna pelo caminho livre em vez de ficar empurrando */
      if (N.volta > 0) { N.volta -= dt; if (!N.cP || (N.cPT -= dt) <= 0) { N.cP = N.nav.campo(P.x, P.y); N.cPT = 500 } q = N.cP?.passo(N.x, N.y) || q }
      __danAnda(N, q[0], q[1], v, dt) || __danPara(N); if (Math.hypot(N.x - x0, N.y - y0) < v * dt / 1e3 * .5) { N.trava = (N.trava || 0) + dt; if (N.trava > 160) { N.trava = 0; N.volta = 1400; N.cP = null } } else N.trava = 0 } else N.olha(P.x, P.y); return sinc() }
  N.pose ? (N.toca(N.pose), s.setFlipX(P.x < N.x)) : N.olha(P.x, P.y); sinc();
}
/* ── falas ── */
const __danT = (S) => { const L = __ID.L, D = __DAN.D, H = (pt, en) => __DAN.H(S, L(pt, en)); return {
  pede: [D(L("Ei! Você aí, com cara de quem não foge de problema. Preciso de ajuda.", "Hey! You there, you look like someone who doesn't run from trouble. I need help.")), H("Quem é você?", "Who are you?"),
    D(L("Dan. Engenheiro. Eu mantinha as máquinas da Industrial City, a minha terra.", "Dan. Engineer. I kept the machines running in Industrial City, my hometown."), "calm"),
    D(L("Um golem de ferro tomou a fornalha. Agora as nossas caveiras-vigia atiram em quem mora lá.", "An iron golem took over the furnace. Now our own watch-skulls shoot at the people who live there."), "sadness"),
    D(L("Eu conheço cada cano daquela cidade, mas não derrubo aquela lata velha sozinho. Preciso de você.", "I know every pipe in that city, but I can't bring down that old tin can alone. I need you."))],
  espera: [D(L("O portal fica no Jardim Escondido, à direita daqui. Vou te esperar na frente dele. Venha quando estiver pronto.", "The portal is in the Hidden Garden, to the right of here. I'll wait for you in front of it. Come when you're ready."), "smile")],
  jardim: [D(L("É este. Quando estiver pronto, entre. Eu vou logo atrás.", "This is it. Step in when you're ready. I'll be right behind you."))],
  acha: [D(L("Uma pessoa! De verdade! Você veio pelo portal do jardim?", "A person! A real one! Did you come through the garden portal?"), "special"), H("Vim. O que houve com este lugar?", "I did. What happened to this place?"),
    D(L("Sou o Dan, engenheiro daqui. Um golem de ferro tomou a fornalha e virou as nossas caveiras-vigia contra nós.", "I'm Dan, the engineer here. An iron golem took over the furnace and turned our watch-skulls against us."), "sadness"), D(L("Conheço cada cano desta cidade. Me ajuda a desligar aquela lata velha?", "I know every pipe in this city. Will you help me shut down that old tin can?")), H("Mostre o caminho.", "Lead the way.")],
  chega: [D(L("Casa, doce casa. Antes o apito do trem chamava para o trabalho. Agora só as caveiras respondem.", "Home sweet home. The train whistle used to call us to work. Now only the skulls answer."), "calm"),
    D(L("O golem está na Grande Fundição, atrás de um portão que só abre com pressão de vapor. São três válvulas.", "The golem is in the Great Foundry, behind a gate that only opens with steam pressure. There are three valves.")),
    D(L("Fique perto. E cuidado: quando uma caveira abre a boca e brilha, saia da frente!", "Stay close. And careful: when a skull opens its mouth and glows, get out of the way!"), "aggression")],
  praca: [D(L("A torre do relógio. Meu avô montou o mecanismo. A porta está aberta, se quiser olhar lá dentro.", "The clock tower. My grandfather built the mechanism. The door is open, if you want a look inside."), "smile"), D(L("O portão é ali em cima. Três luzes, três válvulas. A primeira fica na usina, a oeste.", "The gate is up there. Three lights, three valves. The first one is in the steam works, to the west."))],
  usina: [D(L("Olha a válvula aí. Pode girar com força, ela é mais teimosa que eu.", "There's the valve. Turn it hard, it's more stubborn than I am.")), D(L("E a sala das caldeiras está destrancada. Deixei peça boa lá dentro.", "And the boiler room is unlocked. I left some good parts in there."), "wink")],
  porto: [D(L("O porto dos dirigíveis. Daqui saía gente para o mundo inteiro.", "The airship harbor. People left from here for the whole wide world."), "calm"), D(L("A válvula fica ali, no cais. O armazém também está aberto.", "The valve is right there, on the dock. The warehouse is open too."))],
  bairro: [D(L("Esta é a minha casa. Entra, a porta nunca teve tranca.", "This is my house. Come in, the door never had a lock."), "smile"), D(L("Meus óculos de trabalho estão na mesa. Fique com eles, vão te servir mais do que a mim.", "My work goggles are on the table. Take them, they'll serve you better than me."))],
  fabricas: [D(L("As fábricas. Trinta anos de barulho, e agora dá saudade.", "The factories. Thirty years of noise, and now I miss it."), "sadness"), D(L("Última válvula. Depois dela o portão não tem mais desculpa.", "Last valve. After this one, the gate has no more excuses."), "aggression")],
  portao: [D(L("Aberto! Do outro lado está a Fundição. E ele.", "It's open! The Foundry is on the other side. And so is he."), "special"), D(L("Quando a grade do peito acender, ele vai soltar a fornalha inteira num feixe. Corra para o lado, nunca para trás.", "When the grate on his chest lights up, he'll let the whole furnace out in one beam. Run sideways, never backwards.")), H("Vamos acabar com isso.", "Let's end this.")],
  preso: [D(L("Ele me pegou! Não pare por mim! Acerta a fornalha!", "He's got me! Don't stop for me! Hit the furnace!"), "aggression")],
  fim: [D(L("Silêncio… Escuta só. É a primeira vez em meses que esta cidade dorme.", "Silence… Just listen. It's the first time in months that this city sleeps."), "calm"), H("Acabou, Dan. Você está livre.", "It's over, Dan. You're free."),
    D(L("Achei que ia virar peça de reposição daquela lata velha. Obrigado. De verdade.", "I thought I'd end up as spare parts for that old tin can. Thank you. I mean it."), "smile"), D(L("Vou religar as caldeiras, uma por uma. Mas quando o abismo chamar, pode contar comigo. Eu levo as ferramentas.", "I'll fire the boilers up again, one by one. But when the abyss calls, count me in. I'll bring the tools."), "wink")],
  dicaV: [D(L("Gira a válvula vermelha. A pressão sobe e o portão agradece.", "Turn the red valve. The pressure rises and the gate will thank you."))], dica: [D(L("Por aqui. E olho nas bocas delas.", "This way. And keep an eye on their mouths."))],
  torre: [D(L("Parado às quatro desde o dia em que ele chegou. Puxa a alavanca. A cidade merece ouvir o sino de novo.", "Stuck at four since the day he arrived. Pull the lever. The city deserves to hear the bell again."), "sadness")],
} };
const __danDiz = (S, k, fim) => __dlg(S, __danT(S)[k], () => fim?.());
/* ── Coração da Floresta ── */
function __danFloresta(S) {
  if (__DAN.get(S) >= 2 || !__Q.camp(S)) return; const L = __ID.L, PX = 67.4 * 32, PY = 12.7 * 32;
  /* depois de pedir ajuda ele vai sozinho para a frente do portal e fica lá: quem decide quando ir é o herói */
  const jardim = N => { N.pose = null; N.so = 1; N.vai(PX - 46, PY + 8); N.conversa = () => __danDiz(S, "espera") };
  if (__DAN.get(S) === 1) { __danNasce(S, PX - 46, PY + 8, N => { N.poe(PX - 46, PY + 8); N.modo = "espera"; N.s.setFlipX(!1); N.conversa = () => __danDiz(S, "jardim") }); return }
  let n = 0; const ev = S.time.addEvent({ delay: 500, loop: !0, callback: () => { if (++n > 120) return ev.remove(); if (!S.__hubPortals || S.uiOpen || S.__danN) return; if (__Q.n(S) < 3 || __DAN.ocupado(S)) return; ev.remove();
    const [cx, cy] = __Q.hubPos(S, 0, 40), O = (S.dungeon.objects || []).filter(o => o && o.x), nav = __navGrade(S), ok = (x, y) => nav.livre(x, y) && nav.livre(x + 14, y) && nav.livre(x - 14, y) && O.every(o => Math.hypot(o.x - x, o.y - y) > 74); let p = null; for (let R = 0; R < 220 && !p; R += 22) for (let a = 0; a < 12 && !p; a++) { const x = cx + Math.cos(a * .5236) * R, y = cy + Math.sin(a * .5236) * R * .7; ok(x, y) && (p = [x, y]) } if (!p) return;
    __danNasce(S, p[0], p[1], N => { N.modo = "espera"; const ex = S.add.text(p[0], p[1] - 66, "!", { fontFamily: "Georgia, serif", fontStyle: "bold", fontSize: "20px", color: "#ffd060", stroke: "#3a1c06", strokeThickness: 4 }).setOrigin(.5).setDepth(9e3); S.tweens.add({ targets: ex, y: ex.y - 5, duration: 620, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" }); S.events.once("shutdown", () => ex.destroy());
      const pede = () => __dlg(S, [...__danT(S).pede, ...__danT(S).espera], () => { __DAN.set(S, 1); S.requestSave?.(50); ex.destroy(); jardim(N) }); N.conversa = pede;
      S.game.events.emit("ui:banner", L("ALGUÉM PEDE AJUDA NO CENTRO DA CLAREIRA", "SOMEONE IS CALLING FOR HELP IN THE CLEARING"), "#ffcf7a") }) } });
}
/* ── Industrial City ── */
function __danCidade(S) {
  const Z = S.__ic; if (!Z || __DAN.get(S) >= 2) return; const L = __ID.L, V = __ID.VALV, dv = i => [V[i][1] + 62, V[i][2] + 12], casa = __IC.portas.find(p => p[0] === "i_dan");
  const P = [["praca", 60 * 32, 58.4 * 32], ["usina", ...dv(0), 0], ["porto", ...dv(2), 2], ["bairro", casa[1] - 46, casa[2] + 34], ["fabricas", ...dv(1), 1], ["portao", 60 * 32 - 40, 39.6 * 32, 3], ["fundicao", 60 * 32, 34 * 32]];
  const sp = S.level.playerSpawn; __danNasce(S, sp.col * 32 + 60, sp.row * 32 + 8, N => { Z.dan = N; let i = -1;
    const prox = () => { do i++; while (i < P.length && P[i][3] < 3 && Z.valv[P[i][3]]?.on); if (i >= P.length) { N.modo = "segue"; return } const p = P[i];
      if (p[0] === "portao" && Z.v < 3) { const f = [0, 2, 1].find(k => !Z.valv[k].on); i = P.findIndex(q => q[3] === f); N.vai(P[i][1], P[i][2], () => espera(P[i])); return }
      N.vai(p[1], p[2], () => fala(p)) };
    const espera = p => { N.conversa = () => __danDiz(S, "dicaV"); const w = S.time.addEvent({ delay: 400, loop: !0, callback: () => { if (Z.valv[p[3]].on) { w.remove(); N.conversa = dica; S.time.delayedCall(700, () => S.__ic && prox()) } } }) };
    const fala = p => { if (p[0] === "fundicao") { N.modo = "segue"; return } const vai = () => { if (S.uiOpen) return S.time.delayedCall(500, vai); __danDiz(S, p[0], () => { if (p[3] < 3) return espera(p); if (p[0] === "portao") N.nav = __navGrade(S); S.time.delayedCall(p[0] === "bairro" ? 3500 : 300, () => S.__ic && Z.dan && !Z.dentro ? prox() : S.__ic && (Z.depois = prox)) }) }; vai() };
    const dica = () => __danDiz(S, "dica"); N.conversa = dica; N.modo = "segue"; Z.danProx = prox;
    const ini = () => { if (!S.__ic) return; if (S.uiOpen) return S.time.delayedCall(400, ini); if (S.__retoma) { i = Z.v ? 0 : -1; N.poe(S.player.x + 46, S.player.y + 6); return Z.done ? void 0 : prox() } const novo = __DAN.get(S) === 0; const seg = () => __danDiz(S, "chega", prox); if (novo) { __DAN.set(S, 1); S.requestSave?.(50); __danDiz(S, "acha", seg) } else seg() }; S.time.delayedCall(2600, ini) });
}
/* o Golem prende o Dan numa garra (metade da vida) e a vitória o solta */
function __danPreso(S) { const Z = S.__ic, N = Z?.dan; if (!N || N.modo === "preso") return; N.modo = "preso"; const g = Z.garra = S.add.image(N.x + 6, N.y - 260, "ci-p" + __IC.pg.garraC, "garraC").setScale(__IC.sc.garraC).setOrigin(.3, 1).setDepth(N.y + 3); __RM.play(S, "ci-portao", .5); S.tweens.add({ targets: g, y: N.y - 26, duration: 420, ease: "Quad.easeIn", onComplete: () => { S.cameraSys?.shake?.(.005, 200); S.effects?.burstTinted?.(N.x, N.y - 10, 0xffc060, 14);
    /* a garra o carrega para a beira da arena, onde dá para vê-lo durante a luta */
    const B = S.boss || S.player, Q = [[53.5, 18], [66.5, 18], [53.5, 25.5], [66.5, 25.5]].map(([c, l]) => N.nav.perto(c * 32, l * 32, 5)).filter(Boolean).sort((a, b) => Math.hypot(b[0] - B.x, b[1] - B.y) - Math.hypot(a[0] - B.x, a[1] - B.y)), q = Q[1] || Q[0]; if (!q) return;
    const o = { x: N.x, y: N.y, h: 0 }, U = () => { N.x = o.x; N.y = o.y; N.alto = o.h; g.active && g.setPosition(o.x + 6, o.y - 26 - o.h).setDepth(o.y + 3) };
    S.tweens.add({ targets: o, h: 54, duration: 420, ease: "Quad.easeOut", onUpdate: U, onComplete: () => S.tweens.add({ targets: o, x: q[0], y: q[1], duration: 1100, ease: "Sine.easeInOut", onUpdate: U, onComplete: () => S.tweens.add({ targets: o, h: 16, duration: 420, ease: "Quad.easeIn", onUpdate: U }) }) }) } }); S.time.delayedCall(700, () => S.__ic && !S.uiOpen && __danDiz(S, "preso")) }
function __danFim(S, depois) { const Z = S.__ic, N = Z?.dan; if (!N) return depois(); const g = Z.garra; g && S.tweens.add({ targets: g, y: g.y - 280, alpha: 0, duration: 900, onComplete: () => g.destroy() }); Z.garra = null; N.alto = 0; N.nav = __navGrade(S); N.modo = "segue"; if (Math.hypot(N.x - S.player.x, N.y - S.player.y) > 260) N.poe(S.player.x + 46, S.player.y + 6);
  const vai = () => { if (!S.__ic) return; if (S.uiOpen) return S.time.delayedCall(400, vai); __danDiz(S, "fim", () => { __DAN.set(S, 2); window.__danLiberar?.(); S.requestSave?.(50); __MS.banner(S, __ID.L("DAN, O TINKERER, LIBERADO NO MODO INFINITO!", "DAN THE TINKERER UNLOCKED IN ENDLESS MODE!"), "#ffd27a"); N.conversa = () => __danDiz(S, "fim"); S.time.delayedCall(1800, () => S.__ic && depois()) }) }; S.time.delayedCall(900, vai) }
/* diário de missões */
try { __QLIST.push({ id: "dan", title: "O Engenheiro da Industrial City", st: S => { const q = __DAN.get(S), L = __ID.L; if (!q) return null; if (q === 2) return ["done", L("A fornalha se calou. O Dan ficou para religar a cidade e agora luta com você no Modo Infinito.", "The furnace has fallen silent. Dan stayed to bring the city back to life, and now fights with you in Endless Mode.")];
    const Z = S.__ic; return ["on", Z ? (Z.v < 3 ? L(`Siga o Dan e abra as válvulas de vapor: ${Z.v}/3.`, `Follow Dan and open the steam valves: ${Z.v}/3.`) : L("Enfrente o Golem de Ferro na Grande Fundição.", "Face the Iron Golem in the Great Foundry.")) : L("O Dan espera você na frente do portal laranja, no Jardim Escondido. Vá quando quiser.", "Dan is waiting for you in front of the orange portal in the Hidden Garden. Go whenever you like.")] } });
  Object.assign(__TR.en, { "O Engenheiro da Industrial City": "The Engineer of Industrial City" }) } catch (e) { console.warn("[dan] diário", e) }
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments); try { if (__Q.camp(this)) { if (this.level?.id === "industrial") __danCidade(this); else if (this.level?.id === "forest") this.time.delayedCall(700, () => { try { this.scene.isActive() && __danFloresta(this) } catch (e) { console.warn("[dan] floresta", e) } }) } } catch (e) { console.warn("[dan]", e) } return r } }
try { window.__danDbg = { anda: __danAnda, Q: __Q, nav: __navGrade, DAN: __DAN, fim: __danFim, preso: __danPreso, T: __danT } } catch (e) {}
