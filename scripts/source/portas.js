/* ══ p216.236: portas novas por região ════════════════════════════════════════════════════════════════════════════════
   As portas eram desenhadas pelo código (retângulo de tábuas com um ponto dourado). Agora cada região tem a sua, feita no
   PixelLab (scripts/gerar_portas.py → scripts/build_portas.py → assets/pixel-art/doors/door3-<estilo>-<h|v>.png):
   Ruínas (madeira antiga no arco de pedra com raízes), Catacumbas (grade de cripta com caveira), Fortaleza (carvalho
   com placas rebitadas), Cidadela Glacial (madeira congelada no arco de gelo) e o portão do chefe (grade levadiça com
   bandeira e tochas) no lugar do "gate" antigo. Quadros: 0 fechada · 1–2 abrindo · 3 aberta · 4 trancada (correntes).
   • Porta de frente (h) numa parede grossa: o arco ocupa a face da parede (2 blocos) e a colisão cobre os 2 blocos, para
     o herói não "entrar" no desenho; em parede fina, o arco sobe 1 bloco acima e a colisão fica só no bloco da porta.
   • Aberta, a porta passa para baixo dos personagens (atravessa-se a passagem em vez de sumir atrás dela).
   • Trancada mostra correntes com cadeado; ao destrancar, as correntes somem e a porta abre com a animação.
   Portas de espinhos (Floresta, Deserto, Vulcão) e paredes secretas não mudam. */
const __D3 = { catacombs: "catacumbas", ruins: "ruinas", fortress: "fortaleza", glacial: "glacial", frozen: "glacial", portao: "portao" };
{ const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments);
    try { const L = this.load, op = L.path; L.setPath("");
      for (const k of new Set(Object.values(__D3))) {
        this.textures.exists(`door3-${k}-h`) || L.spritesheet(`door3-${k}-h`, `assets/pixel-art/doors/door3-${k}-h.png`, { frameWidth: 64, frameHeight: 64 });
        this.textures.exists(`door3-${k}-v`) || L.spritesheet(`door3-${k}-v`, `assets/pixel-art/doors/door3-${k}-v.png`, { frameWidth: 32, frameHeight: 64 }) }
      L.setPath(op) } catch (e) {}
    return r } }
function __d3Frame(d) { return d.state === "open" ? 3 : d.state === "locked" ? 4 : 0 }
// Passar POR BAIXO do arco: aberta, a porta fica atrás dos personagens, mas a parte de cima do arco (verga) é uma
// cópia recortada que fica NA FRENTE de quem está no vão — o herói entra sob o arco e a pedra cobre o alto da cabeça.
// Na porta lateral é o batente de baixo que fica na frente (quem passa está ao norte dele).
const __D3_VERGA = { ruinas: 25, catacumbas: 21, fortaleza: 21, glacial: 22, portao: 39 };   // linhas do quadro 64×64
function __d3Depth(d) { if (!d.__d3) return; const open = d.state === "open"; d.setDepth(open ? d.y - 40 : d.__d3Bottom);
  if (d.__d3Top) d.__d3Top.setVisible(open && d.visible).setAlpha(d.alpha) }
function __d3Over(S, d, o) {
  const im = S.add.image(d.x, d.y, d.modelKey, o === "h" ? 3 : 0).setOrigin(d.originX, d.originY);
  if (o === "h") { im.__vh = __D3_VERGA[d.__d3] ?? 22; im.setCrop(0, 0, 64, im.__vh).setDepth(d.__d3Bottom + .5); d.__d3Top = im }
  else { im.setCrop(0, 51, 32, 13).setDepth(d.y + 32.5); d.__d3Bot = im }
  d.once("destroy", () => im.destroy()) }
