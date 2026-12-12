/* ══ Capitão Scarps jogável no modo infinito (p216.311) ═══════════════════════════════════════════════════════════
   • Por baixo é o Samurai (classe BERSERKER: mesmos golpes, Espírito e habilidades) com o visual do capitão: folhas
     berserker-scarps-body/-dirs/-sk.png (em alta: quadros de 192, desenhados com 2/3 da escala) (golpes de âncora; scripts/gerar_scarps.py + build_scarps.py) e retrato
     heroes-p/scarps-hud.png e falas heroes-p/scarps-p-<expressão>.png (arte do Rafael). Ligado por registry "hero:scarps" só no modo infinito.
   • Papagaio: voa ao lado do capitão e busca sozinho os montes de ouro do chão por perto (scarps-papagaio.png).
   • +15% de ouro (getBlessingBonus("goldMult")).
   • Desbloqueio: terminar a missão do Corvo do Mar na campanha de primeira, sem morrer (navio e fenda). Morrer na
     missão marca o espaço de campanha (depthgate:scarps:falhou:<slot>); uma campanha nova no espaço limpa a marca.
     Liberado fica em depthgate:scarps (vale para todos os espaços). Teste: window.__scarpsLiberar().
   • Tela de escolha do infinito: 10º herói da lista ("SCARPS", só enquanto a tela está aberta), com a mensagem de
     herói exclusivo do modo infinito; ao escolher, entra como BERSERKER com "hero:scarps". */
const __SC_KEY = "depthgate:scarps", __SC_FAIL = sl => "depthgate:scarps:falhou:" + sl, __SC_SHEET = "mk4b-berserker-scarps";
const __SC_NAME0 = __HN.BERSERKER;
const __scLib = () => { try { return localStorage.getItem(__SC_KEY) === "1" } catch (e) { return !1 } };
const __scOn = S => { try { const R = S?.game?.registry; return !!R && R.get("hero:scarps") === !0 && R.get("mode") === "endless" } catch (e) { return !1 } };
window.__scarpsLiberar = () => { try { localStorage.setItem(__SC_KEY, "1") } catch (e) {} };
window.__scarpsOn = __scOn;
/* p216.316: quem já tinha terminado a missão do navio antes desta regra existir (em qualquer espaço de campanha, com
   qualquer herói) ganha o capitão: conquista "Mar Revolto" (depthgate:ach) ou qualquer registro do jogo com a missão
   concluída (q_navio ≥ 2 ou navioCp.p ≥ 9). O desbloqueio fica em depthgate:scarps, fora dos saves — começar outra
   campanha, trocar de herói ou apagar um espaço não tira. */
function __scRetro() {
  if (__scLib()) return !0;
  try {
    const A = JSON.parse(localStorage.getItem("depthgate:ach") || "{}") || {};
    if (A.ACH_SHIP) { window.__scarpsLiberar(); return !0 }
    for (const k of Object.keys(localStorage)) {
      if (!k.startsWith("depthgate:")) continue;
      const v = localStorage.getItem(k); if (!v || v.length > 3e6 || !/q_navio|navioCp/.test(v)) continue;
      try { const o = JSON.parse(v), q = +(o?.q_navio ?? o?.story?.q_navio ?? 0), cp = +(o?.navioCp?.p ?? 0);
        if (q >= 2 || cp >= 9) { window.__scarpsLiberar(); return !0 } } catch (e) {}
    }
  } catch (e) {}
  return !1;
}
try { __scRetro() } catch (e) {}
{const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath("");
  /* p216.313: folhas em alta (quadros de 192 = 1,5×); o jogo desenha com 2/3 da escala (Qe.update abaixo) */
  for (const suf of ["", "-dirs", "-sk"]) { const k = __SC_SHEET + suf; this.textures.exists(k) || L.spritesheet(k, `assets/pixel-art/characters/berserker-scarps${suf || "-body"}.png`, { frameWidth: 192, frameHeight: 192 }) }
  this.textures.exists("scarps-papagaio") || L.spritesheet("scarps-papagaio", "assets/pixel-art/characters/scarps-papagaio.png", { frameWidth: 64, frameHeight: 64 });
  this.textures.exists("hero-scarps-hud") || L.image("hero-scarps-hud", "assets/pixel-art/heroes-p/scarps-hud.png");
  for (const e of __HPE) this.textures.exists(`hero-scarps-p-${e}`) || L.image(`hero-scarps-p-${e}`, `assets/pixel-art/heroes-p/scarps-p-${e}.png`);
  L.setPath(op) } catch (e) {} return r }}
