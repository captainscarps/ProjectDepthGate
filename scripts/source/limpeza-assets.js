/* ══ p216.161: arte antiga fora do jogo ══════════════════════════════════════════════════════════════════════════
   Arquivos que não são mais usados foram apagados (scripts/varrer_assets.py + varredura de uso scripts/qa/t_texuso.py).
   Algumas listas antigas do jogo ainda pedem essas chaves; o carregador agora as ignora (nada de erro 404 nem de
   textura carregada à toa): classes que não existem no jogo (shadow_assassin, warlock), o barco antigo (todas as
   classes usam o barco de 16 direções), a Bruxa da Raposa (a chefe da Floresta Morta voltou a ser a Rainha
   Necromante) e as folhas das cenas de teste de desenvolvimento. */
/* p216.206: folhas antigas dos inimigos refeitos (as fichas usam <textura>-v2; as travessias ainda usam goblin, orc, harpia,
   fantasma, esqueleto e esqueleto guerreiro antigos, que continuam) */
const __DEAD_OLD = new Set(["mk3e-ghost", "hunter-hound", "nf-pyro-ashblade", "nf-pyro-zealot", "mk3e-demon", "mk3e-demon-caster", "enemy-shadow-demon1", "enemy-shadow-demon2", "necro-shade", "gw-zombie", "gw-skeleton-gravedigger", "gw-sheet-ghost", "gw-pumpkin-scarecrow", "gw-mummy", "gw-witch", "gw-werewolf", "gw-stitched-brute", "gw-vampire", "mb-magma-brute", "mb-cinder-stalker", "mb-ash-spirit", "mb-crystal-sage", "mb-meteoro", "mb-basalt-colossus", "mk3e-goblin-archer", "mk3e-goblin-assassin", "mk3e-frost-goblin", "mk3e-frost-goblin-archer", "mk3e-orc-warrior", "mk3e-orc-brute", "mk3e-fire-elemental", "mk3e-ice-elemental", "mk3e-cyclops", "mk3e-frost-demon", "mk3e-troll", "mk3e-yeti", "mk3e-frost-wolf", "mk3e-wyrmling-frost", "mk3e-skeleton-archer", "mk3e-skeleton-mage", "nf-skeleton-legion", "mk3e-ice-skeleton", "nf-skeleton-sharp", "nf-skeleton-spear", "necro-servant", "mk3e-wyrmling", "mk3e-wyrmling-shadow", "mk3e-drake", "mk3e-dragon-priest", "mk3e-dragon-knight", "mk3e-cursed-ent2", "mk3e-cursed-ent1", "mk3e-cursed-ent3", "enemy-mimic", "nf-anubis", "nf-manticore", "nf-revived-statue", "nf-pyro-cultist"]);   // p216.207: + Fortaleza dos Dragões
const __DEAD_TEX = /^(boss-witch(-v2)?|mk4b-(shadow_assassin|warlock)(-.*)?|barco-(warrior|archer|mage|necromancer|druid|shaman|rogue|berserker|hunter)|np-(hero|warrior|archer|mage|ghoul|tiles)|ab-w|hero-art-.*|boss-dragon2|boss-raven|mk3boss-(dragon|guardian|colossus|frost-warden)|scenery-(temple-exterior|lodge-objects|temple-objects|dragon-trap|arches|coffins|spikes))$/;
/* p216.448: trajes cuja folha do corpo é idêntica à base: o arquivo repetido saiu do projeto e o carregador usa o da base */
const __IGUAIS = new RegExp("(" + "archer-pack-t[01234]|berserker-pack-t[01234]|druid-pack-t[01234]|hunter-pack-t[01234]|mage-pack-t[01234]|necromancer-pack-t[01234]|rogue-pack-t[01234]|shaman-pack-t[01234]|warrior-pack-t[0]" + ")-body\\.png"), __igual = u => typeof u === "string" && __IGUAIS.test(u) ? u.replace(/-pack-t\d-body/, "-pack-body") : u;
{ const LP = j.Loader.LoaderPlugin.prototype, A0 = LP.addFile;
  LP.addFile = function (f) { const L = (Array.isArray(f) ? f : [f]).filter(x => !(x && (__DEAD_TEX.test(x.key) || __DEAD_OLD.has(x.key)))); for (const x of L) if (x && x.url) x.url = Array.isArray(x.url) ? x.url.map(__igual) : __igual(x.url); return L.length ? A0.call(this, L) : void 0 } }

/* ══ p216.161: folhas dos heróis só da classe em uso ═════════════════════════════════════════════════════════════
   O jogo carregava no início as folhas de TODOS os heróis (base, 5 trajes, direções, golpes, pesca, armaduras únicas:
   centenas de MB de textura) — no navegador do celular isso deixava prólogo, Refúgio e Valdrak lentos. Agora o
   carregamento inicial só anota essas folhas; cada cena que tem herói (Refúgio, fases, prólogo, travessia, cinemática)
   carrega as da classe em uso (e a do 2º jogador no cooperativo); o menu carrega as das classes salvas nos slots.
   Se a cena não souber a classe, carrega todas (nunca fica sem o herói). */
const __HCLS = ["warrior", "berserker", "archer", "hunter", "druid", "necromancer", "mage", "rogue", "shaman"];
const __HRX = new RegExp("^(?:mk4b|hmod)-(" + __HCLS.join("|") + ")(-|$)")   /* hmod = cabeça/elmo do herói (troca de capacete) */, __HDEF = new Map(); let __hBypass = 0;
{ const LP = j.Loader.LoaderPlugin.prototype, A1 = LP.addFile;
  LP.addFile = function (f) { if (__hBypass) return A1.call(this, f);
    const L = (Array.isArray(f) ? f : [f]).filter(x => { if (!x || x.type === "json" || !__HRX.test(x.key)) return !0;
      __HDEF.set(x.key, { type: x.type, url: x.url, cfg: x.config }); return !1 });
    return L.length ? A1.call(this, L) : void 0 } }
