/* ══ Dan, o Tinkerer — herói do modo infinito (p216.315) ══════════════════════════════════════════════════════════
   • Por baixo usa a base do Samurai (classe BERSERKER: golpe corpo a corpo, recurso, vagas de habilidade) com o visual
     do Dan (anão careca de barba preta, chave inglesa) — folhas em alta berserker-dan-body/-dirs/-sk.png (quadros de 192,
     desenhados com 2/3 da escala). Ligado por registry "hero:dan" só no infinito; já liberado.
   • Habilidades (as mesmas vagas do Samurai, com nome, ícone e efeito do Dan enquanto ele está em jogo):
       Nv 1  Chave Certeira (IAIJUTSU) — golpe pesado de chave
       Nv 5  Torreta Gatling (KIAI) / Torreta Canhão (MIKIRI) — monta torretas (no máximo 2) que ficam até serem
             quebradas; a vida delas é a vida de um herói de nível 5
       Nv 10 Constructo (KAZE_GIRI) — um companheiro do tamanho do Dan que luta até 15 s e desmonta
             Onda de Vapor (TSUMUJI) — rajada de vapor em volta
       Nv 15 Exoesqueleto (KAISHAKU) — gasta sucata; o Dan entra no exoesqueleto por 20 s (só socos, muito mais forte)
   • Sucata: na mochila, o botão DESCARTAR vira DESMONTAR para armas e armaduras (sucata pela raridade).
   • Armas: só ferramentas e armas construídas (classRequirement "TINKERER"); com o Dan, as armas que caem viram armas
     dele. Ele não precisa do Martelo de Forjador para fusões (e não gasta usos).
   Teste: window.__danOn. */
const __DN_SHEETS = ["mk4b-berserker-dan", "mk4b-berserker-danexo"], __DN_EXO = 6;
const __dnOn = S => { try { const R = (S?.game || window.__DED_GAME)?.registry; return !!R && R.get("hero:dan") === !0 && R.get("mode") === "endless" } catch (e) { return !1 } };
const __DN_SL = sl => "depthgate:dan:inf:" + sl, __DN_SC = () => "depthgate:dan:sucata:" + ((window.__DED_GAME?.registry?.get("save:slot")) ?? 1);
const __dnScrap = (v) => { try { const k = __DN_SC(); if (v != null) localStorage.setItem(k, String(Math.max(0, v | 0))); return parseInt(localStorage.getItem(k) || "0", 10) || 0 } catch (e) { return 0 } };
const __dnL = (a, b, c) => { try { return __L3(a, b, c) } catch (e) { return a } };
window.__danOn = !1;
/* ── armas do Dan ── */
const __DN_W = {
  tool_wrench: ["Chave Inglesa", "Adjustable Wrench", "Llave Inglesa", "chave", { damage: 3 }, 1, "A ferramenta de sempre: aperta porca, desaperta crânio."],
  tool_rivet: ["Martelo de Rebites", "Riveting Hammer", "Martillo de Remaches", "martelo", { damage: 4, critChance: 4 }, .92, "Bate forte e bate certo."],
  tool_pipe: ["Chave de Cano", "Pipe Wrench", "Llave de Tubo", "cano", { damage: 5 }, .86, "Pesada, vermelha e teimosa como o dono."],
  tool_spanner: ["Chave de Boca Dupla", "Double Spanner", "Llave de Doble Boca", "boca", { damage: 3, critChance: 6 }, 1.15, "Leve e rápida: duas bocas, duas chances."],
  built_gauntlet: ["Manopla Hidráulica", "Hydraulic Gauntlet", "Guantelete Hidráulico", "manopla", { damage: 5, defense: 2 }, 1, "Pistões no punho: cada soco é uma prensa."],
  built_saw: ["Serra a Vapor", "Steam Saw", "Sierra a Vapor", "serra", { damage: 6, critChance: 4 }, .95, "Dentes giram, vapor chia, inimigos correm."],
  built_piston: ["Martelo a Pistão", "Piston Hammer", "Martillo de Pistón", "pistao", { damage: 8 }, .8, "Um golpe, um terremoto pequeno."],
  built_shock: ["Chave Elétrica", "Shock Wrench", "Llave Eléctrica", "eletrica", { damage: 4, magicDamage: 3 }, 1.05, "Faíscas azuis em cada aperto."],
};
for (const [id, [pt, en, es, ic, st, as, desc]] of Object.entries(__DN_W)) {
  Xt[id] = { name: pt, type: "weapon", slot: "weapon", icon: "icon-dan-" + ic, weaponCategory: "TINKERER", classRequirement: "TINKERER", stats: st, attackSpeed: as, value: 12 + (st.damage || 0) * 4, desc };
  try { _s["item." + id] = en; Io["item." + id] = es } catch (e) {}
}
const __DN_TOOLS = ["tool_wrench", "tool_rivet", "tool_pipe", "tool_spanner"], __DN_BUILT = ["built_gauntlet", "built_saw", "built_piston", "built_shock"];
{const B0 = Bh.prototype.makeItem; Bh.prototype.makeItem = function (i, t, sd) {
  try { if (window.__danOn && Xt[i]?.type === "weapon" && Xt[i].classRequirement !== "TINKERER") {
    const hi = bt[t] && bt.RARE && bt[t].order >= bt.RARE.order, pool = hi && Math.random() < .6 ? __DN_BUILT : __DN_TOOLS; i = pool[Math.floor(Math.random() * pool.length)] } } catch (e) {}
  return B0.call(this, i, t, sd) }}
{const E0 = Ee; Ee = function (c, i) {
  try { if (i?.classRequirement === "TINKERER") return !!window.__danOn; if (window.__danOn && i?.type === "weapon") return !1 } catch (e) {}
  return E0.apply(this, arguments) }}
