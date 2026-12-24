/* ══ Armas elementais do Ferreiro (p216.390) ═══════════════════════════════════════════════════════════════════════════
   30 armas forjadas em Pedra Cobalto, 6 tipos × 5 elementos (fogo, gelo, raio, água, arcano), na mesma aba do Arsenal:
   Samurai (katana, kusarigama), Ladina (sai, nunchaku), Guerreiro (espadão, machado, martelo, tridente, espada rúnica),
   Arqueiro, Caçador e Xamã (arcos). Arte e animação: PixelLab (gerar_armas_elementais.py, gerar_armas_vfx.py); sons: ElevenLabs.
   Cada golpe tem o desenho do elemento, deixa rastro no chão (fogo queima, gelo esfria, raio dá choque, água empurra, runa estoura) e:
     fogo  queima · gelo  esfria e, a cada 5 golpes, congela · raio  salta para até 2 inimigos · água  empurra e atrasa · arcano  ecoa numa explosão
   Vantagem por região (vale para QUALQUER arma com elemento, e pela metade para habilidades):
     gelo (Cidadela Glacial)                   fogo ×1,5 · água e gelo ×0,6 e fortalecem o inimigo
     vulcão                                    gelo e água ×1,5 · fogo e raio ×0,6
     mansão, cemitério, floresta morta         armas mágicas ×1,5 · físicas normais
     floresta amazônica, ilhas e rios          raio e fogo ×1,5 · água e gelo ×0,6 e fortalecem
     catacumbas, ruínas, castelo de Valdrak    mágicas e de fogo ×1,5
   No coliseu, no Infinito e nos outros mapas vale a origem do inimigo (congelados, filhos do vulcão, mortos-vivos…). */
