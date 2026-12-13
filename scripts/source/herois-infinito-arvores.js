/* ══ Árvores do Infinito do Capitão Scarps e do Dan (p216.318) ═════════════════════════════════════════════════════
   Árvores próprias (__ET.SCARPS / __ET.DAN), nós com ids próprios (sd_/sa_ do capitão, td_/ta_ do Dan) e mecânicas
   próprias, ligadas aqui: atributos, dano causado, dano recebido, abates, a cada quadro e depois de cada habilidade.
   Ativas novas: SC_ET_IDA, SC_ET_BLOQUEIO, SC_ET_FUNDO, SC_ET_CASCO / DN_ET_BUMER, DN_ET_ESCUDO, DN_ET_SISMO,
   DN_ET_BUNKER (são as escolhas extras por nível: 1, 5, 10 e 15). As passivas (p, top, nm) entram nas escolhas de
   Pesadelo depois do nível 15, como as dos outros heróis. */
function __hiR(S, id) { try { return R(S, id) } catch (e) { return 0 } }
const __hiFury = S => S?.resource?.type === "fury" && (S.resource.current ?? 0) >= 50;
{
  const L = (a, b, c) => [a, b, c];
  __ET.SCARPS = {
    d: { n: L("Caminho do Convés", "Way of the Deck", "Camino de la Cubierta"), sh: "CV", s: L("Aguentar a tempestade: bloquear com a âncora, beber o rum e não afundar.", "Weather the storm: block with the anchor, drink the rum and never sink.", "Aguantar la tormenta: bloquear con el ancla, beber el ron y no hundirse."), nodes: [
      __ETN("sd_rum", "p", 3, null, 0, 0, [], "icon-scarps-rum", L("Gole de Rum", "Swig of Rum", "Trago de Ron"), L("Cada abate cura 2 / 4 / 6% da vida", "Each kill heals 2 / 4 / 6% life", "Cada baja cura un 2 / 4 / 6% de vida")),
      __ETN("sd_casco", "p", 2, null, -1, 1, ["sd_rum"], "icon-scarps-casco", L("Casco Grosso", "Thick Hull", "Casco Grueso"), L("Com a Fúria em 50 ou mais, dano recebido −10 / 20%", "With Fury at 50 or more, damage taken −10 / 20%", "Con la Furia en 50 o más, daño recibido −10 / 20%")),
      __ETN("sd_mare", "p", 2, null, 1, 1, ["sd_rum"], "icon-scarps-mare", L("Pernas de Maré", "Sea Legs", "Piernas de Marea"), L("+6 / 12% de velocidade", "+6 / 12% speed", "+6 / 12% de velocidad")),
      __ETN("sd_bloq", "a", 2, null, -1.5, 2, ["sd_casco"], "icon-scarps-casco", L("Bloqueio de Âncora", "Anchor Block", "Bloqueo de Ancla"), L("Janela de 0,45 s: o golpe recebido é anulado e devolvido com uma pancada de âncora (+20 de Fúria); recarga 8 s (II: 6 s)", "0.45 s window: the incoming blow is negated and answered with an anchor smack (+20 Fury); cooldown 8 s (II: 6 s)", "Ventana de 0,45 s: el golpe recibido se anula y se devuelve con un golpe de ancla (+20 de Furia); recarga 8 s (II: 6 s)"), { ab: "SC_ET_BLOQUEIO" }),
      __ETN("sd_grito", "p", 1, null, 1.5, 2, ["sd_mare", "ab:SC_ABORDAGEM"], "icon-scarps-grito", L("Grito de Vitória", "Victory Roar", "Grito de Victoria"), L("A Abordagem cura 15% da vida", "Boarding Leap heals 15% life", "El Abordaje cura un 15% de vida")),
      __ETN("sd_ferro", "p", 1, null, -1, 3, ["sd_bloq"], "icon-scarps-ancora", L("Pancada Atordoante", "Stunning Smack", "Golpe Aturdidor"), L("O contra-ataque do Bloqueio atordoa por 1,2 s", "The Block counter stuns for 1.2 s", "El contraataque del Bloqueo aturde 1,2 s")),
      __ETN("sd_lastro", "p", 2, null, 1, 3, ["sd_grito"], "icon-scarps-lastro", L("Lastro", "Ballast", "Lastre"), L("Dano de projéteis recebido −20 / 40%", "Projectile damage taken −20 / 40%", "Daño de proyectiles recibido −20 / 40%")),
      __ETN("sd_tripul", "p", 1, null, 0, 4, ["sd_ferro", "sd_lastro"], "icon-scarps-papagaio", L("Tripulação Fiel", "Loyal Crew", "Tripulación Fiel"), L("Cada bloqueio e cada Abordagem dão um escudo de 10% da vida por 5 s", "Each block and each Boarding Leap grant a 10% life shield for 5 s", "Cada bloqueo y cada Abordaje dan un escudo del 10% de la vida durante 5 s")),
      __ETN("sd_nauf", "top", 1, null, -1, 5, ["any:sd_ferro|sd_lastro"], "icon-scarps-leme", L("Não Afundo", "I Don't Sink", "No Me Hundo"), L("Uma vez por andar, um golpe mortal deixa você com 30% da vida e 2 s invulnerável", "Once per floor, a lethal blow leaves you at 30% life and 2 s invulnerable", "Una vez por piso, un golpe mortal te deja con el 30% de vida y 2 s invulnerable")),
      __ETN("sd_cferro", "top", 1, null, 1, 5, ["any:sd_ferro|sd_lastro"], "icon-scarps-casco", L("Casco de Ferro", "Iron Hull", "Casco de Hierro"), L("Ganha a ativa Casco de Ferro: −60% de dano por 4 s, e quem bate em você leva o troco", "Gain the Iron Hull active: −60% damage for 4 s, and attackers get hit back", "Obtienes la activa Casco de Hierro: −60% de daño durante 4 s, y quien te golpea recibe el golpe de vuelta"), { ab: "SC_ET_CASCO" }),
      __ETN("sd_n1", "nm", 5, null, -1, 6, [], "icon-scarps-lastro", L("Pele Curtida no Sal", "Salt-Cured Skin", "Piel Curtida en Sal"), L("Dano recebido ×0,88 por grau", "Damage taken ×0.88 per grade", "Daño recibido ×0,88 por grado")),
      __ETN("sd_n2", "nm", 5, null, 1, 6, [], "icon-scarps-rum", L("Barril de Rum", "Rum Barrel", "Barril de Ron"), L("Vida máxima ×1,08 por grau", "Max life ×1.08 per grade", "Vida máxima ×1,08 por grado"))] },
    a: { n: L("Tempestade de Ferro", "Iron Storm", "Tormenta de Hierro"), sh: "TF", s: L("A âncora como arma: arremessar, cravar no chão e abrir caminho a canhão.", "The anchor as a weapon: throw it, slam it down and blast a way through.", "El ancla como arma: lanzarla, clavarla en el suelo y abrir paso a cañonazos."), nodes: [
      __ETN("sa_afi", "p", 3, null, -2, 0, [], "icon-scarps-w-gancho", L("Ponta Afiada", "Sharp Fluke", "Punta Afilada"), L("+4 / 8 / 12% de crítico", "+4 / 8 / 12% critical chance", "+4 / 8 / 12% de crítico")),
      __ETN("sa_peso", "p", 3, null, 0, 0, [], "icon-scarps-ancora", L("Peso de Ferro", "Iron Weight", "Peso de Hierro"), L("Habilidades +12 / 24 / 36% de dano", "Abilities +12 / 24 / 36% damage", "Habilidades +12 / 24 / 36% de daño")),
      __ETN("sa_ida", "a", 1, null, -1, 1, ["sa_afi"], "icon-scarps-corrente", L("Ida e Volta", "Swing and Return", "Ida y Vuelta"), L("Arremessa a âncora na corrente: acerta na ida e na volta; recarga 7 s", "Hurls the anchor on its chain: hits going out and coming back; cooldown 7 s", "Lanza el ancla en su cadena: golpea a la ida y a la vuelta; recarga 7 s"), { ab: "SC_ET_IDA" }),
      __ETN("sa_fundo", "a", 1, null, 1, 1, ["sa_peso"], "icon-scarps-ancora", L("Âncora ao Fundo", "Drop Anchor", "Ancla al Fondo"), L("Crava a âncora no chão à frente: área de 3 m, atordoa por 1 s; recarga 10 s", "Slams the anchor into the ground ahead: 3 m area, stuns for 1 s; cooldown 10 s", "Clava el ancla en el suelo delante: área de 3 m, aturde 1 s; recarga 10 s"), { ab: "SC_ET_FUNDO" }),
      __ETN("sa_gancho", "p", 1, null, -2, 2, ["sa_afi"], "icon-scarps-w-gancho", L("Gancho", "Hook", "Gancho"), L("Golpes básicos fisgam; o 3º fisgado no mesmo inimigo o faz sangrar por 4 s", "Basic hits hook; the 3rd hook on the same enemy makes it bleed for 4 s", "Los golpes básicos enganchan; el 3.º gancho en el mismo enemigo lo hace sangrar 4 s")),
      __ETN("sa_saque", "p", 1, null, 0, 2, ["sa_ida", "sa_gancho"], "icon-scarps-corrente", L("Puxar a Presa", "Reel In", "Recoger la Presa"), L("A volta da Ida e Volta puxa os inimigos atingidos até você", "Swing and Return's way back drags the enemies hit to you", "La vuelta de Ida y Vuelta arrastra hasta ti a los enemigos golpeados")),
      __ETN("sa_mare", "top", 1, null, 2, 2, ["sa_fundo"], "icon-scarps-mare", L("Maré Alta", "High Tide", "Marea Alta"), L("A Âncora ao Fundo abre um redemoinho por 3 s que puxa e fere", "Drop Anchor opens a whirlpool for 3 s that pulls and hurts", "Ancla al Fondo abre un remolino durante 3 s que atrae y hiere")),
      __ETN("sa_arr", "p", 1, null, -1, 3, ["sa_ida", "ab:SC_ARRASTAO"], "icon-scarps-arrastao", L("Rede de Arrasto", "Trawl Net", "Red de Arrastre"), L("No fim do Arrastão, os inimigos perto são puxados e atordoados por 0,5 s", "At the end of Dragnet, nearby enemies are pulled in and stunned for 0.5 s", "Al final del Arrastre, los enemigos cercanos son atraídos y aturdidos 0,5 s")),
      __ETN("sa_furia", "p", 2, null, 1, 3, ["sa_saque"], "icon-scarps-furia", L("Sangue Pirata", "Pirate Blood", "Sangre Pirata"), L("Com a Fúria em 50 ou mais, +10 / 20% de dano", "With Fury at 50 or more, +10 / 20% damage", "Con la Furia en 50 o más, +10 / 20% de daño")),
      __ETN("sa_canhao", "top", 1, null, 2, 4, ["sa_furia"], "icon-scarps-canhao", L("Bala de Canhão", "Cannonball", "Bala de Cañón"), L("A cada 5 golpes básicos, uma bala de canhão explode no alvo", "Every 5 basic hits, a cannonball explodes on the target", "Cada 5 golpes básicos, una bala de cañón explota en el objetivo")),
      __ETN("sa_n1", "nm", 5, null, -1, 6, [], "icon-scarps-furia", L("Fúria dos Sete Mares", "Fury of the Seven Seas", "Furia de los Siete Mares"), L("Dano ×1,12 por grau", "Damage ×1.12 per grade", "Daño ×1,12 por grado")),
      __ETN("sa_n2", "nm", 5, null, 1, 6, [], "icon-scarps-w-ouro", L("Golpe de Mestre", "Master Blow", "Golpe Maestro"), L("Dano crítico ×1,15 por grau", "Critical damage ×1.15 per grade", "Daño crítico ×1,15 por grado"))] },
  };
  __ET.DAN = {
    d: { n: L("Oficina de Campo", "Field Workshop", "Taller de Campo"), sh: "OC", s: L("Proteções, reparos e torretas: segurar a linha enquanto a máquina trabalha.", "Shields, repairs and turrets: hold the line while the machine works.", "Protecciones, reparaciones y torretas: aguantar mientras la máquina trabaja."), nodes: [
      __ETN("td_manut", "p", 3, null, 0, 0, [], "icon-dan-chave", L("Manutenção", "Maintenance", "Mantenimiento"), L("Com uma torreta de pé, regenera 0,4 / 0,8 / 1,2% da vida por segundo", "With a turret standing, regenerates 0.4 / 0.8 / 1.2% life per second", "Con una torreta en pie, regenera 0,4 / 0,8 / 1,2% de vida por segundo")),
      __ETN("td_chapa", "p", 2, null, -1, 1, ["td_manut"], "icon-dan-manopla", L("Chapa Rebitada", "Riveted Plate", "Placa Remachada"), L("+2 / 4 de defesa", "+2 / 4 defense", "+2 / 4 de defensa")),
      __ETN("td_reforco", "p", 2, null, 1, 1, ["td_manut"], "icon-dan-ab-torreta", L("Estrutura Reforçada", "Reinforced Frame", "Estructura Reforzada"), L("Torretas e constructo com +25 / 50% de vida", "Turrets and construct get +25 / 50% life", "Torretas y constructo con +25 / 50% de vida")),
      __ETN("td_escudo", "a", 2, null, -1.5, 2, ["td_chapa"], "icon-dan-manopla", L("Escudo de Sucata", "Scrap Shield", "Escudo de Chatarra"), L("Monta um escudo de 20% da vida por 6 s; recarga 14 s (II: 10 s)", "Builds a shield of 20% life for 6 s; cooldown 14 s (II: 10 s)", "Monta un escudo del 20% de la vida durante 6 s; recarga 14 s (II: 10 s)"), { ab: "DN_ET_ESCUDO" }),
      __ETN("td_reparo", "p", 1, null, 1.5, 2, ["td_reforco", "ab:DN_GATLING"], "icon-dan-ab-torreta", L("Reparo Rápido", "Quick Repair", "Reparación Rápida"), L("Montar uma torreta cura 10% da sua vida", "Building a turret heals 10% of your life", "Montar una torreta cura un 10% de tu vida")),
      __ETN("td_valv", "p", 1, null, -1, 3, ["td_escudo"], "icon-dan-ab-vapor", L("Válvula de Escape", "Relief Valve", "Válvula de Escape"), L("Abaixo de 40% de vida, levar um golpe solta vapor que empurra e fere (a cada 10 s)", "Below 40% life, taking a hit vents steam that pushes and hurts (every 10 s)", "Por debajo del 40% de vida, recibir un golpe suelta vapor que empuja y hiere (cada 10 s)")),
      __ETN("td_tres", "p", 1, null, 1, 3, ["td_reparo"], "icon-dan-ab-canhao", L("Linha de Montagem", "Assembly Line", "Línea de Montaje"), L("Até 3 torretas ao mesmo tempo", "Up to 3 turrets at once", "Hasta 3 torretas a la vez")),
      __ETN("td_blind", "p", 1, null, 0, 4, ["td_valv", "td_tres"], "icon-dan-martelo", L("Solda de Campo", "Field Welding", "Soldadura de Campo"), L("O Escudo de Sucata também conserta 30% da vida das torretas e do constructo", "Scrap Shield also repairs 30% of the turrets' and construct's life", "El Escudo de Chatarra también repara un 30% de la vida de las torretas y del constructo")),
      __ETN("td_fortim", "top", 1, null, -1, 5, ["any:td_valv|td_tres"], "icon-dan-ab-torreta", L("Fortim", "Blockhouse", "Fortín"), L("Torretas com o dobro da vida; ao quebrar, explodem", "Turrets have double life; when destroyed, they explode", "Torretas con el doble de vida; al romperse, explotan")),
      __ETN("td_bunker", "top", 1, null, 1, 5, ["any:td_valv|td_tres"], "icon-dan-ab-exo", L("Bunker a Vapor", "Steam Bunker", "Búnker a Vapor"), L("Ganha a ativa Bunker a Vapor: por 4 s você, as torretas e o constructo levam −50% de dano, e o vapor empurra quem chega perto", "Gain the Steam Bunker active: for 4 s you, the turrets and the construct take −50% damage, and steam pushes back whoever comes close", "Obtienes la activa Búnker a Vapor: durante 4 s tú, las torretas y el constructo reciben −50% de daño, y el vapor empuja a quien se acerca"), { ab: "DN_ET_BUNKER" }),
      __ETN("td_n1", "nm", 5, null, -1, 6, [], "icon-dan-manopla", L("Couro de Avental", "Apron Leather", "Cuero de Delantal"), L("Dano recebido ×0,88 por grau", "Damage taken ×0.88 per grade", "Daño recibido ×0,88 por grado")),
      __ETN("td_n2", "nm", 5, null, 1, 6, [], "icon-dan-ab-torreta", L("Munição Pesada", "Heavy Ammo", "Munición Pesada"), L("Dano das torretas ×1,2 por grau", "Turret damage ×1.2 per grade", "Daño de las torretas ×1,2 por grado"))] },
    a: { n: L("Engenharia Pesada", "Heavy Engineering", "Ingeniería Pesada"), sh: "EP", s: L("Ferramentas pesadas no centro, com eletricidade e máquinas de impacto nos lados.", "Heavy tools at the center, with electricity and impact machines on the sides.", "Herramientas pesadas en el centro, con electricidad y máquinas de impacto a los lados."), nodes: [
      __ETN("ta_calib", "p", 3, null, -2, 0, [], "icon-dan-boca", L("Calibragem", "Calibration", "Calibración"), L("+4 / 8 / 12% de crítico", "+4 / 8 / 12% critical chance", "+4 / 8 / 12% de crítico")),
      __ETN("ta_torque", "p", 3, null, 0, 0, [], "icon-dan-pistao", L("Torque Máximo", "Maximum Torque", "Torque Máximo"), L("Habilidades +12 / 24 / 36% de dano", "Abilities +12 / 24 / 36% damage", "Habilidades +12 / 24 / 36% de daño")),
      __ETN("ta_bumer", "a", 1, null, -1, 1, ["ta_calib"], "icon-dan-chave", L("Chave Bumerangue", "Boomerang Wrench", "Llave Bumerán"), L("Arremessa a chave, que acerta na ida e na volta; recarga 7 s", "Throws the wrench, hitting going out and coming back; cooldown 7 s", "Lanza la llave, que golpea a la ida y a la vuelta; recarga 7 s"), { ab: "DN_ET_BUMER" }),
      __ETN("ta_sismo", "a", 1, null, 1, 1, ["ta_torque"], "icon-dan-martelo", L("Martelo Sísmico", "Seismic Hammer", "Martillo Sísmico"), L("Golpe no chão à frente: área de 3 m, atordoa por 1 s; recarga 10 s", "Ground slam ahead: 3 m area, stuns for 1 s; cooldown 10 s", "Golpe al suelo delante: área de 3 m, aturde 1 s; recarga 10 s"), { ab: "DN_ET_SISMO" }),
      __ETN("ta_faisca", "p", 1, null, -2, 2, ["ta_calib"], "icon-dan-eletrica", L("Faísca", "Spark", "Chispa"), L("Golpes básicos têm 20% de chance de soltar uma faísca que pula para outro inimigo", "Basic hits have a 20% chance to release a spark that jumps to another enemy", "Los golpes básicos tienen un 20% de probabilidad de soltar una chispa que salta a otro enemigo")),
      __ETN("ta_caldeira", "p", 1, null, 0, 2, ["ta_sismo", "ta_faisca"], "icon-dan-ab-vapor", L("Caldeira Rompida", "Burst Boiler", "Caldera Rota"), L("O Martelo Sísmico deixa metal derretido no chão por 4 s", "Seismic Hammer leaves molten metal on the ground for 4 s", "El Martillo Sísmico deja metal fundido en el suelo durante 4 s")),
      __ETN("ta_canhao", "p", 1, null, 2, 2, ["ta_sismo", "ab:DN_CANHAO"], "icon-dan-ab-canhao", L("Pólvora Extra", "Extra Powder", "Pólvora Extra"), L("A explosão da Torreta Canhão fica 50% maior", "The Cannon Turret's blast is 50% bigger", "La explosión de la Torreta Cañón es un 50% mayor")),
      __ETN("ta_turbo", "p", 1, null, -1, 3, ["ta_bumer", "ab:DN_CONSTRUCTO"], "icon-dan-ab-constructo", L("Constructo Turbinado", "Turbo Construct", "Constructo Turbo"), L("O Constructo dura 22 s e soca mais forte", "The Construct lasts 22 s and punches harder", "El Constructo dura 22 s y golpea más fuerte")),
      __ETN("ta_tesla", "top", 1, null, 1, 4, ["any:ta_caldeira|ta_canhao"], "icon-dan-eletrica", L("Bobina Tesla", "Tesla Coil", "Bobina Tesla"), L("As torretas também soltam um raio que pula entre 3 inimigos a cada 3 s", "Turrets also fire a bolt that jumps between 3 enemies every 3 s", "Las torretas también sueltan un rayo que salta entre 3 enemigos cada 3 s")),
      __ETN("ta_recicla", "top", 1, null, -1, 4, ["ta_turbo"], "icon-dan-serra", L("Reciclagem", "Recycling", "Reciclaje"), L("Abates têm 15% de chance de dar 1 sucata, e desmontar dá +1", "Kills have a 15% chance to give 1 scrap, and dismantling gives +1", "Las bajas tienen un 15% de probabilidad de dar 1 chatarra, y desmontar da +1")),
      __ETN("ta_n1", "nm", 5, null, -1, 6, [], "icon-dan-pistao", L("Pressão Máxima", "Full Pressure", "Presión Máxima"), L("Dano ×1,12 por grau", "Damage ×1.12 per grade", "Daño ×1,12 por grado")),
      __ETN("ta_n2", "nm", 5, null, 1, 6, [], "icon-dan-eletrica", L("Precisão de Relojoeiro", "Watchmaker's Precision", "Precisión de Relojero"), L("Dano crítico ×1,15 por grau", "Critical damage ×1.15 per grade", "Daño crítico ×1,15 por grado"))] },
  };
  for (const c of ["SCARPS", "DAN"]) for (const k of ["d", "a"]) for (const n of __ET[c][k].nodes) __ETIDX[n.id] = { n, c, k };
  /* ativas da árvore (também nas escolhas por nível) */
  const AB = [
    ["SC_ET_IDA", "sa_ida", { type: "et", cost: 15, cd: 7, icon: "icon-scarps-corrente", sound: "sfx-warrior-heavy-strike", tint: 0x8a8a9a, aim: !0 }],
    ["SC_ET_BLOQUEIO", "sd_bloq", { type: "et", cost: 0, cd: 8, cd2: 6, icon: "icon-scarps-casco", sound: "sfx-warrior-iron-skin", tint: 0xd8d8d8 }],
    ["SC_ET_FUNDO", "sa_fundo", { type: "et", cost: 25, cd: 10, icon: "icon-scarps-ancora", sound: "sfx-warrior-heavy-strike", tint: 0x8a7a64 }],
    ["SC_ET_CASCO", "sd_cferro", { type: "et", cost: 20, cd: 16, icon: "icon-scarps-casco", sound: "sfx-warrior-iron-skin", tint: 0x6a6a72 }],
    ["DN_ET_BUMER", "ta_bumer", { type: "et", cost: 15, cd: 7, icon: "icon-dan-chave", sound: "sfx-rogue-shadow-step", tint: 0xd8a64a, aim: !0 }],
    ["DN_ET_ESCUDO", "td_escudo", { type: "et", cost: 20, cd: 14, cd2: 10, icon: "icon-dan-manopla", sound: "sfx-warrior-iron-skin", tint: 0xc8b080 }],
    ["DN_ET_SISMO", "ta_sismo", { type: "et", cost: 25, cd: 10, icon: "icon-dan-martelo", sound: "sfx-warrior-heavy-strike", tint: 0xff8a3a }],
    ["DN_ET_BUNKER", "td_bunker", { type: "et", cost: 30, cd: 18, icon: "icon-dan-ab-exo", sound: "sfx-rogue-smoke", tint: 0xf0f0f0 }],
  ];
  for (const [id, nid, o] of AB) { const n = __ETIDX[nid].n, { cd, cd2, ...rest } = o;
    const d = { id, ...rest, etNode: nid, get name() { return n.n[0] }, get desc() { return n.d[0] } };
    Object.defineProperty(d, "cooldown", { get() { const S = __etGS(); return cd2 && S && __etRaw(S, nid) >= 2 ? cd2 : cd }, enumerable: !0 }); Ye[id] = d;
    try { _s[`abn.${id}`] = n.n[1]; Io[`abn.${id}`] = n.n[2]; _s[`abd.${id}`] = n.d[1]; Io[`abd.${id}`] = n.d[2] } catch (e) {}
    try { __ETABD.push([id, nid, o]); __SP_ETNODE[id] = nid } catch (e) {} }
  try { __SPX.SCARPS = { 1: "SC_ET_IDA", 5: "SC_ET_BLOQUEIO", 10: "SC_ET_FUNDO", 15: "SC_ET_CASCO" }; __SPX.DAN = { 1: "DN_ET_BUMER", 5: "DN_ET_ESCUDO", 10: "DN_ET_SISMO", 15: "DN_ET_BUNKER" } } catch (e) {}
}
/* arremesso que vai e volta (âncora do capitão, chave do Dan) */
function __hiThrow(S, tex, col, mult, o = {}) {
  const P = S.player, f = S.abilities?.facingDir?.() || { x: 1, y: 0 }, len = o.len ?? 170, x0 = P.x, y0 = P.y - 12;
  const im = S.add.image(x0, y0, tex).setScale(o.sc ?? 1.6).setDepth(y0 + 100);
  const g = o.chain ? S.add.graphics().setDepth(y0 + 99) : null;
  const pass = (set, m, back) => { for (const e of __etTargets(S)) { if (set.has(e) || Math.hypot(e.x - im.x, e.y - 8 - im.y) > 26) continue; set.add(e);
    __etHit(S, e, m, { ctx: "hi:throw", kb: back ? .2 : 1 }); S.effects.burstTinted(e.x, e.y - 8, col, 6); back && o.onBack?.(e) } };
  const h1 = new Set, h2 = new Set, st = { t: 0 };
  S.tweens.add({ targets: st, t: 1, duration: 300, ease: "Quad.easeOut", onUpdate: () => { im.setPosition(x0 + f.x * len * st.t, y0 + f.y * len * st.t).setAngle(im.angle + 24); pass(h1, mult, !1);
      g && g.clear().lineStyle(2, 0x6a6a72, 1).lineBetween(P.x, P.y - 12, im.x, im.y) },
    onComplete: () => S.tweens.add({ targets: st, t: 0, duration: 320, ease: "Quad.easeIn", onUpdate: () => { const px = P.x, py = P.y - 12;
        im.setPosition(px + (im.x - px) * .0 + f.x * len * st.t, py + f.y * len * st.t).setAngle(im.angle - 24); pass(h2, mult * .75, !0);
        g && g.clear().lineStyle(2, 0x6a6a72, 1).lineBetween(px, py, im.x, im.y) },
      onComplete: () => { im.destroy(); g?.destroy() } }) });
}
function __hiSlam(S, col, mult, o = {}) {
  const P = S.player, f = S.abilities?.facingDir?.() || { x: 1, y: 0 }, x = P.x + f.x * 40, y = P.y + f.y * 24;
  S.time.delayedCall(200, () => { if (!P.active) return;
    __etBoom(S, x, y, 90, mult, col, { ctx: "hi:slam", stun: 1, text: o.text });
    for (let k = 0; k < 14; k++) { const a = Math.random() * 6.283, p = S.add.rectangle(x, y, 3, 3, [0x8a7a64, 0x5a5048, col][k % 3]).setDepth(y + 80);
      S.tweens.add({ targets: p, x: x + Math.cos(a) * 60, y: y + Math.sin(a) * 30 - 8, alpha: 0, duration: 500, onComplete: () => p.destroy() }) }
    o.after?.(x, y) });
}
Object.assign(__ETAB, {
  SC_ET_IDA(Y, d, S) { __hiThrow(S, "icon-scarps-ancora", 0x8a8a9a, 1.6, { chain: !0, onBack: e => __hiR(S, "sa_saque") && __etPullTo(S, e, S.player.x, S.player.y, 520) }) },
  SC_ET_BLOQUEIO(Y, d, S) { const P = S.player; S.__hiBlk = { until: S.time.now + 450 }; __etFlash(S, P.x, P.y - 8, 0xd8d8d8, 34); S.effects.shockwaveRing(P.x, P.y, 22); __etTxt(S, __hiL("BLOQUEIO", "BLOCK", "BLOQUEO"), "#e0e0e0", 11) },
  SC_ET_FUNDO(Y, d, S) { __hiSlam(S, 0x8a7a64, 2.4, { text: __hiL("ÂNCORA AO FUNDO!", "DROP ANCHOR!", "¡ANCLA AL FONDO!"), after: (x, y) => __hiR(S, "sa_mare") && __etZone(S, { x, y, r: 80, dur: 3, every: .4, depth: 3,
    draw: (z, f) => { const g = z.g.clear(), a0 = S.time.now / 260; g.fillStyle(0x1a4a7a, .22 * f).fillCircle(z.x, z.y, z.r); for (let k = 0; k < 3; k++) { g.lineStyle(2, 0x6ab0e0, .7 * f).beginPath(); g.arc(z.x, z.y, z.r * (.35 + k * .22), a0 + k * 2, a0 + k * 2 + 3.6); g.strokePath() } },
    tick: z => { for (const e of __etTargets(S)) if (Math.hypot(e.x - z.x, e.y - z.y) < z.r + 10) { __etPullTo(S, e, z.x, z.y, 160); __etHit(S, e, .35, { ctx: "hi:mare", kb: 0 }) } } }) }) },
  SC_ET_CASCO(Y, d, S) { const P = S.player; S.__hiHullU = S.time.now + 4e3; __etFlash(S, P.x, P.y - 8, 0x6a6a72, 46); S.effects.shockwaveRing(P.x, P.y, 34); __etTxt(S, __hiL("CASCO DE FERRO", "IRON HULL", "CASCO DE HIERRO"), "#c8c8d0", 11) },
  DN_ET_BUMER(Y, d, S) { __hiThrow(S, "icon-dan-chave", 0xd8a64a, 1.5, { sc: 1.4 }) },
  DN_ET_ESCUDO(Y, d, S) { const P = S.player; __etShield(S, "sucata", P.maxHp * .2, 6, 0xc8b080); __etTxt(S, __hiL("ESCUDO DE SUCATA", "SCRAP SHIELD", "ESCUDO DE CHATARRA"), "#e0d0a0", 11);
    if (__hiR(S, "td_blind")) { for (const t of S.__dnT || []) t.alive && (t.hp = Math.min(t.max, t.hp + t.max * .3), __dnSparks(S, t.x, t.y - 16, 8)); const c = S.__dnC; c?.alive && (c.hp = Math.min(c.max, c.hp + c.max * .3)) } },
  DN_ET_SISMO(Y, d, S) { __hiSlam(S, 0xff8a3a, 2.4, { text: __hiL("MARTELO SÍSMICO!", "SEISMIC HAMMER!", "¡MARTILLO SÍSMICO!"), after: (x, y) => __hiR(S, "ta_caldeira") && __etZone(S, { x, y, r: 70, dur: 4, every: .5, depth: 3,
    draw: (z, f) => { const g = z.g.clear(), p = .8 + Math.sin(S.time.now / 120) * .2; g.fillStyle(0xff6a1a, .25 * f * p).fillCircle(z.x, z.y, z.r); g.lineStyle(2, 0xffc04a, .7 * f).strokeCircle(z.x, z.y, z.r * p) },
    tick: z => { for (const e of __etTargets(S)) Math.hypot(e.x - z.x, e.y - z.y) < z.r + 8 && __etHit(S, e, .4, { ctx: "hi:caldeira", status: { key: "BURN", duration: 2 }, kb: 0 }) } }) }) },
  DN_ET_BUNKER(Y, d, S) { const P = S.player; S.__hiBunkerU = S.time.now + 4e3; __dnSteam(S, P.x, P.y - 8, 30, 70); __etTxt(S, __hiL("BUNKER A VAPOR", "STEAM BUNKER", "BÚNKER A VAPOR"), "#f0f0f0", 11);
    for (let k = 1; k <= 8; k++) S.time.delayedCall(k * 500, () => { if (!P.active) return; __dnSteam(S, P.x, P.y - 6, 6, 50); for (const e of __etTargets(S)) Math.hypot(e.x - P.x, e.y - P.y) < 60 && __etPullTo(S, e, P.x * 2 - e.x, P.y * 2 - e.y, 380) }) },
});
/* depois das habilidades da classe */
function __hiAfterCast(S, Y, d) {
  const P = S.player, id = d.id;
  if (id === "SC_ABORDAGEM") { __hiR(S, "sd_grito") && P.heal(Math.max(1, Math.round(P.maxHp * .15))); __hiR(S, "sd_tripul") && __etShield(S, "tripul", P.maxHp * .1, 5, 0xe8b04a) }
  if (id === "SC_ARRASTAO" && __hiR(S, "sa_arr")) S.time.delayedCall((d.durationMs ?? 170) + 60, () => { if (!P.active) return; S.effects.shockwaveRing(P.x, P.y, 60);
    for (const e of __etTargets(S)) if (Math.hypot(e.x - P.x, e.y - P.y) < 90) { __etPullTo(S, e, P.x, P.y, 420); __etStun(S, e, .5) } });
}
/* ── atributos ── */
{const RC0 = Eh.prototype.recompute; Eh.prototype.recompute = function () { const r = RC0.apply(this, arguments), S = this.scene;
  try { if (!__hiMine(S?.classDef?.id)) return r; const i = this.total;
    i.critChance = (i.critChance ?? 0) + 4 * (__hiR(S, "sa_afi") + __hiR(S, "ta_calib"));
    i.defense = (i.defense ?? 0) + 2 * __hiR(S, "td_chapa");
    const sp = __hiR(S, "sd_mare"); sp && (i.speed = Math.round(i.speed * (1 + .06 * sp)));
    const hp = __hiR(S, "sd_n2"); if (hp) { i.maxHp = Math.round(i.maxHp * Math.pow(1.08, hp)); const e = S.player; e && (e.maxHp = i.maxHp, e.hp = Math.min(e.hp, e.maxHp), S.game.events.emit("hud:hp", e.hp, e.maxHp)) }
  } catch (e) {} return r }}