/* forja sem martelo */
{const H0 = __hasHammer; __hasHammer = function (S) { return window.__danOn || H0.apply(this, arguments) }}
{const U0 = window.__hammerUse; U0 && (window.__hammerUse = function (S) { return window.__danOn ? !0 : U0.apply(this, arguments) })}
/* ── folhas, retratos e ícones ── */
{const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath("");
  for (const b of __DN_SHEETS) for (const suf of ["", "-dirs", "-sk"]) { const k = b + suf, f = b.replace("mk4b-", ""); this.textures.exists(k) || L.spritesheet(k, `assets/pixel-art/characters/${f}${suf || "-body"}.png`, { frameWidth: 192, frameHeight: 192 }) }
  this.textures.exists("dan-torreta") || L.spritesheet("dan-torreta", "assets/pixel-art/characters/dan-torreta.png", { frameWidth: 128, frameHeight: 128 });
  this.textures.exists("dan-constructo") || L.spritesheet("dan-constructo", "assets/pixel-art/characters/dan-constructo.png", { frameWidth: 192, frameHeight: 192 });
  this.textures.exists("hero-dan-hud") || L.image("hero-dan-hud", "assets/pixel-art/heroes-p/dan-hud.png");
  for (const e of __HPE) this.textures.exists(`hero-dan-p-${e}`) || L.image(`hero-dan-p-${e}`, "assets/pixel-art/heroes-p/dan-p-talk.png");
  for (const ic of ["chave", "martelo", "cano", "boca", "manopla", "serra", "pistao", "eletrica", "ab-golpe", "ab-torreta", "ab-canhao", "ab-constructo", "ab-vapor", "ab-exo"]) this.textures.exists("icon-dan-" + ic) || L.image("icon-dan-" + ic, `assets/pixel-art/ui/icon-dan-${ic}.png`);
  L.setPath(op) } catch (e) {} return r }}
function __dnSheet(sc, key) {
  if (!sc.textures.exists(key)) return null;
  try { sc.textures.get(key).setFilter(j.Textures.FilterMode.NEAREST) } catch (e) {}
  const base = "mk4b-berserker-t0-";
  for (const A0 of sc.anims.anims?.getArray?.() ?? []) {
    if (!A0.key.startsWith(base)) continue;
    const nk = key + "-" + A0.key.slice(base.length);
    sc.anims.exists(nk) || sc.anims.create({ key: nk, frames: A0.frames.map(f => ({ key, frame: f.frame.name })), frameRate: A0.frameRate, repeat: A0.repeat });
  }
  return key;
}
{const SK0 = __skinFor; __skinFor = function (scene, skin, classId, eq) {
  try { if (skin && classId === "BERSERKER" && __dnOn(scene) && scene?.sys?.settings?.key !== "MainMenu") { const k = __dnSheet(scene, __DN_SHEETS[0]); if (k) return { ...skin, sheet: k } } } catch (e) {}
  return SK0.apply(this, arguments) }}
{const U0 = Qe.prototype.update; Qe.prototype.update = function () {
  const r = U0.apply(this, arguments);
  try { const m = this.mk2, k = String(m?.texture?.key || ""); if (m && this.mk2Scale && __DN_SHEETS.some(b => k.startsWith(b))) { const t = this.mk2Scale * 128 / 192; Math.abs(Math.abs(m.scaleY) - t) > 1e-3 && m.setScale(t) } } catch (e) {}
  return r }}
{const HR = __hrPor; __hrPor = function (sc, img, key, s0) {
  try { if (/^mk4b-berserker/.test(key || "") && __dnOn(sc) && sc.textures.exists("hero-dan-hud")) { img.setTexture("hero-dan-hud"); img.setCrop(); img.setOrigin(.5).setDisplaySize(44, 44); return img } } catch (e) {}
  return HR.apply(this, arguments) }}
{const D0 = __dlg; __dlg = function (S, list, done) {
  try { if (__dnOn(S)) list = (list || []).map(e => { if (!e) return e; const w = String(e.who || "").toLowerCase(), nm = String(e.name || "").toUpperCase().trim();
    return (w === "hero-berserker" || (!w && (e.isHero || nm === "HERÓI" || nm === "HEROI" || nm === "HERO" || nm === "DAN"))) ? { ...e, who: "hero-dan" } : e }) } catch (e) {}
  return D0.call(this, S, list, done) }}