const __EA = /*ELE_ANIM*/{"golpe-arco-agua":[64,24,6,12],"golpe-arco-arcano":[64,24,6,12],"golpe-arco-fogo":[64,24,6,12],"golpe-arco-gelo":[64,24,6,12],"golpe-arco-raio":[64,24,6,12],"golpe-guerra-agua":[128,128,7,18],"golpe-guerra-arcano":[128,128,7,18],"golpe-guerra-fogo":[128,128,7,18],"golpe-guerra-gelo":[128,128,7,18],"golpe-guerra-raio":[128,128,7,17],"golpe-katana-agua":[96,96,7,17],"golpe-katana-arcano":[96,96,7,18],"golpe-katana-fogo":[96,96,7,18],"golpe-katana-gelo":[96,96,7,17],"golpe-katana-raio":[96,96,7,18],"golpe-kusa-agua":[128,48,7,18],"golpe-kusa-arcano":[128,48,7,18],"golpe-kusa-fogo":[128,48,7,18],"golpe-kusa-gelo":[128,48,7,18],"golpe-kusa-raio":[128,48,7,18],"golpe-nun-agua":[88,88,7,18],"golpe-nun-arcano":[88,88,7,18],"golpe-nun-fogo":[88,88,7,18],"golpe-nun-gelo":[88,88,7,18],"golpe-nun-raio":[88,88,7,18],"golpe-sai-agua":[72,48,7,18],"golpe-sai-arcano":[72,48,7,18],"golpe-sai-fogo":[72,48,7,18],"golpe-sai-gelo":[72,48,7,18],"golpe-sai-raio":[72,48,7,18],"rastro-agua":[44,34,8,12],"rastro-arcano":[44,34,8,12],"rastro-fogo":[44,34,8,12],"rastro-gelo":[44,34,8,8],"rastro-raio":[44,34,8,12],"toque-agua":[56,56,6,17],"toque-arcano":[56,56,6,17],"toque-fogo":[56,56,6,17],"toque-gelo":[56,56,6,17],"toque-raio":[56,56,6,17],"viva-ele_arco_agua":[80,80,8,10],"viva-ele_arco_arcano":[80,80,8,12],"viva-ele_arco_fogo":[80,80,12,12],"viva-ele_arco_gelo":[80,80,8,12],"viva-ele_arco_raio":[80,80,8,8],"viva-ele_guerra_agua":[80,80,8,10],"viva-ele_guerra_arcano":[80,80,8,12],"viva-ele_guerra_fogo":[80,80,8,10],"viva-ele_guerra_gelo":[80,80,16,10],"viva-ele_guerra_raio":[80,80,8,12],"viva-ele_katana_agua":[80,80,8,12],"viva-ele_katana_arcano":[80,80,8,10],"viva-ele_katana_fogo":[80,80,8,12],"viva-ele_katana_gelo":[80,80,8,10],"viva-ele_katana_raio":[80,80,8,8],"viva-ele_kusa_agua":[80,80,8,12],"viva-ele_kusa_arcano":[80,80,8,10],"viva-ele_kusa_fogo":[80,80,12,12],"viva-ele_kusa_gelo":[80,80,8,10],"viva-ele_kusa_raio":[80,80,8,8],"viva-ele_nun_agua":[80,80,8,12],"viva-ele_nun_arcano":[80,80,8,8],"viva-ele_nun_fogo":[80,80,8,12],"viva-ele_nun_gelo":[80,80,8,12],"viva-ele_nun_raio":[80,80,8,12],"viva-ele_sai_agua":[80,80,8,12],"viva-ele_sai_arcano":[80,80,8,10],"viva-ele_sai_fogo":[80,80,8,8],"viva-ele_sai_gelo":[80,80,8,6],"viva-ele_sai_raio":[80,80,8,8]}/*FIM*/;
const __EL = {
  fogo: { n: ["Fogo", "Fire"], col: 0xff7a2a, st: { damage: 1 }, status: { key: "BURN", duration: 2.5 }, d: ["Queima e deixa chamas no chão. Forte no gelo, nos rios, nas ruínas e no castelo; fraca no vulcão.", "Burns and leaves flames on the ground. Strong on ice, rivers, ruins and the castle; weak in the volcano."] },
  gelo: { n: ["Gelo", "Ice"], col: 0x9fe6ff, st: { defense: 3 }, status: { key: "CHILL", duration: 2.5 }, d: ["Esfria, congela a cada 5 golpes e deixa cristais no chão. Forte no vulcão; no gelo e nos rios, fortalece os inimigos.", "Chills, freezes every 5 hits and leaves crystals on the ground. Strong in the volcano; on ice and rivers it empowers enemies."] },
  raio: { n: ["Raio", "Lightning"], col: 0xffe45a, st: { critChance: 5 }, status: null, d: ["O choque salta para até 2 inimigos e estala no chão. Forte na Amazônia e nos rios; fraca no vulcão.", "The shock jumps to up to 2 enemies and crackles on the ground. Strong in the Amazon and rivers; weak in the volcano."] },
  agua: { n: ["Água", "Water"], col: 0x4ab0e0, st: { maxHpAdd: 3 }, status: { key: "SLOW", duration: 2 }, d: ["Empurra, atrasa e deixa poças. Forte no vulcão; no gelo e nos rios, fortalece os inimigos.", "Pushes back, slows and leaves puddles. Strong in the volcano; on ice and rivers it empowers enemies."] },
  arcano: { n: ["Arcano", "Arcane"], col: 0xb86aff, st: { magicDamage: 4 }, status: null, d: ["O golpe ecoa numa explosão e deixa runas. Forte na mansão, na floresta morta, nas ruínas e no castelo.", "The strike echoes in a blast and leaves runes. Strong in the mansion, dead forest, ruins and castle."] },
};
const __ET_ = {
  katana: { c: "BERSERKER", k: "ars_slash", a: "slash", ghosts: 1, as: 1.2, price: 210, st: { damage: 13, critChance: 16 } },
  kusa: { c: "BERSERKER", k: "ars_chain", a: "chain", as: .95, price: 210, st: { damage: 15, critChance: 10 } },
  sai: { c: "ROGUE", k: "ars_sai", a: "sai", hits: 3, as: 1.2, price: 210, st: { damage: 7, critChance: 18 } },
  nun: { c: "ROGUE", k: "ars_nunchaku", a: "nunchaku", hits: 2, as: 1.3, price: 210, st: { damage: 8, critChance: 15 } },
  arco: { c: "ARCHER", cs: ["ARCHER", "HUNTER", "SHAMAN"], k: "ars_bow", a: "hold", as: 1, price: 220, st: { damage: 14, critChance: 14 }, shot: { tex: "arrow", speed: 540, dist: 340, n: 1 }, tip: Math.PI / 4 },
};
const __EG = { fogo: { k: "ars_great", as: .7, st: { damage: 22, critChance: 8 } }, gelo: { k: "ars_cleave", as: .85, st: { damage: 19, critChance: 12 } }, raio: { k: "ars_heavy", as: .72, st: { damage: 22, critChance: 5 } }, agua: { k: "ars_scythe", as: .9, st: { damage: 17, critChance: 10 } }, arcano: { k: "ars_slash", as: 1.1, st: { damage: 15, critChance: 10, defense: 3 } } };
const __EN = {
  katana: { fogo: ["Katana da Fênix", "Phoenix Katana"], gelo: ["Katana do Inverno Eterno", "Everwinter Katana"], raio: ["Katana de Raijin", "Raijin's Katana"], agua: ["Katana da Maré Alta", "High Tide Katana"], arcano: ["Katana da Lua Violeta", "Violet Moon Katana"] },
  kusa: { fogo: ["Kusarigama da Salamandra", "Salamander Kusarigama"], gelo: ["Kusarigama da Geada", "Hoarfrost Kusarigama"], raio: ["Kusarigama do Trovão", "Thunder Kusarigama"], agua: ["Kusarigama da Correnteza", "Riptide Kusarigama"], arcano: ["Kusarigama do Vazio", "Void Kusarigama"] },
  sai: { fogo: ["Sais da Brasa Viva", "Living Ember Sai"], gelo: ["Sais do Gelo Fino", "Thin Ice Sai"], raio: ["Sais da Faísca", "Spark Sai"], agua: ["Sais da Chuva", "Rain Sai"], arcano: ["Sais do Véu Arcano", "Arcane Veil Sai"] },
  nun: { fogo: ["Nunchaku do Dragão", "Dragon Nunchaku"], gelo: ["Nunchaku da Nevasca", "Blizzard Nunchaku"], raio: ["Nunchaku da Tempestade", "Tempest Nunchaku"], agua: ["Nunchaku da Cachoeira", "Waterfall Nunchaku"], arcano: ["Nunchaku dos Astros", "Star Nunchaku"] },
  arco: { fogo: ["Arco do Sol Ardente", "Blazing Sun Bow"], gelo: ["Arco da Aurora Boreal", "Northern Lights Bow"], raio: ["Arco do Relâmpago", "Lightning Bow"], agua: ["Arco das Nascentes", "Wellspring Bow"], arcano: ["Arco das Estrelas", "Starlight Bow"] },
  guerra: { fogo: ["Espadão da Forja Viva", "Living Forge Greatsword"], gelo: ["Machado da Avalanche", "Avalanche Axe"], raio: ["Martelo do Trovão", "Thunder Hammer"], agua: ["Tridente das Marés", "Trident of Tides"], arcano: ["Espada Rúnica do Vigia", "Watcher's Runeblade"] },
};
for (const [t, N] of Object.entries(__EN)) for (const e of Object.keys(__EL)) {
  const id = `ele_${t}_${e}`, E = __EL[e], T = t === "guerra" ? { c: "WARRIOR", a: "slash", heavy: e !== "arcano", price: 230, ...__EG[e] } : __ET_[t], st = { ...T.st }; for (const [k, v] of Object.entries(E.st)) st[k] = (st[k] || 0) + v;
  const A = __ARS[id] = { ...T, st, col: E.col, status: E.status || void 0, runs: 4, el: e, et: t, n: [N[e][0], N[e][1], N[e][1]], d: [E.d[0], E.d[1], E.d[1]] };
  try {
    Xt[id] = { type: "weapon", slot: "weapon", icon: __ARS_ICON[A.a] || "icon-sword", minRarity: "UNIQUE", classRequirement: A.c, visualKey: A.k, stats: A.st, attackSpeed: A.as, value: A.price * 2, uniqueForge: !0, breaksOnDeath: !0, arsenal: !0, ...(A.status ? { status: A.status } : {}),
      get name() { return __L3(...A.n) }, get desc() { return __L3(...A.d) + " " + __L3("Arma do Ferreiro: quebra se morrer na run.", "Blacksmith weapon: breaks if you die in a run.", "Blacksmith weapon: breaks if you die in a run.") } };
    _s["item." + id] = A.n[1]; if (typeof __FORGE_RUNS !== "undefined") __FORGE_RUNS[id] = A.runs;
  } catch (err) { console.warn("[elementais]", id, err) }
}
/* os arcos servem a três heróis */
{ const E0 = Ee; Ee = function (c, i) { const cs = i && __ARS[i.id]?.cs; return cs ? cs.includes(c) : E0.apply(this, arguments) } }

