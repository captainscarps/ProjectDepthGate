/* ══ Rotina dos moradores: dados (p216.447) ═══════════════════════════════════════════════════════════════════════════
   Tudo o que se ajusta fica aqui: velocidade do relógio, horários, casas, portas, lugares e a rotina de cada morador. O motor está em rotina.js.
   Região nova: some uma entrada em __RT_REG. Morador novo: uma linha em `gente`. Posições = PÉS, em pixels do mapa. Horas em decimal (6.5 = 06:30).
   rot: [hora em que SAI, lugar] em ordem; o último lugar vale até a primeira hora do dia seguinte. jit: atraso ou adianto sorteado por dia, em minutos.
   Folhas: scripts/build_rotina.py (GENTE = altura do desenho em pixels). */
const __RT_H = { /*GENTE*/"ferreiro":104,"farias":100,"sarah":100,"mercador":71,"scarps":94,"ziel":100,"esposa":100,"rapaz":65,"moca":62,"lavrador":66,"elfa":62,"alline":104,"aprendiz":54,"carcereiro":56,"maria":104,"olivia":104,"paje":48,"menino":75,"elfo":65,"feirante":63,"crianca":75/*FIM*/ };
const __RT_T = {
  minSeg: 1, noiteX: 2.5,                                                     // 1 minuto de jogo por segundo; das 19 às 6 corre 2,5 vezes mais rápido
  amanhecer: 6, manha: 7, tarde: 12, entardecer: 17, noite: 19, madrugada: 0,  // períodos
  abre: 7, fecha: 18, acorda: 7, anoitece: 18, inicio: 8 };