function __hAnims(S, cls) { for (const t of cls) { const e = S.cache.json.get(`mk4b-${t}-layout`); if (!e?.map) continue;
  const d = [`mk4b-${t}`]; for (let o = 0; o <= 4; o++) d.push(`mk4b-${t}-t${o}`); t === "druid" && d.push("mk4b-druid-javali", "mk4b-druid-lobisomem");
  for (const o of d) if (S.textures.exists(o)) for (const [a, n, s, r] of [["idle", e.map.idle, 4, -1], ["idlevar", e.map.idlevar, 3, 0], ["walk", e.map.walk, 11, -1], ["run", e.map.run, 15, -1]])
    !n || S.anims.exists(`${o}-${a}`) || S.anims.create({ key: `${o}-${a}`, frames: n.map(l => ({ key: o, frame: l })), frameRate: s, repeat: r }) } }
function __heroNeed(S, cls) {
  cls = [...new Set((cls && cls.length ? cls : __HCLS).map(c => String(c).toLowerCase()).filter(c => __HCLS.includes(c)))]; if (!cls.length) cls = __HCLS;
  const L = S.load; let n = 0; __hBypass++;
  try { for (const [k, d] of __HDEF) { const c = k.slice(5).split("-")[0]; if (!cls.includes(c) || S.textures.exists(k)) continue;
    if (d.type === "spritesheet") L.spritesheet(k, d.url, d.cfg); else if (d.type === "image") L.image(k, d.url); else continue; n++ } } finally { __hBypass-- }
  const done = () => { try { __hAnims(S, cls) } catch (e) {} };
  if (n) L.once("complete", done); else done();
  return n;
}
window.__heroNeed = __heroNeed;
/* folhas-base (sem traje) de todas as classes: os outros heróis passeiam pelo Refúgio com elas */
function __heroBases(S) { const L = S.load; let n = 0; __hBypass++;
  try { for (const c of __HCLS) { const k = "mk4b-" + c, d = __HDEF.get(k); if (!d || S.textures.exists(k)) continue; L.spritesheet(k, d.url, d.cfg); n++ } } finally { __hBypass-- }
  n && L.once("complete", () => { try { __hAnims(S, __HCLS) } catch (e) {} }); return n }
function __hClsOf(S) { const d = S.scene?.settings?.data || S.sys?.settings?.data || {}, out = [];
  const hubC = S.sys?.settings?.key === "Hub" || S.scene?.key === "Hub" ? S.registry?.get?.("hub:classId") : null;
  for (const v of [hubC, d.classId, d.restore?.classId, d.restore?.campaign?.classId, d.carry?.classId, d.p2Class, d.restoreEndless?.classId, S.registry?.get?.("endless:p2Class")]) v && out.push(v);
  if (!out.length) { try { for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (!/depthgate|save|slot/i.test(k)) continue; for (const m of (localStorage.getItem(k) || "").matchAll(/"classId"\s*:\s*"([A-Z_]+)"/g)) out.push(m[1]) } } catch (e) {} }
  // p216.205: Laço dos Irmãos — o irmão (Samurai ⇄ Arqueiro) anda junto no Templo: a folha dele vem com a do herói
  for (const v of [...out]) { const b = { BERSERKER: "ARCHER", ARCHER: "BERSERKER" }[String(v).toUpperCase()]; b && out.push(b) }
  return out; }
{ const want = ["Hub", "Game", "Cutscene", "ArcticPrologue", "Traversal", "MainMenu", "ClassSelect"];
  const patch = () => { const g = window.__DED_GAME, sc = g?.scene?.scenes; if (!sc?.length) return !1;
    for (const s of sc) { const k = s.sys?.settings?.key; if (!want.includes(k) || s.__hPatched) continue; s.__hPatched = 1; const p0 = s.preload;
      s.preload = function () { const r = p0 ? p0.apply(this, arguments) : void 0;
        try { if (k === "MainMenu") { const c = __hClsOf({ scene: {} }); c.length && __heroNeed(this, c) } else if (k !== "ClassSelect") { __heroNeed(this, __hClsOf(this)); k === "Hub" && __heroBases(this) } } catch (e) { console.warn("[heróis]", e) } return r } }
    return !0 };
  const iv = setInterval(() => { patch() && clearInterval(iv) }, 50); }

/* ══ p216.161: chefes só na fase deles ═══════════════════════════════════════════════════════════════════════════
   As folhas de todos os chefes (dragões, guardião, górgonas, golens…) também eram carregadas no início. Agora cada fase
   da campanha carrega só o(s) chefe(s) das salas dela; infinito, castelo, fenda, abismo, navio e fases fora da tabela
   carregam todos; o bestiário carrega todos antes de abrir; a cinemática de abertura carrega o dragão dela. */
const __BRX = /^boss-/, __BDEF = new Map();
{ const LP = j.Loader.LoaderPlugin.prototype, A2 = LP.addFile;
  LP.addFile = function (f) { if (__hBypass) return A2.call(this, f);
    const L = (Array.isArray(f) ? f : [f]).filter(x => { if (!x || x.type === "json" || !__BRX.test(x.key)) return !0;
      __BDEF.set(x.key, { type: x.type, url: x.url, cfg: x.config }); return !1 });
    return L.length ? A2.call(this, L) : void 0 } }
