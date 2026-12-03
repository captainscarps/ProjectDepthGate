/* ══ p216.181: Dragões novos — Dragão Ancião (Fortaleza, vermelho) e Dragão Pálido (Vulcão, cinza) ══════════════════
   Arte: PixelLab, refeita do zero em p216.187 (scripts/gerar_dragoes2.py → scripts/build_dragoes.py). Todas as folhas
   têm a mesma ordem de quadros (p216.186: atlas HD 512×512 recortado, quadros "0".."67"; antes 256×256, 8 colunas): 0–7 parado · 8–15 andando · 16–23 mordida/garra · 24–35 sopro de
   fogo · 36–39 cuspe · 40–47 voando · 48–55 rugido · 56–59 dano · 60–67 morte.
   Ataques novos dos dois:
   · FIREBALL_VOLLEY — cospe bolas de fogo em arco; cada uma cai onde o herói estava (aviso no chão) e explode.
   · SKY_STRAFE — levanta voo, marca uma faixa na altura do herói, atravessa a arena voando e deixa um rastro de
     explosões; pousa do outro lado.
   · FLYOVER (o voo que persegue o herói) agora cospe bolas de fogo do alto enquanto voa; o Pálido também ganhou.
   Em voo o dragão sobe na tela (a sombra fica no chão) e não colide. Troca de fase ou morte cancelam o ataque. */
const __DG_KEYS = ["DRAGON_ANCIENT", "PALE_DRAGON", "DG_ESMERALDA", "DG_ABISSAL", "DG_SAFIRA", "DG_DOURADO"];
/* p216.187: dragões refeitos do zero. Ancião = Fortaleza; Pálido = Vulcão (basalto cinza com veias de lava); quatro dragões
   novos só no modo Infinito (sorteados com os outros chefes): duas serpes e dois dragões clássicos em cores alternativas.
   O fogo de cada um tem a cor dele (verde, violeta, azul; o dourado cospe fogo normal). */
