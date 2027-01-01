/* ══ Fazenda do Ziel (p216.398) ═══════════════════════════════════════════════════════════════════════════════════════
   • A trilha nova que sai da Morada do Descanso para a esquerda (depois do píer) leva à fazenda: moinho girando, celeiro e estábulo,
     trigal, milharal, horta, pomar e um cercado para cada tipo de animal; as aves ficam num viveiro de ferro e vidro.
   • Animais da fazenda (só enfeite, cada um no seu espaço): galinhas, galo e pintinhos (seguem a galinha, ciscam, correm do herói), vacas e porcos.
   • Pets à venda passeiam nos cercados deles; a placa de cada cercado abre a loja com as raças daquela espécie (pets.js / loja-nova.js),
     paga com o ouro que o herói carrega, e o escolhido já sai andando com ele.
   • p216.399: Ziel (na frente do celeiro) e a esposa, Dona Yonne (na porta de casa), com 10 rostos de fala cada — arte do Rafael, scripts/build_fazendeiros.py.
     Na primeira conversa eles se apresentam; depois sorteiam as falas de __fzFalas. O retrato do Ziel também atende na loja dos cercados.
   • Tudo é baixado quando o herói chega à clareira do lago (nada pesa na entrada da floresta).
   Mapa e dados: scripts/build_fazenda.py (gera este arquivo a partir de fazenda.tpl.js + fazenda.json); bichos: scripts/build_fazenda_bichos.py. */
