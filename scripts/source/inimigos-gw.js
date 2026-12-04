/* ══ Inimigos do cemitério com movimento de verdade (p216.79) ══════════════════════════════════════════════════════
   As folhas gw-* (zumbi, coveiro, sudário, espantalho, múmia, bruxa, lobisomem, abominação, vampiro) tinham só as 8
   direções do personagem parado: a "caminhada" girava o boneco em volta de si mesmo e ele deslizava pelo chão.
   Agora cada um tem caminhada, respiração parado e golpe (preparo + ataque) desenhados de perfil — PixelLab
   animate-pixminimax a partir do quadro de perfil (scripts/build_inimigos_gw.py → assets/pixel-art/enemies/v2/).
   Folha nova <textura>-v2: linha 0 andando, 1 parado, 2 golpe (0–3 preparo, 4–7 ataque); quadros de 64 px.
   p216.188: refeitos em 128 px com movimentos completos (scripts/gerar_inimigos_gw2.py): + linha 3 dano (4 quadros) e
   linha 4 morte (8). A Bruxa das Sepulturas agora voa na vassoura e lança o feitiço verde com a mão.   */
// p216.218: os inimigos do cemitério saíram do jogo (o cemitério agora só tem esqueletos); fica só a folha da bruxa,
// base da Velha (gw-crone2, witch-quest.js)
const __GW_V2 = ["gw-witch"];
{
  const R = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i);
  for (const d of Object.values(ee)) {
    if (!d || !__GW_V2.includes(d.texture)) continue;
    const t = d.texture + "-v2";
    try { Si[t] = (Si[d.texture] ?? 1) * .5 * (t === "gw-witch-v2" ? 1.4 : 1) } catch (e) {}   // a vassoura ocupa a largura do quadro: bruxa um pouco maior   // p216.188: quadros de 128 px (antes 64) mostrados na metade = mesmo tamanho, o dobro de detalhe
    d.texture = t;
    d.anims = { idle: { frames: R(8, 15), frameRate: 7, repeat: -1 }, walk: { frames: R(0, 7), frameRate: 11, repeat: -1 }, hurt: { frames: R(24, 27), frameRate: 14, repeat: 0 },
      death: { frames: R(32, 39), frameRate: 15, repeat: 0 }, alert: { frames: [8, 9], frameRate: 6, repeat: 0 }, windup: { frames: R(16, 19), frameRate: 8, repeat: 0 },
      strike: { frames: R(20, 23), frameRate: 14, repeat: 0 }, attack: { frames: R(16, 23), frameRate: 12, repeat: 0 } };
  }
}
{const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath("");
  for (const k of __GW_V2) this.textures.exists(k + "-v2") || L.spritesheet(k + "-v2", `assets/pixel-art/enemies/v2/${k}.png`, { frameWidth: 128, frameHeight: 128 });
  L.setPath(op) } catch (e) {} return r }}
/* p216.185: virar para o lado certo. As folhas -v2 olham para a direita e o jogo vira o desenho pela direção em que o
   inimigo anda; parado (a bruxa ataca de longe e espera) ou preparando/dando o golpe, olha para o herói — antes um trecho
   antigo do cemitério (das folhas de 8 direções) travava o desenho sem virar e eles andavam de costas para a esquerda. */
{ const U0 = lh.prototype.update;
  lh.prototype.update = function () { const r = U0.apply(this, arguments);
    try { if (!this.dead && this.active && /^gw-.*-v2$/.test(this.data_?.texture || "")) { const v = this.body?.velocity, P = this.scene.player, st = this.ai?.state;
      if (v && Math.abs(v.x) > 6 && st !== "telegraph" && st !== "attack" && st !== "cast") this.setFlipX(v.x < 0);
      else if (P && Math.abs(P.x - this.x) > 4) this.setFlipX(P.x < this.x) } } catch (e) {}
    return r } }
