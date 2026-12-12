/* ══ p216.190: goblins, orcs, golens, harpia e ciclope criados do zero (+ troll p216.193, neve p216.194, Fortaleza dos Dragões p216.207, Floresta Morta p216.208) ═════════════════════════════════════════════
   Desenhos novos (PixelLab generate-image-v2, sem referência) com caminhada, parado, golpe (preparo + ataque), dano e
   morte em 128 px — scripts/gerar_inimigos_novos.py → scripts/build_inimigos_novos.py → assets/pixel-art/enemies/v2/.
   Folha <textura>-v2, 8 colunas: 0–7 andando · 8–15 parado · 16–19 preparo · 20–23 golpe · 24–27 dano · 32–39 morte.
   Olham para a direita. Tamanho na tela: a altura do desenho novo parado (__MK_H, medida no build) fica igual à altura
   da folha antiga (__MK_OLD); o corpo físico continua o mesmo (o jogo divide o corpo pela mesma escala).
   Só os inimigos da campanha mudam; as fases de plataforma (travessias) continuam com as folhas antigas. */
const __MK_OLD = { "mk3e-goblin": 57, "mk3e-goblin-archer": 57, "mk3e-goblin-assassin": 57, "mk3e-frost-goblin": 57, "mk3e-frost-goblin-archer": 57,
  "mk3e-orc": 56, "mk3e-orc-warrior": 70,   /* p216.304: 83 → 70 (ficava ~1,3× o herói; agora ≈ 1,05×) */ "mk3e-orc-brute": 59, "mk3e-fire-elemental": 73, "mk3e-ice-elemental": 65, "mk3e-harpy": 52, "mk3e-cyclops": 61,
  "mk3e-troll": 46,
  // p216.194: neve — urso, yeti e dragão jovem do gelo eram minúsculos (33–37 px); ficam do porte certo
  "mk3e-frost-wolf": 55, "mk3e-yeti": 43, "mk3e-frost-demon": 56, "mk3e-wyrmling-frost": 53,
  // p216.207: Fortaleza dos Dragões — dragões jovens do porte do jovem do gelo, draco bem maior, sacerdote e cavaleiro do porte de um orc
  "mk3e-wyrmling": 53, "mk3e-wyrmling-shadow": 53, "mk3e-drake": 62, "mk3e-dragon-priest": 74, "mk3e-dragon-knight": 69,
  // p216.208: Floresta Morta — a muda pequena, a árvore do porte de um orc grande e o ancião bem maior (antes o ancião era menor que a muda)
  "mk3e-cursed-ent2": 49, "mk3e-cursed-ent1": 56,   /* p216.304: 75 → 56 (aparecia com 89 px, maior que o Ancião); agora ≈ 66 px, porte de um Orc Bruto */ "mk3e-cursed-ent3": 61,   /* p216.304: 125 → 61 — o Ancião Corrompido aparecia com 160 px (3× o herói); agora ≈ 78 px (1,6×), ainda o maior do bosque */
  // p216.212: Mímico — antes minúsculo, agora do porte de um goblin
  "enemy-mimic": 87,
  // p216.213: Deserto Esquecido — antes pequenos (Anúbis 35 px na tela, Mantícora 23, Estátua 29); agora Anúbis e Cultista do porte
  // de um orc, a Mantícora como uma fera média e a Estátua bem grande
  "nf-anubis": 58, "nf-manticore": 90, "nf-revived-statue": 95, "nf-pyro-cultist": 73,
  // p216.225: demônios — bruto ≈ 1,5× um herói, conjurador e demônio das sombras ≈ 1,2×, o voraz ≈ 1,55×
  "mk3e-demon": 83, "mk3e-demon-caster": 45, "enemy-shadow-demon1": 58, "enemy-shadow-demon2": 75,
  // p216.227: fantasma ≈ 1,1× um herói, cão ≈ 0,85×, lâmina ≈ 1,1×, zelote ≈ 1,25×
  "mk3e-ghost": 70, "hunter-hound": 89, "nf-pyro-ashblade": 77, "nf-pyro-zealot": 86 };   // p216.193: o troll antigo media 33 px (minúsculo); o novo fica ~1/3 maior que o orc
