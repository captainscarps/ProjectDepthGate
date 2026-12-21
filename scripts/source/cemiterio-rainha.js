/* ══ p216.218: Rainha Necromante, invocações com resistência e cemitério só de esqueletos ══════════════════════════════
   • Resistência a tipo de dano: um inimigo com data_.resist = { physical: x, magical: y } recebe o dano multiplicado
     por x (golpes físicos: armas, flechas, habilidades "physical" ou sem tipo) ou por y (magia: "magical"). Ao resistir,
     mostra "RESISTE" (no máximo a cada 0,7 s por inimigo).
   • Sombra Invocada (NECRO_SHADE): resiste a dano físico (recebe 25%). Golem de Ossos (BONE_GOLEM, invocado pela Rainha
     na fase 2 e no máximo um por vez): resiste a magia (recebe 25%).
   • Inimigos do cemitério (gw-*: zumbi, coveiro, sudário, espantalho, múmia, bruxa, lobisomem, abominação, vampiro) saíram
     do jogo e as folhas foram apagadas; a Floresta da Cripta, o cemitério do Infinito e as invocações da Bruxa usam
     esqueletos variados. A folha da bruxa (gw-witch-v2) fica: é a base da Velha (gw-crone2). */
try { for (const k of ["GW_ZOMBIE", "GW_SKELETON_GRAVEDIGGER", "GW_SHEET_GHOST", "GW_PUMPKIN_SCARECROW", "GW_MUMMY", "GW_WITCH", "GW_WEREWOLF", "GW_STITCHE_BRUTE", "GW_VAMPIRE"]) delete ee[k] } catch (e) {}
try { ee.NECRO_SHADE && (ee.NECRO_SHADE.resist = { physical: .25, magical: 1 }) } catch (e) {}
{ const A0 = Uh.prototype.apply; Uh.prototype.apply = function (o) {
    try { const t = o?.target, R = t && t !== this.scene.player && t.data_?.resist;
      if (R && o.amount > 0) { const mag = o.type === "magical", m = mag ? (R.magical ?? 1) : (R.physical ?? 1);
        if (m !== 1) { o = { ...o, amount: Math.max(.1, Math.round(o.amount * m * 10) / 10) };
          const now = this.scene.time.now; if (m < 1 && !(t.__resT > now)) { t.__resT = now + 700;
            this.scene.effects?.floatText?.(t.x, t.y - (t.displayHeight || 30) * .55, mag ? "RESISTE À MAGIA" : "RESISTE A GOLPES", mag ? "#b79bff" : "#c9c9c9", 9) } } } } catch (e) {}
    return A0.call(this, o) } }
// invocações da Rainha: sombras sempre; na fase 2, a 2ª invocação de cada leva vira um Golem de Ossos (no máximo 1 vivo)
window.__queenSummonTy = function (S, b, k) {
  try { if (!ee.BONE_GOLEM || k !== 1 || b.hp / b.maxHp >= .5) return "NECRO_SHADE";
    const g = (S.enemies?.getChildren?.() ?? []).some(e => e.__summon && e.active && !e.dead && e.typeKey === "BONE_GOLEM");
    return g ? "NECRO_SHADE" : "BONE_GOLEM" } catch (e) { return "NECRO_SHADE" } };
/* p216.219: Golem de Ossos — folha nova em 128 px (scripts/gerar_golem_ossos.py → build_inimigos_novos.py: enemy-bone-golem).
   Bruto lento de ossos fundidos; resiste a magia (recebe 25%). Só aparece invocado pela Rainha Necromante na fase 2. */
