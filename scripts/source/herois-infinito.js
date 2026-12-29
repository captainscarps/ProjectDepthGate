/* ══ Heróis do Modo Infinito: Capitão Scarps e Dan (p216.318) ═══════════════════════════════════════════════════
   Dois heróis com classe própria — "SCARPS" (o capitão; a classe aparece como Berserker) e "DAN" (Tinkerer). Cada um
   tem a definição dele (pe.SCARPS / pe.DAN: atributos, recurso, habilidades), folhas próprias (characters/
   scarps-pack-*.png e dan-pack-*.png, quadros de 128 reduzidos das matrizes em alta, com o pacote <herói>-pack.json), habilidades com ids próprios
   (SC_* / DN_*), armas só deles e a árvore do Infinito deles (herois-infinito-arvores.js). Nada passa pela classe de
   outro herói.
   • Scarps: Fúria (enche batendo e apanhando); papagaio que busca o ouro; +15% de ouro. Liberado ao terminar a missão
     do Corvo do Mar de primeira, sem morrer (depthgate:scarps, vale para todos os espaços; quem já tinha terminado a
     missão em qualquer save ganha na hora). Teste: window.__scarpsLiberar().
   • Dan: Vapor (se recupera sozinho); torretas (até 2), constructo (15 s), onda de vapor, exoesqueleto (gasta sucata);
     DESMONTAR na mochila vira sucata; forja sem martelo. Liberado ao trazer o Brokk vivo na campanha (p216.339). Nível 1: Chave Certeira ou Bomba de
     Engrenagem (p216.320: planta até 3 bombas de pavio 1,5 s; dan-bomba.png, gerar_dan_bomba.py).
   • Saves das versões p216.311–317 (que usavam a vaga de outro herói) são convertidos na primeira abertura. */
const __HI = { C: ["SCARPS", "DAN"], low: { SCARPS: "scarps", DAN: "dan" } };
const __hiL = (a, b, c) => { try { return __L3(a, b, c ?? a) } catch (e) { return a } };
const __hiLG = { pt: 0, en: 1, es: 2 };
const __hiTx = (k, arr) => { for (const lg in Rs) Rs[lg][k] = arr[__hiLG[lg] ?? 1] };
const __hiCid = S => { try { return S?.classDef?.id || (S?.game || window.__DED_GAME)?.registry?.get("hub:classId") || null } catch (e) { return null } };
const __hiMine = c => c === "SCARPS" || c === "DAN";
const __isSC = S => __hiCid(S) === "SCARPS", __isDN = S => __hiCid(S) === "DAN";
const __hiInGame = S => !!S?.player && !!S?.classDef;

/* ── classes ── */
pe.SCARPS = { id: "SCARPS", name: "Capitão Scarps", texture: "mk4b-scarps", tagline: "O mar é dele — e todo o ouro que brilha nele também.",
  desc: ["Sem armadura: +25% de dano", "Abates curam e dão Fúria", "+15% de ouro e papagaio"], attackType: "melee",
  baseStats: { maxHp: 8, damage: 3, magicDamage: 0, defense: 0, speed: 160, critChance: 12, critMult: 1.9, attackSpeed: .95 },
  levelBonus: { maxHp: 1.9, damage: .75, defense: .05, speed: 0, critChance: .4, magicDamage: 0, maxResource: 0 },
  resource: { type: "fury", name: "Fúria", max: 100, regen: -5, color: 0xc8402a }, abilities: ["SC_ANCORA", "SC_BARRIL", "SC_ARRASTAO"] };
pe.DAN = { id: "DAN", name: "Dan", texture: "mk4b-dan", tagline: "Se quebrou, ele conserta. Se não quebrou, ele melhora.",
  desc: ["Ferramentas e armas construídas", "Torretas, constructo e exoesqueleto", "Desmonta equipamento em sucata"], attackType: "melee",
  baseStats: { maxHp: 7, damage: 3, magicDamage: 1, defense: 2, speed: 150, critChance: 8, critMult: 1.7, attackSpeed: 1 },
  levelBonus: { maxHp: 1.7, damage: .6, defense: .3, speed: 0, critChance: .3, magicDamage: .2, maxResource: 4 },
  resource: { type: "steam", name: "Vapor", max: 100, regen: 12, color: 0xd8d0c0 }, abilities: ["DN_CHAVE", "DN_GATLING", "DN_CONSTRUCTO"] };
__HN.SCARPS = "Capitão Scarps"; __HN.DAN = "Dan"; __clsCol.SCARPS = "#e8b04a"; __clsCol.DAN = "#e0a050";
try { __PF.SCARPS = { melee: 1.4, ranged: .6, aoe: 1.1, phys: .85, other: .95, bleed: 1 }; __PF.DAN = { melee: 1.2, ranged: .8, aoe: 1.15, phys: .9, other: 1, pet: 2 } } catch (e) {}
try { __MELEE_CLS.add("SCARPS"); __MELEE_CLS.add("DAN") } catch (e) {}
for (const [k, v] of Object.entries({
  "class.SCARPS": ["Berserker", "Berserker", "Berserker"], "class.DAN": ["Tinkerer", "Tinkerer", "Tinkerer"],
  "tag.SCARPS": ["O mar é dele — e todo o ouro que brilha nele também.", "The sea is his — and so is every coin that shines in it.", "El mar es suyo — y todo el oro que brilla en él también."],
  "desc.SCARPS": ["Sem armadura: +25% de dano|Abates curam e dão Fúria|+15% de ouro e papagaio", "No armor: +25% damage|Kills heal and give Fury|+15% gold and parrot", "Sin armadura: +25% de daño|Las bajas curan y dan Furia|+15% de oro y loro"],
  "tag.DAN": ["Se quebrou, ele conserta. Se não quebrou, ele melhora.", "If it's broken, he fixes it. If it isn't, he improves it.", "Si se rompió, lo arregla. Si no, lo mejora."],
  "desc.DAN": ["Ferramentas e armas construídas|Torretas, constructo e exoesqueleto|Desmonta equipamento em sucata", "Tools and built weapons|Turrets, construct and exoskeleton|Dismantles gear into scrap", "Herramientas y armas construidas|Torretas, constructo y exoesqueleto|Desmonta equipo en chatarra"],
  "res.steam": ["Vapor", "Steam", "Vapor"],
})) __hiTx(k, v);

