/* ══ p216.263: gavião-real da Araí ═══════════════════════════════════════════════════════════════════════════════════════
   O "Espírito do Gavião-Real" (voa por 30 s e traz itens, poções e ouro) usava o desenho da águia do Druida. Agora a
   Araí tem o gavião dela (scripts/gerar_gaviao_arai.py → scripts/build_gaviao_arai.py → shaman-hawk.png, 64×64):
   gavião-real cinza e branco com as pontas das asas em chama-espírito verde-água; 5 quadros de bater de asas e 1
   pegando o item. O comportamento é o mesmo; só o desenho e o ritmo das asas mudam. O Druida continua com a águia. */
{ const P0 = Sd.prototype.preload; Sd.prototype.preload = function () { const r = P0.apply(this, arguments);
    try { const L = this.load, op = L.path; L.setPath("");
      this.textures.exists("shaman-hawk") || L.spritesheet("shaman-hawk", "assets/pixel-art/characters/shaman-hawk.png", { frameWidth: 64, frameHeight: 64 });
      L.setPath(op) } catch (e) {}
    return r } }
try { if (typeof __Eagle !== "undefined") {
  const U0 = __Eagle.prototype.upd;
  __Eagle.prototype.upd = function () {
    const g = this.g;
    if (this.__hawk === undefined) this.__hawk = (g.playerVisual?.classDef?.id ?? g.player?.classId) === "SHAMAN" && g.textures.exists("shaman-hawk");
    if (this.__hawk && this.spr?.active && this.spr.texture?.key !== "shaman-hawk") this.spr.setTexture("shaman-hawk", 0).setScale(.7);
    const r = U0.apply(this, arguments);
    if (this.__hawk && this.spr?.active && !this.gone) { const T = this.target, d = T ? Math.hypot(T.x - this.spr.x, T.y - 8 - this.spr.y) : 99;
      this.spr.setFrame(T && d < 22 ? 5 : Math.floor(this.t * 10) % 5) }
    return r } } } catch (e) { console.warn("[gavião]", e) }
