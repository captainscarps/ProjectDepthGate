/* ══ Industrial City (p216.402) ═══════════════════════════════════════════════════════════════════════════════════════
   • Portal novo no Jardim Escondido, acima do portal da Mansão. Fase "industrial": sete setores ligados por avenidas —
     Estação Central (começo) → Praça do Relógio → Usina, Fábricas, Porto dos Dirigíveis e Bairro dos Relojoeiros →
     Grande Fundição (chefe), fechada por um portão. Três válvulas de vapor (Usina, Fábricas e Porto) dão pressão ao portão.
   • Inimigo novo: Caveira Mecânica (MECH_SKULL) — flutua, cospe fogo de longe, morde em investida. Folha: build_caveira_mecanica.py.
   • Chefe: Golem de Ferro (arte do Rafael, já existia no Infinito); com metade da vida chama três caveiras.
   • Prêmio: a Caveirinha (pet lendário "Fagulha"). Vencida, a cidade fica selada e a Guardiã reabre no menu de revisitas.
   • Arte: scripts/build_industrial.py (pacote Steampunk City) → assets/pixel-art/industrial; dados em industrial-data.js (__IC).
   • Sons: gerar_sons_industrial.py e gerar_musica_chefes.py musica_industrial. */
const __ID = {
  L(pt, en) { return typeof __L3 === "function" ? __L3(pt, en, en) : pt },
  key(S) { return "depthgate:industrial:slot_" + __MS.slot(S) },
  done(S) { try { return localStorage.getItem(this.key(S)) === "1" && (__Q.get(S, "dan", 0) || 0) >= 2 } catch (e) { return !1 } },
  setDone(S) { try { localStorage.setItem(this.key(S), "1") } catch (e) {} },
  GATE: { x: 60 * 32, y: 38 * 32 },
  VALV: [["usina", 19 * 32, 46.6 * 32], ["fabricas", 101 * 32, 46.6 * 32], ["porto", 30 * 32, 83.6 * 32]],
};
try { __LZ.industrial = { d: .4, c: 0x140c10, r: 190, a: "ember", g: 0xffc070 } } catch (e) {}
try { __MUSMAP.musica_industrial = "musica_industrial" } catch (e) { console.warn("[industrial] música", e) }
/* ── Caveira Mecânica ── */
try { const R = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i), A = (f, frameRate, repeat) => ({ frames: f, frameRate, repeat });
  ee.MECH_SKULL = { name: "Caveira Mecânica", texture: "enemy-caveira-mecanica", sizeClass: "small", bodySize: 20, speed: 88, maxHp: 7, damage: 2, hitFlashMs: 110, behavior: "chase", knockbackResist: .25,
    ai: { movementMode: "flying", detectionRange: 270, loseTargetRange: 420, preferredRange: 130, retreatRange: 60, attackRange: 40, attacks: [
      { type: "MOUTH_LASER", damage: 2, boca: [107, 118], len: 310, width: 15, chargeMs: 820, durMs: 430, recoverMs: 420, minRange: 62, maxRange: 280, cooldownMs: 3100, damageType: "magical", status: { key: "BURN", duration: 1.5 } },
      { type: "CHARGE", damage: 3, speed: 290, durationMs: 400, minRange: 60, maxRange: 190, telegraphMs: 520, cooldownMs: 4200 },
      { type: "MELEE_SLASH", damage: 2, range: 40, width: 34, telegraphMs: 380, recoverMs: 460, cooldownMs: 1500, sound: "sfx-skeleton-attack" }] },
    xp: 70, gold: { min: 5, max: 11, chance: .7 }, loot: { chance: .45, pools: ["club", "bow", "helmet", "armor", "ring", "potion"], rarities: { COMMON: 45, UNCOMMON: 36, RARE: 15, EPIC: 4 } },
    anims: { idle: A(R(8, 15), 9, -1), walk: A(R(0, 7), 11, -1), run: A(R(0, 7), 14, -1), alert: A([8, 9], 6, 0), attack: A(R(16, 23), 12, 0), windup: A(R(16, 19), 5, 0), strike: A([20, 21, 22, 23, 21, 22, 23, 28, 29, 30, 31], 15, 0), recover: A([28, 29, 30, 31], 9, 0), hurt: A(R(24, 27), 12, 0), death: A(R(32, 39), 12, 0) } };
  Si["enemy-caveira-mecanica"] = .42;
  const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments);
    try { const L = this.load, op = L.path; L.setPath(""); this.textures.exists("enemy-caveira-mecanica") || L.spritesheet("enemy-caveira-mecanica", "assets/pixel-art/enemies/v2/enemy-caveira-mecanica.png", { frameWidth: 144, frameHeight: 144 }); L.setPath(op) } catch (e) {}
    return r };
  __BK_LORE.MECH_SKULL = "Crânio de ferro rebitado com uma fornalha no lugar do cérebro. Os relojoeiros da Industrial City as faziam para vigiar as ruas à noite; quando o Golem acordou, elas passaram a obedecer a ele. Pairam sobre um jato de fogo, disparam a fornalha pela boca e mordem quem chega perto.";
  Object.assign(__TR.en, { "Caveira Mecânica": "Mechanical Skull", "Estação Central": "Central Station", "Praça do Relógio": "Clock Square", "Usina a Vapor": "Steam Works", "Distrito das Fábricas": "Factory District", "Porto dos Dirigíveis": "Airship Harbor", "Bairro dos Relojoeiros": "Clockmakers' Quarter", "Grande Fundição": "Great Foundry",
    [__BK_LORE.MECH_SKULL]: "A riveted iron skull with a furnace where the brain should be. The clockmakers of Industrial City built them to watch the streets at night; when the Golem woke, they began to obey it. They hover on a jet of fire, fire the furnace through their jaws and bite anyone who gets close." });
  for (const [p, n] of [["Estação Central", "Central Station"], ["Praça do Relógio", "Clock Square"], ["Usina a Vapor", "Steam Works"], ["Distrito das Fábricas", "Factory District"], ["Porto dos Dirigíveis", "Airship Harbor"], ["Bairro dos Relojoeiros", "Clockmakers' Quarter"], ["Grande Fundição", "Great Foundry"]]) _s["rn." + p] = n;
} catch (e) { console.warn("[industrial] caveira", e) }
/* ── 1. a fase ── */
{
  const E = { // [coluna, linha, elite]
    estacao: [[50, 86], [70, 87], [47, 93]], praca: [[48, 46], [72, 46], [50, 53], [70, 58, 1], [55, 61], [66, 61]], usina: [[9, 50], [27, 50], [18, 53, 1], [30, 62], [11, 58], [21, 47]],
    fabricas: [[93, 51], [109, 51], [101, 53, 1], [91, 47.5], [112, 57], [101, 60]], porto: [[10, 81], [27, 80], [19, 84, 1], [11, 91], [33, 87], [25, 88]], bairro: [[90, 82], [110, 82], [101, 85, 1], [88, 88], [111, 88], [100, 95]],
    i_torre: [[45, 118], [55, 118]], i_caldeiras: [[66, 116], [74, 116], [70, 119, 1]], i_oficina: [[85, 116.5], [96, 116.5], [94, 120, 1]] };
  const CH = { usina: [5, 57], fabricas: [86, 63], porto: [6, 78], bairro: [115, 80], praca: [44, 65], i_torre: [51, 119], i_caldeiras: [73, 119], i_oficina: [96, 113], i_armazem: [109, 112], i_relojoeiro: [35, 118] };
  const rooms = Object.values(__IC.rooms).map(m => { const r = m.rect;
    return { id: "ic-" + m.id, name: m.name, rect: { x: r.x, y: r.y, w: r.w, h: r.h }, ambient: .4, walls: [],
      enemies: (E[m.id] || []).map(([c, l, e]) => ({ type: "MECH_SKULL", col: Math.floor(c), row: Math.floor(l), ...(e ? { elite: !0 } : {}) })),
      decor: CH[m.id] ? [{ type: "chest", col: CH[m.id][0], row: CH[m.id][1], solid: !0 }] : [] } });
  ki.industrial = { id: "industrial", name: "Industrial City", noCd: !0, theme: { ...ki.castle.theme, id: "industrial", name: "Industrial City", lights: { ...ki.castle.theme.lights, BOSS: { color: 0xff8a30, radius: 130, intensity: 1, flicker: .6 } }, music: { explore: "musica_industrial", boss: "boss-ambience" } },
    world: { cols: __IC.world.cols, rows: __IC.world.rows }, rooms, corridors: __IC.corr.map(c => ({ ...c })), doors: [], playerSpawn: { col: 60, row: 96 }, next: null };
  try { __RT_SUB.industrial = ["Onde o vapor nunca dorme", "Where the steam never sleeps", "Where the steam never sleeps"] } catch (e) {}
}
{ const B0 = __bossOfLevel; __bossOfLevel = function (d) { if (d?.levelId === "industrial" && !d.endless) return ["boss-iron-golem"]; return B0.apply(this, arguments) } }
/* ── 2. carregamento ── */
{ const P0 = Sd.prototype.preload;
  Sd.prototype.preload = function () { const r = P0 ? P0.apply(this, arguments) : void 0;
    try { if ((this.scene?.settings?.data || {}).levelId === "industrial") { const L = this.load, B = "assets/pixel-art/industrial/", op = L.path; L.setPath("");
        for (let y = 0; y * 512 < __IC.world.rows * 32; y++) for (let x = 0; x * 512 < __IC.world.cols * 32; x++) this.textures.exists(`ci-${x}-${y}`) || L.image(`ci-${x}-${y}`, `${B}ci-${x}-${y}.png`);
        for (let i = 0; i <= Math.max(...Object.values(__IC.pg)); i++) this.textures.exists("ci-p" + i) || L.atlas("ci-p" + i, `${B}ci-p${i}.png`, `${B}ci-p${i}.json`);
        L.setPath(op); ["ci-valvula", "ci-portao", "ci-golem", "ci-laser", "ci-laser-carga", "ci-sino", "ci-porta"].forEach(n => __RM.play(this, n, 0)); this.textures.exists("mb-props") || (L.setPath(""), L.atlas("mb-props", "assets/pixel-art/newmaps/mb-props.png", "assets/pixel-art/newmaps/mb-props.json"), L.setPath(op)) } } catch (e) { console.warn("[industrial] preload", e) }
    return r } }