const __DG_NEW = {
  DG_ESMERALDA: { tex: "boss-dg-esmeralda", name: "Serpe Esmeralda", sub: "A Chama Verde", fx: [0x5aff7a, 0xd8ff8a], aw: "UM SILVO VERDE ECOA PELAS PAREDES...", obj: "DERROTE A SERPE ESMERALDA" },
  DG_ABISSAL: { tex: "boss-dg-abissal", name: "Serpe Abissal", sub: "A Chama do Vazio", fx: [0xb45aff, 0xeab4ff], aw: "A ESCURIDÃO GANHA ASAS...", obj: "DERROTE A SERPE ABISSAL" },
  DG_SAFIRA: { tex: "boss-dg-safira", name: "Dragão Safira", sub: "O Fogo Azul das Tempestades", fx: [0x4aa8ff, 0xc8f0ff], aw: "UM TROVÃO RUGE NO FUNDO DO ABISMO...", obj: "DERROTE O DRAGÃO SAFIRA" },
  DG_DOURADO: { tex: "boss-dg-dourado", name: "Dragão Dourado", sub: "O Tesouro Vivo", fx: null, aw: "O BRILHO DO OURO ACORDA ALGO ENORME...", obj: "DERROTE O DRAGÃO DOURADO" }
};
const __DG_COL = (b, c) => { const f = b && __DG_NEW[b.typeKey]?.fx; if (!f) return c; return c === 16761418 ? f[1] : (c === 16738846 || (c >= 16700000 && c <= 16770000)) ? f[0] : c };
const __DG_ANIMS = {
  idle: { frames: [0, 1, 2, 3, 4, 5, 6, 7], frameRate: 6, repeat: -1 },
  walk: { frames: [8, 9, 10, 11, 12, 13, 14, 15], frameRate: 9, repeat: -1 },
  windup: { frames: [16, 17, 18], frameRate: 8, repeat: 0 },
  strike: { frames: [19, 20, 21, 22, 23], frameRate: 13, repeat: 0 },
  attack: { frames: [16, 17, 18, 19, 20, 21, 22, 23], frameRate: 12, repeat: 0 },
  breath: { frames: [26, 27, 28, 29, 30, 31, 32, 33, 34, 35], frameRate: 12, repeat: 0 },
  inhale: { frames: [24, 25, 26, 25], frameRate: 6, repeat: -1 },
  spit: { frames: [36, 37, 38, 39], frameRate: 12, repeat: 0 },
  fly: { frames: [40, 41, 42, 43, 44, 45, 46, 47], frameRate: 11, repeat: -1 },
  phase: { frames: [48, 49, 50, 51, 52, 53, 54, 55], frameRate: 8, repeat: 0 },
  special: { frames: [51, 52, 53, 54], frameRate: 6, repeat: -1 },
  hurt: { frames: [56, 57, 58, 59], frameRate: 12, repeat: 0 },
  death: { frames: [60, 61, 62, 63, 64, 65, 66, 67], frameRate: 7, repeat: 0 }
};
const __DG_ATK = {
  FIREBALL_VOLLEY: { damage: 3, count: 3, radius: 44, flightMs: 650, gapMs: 260, telegraphMs: 520, recoverMs: 650, minDist: 70, maxDist: 460, sound: "sfx-ancient-dragon-fire" },
  SKY_STRAFE: { damage: 4, radius: 50, flyMs: 1300, telegraphMs: 650, recoverMs: 850, minDist: 0, sound: "sfx-ancient-dragon-fly" }
};
const __DG_DONE = new WeakSet();
function __dgDefs() {   // na hora do chefe nascer (a definição do Pálido é criada depois deste trecho)
  if (typeof Yt === "undefined") return;
  const A0 = Yt.DRAGON_ANCIENT;
  if (A0) for (const [k, v] of Object.entries(__DG_NEW)) if (!Yt[k]) {
    const d = Yt[k] = { ...A0, name: v.name, subtitle: v.sub, texture: v.tex, firstEncounter: void 0 };
    d.phases = (A0.phases || []).map((f, i) => ({ ...f, tint: i ? 0xf2f2f2 : 0xffffff }));
    A0.intro && (d.intro = { ...A0.intro, awaken: v.aw, objective: v.obj });
  }
  for (const k of __DG_KEYS) {
    const d = Yt[k]; if (!d || __DG_DONE.has(d)) continue; __DG_DONE.add(d);   // (uma marca no objeto seria copiada pelo Pálido, que nasce de {...DRAGON_ANCIENT})
    Object.assign(d, { scale: .5, bodySize: 120, bodyCenterY: 400, shadowOffY: 50, anims: __DG_ANIMS });   // p216.186: arte em 512 (atlas HD) mostrada a 0,5 = mesmo tamanho de antes, o dobro de detalhe
    d.attacks = { ...d.attacks, ...__DG_ATK };
    d.attacks.FLYOVER || (d.attacks.FLYOVER = { damage: 4, landRadius: 115, flyMs: 1700, telegraphMs: 850, recoverMs: 850, minDist: 0, sound: "sfx-ancient-dragon-fly" });
    d.attacks.FLYOVER = { ...d.attacks.FLYOVER, fireballs: 1 };
  }
  const A = Yt.DRAGON_ANCIENT, P = Yt.PALE_DRAGON;
  A && (A.attackPools = { 1: ["BITE", "CLAW", "FIRE_BREATH", "FIREBALL_VOLLEY"], 2: ["BITE", "CLAW", "FIRE_BREATH", "FIREBALL_VOLLEY", "TAIL_SWEEP", "ROAR", "SKY_STRAFE"], 3: ["FIRE_BREATH", "FIREBALL_VOLLEY", "SKY_STRAFE", "FLYOVER", "FIRE_METEOR", "TAIL_SWEEP", "ROAR"] });
  A?.firstEncounter && (A.firstEncounter.attackPools = { 1: ["BITE", "CLAW", "FIRE_BREATH"], 2: ["BITE", "CLAW", "FIRE_BREATH", "FIREBALL_VOLLEY", "TAIL_SWEEP"], 3: ["FIRE_BREATH", "FIREBALL_VOLLEY", "SKY_STRAFE", "FIRE_METEOR", "TAIL_SWEEP"] });
  P && (P.attackPools = { 1: ["BITE", "CLAW", "FIRE_BREATH", "FIREBALL_VOLLEY"], 2: ["BITE", "CLAW", "FIRE_BREATH", "FIREBALL_VOLLEY", "TAIL_SWEEP", "ROAR", "SKY_STRAFE", "FLYOVER"], 3: ["FIRE_BREATH", "FIREBALL_VOLLEY", "SKY_STRAFE", "FLYOVER", "FIRE_METEOR", "GROUND_SHATTER", "TAIL_SWEEP"] });
  P && (P.subtitle = "O Pesadelo das Cinzas");
  // p216.182: o tom de cada fase pintava o dragão vermelho inteiro de laranja (0xff9a5a / 0xff5a2a) e apagava os detalhes da
  // arte; agora é só um brilho quente
  const soft = L => (L || []).forEach((f, i) => { f.tint = i ? 0xffc8a8 : 0xffe2cc });
  A && (soft(A.phases), soft(A.firstEncounter?.phases));
  for (const k of Object.keys(__DG_NEW)) Yt[k] && (Yt[k].attackPools = P?.attackPools || A?.attackPools);
  P && (P.phases || []).forEach((f, i) => { f.tint = i ? 0xffd8c0 : 0xffffff });   // o Pálido novo já é cinza com lava: sem tom azulado
}
__dgDefs();
/* animações dos dois dragões com os quadros novos (as do início do jogo foram feitas com a tabela antiga) */
function __dgAnimsFix(S) {
  for (const k of __DG_KEYS) { const t = Yt[k]?.texture; if (!t || !S.textures.exists(t) || !S.textures.get(t).has("67")) continue;
    for (const [e, d] of Object.entries(__DG_ANIMS)) { const k = `${t}-${e}`, a = S.anims.get(k); if (a?.__dg) continue; a && S.anims.remove(k);
      const n = S.anims.create({ key: k, frames: d.frames.map(f => ({ key: t, frame: f })), frameRate: d.frameRate, repeat: d.repeat }); n && (n.__dg = 1) } }
}
if (typeof Sd !== "undefined" && !Sd.prototype.__dgSpawn) {
  Sd.prototype.__dgSpawn = 1; const SB = Sd.prototype.spawnBoss;
  Sd.prototype.spawnBoss = function (k) { if (__DG_KEYS.includes(k)) { try { __dgDefs(); __dgAnimsFix(this);
      const t = Yt[k]?.texture; if (t && !this.textures.exists(t)) for (const e of Object.keys(__DG_ANIMS)) this.anims.exists(`${t}-${e}`) && this.anims.remove(`${t}-${e}`)   // sem folha ainda: animações vazias travariam o play
    } catch (e) {} } const b = SB.apply(this, arguments); __DG_KEYS.includes(k) && (__dgArena(b), __dgWait(b)); return b };
  // p216.187: andar com dragão (Infinito, castelo, fenda): a folha dele carrega em segundo plano assim que o andar existe
  const UPD = Sd.prototype.update;
  Sd.prototype.update = function (t) { const r = UPD.apply(this, arguments); if (!(t - (this.__dgSyncT || 0) < 700)) { this.__dgSyncT = t; __dgSync(this) } return r };
}
function __dgNeed(S) {
  const need = new Set(), add = k => { const t = k && Yt[k]?.texture; t && __DG_KEYS.includes(k) && need.add(t) };
  try { for (const r of S.roomManager?.byId?.values?.() || []) { add(r.def?.boss); for (const b of r.def?.bossRush || []) add(b?.key || b) } } catch (e) {}
  for (const b of [S.boss, S.boss2]) b && b.active && add(b.typeKey);
  const lv = S.level || S.levelDef; lv?.bossKey && add(lv.bossKey); for (const b of lv?.bossRush || []) add(b?.key);
  return need;
}
function __dgSync(S) { if (typeof window.__bossHdSync !== "function" || !S.sys?.isActive?.()) return; __dgDefs(); window.__bossHdSync(S, __dgNeed(S), () => { __dgAnimsFix(S); __dgWake(S) }) }
/* se o dragão nascer antes da folha chegar: fica escondido e parado até ela carregar, aí monta o desenho e o corpo */
function __dgWait(b) {
  const S = b?.scene, t = b?.data_?.texture; if (!S || !t || S.textures.exists(t) && S.textures.get(t).has("67")) return;
  b.__dgHold = 1; b.setVisible(!1); b.shadow?.setVisible(!1); b.body && (b.body.enable = !1); __dgSync(S);
}
function __dgWake(S) {
  for (const b of [S.boss, S.boss2]) { if (!b?.__dgHold || !b.active) continue; const o = b.data_, t = o.texture; if (!S.textures.exists(t)) continue;
    b.__dgHold = 0; b.setTexture(t, "0"); b.setScale(o.scale); b.setOrigin(.5, o.bodyCenterY / b.height);
    b.body && (b.body.enable = !0, b.body.setSize(o.bodySize, o.bodySize * .85), b.body.setOffset((b.width - o.bodySize) / 2, o.bodyCenterY - o.bodySize * .85 / 2));
    b.shadow?.setScale(b.displayWidth / 30).setVisible(!0); b.setVisible(!0); b.play(`${t}-idle`, !0) }
}
/* p216.182: limites da arena pelo DESENHO, não pelos pés. O jogo dá ao chefe a sala menos 46 px; o dragão é largo e
   alto (asas), então asas e cabeça passavam das paredes para o escuro fora da sala. O dragão guarda os limites da sala
   (__dgRaw) e quem pergunta arenaBounds recebe a área onde o desenho inteiro cabe — com a altura extra quando voa. */