/* ── visual: a folha do capitão no lugar da do Samurai (como as armaduras únicas da forja) ── */
function __scSheet(sc) {
  if (!sc.textures.exists(__SC_SHEET)) return null;
  try { sc.textures.get(__SC_SHEET).setFilter(j.Textures.FilterMode.NEAREST) } catch (e) {}
  const base = "mk4b-berserker-t0-";
  for (const A0 of sc.anims.anims?.getArray?.() ?? []) {
    if (!A0.key.startsWith(base)) continue;
    const nk = __SC_SHEET + "-" + A0.key.slice(base.length);
    sc.anims.exists(nk) || sc.anims.create({ key: nk, frames: A0.frames.map(f => ({ key: __SC_SHEET, frame: f.frame.name })), frameRate: A0.frameRate, repeat: A0.repeat });
  }
  return __SC_SHEET;
}
{const SK0 = __skinFor; __skinFor = function (scene, skin, classId, eq) {
  try { if (skin && classId === "BERSERKER" && __scOn(scene) && scene?.sys?.settings?.key !== "MainMenu") { const k = __scSheet(scene); if (k) return { ...skin, sheet: k } } } catch (e) {}
  return SK0.apply(this, arguments) }}
{const U0 = Qe.prototype.update; Qe.prototype.update = function () {
  const r = U0.apply(this, arguments);
  try { const m = this.mk2; if (m && String(m.texture?.key || "").startsWith(__SC_SHEET) && this.mk2Scale) { const t = this.mk2Scale * 128 / 192; Math.abs(Math.abs(m.scaleY) - t) > 1e-3 && m.setScale(t) } } catch (e) {}
  return r }}
{const HR = __hrPor; __hrPor = function (sc, img, key, s0) {
  try { if (/^mk4b-berserker/.test(key || "") && __scOn(sc) && sc.textures.exists("hero-scarps-hud")) { img.setTexture("hero-scarps-hud"); img.setCrop(); img.setOrigin(.5).setDisplaySize(44, 44); return img } } catch (e) {}
  return HR.apply(this, arguments) }}
/* p216.312: falas do herói com os retratos do capitão (calm, talk, smile, sadness, aggression, special) */
{const D0 = __dlg; __dlg = function (S, list, done) {
  try { if (__scOn(S)) list = (list || []).map(e => { if (!e) return e; const w = String(e.who || "").toLowerCase(), nm = String(e.name || "").toUpperCase().trim();
    return (w === "hero-berserker" || (!w && (e.isHero || nm === "HERÓI" || nm === "HEROI" || nm === "HERO" || nm === String(__SC_NAME0).toUpperCase() || nm === "CAPITÃO SCARPS"))) ? { ...e, who: "hero-scarps" } : e }) } catch (e) {}
  return D0.call(this, S, list, done) }}
/* ── nome, ouro a mais e papagaio na fase ── */
{const C0 = Sd.prototype.create; Sd.prototype.create = function () {
  const on = __scOn(this); if (on) __HN.BERSERKER = "Capitão Scarps"; else if (__HN.BERSERKER === "Capitão Scarps") __HN.BERSERKER = __SC_NAME0;
  try { for (const lg in Rs) { const o = Rs[lg]; o.__scCls0 ??= o["class.BERSERKER"]; if (on) o["class.BERSERKER"] = "Berserker"; else if (o["class.BERSERKER"] === "Berserker") o["class.BERSERKER"] = o.__scCls0 } } catch (e) {}
  const r = C0.apply(this, arguments);
  try { this.__scP = null; if (on) this.time.delayedCall(300, () => __scParrot(this)) } catch (e) {}
  return r }}
{const G0 = Sd.prototype.getBlessingBonus; Sd.prototype.getBlessingBonus = function (k) {
  const v = G0.apply(this, arguments); return k === "goldMult" && __scOn(this) ? (v || 0) + .15 : v }}