/* ── habilidades (ids próprios; tipos do jogo ou do próprio herói: dn-torreta, dn-constructo, dn-exo) ── */
const __HI_EXO = 7;
const __HI_AB = {
  SC_ANCORA: [{ type: "melee-heavy", damageType: "physical", cost: 20, cooldown: 6, damageMult: 3.2, rangeBonus: 28, widthBonus: 12, arc: { range: 96, angle: 80 }, knockbackMult: 2, icon: "icon-scarps-ancora", sound: "sfx-warrior-heavy-strike" },
    ["Âncora Pesada", "Heavy Anchor", "Ancla Pesada"], ["Desce a âncora com tudo: dano alto e empurra os inimigos para longe.", "Brings the anchor down hard: high damage and knocks enemies far back.", "Baja el ancla con todo: daño alto y empuja lejos a los enemigos."]],
  SC_GRITO: [{ type: "buff", cost: 0, cooldown: 14, duration: 5, buffs: [{ stat: "critChance", amount: 20 }, { stat: "defense", amount: 4 }], tint: 0xe04a3a, icon: "icon-scarps-grito", sound: "sfx-warrior-whirlwind" },
    ["Grito de Abordagem", "Boarding Roar", "Grito de Abordaje"], ["+20% de crítico e +4 de defesa por 5 s; recupera 25 de Fúria.", "+20% crit and +4 defense for 5 s; restores 25 Fury.", "+20% de crítico y +4 de defensa durante 5 s; recupera 25 de Furia."]],
  SC_CASCO: [{ type: "buff", cost: 0, cooldown: 14, duration: 3, buff: { stat: "defense", amount: 10 }, tint: 0x8a8a9a, icon: "icon-scarps-casco", sound: "sfx-warrior-iron-skin" },
    ["Casco Firme", "Steady Hull", "Casco Firme"], ["+10 de defesa por 3 s e ganha 15 de Fúria.", "+10 defense for 3 s and gains 15 Fury.", "+10 de defensa durante 3 s y gana 15 de Furia."]],
  SC_ARRASTAO: [{ type: "shadow-strike", damageType: "physical", cost: 25, cooldown: 7, damageMult: 2.2, distance: 150, durationMs: 170, width: 36, tint: 0x8a7a64, icon: "icon-scarps-arrastao", sound: "sfx-rogue-shadow-step" },
    ["Arrastão", "Dragnet", "Arrastre"], ["Avança arrastando a âncora pelo chão e acerta todos no caminho.", "Charges forward dragging the anchor along the ground, hitting everyone in the way.", "Avanza arrastrando el ancla por el suelo y golpea a todos en el camino."]],
  SC_CORRENTE: [{ type: "aoe-self", damageType: "physical", cost: 20, cooldown: 7, damageMult: 1.9, radius: 84, dashImpulse: 0, icon: "icon-scarps-corrente", sound: "sfx-warrior-whirlwind" },
    ["Redemoinho de Corrente", "Chain Whirlpool", "Remolino de Cadena"], ["Gira a âncora presa na corrente e acerta todos ao redor.", "Spins the anchor on its chain, hitting everyone around.", "Gira el ancla en su cadena y golpea a todos alrededor."]],
  SC_BARRIL: [{ type: "sc-barril", damageType: "physical", cost: 20, cooldown: 6, damageMult: 2.6, icon: "icon-scarps-barril", sound: "sfx-warrior-heavy-strike" },
    ["Barril de Pólvora", "Powder Keg", "Barril de Pólvora"], ["Arremessa um barril de pólvora que explode em área grande e deixa fogo no chão por 3 s.", "Hurls a powder keg that explodes in a wide area and leaves fire on the ground for 3 s.", "Lanza un barril de pólvora que explota en un área grande y deja fuego en el suelo durante 3 s."]],
  SC_ABORDAGEM: [{ type: "sc-abordagem", damageType: "physical", cost: 25, cooldown: 7, damageMult: 3, icon: "icon-scarps-abordagem", sound: "sfx-warrior-heavy-strike" },
    ["Abordagem", "Boarding Leap", "Abordaje"], ["Salta sobre os inimigos à frente e crava a âncora no chão: dano em área e atordoa por 1,2 s.", "Leaps onto the enemies ahead and slams the anchor into the ground: area damage and a 1.2 s stun.", "Salta sobre los enemigos de delante y clava el ancla en el suelo: daño en área y aturde 1,2 s."]],
  SC_REDEMOINHO: [{ type: "sc-redemoinho", damageType: "physical", cost: 30, cooldown: 8, damageMult: .9, icon: "icon-scarps-redemoinho", sound: "sfx-warrior-whirlwind" },
    ["Redemoinho de Âncora", "Anchor Maelstrom", "Remolino de Ancla"], ["Gira a âncora na corrente por 2 s, andando: acerta tudo em volta 8 vezes.", "Whirls the anchor on its chain for 2 s while moving: hits everything around 8 times.", "Gira el ancla en su cadena durante 2 s mientras camina: golpea todo alrededor 8 veces."]],
  SC_SALVA: [{ type: "sc-salva", damageType: "physical", cost: 40, cooldown: 14, damageMult: 2.4, icon: "icon-scarps-salva", sound: "sfx-warrior-whirlwind" },
    ["Salva do Navio", "Ship's Broadside", "Andanada del Barco"], ["Sinaliza para o navio: 5 balas de canhão caem, uma depois da outra, na área marcada à frente.", "Signals the ship: 5 cannonballs crash down, one after another, on the marked area ahead.", "Hace señas al barco: 5 balas de cañón caen, una tras otra, en el área marcada delante."]],
  SC_FURIA: [{ type: "execute", damageType: "physical", cost: 45, cooldown: 10, damageMult: 1.7, executeMult: 4, threshold: .35, arc: { range: 70, angle: 130 }, icon: "icon-scarps-furia", sound: "sfx-warrior-heavy-strike" },
    ["Fúria do Capitão", "Captain's Fury", "Furia del Capitán"], ["Uma pancada de âncora devastadora; inimigos com pouca vida sofrem dano ×4.", "A devastating anchor blow; enemies at low life take ×4 damage.", "Un golpe de ancla devastador; enemigos con poca vida reciben daño ×4."]],
  DN_CHAVE: [{ type: "melee-heavy", damageType: "physical", cost: 15, cooldown: 5, damageMult: 2.8, rangeBonus: 20, widthBonus: 8, arc: { range: 84, angle: 70 }, knockbackMult: 1.4, icon: "icon-dan-ab-golpe", sound: "sfx-warrior-heavy-strike" },
    ["Chave Certeira", "True Wrench", "Llave Certera"], ["Um golpe pesado de chave que amassa armadura e osso.", "A heavy wrench blow that dents armor and bone.", "Un golpe pesado de llave que abolla armadura y hueso."]],
  DN_BOMBA: [{ type: "dn-bomba", cost: 15, cooldown: 3, icon: "icon-dan-ab-bomba", sound: "sfx-warrior-iron-skin" },
    ["Bomba de Engrenagem", "Gear Bomb", "Bomba de Engranaje"], ["Planta uma bomba que explode depois de 1,5 s, ferindo e empurrando todos em volta. Até 3 bombas no chão.", "Plants a bomb that explodes after 1.5 s, hurting and knocking back everyone around. Up to 3 bombs on the ground.", "Planta una bomba que explota tras 1,5 s, hiriendo y empujando a todos alrededor. Hasta 3 bombas en el suelo."]],
  DN_GATLING: [{ type: "dn-torreta", kind: "gatling", cost: 0, cooldown: 0, scrap: 2, icon: "icon-dan-ab-torreta", sound: "sfx-warrior-iron-skin" },
    ["Torreta Gatling", "Gatling Turret", "Torreta Gatling"], ["Gasta 2 de sucata: monta uma torreta que metralha os inimigos por perto. Até 2 torretas; ficam até serem quebradas.", "Spends 2 scrap: builds a turret that guns down nearby enemies. Up to 2 turrets; they stay until destroyed.", "Gasta 2 de chatarra: monta una torreta que ametralla a los enemigos cercanos. Hasta 2; duran hasta ser destruidas."]],
  DN_CANHAO: [{ type: "dn-torreta", kind: "canhao", cost: 0, cooldown: 0, scrap: 2, icon: "icon-dan-ab-canhao", sound: "sfx-warrior-iron-skin" },
    ["Torreta Canhão", "Cannon Turret", "Torreta Cañón"], ["Gasta 2 de sucata: monta uma torreta de canhão: tiros lentos que explodem em área. Até 2 torretas; ficam até serem quebradas.", "Spends 2 scrap: builds a cannon turret: slow shots that explode in an area. Up to 2 turrets; they stay until destroyed.", "Gasta 2 de chatarra: monta una torreta cañón: disparos lentos que explotan en área. Hasta 2; duran hasta ser destruidas."]],
  DN_CONSTRUCTO: [{ type: "dn-constructo", cost: 0, cooldown: 0, scrap: 3, icon: "icon-dan-ab-constructo", sound: "sfx-warrior-iron-skin" },
    ["Constructo", "Construct", "Constructo"], ["Gasta 3 de sucata: monta um constructo de latão que luta ao seu lado por até 15 s e depois se desmonta.", "Spends 3 scrap: builds a brass construct that fights at your side for up to 15 s, then falls apart.", "Gasta 3 de chatarra: monta un constructo de latón que lucha a tu lado hasta 15 s y luego se desmonta."]],
  DN_VAPOR: [{ type: "aoe-self", damageType: "physical", cost: 20, cooldown: 8, damageMult: 1.5, radius: 92, dashImpulse: 0, novaColor: 0xf0f0f0, icon: "icon-dan-ab-vapor", sound: "sfx-rogue-smoke" },
    ["Onda de Vapor", "Steam Burst", "Onda de Vapor"], ["Solta uma rajada de vapor escaldante em volta, empurrando e ferindo todos.", "Releases a scalding steam burst around you, pushing and hurting everyone.", "Suelta una ráfaga de vapor hirviente alrededor, empujando e hiriendo a todos."]],
  DN_EXO: [{ type: "dn-exo", cost: 0, cooldown: 0, scrap: 7, icon: "icon-dan-ab-exo", sound: "sfx-warrior-iron-skin" },
    ["Exoesqueleto", "Exoskeleton", "Exoesqueleto"], [`Gasta ${__HI_EXO} de sucata: entra no exoesqueleto por 20 s — socos com 20% a mais de força. O exo tem barra de vida própria: o Dan só se machuca quando ela quebra. Sucata vem de desmontar armas e armaduras na mochila.`, `Spends ${__HI_EXO} scrap: pilots the exoskeleton for 20 s — punches with 20% more power. The exo has its own health bar: Dan is only hurt once it breaks. Scrap comes from dismantling weapons and armor in the backpack.`, `Gasta ${__HI_EXO} de chatarra: pilota el exoesqueleto 20 s — puñetazos con un 20% más de fuerza. El exo tiene su propia barra de vida: Dan solo recibe daño cuando se rompe. La chatarra sale de desmontar armas y armaduras en la mochila.`]],
};
for (const [id, [o, n, d]] of Object.entries(__HI_AB)) {
  Ye[id] = { id, ...o, get name() { return __hiL(...n) }, get desc() { return __hiL(...d) } };
  try { _s["abn." + id] = n[1]; Io["abn." + id] = n[2]; _s["abd." + id] = d[1]; Io["abd." + id] = d[2] } catch (e) {}
}
Ps.SCARPS = { 1: ["SC_ANCORA", "SC_BARRIL"], 5: ["SC_ABORDAGEM", "SC_ARRASTAO"], 10: ["SC_REDEMOINHO", "SC_FURIA"], 15: ["SC_SALVA"] };
Ps.DAN = { 1: ["DN_CHAVE", "DN_BOMBA"], 5: ["DN_GATLING", "DN_CANHAO"], 10: ["DN_CONSTRUCTO", "DN_VAPOR"], 15: ["DN_EXO"] };
try {   // linhas da folha "sk" de cada um (golpes animados)
  __SKH_MAP.SCARPS = { SC_ANCORA: "golpe", SC_FURIA: "golpe", SC_ARRASTAO: "atk", SC_BARRIL: "cast", SC_ABORDAGEM: "impacto", SC_REDEMOINHO: "giro", SC_SALVA: "grito",
    SC_CORRENTE: "giro", SC_GRITO: "grito", SC_CASCO: "bloqueio", SC_ET_BLOQUEIO: "bloqueio", SC_ET_IDA: "cast", SC_ET_FUNDO: "golpe", SC_ET_CASCO: "bloqueio", _t: { buff: "grito", "melee-heavy": "golpe", "aoe-self": "giro", execute: "impacto" } };
  __SKH_MAP.DAN = { DN_CHAVE: "golpe", DN_BOMBA: "cast", DN_VAPOR: "giro", DN_GATLING: "cast", DN_CANHAO: "cast", DN_CONSTRUCTO: "cast", DN_EXO: "grito",
    DN_ET_BUMER: "golpe", DN_ET_ESCUDO: "bloqueio", DN_ET_SISMO: "impacto", DN_ET_BUNKER: "grito", _t: { "melee-heavy": "golpe", "aoe-self": "giro" } };
} catch (e) {}

/* ── folhas (carregadas só quando a classe está em uso, como as dos outros heróis) ── */
const __HI_SH = {
  SCARPS: [["mk4b-scarps", "scarps-pack-body"], ["mk4b-scarps-t0", "scarps-pack-body"], ["mk4b-scarps-t0-dirs", "scarps-pack-dirs"], ["mk4b-scarps-t0-sk", "scarps-pack-sk"]],
  DAN: [["mk4b-dan", "dan-pack-body"], ["mk4b-dan-t0", "dan-pack-body"], ["mk4b-dan-t0-dirs", "dan-pack-dirs"], ["mk4b-dan-t0-sk", "dan-pack-sk"],
    ["mk4b-dan-exo", "dan-exo-body"], ["mk4b-dan-exo-dirs", "dan-exo-dirs"], ["mk4b-dan-exo-sk", "dan-exo-sk"]],
};
try { for (const c of ["scarps", "dan"]) __HCLS.includes(c) || __HCLS.push(c) } catch (e) {}
try { __HDIRS.scarps = { t: [], n: [8, 8, 8, 8, 8, 8, 8, 8], c: 9 }; __HDIRS.dan = { t: [], n: [8, 8, 8, 8, 8, 8, 8, 8], c: 9 } } catch (e) {}
for (const c of ["scarps", "dan"]) for (let t = 0; t <= 4; t++) vs[`${c}:t${t}`] = { id: `${c}:t${t}`, name: Rl[t], classId: c, tier: t, sheet: `mk4b-${c}-t0`, layoutKey: `mk4b-${c}-layout` };
for (const L of Object.values(__HI_SH)) for (const [k, f] of L) __HDEF.set(k, { type: "spritesheet", url: `assets/pixel-art/characters/${f}.png`, cfg: { frameWidth: 128, frameHeight: 128 } });
{const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath("");
  for (const c of ["scarps", "dan"]) this.cache.json.exists(`mk4b-${c}-layout`) || L.json(`mk4b-${c}-layout`, `assets/pixel-art/characters/${c}-pack.json`);
  const img = (k, f) => this.textures.exists(k) || L.image(k, f);
  this.textures.exists("scarps-papagaio") || L.spritesheet("scarps-papagaio", "assets/pixel-art/characters/scarps-papagaio.png", { frameWidth: 64, frameHeight: 64 });
  for (const k of ["bomba", "torreta", "canhao", "constructo", "exo"]) this.textures.exists("card-dan-" + k) || L.spritesheet("card-dan-" + k, `assets/pixel-art/ui/cards/dan-${k}.png`, { frameWidth: 128, frameHeight: 128 });
  this.textures.exists("dan-bomba") || L.image("dan-bomba", "assets/pixel-art/characters/dan-bomba.png");
  this.textures.exists("dan-torreta") || L.spritesheet("dan-torreta", "assets/pixel-art/characters/dan-torreta.png", { frameWidth: 128, frameHeight: 128 });
  this.textures.exists("dan-constructo") || L.spritesheet("dan-constructo", "assets/pixel-art/characters/dan-constructo.png", { frameWidth: 192, frameHeight: 192 });
  img("hero-scarps-hud", "assets/pixel-art/heroes-p/scarps-hud.png"); img("hero-dan-hud", "assets/pixel-art/heroes-p/dan-hud.png");
  for (const e of __HPE) { img(`hero-scarps-p-${e}`, `assets/pixel-art/heroes-p/scarps-p-${e}.png`); img(`hero-dan-p-${e}`, `assets/pixel-art/heroes-p/dan-p-${e}.png`) } img("hero-dan-p-wink", "assets/pixel-art/heroes-p/dan-p-wink.png");
  for (const k of ["barril", "bala", "ancora"]) img("scarps-fx-" + k, `assets/pixel-art/characters/scarps-fx-${k}.png`);
  for (const ic of ["barril", "salva", "abordagem", "redemoinho", "semarmadura", "sede", "furia2", "ancora", "grito", "casco", "arrastao", "corrente", "furia", "rum", "w-ancora", "w-cutelo", "w-gancho", "w-arpao", "w-dupla", "w-machado", "w-ouro", "w-acorrentada", "papagaio", "canhao", "leme", "mare", "lastro"]) img("icon-scarps-" + ic, `assets/pixel-art/ui/icon-scarps-${ic}.png`);
  for (const ic of ["chave", "martelo", "cano", "boca", "manopla", "serra", "pistao", "eletrica", "ab-golpe", "ab-torreta", "ab-canhao", "ab-constructo", "ab-vapor", "ab-exo", "ab-bomba"]) img("icon-dan-" + ic, `assets/pixel-art/ui/icon-dan-${ic}.png`);
  L.setPath(op) } catch (e) {} return r }}