/* ── habilidades: nomes e ícones do Dan enquanto ele joga (volta ao Samurai nos outros) ── */
const __DN_AB = {
  IAIJUTSU: { n: ["Chave Certeira", "True Wrench", "Llave Certera"], d: ["Um golpe pesado de chave que amassa armadura e osso.", "A heavy wrench blow that dents armor and bone.", "Un golpe pesado de llave que abolla armadura y hueso."], icon: "icon-dan-ab-golpe" },
  KIAI: { n: ["Torreta Gatling", "Gatling Turret", "Torreta Gatling"], d: ["Monta uma torreta que metralha os inimigos por perto. Até 2 torretas; ficam até serem quebradas.", "Builds a turret that guns down nearby enemies. Up to 2 turrets; they stay until destroyed.", "Monta una torreta que ametralla a los enemigos cercanos. Hasta 2; duran hasta ser destruidas."], icon: "icon-dan-ab-torreta", cost: 20, cooldown: 14 },
  MIKIRI: { n: ["Torreta Canhão", "Cannon Turret", "Torreta Cañón"], d: ["Monta uma torreta de canhão: tiros lentos que explodem em área. Até 2 torretas; ficam até serem quebradas.", "Builds a cannon turret: slow shots that explode in an area. Up to 2 turrets; they stay until destroyed.", "Monta una torreta cañón: disparos lentos que explotan en área. Hasta 2; duran hasta ser destruidas."], icon: "icon-dan-ab-canhao", cost: 20, cooldown: 14 },
  KAZE_GIRI: { n: ["Constructo", "Construct", "Constructo"], d: ["Monta um constructo de latão que luta ao seu lado por até 15 s e depois se desmonta.", "Builds a brass construct that fights at your side for up to 15 s, then falls apart.", "Monta un constructo de latón que lucha a tu lado hasta 15 s y luego se desmonta."], icon: "icon-dan-ab-constructo", cost: 25, cooldown: 20 },
  TSUMUJI: { n: ["Onda de Vapor", "Steam Burst", "Onda de Vapor"], d: ["Solta uma rajada de vapor escaldante em volta, empurrando e ferindo todos.", "Releases a scalding steam burst around you, pushing and hurting everyone.", "Suelta una ráfaga de vapor hirviente alrededor, empujando e hiriendo a todos."], icon: "icon-dan-ab-vapor" },
  KAISHAKU: { n: ["Exoesqueleto", "Exoskeleton", "Exoesqueleto"], d: [`Gasta ${__DN_EXO} de sucata: entra no exoesqueleto por 20 s — só socos, muito mais dano e defesa. Sucata vem de desmontar armas e armaduras na mochila.`, `Spends ${__DN_EXO} scrap: pilots the exoskeleton for 20 s — punches only, much more damage and defense. Scrap comes from dismantling weapons and armor in the backpack.`, `Gasta ${__DN_EXO} de chatarra: pilota el exoesqueleto 20 s — solo puñetazos, mucho más daño y defensa. La chatarra sale de desmontar armas y armaduras en la mochila.`], icon: "icon-dan-ab-exo", cost: 30, cooldown: 35 },
};
const __DN_AB0 = {};
for (const id in __DN_AB) { const d = Ye[id]; if (!d) continue; __DN_AB0[id] = { name: d.name, desc: d.desc, icon: d.icon, cost: d.cost, cooldown: d.cooldown, en: [_s?.["abn." + id], _s?.["abd." + id]], es: [Io?.["abn." + id], Io?.["abd." + id]] } }
function __dnAbSet(on) {
  for (const id in __DN_AB) { const d = Ye[id], o = __DN_AB0[id], a = __DN_AB[id]; if (!d || !o) continue;
    if (on) { Object.assign(d, { name: a.n[0], desc: a.d[0], icon: a.icon }); a.cost != null && (d.cost = a.cost); a.cooldown != null && (d.cooldown = a.cooldown);
      try { _s["abn." + id] = a.n[1]; _s["abd." + id] = a.d[1]; Io["abn." + id] = a.n[2]; Io["abd." + id] = a.d[2] } catch (e) {} }
    else { Object.assign(d, { name: o.name, desc: o.desc, icon: o.icon, cost: o.cost, cooldown: o.cooldown });
      try { _s["abn." + id] = o.en[0]; _s["abd." + id] = o.en[1]; Io["abn." + id] = o.es[0]; Io["abd." + id] = o.es[1] } catch (e) {} } }
}
const __DN_NAME0 = __HN.BERSERKER;
function __dnApply(on) {
  window.__danOn = !!on; __dnAbSet(on);
  try { if (on) __HN.BERSERKER = "Dan"; else if (__HN.BERSERKER === "Dan") __HN.BERSERKER = __DN_NAME0 } catch (e) {}
  try { for (const lg in Rs) { const o = Rs[lg]; o.__dnCls0 ??= o["class.BERSERKER"]; if (on) o["class.BERSERKER"] = "Tinkerer"; else if (o["class.BERSERKER"] === "Tinkerer") o["class.BERSERKER"] = o.__dnCls0 } } catch (e) {}
}
{const C0 = Sd.prototype.create; Sd.prototype.create = function () {
  const on = __dnOn(this); __dnApply(on);
  this.__dnT = []; this.__dnC = null; this.__dnExo = null;
  return C0.apply(this, arguments) }}
{const C0 = Fl.prototype.create; Fl.prototype.create = function () { try { __dnApply(__dnOn(this)) } catch (e) {} return C0.apply(this, arguments) }}
/* ── efeitos ── */
const __dnSparks = (S, x, y, n = 10, cols = [0xffd27a, 0xff9a3a, 0xffffff]) => { for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, p = S.add.rectangle(x, y, 2, 2, cols[i % cols.length]).setDepth(y + 80);
  S.tweens.add({ targets: p, x: x + Math.cos(a) * (14 + Math.random() * 26), y: y + Math.sin(a) * (10 + Math.random() * 16) - 8, alpha: 0, duration: 380 + Math.random() * 300, onComplete: () => p.destroy() }) } };