function __dgArena(b) {
  if (!b || b.__dgAr) return; b.__dgAr = 1;
  Object.defineProperty(b, "arenaBounds", { configurable: !0, set(v) { this.__dgRaw = v }, get() {
    const r = this.__dgRaw; if (!r) return r;
    const F = (this.frame?.realHeight || 512) / 256, sy = Math.abs(this.scaleY || 1), top = r.y1 - 46 + 4, left = r.x1 - 46 + 6, right = r.x2 + 46 - 6, bot = Math.min(r.y2, r.y2 + 46 - 6 - (254 * F - this.displayOriginY) * sy);   // pés e cauda também
    const hw = 128 * F * Math.abs(this.scaleX || 1), up = (this.displayOriginY - 4 * F) * Math.abs(this.scaleY || 1);
    let x1 = left + hw, x2 = right - hw, y1 = top + up, y2 = bot;
    if (x1 > x2) x1 = x2 = (left + right) / 2; if (y1 > y2) y1 = y2 = Math.max(top + up, (top + bot) / 2);
    return { x1, x2, y1, y2 } } });
  const C = b.clampToArena; b.clampToArena = function () { const a = this.arenaBounds; if (!a) return; this.x = j.Math.Clamp(this.x, a.x1, a.x2); this.y = j.Math.Clamp(this.y, a.y1, a.y2) };

}
const __dgIs = b => !!b && __DG_KEYS.includes(b.typeKey);
function __dgTex(S) {   // bola de fogo (desenhada uma vez)
  if (S.textures.exists("dg-fireball")) return; const t = S.textures.createCanvas("dg-fireball", 32, 32), g = t.getContext();
  const r = g.createRadialGradient(16, 16, 1, 16, 16, 15); r.addColorStop(0, "#fffbe0"); r.addColorStop(.3, "#ffd34a"); r.addColorStop(.65, "#ff6a1a"); r.addColorStop(1, "rgba(160,20,0,0)");
  g.fillStyle = r; g.fillRect(0, 0, 32, 32); t.refresh();
}
function __dgMouth(b) { const dir = b.flipX ? -1 : 1; return { x: b.x + dir * b.displayWidth * .36, y: b.y - b.displayHeight * (b.__dgLift ? .52 : .28) } }
/* voo: o desenho sobe na tela (a sombra e o corpo físico ficam no chão), subindo e descendo suave */
function __dgLiftTo(b, to, ms) {
  b.__dgOy ??= b.originY; const S = b.scene, o = { v: b.originY }; b.__dgLt?.stop?.();
  b.__dgLt = S.tweens.add({ targets: o, v: b.__dgOy + to, duration: ms, ease: "Sine.easeInOut", onUpdate: () => b.active && b.setOrigin(.5, o.v), onComplete: () => b.active && b.clampToArena?.() });
}
function __dgLiftOn(b) { if (b.__dgLift) return; b.__dgLift = 1; __dgLiftTo(b, .22, 380) }
function __dgLiftOff(b) { if (!b.__dgLift) return; b.__dgLift = 0; __dgLiftTo(b, 0, 260) }
/* bola de fogo da boca até (x, y): aviso no chão, voo em arco, explosão com dano */
function __dgFireball(b, x, y, atk, done) {
  const S = b.scene; __dgTex(S); const m = __dgMouth(b), r = atk.radius;
  const a = b.__dgRaw || b.arenaBounds; a && (x = j.Math.Clamp(x, a.x1, a.x2), y = j.Math.Clamp(y, a.y1, a.y2));   // bolas de fogo: a sala inteira
  S.telegraphs.circle(x, y, r, atk.flightMs, __DG_COL(b, 16738846), () => {});
  const fb = S.add.image(m.x, m.y, "dg-fireball").setBlendMode(j.BlendModes.ADD).setScale(1.3).setDepth(y + 400), C1 = __DG_COL(b, 16738846), C2 = __DG_COL(b, 16761418); C1 !== 16738846 && fb.setTint(C2, C2, C1, C1);
  const peak = Math.min(m.y, y) - 90, t0 = S.time.now;
  const ev = S.time.addEvent({ delay: 16, loop: !0, callback: () => {
    const k = Math.min(1, (S.time.now - t0) / atk.flightMs), px = m.x + (x - m.x) * k, py = (1 - k) * (1 - k) * m.y + 2 * (1 - k) * k * peak + k * k * y;
    fb.setPosition(px, py).setRotation(k * 6); (S.time.now & 3) === 0 && S.effects?.burstTinted?.(px, py, k % .2 < .1 ? C1 : C2, 2);
    if (k < 1) return; ev.remove(); fb.destroy();
    S.effects?.burstTinted?.(x, y, C1, 16); S.effects?.burstTinted?.(x, y, C2, 8); S.effects?.shockwaveRing?.(x, y, r);
    S.audioRef?.play?.("sfx-ancient-dragon-meteor"); S.cameraSys?.shake?.(.004, 100);
    const P = S.player; if (P && !P.dead && !b.dead && b.scene && S.damageSystem.circleHit(x, y, r, P.x, P.y, P.body.width / 2)) { const d = Math.hypot(P.x - x, P.y - y) || 1; b.hitPlayer(b.scaledDamage(atk.damage), { x: (P.x - x) / d, y: (P.y - y) / d }) }
    done && done();
  } });
  return ev;
}
if (typeof hh !== "undefined" && !hh.prototype.__dgHook) {
  hh.prototype.__dgHook = 1;
  // animação forçada durante os ataques novos (o jogo escolhe a animação pelo estado a cada quadro)
  const UA = hh.prototype.updateAnim;
  hh.prototype.updateAnim = function () { if (this.__dgAnim && !this.dead) { this.play(`${this.data_.texture}-${this.__dgAnim}`, !0); return } return UA.apply(this, arguments) };
  const ST = hh.prototype.startTelegraph;
  hh.prototype.startTelegraph = function (i, t) {
    if (__dgIs(this) && (i === "ROAR" || i === "FIRE_BREATH")) {   // rugido em pé de asas abertas; o sopro começa inspirando
      const r = ST.apply(this, arguments), k = i === "ROAR" ? "phase" : "inhale", ms = (this.data_.attacks[i]?.telegraphMs || 600) + (i === "ROAR" ? 450 : -40);
      this.__dgAnim = k; this.scene.time.delayedCall(ms, () => { this.__dgAnim === k && (this.__dgAnim = null) }); return r;
    }
    if (!__dgIs(this) || !__DG_ATK[i]) return ST.apply(this, arguments);
    this.state_ = "telegraph"; this.currentAttack = i; const e = this.data_.attacks[i], tok = this.__dgTok = (this.__dgTok || 0) + 1, S = this.scene;
    const live = () => !this.dead && this.__dgTok === tok && S.scene.isActive();
    S.audioRef?.play?.(e.sound); this.setFlipX(t.x < this.x); this.setVelocity(0, 0);
    if (i === "FIREBALL_VOLLEY") {
      let left = e.count;
      S.time.delayedCall(e.telegraphMs, () => {
        if (!live()) return; this.state_ = "attack";
        for (let k = 0; k < e.count; k++) S.time.delayedCall(k * e.gapMs, () => {
          if (!live()) return; const P = S.player; this.setFlipX(P.x < this.x); this.__dgAnim = "spit"; this.play(`${this.data_.texture}-spit`, !1);
          const ang = Math.random() * 6.28, off = k === 0 ? 0 : 30 + Math.random() * 60;
          __dgFireball(this, P.x + Math.cos(ang) * off + (P.body?.velocity?.x || 0) * .25, P.y + Math.sin(ang) * off + (P.body?.velocity?.y || 0) * .25, e, () => { if (--left <= 0 && live()) { this.__dgAnim = null; this.recover(e.recoverMs) } });
        });
      });
      return;
    }
    if (i === "SKY_STRAFE") {   // levanta voo → aviso da faixa → atravessa a arena soltando fogo → pousa
      const a = this.arenaBounds || { x1: this.x - 320, x2: this.x + 320, y1: this.y - 200, y2: this.y + 200 }, P = S.player;
      const fromL = Math.abs(this.x - a.x1) < Math.abs(this.x - a.x2), x0 = fromL ? a.x1 + 30 : a.x2 - 30, x1 = fromL ? a.x2 - 30 : a.x1 + 30, y = j.Math.Clamp(P.y, Math.min(a.y2, a.y1 + 58 * this.displayHeight / 256), a.y2);   // conta a subida do voo
      this.flying = !0; this.body.checkCollision.none = !0; __dgLiftOn(this); this.state_ = "attack";
      S.effects?.burstTinted?.(this.x, this.y + this.displayHeight * .2, 9076582, 16);
      S.tweens.add({ targets: this.shadow, alpha: .25, scaleX: this.shadow.scaleX * .6, scaleY: this.shadow.scaleY * .6, duration: 450 });
      S.tweens.add({ targets: this, x: x0, y, duration: 650, ease: "Sine.easeInOut", onUpdate: () => this.setFlipX(x1 < this.x), onComplete: () => {
        if (!live()) return; const len = Math.abs(x1 - x0);
        S.telegraphs.rect((x0 + x1) / 2, y, len, e.radius * 1.6, 0, e.telegraphMs, __DG_COL(this, 16738846), () => {});
        S.time.delayedCall(e.telegraphMs, () => {
          if (!live()) return; S.audioRef?.play?.("sfx-ancient-dragon-fire"); this.__dgAnim = "fly";
          let last = -999;
          S.tweens.add({ targets: this, x: x1, duration: e.flyMs, ease: "Linear", onUpdate: () => {
            if (!live()) return; if (Math.abs(this.x - last) < 46) return; last = this.x; const fx = this.x, fy = y;
            S.effects?.burstTinted?.(fx, fy, __DG_COL(this, 16738846), 10); S.effects?.burstTinted?.(fx, fy - 30, __DG_COL(this, 16761418), 5);
            const P2 = S.player; if (P2 && !P2.dead && S.damageSystem.circleHit(fx, fy, e.radius, P2.x, P2.y, P2.body.width / 2) && !(P2.__dgHitT > S.time.now)) { P2.__dgHitT = S.time.now + 500; b2(this, P2, fx, fy, e) }
          }, onComplete: () => {
            if (!live()) return; this.__dgAnim = null; this.flying = !1; this.body.checkCollision.none = !1; __dgLiftOff(this); this.clampToArena?.();
            S.tweens.add({ targets: this.shadow, alpha: .5, scaleX: this.displayWidth / 30, scaleY: this.displayWidth / 30, duration: 200 });
            S.audioRef?.play?.("sfx-ancient-dragon-land"); S.effects?.shockwaveRing?.(this.x, this.y, 70); S.cameraSys?.shake?.(.008, 200);
            this.recover(e.recoverMs);
          } });
        });
      } });
      return;
    }
  };
  function b2(b, P, x, y, e) { const d = Math.hypot(P.x - x, P.y - y) || 1; b.hitPlayer(b.scaledDamage(e.damage), { x: (P.x - x) / d, y: (P.y - y) / d }) }
  // voo que persegue o herói: sobe na tela e cospe bolas de fogo do alto
  // o Pálido tinha um desvio antigo que trocava o voo por um impacto no chão (a arte antiga não voava) e chamava uma
  // função inexistente; com a arte nova ele voa pelo caminho normal do dragão
  const asAncient = (b, f, a) => { const tk = b.typeKey; b.typeKey = "DRAGON_ANCIENT"; try { return f.apply(b, a) } finally { b.typeKey = tk } };
  const SF = hh.prototype.startFlyover;
  hh.prototype.startFlyover = function (i) {
    const r = __dgIs(this) ? asAncient(this, SF, arguments) : SF.apply(this, arguments); if (!__dgIs(this) || !i?.fireballs) return r;
    // sem o aumento de 18% do voo original (fazia o dragão passar das paredes): o voo agora é o desenho subindo
    for (const tw of this.scene.tweens.getTweensOf(this)) tw.data?.some?.(d => d.key === "scaleX" || d.key === "scaleY") && tw.stop();
    this.setScale(this.data_.scale);
    __dgLiftOn(this); const S = this.scene, tok = this.__dgTok = (this.__dgTok || 0) + 1, atk = { damage: Math.max(2, (i.damage || 4) - 1), radius: 40, flightMs: 560 };
    for (let k = 1; k * 430 < i.flyMs - 200; k++) S.time.delayedCall(k * 430, () => { if (this.dead || this.__dgTok !== tok || !this.flying) return; const P = S.player; __dgFireball(this, P.x, P.y, atk) });
    return r;
  };
  const EL = hh.prototype.executeLanding;
  hh.prototype.executeLanding = function () { if (!__dgIs(this)) return EL.apply(this, arguments); __dgLiftOff(this); return asAncient(this, EL, arguments) };
  // o desenho inteiro fica dentro da sala também andando (o jogo só segura os pés nas paredes)
  const UP = hh.prototype.update;
  hh.prototype.update = function () { if (this.__dgHold) { this.setVelocity?.(0, 0); return } const r = UP.apply(this, arguments); if (__dgIs(this) && !this.dead && this.__dgRaw && this.active) this.clampToArena(); return r };
  // troca de fase e morte cancelam o ataque novo em andamento (e trazem o dragão de volta ao chão)
  const cancel = b => { if (!__dgIs(b)) return; b.__dgTok = (b.__dgTok || 0) + 1; b.__dgAnim = null; b.scene?.tweens?.killTweensOf?.(b); if (b.flying || b.__dgLift) { b.flying = !1; b.body && (b.body.checkCollision.none = !1); __dgLiftOff(b) } };
  for (const m of ["enterPhaseN", "enterPhase2", "die"]) { const f = hh.prototype[m]; if (typeof f !== "function") continue; hh.prototype[m] = function () { cancel(this); return f.apply(this, arguments) } }
}
/* p216.187: os golpes do próprio jogo (sopro, meteoros, varrida…) pintam o fogo de laranja; nos dragões coloridos a cor é
   trocada só durante a chamada do golpe */
