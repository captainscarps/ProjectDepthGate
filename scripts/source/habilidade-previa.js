/* ══ p216.150 — a habilidade inteira animada na carta de escolha (nível novo) ═══════════════════════════════════════
   A carta (hud-barras.js) já mostrava o herói fazendo o golpe; agora a janela mostra a habilidade como ela é na luta:
   o efeito em pixel art (fx-herois), o projétil de verdade (textura e cor) e o bicho invocado (esqueleto, cão, águia),
   no mesmo tempo da animação do jogo (__SKH_MAP / __SKH_FX em herois-skills.js). Passivas continuam com o ícone. */
const __HPV_ROWS = {"archer":{"atk":0,"cast":1,"multi":2,"charge":3,"repulse":4,"fence":5},"berserker":{"atk":0,"cast":1,"draw":2,"spin":3,"slam":4,"parry":5,"kiai":6},"druid":{"atk":0,"cast":1,"roots":2,"call":3,"howl":4},"hunter":{"atk":0,"cast":1,"aim":2,"double":3,"trap":4,"whistle":5},"mage":{"atk":0,"cast":1,"bolt":2,"nova":3,"ice":4},"necromancer":{"atk":0,"cast":1,"summon":2,"reap":3,"armor":4},"rogue":{"atk":0,"cast":1,"fan":2,"stab":3,"smoke":4,"blades":5,"mark":6},"shaman":{"atk":0,"cast":1,"roots":2,"darts":3,"dance":4,"claw":5},"warrior":{"atk":0,"slam":1,"bash":2,"draw":3,"spin":4,"quake":5,"cry":6}};
const __HPV_MIN = { NECRO_SERVANT: "necro-servant", HUNTER_HOUND: "hunter-hound", SKELETON: "mk3e-skeleton", SHAMAN_WOLF: "shaman-wolf" };
function __hpvCls(S) { return String(S?.classDef?.id || window.__heroCls || S?.game?.registry?.get?.("hub:classId") || "WARRIOR").toUpperCase() }
function __hpvSheet(U, S, cls) {
  const c = (typeof __SKH_CLS !== "undefined" && __SKH_CLS[cls]?.[0]) || cls.toLowerCase(), rows = __HPV_ROWS[c];
  const V = S?.playerVisual, k1 = V?.animPrefix ? V.animPrefix + "-sk" : null;
  if (k1 && U.textures.exists(k1)) return { k: k1, rows: V.mk2Layout?.sk?.rows || rows };
  for (const t of [1, 0, 2, 3, 4]) { const k = `mk4b-${c}-t${t}-sk`; if (U.textures.exists(k)) return { k, rows } }
  return null;
}
/* completa a janela em arco da carta (hud-barras.js, p216.120) com a habilidade inteira: o herói um pouco menor e à
   esquerda faz o golpe, o projétil sai da mão, o efeito acontece onde acontece no jogo e o bicho invocado aparece.
   Só a carta escolhida anima; as outras mostram o 1º quadro. */