function __scParrot(S) {
  if (!S.player || !S.textures.exists("scarps-papagaio")) return;
  const an = "scarps-papagaio-voa";
  S.anims.exists(an) || S.anims.create({ key: an, frames: S.anims.generateFrameNumbers("scarps-papagaio", { start: 0, end: Math.max(0, S.textures.get("scarps-papagaio").frameTotal - 2) }), frameRate: 14, repeat: -1 });
  const p = S.add.sprite(S.player.x - 26, S.player.y - 44, "scarps-papagaio", 0).setScale(.42).setDepth(9000).play(an);
  const sh = S.add.ellipse(p.x, S.player.y + 2, 14, 5, 0, .28).setDepth(1);
  const st = S.__scP = { p, sh, t: 0, tgt: null, look: 0, carry: 0 };
  const U = (time, dms) => {
    try {
      const P = S.player; if (!P || !p.active) return; const dt = Math.min(.05, dms / 1000); st.t += dt;
      if (st.tgt && (!st.tgt.active || !st.tgt.scene || (S.groundItems || []).indexOf(st.tgt) < 0)) st.tgt = null;
      st.look -= dt;
      if (!st.tgt && st.look <= 0) {                           // procura ouro no chão perto do capitão
        st.look = .25; let best = null, bd = 230 * 230;
        for (const g of S.groundItems || []) { if (!g?.payload?.gold || g.__scTaken) continue; const d = (g.x - P.x) ** 2 + (g.y - P.y) ** 2; if (d < bd) { bd = d; best = g } }
        if (best) { st.tgt = best; best.__scTaken = 1 }
      }
      let tx, ty, sp;
      if (st.tgt) { tx = st.tgt.x; ty = st.tgt.y - 10; sp = 290 }
      else { const side = P.flipX ? 1 : -1; tx = P.x + side * 24 + Math.sin(st.t * 1.3) * 6; ty = P.y - 46 + Math.sin(st.t * 2.6) * 4; sp = 0 }
      const dx = tx - p.x, dy = ty - p.y, d = Math.hypot(dx, dy);
      if (sp) { const m = Math.min(d, sp * dt); p.x += dx / (d || 1) * m; p.y += dy / (d || 1) * m;
        if (d < 8) { const g = st.tgt; st.tgt = null; try { S.pickup(g) } catch (e) { g.__scTaken = 0 }
          S.tweens.add({ targets: p, scaleY: .62, duration: 90, yoyo: !0 }) } }
      else { const k = Math.min(1, dt * 5); p.x += dx * k; p.y += dy * k }
      Math.abs(dx) > 1.5 && p.setFlipX(dx < 0);
      p.setDepth(Math.max(P.depth, p.y) + 40); sh.setPosition(p.x, (st.tgt ? p.y + 26 : P.y + 2)).setDepth(Math.min(P.depth, p.y) - 1);
    } catch (e) {}
  };
  S.events.on("update", U); S.events.once("shutdown", () => { S.events.off("update", U); try { p.destroy(); sh.destroy() } catch (e) {} });
}
/* ── desbloqueio: missão do Corvo do Mar de primeira, sem morrer ── */
{const O0 = Sd.prototype.onGameOver; Sd.prototype.onGameOver = function () {
  try { if ((this.isNavio || this.isRift) && !__scLib()) localStorage.setItem(__SC_FAIL(this.game.registry.get("save:slot") || 1), "1") } catch (e) {}
  return O0.apply(this, arguments) }}
{const R0 = __cReset; __cReset = function (g, sl) { try { localStorage.removeItem(__SC_FAIL(sl)) } catch (e) {} return R0.apply(this, arguments) }}
{const U0 = Sd.prototype.update; Sd.prototype.update = function () {
  const r = U0.apply(this, arguments);
  try { if (this.isNavio && !this.__scChk && (this.__nvSt?.p | 0) >= 9) { this.__scChk = 1; __scWin(this) } } catch (e) {}
  return r }}