/* ───── elemento da arma e região ───── */
const __eleW = S => { const w = S?.inventory?.equipment?.weapon; return w && __ARS[w.id]?.el ? __ARS[w.id] : null };
const __ELARS = { ars_fire_staff: "fogo", ars_frost_staff: "gelo", ars_thunder_staff: "raio", ars_storm_staff: "raio", ars_tupa_spear: "raio", ars_spellbook: "agua" }, __ELFX = { fire: "fogo", ice: "gelo", lightning: "raio", water: "agua", arcane: "arcano", shadow: "arcano", holy: "arcano", nature: "arcano", poison: "arcano" };
/* {el, magica}: elemento da arma equipada e se ela é mágica (cajado, livro, tomo… ou arma arcana) */
function __eleOf(w) {
  if (!w) return { el: null, mag: !1 }; const A = __ARS[w.id], b = Xt[w.id]?.stats || w.stats || {}; let el = A?.el || __ELARS[w.id] || null, mag = A?.el === "arcano" || (b.magicDamage || 0) > (b.damage || 0);
  if (!el) { const k = w.status?.key; el = k === "BURN" ? "fogo" : k === "CHILL" ? "gelo" : null; if (!el) { const f = /starfall/.test(w.id) ? null : __fxElOf({ id: w.id }); el = f === "fire" ? "fogo" : f === "ice" ? "gelo" : f === "lightning" ? "raio" : f === "water" ? "agua" : null } } return { el, mag };
}
const __EREG = { glacial: "gelo", frozen: "gelo", vulcao: "vulcao", mansao: "sombra", morta: "sombra", emorta: "sombra", graveyard: "sombra", bosque: "rio", ebosque: "rio", rio: "rio", rio2: "rio", erio: "rio", catacombs: "ruina", ruins: "ruina", castle: "ruina", ecastle: "ruina" };
const __EREGT = k => /^(FROST_|ICE_|YETI|DRAGON_WYRMLING_FROST|DG_SAFIRA)/.test(k) ? "gelo" : /^(MB_|MAGMA_|LAVA_|CERBERUS$)/.test(k) ? "vulcao" : /^(SKELETON|GHOST|ANCIENT_COLOSSUS|ABYSS_GUARDIAN|ANUBIS|CASTLE_LORD)/.test(k) ? "ruina" : /^(BOIUNA|ANHANGA|WILD_ENT|RIVER_TENGU|SEREIA|CTHULHU)/.test(k) ? "rio" : /^(FRANKY|GASPAR|BISPO|ESPIRITO|WITCH_CRONE|CERBERUS_ROT|REAPER|FOX_WITCH)/.test(k) ? "sombra" : null;
function __eleReg(S, t) { const L = S.levelId; if (L !== "coliseu" && L !== "endless") { const r = __EREG[L]; if (r) return r } const r = t && __EREGT(String(t.typeKey || t.type || "")); if (r) return r; return L === "coliseu" ? null : __EREG[S.level?.theme?.id] || null }
/* 1 = vantagem · -1 = resiste · -2 = resiste e se fortalece · 0 = normal */
function __eleRule(reg, el, mag) {
  if (reg === "gelo") return el === "fogo" ? 1 : el === "gelo" || el === "agua" ? -2 : 0;
  if (reg === "vulcao") return el === "gelo" || el === "agua" ? 1 : el === "fogo" || el === "raio" ? -1 : 0;
  if (reg === "rio") return el === "raio" || el === "fogo" ? 1 : el === "gelo" || el === "agua" ? -2 : 0;
  if (reg === "sombra") return mag || el === "arcano" ? 1 : 0;
  if (reg === "ruina") return mag || el === "arcano" || el === "fogo" ? 1 : 0; return 0;
}
window.__eleInfo = { of: __eleOf, reg: __eleReg, rule: __eleRule };
window.__eleOn = S => !!__eleW(S);   // herois-skills.js: sem o risco branco da classe por cima do golpe elemental

