/* ══ KAGOSHIMA (p216.422) ═════════════════════════════════════════════════════════════════════════════════════════════
   Cidade feudal da terra natal de Akihiro e Hayato. Entra no lugar do Templo dos Irmãos na missão "Laço dos Irmãos".
   • Seis setores ligados por ruas, becos, pontes e canais: comercial (chegada), residencial, canais, santuário, bairro antigo
     e domínio do Tengu, mais a Margem dos Salgueiros. Nove interiores próprios, com porta, móveis e gente.
   • Arte: scripts/build_kagoshima.py (pacote "Japanese Feudal city") → assets/pixel-art/kagoshima; dados em kagoshima-data.js (__KG).
     Moradores, Kappa e Karasu: scripts/gerar_kagoshima.py → build_kagoshima_gente.py.
   • Esta parte: fase, carregamento, cenário, água, luz, portas, moradores, minimapa. História em kagoshima-missao.js. */
const __KA = {
  L(pt, en) { return typeof __L3 === "function" ? __L3(pt, en, en) : pt },
  st(S) { try { return __Q.get(S, "kg", 0) || 0 } catch (e) { return 0 } },            /* 0 nada · 1 chegada · 2 investigação · 3 âncoras · 4 Tengu · 5 vencida */
  done(S) { return this.st(S) >= 5 },
  tn(pt) { return this.L(1, 2) === 2 ? __TR.en[pt] || pt : pt },
  snd(S, n, g = 1) { try { __RM.play(S, n, g) } catch (e) {} },
  ban(S, pt, en, c = "#ffe9a8") { __MS.banner(S, this.L(pt, en), c) },
  sala(x, y) { for (const k in __KG.salas) { const q = __KG.salas[k]; if (x >= q[1] - 10 && x < q[1] + q[3] + 10 && y >= q[2] - 10 && y < q[2] + q[4] + 40) return k } return null },
};
try { __LZ.kagoshima = { d: .1, c: 0x120c1e, r: 230, a: null, g: 0xffd6a0 } } catch (e) {}
try { __CV_CEU.kagoshima = { f: 0xffe6b8, a: .13, c: 1 }; __CV_AGUA.kagoshima = __KG.agua.map(q => [...q]) } catch (e) { console.warn("[kagoshima] água", e) }
try { __MUSMAP.musica_kagoshima = "musica_kagoshima" } catch (e) { console.warn("[kagoshima] música", e) }
/* ── inimigos ── */
try { const R = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i), A = (f, frameRate, repeat) => ({ frames: f, frameRate, repeat }), AN = w => ({ idle: A(R(8, 15), 8, -1), walk: A(R(0, 7), w, -1), run: A(R(0, 7), w + 3, -1), alert: A([8, 9], 6, 0), attack: A(R(16, 23), 13, 0), windup: A(R(16, 19), 7, 0), strike: A(R(20, 23), 14, 0), recover: A([22, 23, 8], 8, 0), hurt: A(R(24, 27), 12, 0), death: A(R(32, 39), 11, 0) });
  ee.KAPPA = { name: "Kappa Corrompido", texture: "enemy-kappa", sizeClass: "medium", bodySize: 20, speed: 82, maxHp: 8, damage: 2, hitFlashMs: 110, behavior: "chase", knockbackResist: .35,
    ai: { detectionRange: 250, loseTargetRange: 420, attackRange: 40, attacks: [{ type: "MELEE_SLASH", damage: 2, range: 42, width: 36, telegraphMs: 360, recoverMs: 460, cooldownMs: 1500, sound: "sfx-goblin-attack" }, { type: "PROJECTILE", damage: 2, speed: 230, maxDist: 280, minRange: 80, maxRange: 240, castMs: 480, cooldownMs: 3200, texture: "proj-bolt", tint: 0x5ab4e8, damageType: "magical", sound: "sfx-ranged-enemy-attack" }] },
    xp: 75, gold: { min: 5, max: 11, chance: .7 }, loot: { chance: .4, pools: ["club", "dagger", "armor", "boots", "ring", "potion"], rarities: { COMMON: 45, UNCOMMON: 36, RARE: 15, EPIC: 4 } }, anims: AN(11) };
  ee.KARASU = { name: "Karasu, o Corvo Soldado", texture: "enemy-karasu", sizeClass: "small", bodySize: 18, speed: 128, maxHp: 6, damage: 2, hitFlashMs: 110, behavior: "chase", knockbackResist: .1,
    ai: { movementMode: "flying", detectionRange: 290, loseTargetRange: 460, attackRange: 40, attacks: [{ type: "CHARGE", damage: 2, speed: 310, durationMs: 380, minRange: 70, maxRange: 200, telegraphMs: 460, cooldownMs: 3600 }, { type: "MELEE_SLASH", damage: 2, range: 40, width: 34, telegraphMs: 320, recoverMs: 420, cooldownMs: 1400, sound: "sfx-goblin-attack" }] },
    xp: 80, gold: { min: 5, max: 12, chance: .7 }, loot: { chance: .42, pools: ["bow", "dagger", "helmet", "ring", "amulet", "potion"], rarities: { COMMON: 42, UNCOMMON: 38, RARE: 16, EPIC: 4 } }, anims: { ...AN(12), windup: A([16, 17], 6, 0), strike: A(R(18, 23), 16, 0) } };
  Si["enemy-kappa"] = .35; Si["enemy-karasu"] = .42;
  const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath(""); for (const k of ["kappa", "karasu"]) this.textures.exists("enemy-" + k) || L.spritesheet("enemy-" + k, `assets/pixel-art/enemies/v2/enemy-${k}.png`, { frameWidth: 128, frameHeight: 128 }); this.textures.exists("icon-kg-pena") || L.image("icon-kg-pena", "assets/pixel-art/kagoshima/icon-pena.png"); L.setPath(op) } catch (e) {} return r };
  __BK_LORE.KAPPA = "Espírito dos canais de Kagoshima. Em tempos de paz trocava peixe por pepino com as crianças. O vento do Tengu ferveu a água do prato que ele leva na cabeça, e com ela foi embora a boa educação.";
  __BK_LORE.KARASU = "Soldado de penas negras que serve ao Senhor Tengu. Mergulha com a lâmina na frente e sobe antes do troco. Quando um cai, os outros gritam o nome dele a noite inteira.";
  Object.assign(__TR.en, { "Kappa Corrompido": "Corrupted Kappa", "Karasu, o Corvo Soldado": "Karasu, the Crow Soldier", [__BK_LORE.KAPPA]: "A spirit of the Kagoshima canals. In peaceful times it traded fish for cucumbers with the children. The Tengu's wind boiled the water in the dish on its head, and its good manners went with it.", [__BK_LORE.KARASU]: "A black-feathered soldier who serves Lord Tengu. He dives blade first and climbs away before you can answer. When one falls, the others cry his name all night long.",
    "Rua do Mercado": "Market Street", "Bairro das Lanternas": "Lantern Quarter", "Canais de Kagoshima": "Canals of Kagoshima", "Santuário do Monte": "Hill Shrine", "Bairro Antigo": "Old Quarter", "Margem dos Salgueiros": "Willow Bank", "Domínio do Tengu": "Domain of the Tengu",
    "Empório do Genzo": "Genzo's Emporium", "Estalagem da Garça": "Heron Inn", "Casa de Chá da Lua": "Moon Teahouse", "Casa da Dona Ume": "Granny Ume's House", "Casa do Clã": "Clan House", "Salão das Cinzas": "Hall of Ashes", "Residência Abandonada": "Abandoned Residence", "Armazém do Canal": "Canal Warehouse", "Gruta da Raposa": "Fox Grotto", "Laço de Sakurajima": "Bond of Sakurajima", "Pena negra trançada com a corda do arco de Hayato e o fio da katana de Akihiro. O vento obedece a quem a carrega.": "A black feather braided with Hayato's bowstring and the thread of Akihiro's katana. The wind obeys whoever carries it." });
  for (const q of [...Object.values(__KG.set), ...Object.values(__KG.salas)]) _s["rn." + q[0]] = __TR.en[q[0]] || q[0];
  Xt.laco_sakurajima = { name: "Laço de Sakurajima", type: "accessory", slot: "accessory", icon: "icon-kg-pena", minRarity: "LEGENDARY", stats: { damage: 2, magicDamage: 1, critChance: 3, speed: 3 }, value: 320, desc: "Pena negra trançada com a corda do arco de Hayato e o fio da katana de Akihiro. O vento obedece a quem a carrega." }; _s["item.laco_sakurajima"] = "Bond of Sakurajima";
} catch (e) { console.warn("[kagoshima] inimigos", e) }
/* ── 1. a fase ── */
{ const c = v => Math.round(v / 32), rooms = [], salas = Object.entries(__KG.salas), CH = { religioso: [[60, 17]], antigo: [[132, 104], [98, 66]], margem: [[131, 46]], residencial: [[5, 101]], i_raposa: 1, i_abandonada: 1, i_armazem: 1 };
  for (const [id, [nome, x, y, w, h]] of Object.entries(__KG.set)) rooms.push({ id: "kg-" + id, name: nome, rect: { x: c(x), y: c(y), w: c(w), h: c(h) }, ambient: .8, walls: [], enemies: [], decor: (CH[id] || []).map(([col, row]) => ({ type: "chest", col, row, solid: !0 })) });
  for (const [id, [nome, x, y, w, h]] of salas) { const x0 = Math.floor(x / 32), y0 = Math.floor(y / 32), r = { x: x0, y: y0, w: Math.ceil((x + w) / 32) - x0, h: Math.ceil((y + h) / 32) - y0 + 1 }; rooms.push({ id: "kg-" + id, name: nome, rect: r, ambient: .8, walls: [], enemies: [], decor: CH[id] ? [{ type: "chest", col: r.x + r.w - 4, row: r.y + 5, solid: !0 }] : [] }) }
  ki.kagoshima = { id: "kagoshima", name: "Kagoshima", noCd: !0, theme: { ...ki.castle.theme, id: "kagoshima", name: "Kagoshima", music: { explore: "musica_kagoshima", boss: "boss-ambience" } }, world: { cols: __KG.world.cols, rows: __KG.world.rows }, rooms, corridors: [], doors: [], playerSpawn: { col: 70, row: 102 }, next: null };
  try { __RT_SUB.kagoshima = ["A cidade sob a cinza de Sakurajima", "The city beneath the ash of Sakurajima", "The city beneath the ash of Sakurajima"] } catch (e) {}
  try { __PROG.kagoshima = 2.5 } catch (e) {} }
{ const B0 = __bossOfLevel; __bossOfLevel = function (d) { if (d?.levelId === "kagoshima" && !d.endless) return ["boss-tengu"]; return B0.apply(this, arguments) } }
/* ── 2. carregamento: só o que a cidade usa ── */
const __KG_FACE = { kiku: [0, 1, 2, 3, 3, 1], jin: [2, 3, 1, 0, 2, 3], enku: [3, 2, 2, 0, 1, 3], taro: [3, 0, 2, 1, 1, 3], sayo: [2, 0, 3, 1, 2, 2], ren: [3, 1, 2, 1, 1, 2], genzo: [0, 2, 1, 3, 3, 1], ume: [0, 2, 1, 3, 3, 1] }, __KG_GENTE = ["kiku", "genzo", "jin", "enku", "taro", "ume", "sayo", "ren", "moradora", "morador"], __KG_ROSTO = ["kiku", "genzo", "jin", "enku", "taro", "ume", "sayo", "ren"], __KG_EX = ["talk", "calm", "smile", "sadness", "aggression", "special"];
{ const P0 = Sd.prototype.preload;
  Sd.prototype.preload = function () { const r = P0 ? P0.apply(this, arguments) : void 0;
    try { if ((this.scene?.settings?.data || {}).levelId === "kagoshima") { const L = this.load, B = "assets/pixel-art/kagoshima/", op = L.path, X = this.textures; L.setPath("");
        for (const [x, y] of __KG.ch) X.exists(`kg-${x}-${y}`) || L.image(`kg-${x}-${y}`, `${B}kg-${x}-${y}.png`);
        for (let i = 0; i <= Math.max(...Object.values(__KG.pg)); i++) X.exists("kg-p" + i) || L.atlas("kg-p" + i, `${B}kg-p${i}.png`, `${B}kg-p${i}.json`);
        X.exists("kg-mapa") || L.image("kg-mapa", B + "kg-mapa.png"); for (const n of __KG_GENTE) X.exists("kg-" + n) || L.spritesheet("kg-" + n, `${B}gente-${n}.png`, { frameWidth: 128, frameHeight: 128 }); for (const n of __KG_ROSTO) for (let k = 0; k < 4; k++) X.exists(`kg-r-${n}-${k}`) || L.image(`kg-r-${n}-${k}`, `${B}rosto-${n}-${k}.png`);
        L.setPath(op); ["kg-porta", "kg-ancora", "kg-tengu", "kg-sino", "kg-roda", "kg-cha", "kg-agua"].forEach(n => __RM.play(this, n, 0)) } } catch (e) { console.warn("[kagoshima] preload", e) }
    return r } }
