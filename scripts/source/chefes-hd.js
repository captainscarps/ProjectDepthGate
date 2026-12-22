/* ══ Chefes em alta resolução (piloto p216.381) ═══════════════════════════════════════════════════════════════════
   Folhas de 256 px, 12 quadros por animação e um rugido de entrada ("intro", tocado pela fala do chefe — chefes-fala.js).
   Cada chefe HD ganha uma textura nova (<textura>-hd); a folha antiga de 128 px fica para quem ainda a usa (ex.: elite do deserto).
   Gerado por scripts/gerar_<chefe>2.py + scripts/build_<chefe>2.py. Aqui só se troca textura, escala, hitbox e animações do chefe. */
{
  const ANIMS = {
    idle: { frames: [12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23], frameRate: 9, repeat: -1 },
    walk: { frames: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], frameRate: 12, repeat: -1 },
    attack: { frames: [24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35], frameRate: 14, repeat: 0 },
    hurt: { frames: [36, 37, 38, 39, 40, 41, 42, 43], frameRate: 14, repeat: 0 },
    death: { frames: [48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59], frameRate: 9, repeat: 0 },
    windup: { frames: [24, 25, 26, 27, 28, 29], frameRate: 8, repeat: 0 },
    strike: { frames: [30, 31, 32, 33, 34, 35], frameRate: 14, repeat: 0 },
    phase: { frames: [60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71], frameRate: 13, repeat: 0 },
    special: { frames: [66, 67, 68, 69, 70, 71], frameRate: 12, repeat: -1 },
    intro: { frames: [72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83], frameRate: 10, repeat: 0 },
    fly: { frames: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], frameRate: 16, repeat: -1 },
    charge: { frames: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], frameRate: 16, repeat: -1 }
  };
  /* textura antiga → { tex: nova, scale, bodySize } (gerado por scripts/build_chefes_hd.py; escala = metade da antiga, hitbox = o dobro) */
  const HD = {"boss-lava-golem": {"tex": "boss-lava-golem-hd", "scale": 0.77, "bodySize": 60}, "boss-anhanga": {"tex": "boss-anhanga-hd", "scale": 0.725, "bodySize": 88}, "boss-beholder": {"tex": "boss-beholder-hd", "scale": 0.34, "bodySize": 64}, "boss-cerberus": {"tex": "boss-cerberus-hd", "scale": 0.375, "bodySize": 96}, "boss-gorgon": {"tex": "boss-gorgon-hd", "scale": 0.325, "bodySize": 104}, "boss-gorgon-forest": {"tex": "boss-gorgon-forest-hd", "scale": 0.325, "bodySize": 88}, "boss-guardian-fallen": {"tex": "boss-guardian-fallen-hd", "scale": 0.34, "bodySize": 88}, "boss-icegolem": {"tex": "boss-icegolem-hd", "scale": 0.86, "bodySize": 96}, "boss-magma-titan": {"tex": "boss-magma-titan-hd", "scale": 0.875, "bodySize": 68}, "boss-necro-queen": {"tex": "boss-necro-queen-hd", "scale": 0.26, "bodySize": 88}, "boss-observer": {"tex": "boss-observer-hd", "scale": 0.36, "bodySize": 88}, "boss-reaper": {"tex": "boss-reaper-hd", "scale": 0.33, "bodySize": 84}, "boss-satyr-sister1": {"tex": "boss-satyr-sister1-hd", "scale": 0.25, "bodySize": 68}, "boss-satyr-sister2": {"tex": "boss-satyr-sister2-hd", "scale": 0.25, "bodySize": 68}, "boss-tengu": {"tex": "boss-tengu-hd", "scale": 0.625, "bodySize": 88}};
  try { for (const [old, h] of Object.entries(HD)) { __BG_BOSS[h.tex] = 256; __BG_FLAV[old] && (__BG_FLAV[h.tex] = __BG_FLAV[old]) } } catch (e) {}   // antes do preload: carrega preparo/golpe da folha HD
  const P0 = bo.prototype.preload;
  bo.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath("");
    for (const h of Object.values(HD)) this.textures.exists(h.tex) || L.spritesheet(h.tex, `assets/pixel-art/bosses/${h.tex}.png`, { frameWidth: 256, frameHeight: 256 });
    L.setPath(op) } catch (e) {} return r };
  /* as definições dos chefes (Yt) nascem dentro de createAnimations: o ajuste vem logo depois dele (os chefes que copiam o Golem de Lava já copiaram a versão antiga) */
  const CA0 = bo.prototype.createAnimations;
  bo.prototype.createAnimations = function () {
    const r = CA0.apply(this, arguments);
    try { for (const [old, h] of Object.entries(HD)) {
      let done = 0;
      for (const d of Object.values(Yt)) {
        if (!d || d.texture !== old) continue; done++;
        const keep = Object.keys(d.anims || {}).filter(e => ANIMS[e]);
        Object.assign(d, { texture: h.tex, scale: h.scale, bodySize: h.bodySize, anims: Object.fromEntries(Object.keys(ANIMS).filter(e => keep.includes(e) || e === "intro").map(e => [e, ANIMS[e]])) });
      }
      if (!done) continue;
      for (const [e, a] of Object.entries(ANIMS)) { const key = `${h.tex}-${e}`; this.anims.exists(key) || this.anims.create({ key, frames: a.frames.map(f => ({ key: h.tex, frame: f })), frameRate: a.frameRate, repeat: a.repeat }) }
    } } catch (e) { console.warn("[chefes hd]", e) }
    return r };
}