const __dnSteam = (S, x, y, n = 14, R = 40) => { for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, c = S.add.circle(x, y, 4 + Math.random() * 5, 0xf2f2f2, .7).setDepth(y + 80);
  S.tweens.add({ targets: c, x: x + Math.cos(a) * R * (.5 + Math.random()), y: y + Math.sin(a) * R * .6 * (.5 + Math.random()) - 10, scale: 2.2, alpha: 0, duration: 600 + Math.random() * 400, onComplete: () => c.destroy() }) } };
const __dnBar = (S) => S.add.graphics().setDepth(9500);
const __dnHpBar = (g, x, y, w, f) => { g.clear(); g.fillStyle(0x000000, .7).fillRect(x - w / 2 - 1, y - 1, w + 2, 5); g.fillStyle(f > .5 ? 0x5ad05a : f > .25 ? 0xe0c040 : 0xe04a3a, 1).fillRect(x - w / 2, y, Math.max(0, w * f), 3) };
const __dnLvl5Hp = (S) => { const c = S.classDef || pe.BERSERKER; return Math.round((c.baseStats?.maxHp ?? 7) + (c.levelBonus?.maxHp ?? 1.7) * 4) };
const __dnScale = (S) => { const m = S.playerVisual?.mk2; return m ? Math.abs(m.scaleY) : .33 };
const __dnNear = (S, x, y, R) => { let best = null, bd = R * R; try { for (const n of S.combat.getTargets()) { const d = (n.x - x) ** 2 + (n.y - y) ** 2; if (d < bd) { bd = d; best = n } } } catch (e) {} return best };
const __dnHurt = (S, o, dt) => { o.hitT = (o.hitT || 0) - dt; if (o.hitT > 0) return; let hit = 0; try { for (const n of S.combat.getTargets()) if ((n.x - o.x) ** 2 + (n.y - o.y) ** 2 < 26 * 26) hit = Math.max(hit, n.damage || 1) } catch (e) {}
  if (hit) { o.hp -= hit; o.hitT = .8; o.spr.setTint(0xff9090); S.time.delayedCall(80, () => o.spr.active && o.spr.clearTint()) } };