const __FZ = {"rect":[154,2,60,42],"cols":224,"org":[4608,0],"ck":[5,4],"walls":[[154,2,5,1],[209,2,5,1],[154,3,2,1],[212,3,2,1],[154,4,1,1],[213,4,1,1],[154,5,1,1],[213,5,1,1],[154,40,1,1],[213,40,1,1],[154,41,1,1],[213,41,1,1],[154,42,2,1],[212,42,2,1],[154,43,5,1],[209,43,5,1]],"solid":[[5626,148,188,13],[5816,148,188,13],[6200,278,336,236],[6584,278,336,236],[6672,558,192,140],[5088,670,144,44],[5724,182,384,44],[5628,234,192,44],[5820,234,192,44],[5628,286,192,44],[5820,286,192,44],[5256,860,464,11],[5256,1064,464,11],[5030,964,10,208],[5482,964,10,208],[5256,1144,464,11],[5256,1322,464,11],[5030,1235,10,182],[5482,1235,10,182],[5714,860,292,11],[5714,1064,292,11],[5574,964,10,208],[5854,964,10,208],[5714,1144,292,11],[5714,1322,292,11],[5574,1235,10,182],[5854,1235,10,182],[6102,860,292,11],[6102,1064,292,11],[5962,964,10,208],[6242,964,10,208],[6102,1144,292,11],[6102,1322,292,11],[5962,1235,10,182],[6242,1235,10,182],[6434,860,180,11],[6682,860,180,11],[6558,1322,428,11],[6350,1093,10,466],[6766,1093,10,466],[6194,412,348,11],[6590,412,348,11],[5088,724,152,11],[5592,548,208,59],[5902,550,208,65],[6022,650,160,33],[5754,694,84,17],[5796,606,88,19],[6392,390,14,7],[5634,952,62,25],[5778,946,62,25],[5658,1238,100,33],[6014,966,44,17],[6190,950,44,17],[6038,1220,92,23],[6174,1234,92,23],[5128,908,80,19],[5258,908,80,19],[5348,1190,80,19],[5108,1190,80,19],[6428,1042,90,43],[6672,924,80,19],[6398,1258,50,11],[6208,654,30,9],[6446,660,24,9],[6424,604,30,9],[5398,620,88,19],[5348,618,50,11],[5436,208,26,11],[5330,162,26,11],[5978,254,26,11],[5970,162,26,11],[5190,154,26,11],[5038,288,26,11],[5002,458,26,11],[5098,558,26,11],[5428,1018,26,11],[6718,1284,26,11],[4988,1288,26,11],[5528,1348,26,11],[6298,1352,26,11],[6096,728,34,13],[5396,286,34,13],[5148,1022,62,13],[6398,1156,62,13],[4984,746,42,15],[5428,706,42,15],[5828,1032,42,15],[6218,1296,42,15],[4990,1112,42,15],[6628,1292,42,15],[5818,1216,42,15],[5538,836,30,9],[5934,1124,30,9],[6276,842,30,9],[6320,1124,30,9],[6108,450,30,9],[4968,958,30,9],[6798,598,30,9],[5264,218,30,9],[5480,618,30,9],[5984,326,30,9],[6212,1042,30,9],[4968,638,30,9],[5258,573,144,58],[6310,638,372,132],[6557,711,22,10],[6743,711,22,10]],"objs":[["muro2",5626,154,0],["muro2",5816,154,0],["maca",5190,160,0],["maca2",5330,168,0],["maca2",5970,168,0],["uva-8",5724,208,0],["maca",5436,214,0],["arb",5264,224,0],["maca",5978,260,0],["arvore",5038,294,0],["toco",5396,294,0],["arb",5984,332,0],["espantalho",6392,394,0],["cerca-348-0",6194,416,0],["cerca-348-1",6590,416,0],["arb",6108,456,0],["arvore2",5002,464,0],["milho-4",6672,536,0],["arvore",5098,564,0],["casa",5592,578,0],["celeiro",5902,584,0],["arb",6798,604,0],["poleiro",6424,610,0],["barris",5796,616,0],["monte2",5348,624,0],["arb",5480,624,0],["barris",5398,630,0],["arb",4968,644,0],["poleiro",6208,660,0],["banho",6446,666,0],["monte",6022,668,0],["feno",5932,686,1],["girassol-3",5088,696,0],["carroca",5754,704,0],["feno2",5812,704,1],["rocha2",5428,714,0],["cerca-152-0",5088,728,0],["machado",6096,736,0],["rocha",4984,754,0],["arb",5538,842,0],["arb",6276,848,0],["cerca-464-0",5256,864,0],["cerca-292-0",5714,864,0],["cerca-292-0",6102,864,0],["cerca-180-0",6434,864,0],["cerca-180-0",6682,864,0],["cocho-f",5128,918,0],["cocho-a",5258,918,0],["cocho-f",6672,934,0],["canil",5778,960,0],["casagato",6190,960,0],["feno",6518,964,1],["arb",4968,964,0],["canil",5634,966,0],["casagato",6014,976,0],["feno2",6698,1024,1],["arvore2",5428,1024,0],["tronco",5148,1030,0],["rocha3",5828,1040,0],["arb",6212,1048,0],["galinheiro",6428,1064,0],["cerca-464-1",5256,1068,0],["cerca-292-1",5714,1068,0],["cerca-292-1",6102,1068,0],["rocha2",4990,1120,0],["arb",5934,1130,0],["arb",6320,1130,0],["cerca-464-1",5256,1148,0],["cerca-292-1",5714,1148,0],["cerca-292-1",6102,1148,0],["tronco2",6398,1164,0],["cocho-v",5348,1200,0],["cocho-a",5108,1200,0],["rocha",5818,1224,0],["ratos",6038,1232,0],["ratos",6174,1246,0],["toca",5658,1256,0],["monte2",6398,1264,0],["arvore",6718,1290,0],["arvore2",4988,1294,0],["rocha3",6628,1300,0],["rocha",6218,1304,0],["cerca-464-0",5256,1326,0],["cerca-292-0",5714,1326,0],["cerca-292-0",6102,1326,0],["cerca-428-1",6558,1326,0],["arvore2",5528,1354,0],["arvore",6298,1358,0]],"front":[["frt-3-0",5083,79],["frt-5-0",6713,79],["frt-2-0",4971,111],["frt-3-0",6796,120],["frt-0-0",6822,151],["frt-5-0",4947,185],["frt-1-0",6829,185],["frt-4-0",6859,215],["frt-5-0",4922,218],["frt-0-0",6857,236],["frt-5-0",4910,240],["frt-5-0",6865,267],["frt-5-0",4920,301],["frt-1-0",6859,307],["frt-5-835",4899,321],["frt-2-835",6854,326],["frt-5-0",6874,345],["frt-1-0",4912,346],["frt-4-0",4916,384],["frt-1-835",4901,411],["frt-2-835",6859,415],["frt-0-0",6860,424],["frt-2-0",4912,425],["frt-0-422",4909,452],["frt-1-0",4923,474],["frt-2-835",6858,480],["frt-0-0",4909,514],["frt-3-0",4913,529],["frt-5-0",6856,540],["frt-0-0",6870,555],["frt-5-0",4903,574],["frt-1-422",6874,585],["frt-0-0",4918,594],["frt-4-0",6861,604],["frt-5-422",6877,615],["frt-5-0",4922,636],["frt-2-0",6864,644],["frt-5-0",4910,666],["frt-1-0",6859,666],["frt-4-0",4917,689],["frt-1-0",4911,705],["frt-0-0",6866,719],["frt-5-0",4915,731],["frt-0-422",4923,771],["frt-5-0",4915,814],["frt-3-0",4913,837],["frt-0-0",7113,847],["frt-5-0",6935,848],["frt-1-835",6981,848],["frt-1-0",6955,849],["frt-0-0",7175,850],["frt-0-0",7009,851],["frt-2-835",4910,856],["frt-0-0",7136,856],["frt-3-0",4908,877],["frt-1-835",6871,892],["frt-5-0",4908,918],["frt-3-0",4908,934],["frt-2-0",6858,960],["frt-0-422",4911,961],["frt-0-0",6862,979],["frt-0-0",4919,983],["frt-0-422",6862,993],["frt-2-0",4907,1004],["frt-5-0",6874,1005],["frt-1-0",6859,1013],["frt-1-0",4915,1015],["frt-1-0",4907,1039],["frt-2-0",4921,1059],["frt-3-0",4916,1098],["frt-5-0",6860,1122],["frt-5-0",4902,1125],["frt-0-0",4910,1138],["frt-2-0",6864,1152],["frt-1-0",6874,1162],["frt-3-0",6855,1163],["frt-0-0",4923,1206],["frt-1-0",6865,1226],["frt-1-835",6876,1243],["frt-5-0",6862,1272],["frt-1-0",4953,1285],["frt-0-422",4925,1296],["frt-4-0",6843,1297],["frt-2-835",6830,1298],["frt-2-835",6836,1318],["frt-0-422",6825,1339],["frt-1-835",6814,1348],["frt-5-0",4974,1354],["frt-4-0",4943,1357],["frt-5-0",6797,1369],["frt-5-835",6825,1370],["frt-4-835",4961,1371],["frt-1-835",4986,1374],["frt-0-0",6729,1380],["frt-4-0",5077,1381],["frt-1-0",5047,1383],["frt-1-835",6693,1390],["frt-5-0",6784,1392],["frt-1-835",4977,1395],["frt-1-0",5014,1395],["frt-2-0",5063,1395],["frt-1-0",6718,1396],["frt-3-0",6740,1399],["frt-4-0",5032,1400],["frt-2-835",5164,1412],["frt-1-0",5373,1412],["frt-2-835",5649,1412],["frt-3-0",5781,1412],["frt-4-0",6157,1412],["frt-1-835",5201,1413],["frt-1-0",5800,1413],["frt-4-0",6651,1413],["frt-1-0",6312,1414],["frt-0-422",5091,1415],["frt-0-0",5150,1415],["frt-1-0",5300,1415],["frt-0-422",5419,1415],["frt-0-422",5613,1415],["frt-1-0",6492,1415],["frt-4-0",6101,1416],["frt-2-0",6220,1416],["frt-1-0",6383,1416],["frt-1-835",6406,1416],["frt-4-0",5709,1417],["frt-3-0",6200,1417],["frt-1-0",6560,1417],["frt-4-0",6583,1417],["frt-1-0",5566,1418],["frt-5-0",5827,1418],["frt-0-422",5884,1418],["frt-1-0",5500,1419],["frt-4-0",5950,1419],["frt-0-0",6066,1419],["frt-1-0",5744,1420],["frt-0-0",5872,1420],["frt-1-0",6003,1420],["frt-5-0",6532,1420],["frt-0-422",5314,1421],["frt-2-0",5532,1421],["frt-5-0",6615,1421],["frt-2-835",5993,1422],["frt-3-0",6049,1422],["frt-1-0",6278,1422],["frt-5-0",6468,1422],["frt-1-835",6670,1422],["frt-2-0",5688,1423],["frt-5-0",5475,1424],["frt-1-0",5923,1424],["frt-0-422",6701,1424],["frt-0-0",5109,1425],["frt-5-0",5231,1425],["frt-0-0",5355,1425],["frt-5-0",5443,1425],["frt-4-0",5592,1425],["frt-3-0",6142,1425],["frt-2-835",6262,1425],["frt-5-0",6441,1425],["frt-5-0",5299,1432],["frt-0-422",5509,1432],["frt-5-0",5850,1432],["frt-2-422",5131,1433],["frt-5-835",6052,1433],["frt-1-422",6418,1433],["frt-2-422",6511,1433],["frt-2-0",6589,1433],["frt-3-0",5246,1434],["frt-3-835",5452,1434],["frt-1-422",5493,1434],["frt-0-835",5604,1434],["frt-0-0",5720,1434],["frt-0-0",5947,1434],["frt-5-0",6396,1434],["frt-1-0",6626,1434],["frt-2-422",5438,1435],["frt-0-0",5631,1435],["frt-5-835",5788,1435],["frt-1-0",6480,1435],["frt-3-0",6080,1436],["frt-3-835",5162,1437],["frt-0-0",5374,1437]],"pens":{"vaca":[5024,864,5488,1068],"porco":[5024,1148,5488,1326],"cao":[5568,864,5860,1068],"lobo":[5568,1148,5860,1326],"gato":[5956,864,6248,1068],"rato":[5956,1148,6248,1326],"galinha":[6344,864,6772,1326]},"viv":[6124,704,372,132,104],"moinho":[5258,604],"letreiro":[6650,716],"ent":[6808,768],"dono":[5872,652],"esposa":[5650,624],"fumaca":[5653,348],"lago":[6320,646]};
try {
  const F = ki.forest, [x, y, w, h] = __FZ.rect;
  F.world.cols = Math.max(F.world.cols, __FZ.cols);
  F.rooms.push({ id: "fazenda", name: "Fazenda do Ziel", rect: { x, y, w, h }, ambient: .8, banner: null, walls: __FZ.walls.map(([x, y, w, h]) => ({ x, y, w, h })), enemies: [], decor: [] });
  F.corridors.push({ x: x + w - 2, y: y + 21, w: 7, h: 3 });
} catch (e) { console.warn("[fazenda]", e) }
{ const R0 = __safeRoomId; __safeRoomId = function (c) { const r = R0.apply(this, arguments); return r === "fazenda" ? "coracao" : r } }
{ const Q0 = __calmNow; __calmNow = function (S) { return S?.roomManager?.activeRoom?.id === "fazenda" ? !1 : Q0.apply(this, arguments) } }
/* minimapa: a fazenda só entra na conta quando o herói está nela (senão o mapa da floresta encolheria) */
{ const M0 = rh.prototype.getMinimapData; rh.prototype.getMinimapData = function () { const d = M0.apply(this, arguments);
  try { if (this.level?.id === "forest" && d.world && d.activeRoomId !== "fazenda") { d.world = { ...d.world, cols: Math.min(d.world.cols, __LG.cols) }; d.rooms = d.rooms.filter(r => r.id !== "fazenda") } } catch (e) {} return d } }
