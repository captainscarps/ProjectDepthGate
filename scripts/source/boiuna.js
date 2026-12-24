/* ══ p216.196/202: Profundezas Amazônicas maiores — a Aldeia da Mata e a Boiúna ══════════════════════════════════════
   A fase ganha duas salas a leste das Pedras Pintadas: a Trilha das Ocas (inimigos da mata) e a Aldeia da Mata, uma
   aldeia indígena com ocas, maloca, fogueira, jirau, rede e canoa (arte do PixelLab em assets/pixel-art/aldeia/).
   p216.202: o chefe da aldeia é a Boiúna, a cobra grande do rio (no lugar do Curupira). A cheia que ela trouxe alagou a
   aldeia: poças e marolas em volta das ocas molhadas. Ela dá o bote, avança rastejando, solta uma onda de água e cospe um
   jato de água do rio. É chefe "do meio" (midBoss): derrotá-la não encerra a fase — o Anhangá continua sendo o chefe
   final. Ao vencer, a água baixa e o Pajé agradece. Folha boss-boiuna.png (scripts/gerar_boiuna.py → build_boiuna.py),
   256 px, 8 colunas: 48–59 rastejando (ciclo de 12 quadros; 0–7 = primeiros 8) · 8–15 parada · 16–19 preparo · 20–23 bote · 24–27 dano · 32–39 morte · 40–47 jato. */
const __BOI_R = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i);
function __boiDefs() {
  const B = Yt.ANHANGA; if (Yt.BOIUNA || !B) return;
  const D = Yt.DRAGON_ANCIENT?.attacks || {};
  Yt.BOIUNA = {
    ...B, name: "Boiúna", subtitle: "A Cobra Grande do Rio", defeatedText: "BOIÚNA DERROTADA", texture: "boss-boiuna", scale: .72, bodySize: 96, bodyCenterY: 205,
    maxHp: 100, contactDamage: 2, speed: 62, xp: 700, gold: { min: 90, max: 150 }, attackCooldownMs: 1350, firstEncounter: void 0,
    attacks: {
      SLAM: { damage: 3, range: 60, width: 72, telegraphMs: 560, recoverMs: 460 },
      CHARGE: { damage: 3, speed: 470, length: 300, durationMs: 600, telegraphMs: 650, recoverMs: 560 },
      SHOCKWAVE: { damage: 2, radius: 112, telegraphMs: 820, recoverMs: 650 },
      ...(D.FIRE_BREATH ? { FIRE_BREATH: { ...D.FIRE_BREATH, damage: 2 } } : {})   // jato de água (cor de água no boss-fx/chefes-golpes)
    },
    attackPools: { 1: ["SLAM", "CHARGE", "FIRE_BREATH"], 2: ["SLAM", "CHARGE", "FIRE_BREATH", "SHOCKWAVE"], 3: ["CHARGE", "FIRE_BREATH", "SHOCKWAVE", "SLAM"] },
    phase2: { hpRatio: .5, speedMult: 1.3, cooldownMult: .65, damageMult: 1.25, radiusMult: 1.3, chargeSpeedMult: 1.2, tint: 0xb8f0ff },
    intro: { awaken: "AS ÁGUAS DO RIO SE AGITAM...", objective: "DERROTE A BOIÚNA", roarSound: "sfx-beast-alert" },
    anims: { idle: { frames: __BOI_R(8, 15), frameRate: 8, repeat: -1 }, walk: { frames: __BOI_R(48, 59), frameRate: 12, repeat: -1 },
      attack: { frames: __BOI_R(16, 23), frameRate: 12, repeat: 0 }, windup: { frames: __BOI_R(16, 19), frameRate: 9, repeat: 0 },
      strike: { frames: __BOI_R(20, 23), frameRate: 13, repeat: 0 }, hurt: { frames: __BOI_R(24, 27), frameRate: 12, repeat: 0 },
      death: { frames: __BOI_R(32, 39), frameRate: 8, repeat: 0 }, phase: { frames: __BOI_R(40, 47), frameRate: 10, repeat: 0 },
      special: { frames: __BOI_R(40, 47), frameRate: 10, repeat: -1 } }
  };
  Yt.BOIUNA.attackPools[1] = Yt.BOIUNA.attackPools[1].filter(k => Yt.BOIUNA.attacks[k]);
  for (const n of [2, 3]) Yt.BOIUNA.attackPools[n] = Yt.BOIUNA.attackPools[n].filter(k => Yt.BOIUNA.attacks[k]);
  try { __BEL.BOIUNA = "water"; try { __BG_FLAV["boss-boiuna"] = "water" } catch (e) {} } catch (e) {}
}
window.__boiDefs = __boiDefs; try { __boiDefs() } catch (e) {} setTimeout(() => { try { __boiDefs() } catch (e) {} }, 0);
/* o Anhangá (base da Boiúna) só existe depois da tela de abertura: a definição também roda no preload do jogo */
{ const GP = Sd.prototype.preload; Sd.prototype.preload = function () { try { __boiDefs() } catch (e) {} return GP?.apply(this, arguments) } }
/* a folha entra na lista de chefes (carregada só nas fases que têm a Boiúna e no bestiário) */
setTimeout(() => { try { __BDEF.has("boss-boiuna") || __BDEF.set("boss-boiuna", { type: "spritesheet", url: "assets/pixel-art/bosses/boss-boiuna.png?r=203", cfg: { frameWidth: 256, frameHeight: 256 } }) } catch (e) {} }, 0);
/* ─── a fase maior ─── */
/* "?r=202": força baixar a arte nova em quem ainda tinha a versão anterior guardada */
const __ALD_TEX = ["oca-a", "oca-b", "maloca", "fogueira", "jirau", "rede", "canoa"];
const __ALD_FIRE = [{ col: 85, row: 12 }];
/* p216.204: árvores amazônicas, palmeiras, bananeiras, juncos e vitórias-régias (scripts/gerar_aldeia_natureza.py); as
   que encostam nas clareiras e na margem do rio vêm na lista "front" do bqb-meta.json (scripts/build_aldeia_mapa.py) */
