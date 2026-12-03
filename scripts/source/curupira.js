/* ══ p216.196: Profundezas Amazônicas maiores — a Aldeia da Mata e o Curupira ═══════════════════════════════════════
   A fase ganha duas salas a leste das Pedras Pintadas: a Trilha das Ocas (inimigos da mata) e a Aldeia da Mata, uma
   aldeia indígena com ocas, maloca, fogueira, jirau, rede e canoa (arte do PixelLab em assets/pixel-art/aldeia/).
   No meio da aldeia o Curupira, guardião da mata de cabelos de fogo e pés virados para trás, é um chefe novo: corre
   rápido, arremessa bolas de fogo, sopra fogo, faz o chão arder e, enfurecido, chama uma chuva de brasas.
   Ele é chefe "do meio" (midBoss): derrotá-lo não encerra a fase — o Anhangá continua sendo o chefe final, atrás do
   portão dos selos. Folha boss-curupira.png (scripts/gerar_curupira.py → scripts/build_curupira.py), 128 px, 8 colunas:
   0–7 correndo · 8–15 parado · 16–19 preparo · 20–23 golpe · 24–27 dano · 32–39 morte · 40–47 especial. */
const __CUR_R = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i);
function __curDefs() {
  const B = Yt.ANHANGA; if (Yt.CURUPIRA || !B) return;
  const D = Yt.DRAGON_ANCIENT?.attacks || {};
  Yt.CURUPIRA = {
    ...B, name: "Curupira", subtitle: "O Guardião de Fogo da Mata", texture: "boss-curupira", scale: 1.05, bodySize: 40,
    maxHp: 95, contactDamage: 2, speed: 78, xp: 700, gold: { min: 90, max: 150 }, attackCooldownMs: 1350, firstEncounter: void 0,
    attacks: {
      SLAM: { damage: 3, range: 60, width: 72, telegraphMs: 560, recoverMs: 460 },
      CHARGE: { damage: 3, speed: 470, length: 300, durationMs: 600, telegraphMs: 650, recoverMs: 560 },
      SHOCKWAVE: { damage: 2, radius: 112, telegraphMs: 820, recoverMs: 650 },
      ...(D.FIRE_BREATH ? { FIRE_BREATH: { ...D.FIRE_BREATH, damage: 2 } } : {}),
      ...(D.FIRE_METEOR ? { FIRE_METEOR: { ...D.FIRE_METEOR, damage: 2 } } : {})
    },
    attackPools: { 1: ["SLAM", "CHARGE", "FIRE_BREATH"], 2: ["SLAM", "CHARGE", "FIRE_BREATH", "SHOCKWAVE", "FIRE_METEOR"], 3: ["CHARGE", "FIRE_BREATH", "SHOCKWAVE", "FIRE_METEOR"] },
    phase2: { hpRatio: .5, speedMult: 1.3, cooldownMult: .65, damageMult: 1.25, radiusMult: 1.3, chargeSpeedMult: 1.2, tint: 0xffd0a0 },
    intro: { awaken: "AS CHAMAS DA MATA DESPERTAM...", objective: "DERROTE O CURUPIRA", roarSound: "sfx-beast-alert" },
    anims: { idle: { frames: __CUR_R(8, 15), frameRate: 8, repeat: -1 }, walk: { frames: __CUR_R(0, 7), frameRate: 13, repeat: -1 },
      attack: { frames: __CUR_R(16, 23), frameRate: 12, repeat: 0 }, windup: { frames: __CUR_R(16, 19), frameRate: 9, repeat: 0 },
      strike: { frames: __CUR_R(20, 23), frameRate: 13, repeat: 0 }, hurt: { frames: __CUR_R(24, 27), frameRate: 12, repeat: 0 },
      death: { frames: __CUR_R(32, 39), frameRate: 8, repeat: 0 }, phase: { frames: __CUR_R(40, 47), frameRate: 10, repeat: 0 },
      special: { frames: __CUR_R(40, 47), frameRate: 10, repeat: -1 } }
  };
  Yt.CURUPIRA.attackPools[1] = Yt.CURUPIRA.attackPools[1].filter(k => Yt.CURUPIRA.attacks[k]);
  for (const n of [2, 3]) Yt.CURUPIRA.attackPools[n] = Yt.CURUPIRA.attackPools[n].filter(k => Yt.CURUPIRA.attacks[k]);
  try { __BEL.CURUPIRA = "fire" } catch (e) {}
}
window.__curDefs = __curDefs; try { __curDefs() } catch (e) {} setTimeout(() => { try { __curDefs() } catch (e) {} }, 0);
/* o Anhangá (base do Curupira) só existe depois da tela de abertura: a definição também roda no preload do jogo */
{ const GP = Sd.prototype.preload; Sd.prototype.preload = function () { try { __curDefs() } catch (e) {} return GP?.apply(this, arguments) } }
/* a folha entra na lista de chefes (carregada só nas fases que têm o Curupira e no bestiário) */
setTimeout(() => { try { __BDEF.has("boss-curupira") || __BDEF.set("boss-curupira", { type: "spritesheet", url: "assets/pixel-art/bosses/boss-curupira.png?r=200", cfg: { frameWidth: 128, frameHeight: 128 } }) } catch (e) {} }, 0);
/* ─── a fase maior ─── */
/* "?r=200": força baixar a arte nova (Curupira e peças da aldeia) em quem ainda tinha a versão anterior guardada */
const __ALD_TEX = ["oca-a", "oca-b", "maloca", "fogueira", "jirau", "rede", "canoa"];
const __ALD_FIRE = [{ col: 85, row: 12 }];
try {
  const L = ki.bosque;
  if (L && !L.rooms.some(r => r.id === "bosque-30")) {
    L.world.cols = Math.max(L.world.cols, 104);   // chão desenhado (bqb-*) vai até 104 colunas
    const S = (tex, col, row, bw, bh) => ({ type: "sprite", tex: "ald-" + tex, col, row, solid: !!bw, ...(bw ? { bw, bh } : {}) });
    L.rooms.push({ id: "bosque-31", name: "Trilha das Ocas", rect: { x: 72, y: 25, w: 13, h: 10 }, ambient: .32, walls: [],
      enemies: [{ type: "GOBLIN_AMA", col: 79, row: 28 }, { type: "GOBLIN_ARCHER_AMA", col: 82, row: 27 }, { type: "GOBLIN_ARCHER_AMA", col: 75, row: 32 },
        { type: "HUNTER_HOUND_AMA", col: 80, row: 32 }, { type: "ORC_WARRIOR_AMA", col: 82, row: 31, elite: !0 }],
      decor: [S("canoa", 74, 28, 40, 14), S("jirau", 83, 33, 40, 12), { type: "sprite", tex: "nb-grass6", col: 76, row: 33, solid: !1 }, { type: "sprite", tex: "nb-stump5", col: 73, row: 33, solid: !0, bw: 11, bh: 10 },
        { type: "torch", col: 75, row: 24 }, { type: "torch", col: 82, row: 24 }] });
    L.rooms.push({ id: "bosque-30", name: "Aldeia da Mata", rect: { x: 70, y: 4, w: 30, h: 14 }, ambient: .3, walls: [], enemies: [], midBoss: !0,
      decor: [S("oca-a", 74, 8, 84, 22), S("maloca", 86, 7, 96, 24), S("oca-b", 96, 8, 84, 22), S("oca-b", 73, 17, 84, 22), S("oca-a", 97, 17, 84, 22),
        S("fogueira", 85, 12, 34, 14), S("jirau", 79, 14, 40, 12), S("rede", 92, 14, 40, 10), S("canoa", 90, 17, 40, 14),
        { type: "sprite", tex: "nb-grass4", col: 81, row: 16, solid: !1 }, { type: "sprite", tex: "nb-grass6", col: 89, row: 5, solid: !1 },
        { type: "torch", col: 70, row: 3 }, { type: "torch", col: 99, row: 3 }],   // tochas nos cantos: luz forte em cima das ocas apagava a sombra delas
      boss: "CURUPIRA", bossCol: 85, bossRow: 14 });
    L.corridors.push({ x: 66, y: 29, w: 6, h: 3 }, { x: 77, y: 18, w: 3, h: 7 });
  }
} catch (e) { console.warn("[aldeia]", e) }
{const P0 = bo.prototype.preload; bo.prototype.preload = function () { try { __curDefs() } catch (e) {} const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath("");
  for (const k of __ALD_TEX) this.textures.exists("ald-" + k) || L.image("ald-" + k, `assets/pixel-art/aldeia/${k}.png?r=200`);
  this.textures.exists("npc-paje") || L.spritesheet("npc-paje", "assets/pixel-art/aldeia/paje.png?r=200", { frameWidth: 128, frameHeight: 128 });
  L.setPath(op) } catch (e) {} return r }}
