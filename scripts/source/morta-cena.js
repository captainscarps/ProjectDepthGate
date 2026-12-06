/* ══ p216.256: Floresta Morta pintada como cena (estilo "noite assombrada") ═════════════════════════════════════════════
   O mapa inteiro da campanha (com as salas novas de morta-salas.js) foi repintado no PixelLab em blocos de 512 px
   (scripts/gerar_morta_cena.py → scripts/montar_morta_cena.py → assets/pixel-art/morta/mc-<i>-<j>.png, 3×2 peças de
   768×960). No jogo:
   • as peças entram por cima do chão antigo; árvores, ossos, lápides, cercas e lanternas soltas antigas somem (e a
     colisão delas sai — sem parede invisível); ficam tochas, baús, enigmas, alavancas, armadilhas, altar e portão;
   • as peças pintadas que se erguem do chão (lápides, altar, ruínas, túmulos…) têm colisão na base (__MC_SOL), posta
     antes dos enigmas se acomodarem (eles não caem em cima delas);
   • as paredes de mata continuam sendo as da fase (a pintura segue o desenho delas).
   Só na campanha (o infinito tem outra Floresta Morta). */
{const P0 = Sd.prototype.preload; Sd.prototype.preload = function () { const r = P0.apply(this, arguments);
  try { const D = this.scene.settings.data || {}, lv = D.levelId ?? D.restore?.campaign?.levelId;
    if (lv === "morta" && !D.endless) { const L = this.load, op = L.path; L.setPath("");
      for (let j = 0; j < 2; j++) for (let i = 0; i < 3; i++) this.textures.exists(`mc-${i}-${j}`) || L.image(`mc-${i}-${j}`, `assets/pixel-art/morta/mc-${i}-${j}.png`);
      L.setPath(op) } } catch (e) {}
  return r } }
const __MC_ESC = /^(nm-(tree|road|stat|bone|grass|fence|lantern|stump|rock|skull|grave|cross|bush)|mtb-)/;
function __mcBuild(S) {
  if (!S.textures.exists("mc-0-0")) return;
  for (let j = 0; j < 2; j++) for (let i = 0; i < 3; i++) S.add.image(i * 768, j * 960, `mc-${i}-${j}`).setOrigin(0).setDepth(-1.5);
  const esc = (first) => { for (const o of [...S.children.list]) { const k = o.texture?.key || "";
      if (o.visible && __MC_ESC.test(k)) { o.setVisible(!1); o.body && (o.body.enable = !1) }
      // manchas e meias-luas soltas do ambiente no chão (sombras antigas) não combinam com a pintura
      if (first && o.visible && (o.type === "Ellipse" || o.type === "Arc") && o.depth < 1.3) o.setVisible(!1) } };   // só as que já existem ao montar (as dos inimigos vêm depois)
  esc(1); for (const t of [300, 1200, 3000]) S.time.delayedCall(t, () => esc(0));
  const G = S.dungeon?.solids;
  for (const [x, y, w, h] of (typeof __MC_SOL !== "undefined" ? __MC_SOL : [])) { const z = S.add.zone(x, y, w, h); S.physics.add.existing(z, !0); z.__mc = 1; G ? G.add(z) : 0 }
}
{const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
  try { this.levelId === "morta" && !this.endlessRun?.() && !this.level?.endless && __mcBuild(this) } catch (e) { console.warn("[floresta morta]", e) }
  return r } }