/* ───── texturas e sons: só os da arma em uso ───── */
const __eleSnd = (S, n, g = .5, gap = 70) => { try { const E = S?.game?.audioEngine; if (!E?.ctx || !E.sfxBus) return; const c = E.ctx, B = __eleSnd.B || (__eleSnd.B = {}), T = __eleSnd.T || (__eleSnd.T = {}); B[n] || (B[n] = fetch(`assets/audio/sfx/armas/${n}.mp3`).then(r => r.arrayBuffer()).then(b => c.decodeAudioData(b)).catch(() => { delete B[n] }));
  if (!g) return; const now = performance.now(); if (now - (T[n] || 0) < gap) return; T[n] = now; B[n].then(b => { if (!b || performance.now() - now > 260) return; const s = c.createBufferSource(), v = c.createGain(); s.buffer = b; s.playbackRate.value = .95 + Math.random() * .1; v.gain.value = g; s.connect(v); v.connect(E.sfxBus); s.start() }) } catch (e) {} };
function __eleLoad(S, id) {
  const A = __ARS[id]; if (!A?.el) return; const L = S.load, N = ["viva-" + id, `golpe-${A.et}-${A.el}`, "rastro-" + A.el, "toque-" + A.el], op = L.path; let n = 0;
  for (const s of [id, "toque-" + A.el, "rastro-" + A.el]) __eleSnd(S, s, 0);
  const mk = k => { const a = __EA[k]; if (a && S.textures.exists("ele-" + k) && !S.anims.exists("ele-" + k)) S.anims.create({ key: "ele-" + k, frames: S.anims.generateFrameNumbers("ele-" + k, { start: 0, end: a[2] - 1 }), frameRate: a[3], repeat: /^(viva|rastro|golpe-arco)/.test(k) ? -1 : 0 }) };
  let b = 0; try { __hBypass++; b = 1 } catch (e) {} try { L.setPath(""); for (const k of N) { const a = __EA[k]; if (!a) continue; if (S.textures.exists("ele-" + k)) { mk(k); continue } L.once("filecomplete-spritesheet-ele-" + k, () => mk(k)); L.spritesheet("ele-" + k, `assets/pixel-art/armas-ele/${k}.png`, { frameWidth: a[0], frameHeight: a[1] }); n++ } } finally { L.setPath(op); if (b) try { __hBypass-- } catch (e) {} } n && !L.isLoading() && L.start();
}
const __eleHas = (S, k) => S.textures.exists("ele-" + k) && S.anims.exists("ele-" + k);
function __eleSpr(S, k, x, y, d, o = {}) { if (!__eleHas(S, k)) return null; const s = S.add.sprite(x, y, "ele-" + k).setDepth(d).setScale(o.sc || 1); s.play("ele-" + k); if (!o.loop) { s.once("animationcomplete", () => s.destroy()); S.time.delayedCall(1200, () => s.active && s.destroy()) } return s }
/* nas animações do Arsenal, a arma elemental aparece viva (a chama, o gelo, a água se mexendo nela) */
{ const I0 = __ARSFX.img; __ARSFX.img = function (S, id, x, y, d, size = 26) { if (__ARS[id]?.el && __eleHas(S, "viva-" + id)) { const s = S.add.sprite(x, y, "ele-viva-" + id).setDisplaySize(size, size).setDepth(d); s.play({ key: "ele-viva-" + id, startFrame: Math.random() * 8 | 0 }); return s } return I0.apply(this, arguments) } }

