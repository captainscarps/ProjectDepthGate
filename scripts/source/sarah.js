/* ══ Sarah, a herborista (p216.373) ══
   Antes "Herborista"; agora tem nome e rosto de fala (10 expressões em assets/pixel-art/npc/herborista-p-*.png:
   talk, smile, calm, special, aggression, sadness + worry, smug, doubt, shout). Ao falar com ela abre a caixa de
   fala com retrato (__hubDlg) e só depois a loja. Primeira conversa: apresentação completa; depois, uma fala por visita. */
{
  const P0 = bo.prototype.preload;
  bo.prototype.preload = function () {
    const r = P0.apply(this, arguments);
    try {
      const L = this.load, op = L.path, N = "assets/pixel-art/npc/";
      L.setPath("");
      this.textures.exists("sarah") || L.spritesheet("sarah", N + "sarah.png", { frameWidth: 128, frameHeight: 128 });
      for (const e of ["talk", "smile", "calm", "special", "aggression", "sadness", "worry", "smug", "doubt", "shout"])
        this.textures.exists("herborista-p-" + e) || L.image("herborista-p-" + e, `${N}herborista-p-${e}.png`);
      L.setPath(op);
    } catch (e) {}
    return r;
  };
  const sl = (pt, en, es, e) => ({ t: __L3(pt, en, es), name: "SARAH", por: "herborista", e });
  const INTRO = () => [
    sl("Ervas, tônicos e poções, aprendi tudo com meu Pai.", "Herbs, tonics and potions. I learned everything from my Father.", "Hierbas, tónicos y pociones. Todo lo aprendí de mi Padre.", "talk"),
    sl("Me chamo Sarah. Esse caldeirão nunca esvazia, então não se preocupe em guardar: leve quantas precisar.", "My name is Sarah. This cauldron never runs dry, so don't hold back: take as many as you need.", "Me llamo Sarah. Este caldero nunca se vacía, así que no te contengas: lleva cuantas necesites.", "smile"),
    sl("Plantei estas flores em terra do Abismo. Parece loucura, mas curam melhor assim.", "I planted these flowers in Abyss soil. Sounds mad, but they heal better that way.", "Planté estas flores en tierra del Abismo. Suena a locura, pero curan mejor así.", "smug"),
    sl("Só não me peça veneno. Isso o Pai nunca me ensinou... e eu nunca quis aprender.", "Just don't ask me for poison. Father never taught me that... and I never wanted to learn.", "Solo no me pidas veneno. Padre nunca me lo enseñó... y yo nunca quise aprenderlo.", "calm"),
    sl("Então? Do que você precisa?", "So? What do you need?", "¿Y bien? ¿Qué necesitas?", "talk"),
  ];
  const POOL = [
    [sl("Ervas frescas e um pouco de magia. Do que você precisa?", "Fresh herbs and a little magic. What do you need?", "Hierbas frescas y un poco de magia. ¿Qué necesitas?", "smile")],
    [sl("A dourada protege, mas não dura. Use na hora certa.", "The golden one protects, but it doesn't last. Use it at the right moment.", "La dorada protege, pero no dura. Úsala en el momento justo.", "calm")],
    [sl("A laranja acende a fúria; a azul devolve a magia na hora.", "The orange one kindles fury; the blue one brings your magic right back.", "La naranja enciende la furia; la azul devuelve la magia al instante.", "smug")],
    [sl("Voltou inteiro? Que bom. O Pai dizia que o melhor remédio é ver o freguês voltar.", "Back in one piece? Good. Father used to say the best remedy is seeing a customer return.", "¿Volviste de una pieza? Qué bien. Padre decía que el mejor remedio es ver volver al cliente.", "smile")],
    [sl("Você está com uma cara horrível. Sente um pouco, respire e beba isto.", "You look dreadful. Sit a moment, breathe, and drink this.", "Tienes un aspecto horrible. Siéntate un rato, respira y bebe esto.", "worry")],
    [sl("Isso aí fora ficou pior, não é? Dá para ver nos seus olhos.", "It got worse out there, didn't it? I can see it in your eyes.", "Allá afuera se puso peor, ¿verdad? Se te nota en la mirada.", "sadness")],
    [sl("Não encoste no caldeirão! ... Brincadeira. Só queima um pouquinho.", "Don't touch the cauldron! ... Kidding. It only burns a little.", "¡No toques el caldero! ... Es broma. Solo quema un poquito.", "shout"), sl("Sério, não encoste.", "Seriously, don't touch it.", "En serio, no lo toques.", "doubt")],
    [sl("Está me olhando assim por quê? Tenho folha no cabelo, é isso?", "Why are you staring? Do I have a leaf in my hair?", "¿Por qué me miras así? ¿Tengo una hoja en el pelo?", "special")],
  ];
  const F0 = Fl.prototype.__herbShop;
  Fl.prototype.__herbShop = function () {
    if (this.panel || this.__busy) return;
    const h = this.herb;
    let met = !1; const key = __svK("depthgate:sarahMet");
    try { met = localStorage.getItem(key) === "1" } catch (e) {}
    const lines = met ? POOL[(this.__sarahN = (this.__sarahN ?? Math.floor(Math.random() * POOL.length)) + 1) % POOL.length] : INTRO();
    if (!met) try { localStorage.setItem(key, "1") } catch (e) {}
    h && h.s && h.s.play("elf-1-talk", !0);
    this.__hubDlg(lines, () => { h && h.s && h.s.play("elf-1-idle", !0); this.time.delayedCall(80, () => this.__hsOpen()) });
  };
  // corpo novo (p216.374): cabelo cobre ondulado, olhos verdes, blusa verde com friso dourado — como no retrato
  const I0 = Fl.prototype.__herbInit;
  Fl.prototype.__herbInit = function () {
    const r = I0.apply(this, arguments);
    try {
      const h = this.herb;
      if (h && h.s && this.textures.exists("sarah")) {
        const A = this.anims, mk = (k, fr, rate) => A.exists(k) || A.create({ key: k, frames: A.generateFrameNumbers("sarah", fr), frameRate: rate, repeat: -1 });
        mk("sarah-idle", { start: 0, end: 7 }, 5); mk("sarah-talk", { start: 8, end: 16 }, 8);
        const s = h.s, P = s.play.bind(s);
        s.setTexture("sarah", 0).setOrigin(.5, .961).setScale(.2477);
        s.play = (k, ...a) => P(typeof k === "string" ? k.replace("elf-1-", "sarah-") : k, ...a);
        s.play("sarah-idle");
      }
    } catch (e) { console.warn("[sarah]", e) }
    return r;
  };
}