/* ── skins (p216.323): só as cores da roupa (build_skins_herois.py); escolha na tela do Infinito, guardada por herói ── */
const __HI_SKINS = {
  SCARPS: [["", "Capitão", "Captain", "Capitán"], ["marinho", "Casaca da Marinha", "Navy Coat", "Casaca de la Marina"], ["negro", "Bandeira Negra", "Black Flag", "Bandera Negra"], ["musgo", "Corsário do Mangue", "Mangrove Corsair", "Corsario del Manglar"]],
  DAN: [["", "Engenheiro", "Engineer", "Ingeniero"], ["aco", "Aço Frio", "Cold Steel", "Acero Frío"], ["musgo", "Oficina do Pântano", "Swamp Workshop", "Taller del Pantano"], ["carvao", "Fuligem", "Soot", "Hollín"]],
};
const __hiSkinGet = c => { try { const v = localStorage.getItem("depthgate:skin:" + c) || ""; return __HI_SKINS[c]?.some(s => s[0] === v) ? v : "" } catch (e) { return "" } };
const __hiSkinKey = c => { const s = __hiSkinGet(c); return `mk4b-${__HI.low[c]}${s ? "-" + s : ""}-t0` };
function __hiSkinReg() {   // só a skin escolhida de cada um fica na lista de folhas a carregar
  for (const c of __HI.C) { const lo = __HI.low[c], cur = __hiSkinGet(c);
    for (const [s] of __HI_SKINS[c]) { if (!s) continue; const b = `mk4b-${lo}-${s}-t0`, f = `${lo}-${s}`;
      for (const [k, part] of [[b, "body"], [b + "-dirs", "dirs"], [b + "-sk", "sk"]]) s === cur ? __HDEF.set(k, { type: "spritesheet", url: `assets/pixel-art/characters/${f}-${part}.png`, cfg: { frameWidth: 128, frameHeight: 128 } }) : __HDEF.delete(k) } }
}
__hiSkinReg();
window.__hiSelSkin = (C, MAN) => { const s = __hiMine(C) ? __hiSkinGet(C) : ""; const k = s && `${__HI.low[C]}-${s}`; return k && MAN?.[k] ? k : null };
/* animações de uma folha deles (o mapa vem do pacote do herói) */
function __hiAnims(sc, key, cls) {
  const J = sc.cache.json.get(`mk4b-${cls}-layout`); if (!J?.map || !sc.textures.exists(key)) return null;
  for (const a of ["idle", "idlevar", "walk", "run"]) { const A = sc.anims.get(`${key}-${a}`); A && !A.frames?.length && sc.anims.remove(`${key}-${a}`) }   // criada antes da folha chegar (vazia)
  try { sc.textures.get(key).setFilter(j.Textures.FilterMode.NEAREST) } catch (e) {}
  for (const [a, n, s, r] of [["idle", J.map.idle, 4, -1], ["idlevar", J.map.idlevar, 3, 0], ["walk", J.map.walk, 11, -1], ["run", J.map.run, 15, -1]])
    !n || sc.anims.exists(`${key}-${a}`) || sc.anims.create({ key: `${key}-${a}`, frames: n.map(l => ({ key, frame: l })), frameRate: s, repeat: r });
  return key;
}
/* sem pintura de armadura nem enfeites de capacete: o desenho deles é um só (o exoesqueleto troca a folha) */
{const SK0 = __skinFor; __skinFor = function (scene, skin, classId, eq) {
  if (!__hiMine(classId)) return SK0.apply(this, arguments);
  const c = __HI.low[classId], ex = classId === "DAN" && scene?.__hiExoOn ? "mk4b-dan-exo" : null, sk = __hiSkinKey(classId);
  const ok = sk !== `mk4b-${c}-t0` && scene?.textures?.exists?.(sk) && __hiAnims(scene, sk, c);
  return { ...(skin || {}), sheet: ex || (ok ? sk : `mk4b-${c}-t0`) } }}
try { const A0 = __adorn; __adorn = function (V) { try { if (__hiMine(V?.classDef?.id ?? V?.scene?.classDef?.id)) return } catch (e) {} return A0.apply(this, arguments) } } catch (e) {}
{const HR = __hrPor; __hrPor = function (sc, img, key, s0) {
  const m = /^mk4b-(scarps|dan)(-|$)/.exec(key || "");
  if (m && sc.textures.exists(`hero-${m[1]}-hud`)) { img.setTexture(`hero-${m[1]}-hud`); img.setCrop(); img.setOrigin(.5).setDisplaySize(44, 44); return img }
  return HR.apply(this, arguments) }}

/* ── armas só deles ── */
const __HI_W = {
  sc_ancora: ["SCARPS", "Âncora de Ferro", "Iron Anchor", "Ancla de Hierro", "icon-scarps-w-ancora", { damage: 4 }, .95, "A âncora de sempre: pesa, mas resolve."],
  sc_cutelo: ["SCARPS", "Cutelo de Abordagem", "Boarding Cutlass", "Alfanje de Abordaje", "icon-scarps-w-cutelo", { damage: 3, critChance: 6 }, 1.15, "Leve e rápido, feito para o convés apertado."],
  sc_gancho: ["SCARPS", "Gancho de Bordo", "Boarding Hook", "Gancho de Abordaje", "icon-scarps-w-gancho", { damage: 4, critChance: 4 }, 1.05, "Puxa o inimigo para perto — e não devolve."],
  sc_arpao: ["SCARPS", "Arpão de Baleeiro", "Whaler's Harpoon", "Arpón Ballenero", "icon-scarps-w-arpao", { damage: 5, attackRangeAdd: 14 }, .95, "Alcança mais longe que qualquer espada."],
  sc_dupla: ["SCARPS", "Âncora Dupla", "Double Anchor", "Ancla Doble", "icon-scarps-w-dupla", { damage: 7 }, .8, "Duas unhas de ferro: o dobro do estrago."],
  sc_machado: ["SCARPS", "Machado de Abordagem", "Boarding Axe", "Hacha de Abordaje", "icon-scarps-w-machado", { damage: 6, critChance: 5 }, .9, "Corta corda, mastro e armadura."],
  sc_ouro: ["SCARPS", "Âncora do Tesouro", "Treasure Anchor", "Ancla del Tesoro", "icon-scarps-w-ouro", { damage: 6, critChance: 8 }, .9, "Ouro e rubis — e ainda pesa como ferro."],
  sc_acorrentada: ["SCARPS", "Âncora Acorrentada", "Chained Anchor", "Ancla Encadenada", "icon-scarps-w-acorrentada", { damage: 8, attackRangeAdd: 20 }, .8, "Gira na corrente e chega onde ninguém espera."],
  tool_wrench: ["DAN", "Chave Inglesa", "Adjustable Wrench", "Llave Inglesa", "icon-dan-chave", { damage: 3 }, 1, "A ferramenta de sempre: aperta porca, desaperta crânio."],
  tool_rivet: ["DAN", "Martelo de Rebites", "Riveting Hammer", "Martillo de Remaches", "icon-dan-martelo", { damage: 4, critChance: 4 }, .92, "Bate forte e bate certo."],
  tool_pipe: ["DAN", "Chave de Cano", "Pipe Wrench", "Llave de Tubo", "icon-dan-cano", { damage: 5 }, .86, "Pesada, vermelha e teimosa como o dono."],
  tool_spanner: ["DAN", "Chave de Boca Dupla", "Double Spanner", "Llave de Doble Boca", "icon-dan-boca", { damage: 3, critChance: 6 }, 1.15, "Leve e rápida: duas bocas, duas chances."],
  built_gauntlet: ["DAN", "Manopla Hidráulica", "Hydraulic Gauntlet", "Guantelete Hidráulico", "icon-dan-manopla", { damage: 5, defense: 2 }, 1, "Pistões no punho: cada soco é uma prensa."],
  built_saw: ["DAN", "Serra a Vapor", "Steam Saw", "Sierra a Vapor", "icon-dan-serra", { damage: 6, critChance: 4 }, .95, "Dentes giram, vapor chia, inimigos correm."],
  built_piston: ["DAN", "Martelo a Pistão", "Piston Hammer", "Martillo de Pistón", "icon-dan-pistao", { damage: 8 }, .8, "Um golpe, um terremoto pequeno."],
  built_shock: ["DAN", "Chave Elétrica", "Shock Wrench", "Llave Eléctrica", "icon-dan-eletrica", { damage: 4, magicDamage: 3 }, 1.05, "Faíscas azuis em cada aperto."],
};
for (const [id, [c, pt, en, es, ic, st, as, desc]] of Object.entries(__HI_W)) {
  Xt[id] = { name: pt, type: "weapon", slot: "weapon", icon: ic, weaponCategory: c, classRequirement: c, stats: st, attackSpeed: as, value: 12 + (st.damage || 0) * 4, desc };
  try { _s["item." + id] = en; Io["item." + id] = es } catch (e) {}
}
const __HI_POOL = { SCARPS: [["sc_ancora", "sc_cutelo", "sc_gancho", "sc_arpao"], ["sc_dupla", "sc_machado", "sc_ouro", "sc_acorrentada"]],
  DAN: [["tool_wrench", "tool_rivet", "tool_pipe", "tool_spanner"], ["built_gauntlet", "built_saw", "built_piston", "built_shock"]] };
const __hiWeap = (c, rar) => { const P = __HI_POOL[c], hi = bt[rar] && bt.RARE && bt[rar].order >= bt.RARE.order, pool = hi && Math.random() < .6 ? P[1] : P[0]; return pool[Math.floor(Math.random() * pool.length)] };
xh.SCARPS = "sc_ancora"; xh.DAN = "tool_wrench";
/* p216.322: golpe de cada arma (a arma vem desenhada no herói). Sem isto o jogo achava a arma "sem golpe", tirava da
   mão, guardava na mochila e dava outra arma inicial — a Chave Inglesa se multiplicava e a arma nova saía da mão. */
for (const [id, w] of Object.entries(__HI_W)) {
  const sc = w[0] === "SCARPS", heavy = (w[5].damage || 0) >= 6;
  oe[id] = { texture: null, grip: { x: 8, y: 3, originX: .15, originY: .5 }, baseAngle: -20,
    anim: sc ? { windupMs: heavy ? 260 : 210, hitMs: 100, recoveryMs: heavy ? 190 : 160 } : { windupMs: heavy ? 210 : 170, hitMs: 90, recoveryMs: 150 },
    poses: { windup: { weaponAngle: -130, armAngle: -70, bodyLean: -3 }, hit: { weaponAngle: 80, armAngle: 55, bodyLean: 4 }, recovery: { weaponAngle: -20, armAngle: 0, bodyLean: 0 } },
    hitbox: sc ? { rangeBonus: 8 + (w[5].attackRangeAdd ? 6 : 0), widthBonus: 14 } : { rangeBonus: 4, widthBonus: 10 }, effect: "heavy", sound: "sfx-weapon-axe", delivery: "melee" };
}
vi.SCARPS = "sc_ancora"; vi.DAN = "tool_wrench";
{const B0 = Bh.prototype.makeItem; Bh.prototype.makeItem = function (i, t, sd) {
  try { const c = this.scene?.classDef?.id; if (__hiMine(c) && Xt[i]?.type === "weapon" && Xt[i].classRequirement !== c) i = __hiWeap(c, t) } catch (e) {}
  return B0.call(this, i, t, sd) }}
{const E0 = Ee; Ee = function (c, i) {
  if (c === "SCARPS" && i?.type === "armor") return !1;        // p216.327: o capitão luta sem armadura (passiva Sem Armadura)
  if (__hiMine(c) && i?.type === "weapon") return i.classRequirement === c;
  if (i?.classRequirement && __hiMine(i.classRequirement)) return i.classRequirement === c;
  return E0.apply(this, arguments) }}
/* forja sem martelo (Dan) */
{const H0 = __hasHammer; __hasHammer = function (S) { return __isDN(S) || H0.apply(this, arguments) }}
{const U0 = window.__hammerUse; U0 && (window.__hammerUse = function (S) { return __isDN(S) ? !0 : U0.apply(this, arguments) })}

/* ── falas do herói com os retratos dele ── */
{const D0 = __dlg; __dlg = function (S, list, done) {
  try { const c = __hiCid(S); if (__hiMine(c)) { const me = "hero-" + __HI.low[c], nm0 = String(__HN[c]).toUpperCase();
    list = (list || []).map(e => { if (!e) return e; const w = String(e.who || "").toLowerCase(), nm = String(e.name || "").toUpperCase().trim();
      return (!w && (e.isHero || nm === "HERÓI" || nm === "HEROI" || nm === "HERO" || nm === nm0)) ? { ...e, who: me } : e }) } } catch (e) {}
  return D0.call(this, S, list, done) }}

/* ══ Dan: desbloqueio (p216.339) — liberado ao terminar a missão do Brokk na campanha trazendo ele vivo por um
   portal branco (dorf-caves.js, __apzOnExit). Quem já tinha feito isso, ou tinha save do Infinito com o Dan, já fica com ele. ══ */
const __DN_KEY = "depthgate:dan";
const __dnLib = () => { try { return localStorage.getItem(__DN_KEY) === "1" } catch (e) { return !1 } };
window.__danLiberar = () => { try { localStorage.setItem(__DN_KEY, "1") } catch (e) {} };
function __dnRetro() {   // p216.404: só uma vez por aparelho — quem já tinha o Dan pela regra antiga (Brokk) continua com ele
  if (__dnLib()) return !0; try { if (localStorage.getItem("depthgate:danRetro") === "1") return !1; localStorage.setItem("depthgate:danRetro", "1") } catch (e) {}
  try { for (const k of Object.keys(localStorage)) { if (!k.startsWith("depthgate:")) continue; const v = localStorage.getItem(k);
    if (v && v.length < 3e6 && (/"classId":"DAN"/.test(v) || (k.startsWith("depthgate:apz:") && /"s":3/.test(v)))) { window.__danLiberar(); return !0 } } } catch (e) {}
  return !1;
}
try { __dnRetro() } catch (e) {}
const __hiLock = c => (c === "SCARPS" && !__scLib()) || (c === "DAN" && !__dnLib());

