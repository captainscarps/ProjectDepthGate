/* ══ Códice: heróis extras do Modo Infinito + aba EXTRAS (NPCs) + chefes novos no Bestiário (p216.381) ══════════════ */
{
  const __L3x = (pt, en) => __L3(pt, en, en);
  const T3 = (a) => __L3x(a[0], a[1], a[1]);

  /* ── 1. Heróis extras na seção HERÓIS ── */
  const mkHero = (o) => ({
    id: o.id, extra: true, spriteKey: o.spriteKey,
    get name() { return Array.isArray(o.name) ? T3(o.name) : o.name }, get subtitle() { return T3(o.sub) }, get era() { return T3(o.era) },
    get dimension() { return T3(o.dim) }, get role() { return T3(o.role) }, get weapon() { return T3(o.weapon) },
    get lore() { return T3(o.lore) }, get motivation() { return T3(o.mot) }, get abilities() { return o.ab.map(T3) }
  });
  __CODEX_HEROES.some(h => h.id === "SCARPS") || __CODEX_HEROES.push(mkHero({
    id: "SCARPS", name: ["Capitão Scarps", "Captain Scarps"], spriteKey: "mk4b-scarps",
    sub: ["Corsário & Âncora Pesada", "Corsair & Heavy Anchor"],
    era: ["Os mares do Corvo do Mar", "The seas of the Sea Raven"],
    dim: ["Modo Infinito — herói exclusivo", "Endless Mode — exclusive hero"],
    role: ["Combate corpo a corpo, Fúria & Saque", "Melee combat, Fury & Plunder"],
    weapon: ["Âncora de navio, barris de pólvora & papagaio caçador de ouro", "Ship's anchor, powder kegs & a gold-fetching parrot"],
    lore: ["O mar é dele — e todo o ouro que brilha nele também. Scarps luta sem armadura, no peito e no grito: quanto mais abate, mais a Fúria sobe e mais o sangue esquenta. O papagaio que o acompanha voa atrás de cada moeda caída, e o capitão fica com 15% a mais de ouro em tudo o que recolhe.",
      "The sea is his, and so is all the gold that glitters in it. Scarps fights without armour, on nerve and a roar: the more he kills, the higher his Fury climbs. His parrot flies after every fallen coin, and the captain keeps 15% more of all the gold he gathers."],
    mot: ["Só entra para a tripulação do Modo Infinito quem termina a missão do Corvo do Mar sem morrer.", "Only those who finish the Sea Raven mission without dying can sign him on for Endless Mode."],
    ab: [["Âncora Pesada: golpe em arco com a âncora que arremessa os inimigos para longe.", "Heavy Anchor: an arcing anchor blow that hurls enemies back."],
      ["Barril de Pólvora: lança um barril que explode em área.", "Powder Keg: throws a keg that explodes in an area."],
      ["Arrastão: investida em linha reta que varre quem estiver no caminho.", "Dragnet: a straight charge that sweeps aside everything in the way."]]
  }));
  __CODEX_HEROES.some(h => h.id === "DAN") || __CODEX_HEROES.push(mkHero({
    id: "DAN", name: "Dan", spriteKey: "mk4b-dan",
    sub: ["Mecânico & Inventor", "Mechanic & Inventor"],
    era: ["Industrial City", "Industrial City"],
    dim: ["Modo Infinito — herói exclusivo", "Endless Mode — exclusive hero"],
    role: ["Construtor: torretas, constructo & exoesqueleto", "Builder: turrets, construct & exoskeleton"],
    weapon: ["Chave inglesa, bombas, metralhadora de torreta & Vapor", "Wrench, bombs, turret gatling & Steam"],
    lore: ["Se quebrou, ele conserta. Se não quebrou, ele melhora. Dan não luta sozinho: monta torretas no meio do combate, ergue um constructo de aço e, no auge, veste um exoesqueleto a vapor. A sucata que move tudo isso vem de desmontar equipamentos.",
      "If it broke, he fixes it. If it didn't, he improves it. Dan never fights alone: he builds turrets mid-fight, raises a steel construct and, at his peak, climbs into a steam exoskeleton. The scrap that fuels it all comes from dismantling gear.",
      "Si se rompió, lo arregla. Si no, lo mejora. Dan nunca lucha solo: monta torretas en pleno combate, levanta un constructo de acero y, en su apogeo, se enfunda un exoesqueleto de vapor. La chatarra que lo mueve todo sale de desmontar equipo."],
    mot: ["Salvar a cidade onde nasceu. Quem vence o Golem de Ferro ao lado dele na Industrial City o leva para o Modo Infinito.", "To save the city where he was born. Those who beat the Iron Golem beside him in Industrial City take him into Endless Mode."],
    ab: [["Chave Certeira: golpe pesado de chave inglesa em arco.", "Sure Wrench: a heavy wrench swing in an arc."],
      ["Torreta Gatling: instala uma torreta de tiro rápido (gasta sucata).", "Gatling Turret: sets up a rapid-fire turret (costs scrap)."],
      ["Constructo: ergue um autômato de aço que luta ao seu lado (gasta sucata).", "Construct: raises a steel automaton to fight beside you (costs scrap)."]]
  }));

  /* ── 2. Aba EXTRAS: NPCs ── */
  const NPC = [
    { id: "ferreiro", n: ["Rafael, o Ferreiro", "Rafael the Blacksmith"], r: ["Mestre da forja do Refúgio, filho do Farias", "Forge master of the Refuge, son of Farias"],
      w: ["Forja do Refúgio", "The Refuge forge"], q: ["—", "—"],
      l: ["Quem bate o martelo na forja do Refúgio. Conserta e melhora o equipamento de quem volta das profundezas e formou o aprendiz Brokk.", "The one swinging the hammer at the Refuge forge. He mends and improves the gear of those who return from the depths, and he trained the apprentice Brokk."] },
    { id: "aprendiz", n: ["Brokk", "Brokk"], r: ["Aprendiz do ferreiro", "The blacksmith's apprentice"],
      w: ["Perdido nas Cavernas de Dorf", "Lost in the Dorf Caves"], q: ["Resgate de Brokk — recompensa: Martelo Rúnico de Brokk", "Rescue Brokk — reward: Brokk's Runic Hammer"],
      l: ["O aprendiz do ferreiro sumiu nas cavernas de Dorf atrás de minério. Quem o traz de volta vivo ganha o martelo dele e a gratidão do mestre.", "The smith's apprentice vanished into the Dorf caves chasing ore. Whoever brings him back alive earns his hammer, and his master's gratitude."] },
    { id: "herborista", n: ["Sarah", "Sarah"], r: ["Herborista do Refúgio", "Herbalist of the Refuge"],
      w: ["Refúgio", "The Refuge"], q: ["—", "—"],
      l: ["Cuida das ervas e dos feridos do Refúgio. Reconhece uma folha pelo cheiro e uma ferida pelo olhar.", "Tends the herbs and the wounded of the Refuge. She knows a leaf by its smell and a wound by a glance."] },
    { id: "farias", n: ["Farias", "Farias"], r: ["Dono da taverna", "Tavern owner"],
      w: ["Taverna do Refúgio", "The Refuge tavern"], q: ["A Primeira Espada", "The First Sword"],
      l: ["Antes de servir cerveja foi o mercenário Mão-de-Ferro. Hoje guarda a taverna e uma história de espadas que só conta a quem prova ser digno.", "Before pouring ale he was the mercenary Iron-Hand. Now he keeps the tavern, and a tale of swords he only tells to those who prove worthy."] },
    { id: "maria", n: ["Maria", "Maria"], r: ["Garçonete da taverna", "Tavern waitress"],
      w: ["Taverna do Refúgio", "The Refuge tavern"], q: ["—", "—"],
      l: ["Corre entre as mesas da taverna com a bandeja cheia e os ouvidos abertos. Sabe de tudo o que se fala no Refúgio.", "She darts between tavern tables with a full tray and open ears. She knows everything said in the Refuge."] },
    { id: "gaspar", n: ["Gaspar", "Gaspar"], r: ["Antigo parceiro do Farias", "Farias's former partner"],
      w: ["Lago Congelado, na Cidadela Glacial", "The Frozen Lake, in the Glacial Citadel"], q: ["A Primeira Espada", "The First Sword"],
      l: ["Lutou ao lado do Farias nos tempos de mercenário e ficou para trás numa descida que deu errado. Guarda a espada que o ferreiro forjou quando menino, à espera de quem a venha buscar.", "He fought beside Farias in the mercenary days and was left behind in a descent that went wrong. He keeps the sword the blacksmith forged as a boy, waiting for someone to come for it."] },
    { id: "olivia", n: ["Olivia", "Olivia"], r: ["A menina da forja", "The girl at the forge"],
      w: ["Ao redor da forja", "Around the forge"], q: ["—", "—"],
      l: ["Brinca em volta da forja com Mussarela, o cachorro branco, e Fumaça, a gata cinzenta. Ri alto até quando o Refúgio está em silêncio.", "She plays around the forge with Mussarela, the white dog, and Fumaça, the grey cat. She laughs out loud even when the Refuge is silent."] },
    { id: "alline", n: ["Alline", "Alline"], r: ["Elfa ruiva", "Red-haired elf"],
      w: ["Refúgio", "The Refuge"], q: ["Os Gatos da Alline — três gatos escondidos nas masmorras", "Alline's Cats — three cats hiding in the dungeons"],
      l: ["Seus três gatos fugiram para dentro das masmorras. Ela não pode ir atrás deles, então pede a quem desce que os procure.", "Her three cats fled into the dungeons. She cannot go after them, so she asks those who descend to look."] },
    { id: "carcereiro", n: ["Durgan", "Durgan"], r: ["O último carcereiro", "The last jailer"],
      w: ["Fortaleza", "The fortress"], q: ["Entrega o Elo de Durgan", "Hands over the Durgan Link"],
      l: ["Guardou as celas da fortaleza até não restar ninguém para prender. Ficou, porque alguém tinha de ficar com as chaves.", "He kept the fortress cells until no one was left to lock up. He stayed, because someone had to keep the keys."] },
    { id: "paje", n: ["O Pajé", "The Shaman"], r: ["O Último Xamã", "The Last Shaman"],
      w: ["Refúgio", "The Refuge"], q: ["Três objetos sagrados espalhados nas masmorras", "Three sacred objects scattered through the dungeons"],
      l: ["Último guardião de um povo antigo. Pede que lhe tragam os três objetos sagrados perdidos nas masmorras, antes que o ritual se apague para sempre.", "The last keeper of an ancient people. He asks for the three sacred objects lost in the dungeons, before the ritual is forgotten for good."] },
    { id: "menino", n: ["O Menino", "The Boy"], r: ["A criança perdida", "The lost child"],
      w: ["Perdido nas masmorras", "Lost in the dungeons"], q: ["Escolta: leve o menino em segurança", "Escort: bring the boy safely out"],
      l: ["Se perdeu longe de casa e não sabe voltar. Quem o escolta tem de protegê-lo: se ele cair, volta como um fantasma.", "He wandered far from home and cannot find the way back. Whoever escorts him must protect him: if he falls, he returns as a ghost."] },
    { id: "ziel", n: ["Ziel", "Ziel"], r: ["Fazendeiro", "Farmer"],
      w: ["Fazenda do Ziel, depois do lago", "Ziel's Farm, past the lake"], q: ["Cuida dos pets que procuram um dono", "Looks after the pets that need an owner"],
      l: ["Planta, colhe e conversa com os bichos como se fossem vizinhos. Nas placas dos cercados ele deixa escolher um companheiro de viagem, desde que o bicho concorde.", "He plants, harvests and talks to the animals as if they were neighbours. The signs on the pens let you choose a travelling companion, as long as the animal agrees."] },
    { id: "esposa", n: ["Dona Yonne", "Dona Yonne"], r: ["Esposa do Ziel", "Ziel's wife"],
      w: ["Na porta de casa, na fazenda", "At the farmhouse door"], q: ["—", "—"],
      l: ["Manda na casa, na horta e, quando preciso, no Ziel. Ninguém passa pela porta dela sem ouvir um conselho.", "She runs the house, the garden and, when needed, Ziel himself. No one passes her door without hearing some advice."] },
    { id: "dan", img: "assets/pixel-art/heroes-p/dan-p-calm.png", n: ["Dan", "Dan"], r: ["Engenheiro da Industrial City", "Engineer from Industrial City"],
      w: ["Coração da Floresta, em frente ao portal do Jardim Escondido", "Heart of the Forest, in front of the Hidden Garden portal"], q: ["O Engenheiro da Industrial City — recompensa: libera o herói Dan no Modo Infinito", "The Engineer of Industrial City — reward: unlocks the hero Dan in Endless Mode"],
      l: ["Atravessou o portal para pedir ajuda e ficou esperando na frente dele. Conhece cada rua da cidade e luta ao lado de quem topar voltar.", "He crossed the portal to ask for help and stayed waiting in front of it. He knows every street of the city and fights beside whoever agrees to go back."] },
    { id: "guardia", g: "REFUGIO", img: "assets/pixel-art/story/guardia-p-calm.png", n: ["A Guardiã", "The Guardian"], r: ["A voz do Coração da Floresta", "The voice of the Heart of the Forest"],
      w: ["Coração da Floresta", "Heart of the Forest"], q: ["Abre os portais e guarda o caminho de volta", "Opens the portals and keeps the way back"],
      l: ["Recebe os heróis depois de cada selo e sente quando a ferida do mundo se acalma. Fala pouco de si, e menos ainda do que perdeu.", "She greets the heroes after every seal and feels when the world's wound settles. She says little about herself, and less about what she lost."] },
    { id: "scarps", g: "REFUGIO", img: "assets/pixel-art/navio/scarps-p-talk.png", n: ["Capitão Scarps", "Captain Scarps"], r: ["Capitão do Corvo do Mar", "Captain of the Sea Raven"],
      w: ["Doca do Refúgio", "The Refuge dock"], q: ["O Corvo do Mar: quem termina sem morrer leva o capitão para o Modo Infinito", "The Sea Raven: finish without dying to sign him on for Endless Mode"],
      l: ["Perdeu o navio para o que subiu da fenda e ficou amarrado ao leme e ao orgulho. Pediu ajuda uma vez na vida, e foi esta.", "He lost his ship to what climbed out of the rift and stayed tied to the helm and to his pride. He has asked for help once in his life, and this was it."] },
    { id: "mercador", g: "REFUGIO", img: "assets/pixel-art/npc/mercador-p-talk.png", n: ["Mercador Encapuzado", "Hooded Merchant"], r: ["Vendedor de uma lâmina só", "Seller of a single blade"],
      w: ["Aparece nas masmorras, sem aviso", "Appears in the dungeons, unannounced"], q: ["A Lâmina Faminta", "The Hungry Blade"],
      l: ["Vende por sessenta moedas uma espada que fica mais forte a cada morte. Não aceita devolução, e não explica por quê.", "For sixty coins he sells a sword that grows stronger with every death. No refunds, and he won't say why."] },
    { id: "senhora", g: "REFUGIO", img: "assets/pixel-art/npc/velha-p-talk.png", n: ["A Senhora da Cabana", "The Lady of the Cabin"], r: ["Moradora da névoa", "She who lives in the mist"],
      w: ["Cabana na Névoa, Floresta da Cripta", "Cabin in the Mist, Crypt Forest"], q: ["A Velha da Cabana", "The Old Woman of the Cabin"],
      l: ["Faz tanto tempo que ninguém bate à porta dela que até a gentileza soa ensaiada. Oferece uma fruta a quem entra.", "It has been so long since anyone knocked that even her kindness sounds rehearsed. She offers fruit to whoever comes in."] },
    { id: "kiku", g: "KAGOSHIMA", img: "assets/pixel-art/kagoshima/rosto-kiku-1.png", n: ["Kiku", "Kiku"], r: ["Dona da Estalagem da Garça", "Owner of the Heron Inn"],
      w: ["Estalagem da Garça, Kagoshima", "Heron Inn, Kagoshima"], q: ["Laço dos Irmãos; por 20 de ouro, uma noite de descanso", "The Brothers' Bond; a night's rest for 20 gold"],
      l: ["Um hóspede dela sumiu de um quarto trancado por dentro, com a cama ainda quente. Ela não mexeu em nada, à espera de quem soubesse olhar.", "One of her guests vanished from a room locked from the inside, the bed still warm. She touched nothing, waiting for someone who knew how to look."] },
    { id: "genzo", g: "KAGOSHIMA", img: "assets/pixel-art/kagoshima/rosto-genzo-0.png", n: ["Genzo", "Genzo"], r: ["Comerciante do Empório", "Merchant of the Emporium"],
      w: ["Empório do Genzo, Kagoshima", "Genzo's Emporium, Kagoshima"], q: ["Os Fardos do Genzo", "Genzo's Bundles"],
      l: ["Tem de tudo, menos sorte. Quando o vento veio, os carregadores correram e os kappas acharam os tecidos bonitos.", "He has everything except luck. When the wind came the porters ran, and the kappas thought the cloth was pretty."] },
    { id: "hana", g: "KAGOSHIMA", img: "assets/pixel-art/npc/hana-p-talk.png", n: ["Hana", "Hana"], r: ["Casa de Chá da Lua", "Moon Tea House"],
      w: ["Casa de Chá, Kagoshima", "Tea house, Kagoshima"], q: ["Chá da Lua por 12 de ouro: recupera metade da vida", "Moon Tea for 12 gold: restores half your health"],
      l: ["A água do chá dela vem da nascente do monte. Doze moedas, e o corpo esquece metade das pancadas.", "Her tea water comes from the spring on the hill. Twelve coins, and the body forgets half the blows."] },
    { id: "jin", g: "KAGOSHIMA", img: "assets/pixel-art/kagoshima/rosto-jin-0.png", n: ["Jin", "Jin"], r: ["O guarda da ponte leste", "The guard of the east bridge"],
      w: ["Ponte leste, Kagoshima", "East bridge, Kagoshima"], q: ["Raízes Escuras", "Dark Roots"],
      l: ["Nove noites na ponte ouvindo gritos, sem mais homens para mandar. Continuou de pé, porque alguém tinha de estar ali.", "Nine nights on the bridge hearing screams, with no men left to send. He kept standing, because someone had to be there."] },
    { id: "enku", g: "KAGOSHIMA", img: "assets/pixel-art/kagoshima/rosto-enku-0.png", n: ["Mestre Enku", "Master Enku"], r: ["Monge do Santuário do Monte", "Monk of the Hill Shrine"],
      w: ["Santuário do Monte, Kagoshima", "Hill Shrine, Kagoshima"], q: ["Laço dos Irmãos: as três âncoras do vento", "The Brothers' Bond: the three wind anchors"],
      l: ["Conhece o Senhor Tengu do tempo em que ele protegia a cidade. Acende uma lanterna por cada morto, e guarda uma para ele também.", "He knew Lord Tengu when the tengu still protected the city. He lights a lantern for each of the dead, and keeps one for him too."] },
    { id: "taro", g: "KAGOSHIMA", img: "assets/pixel-art/kagoshima/rosto-taro-1.png", n: ["Taro", "Taro"], r: ["Pescador do cais do norte", "Fisherman of the north quay"],
      w: ["Cais do norte, Kagoshima", "North quay, Kagoshima"], q: ["A Roda Parada", "The Stopped Wheel"],
      l: ["Oito dias sem pescar, desde que a água escureceu. Diz que os kappas eram bichos educados antes de aprenderem a morder.", "Eight days without fishing, since the water turned dark. He says the kappas were well-mannered before they learned to bite."] },
    { id: "ume", g: "KAGOSHIMA", img: "assets/pixel-art/kagoshima/rosto-ume-0.png", n: ["Dona Ume", "Granny Ume"], r: ["Curandeira de casa", "Home healer"],
      w: ["Casa da Dona Ume, Kagoshima", "Granny Ume's house, Kagoshima"], q: ["Chá para a Dona Ume", "Tea for Granny Ume"],
      l: ["As pernas não sobem mais o monte, mas a memória sobe. O cheiro de um ramo de jardim a leva de volta ao próprio casamento.", "Her legs no longer climb the hill, but her memory does. The scent of a garden branch takes her back to her own wedding."] },
    { id: "sayo", g: "KAGOSHIMA", img: "assets/pixel-art/kagoshima/rosto-sayo-0.png", n: ["Sayo", "Sayo"], r: ["A menina da máscara de raposa", "The girl with the fox mask"],
      w: ["Bairro das Lanternas, Kagoshima", "Lantern District, Kagoshima"], q: ["A Máscara da Sayo", "Sayo's Mask"],
      l: ["Deixou a máscara do irmão no nicho do monte para a raposa cuidar dele. Quer a máscara de volta, e quer saber se a raposa está cuidando.", "She left her brother's mask in the hill niche so the fox would look after him. She wants the mask back, and wants to know if the fox is doing it."] },
    { id: "ren", g: "KAGOSHIMA", img: "assets/pixel-art/kagoshima/rosto-ren-1.png", n: ["Ren", "Ren"], r: ["O viajante de onze anos", "The traveler of eleven years"],
      w: ["Ponte do Bairro Antigo, Kagoshima", "Old District bridge, Kagoshima"], q: ["A Casa que Ninguém Aluga", "The House No One Rents"],
      l: ["Anda de cidade em cidade e diz que a curiosidade é o único vício que tem. A casa vazia do Bairro Antigo sabe o nome dele.", "He drifts from town to town and calls curiosity his only vice. The empty house in the Old District knows his name."] },
    { id: "ubira", g: "MATA", img: "assets/pixel-art/mata/rosto-ubira.png", n: ["Ubirajara", "Ubirajara"], r: ["Guerreiro e vigia da aldeia", "Warrior and watchman of the village"],
      w: ["O Lado Oculto da Floresta", "The Hidden Side of the Forest"], q: ["As Pedras que Falam", "The Stones That Speak"],
      l: ["Acordou de pé, sem saber há quanto tempo estava assim. Lembra do assobio e de um olho aberto dentro da cabeça, contando a gente.", "He woke up standing, not knowing for how long. He remembers the whistle, and an eye open inside his head, counting everyone."] },
    { id: "jaci", g: "MATA", img: "assets/pixel-art/mata/rosto-jaci.png", n: ["Jaci", "Jaci"], r: ["Tecelã", "Weaver"],
      w: ["Aldeia queimada, O Lado Oculto da Floresta", "Burned village, The Hidden Side of the Forest"], q: ["O que o Fogo Guardou", "What the Fire Kept"],
      l: ["Teceu no pano o que o Observador mandou esquecer, e ficou até o teto cair para que alguém visse o desenho.", "She wove into cloth what the Observer ordered her to forget, and stayed until the roof fell so that someone would see the pattern."] },
    { id: "potira", g: "MATA", img: "assets/pixel-art/mata/rosto-potira.png", n: ["Avó Potira", "Grandmother Potira"], r: ["A mais velha das três aldeias", "Eldest of the three villages"],
      w: ["Oca da Avó, O Lado Oculto da Floresta", "Grandmother's hut, The Hidden Side of the Forest"], q: ["As Contas de Potira; Passos Pequenos", "Potira's Beads; Small Footsteps"],
      l: ["Escondeu-se debaixo das esteiras quando o assobio passou. O ouvido ruim a salvou, e sobrou para ela lembrar quem era cada um.", "She hid under the mats when the whistle passed. Her bad hearing saved her, and it fell to her to remember who everyone was."] },
    { id: "taina", g: "MATA", img: "assets/pixel-art/mata/rosto-taina.png", n: ["Tainá", "Tainá"], r: ["Neta da Potira", "Potira's granddaughter"],
      w: ["O Lado Oculto da Floresta", "The Hidden Side of the Forest"], q: ["Passos Pequenos", "Small Footsteps"],
      l: ["Tapou os ouvidos com barro e fugiu sozinha. Nunca obedeceu ninguém, e foi isso que a manteve acordada.", "She plugged her ears with clay and ran off alone. She never obeyed anyone, and that is what kept her awake."] },
    { id: "caua", g: "MATA", img: "assets/pixel-art/mata/rosto-caua.png", n: ["Cauã", "Cauã"], r: ["Pescador do rio", "River fisherman"],
      w: ["Beira do rio, O Lado Oculto da Floresta", "Riverbank, The Hidden Side of the Forest"], q: ["A Água que Adoeceu", "The Water That Fell Ill"],
      l: ["Viu a Caipora chorar à noite, quando o olho piscava. Hoje devolve um peixe a cada pescaria, para agradecer.", "He saw the Caipora weep at night, whenever the eye blinked. Now he returns one fish from every catch, as thanks."] },
    { id: "alasdair", g: "DUNMERE", img: "assets/pixel-art/dunmere/rosto-alasdair.png", n: ["Lorde Alasdair", "Lord Alasdair"], r: ["Avô do Draven, senhor de Dunmere", "Draven's grandfather, lord of Dunmere"],
      w: ["Salão de Dunmere", "Hall of Dunmere"], q: ["O Último Portão — recompensa: Broche do Último Portão", "The Last Gate — reward: Brooch of the Last Gate"],
      l: ["Mantém o portão trancado e sabe quantos morreram do lado de fora: conta todas as noites e risca o número no braço da cadeira.", "He keeps the gate locked and knows how many died outside it: he counts them every night and scratches the number into the arm of his chair."] },
    { id: "maud", g: "DUNMERE", img: "assets/pixel-art/dunmere/rosto-maud.png", n: ["Capitã Maud", "Captain Maud"], r: ["Comandante da guarda", "Commander of the guard"],
      w: ["Pátio e muralha de Dunmere", "Courtyard and wall of Dunmere"], q: ["Treina a milícia e comanda o cerco", "Trains the militia and leads the siege"],
      l: ["Cumpre ordens e nunca disse que gosta delas. Fez soldados de pastores e padeiros em três dias.", "She follows orders and never said she likes them. In three days she made soldiers out of shepherds and bakers."] },
    { id: "ishbel", g: "DUNMERE", img: "assets/pixel-art/dunmere/rosto-ishbel.png", n: ["Ishbel", "Ishbel"], r: ["Voz dos refugiados", "Voice of the refugees"],
      w: ["Campo dos Refugiados, Dunmere", "Refugee Camp, Dunmere"], q: ["A Luz do Ewan", "Ewan's Light"],
      l: ["Quatro noites diante de um portão fechado, com o marido dormindo um sono que não é sono. Foi a primeira a cobrar do brasão o que ele devia.", "Four nights before a closed gate, her husband in a sleep that is not sleep. She was the first to ask the crest for what it owed."] },
    { id: "ewan", g: "DUNMERE", img: "assets/pixel-art/dunmere/rosto-ewan.png", n: ["Ewan", "Ewan"], r: ["Filho da Ishbel", "Ishbel's son"],
      w: ["Campo dos Refugiados e farol, Dunmere", "Refugee Camp and lighthouse, Dunmere"], q: ["A Luz do Ewan", "Ewan's Light"],
      l: ["Subiu sozinho ao farol da falésia porque achou que alguém precisava ver a luz de longe. Pergunta se há muitas camas na torre.", "He climbed to the cliff lighthouse on his own because he thought someone might need to see a light from afar. He asks if the tower has many beds."] },
    { id: "duncan", g: "DUNMERE", img: "assets/pixel-art/dunmere/rosto-duncan.png", n: ["Duncan", "Duncan"], r: ["Ferreiro de Dunmere", "Blacksmith of Dunmere"],
      w: ["Forja de Dunmere", "Forge of Dunmere"], q: ["A Espada do Duncan; a balista", "Duncan's Sword; the ballista"],
      l: ["Diz que ferro frio não mente. Preferia fazer enxadas, e quando a guerra acaba volta a fazê-las.", "He says cold iron does not lie. He would rather make hoes, and when the war is over he goes back to it."] },
    { id: "morag", g: "DUNMERE", img: "assets/pixel-art/dunmere/rosto-morag.png", n: ["Morag", "Morag"], r: ["A sineira", "The bell ringer"],
      w: ["Muralha oeste de Dunmere", "West wall of Dunmere"], q: ["O Sino Mudo", "The Silent Bell"],
      l: ["Ficou sem badalo e sem serviço. Com o sino de volta, a cidade sabe de que lado vem cada ataque.", "She was left with no clapper and no work. With the bell back, the town knows which side each attack is coming from."] },
    { id: "fergus", g: "DUNMERE", img: "assets/pixel-art/dunmere/rosto-fergus.png", n: ["Fergus", "Fergus"], r: ["Dono da Taverna do Corno Partido", "Owner of the Broken Horn Tavern"],
      w: ["Taverna do Corno Partido, Dunmere", "Broken Horn Tavern, Dunmere"], q: ["Ovelhas na Névoa; O Punho do Fergus", "Sheep in the Mist; Fergus's Fist"],
      l: ["Na casa dele as espadas ficam guardadas e as brigas são no tapete. Quem aguenta três rodadas ganha um amigo no pátio.", "In his house swords are put away and fights happen on the rug. Whoever lasts three rounds gains a friend in the courtyard."] },
    { id: "eirik", g: "DUNMERE", img: "assets/pixel-art/dunmere/rosto-eirik.png", n: ["Eirik", "Eirik"], r: ["O corvo que mudou de lado", "The raven who turned"],
      w: ["Acampamento da praia e pátio de Dunmere", "Beach camp and courtyard of Dunmere"], q: ["O Corvo que Mudou de Lado", "The Raven Who Turned"],
      l: ["Um rapaz dos Corvos de Ferro que perdeu a irmã e a vontade de atacar. Carrega um amuleto de osso que ela talhou.", "A boy of the Iron Ravens who lost his sister and his will to raid. He carries a bone amulet she carved."] },
  ];
  /* cada região começa numa página da esquerda; o lugar vago vira página de respiro */
  const GRP = { REFUGIO: ["MORADORES & ALIADOS", "RESIDENTS & ALLIES"], KAGOSHIMA: ["GENTE DE KAGOSHIMA", "PEOPLE OF KAGOSHIMA"], MATA: ["GENTE DA MATA", "PEOPLE OF THE JUNGLE"], DUNMERE: ["GENTE DE DUNMERE", "PEOPLE OF DUNMERE"] }, GI = {};
  { const A = NPC.splice(0); for (const g of Object.keys(GRP)) { NPC.length % 2 && NPC.push(null); GI[g] = NPC.length / 2; NPC.push(...A.filter(o => (o.g || "REFUGIO") === g)) } }
  const NSP = Math.ceil(NPC.length / 2), grupo = i => (NPC[i] || NPC[i - 1])?.g || "REFUGIO";
  const TABCOL = 0x6a4a8a;

  const P = __CodexScene.prototype;

  /* create: acrescenta os spreads da aba depois do relicário */
  const C0 = P.create;
  P.create = function () {
    const r = C0.apply(this, arguments);
    if (this.EXTRAS_START == null) { this.EXTRAS_START = this.nSpreads; this.nSpreads += NSP }
    try { this.render() } catch (e) {}
    return r;
  };

  const cur = (S) => { const s = S.spread; return s <= 1 ? 0 : (s < S.HEROES_START ? 1 : (s < S.LEGENDS_START ? 2 : (s >= S.EXTRAS_START ? 4 : 3))) };

  /* abas: 5 em vez de 4 */
  const D0 = P.drawChrome;
  P.drawChrome = function () {
    D0.apply(this, arguments);
    const old = this.tabs || [];
    const cx = this.cx, tabW = 104, tabH = 18, n = 5, startX = cx - (n * tabW) / 2;
    const defs = old.map(t => ({ label: t.t.text, col: t.col }));
    defs.push({ label: __L3x("EXTRAS", "EXTRAS"), col: TABCOL });
    const acts = [() => this.go(1), () => this.go(this.BIOMES_START), () => this.go(this.HEROES_START), () => this.go(this.LEGENDS_START), () => this.go(this.EXTRAS_START)];
    old.forEach(t => { t.t.destroy(); t.z.destroy() });
    this.tabs = defs.map((d, idx) => {
      const tx = startX + idx * tabW;
      const t = this.add.text(tx + tabW / 2, 9, d.label, { fontFamily: __BK_SERIF, fontSize: "9px", fontStyle: "bold", color: "#f3e6c4" }).setOrigin(.5);
      const z = this.add.zone(tx + 4, 2, tabW - 8, tabH + 4).setOrigin(0).setInteractive({ useHandCursor: true });
      z.on("pointerdown", acts[idx]);
      z.on("pointerover", () => t.setColor("#ffd24a"));
      z.on("pointerout", () => this.updateTabColors());
      typeof Gt === "function" && Gt(z, 10, 8);
      return { tx, tabW, tabH, col: d.col, t, z };
    });
  };
  P.drawTabs = function () {
    const g = this.tabG; g.clear(); const c = cur(this);
    this.tabs.forEach((tb, i) => {
      const a = i === c;
      g.fillStyle(a ? tb.col : 0x22150e, a ? 1 : .75).fillRoundedRect(tb.tx + 4, a ? 1 : 3, tb.tabW - 8, tb.tabH, { tl: 5, tr: 5, bl: 0, br: 0 });
      g.lineStyle(1, a ? 0xecd79b : 0x6a4a2a, a ? .9 : .5).strokeRoundedRect(tb.tx + 4, a ? 1 : 3, tb.tabW - 8, tb.tabH, { tl: 5, tr: 5, bl: 0, br: 0 });
    });
    this.updateTabColors();
  };
  P.updateTabColors = function () { const c = cur(this); this.tabs.forEach((tb, i) => tb.t.setColor(i === c ? "#ffd24a" : "#c4b694")) };

  /* retrato do NPC (carregado sob demanda) */
  P.__exPortrait = function (c, id, cx, cy, size) {
    const key = `codex-npc-${id}`;
    if (this.textures.exists(key)) {
      const im = this.add.image(cx, cy, key).setDisplaySize(size, size);
      const g = this.add.graphics(); g.lineStyle(1.5, 0xc9a24a, .85).strokeRect(cx - size / 2, cy - size / 2, size, size);
      c.add([im, g]);
    } else {
      this.__exLoad ||= {};
      if (!this.__exLoad[id]) {
        this.__exLoad[id] = 1;
        this.load.image(key, NPC.find(q => q?.id === id)?.img || `assets/pixel-art/npc/${id}-p-calm.png`);
        this.load.once("complete", () => { if (this.sys?.isActive?.() && this.spread >= this.EXTRAS_START) this.render() });
        this.load.start();
      }
      c.add(this.add.text(cx, cy, "…", { fontFamily: "Georgia, serif", fontSize: "16px", color: "#a8c0d8" }).setOrigin(.5));
    }
  };

  P.__exNpcPage = function (c, X, PW, o) {
    if (!o) {
      this.orn(c, X + PW / 2, 150, 60);
      this.T(c, X + PW / 2, 164, __L3x("Outros rostos ainda por vir…", "More faces yet to come…"), 9, __BK_FAINT, { ox: .5, st: "italic" });
      return;
    }
    this.T(c, X + 10, 38, T3(o.n).toUpperCase(), 12.5, "#2b1a3a", { st: "bold" });
    this.T(c, X + 10, 53, T3(o.r), 8.5, "#6a523a", { st: "italic" });
    const fx = X + 8, fy = 68, fw = PW - 16, fh = 108, g = this.add.graphics();
    g.fillStyle(0x2a1a3a, .3).fillRoundedRect(fx + 2, fy + 3, fw, fh, 5);
    for (let q = 0; q < 24; q++) { const t = q / 23; g.fillStyle(Phaser.Display.Color.GetColor(30 + 26 * t | 0, 20 + 22 * t | 0, 40 + 34 * t | 0), 1).fillRect(fx, fy + fh * q / 24, fw, fh / 24 + 1) }
    g.lineStyle(1.5, 0xc9a24a, .9).strokeRoundedRect(fx, fy, fw, fh, 5);
    g.lineStyle(1, 0xe8c873, .35).strokeRoundedRect(fx + 3, fy + 3, fw - 6, fh - 6, 4);
    c.add(g);
    this.__exPortrait(c, o.id, fx + fw / 2, fy + fh / 2, 92);
    let y = fy + fh + 8;
    const lab = (k, v) => { this.T(c, X + 12, y, k, 7, "#6a4a20", { st: "bold" }); const t = this.T(c, X + 12, y + 9, v, 8, "#2a1c10", { ww: PW - 24 }); y += 9 + t.height + 4 };
    lab(__L3x("ONDE ENCONTRAR", "WHERE TO FIND"), T3(o.w));
    if (o.q[0] !== "—") lab(__L3x("MISSÃO & RECOMPENSA", "QUEST & REWARD"), T3(o.q));
    this.rule(c, X + 12, X + PW - 12, y + 1); y += 6;
    this.T(c, X + 12, y, T3(o.l), 8, "#3a2818", { st: "italic", ww: PW - 24, ls: 2 });
  };

  /* render das páginas EXTRAS */
  const R0 = P.render;
  P.render = function () {
    const s = this.spread;
    if (this.EXTRAS_START == null || s < this.EXTRAS_START) return R0.apply(this, arguments);
    for (const c of [this.L, this.R]) { c.removeAll(true); c.setAlpha(1) }
    const cx = this.cx, LX = cx - 276, RX = cx + 20, PW = 256;
    this.T(this.L, LX + PW / 2, 319, `— ${2 * s + 1} —`, 8, __BK_FAINT, { ox: .5 });
    this.T(this.R, RX + PW / 2, 319, `— ${2 * s + 2} —`, 8, __BK_FAINT, { ox: .5 });
    const run = (c, x, str) => this.T(c, x + PW / 2, 27, str.toUpperCase(), 6.5, __BK_FAINT, { ox: .5, st: "bold" });
    const i = (s - this.EXTRAS_START) * 2, gr = grupo(i);
    run(this.L, LX, T3(GRP[gr])); run(this.R, RX, gr === "REFUGIO" ? __L3x("CRÔNICAS DO REFÚGIO", "CHRONICLES OF THE REFUGE") : T3(GRP[gr]));
    this.__exNpcPage(this.L, LX, PW, NPC[i]);
    this.__exNpcPage(this.R, RX, PW, NPC[i + 1]);
    this.prevB.setVisible(true);
    this.nextB.setVisible(s < this.nSpreads - 1);
    this.drawTabs();
    const pad = typeof __usingPad === "function" && __usingPad();
    this.hint.setText(pad ? `✥ PÁGINAS    B FECHAR    Y ÍNDICE` : __isTouch() ? "TOQUE NAS SETAS ◀ ▶ PARA VIRAR PÁGINAS  ·  ✕ FECHAR" : "← → VIRAR PÁGINAS    ↑ ↓ ENTER ÍNDICE    ESC FECHAR");
  };

  /* faixa "exclusivo do Modo Infinito" nas páginas dos heróis extras */
  const H0 = P.renderHeroPage;
  P.renderHeroPage = function (idx, LX, RX, PW) {
    const r = H0.apply(this, arguments);
    const h = __CODEX_HEROES[idx];
    if (h?.extra) {
      const t = this.add.text(LX + PW / 2, 28, __L3x("★ EXCLUSIVO DO MODO INFINITO ★", "★ ENDLESS MODE EXCLUSIVE ★"),
        { fontFamily: "Georgia, serif", fontSize: "7px", fontStyle: "bold", color: "#ffd24a", backgroundColor: "#2a1608", padding: { x: 5, y: 2 } }).setOrigin(.5, 0);
      this.L.add(t);
    }
    return r;
  };

  /* índice: seção IV */
  const I0 = P.renderIndex;
  P.renderIndex = function (LX, RX, PW) {
    const r = I0.apply(this, arguments);
    /* com mais heróis, a lista fica mais compacta para não encostar nas Lendas */
    const k = 13.5 / 16.5, nh = __CODEX_HEROES.length;
    if (nh > 9) {
      for (const o of this.R.list) if (o.type === "Text" && o.y >= 55 && o.y <= 225 && !/^❖/.test(o.text)) o.y = 56 + (o.y - 56) * k;
      for (const e of this.indexEntries) if (e.spread >= this.HEROES_START && e.spread < this.LEGENDS_START) { e.y = 55 + (e.y - 55) * k; e.h = 13 }
    }
    const RXe = RX, y0e = 276;
    const hd = this.add.text(RXe + PW / 2, y0e, __L3x("❖ SEÇÃO IV: EXTRAS (NPCs) ❖", "❖ SECTION IV: EXTRAS (NPCs) ❖"), { fontFamily: "Georgia, serif", fontSize: "10px", fontStyle: "bold", color: "#3a2050" }).setOrigin(.5, 0);
    this.R.add(hd); [["REFUGIO", "Refúgio", "Refuge"], ["KAGOSHIMA", "Kagoshima", "Kagoshima"], ["MATA", "Lado Oculto da Floresta", "Hidden Side of the Forest"], ["DUNMERE", "Dunmere", "Dunmere"]].forEach(([g, pt, en], k) => {
      const X = RXe + 12 + (k % 2) * 118, Y = y0e + 15 + (k >> 1) * 13, sp = this.EXTRAS_START + GI[g], t = this.add.text(X, Y, `• ${__L3x(pt, en)}`, { fontFamily: "Georgia, serif", fontSize: "8px", fontStyle: "bold", color: "#3a2050" }).setInteractive({ useHandCursor: true });
      t.on("pointerdown", () => this.go(sp)); t.on("pointerover", () => t.setColor("#a03520")); t.on("pointerout", () => t.setColor("#3a2050"));
      this.indexEntries.push({ x: X - 4, y: Y - 1, w: 116, h: 13, spread: sp }); this.R.add(t) });
    return r;
  };

  /* ── 3. Bestiário: chefes que faltavam ── */
  Object.assign(__BK_LORE, {
    RIVER_TENGU: "Espírito-corvo que manda nos ventos do monte. Guardou Kagoshima por trezentos anos, até o vento dos portais falsos entrar nele. Também aparece para quem desce fundo demais no Modo Infinito.",
    FRANKY: "Um cientista que não soube parar. Franky costurou a si mesmo e aos servos com o que a mansão lhe deu, e agora arrasta o casaco rasgado pelo laboratório. Golpeia de perto, derruba o chão com um pisão e, quando se fere, fica ainda mais furioso.",
    CTHULHU: "O sonho que espera no abismo. Quando a maré subiu, ele subiu junto. Seus tentáculos varrem a arena inteira e o olhar dele faz o chão tremer; ninguém que o viu acordar voltou o mesmo.",
    IRON_GOLEM: "O Senhor da Fenda: um colosso de ferro e engrenagens que tomou para si as fornalhas da Industrial City. Esmaga com os punhos e levanta ondas de chão rachado.",
    MAGMA_TITAN: "O Coração do Vulcão. Um titã de rocha derretida que levanta do fundo da caldeira. Cada passo racha o chão, e quando se enfurece, chove fogo ao redor."
  });
  Object.assign(__BK_EXTRA_WHERE, {
    FRANKY: "Mansão — Laboratório do Franky", CTHULHU: "A Maré — fim do mapa dos rios",
    IRON_GOLEM: "Industrial City — Grande Fundição; também no Modo Infinito", MAGMA_TITAN: "Modo Infinito — Vulcão"
  });
  Object.assign(__BK_EXTRA_WHERE, { KAPPA: "Kagoshima — canais e cais", KARASU: "Kagoshima — telhados e monte", RIVER_TENGU: "Kagoshima — Domínio do Tengu", SAQUEADOR: "Dunmere — praia, muralha e pátio", PAREDE_ESCUDO: "Dunmere — praia, muralha e pátio", ARQUEIRO_FOGO: "Dunmere — praia, muralha e pátio", FURIA_CORVO: "Dunmere — praia, muralha e pátio", HRAFN: "Dunmere — diante do Último Portão", SOMBRA_CANAL: "Babilônia — canal, à noite; Sete Portões", GUARDA_ARGILA: "Babilônia — do primeiro ao quinto portão", HOMEM_ESCORPIAO: "Babilônia — do segundo ao quinto portão", LAMASSU_PARTIDO: "Babilônia — quarto portão", GALLA: "Babilônia — a subida dos Sete Portões", AMMIT: "Babilônia — Salão da Rainha de Baixo" });
  ["FRANKY", "CTHULHU", "IRON_GOLEM", "MAGMA_TITAN"].forEach(k => __BK_BOSSES.includes(k) || __BK_BOSSES.splice(__BK_BOSSES.length - 1, 0, k));
}