/* ───── rastro no chão ───── */
const __EZ = { fogo: { r: 20, m: .16, st: { key: "BURN", duration: 1.6 } }, gelo: { r: 20, m: .12, st: { key: "CHILL", duration: 1.4 } }, raio: { r: 22, m: .17 }, agua: { r: 21, m: .1, st: { key: "SLOW", duration: 1.2 } }, arcano: { r: 21, m: .18 } };
function __eleZone(S, el, x, y, life = 2.4) {
  const Z = S.__eleZ || (S.__eleZ = []); if (S.dungeon?.isWallAtWorld?.(x, y)) return; const o = Z.find(z => z.el === el && Math.hypot(z.x - x, (z.y - y) * 1.3) < 22); if (o) { o.t = life; return }
  if (Z.length >= 14) { const v = Z.shift(); v.s?.destroy(); v.l?.destroy() } const s = __eleSpr(S, "rastro-" + el, x, y, 3, { loop: 1, sc: 1 }); s && (s.setAlpha(0), S.tweens.add({ targets: s, alpha: .95, duration: 120 }), s.anims?.setProgress?.(Math.random()));
  let l = null; try { l = S.add.image(x, y, "light").setBlendMode(j.BlendModes.ADD).setTint(__EL[el].col).setScale(.1).setAlpha(.16).setDepth(4) } catch (e) {} Z.push({ el, x, y, t: life, s, l, h: new Map() });
}
function __eleTick(S, dt) {
  const Z = S.__eleZ, now = S.time.now; if (Z?.length) { S.__eleA = (S.__eleA || 0) + dt; const go = S.__eleA >= .12; if (go) S.__eleA = 0;
    for (let i = Z.length - 1; i >= 0; i--) { const z = Z[i]; z.t -= dt; if (z.t <= 0) { Z.splice(i, 1); for (const q of [z.s, z.l]) q && S.tweens.add({ targets: q, alpha: 0, duration: 260, onComplete: () => q.destroy() }); continue }
      if (!go || S.player?.dead) continue; const c = __EZ[z.el]; for (const e of S.combat.getTargets()) { if (Math.hypot(e.x - z.x, (e.y + (e.displayHeight || 24) * .3 - z.y) * 1.3) > c.r + (e.body?.width || 16) / 2 || now - (z.h.get(e) || -1e9) < 520 || now - (e.__eleZt || -1e9) < 260) continue; z.h.set(e, now); e.__eleZt = now; __eleExtra(S, e, c.m, z.el, { status: c.st || null, kb: 0 }) } } }
  const L = S.__eleSeta; if (L?.length) for (let i = L.length - 1; i >= 0; i--) { const { p, s, el } = L[i], b = L[i]; if (!p.img?.active) { s?.destroy(); L.splice(i, 1); __eleZone(S, el, p.x, p.y + 8, 2.6); continue } s?.setPosition(p.x, p.y).setDepth(p.y + 11).setRotation(Math.atan2(p.dir.y, p.dir.x)); if (p.traveled - b.d > 58) { b.d = p.traveled; b.d > 70 && __eleZone(S, el, p.x, p.y + 10, 1.7) } }
}
/* dano secundário (rastro, salto do raio, eco): conta como o elemento, sem disparar os efeitos de novo */
function __eleExtra(S, e, mult, el, o = {}) { const v = S.__eleIn; S.__eleIn = el; try { return __etHit(S, e, mult, { ctx: "ele", type: "physical", kb: .4, ...o }) } finally { S.__eleIn = v } }
function __eleBolt(S, a, b) { const g = S.add.graphics().setDepth(Math.max(a.y, b.y) + 20).setBlendMode(j.BlendModes.ADD), n = 6; for (const [w, c, al] of [[4, 0xffc83a, .35], [1.6, 0xfffbd0, 1]]) { g.lineStyle(w, c, al).beginPath().moveTo(a.x, a.y - 8); for (let k = 1; k <= n; k++) g.lineTo(a.x + (b.x - a.x) * k / n + (k < n ? (Math.random() - .5) * 14 : 0), a.y - 8 + (b.y - a.y) * k / n + (k < n ? (Math.random() - .5) * 14 : 0)); g.strokePath() } S.tweens.add({ targets: g, alpha: 0, duration: 190, onComplete: () => g.destroy() }) }
/* o que cada elemento faz no alvo atingido pelo golpe */
function __eleTouch(S, t, A) {
  const el = A.el, now = S.time.now, y = t.y - (t.displayHeight || 24) * .15; if (now - (t.__eleTq || -1e9) > 70) { t.__eleTq = now; __eleSpr(S, "toque-" + el, t.x, y, t.y + 30, { sc: 1 }); __eleSnd(S, "toque-" + el, .42, 110) }
  if (el === "raio" && now - (S.__eleCh || -1e9) > 180) { S.__eleCh = now; let from = t; const L = S.combat.getTargets().filter(e => e !== t && Math.hypot(e.x - t.x, e.y - t.y) < 100).sort((a, b) => Math.hypot(a.x - t.x, a.y - t.y) - Math.hypot(b.x - t.x, b.y - t.y)).slice(0, 2); for (const e of L) { __eleBolt(S, from, e); __eleSpr(S, "toque-raio", e.x, e.y - 6, e.y + 30, { sc: .8 }); __eleExtra(S, e, .32, "raio"); from = e } }
  else if (el === "arcano" && now - (S.__eleEc || -1e9) > 320) { S.__eleEc = now; const x = t.x, y0 = t.y; S.time.delayedCall(420, () => { if (S.player?.dead) return; __eleSpr(S, "toque-arcano", x, y0 - 6, y0 + 40, { sc: 1.7 }); S.effects?.shockwaveRing?.(x, y0, 36); __eleSnd(S, "toque-arcano", .34, 160); for (const e of S.combat.getTargets()) Math.hypot(e.x - x, e.y - y0) < 38 + (e.body?.width || 16) / 2 && __eleExtra(S, e, .34, "arcano") }) }
  else if (el === "gelo") { t.__eleFr = (t.__eleFr || 0) + 1; if (t.__eleFr >= 5 && t !== S.boss && t !== S.boss2) { t.__eleFr = 0; try { __etStun(S, t, .9) } catch (e) {} S.effects?.floatText?.(t.x, t.y - 26, __L3("PARALISADO", "FROZEN SOLID", "FROZEN SOLID"), "#bfeaff", 10); __eleSpr(S, "toque-gelo", t.x, y, t.y + 31, { sc: 1.5 }) } }
}