/* ── 3. montagem ── */
function __kgSetup(S) {
  if (S.__kg) return; const D = __KG, G = S.dungeon?.solids, X = S.textures, pg = n => "kg-p" + D.pg[n], bal = new Set(D.bal);
  const Z = S.__kg = { cel: new Map(), perto: new Set(), fade: [], bal: [], gente: [], barcos: [], t: 0, bt: 0, dentro: null, cool: 0, roda: 0, rv: +(S.__rv || S.sys.settings.data?.revisit || 0), alvo: null, onda: null };
  try { S.dungeon.groundLayer?.setVisible(!1); S.dungeon.wallLayer?.setVisible(!1) } catch (e) {} S.cameras.main.setBackgroundColor(0x060406);
  try { const C = S.__lz?.C || __LZ.kagoshima; C.d = .1; Z.luzC = C } catch (e) {}
  /* o que está longe da câmera sai da lista de desenho: a cidade tem ~900 peças, só umas 60 ficam ativas */
  const poe = (o, x, y) => { const k = (x >> 9) + "," + (y >> 9); let q = Z.cel.get(k); q || Z.cel.set(k, q = []); q.push(o); o.removeFromDisplayList(); return o };
  for (const [x, y] of D.ch) poe(S.add.image(x * 512, y * 512, `kg-${x}-${y}`).setOrigin(0).setDepth(-2), x * 512 + 256, y * 512 + 256).__chao = 1;
  Z.solid = (x, y, w, h) => { if (!G) return null; const z = S.add.zone(x + w / 2, y + h / 2, w, h); S.physics.add.existing(z, !0); G.add(z); return z };
  for (const [n, x, y, fl, f, dp] of D.o) { const b = bal.has(n), fr = b ? n + "#0" : n, im = S.add.image(x, y, pg(fr), fr).setOrigin(.5, 1).setDepth(dp); im.__cvS = 1; fl && im.setFlipX(!0); poe(im, x, y); if (b) { im.__bal = [n, (Math.random() * 6) | 0, n === "roda" ? 3 : 6]; n === "roda" && (Z.rodaIm = im) } if (f) { im.__fd = [x - im.width * .46, x + im.width * .46, y - im.height + 14, y - 40] } }
  for (const [x, y, w, h] of D.sol) Z.solid(x, y, w, h);
  __kgBarcos(S, Z); __kgPortas(S, Z);
  S.time.delayedCall(500, () => { try { __kgLuz(S) } catch (e) { console.warn("[kagoshima] luz", e) } });
  Z.amb = __RM.loop(S, "kg-agua", 0);
  S.events.once("shutdown", () => { try { Z.amb?.stop() } catch (e) {} try { S.scene.get("UI")?.__kgMini?.setVisible(!1) } catch (e) {} S.__kg = null });
  __kgCull(S, Z, !0); S.cameras.main.fadeIn?.(900, 0, 0, 0);
  try { __kgMissao(S, Z) } catch (e) { console.warn("[kagoshima] missão", e) }
}
function __kgCull(S, Z, ja) { const v = S.cameras.main.worldView, c = S.player || v, x = v.width > 10 ? v.x : c.x - 320, y = v.width > 10 ? v.y : c.y - 180, w = v.width > 10 ? v.width : 640, h = v.width > 10 ? v.height : 360, N = new Set();
  for (let b = (y - 90) >> 9; b <= (y + h + 190) >> 9; b++) for (let a = (x - 220) >> 9; a <= (x + w + 220) >> 9; a++) N.add(a + "," + b);
  for (const k of Z.perto) if (!N.has(k)) for (const o of Z.cel.get(k) || []) o.removeFromDisplayList(); for (const k of N) if (!Z.perto.has(k)) for (const o of Z.cel.get(k) || []) o.addToDisplayList(); Z.perto = N }