/* a fogueira da aldeia ilumina e crepita */
{ const C0 = Sd.prototype.create;
  Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { if (this.levelId === "bosque" && !this.endlessRun?.()) for (const f of __ALD_FIRE) this.lighting?.addLight?.({ x: f.col * 32 + 16, y: f.row * 32 + 8, radius: 140, intensity: .9, flicker: 1.2, warm: !0, color: 16750130 }) } catch (e) {}
    return r } }
/* ─── aldeia em chamas (o Curupira queimou a aldeia) e o Pajé que agradece ───────────────────────────────────────────
   Enquanto o Curupira vive, as ocas e a maloca estão chamuscadas e pegando fogo (labaredas, brasas, fumaça e luz).
   Ao derrotá-lo o fogo morre aos poucos, o Pajé sai da maloca, vai até o herói, agradece e dá a bênção (vida cheia).
   Num "Continuar" com a aldeia já salva, não há fogo e o Pajé fica perto da maloca. Folha do Pajé: aldeia/paje.png
   (scripts/gerar_paje.py → scripts/build_paje.py): 0–7 parado · 8–15 agradece. */
const __PAJE_FALAS = [   // curtas: a caixa da história tem 4 linhas antes do botão
  "Guerreiro... você acalmou o Curupira.",
  "Ele guarda a mata. Derrubaram as árvores sagradas e a fúria dele queimou a aldeia.",
  "Leve a bênção do nosso povo até o Anhangá."
];
function __aldHuts(S) { return S.children.list.filter(o => o.texture && /^ald-(oca-a|oca-b|maloca)$/.test(o.texture.key)) }
function __aldFogo(S) {
  if (S.__aldFire) return; S.__aldFire = []; const R = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  if (!S.anims.exists("torch-flame-burn")) return;
  for (const h of __aldHuts(S)) {
    const b = h.getBounds(); h.setTint(0x6a4a3e); h.__aldTint = 1;
    const n = h.texture.key === "ald-maloca" ? 6 : 5;
    for (let i = 0; i < n; i++) {
      const x = b.left + b.width * (.15 + .7 * i / Math.max(1, n - 1)) + R(-8, 8), y = b.top + b.height * (.3 + Math.random() * .5);
      const f = S.add.sprite(x, y, "torch-flame", 0).play({ key: "torch-flame-burn", startFrame: R(0, 4) }).setOrigin(.5, 1).setScale(2.4 + Math.random() * 1.4).setDepth(h.depth + 1).setBlendMode(j.BlendModes.ADD);
      S.__aldFire.push({ o: f, k: "chama" });
      if (i % 2 === 0) { const L = S.lighting?.addLight?.({ x, y: y - 10, radius: 110, intensity: .95, flicker: 1.5, warm: !0, color: 16742954 }); L && S.__aldFire.push({ o: L, k: "luz" }) }
    }
    try {
      const sm = S.add.particles(b.centerX, b.top + b.height * .3, "px", { x: { min: -b.width * .3, max: b.width * .3 }, speedY: { min: -38, max: -18 }, speedX: { min: -8, max: 8 },
        scale: { start: 4, end: 12 }, alpha: { start: .45, end: 0 }, tint: 0x2a2624, lifespan: 3000, frequency: 90 }).setDepth(h.depth + 3);
      const em = S.add.particles(b.centerX, b.top + b.height * .45, "px", { x: { min: -b.width * .3, max: b.width * .3 }, speedY: { min: -70, max: -30 }, speedX: { min: -20, max: 20 },
        scale: { start: 1.2, end: 0 }, alpha: { start: 1, end: 0 }, tint: [0xffb040, 0xff6a20, 0xffe080], lifespan: 1200, frequency: 90, blendMode: "ADD" }).setDepth(h.depth + 2);
      S.__aldFire.push({ o: sm, k: "fumaca" }, { o: em, k: "brasa" });
    } catch (e) {}
  }
}
function __aldApaga(S) {
  const F = S.__aldFire || []; S.__aldFire = null;
  for (const it of F) {
    if (it.k === "luz") { const L = S.lighting?.lights, i = L ? L.indexOf(it.o) : -1; S.time.delayedCall(1400, () => { i >= 0 && L.indexOf(it.o) >= 0 && L.splice(L.indexOf(it.o), 1) }); continue }
    if (it.k === "brasa") { it.o.stop?.(); S.time.delayedCall(1500, () => it.o.destroy()); continue }
    if (it.k === "fumaca") { S.time.delayedCall(4500, () => it.o.stop?.()); S.time.delayedCall(8000, () => it.o.destroy()); continue }
    if (it.k === "sombra") continue;
    S.tweens.add({ targets: it.o, alpha: 0, scaleX: .2, scaleY: .2, duration: 1600, delay: Math.random() * 600, onComplete: () => it.o.destroy() });
  }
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
        const rm = S.roomManager?.byId?.get("bosque-30"); if (rm?.state === "cleared") __aldPaje(S, !1); else __aldFogo(S) }) } } catch (e) {}
    return r } }
{ const D0 = Sd.prototype.onBossDefeated;
  Sd.prototype.onBossDefeated = function (b) { const r = D0.apply(this, arguments);
    try { if (b?.typeKey === "CURUPIRA") { const S = this; S.time.delayedCall(1200, () => __aldApaga(S)); S.time.delayedCall(3200, () => S.scene.isActive() && __aldPaje(S, !0)) } } catch (e) {}
    return r } }