/* ───── vantagem e resistência ───── */
{ const AP = Uh.prototype.apply; Uh.prototype.apply = function (o) {
    const S = this.scene, P = S.player, t = o?.target; if (!t || t.dead) return AP.apply(this, arguments);
    if (t === P || t === S.player2) { const u = o.source?.__eleFort; return u && u > S.time.now ? AP.call(this, { ...o, amount: o.amount * 1.25 }) : AP.apply(this, arguments) }
    if (o.source && o.source !== P) return AP.apply(this, arguments);   // servos e feras do herói
    let el = null, mag = !1, sk = 0; const inn = S.__eleIn, basic = !inn && (o.source === P || S.__elePr);
    if (inn) { el = inn; mag = inn === "arcano" } else { const w = __eleOf(S.inventory?.equipment?.weapon); if (basic) ({ el, mag } = w); else { sk = 1; const ab = S.__fxAb && S.time.now < S.__fxAb.until ? S.__fxAb.el : null; el = ab && ab !== "steel" && __ELFX[ab] || w.el; mag = o.type === "magical" || el === "arcano" } }
    const A = basic ? __eleW(S) : null, reg = __eleReg(S, t), v = reg ? __eleRule(reg, el, mag) : 0, big = t === S.boss || t === S.boss2; let m = 1;
    if (v === 1) m = big ? 1.35 : 1.5; else if (v < 0) m = big ? .7 : .6; if (sk) m = 1 + (m - 1) / 2;
    if (m !== 1 || A?.el === "agua") o = { ...o, amount: Math.max(1, Math.round(o.amount * m)), knockbackMult: (o.knockbackMult ?? 1) * (A?.el === "agua" ? 1.9 : 1) };
    if (A?.el === "fogo" && o.status?.key === "BURN") o = { ...o, status: { ...o.status, power: Math.max(1, Math.round(o.amount * .3)) } };   // a queimadura da arma é proporcional ao golpe, sem passar dele
    const r = AP.call(this, o); try {
      if (v && !t.dead && (!sk || v === 1) && S.time.now - (t.__eleTx || -1e9) > 1500) { t.__eleTx = S.time.now; const f = v === -2; S.effects?.floatText?.(t.x + 10, t.y - (t.displayHeight || 24) * .5 - 14, v === 1 ? __L3("EFICAZ!", "EFFECTIVE!", "EFFECTIVE!") : f ? __L3("FORTALECIDO!", "EMPOWERED!", "EMPOWERED!") : __L3("RESISTIU", "RESISTED", "RESISTED"), v === 1 ? "#ffd24a" : f ? "#7fe0ff" : "#a8a8b8", 9) }
      if (v === -2 && !sk && !t.dead) { if (!(t.__eleFort > S.time.now)) S.effects?.shockwaveRing?.(t.x, t.y, 24); t.__eleFort = S.time.now + 4e3 }
      if (A) __eleTouch(S, t, A);
    } catch (e) {} return r } }