const __ALD_NAT = ["sumauma", "palmeira", "bananeira", "margem", "vitoria"].flatMap(k => [0, 1, 2, 3].map(i => "nat-" + k + i));
try {
  const L = ki.bosque;
  if (L && !L.rooms.some(r => r.id === "bosque-30")) {
    L.world.cols = Math.max(L.world.cols, 112);   // chão desenhado (bqb-*) vai até 112 colunas (o rio fica em 102–112)
    const S = (tex, col, row, bw, bh) => ({ type: "sprite", tex: /^nat-/.test(tex) ? tex : "ald-" + tex, col, row, solid: !!bw, ...(bw ? { bw, bh } : {}) });
    L.rooms.push({ id: "bosque-31", name: "Trilha das Ocas", rect: { x: 72, y: 25, w: 13, h: 10 }, ambient: .32, walls: [],
      enemies: [{ type: "GOBLIN_AMA", col: 79, row: 28 }, { type: "GOBLIN_ARCHER_AMA", col: 82, row: 27 }, { type: "GOBLIN_ARCHER_AMA", col: 75, row: 32 },
        { type: "HUNTER_HOUND_AMA", col: 80, row: 32 }, { type: "ORC_WARRIOR_AMA", col: 82, row: 31, elite: !0 }],
      decor: [S("canoa", 74, 28, 40, 14), S("jirau", 83, 33, 40, 12), { type: "sprite", tex: "nb-grass6", col: 76, row: 33, solid: !1 }, { type: "sprite", tex: "nb-stump5", col: 73, row: 33, solid: !0, bw: 11, bh: 10 },
        { type: "torch", col: 75, row: 24 }, { type: "torch", col: 82, row: 24 }] });
    L.rooms.push({ id: "bosque-30", name: "Aldeia da Mata", rect: { x: 70, y: 4, w: 32, h: 14 }, ambient: .3, walls: [], enemies: [], midBoss: !0,
      decor: [S("oca-a", 74, 8, 84, 22), S("maloca", 86, 7, 96, 24), S("oca-b", 96, 8, 84, 22), S("oca-b", 73, 17, 84, 22), S("oca-a", 97, 17, 84, 22),
        S("fogueira", 85, 12, 34, 14), S("jirau", 79, 14, 40, 12), S("rede", 92, 14, 40, 10), S("canoa", 100, 14, 40, 14), S("nat-bananeira0", 100, 6, 30, 12), S("nat-palmeira2", 99, 10, 20, 10), S("nat-bananeira2", 71, 12, 30, 12), S("nat-palmeira1", 92, 5, 20, 10),
        { type: "sprite", tex: "nb-grass4", col: 81, row: 16, solid: !1 }, { type: "sprite", tex: "nb-grass6", col: 89, row: 5, solid: !1 },
        { type: "torch", col: 70, row: 3 }, { type: "torch", col: 99, row: 3 }],   // tochas nos cantos: luz forte em cima das ocas apagava a sombra delas
      boss: "BOIUNA", bossCol: 85, bossRow: 14 });
    L.corridors.push({ x: 66, y: 29, w: 6, h: 3 }, { x: 77, y: 18, w: 3, h: 7 });
  }
} catch (e) { console.warn("[aldeia]", e) }
{const P0 = bo.prototype.preload; bo.prototype.preload = function () { try { __boiDefs() } catch (e) {} const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath("");
  for (const k of __ALD_TEX) this.textures.exists("ald-" + k) || L.image("ald-" + k, `assets/pixel-art/aldeia/${k}.png?r=202`);
  for (const k of __ALD_NAT) this.textures.exists(k) || L.image(k, `assets/pixel-art/aldeia/${k}.png?r=204`);
  this.textures.exists("npc-paje") || L.spritesheet("npc-paje", "assets/pixel-art/aldeia/paje.png?r=202", { frameWidth: 128, frameHeight: 128 });
  L.setPath(op) } catch (e) {} return r }}