function __scWin(S) {
  if (__scLib()) return;
  const sl = S.game.registry.get("save:slot") || 1;
  if (localStorage.getItem(__SC_FAIL(sl)) === "1") return;
  window.__scarpsLiberar();
  S.time.delayedCall(2600, () => { try {
    S.game.events.emit("ui:banner", __L3("CAPITÃO SCARPS LIBERADO NO MODO INFINITO!", "CAPTAIN SCARPS UNLOCKED IN ENDLESS MODE!", "¡CAPITÁN SCARPS DESBLOQUEADO EN EL MODO INFINITO!"), "#ffd27a") } catch (e) {} });
}
/* ── tela de escolha do infinito ── */
const __SC_TXT = {
  "class.SCARPS": ["Berserker", "Berserker", "Berserker"],          // p216.314: a classe dele aparece como Berserker
  "tag.SCARPS": ["O mar é dele — e todo o ouro que brilha nele também.", "The sea is his — and so is every coin that shines in it.", "El mar es suyo — y todo el oro que brilla en él también."],
  "desc.SCARPS": ["Golpes de âncora|Papagaio que recolhe o ouro|+15% de ouro", "Anchor strikes|Parrot that collects gold|+15% gold", "Golpes de ancla|Loro que recoge el oro|+15% de oro"],
};
{const L = { pt: 0, en: 1, es: 2 }; for (const lg in Rs) for (const k in __SC_TXT) Rs[lg][k] = __SC_TXT[k][L[lg] ?? 1]}
{const K0 = Ki; Ki = function (c) { return c === "SCARPS" ? __scLib() : K0.apply(this, arguments) }}
{const C0 = bl.prototype.create; bl.prototype.create = function () {
  const en = this.game.registry.get("mode") === "endless";
  try { __scRetro() } catch (e) {}
  try { __HN.BERSERKER = __SC_NAME0; for (const lg in Rs) { const o = Rs[lg]; o.__scCls0 != null && (o["class.BERSERKER"] = o.__scCls0) } } catch (e) {}
  if (en && !fe.includes("SCARPS")) { const di = fe.indexOf("DAN"); di >= 0 ? fe.splice(di, 0, "SCARPS") : fe.push("SCARPS"); pe.SCARPS = { ...pe.BERSERKER, id: "SCARPS", name: "Capitão Scarps", texture: "player-berserker" }; __HN.SCARPS = "Capitão Scarps"; __clsCol.SCARPS = "#e8b04a" }
  this.events.once("shutdown", () => { const i = fe.indexOf("SCARPS"); i >= 0 && fe.splice(i, 1); delete pe.SCARPS });
  return C0.apply(this, arguments) }}
{const R0 = bl.prototype.refreshDetails; bl.prototype.refreshDetails = function () {
  const r = R0.apply(this, arguments);
  try { if (fe[this.selected] === "SCARPS") {
    const lk = !__scLib();
    this.lockTxt?.setText(__L3("★ HERÓI EXCLUSIVO DO MODO INFINITO ★", "★ ENDLESS MODE EXCLUSIVE HERO ★", "★ HÉROE EXCLUSIVO DEL MODO INFINITO ★") + (lk ? "\n" + __L3("Complete a missão do Corvo do Mar na campanha de primeira, sem morrer.", "Complete the Sea Raven mission in the campaign on your first try, without dying.", "Completa la misión del Cuervo del Mar en la campaña al primer intento, sin morir.") : "")).setColor(lk ? "#e8b070" : "#ffd27a");
  } } catch (e) {}
  return r }}
const __SC_SLOT = sl => "depthgate:scarps:inf:" + sl;
{const L0 = $o.prototype.loadEndlessSlot; $o.prototype.loadEndlessSlot = function (i) {
  try { this.game.registry.set("hero:scarps", localStorage.getItem(__SC_SLOT(i)) === "1" && __scLib()) } catch (e) {}
  return L0.apply(this, arguments) }}