/* flecha do ataque básico: marcada no disparo, reconhecida no acerto */
{ const I0 = Kh.prototype.impact; Kh.prototype.impact = function (i, t) { const S = this.scene, v = S.__elePr; S.__elePr = t?.__basico ? t : null; try { return I0.apply(this, arguments) } finally { S.__elePr = v } } }

/* ───── o golpe ───── */
{ const D0 = dh.prototype.deliverAttack; dh.prototype.deliverAttack = function (i, t, e) {
    const S = this.scene, P = S.projectiles, A = __eleW(S), pl = this.player; if (!P || !pl?.active) return D0.apply(this, arguments); const own = Object.hasOwn(P, "spawn"), s0 = P.spawn, got = [];
    P.spawn = function () { const p = s0.apply(this, arguments); if (p) { p.__basico = 1; got.push(p) } return p }; let r; try { r = D0.apply(this, arguments) } finally { if (own) P.spawn = s0; else delete P.spawn }
    if (!A) return r; try {
      const id = S.inventory.equipment.weapon.id, el = A.el, L = S.__eleSeta || (S.__eleSeta = []); for (const p of got) { const s = __eleSpr(S, "golpe-arco-" + el, p.x, p.y, p.y + 11, { loop: 1, sc: 1 }); if (s) { p.img.setAlpha(0); s.setRotation(Math.atan2(p.dir.y, p.dir.x)) } L.push({ p, s, el, d: 0 }) }
      if (A.shot) return r; const d = e ?? pl.facing, l = Math.hypot(d.x, d.y) || 1, ang = Math.atan2(d.y / l, d.x / l), cx = Math.cos(ang), cy = Math.sin(ang), x = pl.x, y = pl.y - 4, D = (pl.depth || pl.y) + 7, K = "golpe-" + A.et + "-" + el, side = cx < 0 ? -1 : 1;
      const put = (dx, o) => { const s = __eleSpr(S, K, x + cx * dx, y + cy * dx, D, o); if (s) { s.setRotation(ang).setFlipY(side < 0); o.ox != null && s.setOrigin(o.ox, .5) } }, z = (a, q, w) => S.time.delayedCall(w, () => S.sys.isActive() && __eleZone(S, el, x + Math.cos(ang + a) * q, y + 12 + Math.sin(ang + a) * q * .85));
      if (A.et === "katana") { put(12, { sc: 1.08 }); z(-.7 * side, 42, 40); z(0, 46, 80); z(.7 * side, 42, 120) }
      else if (A.et === "guerra") { put(10, { sc: 1 }); [-.95, -.35, .3, .9].forEach((a, k) => z(a * side, 50, 60 + k * 45)) }
      else if (A.et === "kusa") { put(4, { sc: .8, ox: 0 }); [30, 56, 84].forEach((q, k) => z(0, q, 60 + k * 45)) }
      else if (A.et === "sai") { put(6, { sc: .95, ox: 0 }); z(0, 34, 90); z(0, 56, 190) }
      else if (A.et === "nun") { put(0, { sc: 1.15 }); [0, 2.1, 4.2].forEach((a, k) => z(a, 34, 60 + k * 60)) }
      __eleSnd(S, "rastro-" + el, .2, 700);
    } catch (err) { console.warn("[elementais]", err) } return r } }
