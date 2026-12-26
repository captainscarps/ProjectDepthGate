/* Bestiário: correções (scripts/patch_bestiary_fix.py) */
try{window.__bestiaryOpenG=__bestiaryOpen}catch(e){}
{
  const P = __BookScene.prototype;
  // registros sem nome travavam a virada de página (run(...).toUpperCase de undefined)
  const R0 = P.render;
  P.render = function () {
    for (const e of this.E || []) if (e?.d && !e.d.name) {
      const pretty = String(e.k || "?").toLowerCase().split("_").map(w => w[0].toUpperCase() + w.slice(1)).join(" ");
      let n = null; try { n = St(`enemy.${e.k}`, null) } catch (_) {}
      e.d = { ...e.d, name: n || pretty };
    }
    return R0.apply(this, arguments);
  };
  // texto mais arejado: mais espaço entre linhas e letra um pouco maior nos parágrafos
  const T0 = P.T;
  P.T = function (c, x, y, s, size = 9, color, o = {}) {
    const multi = !!o.ww || /\n/.test(String(s ?? ""));
    const q = { ...o, ls: (o.ls ?? 2) + (multi ? 3 : 1) };
    if (multi && size < 9.5) size += .5;
    return T0.call(this, c, x, y, s ?? "", size, color, q);
  };
}
{
  // índice: com muitos nomes, duas colunas por página e linhas legíveis (antes as linhas se sobrepunham)
  const P = __BookScene.prototype, I0 = P.pageIndex;
  P.pageIndex = function (c, X, PW, a, b, head) {
    const n = b - a;
    if (n <= 16) return I0.apply(this, arguments);
    let y = 44;
    if (head) { this.T(c, X + PW / 2, y, head, 11, __BK_RED, { ox: .5, st: "bold" }); this.orn(c, X + PW / 2, y + 20, 50); }
    y += 32;
    const rows = Math.ceil(n / 2), step = Math.min(17, (306 - y) / rows), CW = (PW - 6) / 2;
    for (let i = a; i < b; i++) {
      const j = i - a, col = Math.floor(j / rows), yy = Math.round(y + (j % rows) * step);
      const e = this.E[i], num = e.boss ? i - this.nC + 1 : i + 1;
      let name = `${String(num).padStart(2, "0")} ${e.d.name}`;
      const sel = (this.spread === 1 || this.spread === 2) && i === this.sel;
      const x0 = X + col * (CW + 6);
      const t = this.T(c, x0 + 4, yy, name, 8, __BK_INK, { st: sel ? "bold" : "normal" });
      while (t.width > CW - 22 && name.length > 6) { name = name.slice(0, -2); t.setText(name + "…") }
      const p = this.T(c, x0 + CW - 2, yy, String(2 * (this.FRONT + i) + 1), 8, __BK_FAINT, { ox: 1 });
      sel && (() => { const g = this.add.graphics(); g.fillStyle(7999252, .14).fillRect(x0, yy - 2, CW, 12); c.add(g); c.sendToBack(g) })();
      const z = this.add.zone(x0 + CW / 2, yy + 5, CW, Math.max(11, step)).setInteractive({ useHandCursor: !0 });
      z.on("pointerdown", () => this.go(this.FRONT + i)); z.on("pointerover", () => t.setColor(__BK_RED)); z.on("pointerout", () => t.setColor(__BK_INK));
      c.add(z);
    }
  };
}
{
  // tabelas auxiliares que não são criaturas (ex.: "anims") não entram no livro
  const B0 = __bkEntries;
  __bkEntries = function () { return B0().filter(e => e.boss || (e.d && typeof e.d === "object" && e.d.maxHp && e.d.texture)) };
}
/* ══ p216.185: chefes novos no livro e página que não passa do número ══════════════════════════════════════════════ */
Object.assign(__BK_ATK, { FIREBALL_VOLLEY: "Rajada de bolas de fogo", SKY_STRAFE: "Rasante de fogo", GROUND_SHATTER: "Chão rachado",
  METEOR: "Meteoros", SUMMON: "Invocação", FRONTAL_CONE: "Golpe em cone", SHOCK_WAVE: "Onda de choque" });