/* torretas */
function __dnTurret(S, kind) {
  const P = S.player, f = S.abilities?.facingDir?.() || { x: 1, y: 0 }, x = P.x + f.x * 30, y = P.y + f.y * 20 + 6;
  S.__dnT = (S.__dnT || []).filter(t => t.alive);
  while (S.__dnT.length >= 2) __dnTurretDie(S, S.__dnT.shift());
  const an = "dan-torreta-fogo"; S.anims.exists(an) || S.anims.create({ key: an, frames: S.anims.generateFrameNumbers("dan-torreta", { start: 1, end: 8 }), frameRate: 24, repeat: 0 });
  const sc = __dnScale(S) * .95 * (kind === "canhao" ? 1.1 : 1);
  const spr = S.add.sprite(x, y, "dan-torreta", 0).setOrigin(.5, .9).setScale(0).setDepth(y);
  kind === "canhao" && spr.setTint(0xffc89a);
  S.tweens.add({ targets: spr, scale: sc, duration: 380, ease: "Back.easeOut" }); __dnSparks(S, x, y - 6, 18); __dnSteam(S, x, y, 8, 26);
  const mx = __dnLvl5Hp(S), t = { spr, x, y, hp: mx, max: mx, kind, alive: !0, cd: .6, bar: __dnBar(S) };
  S.__dnT.push(t);
  try { S.effects.floatText(x, y - 40, __dnL(kind === "canhao" ? "TORRETA CANHÃO" : "TORRETA GATLING", kind === "canhao" ? "CANNON TURRET" : "GATLING TURRET", kind === "canhao" ? "TORRETA CAÑÓN" : "TORRETA GATLING"), "#ffd27a", 9) } catch (e) {}
}
function __dnTurretDie(S, t) {
  if (!t || !t.alive) return; t.alive = !1; t.bar.destroy();
  __dnSparks(S, t.x, t.y - 10, 26, [0xffd27a, 0x888888, 0xff6a3a]); __dnSteam(S, t.x, t.y - 4, 12, 34);
  S.tweens.add({ targets: t.spr, alpha: 0, scaleY: t.spr.scaleY * .3, duration: 300, onComplete: () => t.spr.destroy() });
}
function __dnTurretTick(S, t, dt) {
  if (!t.alive) return;
  __dnHurt(S, t, dt); if (t.hp <= 0) return __dnTurretDie(S, t);
  __dnHpBar(t.bar, t.x, t.y - t.spr.displayHeight * .95 - 6, 26, t.hp / t.max);
  t.cd -= dt; if (t.cd > 0) return;
  const can = t.kind === "canhao", e = __dnNear(S, t.x, t.y - 20, can ? 260 : 230); if (!e) { t.cd = .2; return }
  t.cd = can ? 1.6 : .42;
  const dx = e.x - t.x, dy = (e.y - 10) - (t.y - 24), L = Math.hypot(dx, dy) || 1, dir = { x: dx / L, y: dy / L };
  t.spr.setFlipX(dx < 0); t.spr.play("dan-torreta-fogo", !0);
  try {
    const st = S.stats, base = Math.max(1, st?.total?.damage ?? 2), mult = can ? 1.6 : .45, a = st.rollAbilityDamage ? st.rollAbilityDamage(mult, "physical") : { amount: Math.round(base * mult), crit: !1 };
    S.projectiles.spawn({ x: t.x + dir.x * 22, y: t.y - 24 + dir.y * 10, dir, texture: "proj-bolt", speed: can ? 300 : 520, maxDist: can ? 280 : 250, tint: can ? 0xff7a3a : 0xffd27a,
      explosion: can ? { radius: 46 } : null, pierce: 0, noFalloff: !0, damage: Math.max(1, a.amount), critical: a.crit, damageType: "physical", status: null });
  } catch (err) {}
}
/* constructo */
function __dnConstruct(S) {
  if (S.__dnC?.alive) __dnConstructDie(S, S.__dnC);
  const P = S.player, f = S.abilities?.facingDir?.() || { x: 1, y: 0 }, x = P.x + f.x * 34, y = P.y + 4;
  for (const [k, a, b, r] of [["dan-constructo-anda", 0, 8, -1], ["dan-constructo-soca", 9, 17, 0]]) S.anims.exists(k) || S.anims.create({ key: k, frames: S.anims.generateFrameNumbers("dan-constructo", { start: a, end: b }), frameRate: k.endsWith("soca") ? 18 : 10, repeat: r });
  const sc = __dnScale(S) * .72, spr = S.add.sprite(x, y, "dan-constructo", 0).setOrigin(.5, .97).setScale(sc, 0).setDepth(y);
  S.tweens.add({ targets: spr, scaleY: sc, duration: 420, ease: "Back.easeOut" }); __dnSparks(S, x, y - 20, 28); __dnSteam(S, x, y - 6, 12, 36);
  const mx = Math.round(__dnLvl5Hp(S) * .8), c = S.__dnC = { spr, x, y, hp: mx, max: mx, alive: !0, cd: .4, until: S.time.now + 15000, bar: __dnBar(S), tgt: null };
  try { S.effects.floatText(x, y - 50, __dnL("CONSTRUCTO", "CONSTRUCT", "CONSTRUCTO"), "#ffd27a", 9) } catch (e) {}
}
function __dnConstructDie(S, c) {
  if (!c || !c.alive) return; c.alive = !1; c.bar.destroy();
  for (let i = 0; i < 10; i++) { const g = S.add.rectangle(c.x, c.y - 20, 3 + Math.random() * 3, 3 + Math.random() * 3, [0xb8862e, 0x8a8a8a, 0xd8a64a][i % 3]).setDepth(c.y + 50);
    S.tweens.add({ targets: g, x: c.x + (Math.random() - .5) * 60, y: c.y - 4 + Math.random() * 8, angle: 360, alpha: 0, duration: 700 + Math.random() * 300, ease: "Quad.easeOut", onComplete: () => g.destroy() }) }
  __dnSteam(S, c.x, c.y - 10, 14, 40);
  S.tweens.add({ targets: c.spr, alpha: 0, scaleY: 0, duration: 380, onComplete: () => c.spr.destroy() });
}
function __dnConstructTick(S, c, dt) {
  if (!c.alive) return;
  if (S.time.now >= c.until) return __dnConstructDie(S, c);
  __dnHurt(S, c, dt); if (c.hp <= 0) return __dnConstructDie(S, c);
  const P = S.player; if (!c.tgt || !c.tgt.active || c.tgt.dead) c.tgt = __dnNear(S, c.x, c.y, 200);
  let tx = P.x - 30, ty = P.y + 6; if (c.tgt) { tx = c.tgt.x - Math.sign(c.tgt.x - c.x || 1) * 22; ty = c.tgt.y }
  const dx = tx - c.x, dy = ty - c.y, d = Math.hypot(dx, dy), sp = 105;
  const punching = c.spr.anims.currentAnim?.key === "dan-constructo-soca" && c.spr.anims.isPlaying;
  if (d > 6 && !punching) { c.x += dx / d * Math.min(d, sp * dt); c.y += dy / d * Math.min(d, sp * dt); c.spr.anims.currentAnim?.key !== "dan-constructo-anda" && c.spr.play("dan-constructo-anda") }
  else if (!punching && !c.tgt) c.spr.anims.stop();
  Math.abs(dx) > 2 && c.spr.setFlipX(dx < 0);
  c.cd -= dt;
  if (c.tgt && c.cd <= 0 && Math.hypot(c.tgt.x - c.x, c.tgt.y - c.y) < 40) {
    c.cd = .9; c.spr.play("dan-constructo-soca", !0); const e = c.tgt;
    S.time.delayedCall(220, () => { try { if (!e.active || e.dead || !c.alive) return; const st = S.stats, a = st.rollAbilityDamage ? st.rollAbilityDamage(1.3, "physical") : { amount: 2, crit: !1 };
      const L = Math.hypot(e.x - c.x, e.y - c.y) || 1; S.damageSystem.apply({ target: e, amount: Math.max(1, a.amount), critical: a.crit, type: "physical", dir: { x: (e.x - c.x) / L, y: (e.y - c.y) / L }, knockbackMult: 1.4, status: null }); __dnSparks(S, e.x, e.y - 14, 8) } catch (err) {} });
  }
  c.spr.setPosition(c.x, c.y).setDepth(c.y);
  __dnHpBar(c.bar, c.x, c.y - c.spr.displayHeight - 4, 30, c.hp / c.max);
}
/* exoesqueleto */
function __dnExo(S, d) {
  const v = S.playerVisual, P = S.player, st = S.stats;
  if (!v || !__dnSheet(S, __DN_SHEETS[1])) return !1;
  S.__dnExoEnd?.();
  const base = v.animPrefix, tot = st.total, dur = 20;
  const mark = () => { const b = st.buffs?.[st.buffs.length - 1]; b && (b.__dnExo = !0) };
  try { st.addBuff("damage", Math.max(2, Math.round((tot?.damage ?? 2) * .8)), dur); mark(); st.addBuff("defense", 6, dur); mark() } catch (e) { window.__dnErr = String(e) }
  v.setSkin?.({ sheet: __DN_SHEETS[1] });
  __dnSteam(S, P.x, P.y - 10, 26, 60); __dnSparks(S, P.x, P.y - 30, 30); S.effects?.shockwaveRing?.(P.x, P.y, 46);
  try { S.cameraSys?.shake?.(.006, 200); S.effects.floatText(P.x, P.y - 70, __dnL("EXOESQUELETO!", "EXOSKELETON!", "¡EXOESQUELETO!"), "#ffd27a", 11) } catch (e) {}
  const until = S.time.now + dur * 1e3, tk = () => { S.time.now >= until && S.__dnExoEnd?.() };
  S.events.on("update", tk);
  S.__dnExoEnd = () => { S.events.off("update", tk); S.__dnExoEnd = null; st.buffs && (st.buffs = st.buffs.filter(b => !b.__dnExo)); st.recompute?.();
    base && v.setSkin?.({ sheet: base }); P.active && (__dnSteam(S, P.x, P.y - 10, 16, 40), __dnSparks(S, P.x, P.y - 20, 14)) };
  return !0;
}
{const X0 = Yh.prototype.execute; Yh.prototype.execute = function (d) {
  const S = this.scene;
  try {
    if (window.__danOn && S?.player && d && __DN_AB[d.id]) {
      const P = S.player, f = this.facingDir();
      if (d.id === "KIAI" || d.id === "MIKIRI") { S.playerVisual?.playCast?.(0xffd27a, 300); __dnTurret(S, d.id === "MIKIRI" ? "canhao" : "gatling"); return }
      if (d.id === "KAZE_GIRI") { __dnConstruct(S); return }
      if (d.id === "KAISHAKU") {
        const sc = __dnScrap();
        if (sc < __DN_EXO) { S.resource?.gain?.(d.cost); const sl = this.slots?.find(q => q.def === d); sl && (sl.cooldown = 0, sl.readyAnnounced = !0);
          S.effects?.floatText?.(P.x, P.y - 30, __dnL(`SUCATA INSUFICIENTE (${sc}/${__DN_EXO})`, `NOT ENOUGH SCRAP (${sc}/${__DN_EXO})`, `CHATARRA INSUFICIENTE (${sc}/${__DN_EXO})`), "#e08a5a", 9); return }
        if (__dnExo(S, d)) __dnScrap(sc - __DN_EXO); return }
      if (d.id === "TSUMUJI") { const r = X0.call(this, { ...d, __sf: 1, novaColor: 0xf0f0f0 }); __dnSteam(S, P.x, P.y - 8, 30, (d.radius || 92) * .9); return r }
      if (d.id === "IAIJUTSU") { const r = X0.call(this, { ...d, __sf: 1 }); __dnSparks(S, P.x + f.x * 30, P.y - 14 + f.y * 12, 16); return r }
    }
  } catch (e) { window.__dnErr = String(e?.stack || e); console.warn("[dan]", e) }
  return X0.apply(this, arguments) }}