function __kgUse(S, x, y, label, fn, w = 50) { const z = S.add.zone(x, y, w, 40); z.interactLabel = label; z.hintUp = 44; z.interact = () => { if (S.uiOpen || S.player?.dead || S.__kg?.passa) return; fn(z) }; S.dungeon.objects.push(z); z.fora = () => { const i = S.dungeon.objects.indexOf(z); i >= 0 && S.dungeon.objects.splice(i, 1); z.interactLabel = null }; S.events.once("shutdown", z.fora); return z }
/* ── luz: lampiões e lanternas piscam de leve e furam o entardecer ── */
function __kgLuz(S) { const L = S.__lz, Z = S.__kg; if (!L || !Z || Z.lz) return; Z.lz = 1; Z.luzC = L.C || Z.luzC;
  const P = __KG.luz.map(([x, y, r, c]) => ({ x, y, r, c, ph: Math.random() * 6.28 })), pool = Array.from({ length: 22 }, () => S.add.image(0, 0, "lz-glow").setBlendMode(j.BlendModes.ADD).setDepth(8994).setVisible(!1)); Z.focos = P;
  const cel = new Map(); for (const p of P) { const k = (p.x >> 9) + "," + (p.y >> 9); (cel.get(k) || cel.set(k, []).get(k)).push(p) }
  L.extra = (hole, out, v) => { const t = S.time.now, d = Z.luzC?.d ?? .1; let n = 0; for (const k of Z.perto) for (const p of cel.get(k) || []) { if (p.off || p.x < v.x - p.r || p.x > v.right + p.r || p.y < v.y - p.r || p.y > v.bottom + p.r) continue; const f = 1 + Math.sin(t * .008 + p.ph) * .05 + Math.sin(t * .023 + p.ph * 2) * .035; hole(p.x, p.y + 20, p.r * f, .9); const g = pool[n++]; g && g.setVisible(!0).setTint(p.c).setPosition(p.x, p.y).setScale(p.r * .9 / 64 * f).setAlpha((.16 + d * .5) * f) }
    for (; n < pool.length; n++) pool[n].setVisible(!1) } }