/* ── dano causado ── */
{const A0 = Uh.prototype.apply; Uh.prototype.apply = function (o) {
  const S = this.scene, t = o?.target;
  if (!t || !__hiMine(S?.classDef?.id) || t === S.player || t.isMinion || t === S.player2 || S.__hiIn) return A0.apply(this, arguments);
  const basic = !!S.__etBasic, c = S.classDef.id; let m = 1;
  if (!basic) m *= 1 + .12 * (__hiR(S, "sa_peso") + __hiR(S, "ta_torque"));
  if (__hiFury(S)) m *= 1 + .1 * __hiR(S, "sa_furia");
  m *= Math.pow(1.12, __hiR(S, "sa_n1") + __hiR(S, "ta_n1"));
  if (S.__hiExoOn) m *= 1.2;
  if (c === "SCARPS") m *= 1.25;                          // Sem Armadura: o capitão só ataca                              // exoesqueleto: 20% mais forte que o herói
  if (o.critical) m *= Math.pow(1.15, __hiR(S, "sa_n2") + __hiR(S, "ta_n2"));
  if (m !== 1 && typeof o.amount === "number") o = { ...o, amount: Math.max(1, Math.round(o.amount * m)) };
  const r = A0.call(this, o);
  S.__hiIn = 1;
  try {
    if (basic && t.active && !t.dead) {
      if (__hiR(S, "sa_gancho")) { t.__hiMk = (t.__hiMk | 0) + 1; if (t.__hiMk >= 3) { t.__hiMk = 0; S.statusFx?.apply(t, "BLEED", { duration: 4, power: 1 }); S.effects.floatText(t.x, t.y - 26, "!", "#e04a3a", 12) } }
      if (__hiR(S, "ta_faisca") && Math.random() < .2) { let n = null, bd = 120 * 120; for (const e of __etTargets(S)) { if (e === t) continue; const d = (e.x - t.x) ** 2 + (e.y - t.y) ** 2; d < bd && (bd = d, n = e) } n && __hiZap(S, t.x, t.y - 12, n, .7, 1) }
      if (__hiR(S, "sa_canhao") && (S.__hiCb = (S.__hiCb | 0) + 1) % 5 === 0) S.time.delayedCall(60, () => __etBoom(S, t.x, t.y - 4, 56, 1.8, 0xff8a3a, { ctx: "hi:canhao" }));
    }
    if ((t.dead || (t.hp ?? 1) <= 0) && !t.__hiK) { t.__hiK = 1; const P = S.player;
      const rum = __hiR(S, "sd_rum"); rum && P && P.heal(Math.max(1, Math.round(P.maxHp * .02 * rum)));
      if (c === "SCARPS" && P && !P.dead) {               // Sede de Sangue: abate cura 4% e dá 10 de Fúria
        P.heal(Math.max(1, Math.round(P.maxHp * .04))); S.resource?.gain?.(10);
        for (let k = 0; k < 5; k++) { const q = S.add.rectangle(t.x + (Math.random() - .5) * 14, t.y - 14, 3, 3, k % 2 ? 0xc8202a : 0xff5a5a).setDepth(9e3);
          S.tweens.add({ targets: q, x: P.x + (Math.random() - .5) * 10, y: P.y - 20, alpha: .2, duration: 380 + k * 50, ease: "Quad.easeIn", onComplete: () => q.destroy() }) } }
      if (c === "DAN" && __hiR(S, "ta_recicla") && Math.random() < .15) { const tot = __dnScrap(__dnScrap() + 1); S.effects.floatText(t.x, t.y - 30, __hiL(`+1 SUCATA (${tot})`, `+1 SCRAP (${tot})`, `+1 CHATARRA (${tot})`), "#c8b080", 8) } }
  } catch (e) {} finally { S.__hiIn = 0 }
  return r }}