/* ══ Capitão Scarps: desbloqueio, papagaio e ouro ══ */
const __SC_KEY = "depthgate:scarps", __SC_FAIL = sl => "depthgate:scarps:falhou:" + sl;
const __scLib = () => { try { return localStorage.getItem(__SC_KEY) === "1" } catch (e) { return !1 } };
window.__scarpsLiberar = () => { try { localStorage.setItem(__SC_KEY, "1") } catch (e) {} };
/* quem já tinha terminado a missão do navio (qualquer espaço, qualquer herói) ganha o capitão */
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
{const O0 = Sd.prototype.onGameOver; Sd.prototype.onGameOver = function () {
  try { if ((this.isNavio || this.isRift) && !__scLib()) localStorage.setItem(__SC_FAIL(this.game.registry.get("save:slot") || 1), "1") } catch (e) {}
  return O0.apply(this, arguments) }}
{const R0 = __cReset; __cReset = function (g, sl) { try { localStorage.removeItem(__SC_FAIL(sl)) } catch (e) {} return R0.apply(this, arguments) }}
function __scWin(S) {
  if (__scLib()) return;
  const sl = S.game.registry.get("save:slot") || 1;
  if (localStorage.getItem(__SC_FAIL(sl)) === "1") return;
  window.__scarpsLiberar();
  S.time.delayedCall(2600, () => { try { S.game.events.emit("ui:banner", __hiL("CAPITÃO SCARPS LIBERADO NO MODO INFINITO!", "CAPTAIN SCARPS UNLOCKED IN ENDLESS MODE!", "¡CAPITÁN SCARPS DESBLOQUEADO EN EL MODO INFINITO!"), "#ffd27a") } catch (e) {} });
}
{const G0 = Sd.prototype.getBlessingBonus; Sd.prototype.getBlessingBonus = function (k) {
  const v = G0.apply(this, arguments); return k === "goldMult" && this.classDef?.id === "SCARPS" ? (v || 0) + .15 : v }}
function __scParrot(S) {
  if (!S.player || !S.textures.exists("scarps-papagaio")) return;
  const an = "scarps-papagaio-voa";
  S.anims.exists(an) || S.anims.create({ key: an, frames: S.anims.generateFrameNumbers("scarps-papagaio", { start: 0, end: Math.max(0, S.textures.get("scarps-papagaio").frameTotal - 2) }), frameRate: 14, repeat: -1 });
  const p = S.add.sprite(S.player.x - 26, S.player.y - 44, "scarps-papagaio", 0).setScale(.42).setDepth(9000).play(an);
  const sh = S.add.ellipse(p.x, S.player.y + 2, 14, 5, 0, .28).setDepth(1);
  const st = S.__scP = { p, sh, t: 0, tgt: null, look: 0 };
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

/* ══ Dan: sucata, torretas, constructo e exoesqueleto ══ */
const __DN_SC = () => { const R = window.__DED_GAME?.registry, t = __heroTag(R, 1), k = "depthgate:dan:sucata:" + t; try { if (t[0] === "e" && localStorage.getItem(k) == null) { const v = localStorage.getItem("depthgate:dan:sucata:" + t.slice(1)); v && localStorage.setItem(k, v) } } catch (e) {} return k };
const __dnScrap = (v) => { try { const k = __DN_SC(); if (v != null) localStorage.setItem(k, String(Math.max(0, v | 0))); return parseInt(localStorage.getItem(k) || "0", 10) || 0 } catch (e) { return 0 } };
const __dnSparks = (S, x, y, n = 10, cols = [0xffd27a, 0xff9a3a, 0xffffff]) => { for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, p = S.add.rectangle(x, y, 2, 2, cols[i % cols.length]).setDepth(y + 80);
  S.tweens.add({ targets: p, x: x + Math.cos(a) * (14 + Math.random() * 26), y: y + Math.sin(a) * (10 + Math.random() * 16) - 8, alpha: 0, duration: 380 + Math.random() * 300, onComplete: () => p.destroy() }) } };
const __dnSteam = (S, x, y, n = 14, R = 40) => { for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, c = S.add.circle(x, y, 4 + Math.random() * 5, 0xf2f2f2, .7).setDepth(y + 80);
  S.tweens.add({ targets: c, x: x + Math.cos(a) * R * (.5 + Math.random()), y: y + Math.sin(a) * R * .6 * (.5 + Math.random()) - 10, scale: 2.2, alpha: 0, duration: 600 + Math.random() * 400, onComplete: () => c.destroy() }) } };
const __dnHpBar = (g, x, y, w, f) => { g.clear(); g.fillStyle(0x000000, .7).fillRect(x - w / 2 - 1, y - 1, w + 2, 5); g.fillStyle(f > .5 ? 0x5ad05a : f > .25 ? 0xe0c040 : 0xe04a3a, 1).fillRect(x - w / 2, y, Math.max(0, w * f), 3) };
const __dnLvl5Hp = () => { const c = pe.DAN; return Math.round(c.baseStats.maxHp + c.levelBonus.maxHp * 4) };
const __dnScale = (S) => { const m = S.playerVisual?.mk2; return m ? Math.abs(m.scaleY) : .488 };
const __dnNear = (S, x, y, R) => { let best = null, bd = R * R; try { for (const n of S.combat.getTargets()) { const d = (n.x - x) ** 2 + (n.y - y) ** 2; if (d < bd) { bd = d; best = n } } } catch (e) {} return best };
const __dnHurt = (S, o, dt) => { o.hitT = (o.hitT || 0) - dt; if (o.hitT > 0) return; let hit = 0; try { for (const n of S.combat.getTargets()) if ((n.x - o.x) ** 2 + (n.y - o.y) ** 2 < 26 * 26) hit = Math.max(hit, n.damage || 1) } catch (e) {}
  if (hit) { o.hp -= hit * (o.dmgK ?? 1); o.hitT = .8; o.spr.setTint(0xff9090); S.time.delayedCall(80, () => o.spr.active && o.spr.clearTint()) } };