function __hpvBuild(U, S, id, c, sp, A, g) {
  const d = (typeof Ye !== "undefined" && Ye[id]) || null, cls = __hpvCls(S); if (!d) return null;
  const FXc = (typeof __SKH_FX !== "undefined" && __SKH_FX[cls]) || {};
  const isProj = !!d.projectile, F = FXc[id] || (d.type === "buff" ? FXc._buff : null) || (isProj ? FXc._proj : null);
  const { wx, wb, ww, wh } = g, hs = wh * .8 / 128, k = hs / .5, hx = wx - ww * .17, fy = wb - 2;
  sp.setScale(hs).setPosition(hx, fy + 4 * (hs / .8));
  const add = o => { c.addAt(o, c.list.indexOf(sp) + 1); return o };
  const pk = d.projectile?.texture, proj = [];
  if (isProj && pk && U.textures.exists(pk)) { const n = d.type === "multi-projectile" ? Math.min(3, d.count || 3) : 1;
    for (let i = 0; i < n; i++) { const p = add(U.add.image(0, 0, pk).setVisible(!1).setScale((pk === "proj-arrow" ? .75 : .65) * k)); d.projectile.tint && p.setTint(d.projectile.tint); proj.push(p) } }
  let fx = null, fm = null;
  if (F && typeof __FXH !== "undefined" && __FXH[F[0]] && U.textures.exists("fxh-" + F[0])) { fm = __FXH[F[0]]; fx = add(U.add.sprite(0, 0, "fxh-" + F[0], 0).setVisible(!1).setScale(Math.min(F[3] * k, ww * .62 / fm.w, wh * .7 / fm.h))) }
  let mini = null; const mk0 = d.minion?.type && __HPV_MIN[d.minion.type], mk = mk0 && U.textures.exists(mk0 + "-v2") ? mk0 + "-v2" : mk0, ek = d.type === "eagle" ? "druid-eagle" : mk;
  if (ek && U.textures.exists(ek)) { const fh = U.textures.get(ek).get(0).height || 64; mini = add(U.add.sprite(wx + ww * .25, fy, ek, 0).setOrigin(.5, .95).setAlpha(0)); const bb = (() => { try { const f = U.textures.get(ek).get(0), cv = document.createElement("canvas"); cv.width = f.width; cv.height = f.height; const x = cv.getContext("2d"); x.drawImage(f.source.image, f.cutX, f.cutY, f.width, f.height, 0, 0, f.width, f.height); const D = x.getImageData(0, 0, f.width, f.height).data; let t = f.height, b = 0; for (let y = 0; y < f.height; y++) for (let xx = 0; xx < f.width; xx++) if (D[(y * f.width + xx) * 4 + 3] > 20) { t = Math.min(t, y); b = Math.max(b, y) } return Math.max(8, b - t + 1) } catch (e) { return fh * .6 } })();
    mini.setScale(Math.min(2.2 * k, wh * (d.type === "eagle" ? .22 : .4) / bb)) }
  const formK = d.type === "shapeshift" && d.form ? `mk4b-druid-${d.form}` : null, hasForm = formK && U.textures.exists(formK);
  const N = A.frames.length, T_H = N / 13, rel = T_H * .55, tProj = isProj ? .3 : 0, fxDur = fm ? fm.n / fm.fps : 0;
  const tFx = !F ? 0 : F[1] === "j" ? rel + tProj : F[2] < 0 ? .45 : F[2] + .05;
  const LOOP = Math.max(T_H + .45, (F ? tFx + fxDur : 0) + .3, mini || hasForm ? 2.2 : 0) + .5;
  const pos = () => { const [, w, , , dx, dy] = F;
    return w === "j" ? [wx + ww * .36, fy - wh * .33] : w === "a" ? [wx + ww * .28, fy - 3] : [Math.min(wx + ww * .36, hx + dx * k), Math.min(fy - 4, fy + dy * k)] };
  let t0 = null;
  return {
    still() { t0 = null; sp.texture.key !== A.key && sp.setTexture(A.key); sp.setFrame(A.frames[0]); proj.forEach(p => p.setVisible(!1)); fx?.setVisible(!1); mini?.setAlpha(0) },
    tick(now) {
      t0 ??= now; const t = ((now - t0) / 1000) % LOOP;
      if (hasForm && t > tFx + .1 && t < LOOP - .4) { sp.texture.key !== formK && sp.setTexture(formK, 0); sp.setFrame(Math.floor(t * 7) % 4) }
      else { sp.texture.key !== A.key && sp.setTexture(A.key); sp.setFrame(A.frames[t < T_H ? Math.min(N - 1, Math.floor(t * 13)) : t < T_H + .3 ? N - 1 : 0]) }
      proj.forEach((p, i) => { const on = t >= rel && t < rel + tProj; p.setVisible(on); if (!on) return; const q = (t - rel) / tProj, a = (i - (proj.length - 1) / 2) * .25;
        p.setPosition(hx + ww * .12 + q * ww * .42 * Math.cos(a), fy - wh * .33 + q * wh * .3 * Math.sin(a)).setRotation(a) });
      if (fx) { const on = t >= tFx && t < tFx + fxDur; fx.setVisible(on); if (on) { const [x, y] = pos(); fx.setPosition(x, y).setOrigin(fm.ax / fm.w, fm.ay / fm.h).setFrame(Math.min(fm.n - 1, Math.floor((t - tFx) * fm.fps))) } }
      if (mini) { const a0 = tFx + .1, on = t >= a0 && t < LOOP - .35; mini.setAlpha(on ? Math.min(1, (t - a0) / .25) : 0);
        if (d.type === "eagle") mini.setPosition(wx + ww * .2 + Math.sin(t * 3) * ww * .1, fy - wh * .55 + Math.sin(t * 5) * 2); else mini.setY(fy - Math.abs(Math.sin(t * 6)) * 1.5) }
    }
  };
}
if (typeof __SPPanel !== "undefined" && !__SPPanel.prototype.__hpv) {
  __SPPanel.prototype.__hpv = 1;
  const D0 = __SPPanel.prototype.draw, C0 = __SPPanel.prototype.close;
  __SPPanel.prototype.draw = function () {
    const r = D0.apply(this, arguments);
    try {
      const U = this.U, S = this.gs(); this.__pv = [];
      if (this.q?.kind === "nm" || !this.__anims?.length) return r;
      for (const a of this.__anims) {
        const c = a.sp.parentContainer, i = this.cards.indexOf(c); if (i < 0) continue;
        const fr = c.list.find(o => o.texture?.key === "hb-carta"), sc = fr ? fr.scaleX : 1, L = (px, py) => [(px - 76) * sc, (py - 120.5) * sc];
        const [wx, wb] = L(76.5, 143), g = { wx, wb, ww: 71 * sc, wh: 93 * sc };
        const pv = __hpvBuild(U, S, this.opts[i].id, c, a.sp, a.A, g); pv && this.__pv.push({ pv, i });
      }
      if (this.__pv.length) {
        clearInterval(this.__anim); this.__anim = null;          // a animação da carta passa a ser esta (herói + efeito)
        this.__pvU && U.events.off("update", this.__pvU);
        this.__pvU = () => { if (!this.root?.active) return; const now = performance.now(); for (const P of this.__pv) { try { P.i === this.sel ? P.pv.tick(now) : P.pv.still() } catch (e) {} } };
        U.events.on("update", this.__pvU);
      }
    } catch (e) { console.warn("prévia de habilidade", e) }
    return r;
  };
  __SPPanel.prototype.close = function () { try { this.__pvU && this.U.events.off("update", this.__pvU); this.__pvU = null; this.__pv = [] } catch (e) {} return C0.apply(this, arguments) };
}
window.__hpvBuild = __hpvBuild;