/* ── dano recebido ── */
{const T0 = oh.prototype.takeDamage; oh.prototype.takeDamage = function (i, t) {
  const S = this.scene;
  if (this !== S?.player || !__hiMine(S.classDef?.id) || this.dead || this.invuln > 0) return T0.apply(this, arguments);
  const now = S.time.now, P = this;
  if (S.__hiExoOn && (S.__dnExoHp ?? 0) > 0) {   // exoesqueleto: a barra dele recebe o dano; o Dan só se machuca quando ela quebra
    const d = typeof i === "number" ? i : 1; S.__dnExoHp -= d; P.invuln = Math.max(P.invuln, .35);
    try { S.effects.floatText(P.x, P.y - 40, String(Math.round(d)), "#c8c8d0", 9); __dnSparks(S, P.x, P.y - 24, 6, [0xd8d8d8, 0xffd27a]); S.playerVisual?.mk2?.setTint?.(0xffb0b0); S.time.delayedCall(90, () => S.playerVisual?.mk2?.clearTint?.()) } catch (e) {}
    if (S.__dnExoHp <= 0) { try { S.effects.floatText(P.x, P.y - 56, __hiL("EXOESQUELETO DESTRUÍDO!", "EXOSKELETON DESTROYED!", "¡EXOESQUELETO DESTRUIDO!"), "#ff9a5a", 11); __dnSparks(S, P.x, P.y - 30, 30, [0xffd27a, 0x888888, 0xff6a3a]); S.cameraSys?.shake?.(.008, 200) } catch (e) {} S.__dnExoEnd?.() }
    return !1 }
  if (S.__hiBlk && now < S.__hiBlk.until) {     // Bloqueio de Âncora
    S.__hiBlk = null; const e = __etNearest(S, P, 140);
    S.effects.floatText(P.x, P.y - 30, __hiL("BLOQUEADO!", "BLOCKED!", "¡BLOQUEADO!"), "#ffffff", 13); __etFlash(S, P.x, P.y - 8, 0xffffff, 46); S.cameraSys?.shake?.(.006, 120);
    e && __etHit(S, e, 2.2, { ctx: "hi:bloq", kb: 1.6, stun: __hiR(S, "sd_ferro") ? 1.2 : 0 }); S.resource?.gain?.(20);
    __hiR(S, "sd_tripul") && __etShield(S, "tripul", P.maxHp * .1, 5, 0xe8b04a);
    P.invuln = Math.max(P.invuln, .25); return !1 }
  if (typeof i === "number") {
    let m = Math.pow(.88, __hiR(S, "sd_n1") + __hiR(S, "td_n1"));
    __hiFury(S) && (m *= 1 - .1 * __hiR(S, "sd_casco"));
    S.__etSrcProj && (m *= 1 - .2 * __hiR(S, "sd_lastro"));
    if (now < (S.__hiBunkerU ?? 0)) m *= .5;
    if (now < (S.__hiHullU ?? 0)) { m *= .4; const e = __etNearest(S, P, 60); e && !(e.__hiTh > now) && (e.__hiTh = now + 400, __etHit(S, e, .8, { ctx: "hi:casco", kb: 1.2 })) }
    m !== 1 && (i = Math.max(1, Math.round(i * m)));
  }
  const r = T0.call(this, i, t);
  try { if (__hiR(S, "td_valv") && P.hp < P.maxHp * .4 && now > (S.__hiValvU ?? 0)) { S.__hiValvU = now + 1e4; __dnSteam(S, P.x, P.y - 8, 26, 80); S.effects.shockwaveRing(P.x, P.y, 70);
    for (const e of __etTargets(S)) if (Math.hypot(e.x - P.x, e.y - P.y) < 90) { __etPullTo(S, e, P.x * 2 - e.x, P.y * 2 - e.y, 560); __etHit(S, e, 1, { ctx: "hi:valv", kb: 0 }) } } } catch (e) {}
  return r }}