function __dnTurret(S, kind) {
  const P = S.player, f = S.abilities?.facingDir?.() || { x: 1, y: 0 }, x = P.x + f.x * 30, y = P.y + f.y * 20 + 6;
  const max = __hiR(S, "td_tres") ? 3 : 2;
  S.__dnT = (S.__dnT || []).filter(t => t.alive);
  while (S.__dnT.length >= max) __dnTurretDie(S, S.__dnT.shift());
  const an = "dan-torreta-fogo"; S.anims.exists(an) || S.anims.create({ key: an, frames: S.anims.generateFrameNumbers("dan-torreta", { start: 1, end: 8 }), frameRate: 24, repeat: 0 });
  const sc = __dnScale(S) * .95 * (kind === "canhao" ? 1.1 : 1) * 128 / 192;
  const spr = S.add.sprite(x, y, "dan-torreta", 0).setOrigin(.5, .9).setScale(0).setDepth(y);
  kind === "canhao" && spr.setTint(0xffc89a);
  S.tweens.add({ targets: spr, scale: sc, duration: 380, ease: "Back.easeOut" }); __dnSparks(S, x, y - 6, 18); __dnSteam(S, x, y, 8, 26);
  const mx = Math.round(__dnLvl5Hp() * (1 + .25 * __hiR(S, "td_reforco")) * (__hiR(S, "td_fortim") ? 2 : 1)), t = { spr, x, y, hp: mx, max: mx, kind, alive: !0, cd: .6, zap: 3, bar: S.add.graphics().setDepth(9500) };
  S.__dnT.push(t);
  try { S.effects.floatText(x, y - 40, kind === "canhao" ? __hiL("TORRETA CANHÃO", "CANNON TURRET", "TORRETA CAÑÓN") : __hiL("TORRETA GATLING", "GATLING TURRET", "TORRETA GATLING"), "#ffd27a", 9) } catch (e) {}
  return t;
}
function __dnTurretDie(S, t) {
  if (!t || !t.alive) return; t.alive = !1; t.bar.destroy();
  __dnSparks(S, t.x, t.y - 10, 26, [0xffd27a, 0x888888, 0xff6a3a]); __dnSteam(S, t.x, t.y - 4, 12, 34);
  if (__hiR(S, "td_fortim") && S.player?.active) try { __etBoom(S, t.x, t.y - 8, 70, 2.2, 0xff8a3a, { ctx: "hi:fortim" }) } catch (e) {}
  S.tweens.add({ targets: t.spr, alpha: 0, scaleY: t.spr.scaleY * .3, duration: 300, onComplete: () => t.spr.destroy() });
}
function __dnTurretTick(S, t, dt) {
  if (!t.alive) return;
  t.dmgK = S.time.now < (S.__hiBunkerU ?? 0) ? .5 : 1;
  __dnHurt(S, t, dt); if (t.hp <= 0) return __dnTurretDie(S, t);
  __dnHpBar(t.bar, t.x, t.y - t.spr.displayHeight * .95 - 6, 26, t.hp / t.max);
  if (__hiR(S, "ta_tesla")) { t.zap -= dt; if (t.zap <= 0) { t.zap = 3; const e = __dnNear(S, t.x, t.y - 20, 200); e && __hiZap(S, t.x, t.y - 28, e, 1.1, 2) } }
  t.cd -= dt; if (t.cd > 0) return;
  const can = t.kind === "canhao", e = __dnNear(S, t.x, t.y - 20, can ? 260 : 230); if (!e) { t.cd = .2; return }
  t.cd = can ? 1.6 : .42;
  const dx = e.x - t.x, dy = (e.y - 10) - (t.y - 24), L = Math.hypot(dx, dy) || 1, dir = { x: dx / L, y: dy / L };
  t.spr.setFlipX(dx < 0); t.spr.play("dan-torreta-fogo", !0);
  try {
    const mult = (can ? 1.6 : .45) * Math.pow(1.2, __hiR(S, "td_n2")), a = S.stats.rollAbilityDamage(mult, "physical");
    S.projectiles.spawn({ x: t.x + dir.x * 22, y: t.y - 24 + dir.y * 10, dir, texture: "proj-bolt", speed: can ? 300 : 520, maxDist: can ? 280 : 250, tint: can ? 0xff7a3a : 0xffd27a,
      explosion: can ? { radius: 46 * (__hiR(S, "ta_canhao") ? 1.5 : 1) } : null, pierce: 0, noFalloff: !0, damage: Math.max(1, a.amount), critical: a.crit, damageType: "physical", status: null });
  } catch (err) {}
}
/* faísca elétrica que pula de um inimigo para outros */
function __hiZap(S, x, y, e, mult, jumps) {
  const hit = new Set; let fx = x, fy = y, cur = e;
  for (let k = 0; k <= jumps && cur; k++) { hit.add(cur);
    const g = S.add.graphics().setDepth(cur.y + 90); g.lineStyle(2, 0x9ad8ff, 1).beginPath(); g.moveTo(fx, fy);
    for (let s = 1; s <= 4; s++) g.lineTo(fx + (cur.x - fx) * s / 4 + (s < 4 ? (Math.random() - .5) * 10 : 0), fy + (cur.y - 12 - fy) * s / 4 + (s < 4 ? (Math.random() - .5) * 10 : 0));
    g.strokePath(); S.tweens.add({ targets: g, alpha: 0, duration: 220, onComplete: () => g.destroy() });
    try { __etHit(S, cur, mult, { ctx: "hi:zap", type: "magical", kb: .2 }) } catch (err) {}
    fx = cur.x; fy = cur.y - 12; let nx = null, bd = 110 * 110;
    try { for (const n of S.combat.getTargets()) { if (hit.has(n)) continue; const d = (n.x - fx) ** 2 + (n.y - fy) ** 2; if (d < bd) { bd = d; nx = n } } } catch (err) {}
    cur = nx }
}
/* bomba de engrenagem: pavio de 1,5 s, explode em área (até 3 no chão; a mais antiga estoura antes) */
function __dnBomb(S) {
  const P = S.player, f = S.abilities?.facingDir?.() || { x: 1, y: 0 }, x = P.x + f.x * 18, y = P.y + 8 + f.y * 10;
  S.__dnB = (S.__dnB || []).filter(b => b.alive);
  while (S.__dnB.length >= 3) __dnBoom(S, S.__dnB.shift());
  const spr = S.add.image(x, y, "dan-bomba").setOrigin(.5, .92).setScale(0).setDepth(y);
  S.tweens.add({ targets: spr, scale: .62, duration: 160, ease: "Back.easeOut" });
  const b = { spr, x, y, alive: !0, t0: S.time.now };
  const fuse = S.time.addEvent({ delay: 90, loop: !0, callback: () => { if (!b.alive || !spr.active) return fuse.remove();
    const k = (S.time.now - b.t0) / 1500; spr.setTint(Math.floor(k * (4 + k * 14)) % 2 ? 0xff7a5a : 0xffffff);
    __dnSparks(S, x + 5, y - 22, 1, [0xffd27a, 0xff9a3a]);
    k >= 1 && __dnBoom(S, b) } });
  b.fuse = fuse; S.__dnB.push(b); S.audioRef?.play?.("sfx-ui-tab");
}
function __dnBoom(S, b) {
  if (!b?.alive) return; b.alive = !1; b.fuse?.remove(); const { x, y } = b;
  try { __etBoom(S, x, y - 6, 70, 2.6, 0xff8a3a, { ctx: "hi:bomba", kb: 1.6 }) } catch (e) {}
  __dnSparks(S, x, y - 10, 24, [0xffd27a, 0xff6a3a, 0x444444]); __dnSteam(S, x, y - 6, 10, 46);
  for (let i = 0; i < 6; i++) { const g = S.add.rectangle(x, y - 8, 3, 3, [0x3a3a3a, 0xb8862e][i % 2]).setDepth(y + 60);
    S.tweens.add({ targets: g, x: x + (Math.random() - .5) * 70, y: y - 4 + (Math.random() - .5) * 30, angle: 360, alpha: 0, duration: 500, onComplete: () => g.destroy() }) }
  S.cameraSys?.shake?.(.006, 140); b.spr.destroy();
}
function __dnConstruct(S) {
  if (S.__dnC?.alive) __dnConstructDie(S, S.__dnC);
  const P = S.player, f = S.abilities?.facingDir?.() || { x: 1, y: 0 }, x = P.x + f.x * 34, y = P.y + 4, tb = __hiR(S, "ta_turbo");
  for (const [k, a, b, r] of [["dan-constructo-anda", 0, 8, -1], ["dan-constructo-soca", 9, 17, 0]]) S.anims.exists(k) || S.anims.create({ key: k, frames: S.anims.generateFrameNumbers("dan-constructo", { start: a, end: b }), frameRate: k.endsWith("soca") ? 18 : 10, repeat: r });
  const sc = __dnScale(S) * .72 * 128 / 192, spr = S.add.sprite(x, y, "dan-constructo", 0).setOrigin(.5, .97).setScale(sc, 0).setDepth(y);
  S.tweens.add({ targets: spr, scaleY: sc, duration: 420, ease: "Back.easeOut" }); __dnSparks(S, x, y - 20, 28); __dnSteam(S, x, y - 6, 12, 36);
  const mx = Math.round(__dnLvl5Hp() * .8 * (1 + .25 * __hiR(S, "td_reforco")));
  S.__dnC = { spr, x, y, hp: mx, max: mx, alive: !0, cd: .4, until: S.time.now + (tb ? 22000 : 15000), mult: tb ? 1.7 : 1.3, bar: S.add.graphics().setDepth(9500), tgt: null };
  try { S.effects.floatText(x, y - 50, __hiL("CONSTRUCTO", "CONSTRUCT", "CONSTRUCTO"), "#ffd27a", 9) } catch (e) {}
}
function __dnConstructDie(S, c) {
  if (!c || !c.alive) return; c.alive = !1; c.bar.destroy();
  for (let i = 0; i < 10; i++) { const g = S.add.rectangle(c.x, c.y - 20, 3 + Math.random() * 3, 3 + Math.random() * 3, [0xb8862e, 0x8a8a8a, 0xd8a64a][i % 3]).setDepth(c.y + 50);
    S.tweens.add({ targets: g, x: c.x + (Math.random() - .5) * 60, y: c.y - 4 + Math.random() * 8, angle: 360, alpha: 0, duration: 700 + Math.random() * 300, ease: "Quad.easeOut", onComplete: () => g.destroy() }) }
  __dnSteam(S, c.x, c.y - 10, 14, 40);
  S.tweens.add({ targets: c.spr, alpha: 0, scaleY: 0, duration: 380, onComplete: () => c.spr.destroy() });
}
function __dnConstructTick(S, c, dt) {
  if (!c.alive) return;
  if (S.time.now >= c.until) return __dnConstructDie(S, c);
  c.dmgK = S.time.now < (S.__hiBunkerU ?? 0) ? .5 : 1;
  __dnHurt(S, c, dt); if (c.hp <= 0) return __dnConstructDie(S, c);
  const P = S.player; if (!c.tgt || !c.tgt.active || c.tgt.dead) c.tgt = __dnNear(S, c.x, c.y, 200);
  let tx = P.x - 30, ty = P.y + 6; if (c.tgt) { tx = c.tgt.x - Math.sign(c.tgt.x - c.x || 1) * 22; ty = c.tgt.y }
  const dx = tx - c.x, dy = ty - c.y, d = Math.hypot(dx, dy), sp = 105;
  const punching = c.spr.anims.currentAnim?.key === "dan-constructo-soca" && c.spr.anims.isPlaying;
  if (d > 6 && !punching) { c.x += dx / d * Math.min(d, sp * dt); c.y += dy / d * Math.min(d, sp * dt); (c.spr.anims.currentAnim?.key !== "dan-constructo-anda" || !c.spr.anims.isPlaying) && c.spr.play("dan-constructo-anda", !0) }
  else if (!punching && !c.tgt) c.spr.anims.stop();
  Math.abs(dx) > 2 && c.spr.setFlipX(dx < 0);
  c.cd -= dt;
  if (c.tgt && c.cd <= 0 && Math.hypot(c.tgt.x - c.x, c.tgt.y - c.y) < 40) {
    c.cd = .9; c.spr.play("dan-constructo-soca", !0); const e = c.tgt;
    S.time.delayedCall(220, () => { try { if (!e.active || e.dead || !c.alive) return; const a = S.stats.rollAbilityDamage(c.mult, "physical");
      const L = Math.hypot(e.x - c.x, e.y - c.y) || 1; S.damageSystem.apply({ target: e, amount: Math.max(1, a.amount), critical: a.crit, type: "physical", dir: { x: (e.x - c.x) / L, y: (e.y - c.y) / L }, knockbackMult: 1.4, status: null }); __dnSparks(S, e.x, e.y - 14, 8) } catch (err) {} });
  }
  c.spr.setPosition(c.x, c.y).setDepth(c.y);
  __dnHpBar(c.bar, c.x, c.y - c.spr.displayHeight - 4, 30, c.hp / c.max);
}
function __dnExo(S) {
  const v = S.playerVisual, P = S.player, st = S.stats;
  if (!v || !__hiAnims(S, "mk4b-dan-exo", "dan")) return !1;
  S.__dnExoEnd?.();
  const tot = st.total, dur = 20 + (__hiR(S, "td_bunker2") ? 10 : 0);
  const mark = () => { const b = st.buffs?.[st.buffs.length - 1]; b && (b.__dnExo = !0) };
  S.__hiExoOn = !0; v.setSkin?.({ sheet: "mk4b-dan-exo" });
  /* p216.325: o exo tem a barra de vida dele (igual à vida máxima do herói): o dano vai para ela e o Dan só se machuca
     depois que ela quebra. Força: +20% sobre o herói (herois-infinito-arvores.js, dano causado). */
  S.__dnExoMax = S.__dnExoHp = Math.max(1, Math.round(P.maxHp)); S.__dnExoBar?.destroy(); S.__dnExoBar = S.add.graphics().setDepth(9500);
  __dnSteam(S, P.x, P.y - 10, 26, 60); __dnSparks(S, P.x, P.y - 30, 30); S.effects?.shockwaveRing?.(P.x, P.y, 46);
  try { S.cameraSys?.shake?.(.006, 200); S.effects.floatText(P.x, P.y - 70, __hiL("EXOESQUELETO!", "EXOSKELETON!", "¡EXOESQUELETO!"), "#ffd27a", 11) } catch (e) {}
  const until = S.time.now + dur * 1e3, tk = () => { if (S.time.now >= until) return S.__dnExoEnd?.();
    const g = S.__dnExoBar; if (g && P.active) { const m = S.playerVisual?.mk2, h = m ? m.displayHeight : 60; __dnHpBar(g, P.x, P.y - h * .78 - 8, 34, S.__dnExoHp / S.__dnExoMax) } };
  S.events.on("update", tk);
  S.__dnExoEnd = () => { S.events.off("update", tk); S.__dnExoEnd = null; S.__hiExoOn = !1; S.__dnExoHp = 0; S.__dnExoBar?.destroy(); S.__dnExoBar = null; st.buffs && (st.buffs = st.buffs.filter(b => !b.__dnExo)); st.recompute?.();
    v.setSkin?.({ sheet: S.textures.exists(__hiSkinKey("DAN")) ? __hiSkinKey("DAN") : "mk4b-dan-t0" }); P.active && (__dnSteam(S, P.x, P.y - 10, 16, 40), __dnSparks(S, P.x, P.y - 20, 14)) };
  return !0;
}
const __hiNoScrap = (S, sc, need) => { const P = S.player; S.effects?.floatText?.(P.x, P.y - 30, __hiL(`SUCATA INSUFICIENTE (${sc}/${need})`, `NOT ENOUGH SCRAP (${sc}/${need})`, `CHATARRA INSUFICIENTE (${sc}/${need})`), "#e08a5a", 9); S.audioRef?.play?.("sfx-event-refuse") };
const __hiExoCost = S => Math.max(1, __HI_EXO - (__hiR(S, "td_bunker2") ? 2 : 0));

/* ══ Capitão Scarps (p216.327): ataques fortes em área — Barril de Pólvora, Abordagem, Redemoinho de Âncora, Salva do
   Navio. Passivas da classe: Sem Armadura (não veste armadura, +25% de dano), Sede de Sangue (abate cura 4% e dá 10 de
   Fúria) e Fúria de Pirata (+30% de Fúria ganha) — as duas últimas e o dano ficam em herois-infinito-arvores.js. ══ */
const __scFace = S => S.abilities?.facingDir?.() || { x: 1, y: 0 };
const __scSfx = (S, k, v = .7) => { try { S.cache.audio.exists(k) && S.audioRef?.play?.(k, { volume: v }) } catch (e) {} };
function __scAlvo(S, maxD, def) {   // inimigo mais perto à frente (ou um ponto à frente)
  const P = S.player, f = __scFace(S); let best = null, bd = maxD * maxD;
  for (const e of __etTargets(S)) { const dx = e.x - P.x, dy = e.y - P.y, d = dx * dx + dy * dy; if (d > bd || dx * f.x + dy * f.y < -12) continue; bd = d; best = e }
  return best ? { x: best.x, y: best.y, e: best } : { x: P.x + f.x * def, y: P.y + f.y * def * .7 };
}
function __scPo(S, x, y, n, cols, sp = 40, up = 10) { for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, r = sp * (.4 + Math.random() * .6), z = 2 + Math.random() * 3;
  const p = S.add.rectangle(x, y, z, z, cols[i % cols.length]).setDepth(y + 80);
  S.tweens.add({ targets: p, x: x + Math.cos(a) * r, y: y + Math.sin(a) * r * .5 - up * Math.random(), alpha: 0, angle: 180, duration: 380 + Math.random() * 380, ease: "Quad.easeOut", onComplete: () => p.destroy() }) } }
function __scFumaca(S, x, y, n, r) { for (let i = 0; i < n; i++) { const c = S.add.circle(x + (Math.random() - .5) * r, y - Math.random() * 8, 4 + Math.random() * 5, [0x5a5048, 0x3a3430, 0x7a7068][i % 3], .7).setDepth(y + 70);
  S.tweens.add({ targets: c, y: c.y - 18 - Math.random() * 20, scale: 2.2, alpha: 0, duration: 700 + Math.random() * 500, ease: "Sine.easeOut", onComplete: () => c.destroy() }) } }