if (typeof hh !== "undefined" && !hh.prototype.__dgCol) {
  hh.prototype.__dgCol = 1;
  const wrapFx = S => { if (!S || S.__dgFxW) return; S.__dgFxW = 1;
    const E = S.effects, T = S.telegraphs;
    if (E?.burstTinted) { const f = E.burstTinted; E.burstTinted = function (x, y, c, ...r) { return f.call(this, x, y, S.__dgColB ? __DG_COL(S.__dgColB, c) : c, ...r) } }
    if (T) for (const m of ["circle", "rect", "cone"]) { const f = T[m]; if (typeof f !== "function") continue; T[m] = function (...a) { if (S.__dgColB) for (let i = 0; i < a.length; i++) if (typeof a[i] === "number" && a[i] > 65535) a[i] = __DG_COL(S.__dgColB, a[i]); return f.apply(this, a) } } };
  for (const m of Object.getOwnPropertyNames(hh.prototype)) {
    if (!/^(execute|startTelegraph$|startFlyover$|enterPhase)/.test(m) || typeof hh.prototype[m] !== "function") continue;
    const f = hh.prototype[m];
    hh.prototype[m] = function () { const S = this.scene; if (!S || !__DG_NEW[this.typeKey]?.fx) return f.apply(this, arguments); wrapFx(S); const o = S.__dgColB; S.__dgColB = this; try { return f.apply(this, arguments) } finally { S.__dgColB = o } };
  }
}