/* a fogueira da aldeia ilumina e crepita */
{ const C0 = Sd.prototype.create;
  Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { if (this.levelId === "bosque" && !this.endlessRun?.()) for (const f of __ALD_FIRE) this.lighting?.addLight?.({ x: f.col * 32 + 16, y: f.row * 32 + 8, radius: 140, intensity: .9, flicker: 1.2, warm: !0, color: 16750130 }) } catch (e) {}
    return r } }
/* ─── aldeia alagada (a cheia da Boiúna) e o Pajé que agradece ──────────────────────────────────────────────────────
   Enquanto a Boiúna vive, a água do rio tomou a aldeia: ocas e maloca escuras de molhadas, poças largas em volta delas
   e marolas que se abrem na água. Ao derrotá-la a água baixa aos poucos, o Pajé sai da maloca, vai até o herói, agradece
   e dá a bênção (vida cheia). Num "Continuar" com a aldeia já salva, não há água e o Pajé fica perto da maloca.
   Folha do Pajé: aldeia/paje.png (scripts/gerar_paje.py → scripts/build_paje.py): 0–7 parado · 8–15 agradece. */
const __PAJE_FALAS = [   // curtas: a caixa da história tem 4 linhas antes do botão
  "Guerreiro... você acalmou a Boiúna.",
  "A cobra grande guarda o rio. Envenenaram as águas e a fúria dela trouxe a cheia que destruiu a aldeia.",
  "Leve a bênção do nosso povo até o Anhangá."
];
function __aldHuts(S) { return S.children.list.filter(o => o.texture && /^ald-(oca-a|oca-b|maloca)$/.test(o.texture.key)) }
function __aldAgua(S) {
  if (S.__aldAgua) return; const A = S.__aldAgua = [], R = (a, b) => a + Math.random() * (b - a);
  const poca = (x, y, w, h) => {
    const e = S.add.ellipse(x, y, w, h, 0x2f6f9a, .42).setDepth(1.5), brilho = S.add.ellipse(x - w * .12, y - h * .12, w * .55, h * .4, 0x9fd8f0, .16).setDepth(1.6);
    A.push(e, brilho); S.tweens.add({ targets: brilho, alpha: .05, duration: R(1400, 2200), yoyo: !0, repeat: -1 });
    const marola = () => { if (!S.__aldAgua || !e.active) return;
      const r = S.add.ellipse(x + R(-w * .3, w * .3), y + R(-h * .2, h * .2), 6, 3).setStrokeStyle(1.5, 0xcfefff, .7).setDepth(1.7);
      S.tweens.add({ targets: r, scaleX: R(5, 8), scaleY: R(5, 8), alpha: 0, duration: R(1400, 2000), onComplete: () => r.destroy() });
      S.time.delayedCall(R(700, 1600), marola) };
    S.time.delayedCall(R(0, 900), marola);
  };
  for (const h of __aldHuts(S)) { const b = h.getBounds(); h.setTint(0x7c8a90); h.__aldTint = 1;
    poca(b.centerX, b.bottom - 6, b.width * 1.25, Math.max(34, b.height * .3));
    poca(b.centerX + R(-b.width * .6, b.width * .6), b.bottom + R(20, 46), R(60, 110), R(22, 34)) }
  // poças soltas dentro da aldeia (sala cols 70–99, rows 4–17)
  for (let i = 0; i < 7; i++) poca(R(74, 96) * 32, R(6, 16) * 32, R(70, 150), R(24, 46));
}
function __aldSeca(S) {
  const A = S.__aldAgua || []; S.__aldAgua = null;
  for (const o of A) o.active && S.tweens.add({ targets: o, alpha: 0, scaleX: (o.scaleX || 1) * .6, scaleY: (o.scaleY || 1) * .6, duration: 2600, delay: Math.random() * 900, onComplete: () => o.destroy() });
  for (const h of __aldHuts(S)) if (h.__aldTint) { const t = { v: 0 };
    S.tweens.add({ targets: t, v: 1, duration: 3000, onUpdate: () => { const c = j.Display.Color.Interpolate.ColorWithColor({ r: 124, g: 138, b: 144 }, { r: 255, g: 255, b: 255 }, 1, t.v); h.setTint(j.Display.Color.GetColor(c.r, c.g, c.b)) }, onComplete: () => h.clearTint() }) }
}
function __aldPaje(S, falar) {
  if (S.__aldPaje || !S.textures.exists("npc-paje")) return;
  if (!S.anims.exists("npc-paje-idle")) {
    S.anims.create({ key: "npc-paje-idle", frames: S.anims.generateFrameNumbers("npc-paje", { start: 0, end: 7 }), frameRate: 6, repeat: -1 });
    S.anims.create({ key: "npc-paje-agradece", frames: S.anims.generateFrameNumbers("npc-paje", { start: 8, end: 15 }), frameRate: 7, repeat: 0 });
  }
  const m = __aldHuts(S).find(h => h.texture.key === "ald-maloca"), b = m ? m.getBounds() : { centerX: 86 * 32, bottom: 8 * 32 };
  const p = S.add.sprite(b.centerX, b.bottom + 6, "npc-paje", 0).setOrigin(.5, .85).setScale(.46).play("npc-paje-idle"); S.__aldPaje = p;
  const sh = S.add.ellipse(p.x, p.y + 2, 26, 8, 0x000000, .35);
  const upd = () => { if (!p.active) return; p.setDepth(p.y); sh.setPosition(p.x, p.y + 2).setDepth(p.y - 1); const P = S.player; P && Math.abs(P.x - p.x) > 4 && p.setFlipX(P.x < p.x) };
  S.events.on("postupdate", upd); p.once("destroy", () => { S.events.off("postupdate", upd); sh.destroy() });
  if (!falar) return;
  p.setAlpha(0); S.tweens.add({ targets: p, alpha: 1, duration: 500 });
  const P = S.player, tx = P ? P.x + (P.x > p.x ? -46 : 46) : p.x, ty = P ? P.y : p.y + 60;
  S.tweens.add({ targets: p, x: tx, y: ty, duration: Math.min(2600, Math.hypot(tx - p.x, ty - p.y) * 14), delay: 600, onComplete: () => {
    p.play("npc-paje-agradece"); p.once("animationcomplete", () => p.play("npc-paje-idle"));
    S.game.events.emit("story:show", { title: "Pajé da Aldeia da Mata", lines: __PAJE_FALAS });
    S.game.events.once("story:closed", () => { if (!S.scene.isActive()) return;
      try { const Pl = S.player; Pl.heal ? Pl.heal(Pl.maxHp) : (Pl.hp = Pl.maxHp, S.game.events.emit("hud:hp", Pl.hp, Pl.maxHp)); S.effects?.burstTinted?.(Pl.x, Pl.y, 0x8ae0b0, 18) } catch (e) {}
      S.game.events.emit("ui:banner", "BÊNÇÃO DO PAJÉ — VIDA RESTAURADA", "#8ae0b0") });
  } });
}
{ const C1 = Sd.prototype.create;
  Sd.prototype.create = function () { const r = C1.apply(this, arguments);
    try { if (this.levelId === "bosque" && !this.endlessRun?.()) { const S = this;
      S.time.delayedCall(60, () => {
        // a elipse de sombra genérica fica embaixo da origem do sprite (abaixo da base desenhada): nas peças da aldeia a
        // sombra já vem desenhada na arte, então a genérica sai
        for (const o of S.children.list.filter(o => o.texture && /^ald-/.test(o.texture.key))) for (const e of S.children.list) if (e.type === "Ellipse" && (e.depth | 0) <= 1 && Math.abs(e.x - o.x) < 6 && Math.abs(e.y - o.y) < 8) e.destroy();
        const rm = S.roomManager?.byId?.get("bosque-30"); if (rm?.state === "cleared") __aldPaje(S, !1); else __aldAgua(S) }) } } catch (e) {}
    return r } }
