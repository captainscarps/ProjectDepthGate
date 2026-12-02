/* ══ p216.149 — sons do ElevenLabs ligados ao jogo ═══════════════════════════════════════════════════════════════
   • Inimigos: uma classificação só (família de voz) para avistar, sentir dor e morrer — antes eram três listas
     diferentes e muita coisa caía no som genérico. Famílias novas: feminina (bruxa, harpia, górgona, rainha), zumbi,
     golem/pedra, planta/árvore, humano, fera grande (minotauro, mantícora, urso).
   • Chefes: risada com a voz do gênero certo (feminina, masculina) ou rugido para monstros.
   • Habilidades com som próprio: Necromante, Caçador (lobo, falcão), Xamã, Druida (javali, lobisomem, águia), Bruxo.
   • Druida transformado ataca com mordida (lobisomem/felinos) ou investida (javali) no lugar do som da arma.
   Sons: assets/audio/sfx/sfx-bank.* (scripts/gerar_sfx_eleven.py + scripts/build_sfx_eleven.py). */
function __sfxFam(e, kind) {
  let f = "beast";
  try {
    const k = String(e?.data_?.key || e?.typeKey || e?.def?.key || "").toUpperCase(), t = String(e?.data_?.texture || e?.def?.texture || e?.texture?.key || "").toLowerCase(),
      n = String(e?.data_?.name || "").toLowerCase(), all = k + " " + t + " " + n;
    const T = re => re.test(all);
    if (T(/WITCH|HARPY|HARPIA|GORGON|GÓRGONA|NECRO.?QUEEN|RAINHA|BANSHEE|MEDUSA|SIREN|SEREIA|GUARDIAN-FALLEN|ELYNDRA|BRUXA|CRONE|VELHA/i)) f = "female";
    else if (T(/MIMIC/i)) f = "mimic";
    else if (T(/DRAGON_PRIEST|DRAGON_KNIGHT|dragon-priest|dragon-knight|CULTIST|ZEALOT|ASHBLADE|VAMPIRE|ANUBIS|SAGE|TENGU|ANHANG|SACERDOTE|CAVALEIRO/i)) f = "human";
    else if (T(/DRAGON|WYRM|DRAKE|DRAG[ÃA]O/i)) f = "dragon";
    else if (T(/SKELETON|ESQUELET/i)) f = "skeleton";
    else if (T(/ZOMBIE|MUMMY|NECRO_SERVANT|necro-servant|STITCH|ZUMBI|M[ÚU]MIA/i)) f = "zombie";
    else if (T(/GHOST|SHADE|REAPER|SPIRIT|SHEET|FANTASMA|ESPECTRO|SOMBRA/i)) f = "ghost";
    else if (T(/GOBLIN/i)) f = "goblin";
    else if (T(/ORC_BRUTE|orc-brute|ELEMENTAL|COLOSSUS|STATUE|GOLEM|MAGMA|BASALT|FROST_DEMON|frost-demon|CRYSTAL|lava-golem|magma-titan|FROST_WARDEN|TIT[ÃA]/i)) f = "golem";
    else if (T(/\bORC|mk3e-orc/i)) f = "orc";
    else if (T(/TROLL|CYCLOPS|YETI|CICLOPE/i)) f = "troll";
    else if (T(/MINOTAUR|ABYSS_GUARDIAN|MANTICORE|FROST_WOLF|frost-wolf|METEORO|CERBER|BEAR|URSO/i)) f = "bigbeast";
    else if (T(/DEMON|SATYR|DEM[ÔO]NIO/i)) f = "demon";
    else if (T(/ENT\b|_ENT|-ent|SAPLING|CURSED|SCARECROW|PUMPKIN|[ÁA]RVORE|MUDA/i)) f = "plant";
    else if (T(/WOLF|HOUND|WEREWOLF|STALKER|LOBO|C[ÃA]O/i)) f = "beast";
  } catch (er) {}
  const k = f + "-" + kind;
  return "sfx-" + (kind === "death" && f === "beast" && !/WOLF|HOUND|LOBO|lobisomem/i.test(String(e?.data_?.key || e?.data_?.name || "")) ? "enemy-death" : k);
}
/* voz do chefe ao aparecer: risada feminina/masculina ou rugido de monstro (dragões já rugem na entrada) */
function __bossVoice(e) {
  const t = String(e?.data_?.texture || e?.texture?.key || "").toLowerCase(), n = String(e?.data_?.name || "").toLowerCase(), a = t + " " + n;
  if (/drag|wyrm/.test(a)) return null;
  if (/necro-queen|gorgon|górgona|guardian-fallen|elyndra|witch|bruxa|crone|velha|harp|rainha|queen|medusa|sereia/.test(a)) return "sfx-boss-laugh-female";
  if (/tengu|anhang|priest|sacerdote|cultist|knight|cavaleiro|vampir|reaper|ceifador|lich|king|rei |warlock|bruxo/.test(a)) return "sfx-boss-laugh-male";
  return "sfx-boss-roar";
}
window.__sfxFam = __sfxFam; window.__bossVoice = __bossVoice; window.__abSound = id => { try { return Ye[id]?.sound } catch (e) { return null } };
/* habilidades que usavam um som de outra classe ganham o próprio */
(function () {
  const M = { SUMMON_SKELETON: "necro-summon", SKELETON_ARMY: "necro-summon", BONE_SPEAR: "necro-bone-spear", CURSE_NOVA: "necro-curse", DEATH_CURSE: "necro-curse", CORPSE_EXPLOSION: "necro-curse",
    WOLF_COMPANION: "hunter-wolf", WILD_PACK: "hunter-wolf", FALCON_DIVE: "shaman-hawk", ENTANGLING_ROOTS: "shaman-roots",
    JAVALI_FORM: "druid-boar", LOBISOMEM_FORM: "druid-werewolf", EAGLE_COMPANION: "druid-eagle",
    RAIZES_JUREMA: "shaman-roots", DARDOS_CURARE: "shaman-darts", ESPIRITO_GAVIAO: "shaman-hawk",
    HEX: "necro-curse", SOUL_SIPHON: "necro-curse", DOOM: "necro-curse", DEMON_PACT: "necro-curse",
    CONSECRATION: "heal", HOLY_NOVA: "heal", AEGIS: "warrior-iron-skin" };
  const fix = () => { try { if (typeof Ye === "undefined") return; for (const id in M) if (Ye[id]) Ye[id].sound = "sfx-" + M[id] } catch (e) {} };
  fix(); setTimeout(fix, 0); window.__sfxAbilFix = fix;
})();
/* Druida (e felinos) transformado: o golpe da arma vira mordida/investida do bicho */
if (typeof zr !== "undefined" && !zr.prototype.__sfxForm) {
  const _sfx = zr.prototype.sfx; zr.prototype.__sfxForm = 1;
  zr.prototype.sfx = function (key, ...r) {
    try {
      if (/^sfx-(attack|weapon-(sword|axe|dagger|staff)|sword-swing)$/.test(key)) {
        const g = window.__DED_GAME?.scene?.getScene?.("Game"), f = g?.sys?.isActive?.() && g.__form?.type;
        if (f) key = f === "javali" ? "sfx-boar-charge" : "sfx-beast-bite";
      }
    } catch (e) {}
    return _sfx.call(this, key, ...r);
  };
}