/* Não Afundo (uma vez por andar) */
{const D0 = oh.prototype.die; oh.prototype.die = function () {
  const S = this.scene;
  try { if (this === S?.player && S.classDef?.id === "SCARPS" && __hiR(S, "sd_nauf") && !S.__hiNauf) { S.__hiNauf = 1;
    this.dead = !1; this.hp = Math.max(1, Math.round(this.maxHp * .3)); this.invuln = 2; S.game.events.emit("hud:hp", this.hp, this.maxHp);
    S.effects.floatText(this.x, this.y - 34, __hiL("NÃO AFUNDO!", "I DON'T SINK!", "¡NO ME HUNDO!"), "#ffd27a", 13); __etFlash(S, this.x, this.y - 8, 0xffd27a, 60); return } } catch (e) {}
  return D0.apply(this, arguments) }}
/* Manutenção (regenera com torreta de pé) */
{const U0 = Sd.prototype.update; Sd.prototype.update = function (time, dms) {
  const r = U0.apply(this, arguments);
  try { const m = this.classDef?.id === "DAN" && __hiR(this, "td_manut"), P = this.player;
    if (m && P && !P.dead && (this.__dnT || []).some(t => t.alive)) { this.__hiMa = (this.__hiMa || 0) + P.maxHp * .004 * m * Math.min(.05, (dms || 16) / 1e3); if (this.__hiMa >= 1) { const n = Math.floor(this.__hiMa); this.__hiMa -= n; P.heal(n) } } } catch (e) {}
  return r }}
/* Fúria de Pirata (+30% de Fúria ganha) e Sem Armadura (a armadura vestida vai para a mochila) */
{const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments), S = this;
  try { if (S.classDef?.id === "SCARPS") { const R0 = S.resource; if (R0?.gain && !R0.__scF) { R0.__scF = 1; const g0 = R0.gain; R0.gain = function (n) { return g0.call(this, R0.type === "fury" && n > 0 ? n * 1.3 : n) } }
    S.time.delayedCall(60, () => { try { const I = S.inventory; I?.equipment?.armor && I.unequip("armor") } catch (e) {} }) } } catch (e) {}
  return r }}
window.__hiDbg = { fe, pe, Ps, ET: __ET, Ye, SPX: __SPX, Wt };   // testes (QA)