/* o exoesqueleto entra direto (as técnicas pesadas passam por outro caminho com animação de golpe) */
{const T0 = Yh.prototype.tryUse; Yh.prototype.tryUse = function (i) {
  const t = this.slots?.[i], d = t?.def, S = this.scene;
  try { if (window.__danOn && d?.id === "KAISHAKU" && S?.player && !S.player.dead) {
    if (t.cooldown > 0) return !1;
    const P = S.player, sc = __dnScrap();
    if (sc < __DN_EXO) { S.effects?.floatText?.(P.x, P.y - 30, __dnL(`SUCATA INSUFICIENTE (${sc}/${__DN_EXO})`, `NOT ENOUGH SCRAP (${sc}/${__DN_EXO})`, `CHATARRA INSUFICIENTE (${sc}/${__DN_EXO})`), "#e08a5a", 9); S.audioRef?.play?.("sfx-event-refuse"); return !1 }
    if (!S.resource.canAfford(d.cost)) { S.effects?.floatText?.(P.x, P.y - 20, W("g.noResource"), "#5a8ae0"); return !1 }
    const go = () => __dnExo(S, d);
    if (S.textures.exists(__DN_SHEETS[1])) { if (!go()) return !1 }
    else { try { __hReload(S, __DN_SHEETS[1], () => { try { go() } catch (e) {} }) } catch (e) { return !1 } }   // a memória libera a folha do exo quando não está em uso
    S.resource.spend(d.cost); __dnScrap(sc - __DN_EXO);
    t.cooldown = d.cooldown * (1 - (S.stats?.total?.cooldownReduction ?? 0)); t.readyAnnounced = !1; return !0 } } catch (e) { window.__dnErr = String(e?.stack || e) }
  return T0.apply(this, arguments) }}
{const U0 = Sd.prototype.update; Sd.prototype.update = function (time, dms) {
  const r = U0.apply(this, arguments);
  try { if (window.__danOn && (this.__dnT?.length || this.__dnC)) { const dt = Math.min(.05, (dms || 16) / 1000);
    if (this.player?.dead) { for (const t of this.__dnT) __dnTurretDie(this, t); this.__dnC && __dnConstructDie(this, this.__dnC) }
    for (const t of this.__dnT) __dnTurretTick(this, t, dt); this.__dnT = this.__dnT.filter(t => t.alive);
    if (this.__dnC) { __dnConstructTick(this, this.__dnC, dt); this.__dnC.alive || (this.__dnC = null) } } } catch (e) {}
  return r }}