/* o desenho de golpe comum sai: a arma elemental tem o dela */
{ const F0 = window.__weaponMeleeFx; window.__weaponMeleeFx = function (cb) { if (cb?.scene && __eleW(cb.scene) && __eleHas(cb.scene, `golpe-${__eleW(cb.scene).et}-${__eleW(cb.scene).el}`)) { const S = cb.scene; S.__lunge = { t: S.time.now, x: arguments[3]?.x ?? 0, y: arguments[3]?.y ?? 0, heavy: !!__eleW(S).heavy }; return !0 } return F0 ? F0.apply(this, arguments) : !0 } }
/* som próprio no lugar do som genérico do golpe */
{ const T0 = dh.prototype.tryAttack; dh.prototype.tryAttack = function () { const S = this.scene, A = __eleW(S), u = this.audio; if (!A || !u || this.cooldown > 0 || this.player.dead) return T0.apply(this, arguments); const own = Object.hasOwn(u, "play"), p0 = u.play; let first = 1;
    u.play = function () { if (first) { first = 0; return } return p0.apply(u, arguments) }; try { return T0.apply(this, arguments) } finally { if (own) u.play = p0; else delete u.play; if (!first) S.time.delayedCall(A.shot ? 40 : 20, () => __eleSnd(S, S.inventory?.equipment?.weapon?.id, .55, 60)) } } }

/* ───── ligação com a fase ───── */
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments), S = this; try {
      S.__eleZ = []; S.__eleSeta = []; S.__eleIn = S.__elePr = null; let last = null, acc = 1, hint = 0; const up = (t, dt) => { if (S.time.paused || S.uiOpen) return; const d = Math.min(.05, dt / 1e3); __eleTick(S, d); if ((acc += d) < .4) return; acc = 0; const w = S.inventory?.equipment?.weapon, id = w?.id; if (id !== last) { last = id; __eleLoad(S, id); hint = S.time.now + 2600 }
        if (hint && S.time.now > hint) { hint = 0; const reg = S.levelId === "coliseu" ? null : __EREG[S.levelId] || __EREG[S.level?.theme?.id], q = __eleOf(w), v = reg && (q.el || q.mag) ? __eleRule(reg, q.el, q.mag) : 0; if (v && typeof __say === "function") { const n = q.el ? __EL[q.el].n : ["Magia", "Magic"], P = S.player; __say(S, P.x, P.y - 58, v === 1 ? __L3(`${n[0]}: forte contra os inimigos daqui`, `${n[1]}: strong against the enemies here`, "") : v === -1 ? __L3(`${n[0]}: os inimigos daqui resistem`, `${n[1]}: the enemies here resist it`, "") : __L3(`${n[0]}: fortalece os inimigos daqui!`, `${n[1]}: it empowers the enemies here!`, ""), v === 1 ? "#ffe08a" : "#9fd8ff", 3200) } } };
      S.events.on("update", up); S.events.once("shutdown", () => { S.events.off("update", up); S.__eleZ = []; S.__eleSeta = [] });
    } catch (e) { console.warn("[elementais]", e) } return r } }