/* ── 3. montagem ── */
function __icSetup(S) {
  if (S.__ic) return; const D = __IC, G = S.dungeon?.solids, L3 = __ID.L, pg = n => n.startsWith("mb:") ? "mb-props" : "ci-p" + D.pg[n], fr = n => n.replace("mb:", ""), sc = n => D.sc[n] || 1;
  const Z = S.__ic = { fade: [], gira: [], vap: [], v: 0, valv: [], gate: null, boss: null, done: 0, t: 0, dir: null, dirT: S.time.now + 6000 };
  try { S.dungeon.groundLayer?.setVisible(!1); S.dungeon.wallLayer?.setVisible(!1) } catch (e) {}
  S.cameras.main.setBackgroundColor(0x0c0808);
  for (let y = 0; y * 512 < D.world.rows * 32; y++) for (let x = 0; x * 512 < D.world.cols * 32; x++) S.add.image(x * 512, y * 512, `ci-${x}-${y}`).setOrigin(0).setDepth(-2);
  const solid = Z.solid = (x, y, w, h) => { if (!G) return null; const z = S.add.zone(x + w / 2, y + h / 2, w, h); S.physics.add.existing(z, !0); G.add(z); return z };
  for (const [n, x, y, fl, f, dp] of D.o) { const im = S.add.image(x, y, pg(n), fr(n)).setOrigin(.5, 1).setScale(sc(n)).setDepth(dp); fl && im.setFlipX(!0); f && Z.fade.push({ im, x0: x - im.displayWidth * .46, x1: x + im.displayWidth * .46, y0: y - im.displayHeight, y1: y - 8 }) }
  Z.altos = D.sol.filter(q => q[2] >= 56 && q[3] >= 22);
  for (const [x, y, w, h] of D.sol) solid(x, y, w, h);
  for (const [n, x, y, v, e] of D.gira) Z.gira.push({ im: S.add.image(x, y, pg(n), n).setScale(e * sc(n)).setDepth(y + 30), v });
  for (const [x, y] of D.vap) Z.vap.push({ x, y, t: Math.random() * 3000, k: 0 }); for (const [x, y] of D.vt) Z.vap.push({ x, y, t: Math.random() * 3000, k: 1 });
  S.time.delayedCall(500, () => { try { __icLuz(S) } catch (e) { console.warn("[industrial] luz", e) } });
  /* portão da Fundição */
  const g = __ID.GATE, a = S.add.image(g.x - 48, g.y + 2, pg("portao0"), "portao0").setOrigin(.5, 1).setScale(sc("portao0")).setDepth(g.y), b = S.add.image(g.x + 48, g.y + 2, pg("portao1"), "portao1").setOrigin(.5, 1).setScale(sc("portao1")).setDepth(g.y), done = __ID.done(S) && !S.__rv;
  const zs = solid(g.x - 96, g.y - 26, 192, 26); Z.gate = { a, b, zs, ab: !1 };
  const lp = Z.gate.lp = [0, 1, 2].map(i => S.add.circle(g.x - 20 + i * 20, g.y - a.displayHeight - 4, 5, 0x5a1a12).setStrokeStyle(2, 0x2a1a14).setDepth(g.y + 1));
  __icUse(S, g.x, g.y + 12, L3("Examinar o portão", "Examine the gate"), () => { if (Z.gate.ab) return; __MS.banner(S, L3(`PORTÃO SEM PRESSÃO: ${Z.v}/3 VÁLVULAS ABERTAS`, `GATE HAS NO PRESSURE: ${Z.v}/3 VALVES OPEN`), "#ffcf9a") }, z => !Z.gate.ab);
  /* válvulas */
  __ID.VALV.forEach(([rm, x, y], i) => { const im = S.add.image(x, y, pg("valv"), "valv").setOrigin(.5, 1).setScale(sc("valv")).setDepth(y), gl = S.add.image(x, y - 58, "light").setBlendMode(j.BlendModes.ADD).setTint(0xff5a30).setScale(.3).setAlpha(.7).setDepth(y + 1), V = { im, gl, x, y, on: !1 };
    solid(x - 34, y - 26, 68, 24); S.tweens.add({ targets: gl, alpha: .3, duration: 800, yoyo: !0, repeat: -1 }); Z.valv.push(V);
    __icUse(S, x, y + 6, L3("Abrir a válvula de vapor", "Open the steam valve"), z => { if (V.on) return; V.on = !0; Z.v++; z.interactLabel = null; const k = S.dungeon.objects.indexOf(z); k >= 0 && S.dungeon.objects.splice(k, 1);
      __RM.play(S, "ci-valvula", .9); gl.setTint(0x7dffa0); S.cameraSys?.shake?.(.003, 260); for (let q = 0; q < 7; q++) S.time.delayedCall(q * 110, () => __icPuff(S, x + (Math.random() - .5) * 40, y - 50, 1.1));
      lp[Z.v - 1]?.setFillStyle(0x7dffa0); __MS.banner(S, Z.v < 3 ? L3(`VÁLVULA ABERTA: ${Z.v}/3`, `VALVE OPEN: ${Z.v}/3`) : L3("PRESSÃO TOTAL! O PORTÃO DA FUNDIÇÃO SE ABRE", "FULL PRESSURE! THE FOUNDRY GATE OPENS"), Z.v < 3 ? "#ffcf9a" : "#ffe9a8"); Z.v >= 3 && S.time.delayedCall(900, () => __icGate(S)) }) });
  S.events.once("shutdown", () => { S.__ic = null; S.__icExit = 0 });
  if (done) S.time.delayedCall(100, () => __icGate(S, !0));
  try { __icDentro(S) } catch (e) { console.warn("[industrial] interiores", e) }
  S.cameras.main.fadeIn?.(900, 0, 0, 0);
  S.time.delayedCall(5200, () => S.__ic && !Z.v && !done && __MS.banner(S, L3("ABRA AS 3 VÁLVULAS DE VAPOR PARA CHEGAR À FUNDIÇÃO", "OPEN THE 3 STEAM VALVES TO REACH THE FOUNDRY"), "#ffcf9a"));
}
function __icUse(S, x, y, label, fn) { const z = S.add.zone(x, y, 50, 40); z.interactLabel = label; z.hintUp = 44; z.interact = () => { if (S.uiOpen || S.player?.dead) return; fn(z) }; S.dungeon.objects.push(z); S.events.once("shutdown", () => { const i = S.dungeon.objects.indexOf(z); i >= 0 && S.dungeon.objects.splice(i, 1) }); return z }
function __icGate(S, quieto) {
  const Z = S.__ic, g = Z?.gate; if (!g || g.ab) return; g.ab = !0; g.zs?.body && (g.zs.body.enable = !1); g.lp.forEach(o => o.setFillStyle(0x7dffa0));
  if (!quieto) { __RM.play(S, "ci-portao", .9); S.cameraSys?.shake?.(.005, 900) }
  S.tweens.add({ targets: g.a, scaleX: .16 * g.a.scaleY, x: g.a.x - 42, duration: quieto ? 1 : 1500, ease: "Quad.easeInOut" }); S.tweens.add({ targets: g.b, scaleX: .16 * g.b.scaleY, x: g.b.x + 42, duration: quieto ? 1 : 1500, ease: "Quad.easeInOut" });
}
function __icPuff(S, x, y, k = 1, esc) {
  const n = "vap" + (Math.random() * 4 | 0), q = __IC.sc[n] || 1; k *= q; const f = S.add.image(x, y, "ci-p" + __IC.pg[n], n).setDepth(y + 60).setAlpha(0).setScale(.12 * k); esc && f.setTint(0x8a7a78);
  S.tweens.add({ targets: f, x: x + 10 + Math.random() * 22, y: y - 46 - Math.random() * 30, scale: .62 * k, duration: 2100, ease: "Sine.easeOut" }); S.tweens.add({ targets: f, alpha: { from: esc ? .5 : .62, to: 0 }, duration: 2100, ease: "Sine.easeIn", onComplete: () => f.destroy() });
}
/* luzes: lampiões, janelas acesas e metal derretido furam a escuridão */
function __icLuz(S) {
  const L = S.__lz, Z = S.__ic; if (!L || !Z || Z.lz) return; Z.lz = 1; const glow = c => S.add.image(0, 0, "lz-glow").setBlendMode(j.BlendModes.ADD).setTint(c).setDepth(8994).setVisible(!1);
  const P = __IC.luz.map(([x, y, r, c]) => ({ x, y, r, c, ph: Math.random() * 6.28, g: glow(c) })), J = __IC.jan.map(([x, y]) => ({ x: x + 12, y: y + 16, r: 54, c: 0xffb860, ph: x, g: glow(0xffb860) }));
  L.extra = (hole, out, v) => { const t = S.time.now;
    for (const p of P) { const on = p.x > v.x - p.r && p.x < v.right + p.r && p.y > v.y - p.r && p.y < v.bottom + p.r; p.g.setVisible(on); if (!on) continue; const f = 1 + Math.sin(t * .009 + p.ph) * .04 + Math.sin(t * .027 + p.ph * 2) * .03; hole(p.x, p.y + 26, p.r * f, .92); p.g.setPosition(p.x, p.y).setScale(p.r * 1.1 / 64 * f).setAlpha(.34 * f) }
    for (const p of J) { const on = p.x > v.x - 60 && p.x < v.right + 60 && p.y > v.y - 60 && p.y < v.bottom + 60; p.g.setVisible(on); if (on) { hole(p.x, p.y + 10, p.r, .6); p.g.setPosition(p.x, p.y).setScale(1.1).setAlpha(.3) } } };
}
/* ── 3b. lugares para entrar: portas, achados, alavanca da torre e anotações ── */
const __IC_ACHADOS = { oculos_dan: ["Óculos do Engenheiro", "Engineer's Goggles", "icon-ic-oculos", { critChance: 8, damage: 2 }, "Lentes verdes do Dan. Mostram onde a armadura do inimigo é mais fina.", "Dan's green lenses. They show where an enemy's armor is thinnest."],
  relogio_bolso: ["Relógio de Bolso do Avô", "Grandfather's Pocket Watch", "icon-ic-relogio", { damage: 3, magicDamage: 3 }, "Nunca atrasou um segundo. Quem o carrega sempre golpeia na hora certa.", "It never lost a second. Whoever carries it always strikes at the right time."],
  coracao_caldeira: ["Coração de Caldeira", "Boiler Heart", "icon-ic-caldeira", { maxHp: 5, defense: 3 }, "Ainda morno. Bate devagar, como quem não pretende parar.", "Still warm. It beats slowly, like something that has no plans to stop."] };