function __scRachas(S, x, y, r, n = 7) {   // rachaduras no chão
  const g = S.add.graphics().setDepth(3); g.lineStyle(2, 0x1a1410, .85);
  for (let k = 0; k < n; k++) { let a = k / n * 6.283 + Math.random() * .5, px = x, py = y; g.beginPath(); g.moveTo(px, py);
    for (let s = 0; s < 3; s++) { a += (Math.random() - .5) * .8; const l = r / 3 * (.7 + Math.random() * .6); px += Math.cos(a) * l; py += Math.sin(a) * l * .55; g.lineTo(px, py) } g.strokePath() }
  g.fillStyle(0x1a1410, .35).fillEllipse(x, y, r * .7, r * .32);
  S.tweens.add({ targets: g, alpha: 0, delay: 1200, duration: 900, onComplete: () => g.destroy() });
}
/* Barril de Pólvora: voa em arco, explode e deixa fogo no chão */
function __scBarril(S, d) {
  const P = S.player, t = __scAlvo(S, 180, 120), f = __scFace(S);
  S.time.delayedCall(170, () => { if (!P.active) return;
    const x0 = P.x + f.x * 12, gy0 = P.y + 2, b = S.add.image(x0, gy0 - 30, "scarps-fx-barril").setOrigin(.5).setScale(.85).setDepth(9000);
    const sh = S.add.ellipse(x0, gy0, 16, 6, 0, .32).setDepth(2), o = { t: 0 }, L = Math.hypot(t.x - x0, t.y - gy0), dur = Math.max(300, Math.min(560, L * 3)), h = 34 + L * .22;
    S.tweens.add({ targets: o, t: 1, duration: dur, onUpdate: () => { const k = o.t, x = x0 + (t.x - x0) * k, gy = gy0 + (t.y - gy0) * k;
        b.setPosition(x, gy - 30 * (1 - k) - Math.sin(Math.PI * k) * h - 8).setAngle(k * 520 * Math.sign(f.x || 1)); sh.setPosition(x, gy).setScale(.6 + .5 * k);
        Math.random() < .5 && __scPo(S, b.x + 3, b.y - 14, 1, [0xffd27a, 0xff8a3a], 8, 4) },
      onComplete: () => { b.destroy(); sh.destroy(); const x = t.x, y = t.y;
        __etBoom(S, x, y - 4, 80, d.damageMult ?? 2.6, 0xff8a3a, { ctx: "sc:barril", kb: 1.5 });
        __scSfx(S, "sfx-explosion", .6); S.cameraSys?.shake?.(.008, 170);
        __scPo(S, x, y - 8, 14, [0x6a4a2a, 0x8a6a3a, 0x4a3420], 70, 30); __scPo(S, x, y - 10, 16, [0xffd27a, 0xff6a2a, 0xffffff], 54, 20); __scFumaca(S, x, y, 9, 50); __scRachas(S, x, y, 46, 6);
        __etZone(S, { x, y, r: 58, dur: 3, every: .5, depth: 3,
          draw: (z, fd) => { const g = z.g.clear(), tm = S.time.now;
            g.fillStyle(0x3a1408, .32 * fd).fillEllipse(z.x, z.y, z.r * 2, z.r);
            for (let k = 0; k < 9; k++) { const a = k * .7 + tm / 900, rr = z.r * (.25 + (k % 3) * .25), fx = z.x + Math.cos(a) * rr, fy = z.y + Math.sin(a) * rr * .5, p = .6 + Math.sin(tm / 90 + k) * .4;
              g.fillStyle(0xff6a1a, .55 * fd * p).fillEllipse(fx, fy - 4, 9, 12 * p); g.fillStyle(0xffd27a, .75 * fd * p).fillEllipse(fx, fy - 3, 4, 7 * p) }
            Math.random() < .35 && __scPo(S, z.x + (Math.random() - .5) * z.r * 1.4, z.y + (Math.random() - .5) * z.r * .6, 1, [0xffb04a, 0xff6a1a], 6, 18) },
          tick: z => { for (const e of __etTargets(S)) Math.hypot(e.x - z.x, (e.y - z.y) * 1.6) < z.r + 8 && __etHit(S, e, .35, { ctx: "sc:fogo", status: { key: "BURN", duration: 2 }, kb: 0 }) } }) } });
  });
}
/* Abordagem: salto até os inimigos e âncora cravada no chão (área + atordoa) */
function __scAbordagem(S, d) {
  const P = S.player, t = __scAlvo(S, 170, 110), dx = t.x - P.x, dy = t.y - P.y, L = Math.hypot(dx, dy) || 1, dist = Math.max(0, Math.min(150, L - (t.e ? 16 : 0))), ms = 400;
  __scPo(S, P.x, P.y + 2, 12, [0x8a7a64, 0x5a5048, 0xc8b89a], 30, 6);
  if (dist > 8) { P.dashDir = { x: dx / L, y: dy / L }; P.dashTimer = ms / 1e3; P.dashSpeed = dist / (ms / 1e3) }
  P.invuln = Math.max(P.invuln || 0, .55);
  const sh = S.add.ellipse(P.x, P.y + 2, 22, 8, 0, .35).setDepth(2), tk = () => P.active && sh.setPosition(P.x, P.y + 2).setScale(.7 + .3 * Math.abs(Math.cos((S.time.now - t0) / ms * Math.PI))), t0 = S.time.now;
  S.events.on("update", tk);
  S.time.delayedCall(ms, () => { S.events.off("update", tk); sh.destroy(); if (!P.active) return; const f = __scFace(S), x = P.x + f.x * 16, y = P.y + 4;
    __etBoom(S, x, y, 84, d.damageMult ?? 3, 0x8a7a64, { ctx: "sc:abordagem", stun: 1.2, kb: 1.4, text: __hiL("ABORDAGEM!", "BOARDING!", "¡ABORDAJE!") });
    __scSfx(S, "sfx-boss-slam", .55); S.cameraSys?.shake?.(.011, 200); __scRachas(S, x, y, 70, 8);
    __scPo(S, x, y, 26, [0x8a7a64, 0x5a5048, 0xc8b89a, 0x3a3430], 80, 26); __scFumaca(S, x, y, 7, 70);
    const g = S.add.graphics().setDepth(y + 60), o = { r: 10, a: .9 };
    S.tweens.add({ targets: o, r: 96, a: 0, duration: 420, ease: "Cubic.easeOut", onUpdate: () => g.clear().lineStyle(5, 0xc8b89a, o.a).strokeEllipse(x, y, o.r * 2, o.r).lineStyle(2, 0xffffff, o.a * .6).strokeEllipse(x, y, o.r * 1.7, o.r * .85), onComplete: () => g.destroy() });
  });
}
/* Redemoinho de Âncora: 2 s girando a âncora na corrente, andando; 8 golpes em volta */
function __scRedemoinho(S, d) {
  const P = S.player, V = S.playerVisual, dur = 2000, t0 = S.time.now, R = 80; S.__scSpinEnd?.();
  const an = S.add.image(P.x, P.y, "scarps-fx-ancora").setScale(.7), g = S.add.graphics(); let hits = 0, last = 0;
  const end = () => { S.events.off("update", tk); an.destroy(); g.destroy(); S.__scSpinEnd = null };
  const pos = (a, cx, cy) => [cx + Math.cos(a) * R * .8, cy + Math.sin(a) * R * .42];
  const tk = () => { const k = S.time.now - t0; if (k >= dur || !P.active || P.dead) return end();
    const a = k / 1e3 * 6.283 * 2.4 * (P.flipX ? -1 : 1), cx = P.x, cy = P.y - 8, [ax, ay] = pos(a, cx, cy), fd = Math.min(1, (dur - k) / 250, k / 120);
    an.setPosition(ax, ay - 4).setRotation(a + 1.57).setDepth(ay + 40).setAlpha(fd);
    g.clear().setDepth(cy + 30);
    for (let j = 1; j <= 10; j++) { const [x1, y1] = pos(a - j * .14 * Math.sign(a || 1), cx, cy), [x2, y2] = pos(a - (j - 1) * .14 * Math.sign(a || 1), cx, cy);
      g.lineStyle(7 - j * .55, j < 4 ? 0xe8e8f0 : 0x9a9aa6, (.55 - j * .05) * fd).lineBetween(x1, y1 - 4, x2, y2 - 4) }
    g.fillStyle(0x6a6a72, .9 * fd); for (let c = 1; c <= 6; c++) g.fillCircle(cx + (ax - cx) * c / 7, cy - 6 + (ay - 4 - cy + 6) * c / 7, 1.6);
    g.lineStyle(2, 0xc8b89a, .18 * fd).strokeEllipse(cx, cy + 10, R * 1.7, R * .8);
    const Lr = V?.mk2Layout; if (V && Lr?.sk?.rows?.giro != null && (!V.__skA || V.__skA.e >= V.__skA.d - .05)) V.__skA = { row: Lr.sk.rows.giro, e: 0, d: .5 };
    if (k - last > 70) { last = k; __scPo(S, P.x, P.y + 4, 2, [0x8a7a64, 0x5a5048], 26, 2) }
    if (hits < 8 && k >= (hits + 1) * 240) { hits++;
      for (const e of __etTargets(S)) if (Math.hypot(e.x - cx, (e.y - cy) * 1.5) < R + 12) { __etHit(S, e, d.damageMult ?? .9, { ctx: "sc:redemoinho", kb: .7 }); __scPo(S, e.x, e.y - 10, 4, [0xffffff, 0xd8d8d8, 0xffb060], 18, 6) }
      hits % 2 && __scSfx(S, "sfx-warrior-whirlwind", .35) } };
  S.events.on("update", tk); S.__scSpinEnd = end;
}
/* Salva do Navio: marca a área e 5 balas de canhão caem uma depois da outra */
function __scSalva(S, d) {
  const P = S.player, t = __scAlvo(S, 240, 140), cx = t.x, cy = t.y, R = 72;
  const mk = S.add.graphics().setDepth(4), t0 = S.time.now, TOT = 450 + 5 * 280 + 300;
  const tk = () => { const k = S.time.now - t0; if (k > TOT) return; const p = .6 + Math.sin(k / 90) * .3, fd = Math.min(1, (TOT - k) / 300, k / 150);
    mk.clear().fillStyle(0x8a1a10, .12 * fd).fillEllipse(cx, cy, R * 2, R).lineStyle(2, 0xe04a3a, p * fd).strokeEllipse(cx, cy, R * 2, R);
    for (let q = 0; q < 12; q++) { const a = q / 12 * 6.283 + k / 700; mk.lineStyle(3, 0xffb060, .7 * fd).lineBetween(cx + Math.cos(a) * R, cy + Math.sin(a) * R * .5, cx + Math.cos(a + .2) * R, cy + Math.sin(a + .2) * R * .5) } };
  S.events.on("update", tk); S.time.delayedCall(TOT + 20, () => { S.events.off("update", tk); mk.destroy() });
  try { S.effects.floatText(P.x, P.y - 52, __hiL("FOGO!", "FIRE!", "¡FUEGO!"), "#ffb060", 12) } catch (e) {}
  const alvos = __etTargets(S).filter(e => Math.hypot(e.x - cx, (e.y - cy) * 2) < R + 10);
  for (let i = 0; i < 5; i++) S.time.delayedCall(450 + i * 280, () => {
    const e = alvos[i % Math.max(1, alvos.length)], ok = e && e.active && !e.dead && i < alvos.length + 1;
    const a = Math.random() * 6.283, rr = Math.sqrt(Math.random()) * R * .8, x = ok ? e.x : cx + Math.cos(a) * rr, y = ok ? e.y : cy + Math.sin(a) * rr * .5, F = 360;
    const ring = S.add.ellipse(x, y, 4, 2, 0, .45).setDepth(3), ball = S.add.image(x + 40, y - 300, "scarps-fx-bala").setScale(1.05).setDepth(9100);
    S.tweens.add({ targets: ring, width: 34, height: 13, duration: F, ease: "Quad.easeIn" });
    S.tweens.add({ targets: ball, x, y: y - 6, scale: .72, duration: F, ease: "Quad.easeIn", onComplete: () => { ball.destroy(); ring.destroy();
      __etBoom(S, x, y - 4, 50, d.damageMult ?? 2.4, 0xff8a3a, { ctx: "sc:salva", kb: 1.3 });
      __scSfx(S, "sfx-explosion", .45); S.cameraSys?.shake?.(.007, 140); __scRachas(S, x, y, 34, 5);
      __scPo(S, x, y - 6, 14, [0xffd27a, 0xff6a2a, 0x3a3430, 0xffffff], 50, 22); __scFumaca(S, x, y, 6, 30) } });
  });
}