/* ── sucata: DESCARTAR vira DESMONTAR para armas e armaduras ── */
const __DN_GEAR = new Set(["weapon", "armor", "helmet", "boots", "shield", "offhand", "accessory", "ring", "amulet"]);
const __dnScrapOf = (it) => ({ COMMON: 1, UNCOMMON: 2, RARE: 3, EPIC: 5, LEGENDARY: 8 })[it?.rarity] ?? 1;
{const D0 = Cd.prototype.doDrop; Cd.prototype.doDrop = function () {
  try { const it = this.selectedItem?.(), G = this.gs?.();
    if (window.__danOn && it && __DN_GEAR.has(it.type) && this.selected?.source === "inv" && G?.player) {
      G.inventory.remove(it); const n = __dnScrapOf(it), tot = __dnScrap(__dnScrap() + n);
      try { G.effects?.floatText?.(G.player.x, G.player.y - 30, __dnL(`+${n} SUCATA (${tot})`, `+${n} SCRAP (${tot})`, `+${n} CHATARRA (${tot})`), "#c8b080", 9); G.audioRef?.play?.("sfx-ui-tab") } catch (e) {}
      this.selected = null; this.refresh(); return } } catch (e) {}
  return D0.apply(this, arguments) }}
{const T0 = Cd.prototype.refreshTooltip; Cd.prototype.refreshTooltip = function () {
  const r = T0.apply(this, arguments);
  try { const it = this.selectedItem?.(), b = this.dropBtn; if (b?.setText) { const dm = window.__danOn && it && __DN_GEAR.has(it.type);
    const t = dm ? __dnL(`DESMONTAR (+${__dnScrapOf(it)})`, `DISMANTLE (+${__dnScrapOf(it)})`, `DESMONTAR (+${__dnScrapOf(it)})`) : W("inv.discard"); b.text !== t && b.setText(t) } } catch (e) {}
  return r }}
