/* ══ p216.191: todos os esqueletos criados do zero — os oito inimigos e o Servo Erguido (lacaio do Necromante) ══════
   Desenhos novos (PixelLab generate-image-v2, sem referência) com caminhada, parado, golpe (preparo + ataque), dano e
   morte (os ossos desmontam) em 128 px — scripts/gerar_esqueletos.py → scripts/build_esqueletos.py → enemies/v2/.
   O lacaio usa a mesma ficha (classe Wh lê ee.NECRO_SERVANT / ee.SKELETON), então os invocados também mudam.
   Folha <textura>-v2, 8 colunas: 0–7 andando · 8–15 parado · 16–19 preparo · 20–23 golpe · 24–27 dano · 32–39 morte.
   Olham para a direita. Tamanho na tela: a altura do desenho novo parado (__SK_H, medida no build) fica igual à altura
   da folha antiga (__SK_OLD); o corpo físico continua o mesmo (o jogo divide o corpo pela mesma escala).
   As fases de plataforma (travessias) continuam com as folhas antigas. */
const __SK_OLD = { "mk3e-skeleton": 56, "mk3e-skeleton-archer": 58, "mk3e-skeleton-mage": 56, "mk3e-skeleton-warrior": 62, "mk3e-ice-skeleton": 62,
  "nf-skeleton-legion": 58, "nf-skeleton-sharp": 64, "nf-skeleton-spear": 82, "necro-servant": 71 };   /* p216.304: 58 → 71 — o Servo Erguido (lacaio do Necromante) ficava com 36 px (≈ 3/4 do herói); agora ≈ 44 px */   // altura do desenho antigo (quadro 0)
const __SK_H = { "mk3e-skeleton": 96, "mk3e-skeleton-archer": 116, "mk3e-skeleton-mage": 104.5, "mk3e-skeleton-warrior": 110, "mk3e-ice-skeleton": 98, "nf-skeleton-legion": 112, "nf-skeleton-sharp": 111, "nf-skeleton-spear": 99.5, "necro-servant": 115 };   // altura (px) do desenho parado, saída de build_esqueletos.py
{
  const R = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i);
  for (const d of Object.values(ee)) {
    if (!d || !__SK_OLD[d.texture] || !__SK_H[d.texture]) continue;
    const o = d.texture, t = o + "-v2";
    try { Si[t] = (Si[o] ?? 1) * __SK_OLD[o] / __SK_H[o] } catch (e) {}
    d.texture = t;
    d.anims = { idle: { frames: R(8, 15), frameRate: 7, repeat: -1 }, walk: { frames: R(0, 7), frameRate: 11, repeat: -1 }, run: { frames: R(0, 7), frameRate: 14, repeat: -1 },
      hurt: { frames: R(24, 27), frameRate: 14, repeat: 0 }, death: { frames: R(32, 39), frameRate: 15, repeat: 0 }, alert: { frames: [8, 9], frameRate: 6, repeat: 0 },
      windup: { frames: R(16, 19), frameRate: 8, repeat: 0 }, strike: { frames: R(20, 23), frameRate: 14, repeat: 0 }, attack: { frames: R(16, 23), frameRate: 12, repeat: 0 } };
  }
}
{const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath("");
  for (const k of Object.keys(__SK_H)) this.textures.exists(k + "-v2") || L.spritesheet(k + "-v2", `assets/pixel-art/enemies/v2/${k}.png`, { frameWidth: 128, frameHeight: 128 });
  L.setPath(op) } catch (e) {} return r }}
/* virar para o lado certo: pela direção em que anda; parado ou golpeando, olha para o herói */
{ const U0 = lh.prototype.update;
  lh.prototype.update = function () { const r = U0.apply(this, arguments);
    try { if (!this.dead && this.active && /^(mk3e-(ice-)?skeleton.*|nf-skeleton-[a-z]+|necro-servant)-v2$/.test(this.data_?.texture || "")) { const v = this.body?.velocity, P = this.scene.player, st = this.ai?.state;
      if (v && Math.abs(v.x) > 6 && st !== "telegraph" && st !== "attack" && st !== "cast") this.setFlipX(v.x < 0);
      else if (P && Math.abs(P.x - this.x) > 4) this.setFlipX(P.x < this.x) } } catch (e) {}
    return r } }
