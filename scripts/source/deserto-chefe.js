/* ══ p216.214: Anúbis é o chefe do Deserto Esquecido e o Golem de Lava vira elite do Vulcão de Cinzas ══════════════════
   · Anúbis (folha nova nf-anubis-v2, p216.213) ganha ficha de chefe (Yt.ANUBIS) e assume a sala final da Pirâmide
     Esquecida no lugar do Golem de Lava. Como ele agora é o chefe, os Guardiões de Anúbis comuns saem do deserto
     (viram Estátuas Despertas / Legionários).
   · Golem de Lava vira inimigo de elite (ee.LAVA_GOLEM_ELITE, mesma arte do chefe, um pouco menor) numa sala do Vulcão.
     A folha boss-lava-golem só é carregada no Vulcão (__bossOfLevel em limpeza-assets.js). Ele segue sorteável como chefe do modo infinito. */
const __AN_R = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i);
try {
  Yt.ANUBIS || (Yt.ANUBIS = { ...Yt.ABYSS_GUARDIAN, name: "Anúbis", subtitle: "Senhor do Deserto Esquecido", texture: "nf-anubis-v2", scale: 1.32,
    bodySize: 30, maxHp: 66, speed: 64, phase2: { ...Yt.ABYSS_GUARDIAN.phase2, tint: 0xffe08a },
    intro: { awaken: "OS OLHOS DE ANÚBIS SE ACENDEM...", objective: "DERROTE ANÚBIS", roarSound: "sfx-beast-alert" },
    anims: { idle: { frames: __AN_R(8, 15), frameRate: 7, repeat: -1 }, walk: { frames: __AN_R(0, 7), frameRate: 10, repeat: -1 },
      attack: { frames: __AN_R(16, 23), frameRate: 12, repeat: 0 }, hurt: { frames: __AN_R(24, 27), frameRate: 12, repeat: 0 },
      death: { frames: __AN_R(32, 39), frameRate: 8, repeat: 0 }, windup: { frames: __AN_R(16, 19), frameRate: 8, repeat: 0 },
      strike: { frames: __AN_R(20, 23), frameRate: 14, repeat: 0 }, phase: { frames: [8, 9, 10, 11, 16, 17, 18, 19], frameRate: 9, repeat: 0 },
      special: { frames: [18, 19], frameRate: 6, repeat: -1 } } });
  try { __BEL.ANUBIS = "holy" } catch (e) {}
} catch (e) { console.warn("[anúbis]", e) }
try { // a Pirâmide Esquecida passa a ser de Anúbis; os Guardiões comuns saem das salas do deserto
  const L = ki.temple; if (L) for (const r of L.rooms) {
    r.boss === "LAVA_GOLEM" && (r.boss = "ANUBIS");
    for (const e of r.enemies || []) e.type === "ANUBIS_WARDEN" && (e.type = "REVIVED_STATUE") } } catch (e) {}
function __golemElite() { try { // Golem de Lava de elite (mesma arte do chefe; anima como inimigo) — o Yt.LAVA_GOLEM só existe depois do boot
  const G = Yt.LAVA_GOLEM?.anims, B = ee.MB_BASALT_COLOSSUS;
  if (G && B && !ee.LAVA_GOLEM_ELITE) {
    ee.LAVA_GOLEM_ELITE = { ...B, name: "Golem de Lava", texture: "boss-lava-golem", sizeClass: "large", bodySize: 30, speed: 54, maxHp: 46, damage: 5, knockbackResist: 1,
      xp: 520, gold: { min: 45, max: 80, chance: 1 },
      ai: { ...B.ai, attacks: (B.ai?.attacks || []).map(a => ({ ...a, damage: (a.damage || 4) + 1 })) },
      anims: { idle: { frames: G.idle.frames, frameRate: 7, repeat: -1 }, walk: { frames: G.walk.frames, frameRate: 10, repeat: -1 },
        run: { frames: G.walk.frames, frameRate: 13, repeat: -1 }, alert: { frames: G.idle.frames.slice(0, 2), frameRate: 6, repeat: 0 },
        attack: { frames: G.attack.frames, frameRate: 11, repeat: 0 }, windup: { frames: G.windup.frames, frameRate: 7, repeat: 0 },
        strike: { frames: G.strike.frames, frameRate: 13, repeat: 0 }, recover: { frames: [G.attack.frames.at(-1)], frameRate: 8, repeat: 0 },
        hurt: { frames: G.hurt.frames, frameRate: 10, repeat: 0 }, death: { frames: G.death.frames, frameRate: 7, repeat: 0 } } };
    Si["boss-lava-golem"] = .5;   // p216.215: arte nova (110 px parado); elite ≈ 130 px na tela (inimigos dobram a escala)
    const V = ki.vulcao, rs = V?.rooms?.filter(r => !r.boss && (r.enemies || []).length >= 2);
    if (rs?.length && !V.rooms.some(r => (r.enemies || []).some(e => e.type === "LAVA_GOLEM_ELITE"))) { const r = rs[Math.floor(rs.length * .6)];
      r.enemies.push({ type: "LAVA_GOLEM_ELITE", col: r.rect.x + Math.floor(r.rect.w / 2), row: r.rect.y + Math.floor(r.rect.h / 2), elite: !0 }) }
  } } catch (e) { console.warn("[golem elite]", e) } }
window.__golemElite = __golemElite; __golemElite();


/* p216.397 — a pirâmide foi para o fundo, atrás da arena: o cenário continua acima do limite do mapa (ds-topo.png) e a câmera pode subir até lá.
   Na arena a câmera olha um pouco mais para cima, para a pirâmide aparecer durante a luta. */
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments), S = this;
  try { if (S.levelId === "temple" && S.textures.exists("ds-topo") && S.textures.exists("dsb-0-0") && S.roomManager?.byId?.get?.("deserto-piramide")) {
    S.add.image(0, -256, "ds-topo").setOrigin(0).setDepth(-2);
    for (const o of S.children.list) o.texture?.key === "ds-pyramid" && o.setDepth(60);   // ninguém passa por trás dela: quem encosta na base fica sempre na frente
    const W = S.dungeon.cols * dt, H = S.dungeon.rows * dt; S.cameras.main.setBounds(0, -190, W, H + 190);
    let on = !1; const ev = S.time.addEvent({ delay: 250, loop: !0, callback: () => { const P = S.player, c = S.cameras.main; if (!P?.active) return;
      const q = P.y < 460 && P.x > 860 && P.x < 1800; if (q !== on) { on = q; S.tweens.add({ targets: c.followOffset, y: q ? 46 : 0, duration: 900, ease: "Sine.easeInOut" }) } } });
    S.events.once("shutdown", () => { ev.remove(); try { S.cameras.main?.followOffset?.set(0, 0) } catch (e) {} }) } } catch (e) { console.warn("[deserto topo]", e) }
  return r } }