/* p216.204: o rio da Boiúna na lateral leste — vitórias-régias boiando e brilhos da correnteza descendo o rio.
   A curva é a mesma de scripts/build_aldeia_mapa.py (RC = centro, RW = meia largura da água). */
const __RIO_C = y => 3392 + 38 * Math.sin(y / 205 + .6) + 16 * Math.sin(y / 71 + 2.1), __RIO_W = y => 78 + 10 * Math.sin(y / 130 + 1.3);
{ const C3 = Sd.prototype.create;
  Sd.prototype.create = function () { const r = C3.apply(this, arguments);
    try { if (this.levelId === "bosque" && !this.endlessRun?.()) { const S = this, R = (a, b) => a + Math.random() * (b - a);
      for (const [y, k, o, s] of [[150, 0, -.45, .5], [330, 2, .4, .45], [520, 1, -.5, .5], [760, 3, .35, .45], [980, 0, .45, .5], [1190, 2, -.4, .45], [60, 3, .2, .4], [640, 1, .1, .4]]) {
        const x = __RIO_C(y) + __RIO_W(y) * o; if (!S.textures.exists("nat-vitoria" + k)) continue;
        const v = S.add.image(x, y, "nat-vitoria" + k).setScale(s).setDepth(1.3).setFlipX(Math.random() < .5);
        S.tweens.add({ targets: v, y: y + 2, angle: R(-3, 3), duration: R(1800, 2600), yoyo: !0, repeat: -1, ease: "Sine.easeInOut" }) }
      const brilho = () => { if (!S.scene.isActive()) return; const cam = S.cameras.main, y0 = R(cam.worldView.top - 40, cam.worldView.bottom);
        if (cam.worldView.right > 3260) { const x = __RIO_C(y0) + __RIO_W(y0) * R(-.75, .75), b = S.add.rectangle(x, y0, R(6, 14), 2, 0xbfe6d6, .7).setDepth(1.25);
          S.tweens.add({ targets: b, y: y0 + R(50, 90), x: x + R(-6, 6), alpha: 0, duration: R(1400, 2200), onComplete: () => b.destroy() }) }
        S.time.delayedCall(R(70, 150), brilho) };
      brilho() } } catch (e) {}
    return r } }