const __FZ_DIR = "assets/pixel-art/fazenda/";
/* espécies com adoção: cercado, onde fica a placa e o título da loja */
const __FZ_ESP = {
  cao: { sg: [0, 12], t: ["Cães", "Dogs"] }, lobo: { sg: [0, 12], t: ["Lobos", "Wolves"] }, gato: { sg: [0, 12], t: ["Gatos", "Cats"] }, rato: { sg: [0, 12], t: ["Ratos", "Rats"] },
  galinha: { sg: [-66, 12], t: ["Galinhas", "Chickens"] }, porco: { sg: [0, 12], t: ["Porcos", "Pigs"] }, ave: { t: ["Aves", "Birds"] } };
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments); try { __lgOn(this) && this.__lg && __fzInit(this) } catch (e) { console.warn("[fazenda]", e) } return r } }

const __FZ_ROSTO = { ziel: ["talk", "special", "serio", "surpresa", "smug", "smile", "doubt", "aggression", "sadness", "calm"], esposa: ["talk", "special", "doubt", "surpresa", "smug", "calm", "sadness", "aggression", "smile", "amor"] };
/* falas: [rosto, texto, 1 = quem fala é o herói] */
const __fzFalas = T => ({
  ziel: { intro: [
      ["talk", T("Seja bem-vindo no nosso lote! Aqui não falta animal bonito pra cuidar…", "Welcome to our little plot! There's no shortage of pretty animals to care for here…")],
      ["aggression", T("…mas não mexe com minhas galinhas que eu chuto você daqui!", "…but mess with my hens and I'll kick you right out of here!")],
      ["talk", T("Entendido. Longe das galinhas.", "Understood. I'll stay away from the hens."), 1],
      ["smug", T("Assim que eu gosto. Eu sou o Ziel. Gostou de algum bicho? Leia a placa do cercado e a gente se acerta.", "That's what I like to hear. I'm Ziel. Fancy one of the animals? Read the sign on the pen and we'll strike a deal.")],
      ["special", T("E dê um alô para a Dona Yonne, ali na porta de casa. Quem manda aqui é ela!", "And say hello to Dona Yonne, over by the house. She's the one in charge here!")]],
    pool: [
      [["doubt", T("Força, vida, agilidade… cada bicho puxa para um lado. Olhe bem antes de escolher.", "Strength, health, agility… each animal leans its own way. Look closely before you choose.")]],
      [["aggression", T("Ei! Não corra no meio das galinhas! Elas ficam dois dias sem botar!", "Hey! No running among the hens! They won't lay for two days!")], ["special", T("Ha! Brincadeira. O galo é que fica ofendido.", "Ha! Just kidding. It's the rooster who gets offended.")]],
      [["serio", T("À noite eu escuto coisas vindo dos portais. Os lobos escutam também.", "At night I hear things coming from the portals. The wolves hear them too.")], ["calm", T("Mas ninguém pula a minha cerca. Ninguém.", "But nobody jumps my fence. Nobody.")]],
      [["sadness", T("Teve um tempo em que esta floresta inteira era lavoura. Depois os portais se abriram…", "There was a time when this whole forest was farmland. Then the portals opened…")], ["smile", T("Ainda bem que sobrou este pedaço. É por ele que eu levanto cedo.", "At least this patch was left. It's what gets me up early.")]],
      [["smug", T("A bengala? É charme. E serve para apontar serviço para os outros.", "The cane? It's for charm. And for pointing out chores to other people.")]],
      [["talk", T("O moinho anda rápido hoje. Vento bom: amanhã tem pão.", "The windmill is quick today. Good wind: there'll be bread tomorrow.")], ["calm", T("O dela é o melhor de Eldervale. Mas não conte que eu falei.", "Hers is the best in Eldervale. Don't tell her I said so, though.")]],
      [["surpresa", T("Você enfrentou o quê, lá embaixo?! E voltou andando?", "You fought what, down there?! And walked back?")], ["smile", T("Então descanse um pouco. Aqui não tem monstro, só porco com fome.", "Then rest a while. No monsters here, just hungry pigs.")]]] },
  esposa: { intro: [
      ["surpresa", T("Ah, visita! E eu com a mesa ainda por arrumar!", "Oh, a visitor! And I haven't even set the table!")],
      ["talk", T("Eu sou a Yonne, a casa é sua. O Ziel cuida dos bichos, e eu cuido da horta, do pão e do Ziel.", "I'm Yonne, make yourself at home. Ziel looks after the animals, and I look after the garden, the bread and Ziel.")],
      ["smile", T("Que cheiro bom! Dá para sentir o forno desde a trilha.", "It smells wonderful! I could smell the oven from the trail."), 1],
      ["special", T("Viu só? Eu digo a ele que é o meu pão que traz as pessoas, não os porcos!", "You see? I keep telling him it's my bread that brings people here, not the pigs!")],
      ["sadness", T("Você vai voltar para a masmorra, não vai? Dá para ver no jeito de olhar.", "You're going back to the dungeon, aren't you? I can see it in your eyes.")],
      ["amor", T("Então leve um companheiro com você. Ninguém devia andar sozinho lá embaixo.", "Then take a companion with you. No one should walk alone down there.")]],
    pool: [
      [["calm", T("De manhã cedo, com a neblina no trigal, este lugar parece um sonho.", "Early in the morning, with mist over the wheat, this place feels like a dream.")]],
      [["doubt", T("As abóboras estão crescendo mais que o normal… será que é a água do lago?", "The pumpkins are growing bigger than usual… could it be the lake water?")], ["smug", T("Bom, no doce ninguém reclama.", "Well, nobody complains once they're in a pie.")]],
      [["aggression", T("Ziel! Eu vi! Você deu pão para os porcos de novo!", "Ziel! I saw that! You gave bread to the pigs again!")], ["smile", T("…Desculpe. São quarenta anos assim. Eu não trocaria por nada.", "…Sorry. Forty years of this. I wouldn't trade it for anything.")]],
      [["amor", T("Esta rosa foi ele quem me deu, na primeira colheita. Eu uso todos os dias.", "He gave me this rose at our first harvest. I wear it every day.")]],
      [["sadness", T("Quando a terra treme, eu penso em quem está lá embaixo. Volte sempre inteiro, sim?", "When the ground shakes, I think of those down there. Always come back in one piece, will you?")]],
      [["special", T("Um gato roubou o peixe da janela hoje. E o Ziel ainda disse que ele tem talento!", "A cat stole the fish from the window today. And Ziel said it has talent!")]],
      [["talk", T("Se for levar um pássaro, abra a porta do viveiro devagar. Eles se assustam com gente apressada.", "If you're taking a bird, open the aviary door slowly. People in a hurry frighten them.")]]] } });