/* ── tela de escolha do infinito: o Dan entra na lista ── */
const __DN_TXT = {
  "class.DAN": ["Tinkerer", "Tinkerer", "Tinkerer"],
  "tag.DAN": ["Se quebrou, ele conserta. Se não quebrou, ele melhora.", "If it's broken, he fixes it. If it isn't, he improves it.", "Si se rompió, lo arregla. Si no, lo mejora."],
  "desc.DAN": ["Ferramentas e armas construídas|Torretas, constructo e exoesqueleto|Desmonta equipamento em sucata", "Tools and built weapons|Turrets, construct and exoskeleton|Dismantles gear into scrap", "Herramientas y armas construidas|Torretas, constructo y exoesqueleto|Desmonta equipo en chatarra"],
};
{const L = { pt: 0, en: 1, es: 2 }; for (const lg in Rs) for (const k in __DN_TXT) Rs[lg][k] = __DN_TXT[k][L[lg] ?? 1]}
{const K0 = Ki; Ki = function (c) { return c === "DAN" ? !0 : K0.apply(this, arguments) }}
{const C0 = bl.prototype.create; bl.prototype.create = function () {
  const en = this.game.registry.get("mode") === "endless"; __dnApply(!1);
  if (en && !fe.includes("DAN")) { fe.push("DAN"); pe.DAN = { ...pe.BERSERKER, id: "DAN", name: "Dan", texture: "player-berserker", abilities: ["IAIJUTSU", "KIAI", "KAZE_GIRI"],
    resource: { ...(pe.BERSERKER.resource || {}), name: "Vapor" }, baseStats: { ...pe.BERSERKER.baseStats } }; __HN.DAN = "Dan"; __clsCol.DAN = "#e0a050" }
  this.events.once("shutdown", () => { const i = fe.indexOf("DAN"); i >= 0 && fe.splice(i, 1); delete pe.DAN });
  const r = C0.apply(this, arguments);
  try { if (this.items?.length > 10) { this.items.forEach((it, k) => { const y = 50 + k * 24; it.y = y; it.t.setY(y + 11); it.z.setY(y - 2); it.z.setSize?.(174, 24) }); this.redraw?.() } } catch (e) {}
  return r }}
{const R0 = bl.prototype.refreshDetails; bl.prototype.refreshDetails = function () {
  const dn = fe[this.selected] === "DAN";
  if (dn) __dnAbSet(!0);
  let r; try { r = R0.apply(this, arguments) } finally { dn && __dnAbSet(!1) }
  try { if (dn) { this.lockTxt?.setText(__dnL("★ HERÓI EXCLUSIVO DO MODO INFINITO ★", "★ ENDLESS MODE EXCLUSIVE HERO ★", "★ HÉROE EXCLUSIVO DEL MODO INFINITO ★")).setColor("#ffd27a");
    this.resTxt?.setText((W("class.DAN") + "  ·  " + __dnL("RECURSO: VAPOR", "RESOURCE: STEAM", "RECURSO: VAPOR")).toUpperCase()) } } catch (e) {}
  return r }}
{const G0 = bl.prototype.__confirmGo; bl.prototype.__confirmGo = function (i) {
  const dn = fe[i] === "DAN";
  this.game.registry.set("hero:dan", dn);
  try { if (this.game.registry.get("mode") === "endless") { const k = __DN_SL(this.game.registry.get("save:slot") ?? 1); dn ? localStorage.setItem(k, "1") : localStorage.removeItem(k) } } catch (e) {}
  if (!dn) return G0.apply(this, arguments);
  fe[i] = "BERSERKER"; const ok0 = this.__ok; this.__ok = () => !0;
  try { return G0.apply(this, arguments) } finally { fe[i] = "DAN"; this.__ok = ok0 } }}
{const L0 = $o.prototype.loadEndlessSlot; $o.prototype.loadEndlessSlot = function (i) {
  try { this.game.registry.set("hero:dan", localStorage.getItem(__DN_SL(i)) === "1") } catch (e) {}
  return L0.apply(this, arguments) }}
