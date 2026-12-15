/* Progressão de nível da CAMPANHA mais lenta: antes o herói chegava ao nível 15 na metade da campanha.
   Curva convexa: os primeiros níveis continuam rápidos, os últimos pedem até 2,3x mais XP (nível 15: 18.600 → ~42.800).
   O Modo Infinito continua com a curva antiga. Quem já tem herói salvo mantém o nível (nunca desce). */
{ const __xpOld = Object.getOwnPropertyDescriptor(Eh.prototype, "xpForNext").get;
  const __xpCamp = hr.map((v, i) => i === 0 ? 0 : Math.round(v * (1 + 1.3 * Math.pow(i / (hr.length - 1), 1.25)) / 10) * 10);
  window.__xpCamp = __xpCamp;
  Object.defineProperty(Eh.prototype, "xpForNext", { configurable: true, get() {
    if (this.scene.endlessRun?.()) return __xpOld.call(this);
    return this.level >= dr ? null : __xpCamp[this.level];
  } }); }