function __fzInit(S) {
  const G = S.__lg, L3 = (p, e) => __L3(p, e, e), T = 32, [RX, RY, RW, RH] = __FZ.rect, Z = S.__fz = { on: 0, ready: 0, an: [], pets: [], labs: [] };
  const inRoom = () => S.roomManager?.activeRoom?.id === "fazenda" || S.player?.x > (RX - 2) * T;
  /* ── download: começa na clareira do lago ── */
  Z.load = cb => {
    if (cb) (Z.cb = Z.cb || []).push(cb); if (Z.ready) { const q = Z.cb || []; Z.cb = []; q.forEach(f => f()); return } if (Z.ld) return; Z.ld = 1;
    const L = S.load, op = L.path, X = S.textures; let b = 0, n = 0; try { __hBypass++; b = 1 } catch (e) {}
    try { L.setPath("");
      const im = (k, f) => { if (!X.exists(k)) { n++; L.image(k, __FZ_DIR + f + ".png") } }, sh = (k, f, w, h) => { if (!X.exists(k)) { n++; L.spritesheet(k, __FZ_DIR + f + ".png", { frameWidth: w, frameHeight: h }) } };
      for (let i = 0; i < __FZ.ck[0]; i++) for (let j = 0; j < __FZ.ck[1]; j++) im(`fz-chao-${i}-${j}`, `chao-${i}-${j}`);
      if (!X.exists("fz-pecas")) { n++; L.atlas("fz-pecas", __FZ_DIR + "pecas.png", __FZ_DIR + "pecas.json") }
      sh("fz-moinho", "moinho", 432, 432); sh("fz-abelhas", "abelhas", 48, 96); sh("fz-aves", "aves", 48, 48); sh("fz-vacas", "vacas", 112, 96); sh("fz-porcos", "porcos", 96, 72);
      for (const [k, w, h] of [["vacas", 112, 96], ["porcos", 96, 72], ["aves", 48, 48]]) if (!X.exists("fz-dorme-" + k)) { n++; L.spritesheet("fz-dorme-" + k, __RT_DIR + `dorme-${k}.png`, { frameWidth: w, frameHeight: h }) }
      if (!X.exists("rt-g-ziel")) { n++; __rtFila(L, X, "fazenda") }
      const NP = "assets/pixel-art/npc/"; for (const id in __FZ_ROSTO) { if (!X.exists(id)) { n++; L.spritesheet(id, NP + id + ".png", { frameWidth: 128, frameHeight: 192 }) } for (const e of __FZ_ROSTO[id]) { const k = `${id}-p-${e}`; if (!X.exists(k)) { n++; L.image(k, NP + k + ".png") } } }
    } finally { L.setPath(op); if (b) try { __hBypass-- } catch (e) {} }
    const fim = () => { if (Z.ready || !S.sys.isActive()) return; if (!X.exists("fz-pecas") || !X.exists("fz-chao-0-0")) { Z.ld = 0; S.time.delayedCall(1200, () => Z.load()); return } Z.ready = 1; try { build() } catch (e) { console.warn("[fazenda]", e) } Z.load() };
    if (!n) return S.time.delayedCall(10, fim); L.once("complete", fim); L.isLoading() || L.start() };

  /* ── cenário ── */
  const E = __FZ.pens, build = () => {
    const at = (k, x, y, d) => S.add.image(x, y, "fz-pecas", k).setOrigin(.5, 1).setDepth(d ?? y);
    for (let i = 0; i < __FZ.ck[0]; i++) for (let j = 0; j < __FZ.ck[1]; j++) S.textures.exists(`fz-chao-${i}-${j}`) && S.add.image(__FZ.org[0] + i * 512, __FZ.org[1] + j * 512, `fz-chao-${i}-${j}`).setOrigin(0).setDepth(-1.2);
    for (const [k, x, y, f] of __FZ.objs) at(k, x, y, f ? .9 : y);
    for (const [k, x, y] of __FZ.front) S.textures.exists(k) && S.add.image(x, y, k).setOrigin(.5, 1).setDepth(y + 8);
    for (const [x, y, w, h] of __FZ.solid) G.solid(x, y, w, h);
    const A = S.anims, X = S.textures; A.exists("fz-moinho") || A.create({ key: "fz-moinho", frames: A.generateFrameNumbers("fz-moinho", {}), frameRate: 9, repeat: -1 }); A.exists("fz-abelhas") || A.create({ key: "fz-abelhas", frames: A.generateFrameNumbers("fz-abelhas", {}), frameRate: 8, repeat: -1 });
    const [mx, my] = __FZ.moinho; S.add.sprite(mx, my, "fz-moinho", 0).setOrigin(.5, 1).setDepth(my).play("fz-moinho");
    const mc = __FZ.objs.filter(o => o[0] === "maca"); for (const o of mc.slice(0, 2)) S.add.sprite(o[1] + 22, o[2] - 26, "fz-abelhas", 0).setOrigin(.5, 1).setScale(.75).setDepth(o[2] + 1).play("fz-abelhas");
    /* viveiro e placa grande */
    const [vx, vy, vw, vd, vh] = __FZ.viv; at("viveiro", vx + vw / 2, vy, vy);
    const [lx, ly] = __FZ.letreiro; at("letreiro", lx, ly); const TF = { fontFamily: "PixelifySans, Georgia, serif", color: "#e9cf9a", stroke: "#2a1a10", strokeThickness: 3 };
    S.add.text(lx, ly - 61, L3("Fazenda do Ziel", "Ziel's Farm"), { ...TF, fontSize: "15px", resolution: 3 }).setOrigin(.5).setDepth(ly + .1);
    /* placas de adoção */
    for (const e in __FZ_ESP) { const D = __FZ_ESP[e], p = E[e], x = p ? (p[0] + p[2]) / 2 + D.sg[0] : vx + 118, y = p ? p[1] + D.sg[1] : vy + 16, dz = p ? p[1] + .5 : y; at("placa", x, y, dz);   // pendurada na cerca
      const id = __PET_BY(e)[0], q = __PETS[id]; if (X.exists(q.tex)) (Z.icones ??= [])[Z.icones.length] = S.add.image(x, y - 28 - ({ cao: 3, lobo: 3, gato: 3, rato: 4, galinha: 2, porco: 3 }[e] || 0), q.tex, q.a.idle[0]).setScale(Math.min(30 / (q.fw * .72), 17 / (q.fh * .55), 1)).setDepth(dz + .1);
      p || G.solid(x, y - 4, 12, 6); G.spot(x, y + (p ? -30 : 12), () => Z.rt && !Z.rt.aberto("fazenda") ? L3(`${D.t[0]}: fechado`, `${D.t[1]}: closed`) : L3(`Adotar: ${D.t[0]}`, `Adopt: ${D.t[1]}`), () => Z.rt && !Z.rt.aberto("fazenda") ? Z.rt.fechado("fazenda") : __fzShop(S, e)) }
    for (const id of __PET_ALL) __petAnims(S.anims, id);
    bichos(); pets(); gente(); fumaca(); try { Z.rt = __rtFazenda(S, Z, G) } catch (e) { console.warn("[rotina] fazenda", e) }
  };

  /* ── o casal da fazenda ── */
  const gente = () => { Z.np = {}; const A = S.anims;
    for (const id in __FZ_ROSTO) { if (!S.textures.exists(id)) continue; ["idle", "talk", "special"].forEach((a, i) => A.exists(`${id}-${a}`) || A.create({ key: `${id}-${a}`, frames: A.generateFrameNumbers(id, { start: i * 8, end: i * 8 + 7 }), frameRate: [5, 8, 8][i], repeat: a === "special" ? 1 : -1 }));
      const [x, y] = id === "ziel" ? __FZ.dono : __FZ.esposa, N = __qNpc(S, id, x, y, { faceLeft: !0 }); if (!N) continue; N.spr.setOrigin(.5, 188 / 192); N.id = id; N.x = x; N.y = y; N.oi = 0; Z.np[id] = N; N.sol = G.solid(x, y - 4, 20, 8);
      N.sp = G.spot(x, y + 10, () => id === "ziel" ? L3("Falar com o Ziel", "Talk to Ziel") : L3("Falar com a Dona Yonne", "Talk to Dona Yonne"), () => N.rua ? N.rua() : fala(N)); N.sp.hintUp = 68 } };
  const gesto = N => { if (N.spr.__lock) return; N.spr.__lock = 1; N.spr.play(N.id + "-special"); S.time.delayedCall(2050, () => { N.spr.__lock = 0 }) };
  const fala = N => { if (S.uiOpen) return; N.spr.__lock = 0; N.spr.setFlipX(S.player.x > N.x); const id = N.id, D = __fzFalas(L3)[id], k = "fz2_" + id, met = __Q.get(S, k), nome = id === "ziel" ? "ZIEL" : "DONA YONNE"; let q;
    if (!met) { __Q.set(S, k, 1); q = D.intro } else { N.i = (N.i ?? (Math.random() * D.pool.length | 0)) + 1; q = D.pool[N.i % D.pool.length] }
    __dlg(S, q.map(([e, t, h]) => h ? __Q.H(S, t, e) : { who: id, expr: e, name: nome, text: t }), () => { S.time.delayedCall(250, () => gesto(N)) }) };
  /* fumaça da chaminé da casa */
  const fumaca = () => { const [x, y] = __FZ.fumaca; for (let i = 0; i < 6; i++) { const f = S.add.image(x, y, "light").setTint(0xb9b6b4).setDepth(y + 400).setAlpha(0), go = d => S.tweens.add({ targets: f, x: { from: x, to: x + 26 + Math.random() * 14 }, y: { from: y, to: y - 74 }, alpha: { from: .3, to: 0 }, scale: { from: .05, to: .24 }, delay: d, duration: 5400, onComplete: () => S.sys.isActive() && go(0) }); go(i * 900) } };

  /* ── animais da fazenda ── */
  const rnd = (a, b) => a + Math.random() * (b - a), pick = a => a[(Math.random() * a.length) | 0], snd = (f, v) => { try { __nvAmbC(S, "fz-" + f + ".mp3", v) } catch (e) {} };
  /* retângulo de passeio e obstáculos (casinhas, cochos, árvores) dentro dele */
  const area = (p, m = [20, 34, 20, 10]) => { const r = { x0: p[0] + m[0], y0: p[1] + m[1], x1: p[2] - m[2], y1: p[3] - m[3] }; r.ob = __FZ.solid.filter(([x, y, w, h]) => x > r.x0 - 10 && x < r.x1 + 10 && y > r.y0 - 12 && y < r.y1 + 6 && w > 12 && h > 7 && w < 200).map(([x, y, w, h]) => [x - w / 2 - 9, y - h / 2 - 5, x + w / 2 + 9, y + h / 2 + 6]); return r };
  const livre = (r, x, y) => x >= r.x0 && x <= r.x1 && y >= r.y0 && y <= r.y1 && !r.ob.some(o => x > o[0] && x < o[2] && y > o[1] && y < o[3]);
  const ponto = r => { for (let k = 0; k < 30; k++) { const x = rnd(r.x0, r.x1), y = rnd(r.y0, r.y1); if (livre(r, x, y)) return [x, y] } return [(r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2] };
  const passo = (o, r, tx, ty, sp, s) => { const dx = tx - o.x, dy = ty - o.y, d = Math.hypot(dx, dy); if (d < sp * s + .6) { o.x = tx; o.y = ty; return 0 } const nx = o.x + dx / d * sp * s, ny = o.y + dy / d * sp * s;
    if (livre(r, nx, ny)) { o.x = nx; o.y = ny } else if (livre(r, nx, o.y) && Math.abs(dx) > 1) o.x = nx; else if (livre(r, o.x, ny) && Math.abs(dy) > 1) o.y = ny; else return livre(r, o.x, o.y) ? 0 : (o.x = nx, o.y = ny, d); return d };
  const bicho = (tex, row, cols, r, o) => { const [x, y] = o.at || ponto(r), s = S.add.sprite(x, y, tex, row * cols + 1).setOrigin(.5, o.oy ?? .94).setScale(o.sc || 1).setDepth(y); const b = { s, tex, x, y, r, row, cols, m: "idle", t: rnd(.3, 4), dir: 2, f: 0, tx: x, ty: y, ...o }; Z.an.push(b); return b };
  const bichos = () => {
    const g = area(E.galinha, [22, 40, 24, 12]), v = area(E.vaca, [44, 58, 44, 8]), p = area(E.porco, [34, 48, 34, 8]);
    const hens = [0, 1, 2, 3, 0, 1, 3, 2, 1].map(k => bicho("fz-aves", k, 15, g, { k: "gal", sp: 26, sc: .85, fuga: 44 })); bicho("fz-aves", 4, 15, g, { k: "galo", sp: 24, sc: .95, fuga: 0 });
    for (let i = 0; i < 6; i++) bicho("fz-aves", 5, 15, g, { k: "pinto", sp: 34, sc: .85, mae: hens[i % 2 ? 5 : 0], fuga: 34 });
    for (const k of [0, 1, 2, 0]) bicho("fz-vacas", k, 15, v, { k: "vaca", sp: 13, oy: .95, com: 1 }); for (const k of [0, 0, 1, 2, 0]) bicho("fz-porcos", k, 15, p, { k: "porco", sp: 17, oy: .95, com: 1 }) };
  const quadro = b => { const c = b.m === "eat" ? 12 + [0, 1, 2, 1, 0, 1, 1, 0][(b.f | 0) % 8] : [0, 3, 6, 9][b.dir] + (b.m === "walk" ? [0, 1, 2, 1][(b.f | 0) % 4] : 1); b.s.setFrame(b.row * b.cols + c).setFlipX(b.m === "eat" && b.esq) };
  /* noite: cada um vai para o seu canto e dorme; de manhã acordam aos poucos */
  const DORME = { "fz-vacas": ["vacas", .95], "fz-porcos": ["porcos", .95], "fz-aves": ["aves", .94] };
  const deita = b => { const q = DORME[b.tex]; b.m = "dorme"; b.zz = rnd(0, 6); b.vira = Math.random() < .5; b.s.setTexture("fz-dorme-" + q[0], b.row).setFlipX(b.vira) }, levanta = b => { b.m = "idle"; b.t = rnd(.4, 2); b.dir = b.vira ? 1 : 2; b.s.setTexture(b.tex, b.row * b.cols + 1).setFlipX(!1).setScale(b.sc || 1) };
  Z.sono = (nt, ja) => { for (const b of Z.an) { b.nt = nt; b.soninho = ja ? 0 : rnd(1, 22); if (ja) { if (nt && b.m !== "dorme") { const c = b.canto || ponto(b.r); b.x = c[0]; b.y = c[1]; deita(b); b.s.setPosition(b.x, b.y).setDepth(b.y) } else if (!nt && b.m === "dorme") levanta(b) } } for (const p of Z.pets) p.nt = nt };
  const anda = (b, s, P) => {
    if (b.nt && b.m !== "dorme" && (b.soninho -= s) < 0) { b.canto ||= ponto(b.r); if (Math.hypot(b.canto[0] - b.x, b.canto[1] - b.y) < 5 || b.soninho < -16) { deita(b); b.s.setPosition(b.x, b.y).setDepth(b.y); return } if (b.m !== "walk" || !b.indo) { b.m = "walk"; b.indo = 1; [b.tx, b.ty] = b.canto; b.lim = 16 } }
    if (b.m === "dorme") { if (!b.nt && (b.soninho -= s) < 0) { b.indo = 0; levanta(b) } else { b.zz += s; b.s.setScale((b.sc || 1), (b.sc || 1) * (1 + .022 * Math.sin(b.zz * 1.7))); return } }
    b.t -= s; let sp = b.sp;
    const dh = b.fuga && P ? Math.hypot(P.x - b.x, P.y - b.y) : 1e9;
    if (dh < b.fuga && !(b.sus > 0) && !b.nt) { b.sus = 1.1; const a = Math.atan2(b.y - P.y, b.x - P.x) + rnd(-.6, .6); let k = 0, x, y; do { const q = a + k * .5 * (k % 2 ? 1 : -1); x = b.x + Math.cos(q) * 74; y = b.y + Math.sin(q) * 54 } while (!livre(b.r, x, y) && ++k < 9); if (k < 9) { b.tx = x; b.ty = y; b.m = "walk"; b.k === "gal" && Math.random() < .5 && snd("galinha", .3); pena(b) } }
    if (b.sus > 0) { b.sus -= s; sp *= 3.1 }
    if (b.m !== "walk" && b.t <= 0) {
      if (b.m === "idle" && Math.random() < (b.com ? .5 : .62)) { b.m = "eat"; b.t = b.com ? rnd(3, 7) : rnd(1.2, 3); b.esq = b.dir === 1 || b.dir !== 2 && Math.random() < .5; b.f = 0 }
      else { b.m = "walk"; const M = b.mae; [b.tx, b.ty] = M ? [M.x + rnd(-26, 26), M.y + rnd(-14, 18)] : ponto(b.r); if (!M) { const d = Math.hypot(b.tx - b.x, b.ty - b.y), k = Math.min(1, (b.com ? 170 : 110) / d); b.tx = b.x + (b.tx - b.x) * k; b.ty = b.y + (b.ty - b.y) * k } if (!livre(b.r, b.tx, b.ty)) [b.tx, b.ty] = [b.x, b.y]; b.lim = 9 } }
    if (b.m === "walk") { const x0 = b.x, y0 = b.y, d = passo(b, b.r, b.tx, b.ty, sp, s), dx = b.x - x0, dy = b.y - y0; b.lim -= s; if (!d || b.lim < 0) { b.m = "idle"; b.t = b.mae ? rnd(.3, 1.6) : rnd(.8, 3.6) } else { const h = Math.abs(dx) > Math.abs(dy) * .8; b.dir = h ? dx < 0 ? 1 : 2 : dy < 0 ? 3 : 0 } b.f += s * sp * (b.com ? .32 : .28) }
    else b.f += s * (b.com ? 2.2 : 6);
    quadro(b); b.s.setPosition(Math.round(b.x * 2) / 2, Math.round(b.y * 2) / 2).setDepth(b.y) };
  const pena = b => { if (b.k === "pinto") return; for (let i = 0; i < 3; i++) { const f = S.add.image(b.x + rnd(-6, 6), b.y - 14, "fl-px").setDisplaySize(3, 2).setTint([0xf2ece0, 0xb98a5a, 0x4a4a5a, 0xc87840][b.row] || 0xd8a870).setDepth(b.y + 6); S.tweens.add({ targets: f, x: f.x + rnd(-16, 16), y: f.y + rnd(8, 16), rotation: rnd(-3, 3), alpha: { from: 1, to: 0 }, duration: 700, onComplete: () => f.destroy() }) } };

  /* ── pets à venda (e os seus que não estão com você) passeando no cercado da espécie ── */
  const pets = Z.fill = () => {
    for (const p of Z.pets) { p.s.destroy(); p.sh.destroy(); p.lb.destroy() } Z.pets = []; const ps = __petSt(S), act = S.__petId || __petAct(S, ps), own = __petOwned(S, ps), [vx, vy, vw, vd, vh] = __FZ.viv;
    /* poleiros do viveiro: pontas dos galhos das duas árvores, a banheira e as travessas */
    const tr = __FZ.objs.filter(o => o[0] === "poleiro"), POL = tr.flatMap(o => [[-34, -62], [-14, -84], [16, -88], [36, -66], [4, -52]].map(([a, b]) => [o[1] + a, o[2] + b, o[2] + 2])).concat([[vx + 196, vy - 26, vy - 24], [vx + 150, vy - 18, vy - 16], [vx + 250, vy - 22, vy - 20]]);
    for (const e in __FZ_ESP) { const ids = __PET_BY(e).filter(id => id !== act), r = E[e] && area(E[e], e === "galinha" ? [22, 40, 24, 12] : [26, 42, 26, 10]);
      ids.forEach((id, n) => { const D = __PETS[id]; if (!S.textures.exists(D.tex)) return; const K = __petAnims(S.anims, id), fly = e === "ave", sc = fly ? 1.5 : D.sc * ({ cao: 1.35, lobo: 1.4, gato: 1.5, rato: 1.35 }[e] || 1), [x, y] = fly ? POL[(n * 3 + 1) % POL.length] : ponto(r), dono = own.includes(id);
        const s = S.add.sprite(x, y, D.tex, D.a.idle[0]).setOrigin(.5, fly ? .8 : 1).setScale(sc).setDepth(y).play(K.idle), sh = S.add.ellipse(x, y, fly ? 9 : Math.min(34, D.fw * sc * .5), fly ? 3 : 5, 0, fly ? 0 : .26).setDepth(.95);
        const lb = S.add.text(x, y, D.nm, { ...Le, fontSize: "9px", color: dono ? "#a8e08a" : "#f6e2b0", stroke: "#1a100a", strokeThickness: 3, resolution: 3 }).setOrigin(.5, 1).setDepth(9100).setAlpha(0);
        Z.pets.push({ id, D, K, s, sh, lb, r, x, y, fly, POL, m: "idle", t: rnd(.5, 4), tx: x, ty: y, z: y, u: 1, sp: (e === "rato" ? 40 : e === "gato" ? 34 : e === "galinha" ? 26 : e === "porco" ? 18 : 38) * __petStt(id)[2] ** .5, hh: D.fh * sc * (fly ? .5 : .72) + 4 }) }) } };
  const petU = (p, s, P) => {
    p.t -= s; const K = p.K, S1 = p.s; if (p.nt && p.m !== "walk" && p.m !== "fly") p.t = Math.max(p.t, rnd(2, 8));   // à noite ficam quietos
    if (p.fly) { if (p.m === "idle" && p.t <= 0) { const q = pick(p.POL.filter(q => !Z.pets.some(o => o.fly && Math.hypot(o.tx - q[0], o.ty - q[1]) < 12))) || pick(p.POL); p.x0 = p.x; p.y0 = p.y; p.z0 = p.z; [p.tx, p.ty, p.z1] = q; p.u = 0; p.d = Math.max(.7, Math.hypot(p.tx - p.x, p.ty - p.y) / (84 * __petStt(p.id)[2])); p.m = "fly"; S1.play(K.walk); S1.setFlipX(p.tx < p.x); Math.random() < .25 && Z.perto && snd("ave", .16) }
      if (p.m === "fly") { p.u = Math.min(1, p.u + s / p.d); const e = p.u; p.x = p.x0 + (p.tx - p.x0) * e; p.y = p.y0 + (p.ty - p.y0) * e - Math.sin(e * Math.PI) * 18; p.z = Math.max(p.z0, p.z1); if (e >= 1) { p.m = "idle"; p.t = rnd(2, 7); p.z = p.z1; S1.play(K.idle) } }
      S1.setPosition(p.x, p.y).setDepth(p.z) }
    else { if (p.m !== "walk" && p.t <= 0) { if (p.m === "idle" && Math.random() < .34 && p.D.esp !== "gato") { p.m = "eat"; p.t = rnd(1.5, 3); S1.play(K.spec) } else { p.m = "walk"; [p.tx, p.ty] = ponto(p.r); p.lim = 8; S1.play(K.walk) } }
      if (p.m === "walk") { const x0 = p.x, d = passo(p, p.r, p.tx, p.ty, p.sp, s); p.lim -= s; Math.abs(p.x - x0) > .05 && S1.setFlipX(p.x < x0); if (!d || p.lim < 0) { p.m = "idle"; p.t = rnd(1.2, 5); S1.play(K.idle) } }
      S1.setPosition(p.x, p.y).setDepth(p.y); p.sh.setPosition(p.x, p.y) }
    const dh = P ? Math.hypot(P.x - p.x, P.y - p.y) : 1e9; p.lb.setPosition(p.x, p.y - p.hh).setAlpha(Math.max(0, Math.min(1, (130 - dh) / 40))) };

  /* ── a cada quadro (só com o herói na fazenda) ── */
  let amb = 3; const U = (t, ms) => { const P = S.player; if (!P) return; const c = P.x / T, r = P.y / T, R = S.roomManager?.activeRoom?.id;
    if (!Z.ld && (R === "lago" || c > __LG.rect[0] - 8 && r < 30)) Z.load();
    if (!G.tp && !P.dead && !S.uiOpen && !S.transitioning) {
      if (c > 90 && c < 94.4 && r > __LG.rect[1] + 15 && r < __LG.rect[1] + 20) { if (Z.ready) G.hop(__FZ.ent[0], __FZ.ent[1], -1, 0); else if (!Z.wait) { Z.wait = 1; S.uiOpen = !0; P.setVelocity(0, 0); S.cameras.main.fadeOut(320, 0, 0, 0); Z.load(() => { Z.wait = 0; S.uiOpen = !1; G.hop(__FZ.ent[0], __FZ.ent[1], -1, 0) }) } }
      else if (c > RX + RW + 1.6 && c < RX + RW + 9) G.hop(__LG.oeste[0], __LG.oeste[1], 1, 0) }
    if (!Z.ready || !inRoom()) return; const s = Math.min(.06, ms / 1e3), v = S.cameras.main.worldView;
    if (!Z.seen) { Z.seen = 1; S.time.delayedCall(700, () => { try { __rtTitle(S, L3("Fazenda do Ziel", "Ziel's Farm"), L3("Floresta de Eldervale", "Eldervale Forest")) } catch (e) {} }) }
    if (S.__petId !== Z.act0) { Z.act0 = S.__petId; pets() }                            // adotou ou trocou: o cercado acompanha
    const near = o => o.x > v.x - 160 && o.x < v.right + 160 && o.y > v.y - 160 && o.y < v.bottom + 200;
    Z.rt?.tick(ms); for (const b of Z.an) near(b) && anda(b, s, P); for (const p of Z.pets) near(p) && petU(p, s, P);
    for (const k in Z.np) { const N = Z.np[k], d = Math.hypot(P.x - N.x, P.y - N.y); if (d < 130 && !N.oi && !S.uiOpen && N.spr.visible) { N.oi = 1; k === "esposa" && (N.spr.setFlipX(P.x > N.x), gesto(N)) } else if (d > 420) N.oi = 0 }
    const vv = __FZ.viv; Z.perto = Math.hypot(P.x - vv[0] - vv[2] / 2, P.y - vv[1]) < 330;
    if ((amb -= s) <= 0) { amb = rnd(2.5, 6.5); if (Z.rt?.noite) { amb = 20; return } const L = Z.an.map(b => [b, Math.hypot(b.x - P.x, b.y - P.y)]).filter(q => q[1] < 420 && q[0].k !== "pinto"); const q = pick(L); if (q) { const vol = .34 * (1 - q[1] / 460); q[0].k === "vaca" ? Math.random() < .45 && snd("vaca", vol) : q[0].k === "galo" ? Math.random() < .5 && snd("galo", vol * .8) : snd(q[0].k === "porco" ? "porco" : "galinha", vol) } } };
  S.events.on("update", U); S.events.once("shutdown", () => { S.events.off("update", U); S.__fz = null });
  /* placa de direção na clareira do lago */
  if (S.textures.exists("lago-seta") && __LG.seta) { const [x, y] = __LG.seta; S.add.image(x, y, "lago-seta").setOrigin(.5, 1).setDepth(y); G.solid(x, y - 4, 10, 6); G.spot(x, y + 12, () => L3("Ler a placa", "Read the sign"), () => G.say(x, y - 50, L3("Fazenda do Ziel", "Ziel's Farm"), 2200)) }
}
/* loja do cercado: o painel das lojas do jogo, com as raças da espécie e o ouro que o herói carrega */
function __fzShop(S, esp) {
  const U = S.scene.get("UI"), B = U?.shopUI, D = __FZ_ESP[esp]; if (!B || B.open || S.uiOpen) return; B.built || B.build(); B.merchant = null; B.stock = []; B.open = !0; B.root.setVisible(!1); U.game.events.emit("ui:inventory", !0);
  const bank = { camp: !0, n: () => S.stats.gold, ic: "lj-i-moeda", pay: v => { if (S.stats.gold < v) return !1; S.stats.addGold(-v); return !0 } }, ids = () => [...__PET_BY(esp), ...(esp === "gato" && __petHasOll(S) ? ["oll"] : [])], nm = __ljL(...D.t), q = __PETS[__PET_BY(esp)[0]];
  B.__lj = __lojaAbrir(U, { med: 1, dgn: 1, medMsg: 1, medNoLines: 1, medPor: S.textures.exists("ziel-p-talk") ? "ziel" : { tex: q.tex, frame: q.a.idle[0], crop: [0, 0, q.fw, q.fh] }, medName: "ZIEL", medTitle: __ljL("FAZENDA DO ZIEL", "ZIEL'S FARM"), title: __ljL("FAZENDA DO ZIEL", "ZIEL'S FARM"), medHello: [`${D.t[0]}: cada um tem seu jeito. Escolha um companheiro.`, `${D.t[1]}: each has its own temper. Pick a companion.`],
    sub: __ljL("Cada um tem seu jeito. Escolha um companheiro.", "Each has its own temper. Pick a companion."), cats: [{ id: "pet", label: nm, ic: "lj-i-pets" }], cat0: "pet", buyLabel: __ljL("Adotar", "Adopt"),
    money: () => ({ n: S.stats.gold, ic: "lj-i-moeda" }), buy: { list: () => __ljPetEntries(S, ids(), bank) },
    act: e => { const r = __ljPetAct(S, e, bank); if (r?.ok) { S.requestSave?.(400); try { __petSwap(S) } catch (er) {} const n = __PETS[e.id].nm; r.msg = __ljL(`${n} agora anda com você!`, `${n} now walks with you!`) } return r },
    onClose: () => { B.__lj = null; B.open = !1; B.root?.setVisible(!1); U.game.events.emit("ui:inventory", !1) } });
}
window.__fzDbg = () => window.__DED_GAME?.scene?.getScene?.("Game")?.__fz;