/* ── uso das habilidades deles ── */
{const T0 = Yh.prototype.tryUse; Yh.prototype.tryUse = function (i) {
  const t = this.slots?.[i], d = t?.def, S = this.scene;
  if (!d || !__hiMine(S?.classDef?.id)) return T0.apply(this, arguments);
  /* o exoesqueleto entra direto (gasta sucata; a folha pode ter sido liberada da memória) */
  if (d.type === "dn-exo") { try {
    if (t.cooldown > 0 || !S.player || S.player.dead) return !1;
    const sc = __dnScrap(), need = d.scrap || __hiExoCost(S);
    if (sc < need) { __hiNoScrap(S, sc, need); return !1 }
    const go = () => __dnExo(S);
    if (S.textures.exists("mk4b-dan-exo")) { if (!go()) return !1 } else __hReload(S, "mk4b-dan-exo", () => { try { go() } catch (e) {} });
    __dnScrap(sc - need);
    t.cooldown = d.cooldown * (1 - (S.stats?.total?.cooldownReduction ?? 0)); t.readyAnnounced = !1; return !0 } catch (e) { console.warn("[heróis] exo", e); return !1 } }
  if (d.scrap) { const sc = __dnScrap(); if (sc < d.scrap) { __hiNoScrap(S, sc, d.scrap); return !1 } }
  const r = T0.apply(this, arguments);
  if (r && d.scrap) __dnScrap(__dnScrap() - d.scrap);
  if (r) try { __hiAfterUse(S, this, d) } catch (e) { console.warn("[heróis]", e) }
  return r }}
{const X0 = Yh.prototype.execute; Yh.prototype.execute = function (d) {
  const S = this.scene;
  if (d?.type === "dn-torreta") { if (S?.player) { S.playerVisual?.playCast?.(0xffd27a, 300); const t = __dnTurret(S, d.kind); __hiR(S, "td_reparo") && (S.player.heal(Math.max(1, Math.round(S.player.maxHp * .1))), __dnSteam(S, S.player.x, S.player.y - 10, 8, 24)); t && __hiR(S, "td_n2") } return }
  if (d?.type === "dn-bomba") { S?.player && (S.playerVisual?.playCast?.(0xffd27a, 220), __dnBomb(S)); return }
  if (d?.type === "dn-constructo") { S?.player && (S.playerVisual?.playCast?.(0xffd27a, 300), __dnConstruct(S)); return }
  if (d?.type === "dn-exo") return;
  const SCX = { "sc-barril": __scBarril, "sc-abordagem": __scAbordagem, "sc-redemoinho": __scRedemoinho, "sc-salva": __scSalva }[d?.type];
  if (SCX) { try { S?.player && SCX(S, d) } catch (e) { console.warn("[scarps]", e) } return }
  return X0.apply(this, arguments) }}
/* efeitos de âncora, vapor e faíscas (depois do golpe do jogo) */
function __hiAfterUse(S, Y, d) {
  const P = S.player; if (!P) return; const f = Y.facingDir(), id = d.id;
  const dust = (cx, cy, n, cols) => { for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, p = S.add.rectangle(cx, cy, 3, 3, cols[i % cols.length]).setDepth(cy + 80);
    S.tweens.add({ targets: p, x: cx + Math.cos(a) * (16 + Math.random() * 30), y: cy + Math.sin(a) * (8 + Math.random() * 14) - 6, alpha: 0, duration: 420 + Math.random() * 300, onComplete: () => p.destroy() }) } };
  const arc = (cx, cy, a0, len, col, dl = 0) => S.time.delayedCall(dl, () => { const g = S.add.graphics().setDepth(cy + 90), o = { t: 0 };
    S.tweens.add({ targets: o, t: 1, duration: 260, onUpdate: () => { g.clear(); g.lineStyle(6, col, 1 - o.t).beginPath(); g.arc(cx, cy, len, a0 - 1, a0 - 1 + 2 * Math.min(1, o.t * 2.4)); g.strokePath();
      g.lineStyle(2, 0xd8d8d8, (1 - o.t) * .8).beginPath(); g.arc(cx, cy, len - 5, a0 - .9, a0 - 1 + 2 * Math.min(1, o.t * 2.4)); g.strokePath() }, onComplete: () => g.destroy() }) });
  const ang = Math.atan2(f.y, f.x), fx = P.x + f.x * 26, fy = P.y - 12 + f.y * 10;
  if (id === "SC_ANCORA" || id === "SC_FURIA") { arc(P.x, P.y - 12, ang, 44, 0x4a4a52, 160); S.time.delayedCall(200, () => { dust(fx, fy + 10, 14, [0x8a7a64, 0x5a5048, 0xc8b89a]); S.cameraSys?.shake?.(.005, 120) }) }
  else if (id === "SC_CORRENTE") { arc(P.x, P.y - 10, ang, 56, 0x4a4a52); arc(P.x, P.y - 10, ang + 3.14, 56, 0x6a6a72, 80); dust(P.x, P.y, 24, [0x8a7a64, 0x5a5048]) }
  else if (id === "SC_ARRASTAO") { for (let k = 0; k < 5; k++) S.time.delayedCall(k * 35, () => P.active && dust(P.x, P.y + 8, 5, [0xffb060, 0x8a7a64, 0xffffff])) }
  else if (id === "SC_GRITO") { S.resource?.gain?.(25); S.effects?.shockwaveRing?.(P.x, P.y, 64); dust(P.x, P.y - 20, 12, [0xe04a3a, 0xffb060]) }
  else if (id === "SC_CASCO") { S.resource?.gain?.(15); S.effects?.shockwaveRing?.(P.x, P.y, 36); dust(P.x, P.y - 20, 10, [0xc8a060, 0x8a6a40]) }
  else if (id === "DN_CHAVE") S.time.delayedCall(180, () => P.active && __dnSparks(S, fx, fy, 16));
  else if (id === "DN_VAPOR") __dnSteam(S, P.x, P.y - 8, 30, 84);
  try { __hiAfterCast(S, Y, d) } catch (e) {}
}
{const U0 = Sd.prototype.update; Sd.prototype.update = function (time, dms) {
  const r = U0.apply(this, arguments);
  try { if (this.classDef?.id === "DAN" && (this.__dnT?.length || this.__dnC)) { const dt = Math.min(.05, (dms || 16) / 1000);
    if (this.player?.dead) { for (const t of this.__dnT) __dnTurretDie(this, t); this.__dnC && __dnConstructDie(this, this.__dnC) }
    for (const t of this.__dnT) __dnTurretTick(this, t, dt); this.__dnT = this.__dnT.filter(t => t.alive);
    if (this.__dnC) { __dnConstructTick(this, this.__dnC, dt); this.__dnC.alive || (this.__dnC = null) } } } catch (e) {}
  return r }}
/* a missão do navio conta para o desbloqueio com qualquer herói (não só com o capitão) */
{const U0 = Sd.prototype.update; Sd.prototype.update = function () {
  const r = U0.apply(this, arguments);
  try { if (this.isNavio && !this.__scChk && (this.__nvSt?.p | 0) >= 9) { this.__scChk = 1; __scWin(this) } } catch (e) {}
  return r }}
/* antes de montar o herói: as animações dele com a folha já carregada (a tela de escolha pode ter criado vazias) */
function __hiFix(sc) { try { for (const C of __HI.C) { const c = __HI.low[C]; for (const k of [`mk4b-${c}`, `mk4b-${c}-t0`, __hiSkinKey(C)]) __hiAnims(sc, k, c) } } catch (e) {} }
for (const K of [Fl, $o]) {const C0 = K.prototype.create; K.prototype.create = function () { __hiFix(this); return C0.apply(this, arguments) }}
{const C0 = Sd.prototype.create; Sd.prototype.create = function () {
  __hiFix(this);
  this.__dnT = []; this.__dnC = null; this.__hiExoOn = !1; this.__scP = null;
  const r = C0.apply(this, arguments);
  try { const c = this.classDef?.id; if (c === "SCARPS") this.time.delayedCall(300, () => __scParrot(this));
    if (__hiMine(c)) __hiAnims(this, `mk4b-${__HI.low[c]}-t0`, __HI.low[c]) } catch (e) {}
  return r }}
/* cartas de habilidade (nível): bomba, torretas, constructo e exo mostram a máquina em ação (ui/cards/dan-*.png) */
{const CA = { DN_BOMBA: "bomba", DN_GATLING: "torreta", DN_CANHAO: "canhao", DN_CONSTRUCTO: "constructo", DN_EXO: "exo" };
  try { const H0 = __hbSkAnim; __hbSkAnim = function (S, id) { const k = S?.classDef?.id === "DAN" && CA[id]; if (k && S.textures.exists("card-dan-" + k)) return { key: "card-dan-" + k, frames: [0, 1, 2, 3, 4, 5, 6, 7], fh: 128 }; return H0.apply(this, arguments) } } catch (e) {}}
/* ── Dan: DESMONTAR (p216.321) ──────────────────────────────────────────────────────────────────────────────────────
   Com uma arma ou peça de equipamento selecionada na mochila, o botão DESCARTAR vira DESMONTAR e abre as opções:
   montar uma ARMA dele (mesma raridade), montar uma ARMADURA (mesma raridade), virar SÓ SUCATA (vai para o contador)
   ou só DESCARTAR. O contador de sucata fica no título da mochila. Teclado/controle: ↑↓ escolhe, Enter confirma. */