Object.assign(__BK_LORE, {
  SEREIA_A: "Ligeia, a mais velha das Sereias das Profundezas. Subiu da fenda que se abriu no Corvo do Mar e é ela quem a mantém aberta. Rasga com as garras e enfeitiça com o canto — quem para para ouvir não volta a lutar.",
  SEREIA_B: "Partênope, a irmã carmesim. Mais rápida e mais cruel que Ligeia, cerca o alvo enquanto a irmã canta. Quando uma das duas cai, a outra entra em fúria."
});
Object.assign(__BK_EXTRA_WHERE, { SEREIA_A: "Corvo do Mar — missão do Capitão Scarps", SEREIA_B: "Corvo do Mar — missão do Capitão Scarps" });
["SEREIA_A", "SEREIA_B"].forEach(k => __BK_BOSSES.includes(k) || __BK_BOSSES.splice(__BK_BOSSES.length - 1, 0, k));   // antes da Guardiã (último)
/* p216.187: dragões refeitos — o Pálido virou basalto com lava; quatro dragões novos do modo Infinito */
Object.assign(__BK_LORE, {
  PALE_DRAGON: "Nasceu dentro da montanha: escamas de basalto cinzento rachadas por veias de lava viva. Sobrevoa a caldeira, cospe bolas de fogo e rasga o chão com rasantes em chamas; quando enfurecido, faz chover meteoros.",
  DG_ESMERALDA: "Uma serpe de pescoço comprido e escamas cor de jade. O fogo dela é verde e não se apaga com água — dizem que é veneno queimando. Ataca do alto, rápida, e some antes do contra-ataque.",
  DG_ABISSAL: "A irmã sombria da Serpe Esmeralda, criada no fundo do abismo onde a luz não chega. Cospe uma chama violeta que parece engolir o ar à volta.",
  DG_SAFIRA: "Um dragão enorme de escamas azuis como o céu antes da tempestade. Seu fogo é azul e frio de olhar, mas queima como qualquer outro.",
  DG_DOURADO: "Coberto de escamas que brilham como moedas, guarda os tesouros esquecidos das profundezas. Quem o derrota sai com os bolsos cheios — se sair."
});
/* p216.193: troll novo (a página dele tinha o texto do ciclope) e goblin com espada curta */
Object.assign(__BK_LORE, {
  TROLL: "Corcunda, coberto de verrugas e musgo, mora nas cavernas úmidas das matas fundas. Arrasta um tronco de árvore como clava e esmaga tudo à frente; aguenta muito castigo e não se deixa empurrar.",
  GOBLIN_AMA: "Goblin das Profundezas Amazônicas. Usa cocar de penas de arara e pintura de urucum e jenipapo; caça em bando com lanças de ponta de pedra.",
  GOBLIN_ARCHER_AMA: "Atira dardos com uma zarabatana comprida, escondido entre as folhas. Quando você ouve o sopro, o dardo já chegou.",
  GOBLIN_ASSASSIN_AMA: "Pintado de jenipapo da cabeça aos pés, some nas sombras da mata. Ataca como uma onça, com duas facas de osso.",
  TROLL_AMA: "O troll das águas escuras da Amazônia, enfeitado de penas e pinturas. Arrasta uma borduna de madeira de lei que racha o chão.",
  ORC_WARRIOR_AMA: "Guerreiro orc da mata, com cocar de penas, escudo de fibra trançada e uma borduna entalhada. Defende o território com unhas e dentes.",
  HUNTER_HOUND_AMA: "Cão de caça das aldeias da mata, pintado de jenipapo e com colar de sementes e penas. Fareja o intruso de longe e não larga a presa.",
  FROST_WOLF: "Um urso enorme de pelo branco-azulado com estacas de gelo crescendo nas costas. Anda devagar pela neve, mas quando morde não larga.",
  YETI: "O gigante peludo das geleiras. Braços compridos, presas afiadas e um rugido que derruba neve das encostas; esmaga o chão com os dois punhos.",
  FROST_DEMON: "Um bruto do tamanho de uma porta, com chifres de carneiro, barba de pingentes e armadura de gelo que cresce na própria pele. Cada soco estilhaça o gelo.",
  DRAGON_WYRMLING_FROST: "Filhote de dragão do gelo, de escamas claras e asas brancas. Curioso e rápido, sopra um cone de geada que congela quem chega perto.",
  GOBLIN: "Pequeno, ganancioso e muito rápido. Anda agachado com sua espada curta enferrujada; sozinho é inofensivo, em bando cerca o viajante distraído."
});
/* p216.202: Boiúna, a cobra grande do rio, chefe da Aldeia da Mata (no lugar do Curupira) */
try { window.__boiDefs?.() } catch (e) {}
__BK_LORE.BOIUNA = "A Cobra Grande das lendas do rio: escamas negras e verdes, olhos amarelos que brilham na água escura. Dorme no fundo dos rios e guarda as águas da mata. Quando envenenaram o rio, a fúria dela trouxe a cheia que alagou a Aldeia da Mata. Dá botes rápidos, avança rastejando, levanta ondas e cospe jatos de água."
__BK_BOSSES.includes("BOIUNA") || __BK_BOSSES.splice(__BK_BOSSES.length - 1, 0, "BOIUNA");
/* p216.214: Anúbis vira o chefe do Deserto Esquecido; o Golem de Lava vira elite do Vulcão */
try { window.__golemElite?.() } catch (e) {}
__BK_LORE.ANUBIS = "O senhor dos mortos com cabeça de chacal, guardião da Pirâmide Esquecida. Pesa a alma de quem entra no deserto e não deixa ninguém sair com o que é da areia. Gira o cajado dourado em golpes pesados e investe sem aviso quando a luz dos olhos dele se acende."
__BK_LORE.LAVA_GOLEM_ELITE = "Um coração de magma que saiu do fundo do Vulcão de Cinzas. Anda devagar, mas cada pancada racha o chão e espalha brasa. Só os aventureiros mais preparados devem enfrentá-lo."
__BK_BOSSES.includes("ANUBIS") || __BK_BOSSES.splice(__BK_BOSSES.indexOf("LAVA_GOLEM") + 1, 0, "ANUBIS");
for (const k of ["DG_ESMERALDA", "DG_ABISSAL", "DG_SAFIRA", "DG_DOURADO"]) { __BK_BOSSES.includes(k) || __BK_BOSSES.splice(__BK_BOSSES.length - 1, 0, k); __BK_ENDLESS_BOSS.add(k) }
// definições atuais dos chefes novos (dragões refeitos e sereias) também no livro, e a arte das sereias carregada com os outros chefes
setTimeout(() => {
  try { for (const k of ["boss-sereia-a", "boss-sereia-b"]) __BDEF.has(k) || __BDEF.set(k, { type: "spritesheet", url: `assets/pixel-art/bosses/${k}.png`, cfg: { frameWidth: 128, frameHeight: 128 } }) } catch (e) {}
  try { typeof __nvSerDefs === "function" && __nvSerDefs() } catch (e) {}
  try { typeof __dgDefs === "function" && __dgDefs() } catch (e) {}
}, 0);
// o Dragão Pálido é criado depois do carregamento: ao abrir o livro, as definições novas são aplicadas de novo
{ const E0 = __bkEntries; __bkEntries = function () { try { typeof __dgDefs === "function" && __dgDefs(); typeof __nvSerDefs === "function" && __nvSerDefs(); window.__boiDefs?.() } catch (e) {} const out = E0.apply(this, arguments);
    // lugares repetidos ("Vulcão de Cinzas" e "Vulcão de Cinzas (Caldeira)…") viram um só
    for (const e of out) if (e.where?.length > 1) { const w = [...new Set(e.where)]; e.where = w.filter(x => !w.some(y => y !== x && y.includes(x))) }
    return out } }
{ const P = __BookScene.prototype, T1 = P.T, PR = P.pageEntryR;
  // página com texto demais (chefe com muitos ataques e lugares): refaz mais compacta até caber acima do número da página
  P.T = function (c, x, y, s, size = 9, color, o = {}) { const k = this.__cmp || 0; if (k && c === this.R) { size -= .45 * k; o = { ...o, ls: Math.max(0, (o.ls ?? 2) - k) } } return T1.call(this, c, x, y, s, size, color, o) };
  // nomes dos golpes das sereias no jeito delas (as duas usam os golpes das Górgonas)
  const SER = { SLAM: ["Golpe de garras", "Claw strike"], ROCKS: ["Chuva do abismo", "Abyssal rain"], SHOCKWAVE: ["Grito das profundezas", "Scream of the depths"], CHARGE: ["Bote da cauda", "Tail lunge"], PROJECTILE: ["Canto que fere", "Wounding song"], AREA_BLAST: ["Redemoinho", "Whirlpool"] };
  P.pageEntryR = function (e) {
    if (/^SEREIA_/.test(e?.k || "") && !this.__ser) { const old = {}; for (const k in SER) { old[k] = __BK_ATK[k]; __BK_ATK[k] = __L3(SER[k][0], SER[k][1], SER[k][1]) } this.__ser = 1;
      try { return P.pageEntryR.apply(this, arguments) } finally { Object.assign(__BK_ATK, old); this.__ser = 0 } }
    this.__cmp = 0; const n0 = this.R.list.length; let r = PR.apply(this, arguments);
    for (let k = 1; k <= 4 && this.__overflow; k++) { for (const o of this.R.list.slice(n0)) o.destroy(); this.__cmp = k; r = PR.apply(this, arguments) }
    this.__cmp = 0; return r;
  };
}