try { for (const [id, [pt, en, icon, stats, d, de]] of Object.entries(__IC_ACHADOS)) { Xt[id] = { name: pt, type: "accessory", slot: "accessory", icon, minRarity: "EPIC", stats, value: 240, desc: d }; Object.assign(__TR.en, { [pt]: en, [d]: de }); _s["item." + id] = en }
  const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath(""); for (const k of ["oculos", "relogio", "caldeira"]) this.textures.exists("icon-ic-" + k) || L.image("icon-ic-" + k, `assets/pixel-art/industrial/icon-${k}.png`); L.setPath(op) } catch (e) {} return r };
  for (const [p, n] of [["Casa do Dan", "Dan's House"], ["Relojoaria", "Clockmaker's Shop"], ["Mecanismo da Torre", "Tower Mechanism"], ["Sala das Caldeiras", "Boiler Room"], ["Oficina de Montagem", "Assembly Workshop"], ["Armazém do Porto", "Harbor Warehouse"]]) { _s["rn." + p] = n; __TR.en[p] = n } } catch (e) { console.warn("[industrial] achados", e) }
const __icPeg = { k: S => "depthgate:industrial:achados:slot_" + __MS.slot(S), tem(S, id) { try { return JSON.parse(localStorage.getItem(this.k(S)) || "[]").includes(id) } catch (e) { return !1 } }, poe(S, id) { try { const a = JSON.parse(localStorage.getItem(this.k(S)) || "[]"); a.includes(id) || a.push(id); localStorage.setItem(this.k(S), JSON.stringify(a)) } catch (e) {} } };
function __icPassa(S, x, y, dentro, nome) { const Z = S.__ic, p = S.player; if (!Z || Z.passa || S.uiOpen || !p) return; Z.passa = 1; p.setVelocity?.(0, 0); __RM.play(S, "ci-porta", .7); const cam = S.cameras.main;
  cam.fadeOut(260, 0, 0, 0, (c, t) => { if (t < 1) return; p.body?.reset?.(x, y); p.setPosition(x, y); try { cam.stopFollow(); cam.centerOn(x, y); cam.startFollow(p, !0, typeof Ze !== "undefined" ? Ze.LERP : .08, typeof Ze !== "undefined" ? Ze.LERP : .08) } catch (e) {}
    Z.dentro = dentro; Z.armada = 0; Z.dir?.im.destroy(); Z.dir?.sh.destroy(); Z.dir = null; const N = Z.dan; if (N && N.modo !== "preso") { N.poe(x + 40, y + (dentro ? -14 : 8)); if (dentro) { N.antes ??= N.modo; N.modo = "segue" } else if (N.antes) { N.modo = N.antes; N.antes = null } }
    if (dentro === "i_torre" && N && !Z.falouT) { Z.falouT = 1; const f = () => { if (!S.__ic || Z.dentro !== "i_torre") return; if (S.uiOpen || S.enemies.getChildren().some(e => e.active && !e.dead && Math.hypot(e.x - S.player.x, e.y - S.player.y) < 420)) return S.time.delayedCall(700, f); Z.sino || __danDiz(S, "torre") }; S.time.delayedCall(1500, f) }
    if (!dentro && Z.depois) { const f = Z.depois; Z.depois = null; S.time.delayedCall(700, () => S.__ic && f()) }
    cam.fadeIn(320, 0, 0, 0); Z.passa = 0; Z.cool = S.time.now + 700; nome && __MS.banner(S, __TR.en[nome] && __ID.L(1, 2) === 2 ? __TR.en[nome] : nome, "#ffdca0") }) }