const __DN_GEAR = new Set(["weapon", "armor", "helmet", "boots", "shield", "offhand", "accessory", "ring", "amulet"]);
const __dnScrapOf = (it) => ({ COMMON: 1, UNCOMMON: 2, RARE: 3, EPIC: 5, LEGENDARY: 8, RELIC: 10, UNIQUE: 8 })[it?.rarity] ?? 1;
const __dnGearSel = C => { try { const it = C.selectedItem?.(); return __isDN(C.gs?.()) && C.selected?.source === "inv" && it && __DN_GEAR.has(it.type) ? it : null } catch (e) { return null } };
function __dnOficina(C, it) {
  const U = C.ui, G = C.gs(), n = __dnScrapOf(it) + (__hiR(G, "ta_recicla") ? 1 : 0), W0 = typeof _ === "number" ? _ : 640, H0 = typeof st === "number" ? st : 360;
  __dnOfClose(C);
  const cx = W0 / 2, cy = H0 / 2, box = U.add.container(0, 0).setDepth(5e3), bg = U.add.graphics();
  bg.fillStyle(0x000000, .55).fillRect(0, 0, W0, H0).fillStyle(0x1c120a, .97).fillRoundedRect(cx - 150, cy - 96, 300, 192, 8).lineStyle(2, 0xc9a24a, 1).strokeRoundedRect(cx - 150, cy - 96, 300, 192, 8);
  const z = U.add.zone(0, 0, W0, H0).setOrigin(0).setInteractive(); box.add([bg, z]);
  const T = (y, t, sz, col) => { const o = U.add.text(cx, y, t, { fontFamily: "'Courier New', monospace", fontStyle: "bold", fontSize: sz, color: col, align: "center", wordWrap: { width: 270 } }).setOrigin(.5, 0); box.add(o); return o };
  T(cy - 86, __hiL("OFICINA DO DAN", "DAN'S WORKSHOP", "TALLER DE DAN"), "13px", "#ffd27a");
  T(cy - 68, `${__hiL("Desmontar", "Dismantle", "Desmontar")}: ${(typeof _t === "function" ? _t(it) : it.name)}`, "9px", "#e8dcc0");
  T(cy - 54, `${__hiL("SUCATA", "SCRAP", "CHATARRA")}: ${__dnScrap()}`, "9px", "#c8b080");
  const rar = St(`rar.${it.rarity}`, bt[it.rarity]?.name ?? it.rarity);
  const ops = [
    [__hiL(`MONTAR UMA ARMA (${rar})`, `BUILD A WEAPON (${rar})`, `MONTAR UN ARMA (${rar})`), () => __dnRebuild(C, it, "weapon")],
    [__hiL(`MONTAR UMA ARMADURA (${rar})`, `BUILD AN ARMOR (${rar})`, `MONTAR UNA ARMADURA (${rar})`), () => __dnRebuild(C, it, "armor")],
    [__hiL(`SÓ SUCATA (+${n})`, `JUST SCRAP (+${n})`, `SOLO CHATARRA (+${n})`), () => { G.inventory.remove(it); const tot = __dnScrap(__dnScrap() + n); __dnMsg(G, __hiL(`+${n} SUCATA (${tot})`, `+${n} SCRAP (${tot})`, `+${n} CHATARRA (${tot})`)) }],
    [__hiL("DESCARTAR", "DISCARD", "DESCARTAR"), () => { __dnOfClose(C); C.__dnDrop = 1; try { C.doDrop() } finally { C.__dnDrop = 0 } return !0 }],
    [__hiL("CANCELAR", "CANCEL", "CANCELAR"), () => {}],
  ];
  const btn = ops.map(([t, fn], k) => { const o = U.add.text(cx, cy - 32 + k * 24, t, { fontFamily: "'Courier New', monospace", fontStyle: "bold", fontSize: "10px", color: "#f2e2c4", backgroundColor: "#4a2a14", padding: { x: 10, y: 4 } }).setOrigin(.5, 0).setInteractive({ useHandCursor: !0 });
    o.on("pointerover", () => { C.__dnOf.sel = k; paint() }); o.on("pointerdown", () => run(k)); box.add(o); return o });
  const paint = () => btn.forEach((o, k) => o.setBackgroundColor(k === C.__dnOf.sel ? "#8a3a1a" : "#4a2a14").setColor(k === C.__dnOf.sel ? "#ffffff" : "#f2e2c4"));
  const run = k => { const keep = ops[k][1](); if (keep) return; __dnOfClose(C); C.selected = null; C.refresh() };
  C.__dnOf = { box, sel: 0, run, paint, n: ops.length }; box.setDepth(1e5); paint();
}
function __dnOfClose(C) { const o = C.__dnOf; if (!o) return; C.__dnOf = null; try { o.box.destroy() } catch (e) {} }
function __dnMsg(G, t) { try { G.effects?.floatText?.(G.player.x, G.player.y - 30, t, "#c8b080", 9); G.audioRef?.play?.("sfx-ui-tab") } catch (e) {} }
function __dnRebuild(C, it, kind) {
  const G = C.gs(), L = G.lootSystem, rar = it.rarity && bt[it.rarity] ? it.rarity : "COMMON";
  const id = kind === "weapon" ? __hiWeap("DAN", rar) : "armor";
  G.inventory.remove(it);
  let ni = null; try { ni = L.makeItem(id, rar) } catch (e) {}
  if (!ni || G.inventory.add(ni) === !1) { __dnMsg(G, __hiL("NÃO DEU PARA MONTAR", "COULD NOT BUILD", "NO SE PUDO MONTAR")); try { G.inventory.add(it) } catch (e) {} return }
  __dnMsg(G, __hiL("MONTADO: ", "BUILT: ", "MONTADO: ") + (typeof _t === "function" ? _t(ni) : ni.name));
}
{const D0 = Cd.prototype.doDrop; Cd.prototype.doDrop = function () {
  try { const it = !this.__dnDrop && __dnGearSel(this); if (it) { __dnOficina(this, it); return } } catch (e) { console.warn("[dan] oficina", e) }
  return D0.apply(this, arguments) }}
{const T0 = Cd.prototype.refreshTooltip; Cd.prototype.refreshTooltip = function () {
  const r = T0.apply(this, arguments);
  try { const b = this.dropBtn; if (b?.setText) { const t = __dnGearSel(this) ? __hiL("DESMONTAR", "DISMANTLE", "DESMONTAR") : W("inv.discard"); b.text !== t && b.setText(t) } } catch (e) {}
  return r }}
{const R0 = Cd.prototype.refresh; Cd.prototype.refresh = function () {
  const r = R0.apply(this, arguments);
  try { if (__isDN(this.gs?.()) && this.invTitle) { const t = this.invTitle.text.replace(/ · .*$/, "") + ` · ${__hiL("SUCATA", "SCRAP", "CHATARRA")} ${__dnScrap()}`; this.invTitle.text !== t && this.invTitle.setText(t) } } catch (e) {}
  return r }}
{const K0 = Cd.prototype.handleKey; Cd.prototype.handleKey = function (k) {
  const o = this.__dnOf; if (!o) return K0.apply(this, arguments);
  if (k === "ArrowUp" || k === "ArrowLeft") { o.sel = (o.sel + o.n - 1) % o.n; o.paint() }
  else if (k === "ArrowDown" || k === "ArrowRight") { o.sel = (o.sel + 1) % o.n; o.paint() }
  else if (k === "Enter" || k === " " || k === "Space") o.run(o.sel);
  else if (k === "Escape" || k === "Backspace") __dnOfClose(this);
  return !0 }}
{const C0 = Cd.prototype.close; C0 && (Cd.prototype.close = function () { __dnOfClose(this); return C0.apply(this, arguments) })}

/* ══ Tela de escolha do Infinito: os dois entram no fim da lista ══ */
{const K0 = Ki; Ki = function (c) { return c === "SCARPS" ? __scLib() : c === "DAN" ? __dnLib() : K0.apply(this, arguments) }}
{const C0 = bl.prototype.create; bl.prototype.create = function () {
  const en = this.game.registry.get("mode") === "endless";
  try { __scRetro() } catch (e) {}
  if (en) for (const c of __HI.C) fe.includes(c) || fe.push(c);
  this.events.once("shutdown", () => { for (const c of __HI.C) { const i = fe.indexOf(c); i >= 0 && fe.splice(i, 1) } });
  const r = C0.apply(this, arguments);
  try { if (this.items?.length > 10) { this.items.forEach((it, k) => { const y = 50 + k * 24; it.y = y; it.t.setY(y + 11); it.z.setY(y - 2); it.z.setSize?.(174, 24) }); this.redraw?.() } } catch (e) {}
  return r }}
{const R0 = bl.prototype.refreshDetails; bl.prototype.refreshDetails = function () {
  const r = R0.apply(this, arguments);
  try { const c = fe[this.selected]; if (__hiMine(c)) {
    const lk = __hiLock(c);
    this.lockTxt?.setText(__hiL("★ HERÓI EXCLUSIVO DO MODO INFINITO ★", "★ ENDLESS MODE EXCLUSIVE HERO ★", "★ HÉROE EXCLUSIVO DEL MODO INFINITO ★") + (lk && c === "DAN" ? "\n" + __hiL("Salve a Industrial City com o Dan na campanha.", "Save Industrial City with Dan in the campaign.", "Save Industrial City with Dan in the campaign.") : lk ? "\n" + __hiL("Complete a missão do Corvo do Mar na campanha de primeira, sem morrer.", "Complete the Sea Raven mission in the campaign on your first try, without dying.", "Completa la misión del Cuervo del Mar en la campaña al primer intento, sin morir.") : "")).setColor(lk ? "#e8b070" : "#ffd27a");
  } } catch (e) {}
  try { __hiSkinUI(this) } catch (e) {}
  return r }}

/* escolha de visual (skin) na tela do Infinito: ◄ ► ou Q / E */
function __hiSkinUI(B) {
  const c = fe[B.selected], on = __hiMine(c) && !__hiLock(c);
  if (!B.__hiSk) { const st = { fontFamily: "'Courier New', monospace", fontStyle: "bold", fontSize: "9px", color: "#f2e2c4" };
    const mk = (t, fn) => { const o = B.add.text(0, 0, t, { ...st, backgroundColor: "#3a2414", padding: { x: 5, y: 3 } }).setOrigin(.5).setDepth(60).setInteractive({ useHandCursor: !0 }); o.on("pointerdown", fn); return o };
    const step = d => { const C = fe[B.selected]; if (!__hiMine(C) || __hiLock(C)) return; const L = __HI_SKINS[C], i = L.findIndex(q => q[0] === __hiSkinGet(C)), n = L[(i + d + L.length) % L.length][0];
      try { n ? localStorage.setItem("depthgate:skin:" + C, n) : localStorage.removeItem("depthgate:skin:" + C) } catch (e) {} __hiSkinReg(); B.game.audioEngine?.sfx?.("sfx-ui-tab"); B.refreshDetails() };
    B.__hiSk = { L: mk("◄", () => step(-1)), R: mk("►", () => step(1)), T: B.add.text(0, 0, "", st).setOrigin(.5).setDepth(60) };
    const kq = () => step(-1), ke2 = () => step(1); B.input.keyboard?.on("keydown-Q", kq); B.input.keyboard?.on("keydown-E", ke2);
    B.events.once("shutdown", () => { B.input.keyboard?.off("keydown-Q", kq); B.input.keyboard?.off("keydown-E", ke2); B.__hiSk = null }) }
  const K = B.__hiSk, x = B.lockTxt?.x ?? 318, y = (B.lockTxt?.y ?? 300) - 16;
  for (const o of [K.L, K.R, K.T]) o.setVisible(on);
  if (!on) return;
  const sk = __HI_SKINS[c].find(q => q[0] === __hiSkinGet(c)) || __HI_SKINS[c][0];
  K.T.setText(__hiL("VISUAL: ", "LOOK: ", "ASPECTO: ") + __hiL(sk[1], sk[2], sk[3]).toUpperCase()).setPosition(x, y);
  K.L.setPosition(x - K.T.width / 2 - 14, y); K.R.setPosition(x + K.T.width / 2 + 14, y);
}

/* ══ Saves das versões p216.311–317: o herói estava na vaga de outro — passa para a classe dele ══ */
const __HI_MIG = {
  SCARPS: { flag: "depthgate:scarps:inf:", ab: { IAIJUTSU: "SC_ANCORA", KIAI: "SC_BARRIL", MIKIRI: "SC_ABORDAGEM", KAZE_GIRI: "SC_ARRASTAO", TSUMUJI: "SC_REDEMOINHO", KAISHAKU: "SC_FURIA", ET_TSUBAME: "SC_ET_IDA", ET_PARRY: "SC_ET_BLOQUEIO", ET_QUAKE: "SC_ET_FUNDO", ET_IRON_WALL: "SC_ET_CASCO" } },
  DAN: { flag: "depthgate:dan:inf:", ab: { IAIJUTSU: "DN_CHAVE", KIAI: "DN_GATLING", MIKIRI: "DN_CANHAO", KAZE_GIRI: "DN_CONSTRUCTO", TSUMUJI: "DN_VAPOR", KAISHAKU: "DN_EXO", ET_TSUBAME: "DN_ET_BUMER", ET_PARRY: "DN_ET_ESCUDO", ET_QUAKE: "DN_ET_SISMO", ET_IRON_WALL: "DN_ET_BUNKER" } },
};
function __hiMigrate() {
  for (const sl of ke) for (const [C, M] of Object.entries(__HI_MIG)) {
    try { if (localStorage.getItem(M.flag + sl) !== "1") continue;
      const k = Wt("endless", sl), raw = localStorage.getItem(k);
      if (raw) { const o = JSON.parse(raw);
        if (o?.player?.classId && !__hiMine(o.player.classId)) {
          o.player.classId = C;
          const walk = (x) => { if (Array.isArray(x)) { for (let i = 0; i < x.length; i++) typeof x[i] === "string" ? (M.ab[x[i]] && (x[i] = M.ab[x[i]])) : walk(x[i]); return }
            if (!x || typeof x !== "object") return;
            if (typeof x.id === "string" && Xt[x.id]?.type === "weapon" && Xt[x.id].classRequirement !== C) x.id = __HI_POOL[C][0][0];
            for (const q in x) { if (q === "et" && x[q] && typeof x[q] === "object" && x[q].r) { x[q].r = {}; continue }
              typeof x[q] === "string" ? (M.ab[x[q]] && (x[q] = M.ab[x[q]])) : walk(x[q]) } };
          walk(o.player); o.run && walk(o.run);
          localStorage.setItem(k, JSON.stringify(o)) } }
      localStorage.removeItem(M.flag + sl) } catch (e) { console.warn("[heróis] conversão", e) }
  }
}
try { __hiMigrate() } catch (e) {}
/* p216.327: habilidades novas do capitão — Grito, Casco e Redemoinho de Corrente dos saves viram Barril, Abordagem e Redemoinho */
try { const MAPA = { SC_GRITO: "SC_BARRIL", SC_CASCO: "SC_ABORDAGEM", SC_CORRENTE: "SC_REDEMOINHO" };
  for (const sl of ke) { const k = Wt("endless", sl), raw = localStorage.getItem(k); if (!raw || !/SC_(GRITO|CASCO|CORRENTE)/.test(raw)) continue;
    try { const o = JSON.parse(raw); if (o?.player?.classId !== "SCARPS") continue;
      const walk = x => { if (!x || typeof x !== "object") return; for (const q in x) typeof x[q] === "string" ? (MAPA[x[q]] && (x[q] = MAPA[x[q]])) : walk(x[q]) };
      walk(o); localStorage.setItem(k, JSON.stringify(o)) } catch (e) {} } } catch (e) {}
/* cartão do espaço salvo: o jogo calcula o pé num quadro de 128; as folhas deles são de 192 */
{const S0 = $o.prototype.showSaveSelect; $o.prototype.showSaveSelect = function () {
  const r = S0.apply(this, arguments);
  try { const walk = L => { for (const o of L || []) { o.list && walk(o.list); const m = /^mk4b-(scarps|dan)/.exec(o.texture?.key || ""); if (o.type === "Sprite" && m) { const J = this.cache.json.get(`mk4b-${m[1]}-layout`); J && o.setOrigin(.5, J.footY / J.frameH) } } };
    walk(this.subPanel?.list); walk(this.children?.list) } catch (e) {}
  return r }}