/* ── barcos: os do cais balançam, dois barqueiros cruzam a bacia entre as pontes ── */
function __kgBarcos(S, Z) { const G = 48, add = (n, x, y, o = {}) => { const im = S.add.image(x * G, y * G, "kg-p" + __KG.pg[n], n).setOrigin(.5, 1).setDepth(o.dp ?? y * G); im.__cvS = 1; im.setFlipX(!!o.fl); Z.barcos.push({ im, x: x * G, y: y * G, ph: Math.random() * 6.28, ...o }) };
  add("barco0", 11.8, 36.3); add("barco1", 19, 36.8, { fl: 1 }); add("barco0", 36.4, 36); add("barco1", 59.6, 36); add("barco0", 83, 35.6); add("barcoT1", 41.4, 34.7, { v: 15, x0: 32, x1: 43.6 }); add("barcoT0", 55.6, 35.4, { v: -12, x0: 52, x1: 71.6 }); add("barcoT2", 23, 37.2, { v: 10, x0: 18.6, x1: 30 }); add("barco1", 28.2, 60, { fl: 1 }) }
/* ── portas: a folha escurece, abre com som e a cidade dá lugar à sala ── */
function __kgPassa(S, x, y, sala, nome) { const Z = S.__kg, p = S.player; if (!Z || Z.passa || S.uiOpen || !p) return; Z.passa = 1; p.setVelocity?.(0, 0); __KA.snd(S, "kg-porta", .7); const cam = S.cameras.main;
  if (sala) { const d = S.add.rectangle(p.x, p.y - 26, 2, 44, 0x0c080a, .92).setDepth(p.y - 6); S.tweens.add({ targets: d, displayWidth: 30, duration: 210, ease: "Quad.easeOut" }); S.time.delayedCall(700, () => d.destroy()) }
  cam.fadeOut(260, 0, 0, 0, (c, t) => { if (t < 1 || Z !== S.__kg) return; p.body?.reset?.(x, y); p.setPosition(x, y); try { cam.stopFollow(); cam.centerOn(x, y); cam.preRender?.(); cam.startFollow(p, !0, typeof Ze !== "undefined" ? Ze.LERP : .08, typeof Ze !== "undefined" ? Ze.LERP : .08) } catch (e) {}
    Z.dentro = sala; Z.armada = 0; Z.passa = 0; Z.cool = S.time.now + 700; __kgCull(S, Z); Z.irmao?.vem(x, y, sala); cam.fadeIn(320, 0, 0, 0); nome && __MS.banner(S, __KA.tn(nome), "#ffdca0"); try { Z.aoEntrar?.(sala) } catch (e) { console.warn("[kagoshima] entrar", e) } }) }
