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
setTimeout(() => { try { __BDEF.has("boss-curupira") || __BDEF.set("boss-curupira", { type: "spritesheet", url: "assets/pixel-art/bosses/boss-curupira.png", cfg: { frameWidth: 128, frameHeight: 128 } }) } catch (e) {} }, 0);
/* ─── a fase maior ─── */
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
        { type: "torch", col: 75, row: 3 }, { type: "torch", col: 84, row: 3 }, { type: "torch", col: 94, row: 3 }],
      boss: "CURUPIRA", bossCol: 85, bossRow: 14 });
    L.corridors.push({ x: 66, y: 29, w: 6, h: 3 }, { x: 77, y: 18, w: 3, h: 7 });
  }
} catch (e) { console.warn("[aldeia]", e) }
{const P0 = bo.prototype.preload; bo.prototype.preload = function () { try { __curDefs() } catch (e) {} const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath("");
  for (const k of __ALD_TEX) this.textures.exists("ald-" + k) || L.image("ald-" + k, `assets/pixel-art/aldeia/${k}.png`);
  L.setPath(op) } catch (e) {} return r }}
/* a fogueira da aldeia ilumina e crepita */
{ const C0 = Sd.prototype.create;
  Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { if (this.levelId === "bosque" && !this.endlessRun?.()) for (const f of __ALD_FIRE) this.lighting?.addLight?.({ x: f.col * 32 + 16, y: f.row * 32 + 8, radius: 150, intensity: 1.1, flicker: 1.2, warm: !0, color: 16750130 }) } catch (e) {}
    return r } }