/* golpes com a âncora: sem os efeitos de katana e pétalas do Samurai */
{const X0 = Yh.prototype.execute; Yh.prototype.execute = function (d) {
  const S = this.scene;
  try { if (__scOn(S) && S?.player && d && /^(IAIJUTSU|KIAI|MIKIRI|KAZE_GIRI|TSUMUJI|KAISHAKU)$/.test(d.id) && !d.__sf) {
    const r = X0.call(this, { ...d, __sf: 1 }), P = S.player, f = this.facingDir(), x = P.x + f.x * 26, y = P.y - 12 + f.y * 10;
    const dust = (cx, cy, n, cols) => { for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, p = S.add.rectangle(cx, cy, 3, 3, cols[i % cols.length]).setDepth(cy + 80);
      S.tweens.add({ targets: p, x: cx + Math.cos(a) * (16 + Math.random() * 30), y: cy + Math.sin(a) * (8 + Math.random() * 14) - 6, alpha: 0, duration: 420 + Math.random() * 300, onComplete: () => p.destroy() }) } };
    const arc = (cx, cy, a0, len, col) => { const g = S.add.graphics().setDepth(cy + 90), o = { t: 0 };
      S.tweens.add({ targets: o, t: 1, duration: 260, onUpdate: () => { g.clear(); g.lineStyle(6, col, 1 - o.t).beginPath(); g.arc(cx, cy, len, a0 - 1, a0 - 1 + 2 * Math.min(1, o.t * 2.4)); g.strokePath();
        g.lineStyle(2, 0xd8d8d8, (1 - o.t) * .8).beginPath(); g.arc(cx, cy, len - 5, a0 - .9, a0 - 1 + 2 * Math.min(1, o.t * 2.4)); g.strokePath() }, onComplete: () => g.destroy() }) };
    const ang = Math.atan2(f.y, f.x);
    if (d.id === "IAIJUTSU" || d.id === "KAISHAKU") { arc(P.x, P.y - 12, ang, 44, 0x4a4a52); dust(x, y + 10, 14, [0x8a7a64, 0x5a5048, 0xc8b89a]); S.cameraSys?.shake?.(.005, 120) }
    else if (d.id === "TSUMUJI") { arc(P.x, P.y - 10, ang, 56, 0x4a4a52); arc(P.x, P.y - 10, ang + 3.14, 56, 0x6a6a72); dust(P.x, P.y, 24, [0x8a7a64, 0x5a5048]) }
    else if (d.id === "KAZE_GIRI") { S.time.delayedCall(160, () => P.active && dust(P.x, P.y, 18, [0xffb060, 0x8a7a64, 0xffffff])) }
    else { S.effects?.shockwaveRing?.(P.x, P.y, d.id === "KIAI" ? 64 : 36); dust(P.x, P.y - 20, 12, d.id === "KIAI" ? [0xe04a3a, 0xffb060] : [0xc8a060, 0x8a6a40]) }
    return r } } catch (e) {}
  return X0.apply(this, arguments) }}
{const G0 = bl.prototype.__confirmGo; bl.prototype.__confirmGo = function (i) {
  const sc = fe[i] === "SCARPS";
  if (sc && !__scLib()) return G0.apply(this, arguments);         // bloqueado: o original recusa
  this.game.registry.set("hero:scarps", sc);
  try { if (this.game.registry.get("mode") === "endless") { const k = __SC_SLOT(this.game.registry.get("save:slot") ?? 1); sc ? localStorage.setItem(k, "1") : localStorage.removeItem(k) } } catch (e) {}
  if (!sc) return G0.apply(this, arguments);
  fe[i] = "BERSERKER"; const ok0 = this.__ok; this.__ok = () => !0;   // entra como Samurai (mesmo com o Samurai ainda bloqueado)
  try { return G0.apply(this, arguments) } finally { fe[i] = "SCARPS"; this.__ok = ok0 } }}