function __kgPortas(S, Z) { const D = __KG; Z.portas = {};
  for (const [id, [x, y]] of Object.entries(D.portas)) { const nm = D.salas[id][0], [ix, iy] = D.int[id]; Z.portas[id] = { x, y };
    if (id === "i_raposa") continue;                                          /* a gruta só aparece para quem descobre (missão) */
    __kgUse(S, x, y + 14, __KA.L("Entrar: " + nm, "Enter: " + (__TR.en[nm] || nm)), () => { const v = Z.trava?.[id]; if (v) return __dlg(S, v()); __kgPassa(S, ix, iy - 26, id, nm) }) } }
/* ── moradores: 3 fileiras de 8 quadros (andando, parado, falando), desenhados olhando para a esquerda ── */
const __KG_ESC = { sayo: .3, ume: .39, genzo: .42 };
function __kgGente(S, n, x, y, o = {}) { const Z = S.__kg, T = "kg-" + n, A = S.anims; if (!S.textures.exists(T)) return null; [["walk", 0, 11], ["idle", 8, 6], ["talk", 16, 8]].forEach(([k, a, r]) => A.exists(T + "-" + k) || A.create({ key: T + "-" + k, frames: A.generateFrameNumbers(T, { start: a, end: a + 7 }), frameRate: r, repeat: -1 }));
  const sc = o.sc || __KG_ESC[n] || .4, s = S.add.sprite(x, y, T, 8).setOrigin(.5, 122 / 128).setScale(sc).setDepth(y), sh = S.add.image(x, y, T, 8).setOrigin(.5, 122 / 128).setTint(0x000000).setAlpha(.28).setScale(sc, -sc * .3).setDepth(1); s.__cvS = sh.__cvS = 1; o.tint && s.setTint(o.tint); s.setFlipX(!!o.dir); s.play({ key: T + "-idle", startFrame: (Math.random() * 8) | 0 });
  const N = { n, s, sh, x, y, x0: x, y0: y, o, m: "idle", sala: __KA.sala(x, y), pe: 1 }; Z.gente.push(N); if (o.label) { N.z = __kgUse(S, x, y + 4, o.label, () => { N.vira(S.player.x); o.fala?.(N) }); N.z.hintUp = 56 } o.solido !== !1 && !o.anda && (N.sol = Z.solid(x - 9, y - 9, 18, 9));
  N.toca = k => { if (N.m !== k) { N.m = k; s.play(T + "-" + k) } }; N.vira = px => s.setFlipX(px > N.x); N.some = () => { s.destroy(); sh.destroy(); N.z?.fora(); N.sol?.destroy(); const i = Z.gente.indexOf(N); i >= 0 && Z.gente.splice(i, 1) };
  N.vis = v => { N.pe = v ? 1 : 0; s.setVisible(v); sh.setVisible(v); N.z && (N.z.interactLabel = v ? o.label : null); N.sol?.body && (N.sol.body.enable = v) }; return N }