const __RT_REG = {
  refugio: {
    vel: 34, alt: 28, porMin: 1,
    /* casa: [desenho, x, y da base] · porta: [x, y do limiar] · vao e janelas em pixels do desenho */
    casas: {
      c_ferreiro: { n: ["Casa do Rafael", "Rafael's House"], tex: "rt-casa-ferreiro", at: [98, 786], vao: [47, 81, 15, 31], jan: [[39, 61, 11, 9], [62, 61, 11, 9], [21, 91, 11, 9], [80, 91, 11, 9]] },
      c_gatos: { n: ["Casa da Alline", "Alline's House"], tex: "rt-casa-gatos", at: [222, 786], vao: [42, 84, 18, 30], jan: [[44, 46, 15, 16], [18, 84, 15, 9], [71, 84, 14, 8]] },
      c_mercador: { n: ["Casa do Vendedor", "The Vendor's House"], tex: "rt-casa-mercador", at: [335, 791], vao: [36, 79, 14, 27], jan: [[26, 54, 10, 11], [50, 54, 11, 11]] },
      estalagem: { n: ["Estalagem", "Inn"], tex: "rt-casa-estalagem", at: [482, 786], vao: [65, 94, 27, 37], jan: [[32, 66, 10, 12], [61, 66, 10, 12], [89, 66, 10, 12], [118, 66, 10, 12]], sempre: 1 },
      c_sarah: { n: ["Casa da Sarah", "Sarah's House"], src: ["vh-herb-hut", null, 896, 228], vao: [108, 92, 15, 26], jan: [[87, 98, 9, 9], [135, 98, 9, 9]] },
      c_doca: { n: ["Casa da Doca", "Dock House"], src: ["rf-dock", "d0", 595, 890], vao: [44, 73, 14, 25], jan: [[22, 68, 10, 9], [71, 68, 10, 9]] },
    },
    /* passagens para dentro: [x, y] do lado de fora e do lado de dentro */
    portas: {
      forja: { fora: [464, 292], dentro: ["forja", 1248, 244], casa: 1 },
      taverna: { fora: [129, 288], dentro: ["taverna", 1392, 554], src: ["vh-props", "cabin", 132, 300], vao: [61, 112, 19, 25], jan: [[30, 120, 5, 11], [44, 120, 5, 11], [119, 104, 5, 11]] },
    },
    lugares: {
      bigorna: { a: "forja", p: [1359, 200], v: "lado" }, fornalha: { a: "forja", p: [1382, 144], v: "lado" }, alline: { a: "forja", p: [1286, 204] },
      barraca: { p: [400, 426] }, caldeirao: { p: [931, 297] }, canteiro: { p: [748, 262], v: "costas" }, doca: { p: [715, 856] },
      almoco: { p: [486, 496], v: "frente" }, fogueira: { p: [482, 480] }, durgan: { p: [584, 336] }, cercado: { p: [244, 562] }, brincar: { p: [520, 372] },
      balcao: { a: "taverna", p: [1392, 446], via: [[1334, 432], [1302, 432]], v: "frente" }, salao: { a: "taverna", p: [1392, 463] },
      m1: { a: "taverna", p: [1520, 472], v: "lado" }, m2: { a: "taverna", p: [1272, 528], v: "lado", d: 1 }, m3: { a: "taverna", p: [1518, 530], v: "lado" }, m4: { a: "taverna", p: [1428, 463], v: "lado" }, m5: { a: "taverna", p: [1360, 514], v: "lado", d: 1 }, m6: { a: "taverna", p: [1362, 463], v: "lado", d: 1 }, m7: { a: "taverna", p: [1282, 556], v: "lado", d: 1 },
      h_war: { p: [464, 386] }, h_ber: { p: [588, 486] }, h_arc: { p: [344, 606] }, h_rog: { p: [300, 494] }, h_mag: { p: [694, 346] }, h_dru: { p: [738, 318] }, h_sha: { p: [262, 376] }, h_nec: { p: [452, 644] }, sv_par: { p: [552, 352] }, h_hun: { p: [792, 622] },
      t_ber: { a: "taverna", p: [1312, 492], d: 1 }, t_rog: { a: "taverna", p: [1484, 496] }, t_hun: { a: "taverna", p: [1440, 514] }, t_dru: { a: "taverna", p: [1336, 466], d: 1 }, t_sha: { a: "taverna", p: [1254, 480], d: 1 }, t_nec: { a: "taverna", p: [1536, 516] },
      d_war: { a: "taverna", p: [1330, 478], dorme: 1 }, d_mag: { a: "taverna", p: [1358, 478], dorme: 1 }, d_ber: { a: "taverna", p: [1420, 478], dorme: 1 }, d_arc: { a: "taverna", p: [1448, 478], dorme: 1 }, d_hun: { a: "taverna", p: [1330, 522], dorme: 1 }, d_dru: { a: "taverna", p: [1358, 522], dorme: 1 }, d_sha: { a: "taverna", p: [1264, 492], dorme: 1 }, d_rog: { a: "taverna", p: [1496, 459], dorme: 1 }, d_nec: { a: "taverna", p: [1520, 492], dorme: 1 },      // dormindo na mesa (taverna-noite.js)
      f1: { p: [552, 486] }, f2: { p: [470, 444] }, f3: { p: [556, 452] }, f3b: { p: [512, 440] },
    },
    /* estabelecimentos: abre/fecha próprios, responsável e o ponto de uso */
    est: {
      forja: { n: ["FORJA", "FORGE"], abre: 7, fecha: 18, resp: "rafael", papel: "ferreiro" }, barraca: { n: ["VENDEDOR", "VENDOR"], abre: 7, fecha: 18, resp: "vendedor", papel: "comerciante", it: "vendor" },
      herborista: { n: ["SARAH", "SARAH"], abre: 7, fecha: 18, resp: "sarah", papel: "herborista", it: "herb" }, taverna: { n: ["TAVERNA", "TAVERN"], abre: 0, fecha: 24, resp: "farias", papel: "taverneiro", it: "cabin" },
    },
    /* heróis: dormem na taverna (d_*) e levantam às 7h */
    /* av = quem já existe no Refúgio (o motor esconde e mostra) · g = folha de caminhada · heroi = classe (usa o próprio boneco) · por = retrato */
    gente: [
      { id: "rafael", n: "RAFAEL", g: "ferreiro", por: "ferreiro", casa: "c_ferreiro", posto: "bigorna", rot: [[6.55, "bigorna"], [12, "almoco"], [12.75, "bigorna"], [18, "casa"]] },
      { id: "brokk", n: "BROKK", g: "aprendiz", casa: "c_ferreiro", posto: "fornalha", rot: [[6.75, "fornalha"], [18.15, "casa"]], se: "brokk" },
      { id: "olivia", n: "OLIVIA", g: "olivia", por: "olivia", casa: "c_ferreiro", posto: "brincar", kid: 1, vel: 44, rot: [[7.6, "brincar"], [17.6, "casa"]] },
      { id: "alline", n: "ALLINE", g: "alline", por: "alline", casa: "c_gatos", posto: "alline", rot: [[7.1, "alline"], [17.5, "casa"]], se: "alline" },
      { id: "menino", n: ["MENINO", "BOY"], g: "menino", casa: "c_gatos", posto: "cercado", kid: 1, vel: 42, rot: [[7.8, "cercado"], [17.3, "casa"]], se: "menino" },
      { id: "vendedor", n: ["VENDEDOR", "VENDOR"], g: "mercador", casa: "c_mercador", posto: "barraca", rot: [[6.6, "barraca"], [18.05, "casa"]] },
      { id: "sarah", n: "SARAH", g: "sarah", por: "herborista", casa: "c_sarah", posto: "caldeirao", rot: [[6.2, "canteiro"], [6.75, "caldeirao"], [12.2, "canteiro"], [13, "caldeirao"], [18.1, "casa"]] },
      { id: "farias", n: "FARIAS", g: "farias", por: "farias", casa: "estalagem", posto: "balcao", rot: [[9.2, "balcao"], [22.15, "casa"]] },
      { id: "maria", n: "MARIA", g: "maria", por: "maria", casa: "estalagem", posto: "salao", rot: [[9.35, "salao"], [22.3, "casa"]] },
      { id: "scarps", n: ["CAPITÃO SCARPS", "CAPTAIN SCARPS"], g: "scarps", por: "scarps", casa: "c_doca", posto: "doca", rot: [[6.1, "doca"], [20, "casa"]], se: "scarps" },
      { id: "paje", n: ["PAJÉ", "SHAMAN ELDER"], g: "paje", casa: "estalagem", posto: "fogueira", rot: [[2.5, "casa"], [10.5, "fogueira"]], se: "paje" },
      { id: "durgan", n: "DURGAN", g: "carcereiro", casa: "estalagem", posto: "durgan", rot: [[6.9, "durgan"], [18.3, "casa"]], se: "carcereiro" },
      { id: "elfo", g: "elfo", casa: "estalagem", posto: "m1", rot: [[10.4, "m1"], [21.6, "casa"]] }, { id: "rapaz", g: "rapaz", casa: "c_mercador", posto: "m2", rot: [[10.9, "m2"], [21.2, "casa"]] },
      { id: "moca", g: "moca", casa: "c_gatos", posto: "m3", rot: [[10.6, "m3"], [20.6, "casa"]] }, { id: "feirante", g: "feirante", casa: "c_mercador", posto: "m4", rot: [[11.4, "m4"], [21.8, "casa"]] },
      { id: "lavrador", g: "lavrador", casa: "c_mercador", posto: "m5", rot: [[11.8, "m5"], [20.9, "casa"]] }, { id: "elfa", g: "elfa", casa: "estalagem", posto: "m6", rot: [[12.3, "m6"], [21.4, "casa"]] },
      { id: "crianca", g: "crianca", casa: "c_gatos", posto: "m7", kid: 1, rot: [[10.65, "m7"], [20.65, "casa"]] },
      { id: "WARRIOR", heroi: 1, casa: "estalagem", rot: [[7.05, "h_war"], [18.6, "f1"], [21.5, "d_war"]] }, { id: "BERSERKER", heroi: 1, casa: "estalagem", rot: [[7.05, "h_ber"], [15, "t_ber"], [21.7, "d_ber"]] },
      { id: "ARCHER", heroi: 1, casa: "estalagem", rot: [[7.05, "h_arc"], [18.9, "f2"], [21.2, "d_arc"]] }, { id: "ROGUE", heroi: 1, posto: "sv_par", casa: "estalagem", rot: [[7.05, "h_rog"], [14, "t_rog"], [22, "d_rog"]] },
      { id: "MAGE", heroi: 1, casa: "estalagem", rot: [[7.05, "h_mag"], [19.1, "f3b"], [21, "d_mag"]] }, { id: "DRUID", heroi: 1, casa: "estalagem", rot: [[7.05, "h_dru"], [16, "t_dru"], [21.1, "d_dru"]] },
      { id: "SHAMAN", heroi: 1, casa: "estalagem", rot: [[7.05, "h_sha"], [18.4, "f3"], [21.9, "d_sha"]] }, { id: "NECROMANCER", heroi: 1, posto: "sv_par", casa: "estalagem", rot: [[7.05, "h_nec"], [22.3, "d_nec"]] },   // Valthor é da noite: o último a dormir
      { id: "HUNTER", heroi: 1, casa: "estalagem", rot: [[7.05, "h_hun"], [15.5, "t_hun"], [21.35, "d_hun"]] },
    ] },
  fazenda: {
    vel: 52, alt: 47, porMin: 1,
    casas: { c_fazenda: { n: ["Casa da fazenda", "Farmhouse"], src: ["fz-pecas", "casa", 5592, 578], vao: [104, 222, 35, 54], apaga: [[175, 220, 26, 28], [113, 170, 18, 19]], acesa: [[42, 220, 28, 28]] } },
    portas: {},
    lugares: { celeiro: { p: [5872, 652] }, vacas: { p: [5256, 838], v: "frente" }, galinhas: { p: [6430, 842], v: "frente" }, horta: { p: [5736, 322], v: "costas" }, varanda: { p: [5650, 624] }, girassois: { p: [5180, 760], v: "costas" } },
    est: { fazenda: { n: ["FAZENDA DO ZIEL", "ZIEL'S FARM"], abre: 7, fecha: 18, resp: "ziel", papel: "fazendeiro" } },
    gente: [
      { id: "ziel", n: "ZIEL", g: "ziel", por: "ziel", alt: 47, casa: "c_fazenda", posto: "celeiro", rot: [[6.2, "galinhas"], [6.7, "celeiro"], [9, "vacas"], [10.2, "celeiro"], [12, "casa"], [13, "celeiro"], [15.5, "galinhas"], [16.5, "celeiro"], [18.05, "casa"]] },
      { id: "esposa", n: "DONA YONNE", g: "esposa", por: "esposa", alt: 44.5, casa: "c_fazenda", posto: "varanda", rot: [[6.6, "horta"], [9.3, "varanda"], [11.6, "casa"], [13.3, "varanda"], [15, "girassois"], [16.3, "varanda"], [17.7, "casa"]] },
    ] },
};
