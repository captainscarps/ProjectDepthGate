/* ══ Códice e Bestiário em dia (p216.410) ═════════════════════════════════════════════════════════════════════════════
   Bestiário: cinco chefes que faltavam, criaturas que não existem mais (ou lutam ao lado do herói) fora do livro, "onde
   encontrar" de todas, e o livro inteiro em inglês (nome, subtítulo, descrição, golpes, porte e lugares).
   Códice: oito regiões novas, chefes e inimigos das regiões antigas como estão no jogo, e moradores novos.
   Ilustrações das regiões novas: scripts/gerar_mapas_codice.py. */
{
  const EN = () => { try { return Be() !== "pt" } catch (e) { return !1 } }, T2 = a => EN() ? a[1] : a[0];

  /* ───────────────────────────── BESTIÁRIO ───────────────────────────── */
  for (const k of ["ANUBIS_WARDEN", "HUNTER_HOUND", "HUNTER_ONCA", "HUNTER_URSO"]) __BK_HIDE.add(k);   // trocado pela Estátua Desperta · companheiros do Caçador
  { const i = __BK_BOSSES.indexOf("LAVA_GOLEM"); i >= 0 && __BK_BOSSES.splice(i, 1) }                   // hoje é um inimigo de elite do Vulcão
  const poe = (k, depois) => { if (__BK_BOSSES.includes(k)) return; const i = __BK_BOSSES.indexOf(depois); __BK_BOSSES.splice(i < 0 ? __BK_BOSSES.length - 1 : i + 1, 0, k) };
  poe("CERBERUS_ROT", "FOX_WITCH"); poe("WITCH_CRONE", "CERBERUS_ROT"); poe("GASPAR_CORVO", "SEREIA_B"); poe("ESPIRITO_LAMINA", "GASPAR_CORVO"); poe("REAPER", "CERBERUS");
  Object.assign(__BK_LORE, {
    CERBERUS_ROT: "O cão de três cabeças que guardava a porta entre vivos e mortos, até apodrecer com ela. Agora abre as covas da Floresta da Cripta em vez de vigiá-las. Investe em linha reta, e a pancada das patas espalha veneno pelo chão.",
    WITCH_CRONE: "A velha simpática da cabana, que vende uma fruta doce e insiste para que você a coma na hora. Cada selo rompido cobra o preço da mordida. Quando a mentira acaba, ela larga a bengala e luta com o que guardou nas sepulturas.",
    GASPAR_CORVO: "Foi mercenário ao lado do Farias, o Mão-de-Ferro. Ficou para trás numa descida que deu errado e esperou no Lago Congelado por um parceiro que nunca voltou. Luta com a primeira espada que o ferreiro Rafael forjou, e só a devolve a quem a tirar da mão dele.",
    ESPIRITO_LAMINA: "A fome que mora dentro da Lâmina Faminta. Cresce a cada morte, sussurra no ouvido de quem a empunha e, quando está cheia, toma forma. Dominá-la deixa toda a força para o herói; deixar que a Guardiã a purifique guarda só um pouco.",
    REAPER: "Ninguém o chamou, e ele nunca se atrasa. O Ceifador anda pelas profundezas sem fim atrás de quem já deveria ter parado de descer. A foice alcança mais longe do que parece.",
    MECH_SKULL: "Crânio de ferro rebitado com uma fornalha no lugar do cérebro. Os relojoeiros da Industrial City faziam essas caveiras para vigiar as ruas à noite; quando o Golem acordou, elas passaram a obedecer a ele. Pairam sobre um jato de fogo, disparam a fornalha pela boca e mordem quem chega perto."
  });
  Object.assign(__BK_EXTRA_WHERE, {
    CERBERUS_ROT: "Missão O Cérbero da Podridão", WITCH_CRONE: "Cabana da Bruxa — missão A Velha da Cabana",
    GASPAR_CORVO: "Cidadela Glacial, Lago Congelado — missão A Primeira Espada", ESPIRITO_LAMINA: "Coração da Floresta — missão A Lâmina Faminta",
    REAPER: "Profundezas do Modo Infinito", BONE_GOLEM: "Invocado pela Rainha Necromante",
    SATYR_SISTER_1: "Andares do Modo Infinito (luta em dupla com Thalia)", SATYR_SISTER_2: "Andares do Modo Infinito (luta em dupla com Kallisto)",
    CAIPORA: "O Lado Oculto da Floresta — Domínio da Caipora", DG_ESMERALDA: "", DG_ABISSAL: "", DG_SAFIRA: "", DG_DOURADO: "", IRON_GOLEM: "Industrial City — Grande Fundição", FRANKY: "Mansão Abandonada — Laboratório do Franky"
  });

  /* nome, subtítulo e descrição em inglês */
  const BE = {
    CURSED_SAPLING: ["Cursed Sapling", "", "Shoots that sprouted where the blood of the Abyss touched the soil of the Ruins. Small and quick, they swarm the traveller and bite at the ankles with sharp roots."],
    CURSED_ENT: ["Cursed Tree", "", "An ancient tree the curse woke by force. It drags its roots along and strikes with branches as heavy as trunks; its thick bark shrugs off many blows."],
    CURSED_ELDER: ["Corrupted Elder", "", "The oldest of the corrupted trunks of the Ruins. In its core runs the black sap that feeds the saplings, and it guards the sick grove as if it were still its own."],
    SHADOW_DEMON_1: ["Shadow Demon", "", "A creature made of the shadow that drips from the rifts of the Abyss. It vanishes into the dark and reappears right beside the hero; light and quick blows undo it."],
    SHADOW_DEMON_2: ["Ravenous Shadow Demon", "", "A shadow demon that gorged itself on souls and grew. Stronger and hungrier, it never stops chasing those who try to flee."],
    MIMIC: ["Mimic", "", "A monster disguised as an ancient treasure chest. It waits patiently for greedy adventurers to touch its lock before baring its fangs."],
    SKELETON: ["Skeleton", "", "Bones of forgotten soldiers, raised by the magic leaking from the seals. Frail and mindless, they advance in packs and without fear."],
    SKELETON_WARRIOR: ["Skeleton Warrior", "", "Remains of guards who still remember the sword. They raise the blade before striking, so those who step back in time walk away unharmed."],
    SKELETON_ARCHER: ["Skeleton Archer", "", "Keeps its distance and looses arrows of bone. Closing the gap is the best defence against it."],
    SKELETON_MAGE: ["Skeleton Mage", "", "A sorcerer's apprentice who never stopped studying, not even after death. It casts arcane orbs from afar and flees from close combat."],
    NECRO_SHADE: ["Summoned Shade", "", "A shadow torn from a soul and bound to whoever called it. Fast and tireless, it fades when its master falls."],
    GHOST: ["Ghost", "", "An echo of someone who died leaving something unfinished. It passes through walls and draws near without a sound."],
    DEMON: ["Demon", "", "A creature of the Abyss that slipped through the cracks in the seals. Tough and heavy-handed, it does not back away from wounds."],
    DEMON_CASTER: ["Demon Caster", "", "A demon that learned to shape the fire of the Abyss. It alternates blasts on the ground with projectiles, so keep moving."],
    GOBLIN: ["Goblin", "", "Small, greedy and very fast. It creeps along with a rusty short sword; harmless alone, in a pack it surrounds the careless traveller."],
    GOBLIN_ARCHER: ["Goblin Slinger", "", "A cowardly hunter that whirls its sling and throws stones from behind its companions. It has little health: take it down first."],
    GOBLIN_ASSASSIN: ["Elite Goblin", "", "The goblin elite: a dark-skinned spearman with quick steps and sure thrusts. It lunges by surprise and falls back."],
    ORC_WARRIOR: ["Orc Warrior", "", "A tall, scarred orc veteran who fights with a chain whip. It winds up wide blows that cut through everything ahead."],
    ORC_BRUTE: ["Stone Golem", "", "Rock brought to life by the runes of the ruins. Slow, but every blow crushes whoever stands nearby."],
    TROLL: ["Troll", "", "Hunchbacked, covered in warts and moss, it lives in the damp caves of the deep woods. It drags a tree trunk as a club, takes a lot of punishment and will not be pushed around."],
    CYCLOPS: ["Cyclops", "", "A one-eyed colossus that guards the isles. It strikes the ground hard enough to send out a shockwave."],
    DRAGON_WYRMLING: ["Young Dragon", "", "A dragon hatchling, still small but already dangerous. It bites up close and breathes fire in a straight line."],
    DRAGON_WYRMLING_FROST: ["Young Frost Dragon", "", "An ice dragon hatchling with pale scales and white wings. Curious and quick, it breathes a cone of frost that freezes those who come close."],
    DRAGON_WYRMLING_SHADOW: ["Young Shadow Dragon", "", "A hatchling corrupted by the darkness of defiled shrines. Its shadow breath is magical and passes through armour."],
    DRAGON_DRAKE: ["Wrathful Drake", "", "A dragon with crimson scales and ember-coloured wings, larger and angrier than the hatchlings. It mixes claws and bites with a devastating breath of fire."],
    HARPY: ["Harpy", "", "A bird-woman of the heights. She flies fast, attacks from afar and dives when her prey looks away."],
    MB_ASH_SPIRIT: ["Ash Spirit", "", "A bodiless fire spirit born from the volcano's ashes. It drifts swiftly, hurling burning sparks and choking smoke."],
    MB_BASALT_COLOSSUS: ["Basalt Colossus", "", "A giant carved from hardened volcanic rock. Its steps shake the ground and its blows set off deadly quakes."],
    MB_CINDER_STALKER: ["Cinder Stalker", "", "A nimble predator of the lava fissures. It slips through the heat to tear intruders apart with claws of pure ember."],
    MB_CRYSTAL_SAGE: ["Crystal Sage", "", "A mystic wrapped in crystals of pressurised magma. It conjures sharp spears of crystallised fire and eruptions from below."],
    MB_MAGMA_BRUTE: ["Magma Brute", "", "A hulking warrior forged in the heart of the magma. It attacks in blind fury, with blows that blow the ground apart."],
    MB_METEORO: ["Meteor Beast", "", "A furious creature with a glowing shell of star rock. It charges at speed, setting off projectiles and explosions along the way."],
    DRAGON_PRIEST: ["Dragon Priest", "", "A priest masked with a dragon's skull, in the service of the Ancient Dragon. He strengthens nearby allies, so bring him down before the troop."],
    DRAGON_KNIGHT: ["Dragon Knight", "", "A red brute sworn to the dragons, with a skull for a helm and a log club on his shoulder. He mixes quick blows with crushing ones."],
    ICE_SKELETON: ["Ice Skeleton", "", "A skeletal warrior in frost-covered armour, preserved in the Citadel's eternal ice. Tougher and stronger than those of the catacombs."],
    FROST_GOBLIN: ["Frost Goblin", "", "A goblin of the frozen mountains, stronger and more stubborn than its forest cousins."],
    FROST_GOBLIN_ARCHER: ["Frost Goblin Slinger", "", "It slings stones of ice from the top of the cliffs. It keeps its distance, hides in the blizzard, and its shots slow the target down."],
    FROST_WOLF: ["Glacial Bear", "", "A huge bear with blue-white fur and spikes of ice growing along its back. It walks slowly through the snow, but once it bites it does not let go."],
    YETI: ["Yeti", "", "The shaggy giant of the glaciers. Long arms, sharp fangs and a roar that brings the snow down the slopes; it pounds the ground with both fists."],
    ICE_ELEMENTAL: ["Crystal Golem", "", "Living crystal that guards the frozen halls. It fires shards and makes the ice around it explode."],
    FROST_DEMON: ["Ice Brute", "", "A brute the size of a door, with ram's horns, a beard of icicles and ice armour that grows from its own skin. Every punch shatters the ice."],
    NECRO_SERVANT: ["Raised Servant", "", "A corpse raised by the necromancers of the Dead Forest. Fast, and with no will of its own."],
    SKELETON_LEGIONARY: ["Skeletal Legionary", "", "A soldier of an ancient legion the Abyss set on its feet again. It still marches in formation, with gladius and shield, and protects its line."],
    SKELETON_SPEARMAN: ["Skeletal Spearman", "", "It keeps exactly one spear's length away. It advances with long thrusts and prefers to strike from behind the shield line."],
    SKELETON_SHARPSHOOTER: ["Skeletal Sharpshooter", "", "An archer of bone who never blinked, in life or in death. It stays far from the fray and shoots true; take it down first."],
    PYRO_CULTIST: ["Pyromancer Cultist", "", "A follower of the fire cult who believes the flames of the Abyss purify. He throws fireballs from afar and flees when the enemy gets close."],
    PYRO_ZEALOT: ["Pyromancer Zealot", "", "The most devoted fanatic of the fire cult. He joins the fight covered in embers and leaves the ground burning where he steps."],
    PYRO_ASHBLADE: ["Ashblade", "", "A swordsman of the fire cult who tempers his blade in the ashes of sacrifices. He attacks up close with quick, burning cuts."],
    MANTICORE: ["Manticore", "", "A desert beast with a lion's body, leather wings and a scorpion's tail. It leaps on its prey and poisons it with its sting."],
    REVIVED_STATUE: ["Awakened Statue", "", "A stone statue of the desert temple that began to move again. Slow, but almost impossible to break; every blow makes the ground tremble."],
    SPY_EYE_PALE: ["Pale Spy Eye", "", "One of the Observer's eyes. It appears without warning to watch the heroes and flees if it is not brought down in time, taking what it saw to its lord."],
    SPY_EYE_CRIMSON: ["Crimson Spy Eye", "", "A spy eye as red as blood, tougher than the pale one. They say that what it sees, the Observer feels."],
    SPY_EYE_VOID: ["Void Spy Eye", "", "The rarest and strongest of the spy eyes, dark as the void between the stars. Few heroes managed to close it before it fled."],
    GOBLIN_AMA: ["Jungle Goblin", "", "A goblin of the Amazon Depths. It wears a macaw-feather headdress and red and black body paint, and hunts in packs with stone-tipped spears."],
    GOBLIN_ARCHER_AMA: ["Jungle Blowgunner", "", "It shoots darts with a long blowgun, hidden among the leaves. By the time you hear the breath, the dart has already landed."],
    GOBLIN_ASSASSIN_AMA: ["Jungle Stalker", "", "Painted black from head to toe, it melts into the shadows of the jungle. It attacks like a jaguar, with two knives of bone."],
    TROLL_AMA: ["Jungle Troll", "", "The troll of the Amazon's dark waters, adorned with feathers and paint. It drags a hardwood war club that cracks the ground."],
    ORC_WARRIOR_AMA: ["Jungle Orc Warrior", "", "An orc warrior of the jungle, with a feather headdress, a shield of woven fibre and a carved war club. He defends his land tooth and nail."],
    HUNTER_HOUND_AMA: ["Jungle Hunting Hound", "", "A hunting dog of the jungle villages, painted black and wearing a collar of seeds and feathers. It smells the intruder from afar and does not let go."],
    BONE_GOLEM: ["Bone Golem", "", "A giant built from the bones of many dead, held together by necromancy. Slow and heavy, it crushes whoever is within reach."],
    KAPPA: ["Corrupted Kappa", "", "A spirit of the Kagoshima canals. In peaceful times it traded fish for cucumbers with the children. The Tengu's wind boiled the water in the dish on its head, and its good manners went with it."],
    KARASU: ["Karasu, the Crow Soldier", "", "A black-feathered soldier who serves Lord Tengu. He dives blade first and climbs away before you can answer. When one falls, the others cry his name all night long."],
    SAQUEADOR: ["Raven Raider", "", "A clan of the isles, grandsons of those who once burned Aelric's village. They row by night and strike together, one axe covering the other. They traded courage for a promise nobody quite explained to them."],
    PAREDE_ESCUDO: ["Shield Wall", "", "Walks slowly and never looks back. From the front, the round shield takes almost anything; from the side, he is just a tired man. Attack head-on and you are fighting the wood."],
    ARQUEIRO_FOGO: ["Fire Archer", "", "Dips his arrowheads in tar and picks roofs, tents and people standing still, in that order. The ground keeps burning after he misses."],
    FURIA_CORVO: ["Raven Fury", "", "The more he is hit, the faster he gets. The others make room when he starts to laugh. If you mean to bring him down, do it in one go."],
    SOMBRA_CANAL: ["Canal Shade", "", "Water that learned to walk in the dark. Outside the light it drags people in; near a lamp it boils and falls apart."],
    GUARDA_ARGILA: ["Clay Guard", "", "Terracotta in blue armor. The shield takes almost anything, but hot clay cracks: one spell heats it, the next one breaks it."],
    HOMEM_ESCORPIAO: ["Scorpion Man", "", "Guards the doors the sun goes through. Shoots from afar and stings up close. A mirror sends his arrows back."],
    LAMASSU_PARTIDO: ["Broken Lamassu", "", "It protected a city that no longer exists and still charges whoever enters. It never learned to go around pillars."],
    GALLA: ["Galla, the Collector", "", "Irkal's debt collectors. They don't drink, don't eat and don't take promises. The light of a named lamp weakens them."],
    AMMIT: ["Ammit", "The Devourer of Hearts", "Crocodile's head, lion's front and hippopotamus's back. She waits at the foot of the scale and eats the heart of whoever outweighs a feather. She isn't evil: the scale decides."],
    HRAFN: ["Jarl Hrafn", "The Iron Raven", "Jarl of the isles, father of three children who still breathe. He dislikes the voice that hired him, but he dislikes burying small ones even more. Those who break his shield learn he was carrying two axes from the start."],
    MECH_SKULL: ["Mechanical Skull", "", "A riveted iron skull with a furnace where the brain should be. The clockmakers of Industrial City built them to watch the streets at night; when the Golem awoke, they began to obey it. They hover on a jet of fire, shoot the furnace through the mouth and bite whoever gets close."],
    LAVA_GOLEM_ELITE: ["Lava Golem", "", "A heart of magma that rose from the depths of the Ash Volcano. It walks slowly, but every blow cracks the ground and scatters embers. Only the best-prepared adventurers should face it."],
    SATYR_SISTER_1: ["Kallisto, the Spear of Thorns", "Satyr Sister of Wild Fury", "The more impetuous of the satyr sisters. She leads fierce charges with a spear carved from living thorns and lunges with brutal force."],
    SATYR_SISTER_2: ["Thalia, the Horn of Shadows", "Satyr Sister of the Dark Storm", "The nimble guardian of the dark woods. She channels storm winds and conjures shadow shockwaves while she flanks in step with her sister."],
    ANUBIS: ["Anubis", "Lord of the Forgotten Desert", "The jackal-headed lord of the dead, guardian of the Forgotten Pyramid. He weighs the soul of all who enter the desert and lets no one leave with what belongs to the sand. He swings his golden staff in heavy blows and charges without warning when the light in his eyes ignites."],
    ABYSS_GUARDIAN: ["Minotaur of the Abyss", "", "Guardian of the seal of the Catacombs, chained there since the fall of the King. He charges with his head low and shakes the ground with every blow."],
    ANCIENT_COLOSSUS: ["Gorgon of the Ruins", "", "Mistress of the Ancient Ruins. Her gaze turns the curious to stone, and the rubble she tears from the temple falls like rain."],
    FROST_WARDEN: ["Ice Golem", "Guardian of the Eternal Winter", "A sentinel of ice that has watched over the Glacial Citadel for centuries. It hurls shards and advances like an avalanche."],
    DRAGON_ANCIENT: ["Ancient Dragon", "Lord of the Ashes", "The last of the great dragons, asleep beneath the Fortress. He rules the sky and the fire; when enraged, he makes meteors rain."],
    ANHANGA: ["Anhangá", "Protector of the Forest Souls", "The protective spirit of the jungle, with eyes of fire. It punishes those who hunt without respect and calls the ghosts of the forest to fight at its side."],
    BOIUNA: ["Boiúna", "The Great River Serpent", "The Great Serpent of the river legends: black and green scales, yellow eyes that glow in the dark water. It sleeps on the riverbed and guards the waters of the jungle. When the river was poisoned, its fury brought the flood that drowned the Jungle Village. It strikes fast, slithers forward, raises waves and spits jets of water."],
    WILD_ENT: ["Forest Gorgon", "Lady of the Isles", "The gorgon who rules the Isles. Serpents instead of hair, and the patience of a predator."],
    CAIPORA: ["Caipora", "The Guardian the Eye Took", "Guardian of beasts and trees. She whistles to confuse those who hunt without respect and lets pass those who ask leave. She was the first to look back at the Eye that appeared in the Grandmother Tree, and for a long time nobody knew."],
    RIVER_TENGU: ["Lord Tengu", "Guardian of Kagoshima", "A raven spirit that commands the winds of the mountain. He guarded Kagoshima for three hundred years and also appears to those who go too deep in Endless Mode."],
    FOX_WITCH: ["Necromancer Queen", "Lady of the Dark Forest", "Mistress of the Dead Forest. She raises the shades of the dead to fight for her and never battles alone."],
    CERBERUS_ROT: ["Cerberus of Rot", "The Hound that Opens the Gates of the Dead", "The three-headed hound that guarded the door between the living and the dead, until it rotted along with it. Now it opens the graves of the Crypt Forest instead of watching them. It charges in a straight line, and the blow of its paws spreads poison on the ground."],
    WITCH_CRONE: ["Grave Witch", "The Crone of the Cabin", "The kindly old woman of the cabin, who sells a sweet fruit and insists you eat it right away. Every broken seal collects the price of that bite. When the lie is over, she drops her cane and fights with what she kept in the graves."],
    PALE_DRAGON: ["Pale Dragon", "The Nightmare of the Ashes", "Born inside the mountain: grey basalt scales cracked by veins of living lava. He flies over the caldera, spits fireballs and rips the ground with flaming dives; when enraged, he makes meteors rain."],
    CASTLE_LORD: ["The Observer", "The Eye of Valdrak", "The presence that took the King's body and the throne of Valdrak. It sees everything, and turns the castle's own halls against whoever enters."],
    CTHULHU: ["Cthulhu", "The Dream that Waits in the Abyss", "The dream that waits in the abyss. When the tide rose, he rose with it. His tentacles sweep the whole arena and his gaze shakes the ground; no one who saw him wake came back the same."],
    SEREIA_A: ["Ligeia", "Siren of the Abyss", "The elder of the Sirens of the Depths. She rose from the rift that opened in the Sea Raven, and it is she who keeps it open. She rends with her claws and enchants with her song: those who stop to listen never fight again."],
    SEREIA_B: ["Parthenope", "Crimson Siren", "The crimson sister. Faster and crueller than Ligeia, she circles the prey while her sister sings. When one of the two falls, the other flies into a rage."],
    GASPAR_CORVO: ["Gaspar the Crow", "The Unfinished Contract", "He was a mercenary beside Farias, the Iron-Hand. Left behind in a descent that went wrong, he waited at the Frozen Lake for a partner who never came back. He fights with the first sword Rafael the blacksmith ever forged, and only gives it back to whoever takes it from his hand."],
    ESPIRITO_LAMINA: ["Spirit of the Blade", "The Hunger", "The hunger that lives inside the Hungry Blade. It grows with every death, whispers in its bearer's ear and, once full, takes shape. Mastering it leaves all its strength to the hero; letting the Guardian purify it keeps only a little."],
    FRANKY: ["Franky", "The Stitched Creature", "A scientist who did not know when to stop. Franky stitched himself and his servants together with whatever the mansion gave him, and now drags his torn coat around the laboratory. He strikes up close, shakes the floor with a stomp and, once wounded, grows even angrier."],
    IRON_GOLEM: ["Iron Golem", "The Lord of the Rift", "The Lord of the Rift: a colossus of iron and gears that took the furnaces of Industrial City for itself. It crushes with its fists and raises waves of cracked ground."],
    MAGMA_TITAN: ["Magma Titan", "The Heart of the Volcano", "A titan of molten rock that rises from the bottom of the caldera. Every step cracks the ground, and when it is enraged, fire rains all around."],
    BEHOLDER: ["The Abyssal Beholder", "The Eye of the Dark Depths", "A floating cosmic aberration with an enormous central eye that fires disintegrating beams of dark energy."],
    CERBERUS: ["Infernal Cerberus", "The Three-Headed Guardian", "The three-headed beast of the underworld. Extremely fast and fierce, it charges without mercy, tearing the ground with its burning claws."],
    REAPER: ["Death Reaper", "", "No one called him, and he is never late. The Reaper walks the endless depths after those who should have stopped descending long ago. His scythe reaches farther than it seems."],
    DG_ESMERALDA: ["Emerald Wyvern", "The Green Flame", "A long-necked wyvern with jade-coloured scales. Its fire is green and water does not put it out; they say it is burning poison. It attacks from above, fast, and is gone before the counterattack."],
    DG_ABISSAL: ["Abyssal Wyvern", "The Flame of the Void", "The dark sister of the Emerald Wyvern, raised at the bottom of the abyss where no light reaches. It spits a violet flame that seems to swallow the air around it."],
    DG_SAFIRA: ["Sapphire Dragon", "The Blue Fire of Storms", "A huge dragon with scales as blue as the sky before a storm. Its fire is blue and looks cold, but it burns like any other."],
    DG_DOURADO: ["Golden Dragon", "The Living Treasure", "Covered in scales that shine like coins, it guards the forgotten treasures of the depths. Whoever defeats it leaves with full pockets, if they leave at all."],
    GUARDIAN_FALLEN: ["Elyndra, Devourer of Seals", "The Guardian Transformed", "The Guardian herself, consumed by the seals she swore to protect. Centuries of waiting turned to hunger. Defeated, she returned to human form and begged for her life."]
  };
  const ATK = { MELEE_SLASH: "Slash", MELEE: "Melee strike", PROJECTILE: "Ranged shot", AREA_BLAST: "Area blast", HEAVY_SMASH: "Heavy smash", FIRE_BREATH: "Fire breath", BUFF_ALLIES: "Strengthens allies", SLAM: "Ground slam",
    CHARGE: "Charge", SHOCKWAVE: "Shockwave", ROCKS: "Falling rocks", BITE: "Bite", CLAW: "Claw", TAIL_SWEEP: "Tail sweep", ROAR: "Roar", FIRE_METEOR: "Meteor shower", FLYOVER: "Low flight", ICE_SHARDS: "Ice shards",
    FIREBALL_VOLLEY: "Fireball volley", SKY_STRAFE: "Flaming dive", GROUND_SHATTER: "Shattered ground", METEOR: "Meteors", SUMMON: "Summoning", FRONTAL_CONE: "Cone strike", SHOCK_WAVE: "Shockwave", MOUTH_LASER: "Mouth laser", RAY: "Disintegration ray", SWIPE: "Scythe sweep" };
  Object.assign(__BK_ATK, { MELEE: "Golpe de perto", RAY: "Raio desintegrador", SWIPE: "Golpe de foice" });
  const ONDE = { "Floresta da Cripta": "Crypt Forest", "Mansão Abandonada": "Abandoned Mansion", "Profundezas Amazônicas": "Amazon Depths", "Deserto Esquecido": "Forgotten Desert", "Vulcão de Cinzas": "Ash Volcano",
    "Floresta de Eldervale": "Eldervale Forest", "Ilhas": "The Isles", "Fortaleza dos Dragões": "Dragon Fortress", "Cidadela Glacial": "Glacial Citadel", "Ruínas Antigas": "Ancient Ruins", "Castelo de Valdrak": "Valdrak Castle", "Floresta Morta": "Dead Forest", "Catacumbas": "Catacombs",
    "Encontrado disfarçado em baús na Campanha (25%) e Modo Infinito (55%)": "Disguised as a chest in the Campaign (25%) and Endless Mode (55%)", "Profundezas do Modo Infinito": "Depths of Endless Mode",
    "Vulcão de Cinzas (Caldeira) & Andares Finais do Modo Infinito": "Ash Volcano (Caldera) & final floors of Endless Mode", "Invocada pela Rainha Necromante": "Summoned by the Necromancer Queen", "Invocado pela Rainha Necromante": "Summoned by the Necromancer Queen",
    "Invocado pelo Anhangá": "Summoned by Anhangá", "Castelo de Valdrak — o confronto final": "Valdrak Castle: the final confrontation", "Corvo do Mar — missão do Capitão Scarps": "Sea Raven: Captain Scarps's quest",
    "Kagoshima — canais e cais": "Kagoshima: canals and quays", "Kagoshima — telhados e monte": "Kagoshima: rooftops and hill", "Kagoshima — Domínio do Tengu": "Kagoshima: the Tengu's Domain", "Dunmere — praia, muralha e pátio": "Dunmere: beach, wall and courtyard", "Dunmere — diante do Último Portão": "Dunmere: before the Last Gate", "O Lado Oculto da Floresta — Domínio da Caipora": "The Hidden Side of the Forest: the Caipora's Domain",
    "A Maré — fim do mapa dos rios": "The Tide: end of the river map", "Modo Infinito — Vulcão": "Endless Mode: Volcano", "Industrial City — Grande Fundição": "Industrial City: Great Foundry", "Mansão Abandonada — Laboratório do Franky": "Abandoned Mansion: Franky's Laboratory",
    "Missão O Cérbero da Podridão": "Quest: Cerberus of Rot", "Cabana da Bruxa — missão A Velha da Cabana": "Witch's Cabin: quest The Crone of the Cabin", "Cidadela Glacial, Lago Congelado — missão A Primeira Espada": "Glacial Citadel, Frozen Lake: quest The First Sword",
    "Coração da Floresta — missão A Lâmina Faminta": "Heart of the Forest: quest The Hungry Blade", "Andares do Modo Infinito (luta em dupla com Thalia)": "Endless Mode floors (fights alongside Thalia)", "Andares do Modo Infinito (luta em dupla com Kallisto)": "Endless Mode floors (fights alongside Kallisto)" };
  const LPT = {}, APT = {}, SPT = { ...__BK_SIZE }, SEN = { small: "Small", medium: "Medium", large: "Large", huge: "Huge" };
  const lingua = () => {   // descrição, golpes e porte no idioma do momento (os textos em português ficam guardados)
    const en = EN();
    for (const k in __BK_LORE) { LPT[k] ??= __BK_LORE[k]; __BK_LORE[k] = en && BE[k] ? BE[k][2] : LPT[k] }
    for (const k in __BK_ATK) { APT[k] ??= __BK_ATK[k]; __BK_ATK[k] = en && ATK[k] ? ATK[k] : APT[k] }
    for (const k in SPT) __BK_SIZE[k] = en ? SEN[k] : SPT[k];
  };
  window.__bkFaltaEN = () => [...Object.keys(ee), ...__BK_BOSSES].filter(k => !__BK_HIDE.has(k) && __BK_LORE[k] && !BE[k]);   // usado nos testes

  const E0 = __bkEntries;
  __bkEntries = function () {
    try { __clDefs() } catch (e) {} try { window.__golemElite?.() } catch (e) {}
    lingua();
    const out = E0.apply(this, arguments), en = EN();
    for (const e of out) {
      if (e.k === "WITCH_CRONE") e.d = { ...e.d, texture: "velha", anims: { idle: { frames: [0, 1, 2, 3, 4, 5, 6, 7], frameRate: 6 } } };   // no livro, a senhora como ela aparece na porta da cabana
      if (e.k === "GASPAR_CORVO") e.d = { ...e.d, anims: { idle: { frames: [0, 1, 2, 3, 4, 5, 6, 7], frameRate: 7 } } };
      if (e.k === "RIVER_TENGU") e.d = { ...e.d, subtitle: "Guardião de Kagoshima" };
      e.where = (e.where || []).filter(Boolean);
      if (e.k === "REAPER" || /^DG_/.test(e.k)) { e.deep = null; e.where = ["Profundezas do Modo Infinito"] }
      if (!en) continue;
      e.where = e.where.map(w => ONDE[w] ?? w);
      if (e.locked || !BE[e.k]) continue;
      e.d = { ...e.d, name: BE[e.k][0], ...(BE[e.k][1] ? { subtitle: BE[e.k][1] } : {}) };
    }
    return out;
  };
  /* folhas dos chefes de missão, carregadas antes de o livro abrir */
  const BO = __bestiaryOpen;
  __bestiaryOpen = function (from) {
    const S = from?.load ? from : from?.scene?.load ? from.scene : null, args = arguments, self = this;
    const falta = S ? [["velha", 48, 68], ["gaspar", 128, 128]].filter(([k]) => !S.textures.exists(k)) : [];
    if (!falta.length) return BO.apply(self, args);
    for (const [k, w, h] of falta) S.load.spritesheet(k, `assets/pixel-art/npc/${k}.png`, { frameWidth: w, frameHeight: h });
    let ok = 0; const vai = () => { if (ok) return; ok = 1; BO.apply(self, args) };
    S.load.once("complete", vai); S.load.isLoading() || S.load.start();
  };
  /* o Cérbero da Podridão e o Espírito da Lâmina usam a folha de outro chefe com a cor deles */
  const COR = { CERBERUS_ROT: 0x9fe06a, ESPIRITO_LAMINA: 0xc060ff }, PL = __BookScene.prototype.pageEntryL;
  __BookScene.prototype.pageEntryL = function (e) {
    const r = PL.apply(this, arguments);
    if (COR[e?.k]) for (const o of this.L.list) o.type === "Sprite" && o.setTint(COR[e.k]);
    return r;
  };

  /* ───────────────────────────── CÓDICE: REGIÕES ───────────────────────────── */
  const pt2 = (o, k, v) => Object.defineProperty(o, k, { get: () => T2(v), configurable: !0, enumerable: !0 });
  const B = id => __CODEX_BIOMES.find(b => b.id === id);
  const muda = (id, m) => { const b = B(id); if (b) for (const k in m) pt2(b, k, m[k]) };
  /* as regiões antigas falavam de inimigos e chefes que o jogo não tem mais */
  muda("forest", { title: ["O Manto das Raízes Ancestrais", "The Mantle of Ancestral Roots"], threat: ["Goblins, Orcs, Trolls e Harpias", "Goblins, Orcs, Trolls and Harpies"], boss: ["Nenhuma: a Guardiã vigia o Coração da Floresta", "None: the Guardian watches over the Heart of the Forest"],
    tip: ["Todos os portais partem do Coração da Floresta. Fale com a Guardiã a cada cristal, passe pela forja do Refúgio antes de descer e siga a trilha atrás da estátua quando quiser descansar.", "Every portal starts at the Heart of the Forest. Talk to the Guardian after each crystal, visit the Refuge forge before you descend, and take the trail behind the statue when you want to rest."] });
  muda("castle", { title: ["A Festa Interrompida", "The Interrupted Feast"], threat: ["Esqueletos, Fantasmas, Goblins de Elite, Orcs, Golens de Pedra e Demônios Conjuradores", "Skeletons, Ghosts, Elite Goblins, Orcs, Stone Golems and Demon Casters"], boss: ["O Observador", "The Observer"], danger: ["★★★★★", "★★★★★"],
    chronicle: ["Era noite de festa quando o Rei Valdrak abriu a porta que não devia. As mesas ainda estão postas, as lanternas ainda balançam, e um olho enorme se abriu acima do portão da torre. O que hoje se senta no trono usa o corpo do Rei, mas não é ele.", "It was a night of feasting when King Valdrak opened the door he should not have. The tables are still set, the lanterns still sway, and a huge eye opened above the tower gate. What sits on the throne today wears the King's body, but it is not him."],
    tip: ["O castelo só se abre com todos os cristais. Leve poções e equipamento consertado: do Pátio de Armas ao trono, o Observador vê cada passo.", "The castle only opens with every crystal. Bring potions and mended gear: from the Courtyard of Arms to the throne, the Observer sees every step."] });
  muda("catacombs", { title: ["O Mausoléu dos Primeiros Paladinos", "The Mausoleum of the First Paladins"], threat: ["Esqueletos e Legionários, Fantasmas, Demônios e Dragões Jovens Sombrios", "Skeletons and Legionaries, Ghosts, Demons and Young Shadow Dragons"], boss: ["Minotauro do Abismo", "Minotaur of the Abyss"] });
  muda("ruins", { title: ["O Pátio das Eras Esquecidas", "The Courtyard of Forgotten Ages"], threat: ["Árvores Amaldiçoadas, Goblins, Orcs, Trolls, Ciclopes e o Culto do Fogo", "Cursed Trees, Goblins, Orcs, Trolls, Cyclopes and the Fire Cult"], boss: ["Górgona das Ruínas", "Gorgon of the Ruins"],
    tip: ["Quando a Górgona prepara o olhar, saia da frente dela. E cuidado com o bosque doente: as mudas amaldiçoadas cercam quem fica parado.", "When the Gorgon readies her gaze, get out of her way. And mind the sick grove: cursed saplings surround anyone who stands still."] });
  muda("temple", { title: ["A Pirâmide Esquecida", "The Forgotten Pyramid"], threat: ["Legião Esquelética, Mantícoras, Estátuas Despertas e Cultistas Piromantes", "Skeletal Legion, Manticores, Awakened Statues and Pyromancer Cultists"], boss: ["Anúbis", "Anubis"],
    chronicle: ["Uma pirâmide inteira engolida pela areia, com as portas voltadas para dentro. Os antigos a construíram para guardar os mortos do deserto, e deixaram o senhor deles de vigia. Desde que o selo rachou, Anúbis pesa também a alma dos vivos.", "A whole pyramid swallowed by the sand, its doors facing inward. The ancients built it to keep the dead of the desert and left their lord on watch. Since the seal cracked, Anubis weighs the souls of the living too."],
    secrets: ["As estátuas do caminho nem sempre são estátuas. As que têm os olhos acesos já acordaram; as outras ainda estão decidindo.", "The statues along the way are not always statues. The ones with glowing eyes have already awakened; the others are still making up their minds."],
    tip: ["Quando os olhos de Anúbis se acendem, ele investe em linha reta: saia para o lado e bata nas costas dele.", "When Anubis's eyes light up, he charges in a straight line: step aside and strike his back."] });
  muda("glacial", { title: ["O Sepulcro do Gelo Eterno", "The Tomb of Eternal Ice"], threat: ["Goblins do Gelo, Ursos Glaciais, Yetis, Golens de Cristal e Brutos de Gelo", "Frost Goblins, Glacial Bears, Yetis, Crystal Golems and Ice Brutes"], boss: ["Golem de Gelo", "Ice Golem"] });
  muda("vulcao", { title: ["A Caldeira do Dragão Pálido", "The Pale Dragon's Caldera"], threat: ["Brutos de Magma, Espíritos das Cinzas, Perseguidores de Brasas, Sábios dos Cristais e o Golem de Lava", "Magma Brutes, Ash Spirits, Cinder Stalkers, Crystal Sages and the Lava Golem"], boss: ["Dragão Pálido", "Pale Dragon"],
    chronicle: ["A montanha nunca dorme: respira cinza e sangra magma. Foi dentro dela que o Dragão Pálido nasceu, com escamas de basalto rachadas por veias de lava. Ele sobrevoa a caldeira e trata tudo o que é vivo como lenha.", "The mountain never sleeps: it breathes ash and bleeds magma. Inside it the Pale Dragon was born, with basalt scales cracked by veins of lava. He flies over the caldera and treats every living thing as firewood."],
    tip: ["O Dragão Pálido luta do alto. Fique longe da linha do rasante, deixe as bolas de fogo caírem e ataque quando ele pousar.", "The Pale Dragon fights from above. Stay out of the path of his dive, let the fireballs land and attack when he touches down."] });
  muda("fortress", { title: ["O Covil do Dragão Ancião", "The Lair of the Ancient Dragon"], threat: ["Cavaleiros e Sacerdotes Dracônicos, Dragões Jovens, Orcs e criaturas de magma", "Dragon Knights and Priests, Young Dragons, Orcs and magma creatures"], boss: ["Dragão Ancião", "Ancient Dragon"],
    secrets: ["As celas ainda têm um carcereiro. Durgan ficou com as chaves quando todos fugiram, e a corrente que prendia o Ancião passa pelas mãos dele.", "The cells still have a jailer. Durgan kept the keys when everyone fled, and the chain that held the Ancient one runs through his hands."] });
  muda("bosque", { title: ["A Mata do Anhangá e da Boiúna", "The Jungle of Anhangá and Boiúna"], threat: ["Goblins, Orcs e Trolls da Mata, Cães de Caça", "Jungle Goblins, Orcs and Trolls, Hunting Hounds"], boss: ["Anhangá e Boiúna", "Anhangá and Boiúna"],
    chronicle: ["Mata fechada, igapó e uma aldeia que a cheia engoliu. Dois espíritos antigos cuidam daqui: Anhangá, que protege a caça, e Boiúna, a Cobra Grande, que guarda as águas. Quando envenenaram o rio, os dois deixaram de distinguir o invasor de quem veio ajudar.", "Dense jungle, flooded forest and a village the flood swallowed. Two ancient spirits care for this place: Anhangá, who protects the game, and Boiúna, the Great Serpent, who guards the waters. When the river was poisoned, both stopped telling the invader from those who came to help."],
    secrets: ["A Aldeia da Mata ficou debaixo d'água na cheia. Quem segue a trilha até lá encontra o que os moradores não tiveram tempo de levar, e a dona do rio.", "The Jungle Village went underwater in the flood. Those who follow the trail there find what the villagers had no time to take, and the river's mistress."],
    tip: ["Anhangá chama fantasmas: derrube-os antes que cerquem você. Contra a Boiúna, fique de lado para o bote e longe dos jatos de água.", "Anhangá calls ghosts: bring them down before they surround you. Against Boiúna, stay to the side of her strike and away from the water jets."] });
  muda("rio", { title: ["As Correntes Transparentes dos Mundos", "The Clear Currents of the Worlds"], threat: ["Ciclopes, Harpias, Goblins, Orcs e o Culto do Fogo", "Cyclopes, Harpies, Goblins, Orcs and the Fire Cult"], boss: ["Górgona da Floresta", "Forest Gorgon"],
    tip: ["Use as pontes para enfrentar um inimigo de cada vez. E, depois de pegar o cristal da Górgona, prepare-se: aqui o caminho de volta passa pela maré.", "Use the bridges to face one enemy at a time. And after taking the Gorgon's crystal, get ready: here the way back goes through the tide."] });
  muda("morta", { title: ["O Véu Fúnebre das Almas Perdidas", "The Funeral Veil of Lost Souls"], threat: ["Servos Erguidos, Fantasmas, Legião Esquelética e Demônios", "Raised Servants, Ghosts, Skeletal Legion and Demons"], boss: ["Rainha Necromante", "Necromancer Queen"],
    tip: ["As sombras da Rainha quase não sentem o aço, e o Golem de Ossos quase não sente a magia. Varie os golpes, ou vá direto nela.", "The Queen's shades barely feel steel, and the Bone Golem barely feels magic. Mix your attacks, or go straight for her."] });
  muda("cripta", { name: ["Floresta da Cripta", "Crypt Forest"], title: ["O Purgatório dos Esquecidos", "The Purgatory of the Forgotten"], climate: ["Névoa espessa, sepulturas violadas e terra gélida", "Thick fog, opened graves and frozen soil"], threat: ["Esqueletos de todo tipo e a Legião Esquelética", "Skeletons of every kind and the Skeletal Legion"], boss: ["Cérbero da Podridão", "Cerberus of Rot"],
    chronicle: ["O maior cemitério das redondezas, onde ninguém descansa. O Cérbero da Podridão guardava a porta entre vivos e mortos; hoje ele mesmo a mantém aberta, e cada cova devolve o que recebeu.", "The largest graveyard around, where no one rests. The Cerberus of Rot guarded the door between the living and the dead; today it keeps that door open itself, and every grave gives back what it was given."],
    secrets: ["No meio da névoa há uma cabana com a luz acesa. A senhora que mora lá é gentil, vende frutas e faz questão de ver você comer.", "In the middle of the fog there is a cabin with a light on. The lady who lives there is kind, sells fruit and insists on watching you eat."],
    tip: ["O Cérbero corre em linha reta. Espere a investida, saia para o lado e ataque enquanto ele se recupera. E pense duas vezes antes de aceitar fruta de estranhos.", "The Cerberus runs in a straight line. Wait for the charge, step aside and attack while it recovers. And think twice before taking fruit from strangers."] });
  muda("bruxa", { name: ["Cabana da Bruxa", "Witch's Cabin"], title: ["A Casa da Velha", "The Crone's House"], climate: ["Cheiro de ervas, névoa verde e uma janela acesa", "Smell of herbs, green mist and a lit window"], threat: ["Esqueletos invocados e maldições", "Summoned skeletons and curses"], boss: ["Bruxa das Sepulturas", "Grave Witch"],
    chronicle: ["Quem comeu a fruta descobre tarde demais: a cada selo rompido o corpo fica mais fraco. A Guardiã reconhece o veneno e leva o herói até a porta da casa onde tudo começou.", "Those who ate the fruit find out too late: with every broken seal the body grows weaker. The Guardian recognises the poison and takes the hero to the door of the house where it all began."],
    secrets: ["Quando a bruxa cai, o feitiço da fruta se desfaz por inteiro: vai embora o veneno, e também o que ela dava de bom.", "When the witch falls, the fruit's spell comes undone entirely: the poison leaves, and so does the good it gave."],
    tip: ["Não deixe os esqueletos se juntarem. Quando ela erguer a bengala, afaste-se: a onda de choque alcança longe.", "Don't let the skeletons gather. When she raises her cane, back away: the shockwave reaches far."] });

  /* regiões novas */
  const nova = (id, antes, o) => { if (B(id)) return; const b = { id, icon: "icon-crys-ruins", rooms: [], danger: o.danger }; for (const k in o) k !== "danger" && pt2(b, k, o[k]); const i = antes ? __CODEX_BIOMES.findIndex(q => q.id === antes) : -1; i < 0 ? __CODEX_BIOMES.push(b) : __CODEX_BIOMES.splice(i, 0, b) };
  nova("rio2", "morta", { danger: "★★★★★", name: ["A Maré", "The Tide"], title: ["O Olho da Tempestade", "The Eye of the Storm"], climate: ["Noite no meio do dia, chuva forte, raios e correnteza", "Night in the middle of the day, heavy rain, lightning and strong currents"], threat: ["Nada além da água. É isso que assusta", "Nothing but the water. That is what is frightening"], boss: ["Cthulhu", "Cthulhu"],
    chronicle: ["O cristal da Górgona segurava mais do que as Ilhas. Assim que alguém o tira do lugar, o céu escurece, a maré sobe e o portal de volta não se abre. Do outro lado das ilhotas, no centro da tempestade, algo que dormia acorda.", "The Gorgon's crystal held back more than the Isles. The moment someone takes it, the sky darkens, the tide rises and the portal home does not open. Beyond the islets, at the centre of the storm, something that was asleep wakes up."],
    secrets: ["Ele não fala. Quem jura ter ouvido palavras no rugido ouviu a própria cabeça.", "It does not speak. Those who swear they heard words in the roar heard their own heads."],
    tip: ["A correnteza empurra você para trás nas passagens estreitas: avance entre uma onda e outra. Na arena, olhe para o chão, porque os tentáculos avisam onde vão cair.", "The current pushes you back in the narrow passages: move between waves. In the arena, watch the ground, because the tentacles show where they will fall."] });
  nova("kagoshima", null, { danger: "★★★★☆", name: ["Kagoshima", "Kagoshima"], title: ["A Cidade Sob a Cinza de Sakurajima", "The City Beneath the Ash of Sakurajima"], climate: ["Entardecer morno, cinza no ar e lanternas de papel", "Warm dusk, ash in the air and paper lanterns"], threat: ["Kappas Corrompidos, Karasu, Fantasmas e Esqueletos", "Corrupted Kappas, Karasu, Ghosts and Skeletons"], boss: ["Senhor Tengu", "Lord Tengu"],
    chronicle: ["A terra natal de Akihiro e Hayato: canais, pontes, um mercado barulhento e um santuário no alto do monte. Durante trezentos anos um tengu guardou a cidade. Quando os portais falsos se abriram, o vento deles entrou nele, e o guardião passou a recolher para dentro da tempestade as pessoas que amava.", "The homeland of Akihiro and Hayato: canals, bridges, a noisy market and a shrine at the top of the hill. For three hundred years a tengu watched over the city. When the false portals opened, their wind got into him, and the guardian began to gather the people he loved into his storm."],
    secrets: ["Só o Samurai e o Arqueiro recebem a carta. O laço refeito acompanha quem venceu: +8% de dano pelo resto da campanha. E no canto do monte, atrás das árvores, um nicho ainda recebe arroz fresco.", "Only the Samurai and the Archer receive the letter. The renewed bond stays with the winner: +8% damage for the rest of the campaign. And in a corner of the hill, behind the trees, a small shrine still gets fresh rice."],
    tip: ["Converse com todo mundo: quase toda porta aberta esconde uma ajuda. Na luta final, quando o Tengu prender seu irmão no redemoinho, corra até ele e corte o vento. O golpe dos dois juntos vale a corrida.", "Talk to everyone: almost every open door hides some help. In the final fight, when the Tengu traps your brother in the whirlwind, run to him and cut the wind. The strike the two of you land together is worth the run."] });
  nova("mata", null, { danger: "★★★★☆", name: ["O Lado Oculto da Floresta", "The Hidden Side of the Forest"], title: ["Onde a Mata Fala Baixo", "Where the Jungle Speaks Softly"], climate: ["Calor úmido, cachoeiras, cinza quente e névoa roxa ao norte", "Humid heat, waterfalls, warm ash and purple mist to the north"], threat: ["Os mesmos goblins, trolls, orcs e cães da Floresta, chamados pelo assobio", "The same goblins, trolls, orcs and hounds of the Forest, called by the whistle"], boss: ["Caipora", "Caipora"],
    chronicle: ["Três aldeias pararam de responder ao tambor. Os moradores se levantaram no meio da refeição e foram embora, todos no mesmo passo. O Pajé atravessou o rio para chamar a neta, porque ali quem procura com os olhos não encontra nada.", "Three villages stopped answering the drum. The villagers rose in the middle of a meal and walked away, all in the same step. The Shaman crossed the river to call his granddaughter, because those who search there with their eyes find nothing."],
    secrets: ["Só a Araí recebe o chamado. As luzes verdes que aparecem perto dela marcam rastros, caminhos escondidos e pedras que lembram. Atrás da cachoeira há uma gruta com duas saídas, e as folhas do lago se juntam para quem sabe pedir.", "Only Araí receives the call. The green lights that appear near her mark tracks, hidden paths and stones that remember. Behind the waterfall there is a grotto with two exits, and the lily pads on the lake come together for those who know how to ask."],
    tip: ["Os moradores de olhos roxos não são inimigos: derrube o que os segura e cante para libertar. Contra a Caipora, quando os três olhos brotarem, cale todos: ela fica aberta por alguns segundos.", "The purple-eyed villagers are not enemies: bring down what holds them and sing to set them free. Against the Caipora, when the three eyes sprout, silence them all: she is left open for a few seconds."] });
  nova("dunmere", null, { danger: "★★★★★", name: ["Dunmere", "Dunmere"], title: ["O Último Portão de Valdrak", "The Last Gate of Valdrak"], climate: ["Vento frio do mar, urze molhada e névoa que sobe a colina à noite", "Cold sea wind, wet heather and a mist that climbs the hill at night"], threat: ["Corvos de Ferro: saqueadores, paredes de escudo, arqueiros de fogo e fúrias", "Iron Ravens: raiders, shield walls, fire archers and furies"], boss: ["Jarl Hrafn, o Corvo de Ferro", "Jarl Hrafn, the Iron Raven"],
    chronicle: ["Escócia, 1380. O castelo da família de Draven aprendeu a sobreviver trancado, com o povo do lado de fora. Quando os barcos longos chegaram à praia, sobrou uma pergunta que nenhum lorde quis responder: para que serve um portão que ninguém pode atravessar?", "Scotland, 1380. The castle of Draven's family learned to survive locked, with its people left outside. When the longships reached the beach, one question remained that no lord wanted to answer: what is a gate for, if no one may pass through it?"],
    secrets: ["Só o Guerreiro recebe a carta. As pedras da charneca guardam o nome de um menino, a cripta não tem lápide para quem ficou do lado de fora, e as runas da torre acendem quando reconhecem o sangue de Valdrak.", "Only the Warrior receives the letter. The stones on the moor keep a boy's name, the crypt has no tomb for those who stayed outside, and the runes in the tower light up when they know the blood of Valdrak."],
    tip: ["O que você faz pelo povo antes do cerco volta para você na muralha: lanças melhores, um sino que avisa, um aliado no pátio. No vão, não saia do círculo de runas. Contra o Jarl, quebre o escudo e guarde fôlego para os dois machados.", "What you do for the people before the siege comes back to you on the wall: better spears, a bell that warns you, an ally in the courtyard. In the gap, don't leave the rune circle. Against the Jarl, break the shield and save your breath for the two axes."] });
  nova("mansao", null, { danger: "★★★★☆", name: ["Mansão Abandonada", "Abandoned Mansion"], title: ["A Casa que Devora a Razão", "The House that Devours Reason"], climate: ["Tempestade sem fim, trovões abafados e velas acesas", "Endless storm, muffled thunder and burning candles"], threat: ["Fantasmas e Servos Erguidos", "Ghosts and Raised Servants"], boss: ["Franky", "Franky"],
    chronicle: ["O portal do Jardim Escondido leva a um casarão no meio da tempestade. O dono era um cientista que não aceitava perder ninguém. Do hall ao porão, a casa inteira virou o laboratório dele, e ele também.", "The portal in the Hidden Garden leads to a manor in the middle of a storm. Its owner was a scientist who could not accept losing anyone. From hall to cellar the whole house became his laboratory, and so did he."],
    secrets: ["Duas salas não aparecem em planta nenhuma: uma se abre pela biblioteca, a outra pelo guarda-roupa do quarto de hóspedes.", "Two rooms appear on no floor plan: one opens from the library, the other from the wardrobe in the guest room."],
    tip: ["Dentro de casa, os raios nas janelas mostram quem está no escuro. Franky fica mais furioso quando se fere: guarde uma poção para o fim.", "Inside, the lightning in the windows shows who is in the dark. Franky grows angrier when wounded: save a potion for the end."] });
  nova("dorf", null, { danger: "★★★★☆", name: ["Cavernas da Montanha Dorf", "Dorf Mountain Caves"], title: ["O Berço da Pedra Cobalto", "The Cradle of Cobalt Stone"], climate: ["Umidade fria, vinhas que brilham e ecos longos", "Cold damp, glowing vines and long echoes"], threat: ["Criaturas de todas as masmorras, que mudam a cada entrada", "Creatures from every dungeon, different on each visit"], boss: ["Chefes errantes que caçam quem demora", "Roaming bosses that hunt those who linger"],
    chronicle: ["Clareiras de musgo e basalto que se abrem por quilômetros debaixo da montanha. É o único lugar onde nasce a Pedra Cobalto, sem a qual o ferreiro não forja uma Arma Única. Foi aqui que Brokk, o aprendiz, se perdeu.", "Clearings of moss and basalt that stretch for miles beneath the mountain. It is the only place where Cobalt Stone grows, and without it the blacksmith cannot forge a Unique Weapon. It was here that Brokk, the apprentice, got lost."],
    secrets: ["Os baús são poucos e ficam nas fendas laterais, mas valem a viagem. E no coração da montanha há um altar com um arco que nenhum ferreiro forjou.", "Chests are few and lie in the side fissures, but they are worth the trip. And at the heart of the mountain there is an altar with a bow no blacksmith ever forged."],
    tip: ["O perigo cresce com o tempo. Entre sabendo o que quer, minere os veios azuis e saia antes que os caçadores cheguem.", "The danger grows over time. Go in knowing what you want, mine the blue veins and leave before the hunters arrive."] });
  nova("navio", null, { danger: "★★★★☆", name: ["Corvo do Mar", "Sea Raven"], title: ["O Navio do Capitão Scarps", "Captain Scarps's Ship"], climate: ["Mar aberto, chuva, relâmpagos e convés que balança", "Open sea, rain, lightning and a swaying deck"], threat: ["O que sobe da fenda aberta no porão", "Whatever climbs out of the rift in the hold"], boss: ["Ligeia e Partênope, as Sereias das Profundezas", "Ligeia and Parthenope, the Sirens of the Depths"],
    chronicle: ["Uma fenda se abriu no meio do navio e, com ela, veio o canto. A tripulação que parou para ouvir não voltou ao posto. O capitão ficou, amarrado ao leme e ao orgulho, e pede ajuda pela primeira vez na vida.", "A rift opened in the middle of the ship, and with it came the song. The crew who stopped to listen never returned to their posts. The captain stayed, tied to the helm and to his pride, and asks for help for the first time in his life."],
    secrets: ["Quem termina a missão sem morrer leva mais do que o cristal: o próprio Scarps se junta ao Modo Infinito.", "Those who finish the mission without dying take home more than the crystal: Scarps himself joins Endless Mode."],
    tip: ["Quando uma sereia cai, a outra se enfurece. Desgaste as duas por igual e só então termine a luta.", "When one siren falls, the other flies into a rage. Wear both down evenly and only then finish the fight."] });
  nova("industrial", null, { danger: "★★★★★", name: ["Industrial City", "Industrial City"], title: ["A Cidade que o Vapor Construiu", "The City that Steam Built"], climate: ["Fumaça de chaminé, engrenagens e lampiões a gás", "Chimney smoke, gears and gas lamps"], threat: ["Caveiras Mecânicas", "Mechanical Skulls"], boss: ["Golem de Ferro", "Iron Golem"],
    chronicle: ["A cidade natal do Dan, erguida a vapor, cobre e teimosia. As fornalhas nunca se apagavam, até que uma fenda se abriu na Grande Fundição e um colosso de ferro tomou o lugar. Hoje as máquinas trabalham para ele, e as ruas estão vazias.", "Dan's home town, raised on steam, copper and stubbornness. The furnaces never went out, until a rift opened in the Great Foundry and an iron colossus took over. Today the machines work for it, and the streets are empty."],
    secrets: ["Várias casas ainda estão abertas. Vale entrar: a oficina do Dan guarda mais do que ferramentas.", "Several houses are still open. They are worth a visit: Dan's workshop holds more than tools."],
    tip: ["Deixe o Dan mostrar o caminho: ele conhece cada rua. Quando a boca de uma caveira se acender, saia da linha dela, porque o laser atravessa a rua inteira.", "Let Dan show the way: he knows every street. When a skull's mouth lights up, leave its line, because the laser crosses the whole street."] });
  nova("coliseu", null, { danger: "★★★★★", name: ["Coliseu da Guardiã", "Guardian's Coliseum"], title: ["Onde se Aprende a Cair", "Where One Learns to Fall"], climate: ["Areia quente, estandartes e uma plateia barulhenta", "Hot sand, banners and a noisy crowd"], threat: ["As hordas, uma onda depois da outra", "The hordes, wave after wave"], boss: ["Todo chefe que você já venceu", "Every boss you have already beaten"],
    chronicle: ["A Guardiã ergueu esta arena para que os heróis errem aqui, e não lá embaixo. Nas arquibancadas, os outros heróis torcem, reclamam e apostam. Ela assiste do trono e não perdoa preguiça.", "The Guardian raised this arena so heroes could make their mistakes here, and not down below. In the stands the other heroes cheer, complain and place bets. She watches from the throne and does not forgive laziness."],
    secrets: ["O quadro de batalha fica na Morada do Descanso, na cabana do lago. Nada do que acontece na arena tira ouro, equipamento ou vida de verdade.", "The battle board is at the Haven of Rest, in the cabin by the lake. Nothing that happens in the arena costs you gold, gear or real health."],
    tip: ["Use a revanche para estudar os avisos de cada golpe e a Horda para testar arma e habilidades antes de um chefe difícil.", "Use rematches to study the tells of each attack, and the Horde to test weapons and skills before a hard boss."] });
  nova("morada", null, { danger: "☆☆☆☆☆", name: ["Morada do Descanso", "Haven of Rest"], title: ["O Lago, a Cabana e a Fazenda do Ziel", "The Lake, the Cabin and Ziel's Farm"], climate: ["Água parada, cheiro de lenha e trigo ao vento", "Still water, the smell of firewood and wheat in the wind"], threat: ["Uma galinha de mau humor", "One hen in a bad mood"], boss: ["Nenhuma. É para isso que ela existe", "None. That is what it is for"],
    chronicle: ["Atrás da estátua da Guardiã, uma trilha leva a um lago que as Profundezas não alcançaram. Tem píer, cabana com a lareira acesa e lenha para cortar. Seguindo a margem, chega-se à fazenda do Ziel e da Dona Yonne, com moinho, horta e animais que procuram casa.", "Behind the Guardian's statue, a trail leads to a lake the Depths never reached. There is a pier, a cabin with a lit fireplace and wood to chop. Follow the shore and you reach the farm of Ziel and Dona Yonne, with a windmill, a garden and animals looking for a home."],
    secrets: ["Madeira e água daqui abastecem a forja do Refúgio. As árvores cortadas voltam a crescer enquanto o herói dorme na cabana.", "Wood and water from here supply the Refuge forge. Felled trees grow back while the hero sleeps in the cabin."],
    tip: ["Durma antes de uma masmorra difícil, leve um balde ao píer e, se quiser companhia, olhe as placas dos cercados na fazenda.", "Sleep before a hard dungeon, take a bucket to the pier and, if you want company, read the signs on the farm's pens."] });

  /* a região pode ter textos longos: a crônica e o conselho encolhem até caber na página */
  const P = __CodexScene.prototype, RB = P.renderBiomePage;
  P.renderBiomePage = function (idx, LX, RX, PW) {
    const r = RB.apply(this, arguments);
    try { for (const c of [this.L, this.R]) { let fim = 0; for (const o of c.list) if (o.type === "Text" && o.y < 312) fim = Math.max(fim, o.y + o.height); fim > 312 && console.warn("[códice] página cheia", __CODEX_BIOMES[idx]?.id, Math.round(fim)) } } catch (e) {}
    return r;
  };

  /* índice: 21 regiões numa coluna (linhas mais juntas) */
  const RI = P.renderIndex;
  P.renderIndex = function (LX, RX, PW) {
    const r = RI.apply(this, arguments), n = __CODEX_BIOMES.length, k = Math.min(20, 256 / n) / 20;
    if (k < 1) {
      for (const o of this.L.list) if (o.type === "Text" && o.y >= 55 && !/^—/.test(o.text)) { o.y = 52 + (o.y - 56) * k; o.setFontSize(8) }
      for (const e of this.indexEntries) if (e.spread >= this.BIOMES_START && e.spread < this.HEROES_START) { e.y = 51 + (e.y - 55) * k; e.h = 12 }
    }
    return r;
  };
}