function __kgGenteTick(S, Z, dt) { const p = S.player, v = S.cameras.main.worldView, fala = !!S.scene.get("UI")?.__dlgOpen;
  for (const N of Z.gente) { if (!N.pe) continue; const on = N.x > v.x - 160 && N.x < v.right + 160 && N.y > v.y - 120 && N.y < v.bottom + 120; N.s.visible !== on && (N.s.setVisible(on), N.sh.setVisible(on)); if (!on && !N.o.anda) continue;
    const d = Math.hypot(p.x - N.x, p.y - N.y); if (N.o.anda && !(d < 46 && Math.abs(p.y - N.y) < 26) && !(fala && d < 90)) { const [a, b, sp = 34] = N.o.anda; N.pausa > 0 ? (N.pausa -= dt, N.toca("idle")) : (N.vd ??= Math.random() < .5 ? -1 : 1, N.x += N.vd * sp * dt / 1e3, N.toca("walk"), N.s.setFlipX(N.vd > 0), (N.x < a && N.vd < 0 || N.x > b && N.vd > 0) && (N.vd *= -1, N.pausa = 1400 + Math.random() * 3400)); N.z?.setPosition(N.x, N.y + 4) }
    else if (fala && d < 80 && N.falando) { N.toca("talk"); N.vira(p.x) } else if (N.o.par) { N.pt = (N.pt || Math.random() * 3000) - dt; N.pt <= 0 && (N.fl = !N.fl, N.pt = 1800 + Math.random() * 2400); N.toca(N.fl ? "talk" : "idle") } else { N.toca("idle"); d < 90 && !N.o.fixo && N.vira(p.x) }
    fala || (N.falando = 0); on && (N.s.setPosition(N.x, N.y).setDepth(N.y), N.sh.setPosition(N.x + 2, N.y - 2).setFrame(N.s.frame.name).setFlipX(N.s.flipX)) } }