const __MK_H = { "mk3e-goblin": 101, "mk3e-goblin-archer": 95.5, "mk3e-goblin-assassin": 99, "mk3e-frost-goblin": 89, "mk3e-frost-goblin-archer": 96, "mk3e-orc": 114, "mk3e-orc-warrior": 108.5, "mk3e-orc-brute": 98, "mk3e-fire-elemental": 104.5, "mk3e-ice-elemental": 110, "mk3e-harpy": 80, "mk3e-cyclops": 101, "mk3e-troll": 103, "mk3e-frost-wolf": 104, "mk3e-yeti": 108, "mk3e-frost-demon": 101.5, "mk3e-wyrmling-frost": 92.5 , "mk3e-wyrmling": 96.5, "mk3e-wyrmling-shadow": 102, "mk3e-drake": 90, "mk3e-dragon-priest": 108, "mk3e-dragon-knight": 106 , "mk3e-cursed-ent2": 92, "mk3e-cursed-ent1": 106, "mk3e-cursed-ent3": 120 , "enemy-mimic": 110.5 , "nf-anubis": 115, "nf-manticore": 103, "nf-revived-statue": 113, "nf-pyro-cultist": 111.5, "mk3e-demon": 102.5, "mk3e-demon-caster": 110, "enemy-shadow-demon1": 112.5, "enemy-shadow-demon2": 120, "mk3e-ghost": 104, "hunter-hound": 81, "nf-pyro-ashblade": 85.5, "nf-pyro-zealot": 93 };   // altura (px) do desenho parado, saída de build_inimigos_novos.py
{
  const R = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i);
  for (const d of Object.values(ee)) {
    if (!d || !__MK_OLD[d.texture] || !__MK_H[d.texture]) continue;
    const o = d.texture, t = o + "-v2";
    try { Si[t] = (Si[o] ?? 1) * __MK_OLD[o] / __MK_H[o] } catch (e) {}
    d.texture = t; const a0 = d.anims || {};
    d.anims = { idle: { frames: R(8, 15), frameRate: 7, repeat: -1 }, walk: { frames: R(0, 7), frameRate: 11, repeat: -1 }, run: { frames: R(0, 7), frameRate: 14, repeat: -1 },
      hurt: { frames: R(24, 27), frameRate: 14, repeat: 0 }, death: { frames: R(32, 39), frameRate: 15, repeat: 0 }, alert: { frames: [8, 9], frameRate: 6, repeat: 0 },
      windup: { frames: R(16, 19), frameRate: 8, repeat: 0 }, strike: { frames: R(20, 23), frameRate: 14, repeat: 0 }, attack: { frames: R(16, 23), frameRate: 12, repeat: 0 } };
    // p216.213: golpes extras dos inimigos novos do deserto (cast/bite/shoot) e o "recuperar" usam o mesmo golpe
    for (const x of ["cast", "bite", "shoot"]) a0[x] && (d.anims[x] = { frames: R(16, 23), frameRate: 12, repeat: 0 });
    a0.recover && (d.anims.recover = { frames: [23], frameRate: 8, repeat: 0 });
  }
}
{const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath("");
  for (const k of Object.keys(__MK_H)) this.textures.exists(k + "-v2") || L.spritesheet(k + "-v2", `assets/pixel-art/enemies/v2/${k}.png`, { frameWidth: 128, frameHeight: 128 });
  L.setPath(op) } catch (e) {} return r }}
/* virar para o lado certo: pela direção em que anda; parado ou golpeando, olha para o herói */
{ const U0 = lh.prototype.update;
  lh.prototype.update = function () { const r = U0.apply(this, arguments);
    try { if (!this.dead && this.active && /^((mk3e|nf|enemy)-.*|hunter-hound)-v2$/.test(this.data_?.texture || "")) { const v = this.body?.velocity, P = this.scene.player, st = this.ai?.state;
      if (v && Math.abs(v.x) > 6 && st !== "telegraph" && st !== "attack" && st !== "cast") this.setFlipX(v.x < 0);
      else if (P && Math.abs(P.x - this.x) > 4) this.setFlipX(P.x < this.x) } } catch (e) {}
    return r } }
