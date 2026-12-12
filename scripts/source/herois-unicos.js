/* ══ Heróis únicos do Infinito: identidade própria do Capitão Scarps e do Dan (p216.317) ═══════════════════════════
   Os dois rodam por baixo nas vagas da classe BERSERKER, mas nada do Samurai aparece com eles: cada um tem o próprio
   recurso (Scarps: Fúria — enche batendo e apanhando, ≥ 50 dá +20% de dano; Dan: Vapor — se recupera sozinho), os
   próprios nomes, descrições e ícones de habilidades (inclusive as ativas da árvore) e a própria árvore do Infinito
   (os dois ramos e os 24 nós com nome, texto e ícone deles). Tudo é trocado na hora em que a partida (ou o Refúgio,
   ou a tela de escolha) abre com o herói, e volta ao Samurai nos outros. */
const __HU = {};
{
  const L = (a, b, c) => [a, b, c ?? a];
  __HU.scarps = {
    name: "Capitão Scarps", cls: "Berserker",
    res: { type: "fury", name: "Fúria", max: 100, regen: -5, color: 0xc8402a },
    resTxt: ["Fúria", "Fury", "Furia"],
    ab: {
      IAIJUTSU: { n: L("Âncora Pesada", "Heavy Anchor", "Ancla Pesada"), d: L("Golpe pesado com a âncora: dano alto e faz sangrar por 3 s.", "A heavy anchor blow: high damage and bleeding for 3 s.", "Golpe pesado con el ancla: daño alto y sangrado durante 3 s."), ic: "icon-scarps-ancora" },
      KIAI: { n: L("Grito de Abordagem", "Boarding Roar", "Grito de Abordaje"), d: L("+20% de crítico e +4 de defesa por 5 s e recupera 25 de Fúria.", "+20% crit and +4 defense for 5 s, and restores 25 Fury.", "+20% de crítico y +4 de defensa durante 5 s y recupera 25 de Furia."), ic: "icon-scarps-grito" },
      MIKIRI: { n: L("Casco Firme", "Steady Hull", "Casco Firme"), d: L("+10 de defesa por 3 s e o próximo golpe vira contra-ataque.", "+10 defense for 3 s and your next blow becomes a counter.", "+10 de defensa durante 3 s y tu próximo golpe es un contraataque."), ic: "icon-scarps-casco" },
      KAZE_GIRI: { n: L("Arrastão", "Dragnet", "Arrastre"), d: L("Avança arrastando a âncora e acerta todos no caminho.", "Charges forward dragging the anchor, hitting everyone in the way.", "Avanza arrastrando el ancla y golpea a todos en el camino."), ic: "icon-scarps-arrastao" },
      TSUMUJI: { n: L("Redemoinho de Corrente", "Chain Whirlpool", "Remolino de Cadena"), d: L("Gira a âncora presa na corrente e acerta todos ao redor.", "Spins the anchor on its chain, hitting everyone around.", "Gira el ancla en su cadena y golpea a todos alrededor."), ic: "icon-scarps-corrente" },
      KAISHAKU: { n: L("Fúria do Capitão", "Captain's Fury", "Furia del Capitán"), d: L("Seis golpes de âncora num instante; inimigos com pouca vida sofrem dano ×4.", "Six anchor blows in an instant; enemies at low life take ×4 damage.", "Seis golpes de ancla en un instante; enemigos con poca vida reciben daño ×4."), ic: "icon-scarps-furia" },
    },
    tree: {
      d: { n: L("Caminho do Convés", "Way of the Deck", "Camino de la Cubierta"), s: L("Bloquear e resistir; aguentar a tempestade e devolver o golpe.", "Block and endure; weather the storm and strike back.", "Bloquear y resistir; aguantar la tormenta y devolver el golpe.") },
      a: { n: L("Tempestade de Ferro", "Iron Storm", "Tormenta de Hierro"), s: L("A âncora no centro, com armas pesadas e golpes de abordagem nos lados.", "The anchor at the center, with heavy weapons and boarding blows on the sides.", "El ancla en el centro, con armas pesadas y golpes de abordaje a los lados.") },
      nodes: {
        bd_resp: [L("Fôlego de Marujo", "Sailor's Breath", "Aliento de Marinero"), L("Parado ou bloqueando, regenera 0,5 / 1 / 1,5% da vida por segundo", "Standing still or blocking, regenerates 0.5 / 1 / 1.5% life per second", "Quieto o bloqueando, regenera 0,5 / 1 / 1,5% de vida por segundo"), "icon-scarps-rum"],
        bd_kam: [L("Pé no Convés", "Sea Legs", "Pie en Cubierta"), L("+15 / 30% de defesa nos 2 s depois de atacar", "+15 / 30% defense for 2 s after attacking", "+15 / 30% de defensa durante 2 s tras atacar"), "icon-scarps-casco"],
        bd_pes: [L("Passo de Gávea", "Crow's Nest Step", "Paso de Gavia"), L("O dash fica invulnerável por mais 0,15 / 0,3 s", "Dash stays invulnerable for 0.15 / 0.3 s longer", "El dash es invulnerable 0,15 / 0,3 s más")],
        bd_apa: [L("Bloqueio de Âncora", "Anchor Block", "Bloqueo de Ancla"), L("Janela de 0,4 s: o golpe recebido é anulado e devolvido com a âncora; recarga 8 s (II: 6 s)", "0.4 s window: the incoming blow is negated and answered with the anchor; cooldown 8 s (II: 6 s)", "Ventana de 0,4 s: el golpe recibido se anula y se devuelve con el ancla; recarga 8 s (II: 6 s)")],
        bd_kiai: [L("Grito Inabalável", "Unshaken Roar", "Grito Inquebrantable"), L("O Grito de Abordagem remove lentidão e atordoamento", "Boarding Roar removes slows and stuns", "El Grito de Abordaje elimina la lentitud y el aturdimiento"), "icon-scarps-grito"],
        bd_apap: [L("Bloqueio Perfeito", "Perfect Block", "Bloqueo Perfecto"), L("O contra-ataque do Bloqueio é uma Âncora Pesada sem gastar recarga", "The Block counter is a free Heavy Anchor that costs no cooldown", "El contraataque del Bloqueo es un Ancla Pesada que no gasta recarga"), "icon-scarps-ancora"],
        bd_disc: [L("Disciplina de Bordo", "Ship's Discipline", "Disciplina de a Bordo"), L("O Grito de Abordagem também dá um escudo de 10 / 20% da vida", "Boarding Roar also grants a shield of 10 / 20% life", "El Grito de Abordaje también da un escudo del 10 / 20% de la vida")],
        bd_mente: [L("Mar Calmo", "Calm Sea", "Mar en Calma"), L("Cada bloqueio cura 5% e renova o escudo do Grito", "Each block heals 5% and renews the Roar shield", "Cada bloqueo cura un 5% y renueva el escudo del Grito")],
        bd_jur: [L("Juramento Pirata", "Pirate's Oath", "Juramento Pirata"), L("Abaixo de 30% de vida, dano recebido −50% por 5 s (uma vez por sala)", "Below 30% life, damage taken −50% for 5 s (once per room)", "Por debajo del 30% de vida, daño recibido −50% durante 5 s (una vez por sala)")],
        bd_mon: [L("Casco de Ferro", "Iron Hull", "Casco de Hierro"), L("Ganha a ativa Casco de Ferro: −60% de dano por 4 s, e quem bate em você queima", "Gain the Iron Hull active: −60% damage for 4 s, and attackers burn", "Obtienes la activa Casco de Hierro: −60% de daño durante 4 s, y quien te golpea arde")],
        bd_n1: [L("Pele de Sal", "Salt Skin", "Piel de Sal"), L("Dano recebido ×0,85 por grau", "Damage taken ×0.85 per grade", "Daño recibido ×0,85 por grado")],
        bd_n2: [L("Fôlego Profundo", "Deep Breath", "Aliento Profundo"), L("A cura do Fôlego de Marujo ×1,5 por grau", "Sailor's Breath healing ×1.5 per grade", "La curación del Aliento de Marinero ×1,5 por grado"), "icon-scarps-rum"],
        ba_afi: [L("Ponta Afiada", "Sharpened Fluke", "Punta Afilada"), L("+5 / 10 / 15% de crítico", "+5 / 10 / 15% critical chance", "+5 / 10 / 15% de crítico"), "icon-scarps-ancora"],
        ba_peso: [L("Peso da Âncora", "Anchor Weight", "Peso del Ancla"), L("Golpes pesados (habilidades de impacto) +15 / 30 / 45% de dano", "Heavy blows (impact abilities) +15 / 30 / 45% damage", "Golpes pesados (habilidades de impacto) +15 / 30 / 45% de daño")],
        ba_tsu: [L("Ida e Volta", "Swing and Return", "Ida y Vuelta"), L("A âncora vai e volta na corrente; recarga 7 s", "The anchor swings out and back on its chain; cooldown 7 s", "El ancla va y vuelve en la cadena; recarga 7 s"), "icon-scarps-corrente"],
        ba_terr: [L("Âncora ao Fundo", "Drop Anchor", "Ancla al Fondo"), L("Crava a âncora no chão: área de 3 m, derruba; recarga 10 s", "Slams the anchor into the ground: 3 m area, knocks down; cooldown 10 s", "Clava el ancla en el suelo: área de 3 m, derriba; recarga 10 s"), "icon-scarps-ancora"],
        ba_marca: [L("Marca do Gancho", "Hook Mark", "Marca del Gancho"), L("Golpes marcam; 3 marcas causam sangramento por 4 s", "Hits mark; 3 marks cause bleeding for 4 s", "Los golpes marcan; 3 marcas causan sangrado durante 4 s")],
        ba_mil: [L("Mil Ganchos", "Thousand Hooks", "Mil Ganchos"), L("A volta da âncora consome as marcas: +40% de dano por marca", "The anchor's return consumes marks: +40% damage per mark", "La vuelta del ancla consume las marcas: +40% de daño por marca")],
        ba_saku: [L("Fundo em Brasa", "Burning Seabed", "Fondo en Brasas"), L("A Âncora ao Fundo racha o chão e deixa lava por 4 s", "Drop Anchor cracks the ground and leaves lava for 4 s", "Ancla al Fondo agrieta el suelo y deja lava durante 4 s")],
        ba_kaze: [L("Arrastão Duplo", "Double Dragnet", "Arrastre Doble"), L("O Arrastão acerta duas vezes", "Dragnet hits twice", "El Arrastre golpea dos veces"), "icon-scarps-arrastao"],
        ba_iai: [L("Âncora Relâmpago", "Lightning Anchor", "Ancla Relámpago"), L("A Âncora Pesada atravessa e marca todos que toca", "Heavy Anchor pierces and marks everyone it touches", "El Ancla Pesada atraviesa y marca a todos los que toca"), "icon-scarps-ancora"],
        ba_batto: [L("Primeira Abordagem", "First Boarding", "Primer Abordaje"), L("O primeiro golpe em cada sala é crítico ×3", "The first hit in each room is a ×3 critical", "El primer golpe en cada sala es crítico ×3"), "icon-scarps-furia"],
        ba_n1: [L("Fio do Gancho", "Hook's Edge", "Filo del Gancho"), L("Dano crítico ×1,35 por grau", "Critical damage ×1.35 per grade", "Daño crítico ×1,35 por grado"), "icon-scarps-furia"],
        ba_n2: [L("Grito de Guerra", "War Roar", "Grito de Guerra"), L("Durante o Grito de Abordagem, dano ×1,2 por grau", "During Boarding Roar, damage ×1.2 per grade", "Durante el Grito de Abordaje, daño ×1,2 por grado"), "icon-scarps-grito"],
      },
    },
  };
  __HU.dan = {
    name: "Dan", cls: "Tinkerer",
    res: { type: "steam", name: "Vapor", max: 100, regen: 12, color: 0xd8d0c0 },
    resTxt: ["Vapor", "Steam", "Vapor"],
    ab: {},   // as habilidades do Dan vêm de dan.js (__DN_AB)
    tree: {
      d: { n: L("Oficina de Campo", "Field Workshop", "Taller de Campo"), s: L("Proteções, reparos e torretas: segurar a linha enquanto a máquina trabalha.", "Shields, repairs and turrets: hold the line while the machine works.", "Protecciones, reparaciones y torretas: aguantar mientras la máquina trabaja.") },
      a: { n: L("Engenharia Pesada", "Heavy Engineering", "Ingeniería Pesada"), s: L("Ferramentas pesadas no centro, com máquinas de impacto nos lados.", "Heavy tools at the center, with impact machines on the sides.", "Herramientas pesadas en el centro, con máquinas de impacto a los lados.") },
      nodes: {
        bd_resp: [L("Manutenção", "Maintenance", "Mantenimiento"), L("Parado ou bloqueando, ele se conserta: regenera 0,5 / 1 / 1,5% da vida por segundo", "Standing still or blocking, he patches himself up: regenerates 0.5 / 1 / 1.5% life per second", "Quieto o bloqueando, se repara: regenera 0,5 / 1 / 1,5% de vida por segundo"), "icon-dan-chave"],
        bd_kam: [L("Postura de Bancada", "Workbench Stance", "Postura de Banco"), L("+15 / 30% de defesa nos 2 s depois de atacar", "+15 / 30% defense for 2 s after attacking", "+15 / 30% de defensa durante 2 s tras atacar"), "icon-dan-manopla"],
        bd_pes: [L("Botas a Vapor", "Steam Boots", "Botas a Vapor"), L("O dash fica invulnerável por mais 0,15 / 0,3 s", "Dash stays invulnerable for 0.15 / 0.3 s longer", "El dash es invulnerable 0,15 / 0,3 s más"), "icon-dan-ab-vapor"],
        bd_apa: [L("Escudo de Sucata", "Scrap Shield", "Escudo de Chatarra"), L("Janela de 0,4 s: o golpe recebido é anulado e devolvido com a chave; recarga 8 s (II: 6 s)", "0.4 s window: the incoming blow is negated and answered with the wrench; cooldown 8 s (II: 6 s)", "Ventana de 0,4 s: el golpe recibido se anula y se devuelve con la llave; recarga 8 s (II: 6 s)")],
        bd_kiai: [L("Torreta Estável", "Steady Turret", "Torreta Estable"), L("Montar a Torreta Gatling remove lentidão e atordoamento", "Building the Gatling Turret removes slows and stuns", "Montar la Torreta Gatling elimina la lentitud y el aturdimiento"), "icon-dan-ab-torreta"],
        bd_apap: [L("Contragolpe Mecânico", "Mechanical Riposte", "Contragolpe Mecánico"), L("O contra-ataque do Escudo de Sucata é uma Chave Certeira sem gastar recarga", "The Scrap Shield counter is a free True Wrench that costs no cooldown", "El contraataque del Escudo de Chatarra es una Llave Certera que no gasta recarga"), "icon-dan-ab-golpe"],
        bd_disc: [L("Chapa de Proteção", "Armor Plating", "Placa de Protección"), L("Montar a Torreta Gatling também dá um escudo de 10 / 20% da vida", "Building the Gatling Turret also grants a shield of 10 / 20% life", "Montar la Torreta Gatling también da un escudo del 10 / 20% de la vida")],
        bd_mente: [L("Engrenagem Calma", "Calm Gears", "Engranaje Sereno"), L("Cada bloqueio cura 5% e renova o escudo da torreta", "Each block heals 5% and renews the turret shield", "Cada bloqueo cura un 5% y renueva el escudo de la torreta")],
        bd_jur: [L("Válvula de Emergência", "Emergency Valve", "Válvula de Emergencia"), L("Abaixo de 30% de vida, dano recebido −50% por 5 s (uma vez por sala)", "Below 30% life, damage taken −50% for 5 s (once per room)", "Por debajo del 30% de vida, daño recibido −50% durante 5 s (una vez por sala)")],
        bd_mon: [L("Blindagem Rebitada", "Riveted Armor", "Blindaje Remachado"), L("Ganha a ativa Blindagem Rebitada: −60% de dano por 4 s, e quem bate em você é queimado pelo vapor", "Gain the Riveted Armor active: −60% damage for 4 s, and attackers are scalded by steam", "Obtienes la activa Blindaje Remachado: −60% de daño durante 4 s, y quien te golpea se quema con el vapor")],
        bd_n1: [L("Couro Curtido", "Tanned Leather", "Cuero Curtido"), L("Dano recebido ×0,85 por grau", "Damage taken ×0.85 per grade", "Daño recibido ×0,85 por grado")],
        bd_n2: [L("Lubrificação", "Lubrication", "Lubricación"), L("A cura da Manutenção ×1,5 por grau", "Maintenance healing ×1.5 per grade", "La curación del Mantenimiento ×1,5 por grado"), "icon-dan-chave"],
        ba_afi: [L("Calibragem", "Calibration", "Calibración"), L("+5 / 10 / 15% de crítico", "+5 / 10 / 15% critical chance", "+5 / 10 / 15% de crítico"), "icon-dan-boca"],
        ba_peso: [L("Torque Máximo", "Maximum Torque", "Torque Máximo"), L("Golpes pesados (habilidades de impacto) +15 / 30 / 45% de dano", "Heavy blows (impact abilities) +15 / 30 / 45% damage", "Golpes pesados (habilidades de impacto) +15 / 30 / 45% de daño"), "icon-dan-pistao"],
        ba_tsu: [L("Chave Bumerangue", "Boomerang Wrench", "Llave Bumerán"), L("Arremessa a chave, que vai e volta; recarga 7 s", "Throws the wrench out and back; cooldown 7 s", "Lanza la llave, que va y vuelve; recarga 7 s"), "icon-dan-chave"],
        ba_terr: [L("Martelo Sísmico", "Seismic Hammer", "Martillo Sísmico"), L("Golpe no chão: área de 3 m, derruba; recarga 10 s", "Ground slam: 3 m area, knocks down; cooldown 10 s", "Golpe al suelo: área de 3 m, derriba; recarga 10 s"), "icon-dan-martelo"],
        ba_marca: [L("Parafuso Marcador", "Marking Bolt", "Tornillo Marcador"), L("Golpes cravam parafusos; 3 parafusos causam sangramento por 4 s", "Hits drive in bolts; 3 bolts cause bleeding for 4 s", "Los golpes clavan tornillos; 3 tornillos causan sangrado durante 4 s")],
        ba_mil: [L("Desmontagem", "Dismantle", "Desmontaje"), L("A volta da Chave Bumerangue arranca os parafusos: +40% de dano por parafuso", "The Boomerang Wrench's return rips out the bolts: +40% damage per bolt", "La vuelta de la Llave Bumerán arranca los tornillos: +40% de daño por tornillo")],
        ba_saku: [L("Caldeira Rompida", "Burst Boiler", "Caldera Rota"), L("O Martelo Sísmico rompe uma caldeira e deixa metal derretido no chão por 4 s", "Seismic Hammer bursts a boiler and leaves molten metal on the ground for 4 s", "El Martillo Sísmico revienta una caldera y deja metal fundido en el suelo durante 4 s")],
        ba_kaze: [L("Constructo Turbinado", "Turbo Construct", "Constructo Turbo"), L("Montar o Constructo solta uma rajada cortante à sua frente", "Building the Construct releases a cutting blast ahead of you", "Montar el Constructo suelta una ráfaga cortante delante de ti"), "icon-dan-ab-constructo"],
        ba_iai: [L("Chave Perfurante", "Piercing Wrench", "Llave Perforante"), L("A Chave Certeira atravessa e marca todos que toca", "True Wrench pierces and marks everyone it touches", "La Llave Certera atraviesa y marca a todos los que toca"), "icon-dan-ab-golpe"],
        ba_batto: [L("Primeiro Aperto", "First Turn", "Primer Apriete"), L("O primeiro golpe em cada sala é crítico ×3", "The first hit in each room is a ×3 critical", "El primer golpe en cada sala es crítico ×3"), "icon-dan-eletrica"],
        ba_n1: [L("Precisão de Relojoeiro", "Watchmaker's Precision", "Precisión de Relojero"), L("Dano crítico ×1,35 por grau", "Critical damage ×1.35 per grade", "Daño crítico ×1,35 por grado"), "icon-dan-eletrica"],
        ba_n2: [L("Fogo de Cobertura", "Covering Fire", "Fuego de Cobertura"), L("Logo depois de montar a Torreta Gatling, dano ×1,2 por grau", "Right after building the Gatling Turret, damage ×1.2 per grade", "Justo después de montar la Torreta Gatling, daño ×1,2 por grado"), "icon-dan-ab-torreta"],
      },
    },
  };
  /* originais do Samurai (para voltar) */
  const T = __ET.BERSERKER, O = { res: pe.BERSERKER.resource, tree: { d: { n: T.d.n, s: T.d.s }, a: { n: T.a.n, s: T.a.s } }, nodes: {}, ab: {} };
  for (const side of ["d", "a"]) for (const n of T[side].nodes) O.nodes[n.id] = { n: n.n, d: n.d, ic: n.ic };
  for (const id of ["IAIJUTSU", "KIAI", "MIKIRI", "KAZE_GIRI", "TSUMUJI", "KAISHAKU"]) { const d = Ye[id]; d && (O.ab[id] = { name: d.name, desc: d.desc, icon: d.icon, en: [_s["abn." + id], _s["abd." + id]], es: [Io["abn." + id], Io["abd." + id]] }) }
  const ETAB = {};   // habilidades ativas da árvore: id → nó
  try { for (const [id, nid] of __ETABD) ETAB[nid] = id } catch (e) {}
  __HU.cur = null;
  __HU.apply = function (who) {
    __HU.cur = who || null;
    const P = who ? __HU[who] : null, lg = { pt: 0, en: 1, es: 2 };
    pe.BERSERKER.resource = P ? { ...P.res } : O.res;
    try { if (P) for (const k in Rs) Rs[k]["res." + P.res.type] = P.resTxt[lg[k] ?? 1] } catch (e) {}
    for (const side of ["d", "a"]) { const src = P ? P.tree[side] : O.tree[side]; T[side].n = src.n; T[side].s = src.s }
    for (const side of ["d", "a"]) for (const n of T[side].nodes) { const o = O.nodes[n.id], p = P?.tree.nodes[n.id];
      n.n = p ? p[0] : o.n; n.d = p ? p[1] : o.d; n.ic = p?.[2] || o.ic;
      const ab = ETAB[n.id]; if (ab) { try { _s["abn." + ab] = n.n[1]; Io["abn." + ab] = n.n[2]; _s["abd." + ab] = n.d[1]; Io["abd." + ab] = n.d[2]; const d = Ye[ab]; d && p?.[2] && (d.icon = p[2]); d && !p && o.ic && (d.icon = o.ic) } catch (e) {} } }
    for (const id in O.ab) { const d = Ye[id], o = O.ab[id], a = P?.ab?.[id]; if (!d) continue;
      if (a) { d.name = a.n[0]; d.desc = a.d[0]; d.icon = a.ic; try { _s["abn." + id] = a.n[1]; _s["abd." + id] = a.d[1]; Io["abn." + id] = a.n[2]; Io["abd." + id] = a.d[2] } catch (e) {} }
      else if (who !== "dan") { d.name = o.name; d.desc = o.desc; d.icon = o.icon; try { _s["abn." + id] = o.en[0]; _s["abd." + id] = o.en[1]; Io["abn." + id] = o.es[0]; Io["abd." + id] = o.es[1] } catch (e) {} } }
  };
  const who = S => { try { return window.__danOn || __dnOn(S) ? "dan" : __scOn(S) ? "scarps" : null } catch (e) { return null } };
  /* antes do create (o recurso nasce no create) e depois (dan.js/scarps.js ajustam nomes no create deles) */
  for (const K of [Sd, Fl]) {const C0 = K.prototype.create; K.prototype.create = function () { const w = who(this); try { __HU.apply(w) } catch (e) {}
    const r = C0.apply(this, arguments); try { __HU.apply(w) } catch (e) {} return r }}
  {const C0 = bl.prototype.create; bl.prototype.create = function () { try { __HU.apply(null) } catch (e) {} return C0.apply(this, arguments) }}
  {const R0 = bl.prototype.refreshDetails; bl.prototype.refreshDetails = function () {
    const c = fe[this.selected], w = c === "SCARPS" ? "scarps" : c === "DAN" ? "dan" : null;
    if (w) { __HU.apply(w); w === "dan" && __dnAbSet(!0) }
    try { const r = R0.apply(this, arguments);
      try { if (w) this.resTxt?.setText((__HU[w].cls + "  ·  " + __L3("RECURSO", "RESOURCE", "RECURSO") + ": " + __L3(...__HU[w].resTxt)).toUpperCase()) } catch (e) {}
      return r } finally { if (w) { w === "dan" && __dnAbSet(!1); __HU.apply(null) } } }}
}
/* cartão do espaço salvo do Infinito: o Dan e o capitão aparecem com o desenho deles (folhas em alta: 2/3 da escala) */
{const S0 = $o.prototype.showSaveSelect; $o.prototype.showSaveSelect = function (i, t) {
  const r = S0.apply(this, arguments);
  try { if (i !== "endless") return r; const P = this.subPanel, cards = (this.subButtons || []).filter(b => b.card);
    cards.forEach((b, idx) => { const sl = ke[idx], key = localStorage.getItem("depthgate:dan:inf:" + sl) === "1" ? "mk4b-berserker-dan" : localStorage.getItem("depthgate:scarps:inf:" + sl) === "1" ? "mk4b-berserker-scarps" : null;
      if (!key || !P) return; const c = b.card, sp = P.list.find(o => o.type === "Sprite" && Math.abs(o.x - (c.x + c.w / 2)) < 3 && /^mk4b-berserker/.test(o.texture?.key || "")); if (!sp) return;
      const sc = sp.scaleX, go = () => { if (!sp.active || !this.textures.exists(key)) return; __dnSheet(this, key); sp.setTexture(key, 0).setScale(sc * 128 / 192); this.anims.exists(key + "-idle") ? sp.play(key + "-idle") : sp.anims.stop() };
      this.textures.exists(key) ? go() : __hReload(this, key, go) }) } catch (e) {}
  return r }}