/* fala com rosto: quem = chave do morador; as expressões de sempre (talk, calm, smile, sadness…) escolhem um dos quatro retratos de cada um */
const __KG_NOME = { kiku: "KIKU", genzo: "GENZO", jin: "JIN, O GUARDA", enku: "MESTRE ENKU", taro: "TARO", ume: "DONA UME", sayo: "SAYO", ren: "REN, O VIAJANTE", moradora: "MORADORA", morador: "MORADOR" };
Object.assign(__TR.en, { "JIN, O GUARDA": "JIN THE GUARD", "MESTRE ENKU": "MASTER ENKU", "DONA UME": "GRANNY UME", "REN, O VIAJANTE": "REN THE TRAVELER", "MORADORA": "VILLAGER", "MORADOR": "VILLAGER", "SENHOR TENGU": "LORD TENGU" });
function __kgRostos(S) { const U = S.scene.get("UI"); for (const n of __KG_ROSTO) __KG_EX.forEach((e, i) => { const k = `kg-${n}-p-${e}`, r = `kg-r-${n}-${__KG_FACE[n][i]}`; !S.textures.exists(k) && S.textures.exists(r) && S.textures.addImage(k, S.textures.get(r).getSourceImage()) }) }
/* ── 4. minimapa: a geografia de verdade (ruas, telhados, água e pontes), com gente e objetivo por cima ── */
{ const R0 = Id.prototype.redraw; Id.prototype.redraw = function (i, t) { const g = this.scene?.scene?.get?.("Game"), Z = g?.__kg, im = this.scene.__kgMini;
    if (!Z || g.level?.id !== "kagoshima") { im?.visible && im.setVisible(!1); return R0.apply(this, arguments) }
    if (this.touchOn) { im?.setVisible(!1); return R0.apply(this, arguments) }
    for (const o of [this.panel, this.parch, this.map, this.title]) o?.setVisible(!0); const n = performance.now(); if (this.__rl && n - this.__rl < 80) return; this.__rl = n;
    if (this.setWorld(__KG.world.cols, Math.round(__KG.hc / 32))) this.layout(); const k = this.mapScale, e = this.map, U = this.scene, L = "kg|" + this.width; if (this.__tk !== L) { this.__tk = L; __fit(this.title.setText("KAGOSHIMA"), this.width - 12) }
    const M = im?.active ? im : U.__kgMini = U.add.image(0, 0, "kg-mapa").setOrigin(0).setDepth(120.5); M.setVisible(this.panel.visible && this.panel.alpha > .05).setPosition(this.tx(0), this.ty(0)).setDisplaySize(__KG.world.cols * k, __KG.hc / 32 * k); e.clear();
    const onde = (x, y) => { const s = __KA.sala(x, y), q = s && __KG.portas[s]; return q ? [q[0], q[1] + 10] : [x, y] }, pt = (x, y, c, r) => { const [a, b] = onde(x, y); e.fillStyle(0x1c120c, 1).fillCircle(this.tx(a / 32), this.ty(b / 32), r + 1); e.fillStyle(c, 1).fillCircle(this.tx(a / 32), this.ty(b / 32), r) };
    for (const id in __KG.portas) if (id !== "i_raposa" || Z.gruta) { const [x, y] = __KG.portas[id]; e.fillStyle(0xffd27a, 1).fillRect(this.tx(x / 32) - 1, this.ty(y / 32) - 1, 2, 2) }
    for (const N of Z.gente) N.o.mapa && N.pe && pt(N.x, N.y, 0x8ae0ff, 1.2); for (const q of g.enemies?.getChildren?.() || []) q.active && !q.dead && !Z.dentro && pt(q.x, q.y, 0xff5a4a, 1);
    if (Z.irmao && !Z.dentro) pt(Z.irmao.x, Z.irmao.y, 0x9ce64e, 1.4); if (Z.alvo) { const r = 2 + (Math.sin(n * .006) + 1) * .9; pt(Z.alvo.x, Z.alvo.y, 0xffb020, r) } t && pt(t.x, t.y, 0xffffff, 1.8) } }
/* ── 5. ganchos da cena ── */
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments); try { if (this.level?.id === "kagoshima") { __kgRostos(this); __kgSetup(this) } } catch (e) { console.warn("[kagoshima] create", e) } return r } }
{ const U0 = Sd.prototype.update; Sd.prototype.update = function (t, dt) { const r = U0.apply(this, arguments);
    try { const Z = this.__kg; if (Z && this.level?.id === "kagoshima") __kgTick(this, Z, Math.min(dt || 16, 60)) } catch (e) { this.__kgErr || (this.__kgErr = 1, console.warn("[kagoshima] quadro", e)) } return r } }