/* p216.203: rastro molhado — ao rastejar, a Boiúna deixa marolas e respingos na grama */
{ const C2 = Sd.prototype.create;
  Sd.prototype.create = function () { const r = C2.apply(this, arguments);
    try { const S = this; let lx = null, ly = null, t = 0, bo = null, nf = 0;
      const fn = (_, dt) => { if (!(bo?.active && !bo.dead)) { bo = null; if (++nf % 40 === 0) bo = S.children.list.find(o => o.typeKey === "BOIUNA" && o.active && !o.dead) } const b = bo; if (!b) { lx = null; return }
        const bb = b.getBounds(), x = bb.centerX, y = bb.bottom - 8; if (lx == null) { lx = x; ly = y; return }
        t += dt || 16; if (Math.hypot(x - lx, y - ly) < 22 || t < 120) return; t = 0; lx = x; ly = y;
        const w = bb.width * .7, rg = S.add.ellipse(x + (Math.random() - .5) * w * .5, y, w * .5, 10).setStrokeStyle(2, 0xbfe8ff, .6).setDepth(1.7);
        S.tweens.add({ targets: rg, scaleX: 1.8, scaleY: 1.8, alpha: 0, duration: 900, onComplete: () => rg.destroy() });
        const pd = S.add.ellipse(x, y, w * .8, 14, 0x2f6f9a, .3).setDepth(1.5);
        S.tweens.add({ targets: pd, alpha: 0, duration: 2200, onComplete: () => pd.destroy() });
        try { S.effects?.burstTinted?.(x + (Math.random() - .5) * w * .6, y - 4, 0x9fd8f0, 4) } catch (e) {} };
      S.events.on("postupdate", fn); S.events.once("shutdown", () => S.events.off("postupdate", fn)) } catch (e) {}
    return r } }
{ const D0 = Sd.prototype.onBossDefeated;
  Sd.prototype.onBossDefeated = function (b) { const r = D0.apply(this, arguments);
    try { if (b?.typeKey === "BOIUNA") { const S = this; S.time.delayedCall(1200, () => __aldSeca(S)); S.time.delayedCall(3200, () => S.scene.isActive() && __aldPaje(S, !0)) } } catch (e) {}
    return r } }