function __d3Apply(S, d) {
  if (!d || d.__d3 || d.__thorn || d.state === "secret" || d.def?.secret) return;
  const th = (S.level?.theme?.id ?? S.dungeon?.level?.theme?.id ?? S.levelId) || "", o = d.def.orientation;
  const st = d.def.model === "gate" ? "portao" : !d.def.model ? __D3[th] : null; if (!st) return;
  const key = `door3-${st}-${o}`; if (!S.textures.exists(key)) return;
  d.__d3 = st; d.modelKey = key; d.setTexture(key, __d3Frame(d));
  if (o === "h") {
    const W = S.dungeon?.wallLayer, wall = (c, r) => !!W?.getTileAt(c, r)?.collides, c0 = d.def.col, r0 = d.def.row;
    const tall = wall(c0 - 1, r0 + 1) && wall(c0 + 2, r0 + 1);
    if (tall) { d.setOrigin(.5, .25); d.refreshBody(); d.__d3Bottom = d.y + 48; d.__d3Dy = 32 }
    else { d.setOrigin(.5, .75); d.refreshBody(); d.body.setSize(64, 32, !1); d.body.setOffset(0, 32); d.__d3Bottom = d.y + 16 }
  } else { d.setOrigin(.5, .5); d.refreshBody(); d.__d3Bottom = d.y + 32 }
  d.cdSeal && d.isTinted && d.setTint(d.cdSeal === "key" ? 16766586 : 11569919);
  __d3Over(S, d, o); d.body.enable = d.state !== "open"; __d3Depth(d) }
{ const TS = sh.prototype.setTextureForState; sh.prototype.setTextureForState = function () {
    if (!this.__d3) return TS.apply(this, arguments); this.setFrame(__d3Frame(this)); __d3Depth(this) } }
{ const OP = sh.prototype.open; sh.prototype.open = function () {
    if (!this.__d3) return OP.apply(this, arguments);
    const was = this.state; OP.apply(this, arguments);
    if (was !== "closed" || this.state !== "open") return;
    __d3Depth(this);
    this.scene.time.delayedCall(300, () => { this.active && this.state === "open" && (this.setFrame(3), __d3Depth(this)) });
    try { this.scene.effectsRef?.burstTinted(this.x, this.y + (this.horizontal ? 24 : 0), 9073232, 10) } catch (e) {} } }
{ const SL = sh.prototype.setLocked; sh.prototype.setLocked = function (i) {
    if (!this.__d3) return SL.apply(this, arguments);
    const wasOpen = this.state === "open"; SL.apply(this, arguments);
    if (this.state === "locked" || this.state === "closed") { this.body.enable = !0; __d3Depth(this);
      this.scene.time.delayedCall(wasOpen ? 380 : 0, () => { this.active && this.state !== "open" && this.setFrame(__d3Frame(this)) }) } } }
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { for (const d of this.roomManager?.doorsGroup?.getChildren?.() ?? []) __d3Apply(this, d) } catch (e) { console.warn("[portas]", e) }
    return r } }
// portas seladas recebem uma cor (roxo = selo do chefe, dourado = chave); na arte nova (que já mostra correntes) a cor
// cheia escurecia tudo — aqui ela vira um brilho leve (mistura 65% com branco).
{ const ST = sh.prototype.setTint; sh.prototype.setTint = function (c, ...a) {
    if (!this.__d3 || c == null || a.length) return ST.call(this, c, ...a);
    const m = (s) => Math.round(((c >> s) & 255) * .35 + 255 * .65) << s; return ST.call(this, m(16) | m(8) | m(0)) } }
// porta alta: a colisão desce 1 bloco (face do arco), então a distância para abrir/mostrar "trancada" é medida a partir
// da base nova — senão o herói encostava na porta e ela não abria (o jogo mede 42 px do centro).
{ const UP = sh.prototype.update; sh.prototype.update = function (p, t) {
    // verga na frente só de quem está na metade de baixo do vão (sob o arco); quem já passou para a parte de cima ou
    // está fora da porta fica na frente dela — assim o herói entra sob o arco sem parecer "em pé" em cima da pedra
    const T = this.__d3Top; if (T && T.visible && p) { const top = this.y - this.displayHeight * this.originY, vb = top + T.__vh;
      const under = Math.abs(p.x - this.x) < 30 && p.y > vb - 2 && p.y <= top + this.displayHeight + 2;
      const pd = p.depth ?? p.y; T.setDepth(under ? Math.max(pd, top + this.displayHeight) + 1 : Math.min(vb - 1, pd - 1)) }
    if (!this.__d3Dy || !p || p.y <= this.y + 16) return UP.call(this, p, t);   // vindo de cima (voltando) a base é a de sempre
    const q = Object.create(p); Object.defineProperty(q, "y", { value: Math.max(this.y + 16, p.y - this.__d3Dy) }); return UP.call(this, q, t) } }