/* o canto do HUD mostra o ato da história (aqui não há "salas" para contar) */
{ const H0 = Id && Vd.prototype.update; if (H0) Vd.prototype.update = function () { const r = H0.apply(this, arguments); try { const Z = this.scene.get("Game")?.__kg, t = this.hud?.statusText; if (Z && t?.scene) { const L = __KA.L, a = Z.E?.a || 1, s = a >= 5 ? L("CIDADE SALVA", "CITY SAVED") : [L("ATO I · A CHEGADA", "ACT I · ARRIVAL"), L("ATO II · A CIDADE", "ACT II · THE CITY"), L("ATO III · O VENTO", "ACT III · THE WIND"), L("ATO IV · O TENGU", "ACT IV · THE TENGU")][a - 1]; t.text !== s && t.setText(s) } } catch (e) {} return r } }
function __kgTick(S, Z, dt) { const p = S.player, k = Math.min(1, dt * .01), v = S.cameras.main.worldView; if (!p) return; Z.t += dt;
  if ((Z.ct = (Z.ct || 0) - dt) <= 0) { Z.ct = 160; __kgCull(S, Z); Z.vis = []; for (const c of Z.perto) for (const o of Z.cel.get(c) || []) (o.__bal || o.__fd) && Z.vis.push(o) }
  if ((Z.bt -= dt) <= 0) { Z.bt = 170; for (const o of Z.vis || []) if (o.__bal) { const b = o.__bal; if (b[0] === "roda" && !Z.roda) continue; b[1] = (b[1] + 1) % b[2]; { const f = b[0] + "#" + b[1]; o.setTexture("kg-p" + __KG.pg[f], f) } } }
  for (const o of Z.vis || []) if (o.__fd) { const f = o.__fd, at = p.x > f[0] && p.x < f[1] && p.y > f[2] && p.y < f[3]; if (at || o.alpha < 1) o.alpha += ((at ? .36 : 1) - o.alpha) * k }
  for (const b of Z.barcos) { if (b.v) { b.esp > 0 ? b.esp -= dt : b.x += b.v * dt / 1e3; if (b.v > 0 && b.x > b.x1 * 48 || b.v < 0 && b.x < b.x0 * 48) { b.v *= -1; b.esp = 4200 } b.im.setFlipX(b.v < 0) } const on = b.x > v.x - 120 && b.x < v.right + 120 && b.y > v.y - 20 && b.y < v.bottom + 120; b.im.setVisible(on); if (!on) continue; b.im.setPosition(Math.round(b.x), b.y + Math.round(Math.sin(Z.t * .0016 + b.ph) * 1.4));
    if ((b.rt = (b.rt || Math.random() * 1500) - dt) <= 0) { b.rt = b.v ? 900 : 2300; const e = S.add.ellipse(b.x + (b.v ? -Math.sign(b.v) * 74 : (Math.random() - .5) * 120), b.y - 5, 12, 5).setStrokeStyle(1, 0xcfeaff, .8).setDepth(.8); e.__cvS = 1; S.tweens.add({ targets: e, scaleX: 3.4, scaleY: 2.8, alpha: 0, duration: 1500, onComplete: () => e.destroy() }) } }
  __kgGenteTick(S, Z, dt); if (Z.dentro && !Z.passa && !S.uiOpen && S.time.now > Z.cool) { const q = __KG.int[Z.dentro], o = Z.portas[Z.dentro]; if (q && o) { if (p.y < q[3] - 22) Z.armada = 1; else if (Z.armada && Math.abs(p.x - q[2]) < 40 && p.y > q[3] - 8) { if (Z.ondas?.some(o => !o.feito)) { p.body?.reset?.(p.x, q[3] - 26); Z.cool = S.time.now + 400; S.time.now > (Z.avT || 0) && (Z.avT = S.time.now + 2500, __KA.ban(S, "A PORTA NÃO CEDE ENQUANTO HOUVER INIMIGOS", "THE DOOR WON'T BUDGE WHILE ENEMIES REMAIN", "#ff9a7a")) } else __kgPassa(S, o.x, o.y + 22, null) } } }
  /* som dos canais: cresce perto da água */
  if ((Z.at = (Z.at || 0) - dt) <= 0) { Z.at = 500; let m = 0; if (!Z.dentro) { const c = p.x / 48 | 0, l = p.y / 48 | 0; for (let b = -3; b <= 3; b++) for (let a = -3; a <= 3; a++) S.__cv?.agua?.((c + a) * 48 + 24, (l + b) * 48 + 24) && (m = Math.max(m, 1 - Math.hypot(a, b) / 4.6)) } Z.amb?.to(m * .34, 1) }
  /* folhas ao vento */
  if (!Z.dentro && (window.__gfxQ?.() ?? 2) > 0) { Z.fol ??= Array.from({ length: 12 }, (_, i) => { const o = S.add.rectangle(0, 0, 3, 2, [0x8ac05a, 0xe0b0bc, 0xc8a058, 0xf0d8dc][i % 4]).setDepth(8900); o.__cvS = 1; o.a = Math.random() * 6; o.x = v.x + Math.random() * 640; o.y = v.y + Math.random() * 360; return o });
    for (const o of Z.fol) { const s = Z.vento || 1; o.x += dt * (.024 + .01 * Math.sin(o.a)) * s; o.y += dt * (.012 + .012 * Math.sin(Z.t * .002 + o.a)); o.width = Math.sin(Z.t * .005 + o.a) > 0 ? 3 : 2; o.x > v.right + 10 ? o.x = v.x - 8 : o.x < v.x - 12 && (o.x = v.right + 6); o.y > v.bottom + 8 ? o.y = v.y - 6 : o.y < v.y - 12 && (o.y = v.bottom); o.setVisible(!0) } } else if (Z.fol?.[0]?.visible) Z.fol.forEach(o => o.setVisible(!1));
  Z.tick?.(dt) }
