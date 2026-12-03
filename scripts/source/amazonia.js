/* ══ p216.195: inimigos das Profundezas Amazônicas com vestes indígenas ═════════════════════════════════════════════
   Versões próprias (PixelLab, com o desenho novo de cada um como referência) com cocar de penas de arara, pintura de
   urucum e jenipapo, saia de palha trançada e colar de sementes; armas de madeira (lança, zarabatana, borduna, facas de
   osso). Folhas <textura>-ama → assets/pixel-art/enemies/v2/<textura>-ama.png (mesma montagem de inimigos-novos.js).
   Só a fase "bosque" troca: os tipos viram *_AMA direto nos dados da fase (o bestiário mostra onde cada um aparece).
   O Cão de Caça do Caçador (companheiro do herói) continua o mesmo; só o inimigo da mata muda. */
const __AMA = {   // tipo base → [tipo novo, nome, textura nova, altura do desenho novo (build)]
  GOBLIN: ["GOBLIN_AMA", "Goblin da Mata", "mk3e-goblin-ama", 99],
  GOBLIN_ARCHER: ["GOBLIN_ARCHER_AMA", "Zarabatana da Mata", "mk3e-goblin-archer-ama", 100],
  GOBLIN_ASSASSIN: ["GOBLIN_ASSASSIN_AMA", "Espreitador da Mata", "mk3e-goblin-assassin-ama", 99],
  TROLL: ["TROLL_AMA", "Troll da Mata", "mk3e-troll-ama", 109.5],
  ORC_WARRIOR: ["ORC_WARRIOR_AMA", "Orc Guerreiro da Mata", "mk3e-orc-warrior-ama", 121.5],
  HUNTER_HOUND: ["HUNTER_HOUND_AMA", "Cão de Caça da Mata", "hunter-hound-ama", 91]
};
{
  const R = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i);
  const H0 = { GOBLIN: 101, GOBLIN_ARCHER: 95.5, GOBLIN_ASSASSIN: 99, TROLL: 103, ORC_WARRIOR: 108.5 };   // altura do desenho base (-v2)
  for (const [k, [nk, nm, tx, h]] of Object.entries(__AMA)) {
    const d = ee[k]; if (!d || !h) continue;
    const t = tx + "-v2";
    try { Si[t] = k === "HUNTER_HOUND" ? (Si[d.texture] ?? 1) * 68 / h : (Si[d.texture] ?? 1) * H0[k] / h } catch (e) {}
    ee[nk] = { ...d, name: nm, texture: t,
      anims: { idle: { frames: R(8, 15), frameRate: 7, repeat: -1 }, walk: { frames: R(0, 7), frameRate: 11, repeat: -1 }, run: { frames: R(0, 7), frameRate: 14, repeat: -1 },
        hurt: { frames: R(24, 27), frameRate: 14, repeat: 0 }, death: { frames: R(32, 39), frameRate: 15, repeat: 0 }, alert: { frames: [8, 9], frameRate: 6, repeat: 0 },
        windup: { frames: R(16, 19), frameRate: 8, repeat: 0 }, strike: { frames: R(20, 23), frameRate: 14, repeat: 0 }, attack: { frames: R(16, 23), frameRate: 12, repeat: 0 } } };
  }
  try { for (const r of ki.bosque?.rooms || []) if (r.enemies?.length) r.enemies = r.enemies.map(e => { const a = __AMA[e.type]; return a && ee[a[0]] && !e.boss ? { ...e, type: a[0] } : e }) } catch (e) {}
}
{const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath("");
  for (const [, , tx, h] of Object.values(__AMA)) h && !this.textures.exists(tx + "-v2") && L.spritesheet(tx + "-v2", `assets/pixel-art/enemies/v2/${tx}.png`, { frameWidth: 128, frameHeight: 128 });
  L.setPath(op) } catch (e) {} return r }}