function __icDentro(S) { const Z = S.__ic, D = __IC, L3 = __ID.L; Z.saidas = [];
  for (const [id, x, y] of D.portas) { const nm = D.rooms[id].name, [ix, iy, sx, sy] = D.int[id]; __icUse(S, x, y + 14, L3("Entrar: " + nm, "Enter: " + (__TR.en[nm] || nm)), () => __icPassa(S, ix, iy - 34, id, nm));
    const gl = S.add.image(x, y - 20, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffb860).setScale(.26, .34).setAlpha(.34).setDepth(y + 2); S.tweens.add({ targets: gl, alpha: .12, duration: 1100, yoyo: !0, repeat: -1 }); Z.saidas.push({ x: sx, y: sy, px: x, py: y + 26 }) }
  const cel = (id, c, l) => [(D.rooms[id].rect.x + c) * 32, (D.rooms[id].rect.y + l) * 32];
  const achado = (item, id, c, l, alt) => { if (__icPeg.tem(S, item)) return; const [x, y] = cel(id, c, l), A = __IC_ACHADOS[item], im = S.add.image(x, y - alt, A[2]).setDepth(y + 30), gl = S.add.image(x, y - alt, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffd880).setScale(.24).setAlpha(.6).setDepth(y + 29); S.tweens.add({ targets: im, y: y - alt - 5, duration: 1000, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" }); S.tweens.add({ targets: gl, alpha: .25, duration: 1000, yoyo: !0, repeat: -1 });
    const z = __icUse(S, x, y + 8, L3("Pegar: " + A[0], "Take: " + A[1]), () => { if (z.__got) return; z.__got = 1; const q = S.dungeon.objects.indexOf(z); q >= 0 && S.dungeon.objects.splice(q, 1); im.destroy(); gl.destroy(); __icPeg.poe(S, item); try { const it = S.lootSystem.makeItem(item, "EPIC"); S.lootSystem.spawnItem(S.player.x, S.player.y + 14, it) } catch (e) { console.warn("[industrial] achado", e) } S.effects?.burstTinted?.(x, y - alt, 0xffd880, 16); S.requestSave?.(80); __MS.banner(S, L3(A[0].toUpperCase(), A[1].toUpperCase()), "#ffe9a8") }) };
  achado("oculos_dan", "i_dan", 5.4, 6.7, 54); achado("relogio_bolso", "i_relojoeiro", 8, 4.6, 46); achado("coracao_caldeira", "i_caldeiras", 8, 7.4, 22);
  const nota = (id, c, l, rot, txt) => { const [x, y] = cel(id, c, l); __icUse(S, x, y, rot, () => __dlg(S, txt.map(t => ({ name: L3("ANOTAÇÃO", "NOTE"), text: t })))) };
  nota("i_dan", 6.2, 1.7, L3("Ler o caderno do Dan", "Read Dan's notebook"), [L3("“Dia 1. A fornalha acordou sozinha. O vigia novo não obedece a ninguém.”", "“Day 1. The furnace woke up by itself. The new watchman obeys no one.”"), L3("“Dia 9. Fechei as três válvulas antes de fugir. Sem pressão, o portão não abre. Nem para ele sair.”", "“Day 9. I shut the three valves before I fled. With no pressure, the gate won't open. Not even to let him out.”")]);
  nota("i_relojoeiro", 13.6, 1.8, L3("Ler o bilhete no relógio", "Read the note on the clock"), [L3("“As caveiras eram para proteger as crianças que voltavam tarde da escola. Perdoem a gente.”", "“The skulls were meant to protect the children coming home late from school. Forgive us.”")]);
  nota("i_armazem", 5.2, 6.5, L3("Ver a lista de carga", "Check the cargo list"), [L3("“Dirigível 7: 212 passageiros. Todos a salvo. O último a embarcar devolveu o lugar e voltou a pé. Assinado: Dan.”", "“Airship 7: 212 passengers. All safe. The last one to board gave up his seat and walked back. Signed: Dan.”")]);
  const [ax, ay] = cel("i_torre", 8, 4.7), zt = __icUse(S, ax, ay + 6, L3("Puxar a alavanca do relógio", "Pull the clock lever"), () => { if (Z.sino) return; Z.sino = 1; const q = S.dungeon.objects.indexOf(zt); q >= 0 && S.dungeon.objects.splice(q, 1); __RM.play(S, "ci-sino", 1); S.cameraSys?.shake?.(.004, 500); S.effects?.shockwaveRing?.(ax, ay - 20, 150); try { const p = S.player; p.heal ? p.heal(99) : p.hp = p.maxHp } catch (e) {} S.stats?.addGold?.(60); __MS.banner(S, L3("O SINO VOLTA A TOCAR: VIDA RESTAURADA · +60 OURO", "THE BELL RINGS AGAIN: HEALTH RESTORED · +60 GOLD"), "#ffe9a8") });
}
/* ── 4. chefe ── */
try { __BEL.IRON_GOLEM = "fire" } catch (e) {}
function __icBoss(S) {
  const Z = S.__ic; if (!Z || Z.boss || Z.done) return; const r = __IC.rooms.fundicao.rect, wx = (r.x + 18) * 32, wy = (r.y + 8) * 32, L3 = __ID.L; Z.boss = 1;
  __MS.banner(S, L3("GRANDE FUNDIÇÃO", "GREAT FOUNDRY"), "#ffb070"); __RM.play(S, "ci-golem", 1); S.cameraSys?.shake?.(.005, 700);
  /* o portão fecha atrás do herói durante a luta */
  const g = Z.gate; S.tweens.killTweensOf([g.a, g.b]); g.a.setX(__ID.GATE.x - 48); g.b.setX(__ID.GATE.x + 48); S.tweens.add({ targets: [g.a, g.b], scaleX: g.a.scaleY, duration: 500 }); g.zs?.body && (g.zs.body.enable = !0);
  S.time.delayedCall(900, () => { if (!S.scene.isActive() || !S.__ic) return;
    const lv = S.levelId; S.levelId = "rio"; let b; try { b = S.spawnBoss("IRON_GOLEM", wx, wy, {}) } finally { S.levelId = lv }
    Z.boss = b; try { if (b.maxHp) { b.maxHp = Math.round(b.maxHp * 1.25); b.hp = b.maxHp; S.game.events.emit("boss:hp", b.hp, b.maxHp, b.phase || 1) } } catch (e) {}
    b.arenaBounds = { x1: (r.x + 4) * 32, y1: (r.y + 4) * 32, x2: (r.x + r.w - 4) * 32, y2: (r.y + r.h - 2) * 32 };
    S.audioRef?.bossEntrance?.("boss-ambience"); S.game.events.emit("boss:spawned", b.data_.name, b.data_.subtitle); S.game.events.emit("boss:hp", b.hp, b.maxHp, b.phase || 1);
    const on = bb => { if (bb?.typeKey !== "IRON_GOLEM") return; S.game.events.off("boss:defeated", on); __icWin(S, wx, wy + 40) };
    S.game.events.on("boss:defeated", on); S.events.once("shutdown", () => S.game.events.off("boss:defeated", on)) });
}
function __icMeia(S, Z) { const b = Z.boss; if (Z.meia || !b?.maxHp || b.dead || b.hp > b.maxHp * .5) return; Z.meia = 1; S.time.delayedCall(1500, () => S.__ic && !b.dead && __danPreso(S)); __MS.banner(S, __ID.L("O GOLEM CHAMA AS CAVEIRAS!", "THE GOLEM CALLS THE SKULLS!"), "#ff9a60");
  const r = __IC.rooms.fundicao.rect; [[7, 7], [29, 7], [18, 17]].forEach(([c, l], i) => S.time.delayedCall(250 * i, () => { if (!S.__ic || b.dead) return; __icPuff(S, (r.x + c) * 32, (r.y + l) * 32, 1.6); try { const e = S.spawnEnemy("MECH_SKULL", r.x + c, r.y + l, { eliteRoll: !1 }); if (e) { e.__summon = 1; (Z.inv ??= []).push(e) } } catch (e) { console.warn("[industrial] invocação", e) } })) }
function __icWin(S, wx, wy) {
  const Z = S.__ic; if (!Z || Z.done) return; Z.done = 1; __ID.setDone(S); S.requestSave?.(100); const L3 = __ID.L;
  for (const e of Z.inv || []) try { e?.active && !e.dead && (e.takeDamage ? e.takeDamage(9999) : e.destroy()) } catch (x) {}
  Z.gate.ab = !1; S.time.delayedCall(1200, () => S.__ic && __icGate(S));
  const portal = () => { if (!S.scene.isActive() || !S.__ic) return;
    __MS.banner(S, L3("A FORNALHA SE APAGA… UM PORTAL SE ABRE", "THE FURNACE GOES OUT… A PORTAL OPENS"), "#ffe9a8");
    try { __PP.make(S, wx, wy + 30, "w", 1.25, 0xffc890, wy + 30) } catch (e) {}
    S.effects?.shockwaveRing?.(wx, wy + 20, 140); S.cameraSys?.shake?.(.006, 400);
    __icUse(S, wx, wy + 18, L3("Voltar à floresta", "Return to the forest"), () => { if (S.__icExit) return; S.__icExit = 1; S.game.events.emit("ui:banner", L3("RETORNANDO À FLORESTA...", "RETURNING TO THE FOREST..."), "#c9a0ff"); S.time.delayedCall(900, () => { S.__icExit = 0; S.scene.isActive() && __goLevel(S, "forest", { hubReturn: !0, fromLevel: "industrial" }) }) }) };
  S.time.delayedCall(2200, () => __danFim(S, () => { if (!S.scene.isActive() || !S.__ic) return; let has = !1; try { has = !!__petSt(S).own?.caveira } catch (e) {} if (has) return portal();
    const x = wx, y = wy + 14, s = S.add.sprite(x, y - 26, "enemy-caveira-mecanica", 8).setScale(.26).setDepth(y + 2), gl = S.add.image(x, y - 22, "light").setScale(.8).setBlendMode(j.BlendModes.ADD).setTint(0xffa050).setAlpha(.6).setDepth(y + 1); try { s.play("enemy-caveira-mecanica-idle", !0) } catch (e) {}
    S.tweens.add({ targets: s, y: y - 34, duration: 1200, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" }); S.tweens.add({ targets: gl, alpha: .25, scale: 1.05, duration: 1300, yoyo: !0, repeat: -1 }); S.effects?.shockwaveRing?.(x, y, 90);
    __MS.banner(S, L3("UMA CAVEIRINHA SAI DO PEITO DO GOLEM E TE OBSERVA", "A TINY SKULL FLOATS OUT OF THE GOLEM AND WATCHES YOU"), "#ffc890");
    const z = __icUse(S, x, y - 4, L3("Adotar a Caveirinha", "Adopt the little skull"), () => { if (z.__got) return; z.__got = 1; try { const ps = __petSt(S); ps.own ??= {}; ps.mis ??= {}; ps.own.caveira = 1; ps.mis.caveira ??= 0; ps.act = "caveira"; __petSave(S, ps) } catch (e) { console.warn("[industrial] pet", e) }
      S.effects?.burstTinted?.(x, y - 20, 0xffa050, 22); S.effects?.shockwaveRing?.(x, y - 10, 120); S.game.audioEngine?.sfx?.("sfx-portal"); s.destroy(); gl.destroy(); const i = S.dungeon.objects.indexOf(z); i >= 0 && S.dungeon.objects.splice(i, 1);
      __MS.banner(S, L3("FAGULHA, A CAVEIRINHA MECÂNICA, AGORA TE ACOMPANHA!", "FAGULHA, THE LITTLE MECHANICAL SKULL, NOW FOLLOWS YOU!"), "#ffe9a8"); try { window.__dgPets?.swap?.(S) } catch (e) {} S.requestSave?.(100); S.time.delayedCall(2600, portal) }) }));
}
/* ── 5. ganchos da cena ── */
{ const C0 = Sd.prototype.create;
  Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { if (this.level?.id === "industrial") __icSetup(this); else if (this.level?.id === "forest") __icForest(this) } catch (e) { console.warn("[industrial] create", e) }
    return r } }
{ const U0 = Sd.prototype.update;
  Sd.prototype.update = function (t, dt) { const r = U0.apply(this, arguments);
    try { const Z = this.__ic; if (Z && this.level?.id === "industrial") { const p = this.player, v = this.cameras.main.worldView, k = Math.min(1, dt * .01);
        for (const e of this.enemies?.getChildren?.() || []) { if (e.typeKey !== "MECH_SKULL") continue; if (!e.active || e.dead) { e.__sil?.setVisible(!1); continue } e.shadow?.setAlpha(0); const q = e.__sil ??= (e.once("destroy", () => { e.__sil?.destroy(); e.__sil = null }), this.add.image(0, 0, e.texture.key, 0).setTint(0x000000).setDepth(1.1)); q.setVisible(e.visible).setFrame(e.frame.name).setFlipX(e.flipX).setScale(e.scaleX * .86, -Math.abs(e.scaleY) * .3).setAlpha(.3).setPosition(e.x + 5, e.y + 40) }
        for (const q of Z.gira) q.im.rotation += q.v * dt * .001;
        for (const q of Z.vap) { q.t -= dt; if (q.t <= 0) { q.t = (q.k ? 1500 : 2400) + Math.random() * 2600; if (q.x > v.x - 60 && q.x < v.right + 60 && q.y > v.y - 20 && q.y < v.bottom + 90) { __icPuff(this, q.x, q.y, q.k ? .7 : 1, q.k); q.k || this.time.delayedCall(260, () => this.__ic && __icPuff(this, q.x + 4, q.y, .8)) } } }
        if (p && !p.dead) {
          if (Z.dentro && !Z.passa && !this.uiOpen && this.time.now > (Z.cool || 0)) for (const q of Z.saidas) if (Math.abs(p.x - q.x) < 34 && Math.abs(p.y - q.y) < 200 && p.y < q.y - 26) Z.armada = 1; else if (Z.armada && Math.abs(p.x - q.x) < 34 && p.y > q.y - 12 && p.y < q.y + 30) { __icPassa(this, q.px, q.py, null); break }
          for (const f of Z.fade) { const at = p.x > f.x0 && p.x < f.x1 && p.y > f.y0 + 20 && p.y < f.y1; if (at || f.im.alpha < 1) f.im.alpha += ((at ? .38 : 1) - f.im.alpha) * k }
          const b = __IC.rooms.fundicao.rect; if (!Z.boss && !Z.done && !this.uiOpen && p.y < (b.y + b.h - 3) * 32 && p.x > b.x * 32 && p.x < (b.x + b.w) * 32) { if (!__ID.done(this) || this.__rv) __icBoss(this); else Z.boss = 1 }
          Z.boss?.maxHp && __icMeia(this, Z);
          /* dirigível cruzando o céu, com sombra no chão */
          const luta = !!Z.dentro || Z.boss && !Z.done || this.enemies?.getChildren?.().some(e => e.active && !e.dead && Math.hypot(e.x - p.x, e.y - p.y) < 340);
          if (luta && !Z.dir) Z.dirT = Math.max(Z.dirT, t + 2500);
          if (!Z.dir && t > Z.dirT) { const d = Math.random() < .5 ? 1 : -1, n = ["dirigN", "dirigV"][Math.random() * 2 | 0], y = v.centerY - 60 - Math.random() * 90, im = this.add.image(d > 0 ? v.x - 260 : v.right + 260, y, "ci-p" + __IC.pg[n], n).setScale(__IC.sc[n] || 1).setDepth(8900).setAlpha(.96).setFlipX(d > 0), sh = this.add.image(im.x, y + 200, "ci-p" + __IC.pg[n], n).setScale((__IC.sc[n] || 1) * .92, (__IC.sc[n] || 1) * .34).setTint(0x000000).setAlpha(.26).setFlipX(d > 0).setDepth(8890); Z.dir = { im, sh, d, y } }
          if (Z.dir) { const q = Z.dir; q.im.x += q.d * dt * .055; q.im.y = q.y + Math.sin(t * .0012) * 6; q.sh.x = q.im.x; const perto = luta || Math.abs(q.im.x - p.x) < q.im.displayWidth * .6 && Math.abs(q.im.y - p.y) < 130; q.im.alpha += ((perto ? (luta ? .12 : .3) : .96) - q.im.alpha) * k; if (q.d > 0 ? q.im.x > v.right + 420 : q.im.x < v.x - 420) { q.im.destroy(); q.sh.destroy(); Z.dir = null; Z.dirT = t + 16000 + Math.random() * 18000 } } } } } catch (e) {}
    return r } }
/* ── 6. Coração da Floresta: portal no Jardim Escondido, acima do da Mansão ── */
function __icForest(S) {
  if (S.__icPortal) return; S.__icPortal = 1; const L3 = __ID.L, px = 67.4 * 32, py = 12.7 * 32; let o = null;
  /* a árvore luminosa que ficava aqui vai para o lado (a posição na fase não muda: é ela que impede o lago sorteado de nascer no jardim) */
  try { const T = S.children.list.find(q => q.texture?.key === "fp-lumi4" && Math.abs(q.x - 2160) < 40 && Math.abs(q.y - 400) < 60); if (T) { const x0 = T.x, y0 = T.y, DX = -118, DY = -26, perto = q => q && Math.abs(q.x - x0) < 40 && Math.abs(q.y - y0) < 70;
    const leva = q => { q.x += DX; q.y += DY; q.body?.reset && q.body.reset(q.x, q.y) };
    for (const c of S.dungeon?.solids?.getChildren?.() || []) c !== T && c.body && perto(c) && c.body.width < 60 && leva(c);
    for (const v of Object.values(S.lighting || {})) Array.isArray(v) && v.forEach(q => { const l = q && typeof q === "object" && !q.scene ? q : null; l && typeof l.x === "number" && perto(l) && (l.x += DX, l.y += DY); for (const g of l ? Object.values(l) : []) g?.scene && g !== S && g.setPosition && perto(g) && g.setPosition(g.x + DX, g.y + DY) });
    for (const q of S.children.list) q !== T && q.texture?.key === "light" && perto(q) && q.setPosition(q.x + DX, q.y + DY);
    leva(T); T.depth > 10 && T.setDepth(T.depth + DY) } } catch (e) { console.warn("[industrial] árvore", e) }
  try { o = __PP.make(S, px, py, "w", 1.05, 0xffa860, py) } catch (e) {}
  const gl = S.add.image(px, py - 34, "light").setScale(.5).setBlendMode(j.BlendModes.ADD).setTint(0xff9a40).setAlpha(.4).setDepth(py - 1); S.tweens.add({ targets: gl, alpha: .18, scale: .6, duration: 1500, yoyo: !0, repeat: -1 }); S.lighting?.addLight?.({ x: px, y: py - 30, radius: 130, flicker: .15, color: 0xff9a40 });
  const z = S.add.zone(px, py - 6, 46, 46), sealed = __ID.done(S); z.interactLabel = sealed ? L3("Portal selado (concluído)", "Portal sealed (completed)") : L3("Entrar: Industrial City", "Enter: Industrial City");
  if (sealed) try { o?.s?.anims?.pause?.(); o?.ov?.anims?.pause?.(); o?.s?.setTint?.(0x5a5a68); o?.ov?.setAlpha?.(0); gl.setAlpha(.08); S.tweens.killTweensOf(gl) } catch (e) {}
  z.interact = () => { if (S.uiOpen || S.transitioning || S.__icGo) return; if (sealed) { try { S.effects.floatText(px, py - 40, L3("Selado — já concluído", "Sealed — already completed"), "#c9a24a") } catch (e) {} return }
    S.__icGo = 1; S.game.audioEngine?.stinger?.("portal"); const go = () => { S.__icGo = 0; __goLevel(S, "industrial", {}) }; S.cameraSys?.fadeOut?.(600, go) || go() };
  S.dungeon.objects.push(z); S.events.once("shutdown", () => { S.__icPortal = 0; const i = S.dungeon.objects.indexOf(z); i >= 0 && S.dungeon.objects.splice(i, 1) });
}
{ const RT = __hubReturnTalk; __hubReturnTalk = function (S, from) {
    if (from === "industrial") { if (!S.__guard || S.__guard.intro) return; __gSay(S, [__WQ.G(__ID.L("O Dan mandou avisar que a primeira caldeira já voltou a funcionar. Você devolveu uma cidade inteira a quem mora nela.", "Dan sent word that the first boiler is already running again. You gave an entire city back to the people who live there."), "smile")]); return }
    return RT.apply(this, arguments) } }
/* derrota: volta à floresta · save lá dentro continua na floresta · concluída: a Guardiã reabre */
{ const G0 = Vd.prototype.onGameOver; Vd.prototype.onGameOver = function () { const g = this.scene.get("Game");
    if (g?.levelId === "industrial" && !__HUBD.includes("industrial")) { __HUBD.push("industrial"); try { return G0.apply(this, arguments) } finally { const i = __HUBD.indexOf("industrial"); i >= 0 && __HUBD.splice(i, 1) } }
    return G0.apply(this, arguments) } }
{ const N1 = Dn; Dn = function () { const r = N1.apply(this, arguments); try { const c = r?.data?.campaign; if (c && c.levelId === "industrial") { c.levelId = "forest"; c.rooms = {}; c.roomId = null } } catch (e) {} return r } }
{ const PD = __isPortalDone; __isPortalDone = function (S, id) { if (id === "industrial") return __ID.done(S); return PD.apply(this, arguments) } }
{ const RM = __revisitMenu; __revisitMenu = function (S) { if (S && !__HUBD.includes("industrial") && __ID.done(S)) { __HUBD.push("industrial"); try { return RM.apply(this, arguments) } finally { const i = __HUBD.indexOf("industrial"); i >= 0 && __HUBD.splice(i, 1) } } return RM.apply(this, arguments) } }
/* máquina não sangra: a poça oval que o jogo pinta sob quem morre não aparece nas caveiras */
{ const D0 = lh.prototype.die; lh.prototype.die = function () { if (this.typeKey !== "MECH_SKULL" || !this.scene?.add) return D0.apply(this, arguments); const A = this.scene.add, f = A.graphics, seu = Object.prototype.hasOwnProperty.call(A, "graphics"); A.graphics = function () { return f.apply(A, arguments).setVisible(!1) }; try { return D0.apply(this, arguments) } finally { seu ? A.graphics = f : delete A.graphics } } }
try { window.__icDbg = { D: __IC, ID: __ID, boss: __icBoss, win: __icWin, gate: __icGate } } catch (e) {}
