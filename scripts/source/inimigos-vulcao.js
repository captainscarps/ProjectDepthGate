/* ══ p216.189: inimigos do vulcão com movimento de verdade ═════════════════════════════════════════════════════════
   As folhas mb-* (bruto de magma, perseguidor de brasas, espírito das cinzas, sábio dos cristais, besta meteórica, colosso
   de basalto) eram um boneco de frente só com tons trocados ("andar" e "golpe" eram o mesmo desenho piscando). Agora
   cada um tem desenho de perfil e caminhada, parado, golpe (preparo + ataque), dano e morte — PixelLab em 128 px
   (scripts/gerar_inimigos_vulcao.py → scripts/build_inimigos_vulcao.py → assets/pixel-art/enemies/v2/<textura>.png).
   Folha <textura>-v2, quadros de 128 px, 8 colunas: 0–7 andando · 8–15 parado · 16–19 preparo · 20–23 golpe · 24–27 dano ·
   32–39 morte. Mostrados na metade da escala antiga (mesmo tamanho na tela, o dobro de detalhe). Olham para a direita. */
const __MB_V2 = ["mb-magma-brute", "mb-cinder-stalker", "mb-ash-spirit", "mb-crystal-sage", "mb-meteoro", "mb-basalt-colossus"];
{
  const R = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i);
  for (const d of Object.values(ee)) {
    if (!d || !__MB_V2.includes(d.texture)) continue;
    const t = d.texture + "-v2";
    try { Si[t] = (Si[d.texture] ?? 1) * .5 } catch (e) {}
    d.texture = t;
    d.anims = { idle: { frames: R(8, 15), frameRate: 7, repeat: -1 }, walk: { frames: R(0, 7), frameRate: 10, repeat: -1 }, hurt: { frames: R(24, 27), frameRate: 14, repeat: 0 },
      death: { frames: R(32, 39), frameRate: 15, repeat: 0 }, alert: { frames: [8, 9], frameRate: 6, repeat: 0 }, windup: { frames: R(16, 19), frameRate: 8, repeat: 0 },
      strike: { frames: R(20, 23), frameRate: 14, repeat: 0 }, attack: { frames: R(16, 23), frameRate: 12, repeat: 0 } };
  }
}
{const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath("");
  for (const k of __MB_V2) this.textures.exists(k + "-v2") || L.spritesheet(k + "-v2", `assets/pixel-art/enemies/v2/${k}.png`, { frameWidth: 128, frameHeight: 128 });
  L.setPath(op) } catch (e) {} return r }}
/* virar para o lado certo: pela direção em que anda; parado ou golpeando, olha para o herói */
{ const U0 = lh.prototype.update;
  lh.prototype.update = function () { const r = U0.apply(this, arguments);
    try { if (!this.dead && this.active && /^mb-.*-v2$/.test(this.data_?.texture || "")) { const v = this.body?.velocity, P = this.scene.player, st = this.ai?.state;
      if (v && Math.abs(v.x) > 6 && st !== "telegraph" && st !== "attack" && st !== "cast") this.setFlipX(v.x < 0);
      else if (P && Math.abs(P.x - this.x) > 4) this.setFlipX(P.x < this.x) } } catch (e) {}
    return r } }