/* p216.186: os dragões são atlas em alta (512 px, quadros recortados, ~47 MB cada na placa de vídeo). O bestiário
   não carrega o atlas: usa só o retrato <textura>-ret (1 quadro).
   p216.187: seis dragões (Fortaleza, Vulcão e quatro do Infinito). Fases que carregariam "todos os chefes" (Infinito,
   castelo, fenda) não carregam nenhum dragão de início: __bossHdSync (chamado pelo jogo) carrega só o dragão das salas
   do andar atual, em segundo plano, e solta os que não servem mais. */
const __BHD = new Set(["boss-dragon3", "boss-pale-dragon", "boss-dg-esmeralda", "boss-dg-abissal", "boss-dg-safira", "boss-dg-dourado"]);
function __bossHdReg() { const r = __BDEF.get("boss-dragon3"); if (!r) return;
  for (const k of __BHD) __BDEF.has(k) || __BDEF.set(k, { type: "spritesheet", url: String(r.url).replace(/boss-dragon3\.png/, k + ".png"), cfg: r.cfg }) }
function __bossHdBase(k) { const d = __BDEF.get(k); return d ? String(d.url).replace(/[?#].*$/, "").replace(/\.png$/, "") : null }
function __bossHdSync(S, need, onLoad) {   // need: Set de texturas de dragão que o andar usa
  try { __bossHdReg();
    __texFree(S, t => __BHD.has(t) && !need.has(t) && !(S.__bhdLoading?.has(t)));
    const L = S.load, miss = [...need].filter(k => __BHD.has(k) && !S.textures.exists(k) && !(S.__bhdLoading?.has(k)) && __bossHdBase(k)); if (!miss.length) return 0;
    S.__bhdLoading ||= new Set(); __hBypass++;
    try { for (const k of miss) { const base = __bossHdBase(k); S.__bhdLoading.add(k); L.multiatlas(k, base + ".json", base.replace(/[^/]*$/, "")) } } finally { __hBypass-- }
    L.once("complete", () => { for (const k of miss) S.__bhdLoading.delete(k); __bossAnimFix(S); onLoad && onLoad() });
    L.isLoading() || L.start(); return miss.length } catch (e) { console.warn("[dragões]", e); return 0 } }
window.__bossHdSync = __bossHdSync;
function __bossNeed(S, texs, ret) {   // texs: lista de texturas de chefe (null = todas) · ret: bestiário (retratos)
  const L = S.load; let n = 0; __hBypass++; __bossHdReg();
  try { for (const [k, d] of __BDEF) { if (texs && !texs.some(t => k === t || k.startsWith(t + "-"))) continue;
    if (__BHD.has(k)) { const base = String(d.url).replace(/[?#].*$/, "").replace(/\.png$/, "");
      if (ret) { S.textures.exists(k + "-ret") || (L.spritesheet(k + "-ret", base + "-ret.png", { frameWidth: 256, frameHeight: 256 }), n++); continue }   // p216.225: retrato animado (8 quadros)
      if (!texs || S.textures.exists(k)) continue; L.multiatlas(k, base + ".json", base.replace(/[^/]*$/, "")); n++; continue }
    if (S.textures.exists(k)) continue;
    if (d.type === "spritesheet") L.spritesheet(k, d.url, d.cfg); else if (d.type === "image") L.image(k, d.url); else continue; n++ } } finally { __hBypass-- }
  n && L.once("complete", () => __bossAnimFix(S));
  return n; }
/* o jogo cria as animações dos chefes no início, mesmo sem a folha: elas nascem vazias. Com a folha carregada, refaz
   só as vazias a partir da tabela do chefe (as que outros trechos já refizeram ficam como estão). */
function __bossAnimFix(S) { try { const A = S.anims, T = S.textures;
  // p216.391: inclui inimigos de elite que usam a folha antiga de um chefe já refeito em HD (Golem de Lava do Vulcão)
  for (const v of [...Object.values(Yt), ...(typeof ee !== "undefined" ? Object.values(ee).filter(q => /^boss-/.test(q?.texture || "")) : [])]) { const t = v?.texture; if (!t || !v.anims || !T.exists(t)) continue;
    for (const [e, d] of Object.entries(v.anims)) { if (d?.frames?.some(f => !T.get(t).has(f))) continue; const k = `${t}-${e}`, a = A.get(k); if (a && a.frames.length) continue; a && A.remove(k);
      d?.frames && A.create({ key: k, frames: d.frames.map(f => ({ key: t, frame: f })), frameRate: d.frameRate, repeat: d.repeat }) } } } catch (e) { console.warn("[chefes] animações", e) } }
window.__bossNeed = __bossNeed;
/* animação sem nenhum quadro (folha ainda não carregada): tocar derrubava a cena; agora só é ignorada */
{ const AS = j.Animations.AnimationState.prototype, P0 = AS.play; AS.play = function (k) { const a = this.animationManager?.get?.(typeof k === "string" ? k : k?.key); return a && a.frames && !a.frames.length ? this.parent : P0.apply(this, arguments) } }
function __bossOfLevel(d) {
  // p216.180: o navio não usa folhas de outros chefes (as Sereias das Profundezas têm folha própria, carregada pelo
  // navio.js na hora). "Continuar" no navio chega como campanha da floresta e só vira navio no create.
  if ((d?.isNavio || d?.restore?.navioCp?.on) && !d.endless && !d.isDorfCave) return [];
  if (!d || d.endless || d.isRift || d.rift || d.castleFloor || d.isNavio || d.abyss || d.restoreEndless || !d.levelId) return null;
  const lv = (typeof ki !== "undefined" && ki[d.levelId]) || null; if (!lv || d.levelId === "castle") return null;
  const keys = new Set(); for (const r of lv.rooms || []) { r.boss && keys.add(r.boss); for (const b of r.bossRush || []) b?.key && keys.add(b.key) }
  keys.has("SATYR_SISTERS") && keys.add("SATYR_SISTER_1").add("SATYR_SISTER_2");
  const out = [...keys].map(k => Yt[k]?.texture).filter(Boolean);
  // p216.214: inimigos comuns/elite que usam folha de chefe (ex.: Golem de Lava elite do Vulcão)
  try { typeof window.__golemElite === "function" && window.__golemElite();
    for (const r of lv.rooms || []) for (const e of r.enemies || []) { const t = typeof ee !== "undefined" && ee[e?.type]?.texture; t && /^boss-/.test(t) && !out.includes(t) && out.push(t) } } catch (e) {}
  return out.length ? out : [];
}
{ const want = { Game: S => __bossOfLevel(S.scene?.settings?.data || {}), Cutscene: () => ["boss-dragon3"] };
  const patch = () => { const sc = window.__DED_GAME?.scene?.scenes; if (!sc?.length) return !1;
    for (const s of sc) { const k = s.sys?.settings?.key; if (!want[k] || s.__bPatched) continue; s.__bPatched = 1; const p0 = s.preload;
      s.preload = function () { const r = p0 ? p0.apply(this, arguments) : void 0; try { __bossNeed(this, want[k](this)) } catch (e) { console.warn("[chefes]", e) } return r } }
    return !0 };
  const iv = setInterval(() => { patch() && clearInterval(iv) }, 50); }
// bestiário: carrega os chefes que faltam e só então abre
try { const BO = __bestiaryOpen; __bestiaryOpen = function (from) { const S = from?.load ? from : from?.scene?.load ? from.scene : null, args = arguments, self = this;
  if (S && __bossNeed(S, null, 1)) { S.load.once("complete", () => BO.apply(self, args)); S.load.start(); return } return BO.apply(this, args) } } catch (e) {}
try { window.__dbgTab = { ki, Yt, bestiary: f => __bestiaryOpen(f) } } catch (e) {}   // usado pelos testes automáticos (scripts/qa)

/* ══ p216.161: ao trocar de cena, solta as folhas de chefes e de heróis que não servem mais ══════════════════════════
   Sem isso a memória só cresce fase após fase. Junto com cada folha saem as animações que a usam; se ela voltar a ser
   necessária, é carregada de novo e as animações refeitas. */
/* p216.299: nunca solta uma textura que algum objeto ainda usa em QUALQUER cena (inclusive uma fase dormindo por baixo
   do Refúgio). O Refúgio soltava os mapas e chefes da fase; ao voltar para a fase sem recarregá-la, o chão do Coração da
   Floresta e os chefes apareciam vazios. */
function __texInUse(S) { const U = new Set(); try { const walk = o => { const k = o?.texture?.key; k && U.add(k); o?.__cb0 && U.add(o.__cb0); /* p216.387: original guardado enquanto a estação repinta */ o?.list && o.list.forEach(walk) };
    for (const sc of S.game?.scene?.scenes || []) (sc.children?.list || []).forEach(walk) } catch (e) {} return U }
function __texFree(S, test) { try { const T = S.textures, A = S.anims, U = __texInUse(S), gone = T.getTextureKeys().filter(k => test(k) && !U.has(k)); if (!gone.length) return 0; const G = new Set(gone);
  for (const a of [...(A.anims?.values?.() || [])]) if (a.frames?.some(f => G.has(f.textureKey))) A.remove(a.key);
  for (const k of gone) T.remove(k); return gone.length } catch (e) { console.warn("[memória]", e); return 0 } }
{ const P = () => { const sc = window.__DED_GAME?.scene?.scenes; if (!sc?.length) return !1;
    for (const s of sc) { const k = s.sys?.settings?.key; if (!["Hub", "Game"].includes(k) || s.__fPatched) continue; s.__fPatched = 1; const p0 = s.preload;
      s.preload = function () { try {
          const cls = __hClsOf(this).map(c => String(c).toLowerCase()).filter(c => __HCLS.includes(c));
          cls.length && __texFree(this, t => { const m = __HRX.exec(t); return !!m && !cls.includes(m[1]) && __HDEF.has(t) && !(k === "Hub" && t === "mk4b-" + m[1]) });
          if (k === "Game") { const bt = __bossOfLevel(this.scene?.settings?.data || {}); bt && __texFree(this, t => /^boss-/.test(t) && __BDEF.has(t) && !bt.some(b => t === b || t.startsWith(b + "-"))) }
          else __texFree(this, t => /^boss-/.test(t) && __BDEF.has(t));
        } catch (e) { console.warn("[memória]", e) } return p0 ? p0.apply(this, arguments) : void 0 } }
    return !0 };
  const iv = setInterval(() => { P() && clearInterval(iv) }, 50); }

/* ══ p216.161: recorte pela câmera nas fases e no Refúgio ══════════════════════════════════════════════════════════
   O Phaser desenha todas as peças da cena a cada quadro, mesmo fora da tela (a floresta do prólogo tem ~2.700). A cada
   4 quadros, o que está longe da vista deixa de ser desenhado (não mexe em "visible": nada da lógica muda). Só peças
   soltas na cena (imagens e sprites, sem paralaxe); interface, contêineres e camadas ficam como estão. */
/* p216.391: o mesmo recorte passa a valer para formas (retângulos, elipses, arcos), textos e partículas — eram centenas
   desenhadas fora da tela — e só é refeito quando a câmera anda ou a cada 6 quadros. As animações sem fim (balanço,
   brilho, piscar) e os emissores de partículas contínuos longe da vista ficam em pausa e voltam antes de aparecer.
   window.__noCull = 1 desliga tudo. */
const __ccT = new Set(["Image", "Sprite", "Rectangle", "Ellipse", "Arc", "Triangle", "Star", "Polygon", "Text", "TileSprite"]);
const __ccK = new Set(["alpha", "scale", "scaleX", "scaleY", "angle", "rotation", "fillAlpha", "strokeAlpha", "x", "y"]);
function __ccPatch() {
  if (window.__ccP) return; window.__ccP = 1; const GO = j.GameObjects;
  for (const n of [...__ccT, "ParticleEmitter", "Container"]) { const P = (GO[n] || GO.Particles?.[n])?.prototype; if (!P?.willRender) continue; const w0 = P.willRender; P.willRender = function (c) { return this.__culled && !window.__noCull ? !1 : w0.call(this, c) } }
  const T = j.Tweens?.Tween?.prototype; if (T) { const u0 = T.update; T.update = function (d) { return this.__off && !window.__noCull && !this.isPendingRemove() && !this.isDestroyed() ? !1 : u0.call(this, d) } }
  const E = (GO.ParticleEmitter || GO.Particles?.ParticleEmitter)?.prototype; if (E?.preUpdate) { const p0 = E.preUpdate; E.preUpdate = function () { if (this.__culled && !window.__noCull) return; return p0.apply(this, arguments) } }
}
/* 1 = animação sem fim, só visual e sem avisos: pode pausar · 0 = nunca · -1 = ainda não começou */
function __ccTw(S, t) {
  const D = t.data, O = t.targets; if (!Array.isArray(D) || !D.length || !O?.length || t.parent?.tweens === void 0 && t.parent !== S.tweens) return 0;
  if (t.eventNames?.().length || t.callbacks && Object.values(t.callbacks).some(Boolean) || t.persist) return 0;
  if (!O.every(o => o && __ccT.has(o.type) && !o.body)) return 0;
  for (const d of D) { if (!(d.repeat === -1 || d.repeat > 1e5 || t.loop === -1 || t.loop > 1e5) || !__ccK.has(d.key)) return 0;
    if (d.key === "x" || d.key === "y") { if (!t.hasStarted || typeof d.start !== "number" || typeof d.end !== "number" || d.isPendingRender?.()) return -1; if (Math.abs(d.end - d.start) > 120) return 0 } }
  return 1;
}
/* caixa onde um emissor contínuo solta partículas (null = não dá para saber: fica sempre ligado) */
function __ccEm(e) {
  if (!(e.frequency >= 0) || !e.emitting || e.follow || e.stopAfter > 0 || e.duration > 0 || e.deathCallback || e.emitCallback) return null;
  const R = p => { const v = p?.propertyValue; return typeof v === "number" ? [v, v] : v && typeof v.min === "number" && typeof v.max === "number" ? [v.min, v.max] : null }, X = R(e.ops?.x), Y = R(e.ops?.y); if (!X || !Y) return null;
  let a = Math.min(...X), b = Math.max(...X), c = Math.min(...Y), d = Math.max(...Y);
  for (const z of e.emitZones || []) { const s = z.source; if (typeof s?.x !== "number") return null; const w = s.width ?? s.radius, h = s.height ?? s.radius; if (typeof w !== "number") return null; const r = s.radius ? 1 : 0; a = Math.min(a, a + s.x - (r ? w : 0)); b = Math.max(b, b + s.x + w); c = Math.min(c, c + s.y - (r ? h : 0)); d = Math.max(d, d + s.y + h) }
  return [a, b, c, d];
}
function __camCull(S) {
  if (S.__ccOn) return; S.__ccOn = 1; __ccPatch(); const M = 260; let f = 99, px = 1e9, py = 1e9;
  const run = v => { const x0 = v.x - M, y0 = v.y - M, x1 = v.right + M, y1 = v.bottom + M;
    for (const o of S.children.list) { const t = o.type;
      if (t === "ParticleEmitter") { let b = null; if (o.scrollFactorX === 1 && o.scrollFactorY === 1) b = __ccEm(o); o.__culled = !!b && (o.x + b[0] > x1 + 160 || o.x + b[1] < x0 - 160 || o.y + b[2] > y1 + 160 || o.y + b[3] < y0 - 160); continue }
      if (t === "Container" && o.__bx) { const b = o.__bx, c = b[0] > x1 || b[2] < x0 || b[1] > y1 || b[3] < y0; if (c !== o.__culled) { o.__culled = c; for (const k of o.list) k.__culled = c } continue }   // sombra de sala secreta
      if (!__ccT.has(t) || o.scrollFactorX !== 1 || o.scrollFactorY !== 1 || o.parentContainer) continue;
      const w = Math.abs(o.displayWidth), h = Math.abs(o.displayHeight); if (w > 1600 || h > 1600) { o.__culled = !1; continue }
      const g = o.rotation ? Math.max(w, h) : 0, l = o.x - w * o.originX, tp = o.y - h * o.originY; o.__culled = l - g > x1 || l + w + g < x0 || tp - g > y1 || tp + h + g < y0 }
    for (const t of S.tweens.tweens || []) { let c = t.__cc; if (c === void 0 || c === -1) c = t.__cc = __ccTw(S, t); if (c !== 1 || !Array.isArray(t.targets)) continue; let off = !0; for (const o of t.targets) if (!o || !o.active || !o.__culled) { off = !1; break } t.__off = off } };
  const U = () => { const v = S.cameras?.main?.worldView; if (!v?.width) return; if (++f < 6 && Math.abs(v.x - px) + Math.abs(v.y - py) < 56) return; f = 0; px = v.x; py = v.y; run(v) }; S.events.on("postupdate", U);
  S.events.once("shutdown", () => { S.events.off("postupdate", U); S.__ccOn = 0; for (const o of S.children.list) o.__culled = !1 });
}
{ const P = () => { const sc = window.__DED_GAME?.scene?.scenes; if (!sc?.length) return !1;
    for (const s of sc) { const k = s.sys?.settings?.key; if (!["Hub", "Game"].includes(k) || s.__cPatched) continue; s.__cPatched = 1; const c0 = s.create;
      s.create = function () { const r = c0 ? c0.apply(this, arguments) : void 0; try { this.time.delayedCall(300, () => __camCull(this)) } catch (e) {} return r } }
    return !0 };
  const iv = setInterval(() => { P() && clearInterval(iv) }, 50); }

/* ══ p216.162: mapas das fases e camadas da cinemática só quando usados ═══════════════════════════════════════════
   O carregador de fundo (LazyMaps) baixava e mantinha na memória os mapas de TODAS as fases (~170 MB de textura) logo
   depois do menu — inclusive no Refúgio e em Valdrak, onde nenhum é usado. A fase já carrega os mapas dela ao entrar
   (com a barra "Carregando…"); agora o carregador de fundo fica parado e, ao entrar numa fase, no Refúgio ou em Valdrak,
   os mapas que não servem ali são soltos. As camadas da floresta da cinemática (cin-forest, 34 MB) só carregam nela. */
const __LZR = /^(vcb|dsb|bqb|rib|mtb|gsb|frb|frt|rfb|cab)-\d+-\d+$|^gsb-ext$/;
try { __LazyMaps.prototype.create = function () { window.__lazyDone = !0 } } catch (e) {}
const __GDEF = new Map(), __GRX = /^cin-forest-\d+$/;
{ const LP = j.Loader.LoaderPlugin.prototype, A3 = LP.addFile;
  LP.addFile = function (f) { if (__hBypass) return A3.call(this, f);
    const L = (Array.isArray(f) ? f : [f]).filter(x => { if (!x || x.type === "json" || !__GRX.test(x.key)) return !0; __GDEF.set(x.key, { type: x.type, url: x.url, cfg: x.config }); return !1 });
    return L.length ? A3.call(this, L) : void 0 } }
function __lzFreeFor(S, keep) { return __texFree(S, t => __LZR.test(t) && !(keep && keep.includes(t.split("-")[0]))) }
{ const P = () => { const sc = window.__DED_GAME?.scene?.scenes; if (!sc?.length) return !1;
    for (const s of sc) { const k = s.sys?.settings?.key; if (!["Hub", "Game", "Cutscene"].includes(k) || s.__gPatched) continue; s.__gPatched = 1; const p0 = s.preload;
      s.preload = function () { try {
          const D = this.scene?.settings?.data || {};
          if (k === "Hub") { __lzFreeFor(this, null); __texFree(this, t => __GRX.test(t)) }
          if (k === "Game") { const lv = D.levelId ?? D.restore?.campaign?.levelId, need = !D.endless && !D.isDorfCave && typeof __LZ_LV !== "undefined" && __LZ_LV[lv]; need && __lzFreeFor(this, need); __texFree(this, t => __GRX.test(t)) }
          if (k === "Cutscene") { __hBypass++; try { for (const [key, d] of __GDEF) this.textures.exists(key) || this.load.image(key, d.url) } finally { __hBypass-- } }
        } catch (e) { console.warn("[memória]", e) } return p0 ? p0.apply(this, arguments) : void 0 } }
    return !0 };
  const iv = setInterval(() => { P() && clearInterval(iv) }, 50); }

/* ══ p216.164: no Refúgio o herói usa as habilidades que ESCOLHEU ═══════════════════════════════════════════════════
   O treino do Refúgio pegava a lista padrão da classe (ex.: Druida com javali, lobisomem e águia mesmo sem ter
   escolhido a águia). Agora usa as equipadas: as da partida em andamento (as mesmas que o inventário mostra) ou, sem
   ela, as do save; só sem nenhum dos dois cai na lista padrão. */
try { Fl.prototype.__abil = function () {
  const cid = this.classDef?.id; let eq = null;
  try { const G = this.scene.get("Game"); if (G?.skillState?.equipped && G.classDef?.id === cid) eq = G.skillState.equipped } catch (e) {}
  if (!eq) try { const c = typeof __cData === "function" ? __cData(this) : null, p = c?.d?.player; if (p?.skills?.equipped && (!p.classId || p.classId === cid)) eq = p.skills.equipped } catch (e) {}
  if (!eq) try { const sl = this.game.registry.get("save:slot") || 1, e = typeof Nn === "function" ? Nn(sl) : null, p = e?.ok && e.data?.player; if (p?.skills?.equipped && (!p.classId || p.classId === cid)) eq = p.skills.equipped } catch (e) {}
  const ids = eq ? eq.filter(Boolean) : (this.classDef?.abilities || []);
  return ids.slice(0, 4).map(id => Ye[id]).filter(Boolean) } } catch (e) {}


/* ══ p216.205: herói SEMPRE no visual novo (nunca o boneco antigo de peças) ══════════════════════════════════════════
   O boneco de peças (pv-body/pv-head/pv-arm…) era o visual de antes das folhas mk4b. Ele aparecia quando a folha da
   classe não estava carregada naquela cena (o irmão do "Laço dos Irmãos": só a folha do herói em uso era carregada) ou
   quando a classe não tem folha (Assassino das Sombras e Bruxo, classes que saíram do jogo). Agora:
   · classe sem folha → usa o visual da classe mais próxima (Assassino → Ladina, Bruxo → Necromante);
   · folha ainda não carregada → o herói fica invisível só até a folha chegar (carrega na hora) e então entra no
     visual novo — o boneco antigo nunca é mostrado. */
const __HD_ALIAS = { SHADOW_ASSASSIN: "ROGUE", WARLOCK: "NECROMANCER" };
try { const Q0 = Qe;
  Qe = class extends Q0 {
    constructor(sc, def, opt) { const al = def && __HD_ALIAS[def.id]; super(sc, al && pe[al] ? pe[al] : def, opt); al && (this.__hdFrom = def.id);
      try { if (!this.mk2) this.__hdWait() } catch (e) { console.warn("[herói hd]", e) } }
    __hdWait() {
      const S = this.scene, cls = this.classDef.id.toLowerCase(), key = "mk4b-" + cls, C = this.container;
      if (!__HCLS.includes(cls)) return;
      C.setVisible(!1); this.__hdHidden = 1;
      const go = () => { if (!C.scene) return; try { this.__hdInit() } catch (e) { console.warn("[herói hd]", e) } };
      if (S.textures.exists(key) && S.cache.json.get(key + "-layout")) { __hAnims(S, [cls]); return go() }
      if (!__HDEF.has(key)) return;
      __heroNeed(S, [cls]); S.load.once("complete", go); S.load.isLoading() || S.load.start();
    }
    __hdInit() {
      const S = this.scene, l = "mk4b-" + this.classDef.id.toLowerCase(), lay = S.cache.json.get(l + "-layout");
      if (this.mk2 || !S.textures.exists(l) || !lay) return;
      this.mk2Key = l; this.animPrefix = l; this.mk2Layout = lay; this.mk2Scale = lay.scale ?? .8; this.bakedWeapon = !!lay.bakedWeapon;
      this.idleVarIn = 3 + Math.random() * 4; this.hurtAnimT = 0; this.guardStartT = 0; this.dashAnimT = 0;
      const u = 14 - ((lay.footY ?? lay.frameH - 1) - lay.frameH / 2) * this.mk2Scale;
      this.mk2 = S.add.sprite(0, u, l).setScale(this.mk2Scale); this.container.addAt(this.mk2, this.container.getIndex(this.legL));
      for (const p of [this.legL, this.legR, this.body, this.armBack, this.head, this.hair, this.armFront]) p.setVisible(!1);
      S.anims.exists(l + "-idle") && this.mk2.play(l + "-idle");
      try { this.setWeapon(this.weaponKey, null) } catch (e) {}
      try { S.playerVisual === this && S.inventory && this.refreshEquipment?.(S.inventory) } catch (e) {}
      this.container.setVisible(!0); this.__hdHidden = 0;
    }
  };
} catch (e) { console.warn("[herói hd]", e) }
/* classes que saíram do jogo não entram mais numa partida (save antigo ou link direto): viram a classe mais próxima */
{ const fix = d => { if (d && __HD_ALIAS[d.classId]) d.classId = __HD_ALIAS[d.classId]; return d };
  const P = () => { const sc = window.__DED_GAME?.scene?.scenes; if (!sc?.length) return !1;
    for (const s of sc) { const k = s.sys?.settings?.key; if (!["Hub", "Game", "Traversal", "Cutscene", "ArcticPrologue"].includes(k) || s.__aliasP) continue; s.__aliasP = 1; const i0 = s.init;
      s.init = function (d) { try { fix(d); fix(this.sys?.settings?.data); const r = this.registry; r && __HD_ALIAS[r.get("hub:classId")] && r.set("hub:classId", __HD_ALIAS[r.get("hub:classId")]) } catch (e) {} return i0 ? i0.apply(this, arguments) : void 0 } }
    return !0 };
  const iv = setInterval(() => { P() && clearInterval(iv) }, 50); }

/* ══ p216.230: só a armadura em uso fica na memória durante a fase ══════════════════════════════════════════════════
   Cada fase carregava, da classe do herói, as folhas de TODAS as camadas de armadura (t0–t4) e de todas as armaduras
   únicas (≈120 MB no Guerreiro, ≈145 MB no Druida), mas o herói usa uma por vez. Agora, 4 s depois de a fase abrir (e
   depois de cada troca de equipamento), as folhas da classe fora de uso saem da memória — ficam a folha-base, a camada 0
   (fonte das cores da forja), a cabeça descoberta (lendárias) e todas as da armadura atual (perfil, direções, golpes,
   pesca, brilho). As animações dessas folhas são guardadas; ao vestir uma armadura cuja folha saiu, só ela é recarregada
   (com as animações) e o visual troca quando chega. No cooperativo nada é liberado (dois heróis). */
const __HANI = new Map();   // textura liberada → animações dela (para recriar ao recarregar)
function __hFree(S) {
  try { if (!S?.sys?.isActive?.() || S.player2) return; const V = S.playerVisual; if (!V?.mk2 || !V.animPrefix || V.__hLoading) return;
    const cls = V.classDef?.id?.toLowerCase?.(); if (!__HCLS.includes(cls)) return;
    const cur = V.animPrefix.replace(/~.*$/, ""), keep = [cur, `mk4b-${cls}-t0`, `mk4b-${cls}-nh`];
    // p216.255: a folha de onde a atual é pintada (variante rara → armadura única; cor/lendária → camada) fica também,
    // senão a pintura das direções/golpes perdia a fonte; e a folha única da armadura vestida
    for (let q = cur.replace(/-[^-]+$/, ""); q.length > `mk4b-${cls}`.length; q = q.replace(/-[^-]+$/, "")) keep.push(q);
    try { const u = __uniSheet(S.inventory?.equipment, cls); u && keep.push(u) } catch (e) {}
    // p216.264: formas animais do Druida (urso, javali, lobisomem, tigre, pantera) ficam — liberadas, a Forma de Urso
    // caía no desenho do javali (a folha do urso não existia mais na hora de transformar)
    if (cls === "druid") keep.push("mk4b-druid-urso", "mk4b-druid-javali", "mk4b-druid-lobisomem", "mk4b-druid-tigre", "mk4b-druid-pantera");
    let n = 0;
    for (const k of __HDEF.keys()) { if (!k.startsWith(`mk4b-${cls}-`) || !S.textures.exists(k)) continue;
      if (k === `mk4b-${cls}` || keep.some(p => k === p || k.startsWith(p + "-"))) continue;
      if (S.children.list.some(o => o.texture?.key === k)) continue;   // nada na tela usando
      const sv = [];
      for (const a of S.anims.anims.getArray().slice()) if (a.frames?.[0]?.textureKey === k) {
        sv.push({ key: a.key, frames: a.frames.map(f => ({ key: k, frame: f.textureFrame })), frameRate: a.frameRate, repeat: a.repeat, yoyo: a.yoyo }); S.anims.remove(a.key) }
      __HANI.set(k, sv); S.textures.remove(k); n++ }
    n && console.log(`[memória] ${n} folhas de armadura fora de uso liberadas`) } catch (e) { console.warn("[memória]", e) } }
function __hReload(S, sheet, done) {   // recarrega só as folhas desta armadura (perfil, direções, golpes, pesca, brilho)
  const ks = [...__HDEF.keys()].filter(k => (k === sheet || k.startsWith(sheet + "-")) && !S.textures.exists(k)); if (!ks.length) return done();
  const L = S.load; __hBypass++;
  try { for (const k of ks) { const d = __HDEF.get(k); d.type === "spritesheet" ? L.spritesheet(k, d.url, d.cfg) : d.type === "image" && L.image(k, d.url) } } finally { __hBypass-- }
  L.once("complete", () => { for (const k of ks) for (const a of __HANI.get(k) || []) S.anims.exists(a.key) || S.anims.create(a);
    try { __hAnims(S, [sheet.split("-")[1]]) } catch (e) {} done() });
  L.isLoading() || L.start() }
window.__hFree = __hFree;
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { this.time.delayedCall(4000, () => __hFree(this)) } catch (e) {} return r } }
{ const K0 = Qe.prototype.setSkin; Qe.prototype.setSkin = function (i) {
    try { const S = this.scene; if (i?.sheet && !S.textures.exists(i.sheet) && __HDEF.has(i.sheet) && S?.sys?.settings?.key === "Game") {
        if (this.__hLoading === i.sheet) return; this.__hLoading = i.sheet;
        __hReload(S, i.sheet, () => { this.__hLoading = 0; try { this.container?.scene && K0.call(this, i) } catch (e) {} S.time.delayedCall(4000, () => __hFree(S)) });
        return } } catch (e) {}
    return K0.apply(this, arguments) } }
/* p216.255: armadura única vestida com a folha dela fora da memória (liberada 4 s depois de abrir a fase, ou ainda não
   carregada): o visual caía na cor da forja sobre o traje comum, e ficava assim. Agora a folha é recarregada e o visual
   troca quando ela chega. */
function __uniSheet(eq, cls) {
  const a = eq?.armor; if (!a) return null; let id = a.id;
  try { if (typeof __AV !== "undefined" && __AV[id]) id = __AV[id].base } catch (e) {}
  let n = /^armor_forge_([a-z]+)$/.exec(id)?.[1] ?? (id === "armor_templario" ? "templario" : null);
  if (cls === "warrior") { let c = 0; for (const o of Object.values(eq)) o?.setId === "DRAGON_HUNTER" && c++; if (c >= 5) n = "dh" }
  const k = n && `mk4b-${cls}-${n}`; return k && __HDEF.has(k) ? k : null }
{ const R1 = Qe.prototype.refreshEquipment; if (R1) Qe.prototype.refreshEquipment = function (inv) { const r = R1.apply(this, arguments);
    try { const S = this.scene, cls = this.classDef?.id?.toLowerCase?.(), k = __uniSheet(inv?.equipment, cls);
      if (k && !S.textures.exists(k) && this.__uniLd !== k && S.load) { this.__uniLd = k;
        __hReload(S, k, () => { this.__uniLd = 0; try { this.container?.scene && S.textures.exists(k) && this.refreshEquipment(S.inventory ?? inv) } catch (e) {} }) } } catch (e) {}
    return r } }
{ const R0 = Qe.prototype.refreshEquipment; if (R0) Qe.prototype.refreshEquipment = function () { const r = R0.apply(this, arguments);
    try { const S = this.scene; if (S?.sys?.settings?.key === "Game") { this.__hFT?.remove?.(); this.__hFT = S.time.delayedCall(4000, () => __hFree(S)) } } catch (e) {}
    return r } }