try { const B = ee.MB_BASALT_COLOSSUS, R = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i);
  ee.BONE_GOLEM = { ...B, name: "Golem de Ossos", texture: "enemy-bone-golem-v2", sizeClass: "large", bodySize: 24, speed: 58, maxHp: 14, damage: 2,
    knockbackResist: .9, xp: 60, gold: { min: 4, max: 9, chance: .7 }, loot: { chance: .1, pools: ["potion"], rarities: { COMMON: 70, UNCOMMON: 30 } },
    resist: { physical: 1, magical: .25 },
    anims: { walk: { frames: R(0, 7), frameRate: 9, repeat: -1 }, run: { frames: R(0, 7), frameRate: 12, repeat: -1 }, idle: { frames: R(8, 15), frameRate: 7, repeat: -1 },
      alert: { frames: [8, 9], frameRate: 6, repeat: 0 }, attack: { frames: R(16, 23), frameRate: 11, repeat: 0 }, windup: { frames: R(16, 19), frameRate: 7, repeat: 0 },
      strike: { frames: R(20, 23), frameRate: 13, repeat: 0 }, recover: { frames: [23], frameRate: 8, repeat: 0 }, hurt: { frames: R(24, 27), frameRate: 10, repeat: 0 },
      death: { frames: R(32, 39), frameRate: 10, repeat: 0 } } };
  Si["enemy-bone-golem-v2"] = .3;   // 106 px parado × 0,3 × 2 (grande) ≈ 64 px na tela: maior que a Rainha, bruto
  const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments);
    try { const L = this.load, op = L.path; L.setPath(""); this.textures.exists("enemy-bone-golem-v2") || L.spritesheet("enemy-bone-golem-v2", "assets/pixel-art/enemies/v2/enemy-bone-golem.png", { frameWidth: 128, frameHeight: 128 }); L.setPath(op) } catch (e) {}
    return r } } catch (e) { console.warn("[golem de ossos]", e) }
/* p216.220: Sombra Invocada refeita — espectro de fumaça negra com capuz e olhos violeta (scripts/gerar_sombra.py →
   build_inimigos_novos.py: enemy-necro-shade, flutua). A folha antiga (necro-shade, 76×89) foi apagada. */
try { const R = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i), N = ee.NECRO_SHADE;
  if (N) { Object.assign(N, { texture: "enemy-necro-shade-v2",
    anims: { walk: { frames: R(0, 7), frameRate: 10, repeat: -1 }, run: { frames: R(0, 7), frameRate: 13, repeat: -1 }, idle: { frames: R(8, 15), frameRate: 8, repeat: -1 },
      alert: { frames: [8, 9], frameRate: 6, repeat: 0 }, attack: { frames: R(16, 23), frameRate: 13, repeat: 0 }, windup: { frames: R(16, 19), frameRate: 9, repeat: 0 },
      strike: { frames: R(20, 23), frameRate: 14, repeat: 0 }, recover: { frames: [23], frameRate: 8, repeat: 0 }, hurt: { frames: R(24, 27), frameRate: 12, repeat: 0 },
      death: { frames: R(32, 39), frameRate: 12, repeat: 0 } } });
    Si["enemy-necro-shade-v2"] = .4;   // 98 px parado × 0,4 ≈ 40 px na tela: do tamanho de um herói
    const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments);
      try { const L = this.load, op = L.path; L.setPath(""); this.textures.exists("enemy-necro-shade-v2") || L.spritesheet("enemy-necro-shade-v2", "assets/pixel-art/enemies/v2/enemy-necro-shade.png", { frameWidth: 128, frameHeight: 128 }); L.setPath(op) } catch (e) {}
      return r } } } catch (e) { console.warn("[sombra]", e) }

/* p216.378: a folha do Golem de Ossos nasce virada para a ESQUERDA (punho e rosto à esquerda). O jogo espelha quando o alvo está
   à esquerda (setFlipX(alvo.x < x)), o que fazia o golem andar e atacar "de costas". Para esse sprite o espelho é invertido. */
try { const SP = j.GameObjects.Sprite.prototype, F0 = SP.setFlipX;
  if (!SP.__golemFlip) { SP.__golemFlip = 1; SP.setFlipX = function (v) { return F0.call(this, this.texture?.key === "enemy-bone-golem-v2" ? !v : v) } } } catch (e) { console.warn("[golem flip]", e) }
