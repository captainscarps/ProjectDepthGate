/* ══ O Rei que Abriu as Portas — arco do príncipe (Valdrak, trezentos anos atrás) ══════════════════
   Cena própria ("ValdrakAntiga"): o jogador controla Aelric jovem pela vila antiga (onde hoje fica o
   Refúgio). Ato I: tarefas na festa (moinho, riacho com pulo, o menino Tico) e a lei dos portões contada
   pelo velho Bram. Ato II: o cerco dos Corvos de Ferro — resgatar moradores até o poço e vencer o chefe.
   Ato III: os portões fechados, a corda, o juramento e a revelação (a vila é o Refúgio).
   Mapa: scripts/build_valdrak_map.py · sprites: scripts/build_valdrak_sprites.py · falas: scripts/valdrak_lines.json
   Entrada: window.__valdrakNow(classe, aoTerminar) · estado salvo em localStorage "depthgate:valdrak:<slot>". */
const __VL = /*__VLINES__*/null/*__VLINES_END__*/;
const __VP = "assets/pixel-art/valdrak/";
/* proporção: altura do corpo (px) de cada desenho e a altura que ele deve ter no mapa.
   O príncipe (adolescente) fica com ~67 px; adultos ~70; crianças ~50. */
const __VH = { adult: 70, kid: 50, prince: 67, king: 72 };
const __VBODY = { "vk-aelric-young-idle": 74, "vk-aelric-king-idle": 72, "peasant-1": 65, "peasant-2": 67, "peasant-3": 68, "peasant-4": 71, "elf-1": 67, "menino": 74, "vk-raider": 66, "vk-chief": 65 };
function __vScale(S, tex, kind = "adult") { const f = (S.cache.json.get("vk-vill") || {})[String(tex).replace(/^vkv-/, "")]; const bh = f?.bh || __VBODY[tex] || 67; return __VH[kind] / bh }
function __vT(a) { try { return __L3(a[0], a[1], a[2]) } catch (e) { return a[0] } }
function __vKey() { return "depthgate:valdrak:" + (window.__activeSlot || 1) }
function __vGet() { try { return JSON.parse(localStorage.getItem(__vKey()) || "{}") } catch (e) { return {} } }
function __vSet(o) { try { localStorage.setItem(__vKey(), JSON.stringify(Object.assign(__vGet(), o))) } catch (e) { } }
/* p216.157: recorte pela câmera — a vila tem ~730 peças (casas, cercas, árvores, luzes) e o Phaser desenha TODAS a cada
   quadro, mesmo fora da tela. A cada 4 quadros marca o que está longe da vista; o resto do jogo não muda (visible intacto). */
function __vCull(S) {
  if (S.__cullOn) return; S.__cullOn = 1; const cam = S.cameras.main, M = 220; let f = 0;
  const wr = o => { if (o.__cw) return; o.__cw = 1; const w0 = o.willRender; o.willRender = function (c) { return !this.__culled && w0.call(this, c) } };
  const run = () => { const v = cam.worldView, x0 = v.x - M, y0 = v.y - M, x1 = v.right + M, y1 = v.bottom + M;
    for (const o of S.children.list) { const t = o.type;
      if (t === "ParticleEmitter") { const far = o.x < x0 - 200 || o.x > x1 + 200 || o.y < y0 - 300 || o.y > y1 + 200; if (far !== !!o.__culled) { o.__culled = far; o.active = !far; o.setVisible(!far) } continue }   // fumaça/brasas longe: param de emitir e de desenhar
      if ((t !== "Image" && t !== "Sprite") || o.scrollFactorX !== 1 || o.parentContainer) continue; wr(o);
      const w = o.displayWidth, h = o.displayHeight, l = o.x - w * o.originX, tp = o.y - h * o.originY; o.__culled = l > x1 || l + w < x0 || tp > y1 || tp + h < y0 } };
  S.events.on("postupdate", S.__cullU = () => { (f++ & 3) || run() }); S.events.once("shutdown", () => { S.events.off("postupdate", S.__cullU); S.__cullOn = 0 }); S.events.once("sleep", () => {}); run();
}
/* p216.160: ao sair de Valdrak, devolve a memória das texturas dela (chão, peças, Rei, Guardiã e o príncipe: dezenas de MB
   decodificados). Celular com o navegador perto do limite de memória fica lento em tudo. As animações que usam essas
   texturas saem junto (na próxima visita tudo é carregado e criado de novo pelo preload/mkAnims). */
function __vFree(S) {
  try { const T = S.textures, A = S.anims, gone = new Set(T.getTextureKeys().filter(k => /^vk-/.test(k))   /* (os aldeões "vkv-" ficam: a taverna do Refúgio e o navio também usam) */);
    if (!gone.size) return;
    for (const a of [...(A.anims?.values?.() || [])]) if (a.frames?.some(f => gone.has(f.textureKey))) A.remove(a.key);
    for (const k of gone) T.remove(k);
  } catch (e) { console.warn("[valdrak] liberar texturas", e) }
}
window.__valdrakState = __vGet; window.__valdrakSet = __vSet;

const __vDv = (S, id, cb) => S.cls === "WARRIOR" ? S.say(id, cb) : cb();
class __ValdrakAntiga extends j.Scene {
  constructor() { super("ValdrakAntiga") }
  init(d) { this.__pause = 0; this.__stPrev = !0; this.cls = String(d?.classId || window.__heroCls || "WARRIOR").toUpperCase(); this.onDone = d?.onDone || null; this.startAct = d?.act || 1; this.mode = d?.mode || "prince";
    const r = Math.random(); this.weather = d?.weather || window.__vkWeather || (r < .5 ? "clear" : r < .75 ? "rain" : "snow");
    this.isNight = d?.night ?? window.__vkNight ?? (Math.random() < .3);
    if (this.mode === "mem1") { this.weather = "mist"; this.isNight = !1 }
    if (this.mode === "mem2") { this.weather = "clear"; this.isNight = !1 }
    if (this.mode === "mem3") { this.weather = "clear"; this.isNight = !0 }
    this.isKing = /^mem/.test(this.mode) }
  preload() {
    const L = this.load, P = __VP, ex = k => this.textures.exists(k);
    try { typeof __lzFreeFor === "function" && __lzFreeFor(this, null) } catch (e) {}   // p216.162: mapas das fases não servem aqui
    // p216.160: só o chão/peças que esta visita usa (antes carregava o chão normal + a camada de neve por cima: 2 imagens
    // de 3200×2240 = 55 MB de textura e o mapa inteiro pintado duas vezes). A neve agora é uma imagem só, já combinada.
    const snowV = this.weather === "snow" && this.mode !== "mem2" && this.mode !== "dream" && this.mode !== "final", vil = this.mode !== "mem2";
    if (vil && !snowV) { ex("vk-ground") || L.image("vk-ground", P + "map/ground.png"); ex("vk-props") || L.atlas("vk-props", P + "map/props.png", P + "map/props.json") }
    if (snowV) { ex("vk-props-snow") || L.atlas("vk-props-snow", P + "map/props-snow.png", P + "map/props.json"); ex("vk-gsnowf") || L.image("vk-gsnowf", P + "map/ground-snow-full.png") }
    this.cache.json.exists("vk-lights") || L.json("vk-lights", P + "map/lights.json");
    this.cache.json.exists("vk-map") || L.json("vk-map", P + "map/map.json");
    const sp = { "aelric-young": ["idle", "idle2", "walk", "run", "attack1", "attack2", "jump", "hurt", "dead"], "aelric-king": ["idle", "dialogue", "walk", "attack", "protection", "special"], "elyndra-queen": ["idle", "walk", "attack", "protection", "shield", "special", "dialogue"] };
    ex("vk-shade") || L.spritesheet("vk-shade", "assets/pixel-art/enemies/v2/enemy-necro-shade.png", { frameWidth: 128, frameHeight: 128 });   // p216.220: sombra nova
    if (this.mode === "mem2") { ex("vk-tground") || L.image("vk-tground", P + "map/temple-ground.png"); ex("vk-tprops") || L.atlas("vk-tprops", P + "map/temple-props.png", P + "map/temple-props.json"); this.cache.json.exists("vk-temple") || L.json("vk-temple", P + "map/temple.json") }
    // p216.147: o Rei e a Guardiã usam SÓ as folhas redesenhadas (story/rei-sp-*, story/guardia-sp-*). As versões novas
    // existem paradas e falando; andar/golpe/defesa usam essas mesmas poses até o PixelLab gerar as próprias (regra: nada
    // da arte antiga). O escudo da Elyndra é só o efeito mágico e continua.
    const NEW = { "aelric-king": { idle: "rei-sp-idle", dialogue: "rei-sp-talk", walk: "rei-sp-idle", attack: "rei-sp-talk", protection: "rei-sp-idle", special: "rei-sp-talk" },
      "elyndra-queen": { idle: "guardia-sp-idle", dialogue: "guardia-sp-talk", walk: "guardia-sp-idle", attack: "guardia-sp-talk", protection: "guardia-sp-idle", special: "guardia-sp-talk" } };
    for (const who in sp) for (const a of sp[who]) { const nf = NEW[who]?.[a]; ex(`vk-${who}-${a}`) || L.spritesheet(`vk-${who}-${a}`, nf ? `assets/pixel-art/story/${nf}.png` : `${P}${who}-${a}.png`, { frameWidth: 128, frameHeight: 128 }) }
    for (const t of ["e", "s", "n", "se", "ne"]) ex("vk-ay-w-" + t) || L.spritesheet("vk-ay-w-" + t, `${P}aelric-young-w-${t}.png`, { frameWidth: 128, frameHeight: 128 });   // p216.137: andar em todas as direções (PixelLab)
    for (const k of ["peasant-1", "peasant-2", "peasant-3", "peasant-4"]) ex(k) || L.spritesheet(k, `assets/pixel-art/npc/${k}.png`, { frameWidth: 128, frameHeight: 128 });
    ex("elf-1") || L.spritesheet("elf-1", "assets/pixel-art/npc/elf-1.png", { frameWidth: 128, frameHeight: 128 });
    ex("menino") || L.spritesheet("menino", "assets/pixel-art/npc/menino.png", { frameWidth: 64, frameHeight: 77 });
    const vq = m => { for (const k in m) { const f = m[k]; this.textures.exists("vkv-" + k) || L.spritesheet("vkv-" + k, P + "npc/" + k + ".png", { frameWidth: f.fw || 128, frameHeight: f.fh }) } };
    if (this.cache.json.exists("vk-vill")) vq(this.cache.json.get("vk-vill")); else { L.json("vk-vill", P + "npc/villagers.json"); L.once("filecomplete-json-vk-vill", (k, t, d) => vq(d)) }
    ex("vk-raider") || L.spritesheet("vk-raider", "assets/pixel-art/enemies/nf-pyro-ashblade.png", { frameWidth: 75, frameHeight: 98 });
    ex("vk-chief") || L.spritesheet("vk-chief", "assets/pixel-art/enemies/nf-pyro-cultist.png", { frameWidth: 85, frameHeight: 79 });
  }
  mkAnims() {
    const A = this.anims, mk = (k, t, fr, rep = -1, s = 0, e) => { if (A.exists(k) || !this.textures.exists(t)) return; const n = this.textures.get(t).frameTotal - 1; A.create({ key: k, frames: A.generateFrameNumbers(t, { start: s, end: e ?? n - 1 }), frameRate: fr, repeat: rep }) };
    for (const a of [["idle", 7], ["idle2", 7], ["walk", 12], ["run", 16], ["attack1", 14, 0], ["attack2", 14, 0], ["jump", 16, 0], ["hurt", 10, 0], ["dead", 8, 0]]) mk("vk-ay-" + a[0], "vk-aelric-young-" + a[0], a[1], a[2] ?? -1);
    for (const t of ["e", "s", "n", "se", "ne"]) { const T = "vk-ay-w-" + t; if (!this.textures.exists(T) || A.exists(T)) continue; const n = this.textures.get(T).frameTotal - 1; A.create({ key: T, frames: A.generateFrameNumbers(T, { start: 1, end: n - 1 }), frameRate: t === "e" ? 13 : 10, repeat: -1 }) }
    mk("vk-k-idle", "vk-aelric-king-idle", 7);
    // rei adulto (memórias): mesmas chaves do príncipe com o prefixo vk-ak-
    mk("vk-ak-idle", "vk-aelric-king-idle", 7); mk("vk-ak-idle2", "vk-aelric-king-dialogue", 7); mk("vk-ak-walk", "vk-aelric-king-walk", 8); mk("vk-ak-run", "vk-aelric-king-walk", 10);
    mk("vk-ak-attack1", "vk-aelric-king-attack", 14, 0); mk("vk-ak-attack2", "vk-aelric-king-attack", 16, 0); mk("vk-ak-jump", "vk-aelric-king-protection", 8, 0);
    mk("vk-ak-hurt", "vk-aelric-king-protection", 10, 0); mk("vk-ak-dead", "vk-aelric-king-protection", 6, 0); mk("vk-ak-special", "vk-aelric-king-special", 6, 0);
    mk("vk-q-idle", "vk-elyndra-queen-idle", 7); mk("vk-q-walk", "vk-elyndra-queen-walk", 8); mk("vk-q-atk", "vk-elyndra-queen-attack", 12, 0); mk("vk-q-prot", "vk-elyndra-queen-protection", 8, 0);
    mk("vk-q-shield", "vk-elyndra-queen-shield", 10, 0); mk("vk-q-talk", "vk-elyndra-queen-dialogue", 8);
    mk("vk-s-idle", "vk-shade", 8, -1, 8, 15); mk("vk-s-walk", "vk-shade", 10, -1, 0, 7); mk("vk-s-atk", "vk-shade", 13, 0, 16, 23); mk("vk-s-die", "vk-shade", 12, 0, 32, 39);
    mk("vk-mira-idle", "elf-1", 6, -1, 0, 5); mk("vk-mira-walk", "elf-1", 11, -1, 32, 43);
    mk("vk-p1-idle", "peasant-1", 6, -1, 16, 22); mk("vk-p2-idle", "peasant-2", 6, -1, 0, 6); mk("vk-p4-idle", "peasant-4", 6, -1, 0, 6); mk("vk-p3-idle", "peasant-3", 6, -1, 0, 6);
    mk("vk-tico-idle", "menino", 6, -1, 0, 5); mk("vk-tico-walk", "menino", 12, -1, 12, 23);
    const VM = this.cache.json.get("vk-vill") || {};
    for (const k in VM) { const f = VM[k], t = "vkv-" + k; mk("vkv-i-" + k, t, 6, -1, 0, f.idle - 1); mk("vkv-m-" + k, t, f.walk ? 11 : 6, -1, f.cols, f.cols + f.move - 1) }
    mk("vk-r-idle", "vk-raider", 8, -1, 0, 7); mk("vk-r-walk", "vk-raider", 10, -1, 8, 15); mk("vk-r-atk", "vk-raider", 14, 0, 23, 33); mk("vk-r-die", "vk-raider", 10, 0, 38, 47);
    mk("vk-c-idle", "vk-chief", 8, -1, 0, 7); mk("vk-c-walk", "vk-chief", 10, -1, 8, 23); mk("vk-c-atk", "vk-chief", 14, 0, 24, 38); mk("vk-c-die", "vk-chief", 10, 0, 39, 47);
  }
  create() {
    this.events.once("shutdown", () => { setTimeout(() => __vFree(this), 0);
      /* p216.164: rede de segurança — se ao sair da memória nenhuma cena de jogo voltar (tela parada no último quadro),
         acorda o Refúgio; sem Refúgio, vai ao menu */
      const g = this.game; setTimeout(() => { try { const on = g.scene.getScenes(!0).map(s => s.sys.settings.key).filter(k => !["LazyMaps", "HubUI", "UI"].includes(k)); if (on.length) return;
        const H = g.scene.getScene("Hub"); if (H && H.sys.isSleeping()) { H.scene.wake(); H.__busy = !1; H.cameras.main.resetFX?.(); H.cameras.main.fadeIn(400) } else if (H && H.sys.settings.status >= 1 && !H.sys.isActive()) g.scene.run("Hub"); else g.scene.start("MainMenu") } catch (e) { console.warn("[valdrak] volta", e) } }, 1500) });
    // p216.144: textos nítidos — a interface é ampliada (escala do jogo × zoom), então o texto nasce em alta resolução
    if (!this.__txtHi) { this.__txtHi = 1; const fac = this.add, t0 = fac.text.bind(fac), R = Math.max(1, Math.min(3, Math.ceil(typeof Pt !== "undefined" ? Pt : 2))); fac.text = (...a) => { const o = t0(...a); try { o.setResolution(R) } catch (e) {} return o } }
    if (this.mode === "dream") return this.dream();
    if (this.mode === "final") return this.finale();
    const S = this, TEMPLE = S.mode === "mem2", M = S.M = S.cache.json.get(TEMPLE ? "vk-temple" : "vk-map"), cam = S.cameras.main;
    S.mkAnims(); S.W = M.w; S.H = M.h; S.G = M.g; S.coll = M.coll.map(r => r.split("")); S.lt = __vT; S.AP = S.isKing ? "vk-ak-" : "vk-ay-";
    const snow = !TEMPLE && S.weather === "snow" && S.textures.exists("vk-props-snow") && S.textures.exists("vk-gsnowf"), PT = TEMPLE ? "vk-tprops" : snow ? "vk-props-snow" : "vk-props";
    S.add.image(0, 0, TEMPLE ? "vk-tground" : snow ? "vk-gsnowf" : "vk-ground").setOrigin(0).setDepth(-1e4);
    S.props = [];
    // p216.143: placas de loja soltas no meio da grama/caminho (sem parede onde pendurar) e a paliçada que subia colada
    // na casa à beira do rio não entram; prédios ganham colisão pela base inteira (antes era uma faixa fina: o herói e os
    // moradores entravam nas portas e paredes)
    const SKIP = new Set(["sign", "d9", "d12", "d15", "d16", "d17"]), FP = { house1: .44, house2: .44, house3: .40, house4: .40, tavern: .42, farmhouse: .42, barn: .5, hayshed: .5, coop: .5, windmill: .34, well: .42, tent1: .3, tent2: .3, tent3: .3, tent4: .3, cart: .45, cart2: .45, anvil: .5, "tav-barrels": .5, "tav-table": .5 };
    for (const [k, x, y, f] of M.props) {
      if (!TEMPLE && (SKIP.has(k) || (/^fence(9|10|11)$/.test(k) && x > 2400 && y < 1580))) continue;
      const im = S.add.image(x, y, PT, k).setOrigin(.5, 1).setDepth(y); f && im.setFlipX(!0); S.props.push(im); if (k === "windmill") S.mill = im;
      // p216.146: casas, taberna, celeiro e tendas bloqueiam também a faixa de trás (antes dava para andar "atrás" da casa e o
      // personagem sumia ou aparecia em cima do telhado); moinho até o meio da torre
      if (!TEMPLE && FP[k]) { const tall = /^(house|tavern|farmhouse|barn|hayshed|coop|tent)/.test(k), w = im.width * (k === "windmill" ? .6 : k === "well" ? .8 : tall ? .86 : .9), h = Math.max(18, im.height * (tall ? .84 : k === "windmill" ? .55 : FP[k])); S.block(x - w / 2, y - h, x + w / 2, y - 4) }
    }
    // p216.164: paredes invisíveis — a grade de colisão veio do mapa com TODAS as peças, mas algumas não são desenhadas
    // (placas soltas, cercas e enfeites tirados): o chão ficava bloqueado sem nada ali. Cada célula bloqueada que não
    // fica embaixo de nenhuma peça desenhada (nem muralha/bordas do mapa) volta a ser livre.
    if (!TEMPLE) { const G = S.G, cov = S.coll.map(r => new Uint8Array(r.length)), wallR = Math.ceil((M.wallH || 192) / G);
      for (const im of S.props) { const w = im.displayWidth, h = im.displayHeight, x0 = Math.floor((im.x - w / 2) / G), x1 = Math.floor((im.x + w / 2) / G), y0 = Math.floor((im.y - h) / G), y1 = Math.floor(im.y / G);
        for (let r = Math.max(0, y0); r <= y1 && r < cov.length; r++) for (let c = Math.max(0, x0); c <= x1 && c < cov[r].length; c++) cov[r][c] = 1 }
      let n = 0; for (let r = wallR; r < S.coll.length - 2; r++) { const R = S.coll[r]; for (let c = 3; c < R.length - 3; c++) if (R[c] === "1" && !cov[r][c]) { R[c] = "0"; n++ } }
      S.__freed = n }
    if (S.mill) { S.sails = S.add.image(S.mill.x + 2, S.mill.y - S.mill.height + 78, PT, "sails").setDepth(S.mill.y + 1); S.tweens.add({ targets: S.sails, angle: 360, duration: 9000, repeat: -1 }) }
    // pedras do riacho e tábuas quebradas
    S.stones = TEMPLE ? [] : (M.stones || []).map(([x, y]) => S.add.image(x, y + 8, PT, "stone").setDepth(y - 30).setScale(1.5));
    // personagens
    const sp = M.spots;
    const HT = S.isKing ? "vk-aelric-king-idle" : "vk-aelric-young-idle";
    S.hero = S.add.sprite(sp.start[0], sp.start[1], HT, 0).setOrigin(.5, .99).setScale(__vScale(S, HT, S.isKing ? "king" : "prince"));
    S.hero.play(S.AP + "idle"); S.hShadow = S.add.ellipse(0, 0, 34, 10, 0, .3);
    S.hp = 6; S.maxHp = 6; S.face = 1; S.inv = 0; S.jumpT = 0; S.atkT = 0; S.lastSafe = [sp.start[0], sp.start[1]];
    S.npcs = {};
    const npc = (id, tex, anim, x, y, sc = .7, flip = !1) => { const s = S.add.sprite(x, y, tex, 0).setOrigin(.5, .99).setScale(__vScale(S, tex, tex === "menino" ? "kid" : "adult")).setFlipX(flip); S.anims.exists(anim) && s.play(anim); s.idA = anim; S.npcs[id] = s; return s };
    if (S.mode === "prince") {
    npc("mira", "elf-1", "vk-mira-idle", sp.mira[0], sp.mira[1], .68, !0);
    npc("baker", "vkv-camp-moca-1", "vkv-i-camp-moca-1", sp.baker[0], sp.baker[1], .68);   // p216.143: camponesa da cesta (a garçonete da taberna não sai na rua)
    npc("smith", "peasant-1", "vk-p1-idle", sp.smith[0], sp.smith[1] - 40, .7, !0);   // o ferreiro na bigorna (sprite com a bigorna desenhada)
    npc("mom", "vkv-camp-moca-2", "vkv-i-camp-moca-2", sp.ticoMom[0], sp.ticoMom[1], .64);
    npc("tico", "menino", "vk-tico-idle", sp.tico[0], sp.tico[1], .62);
    npc("bram", "vkv-bram", "vkv-i-bram", sp.bram[0] + 60, sp.bram[1] + 40, .7, !0);
    }
    S.enemies = []; S.followers = [];
    S.mode === "prince" && !(S.startAct >= 2) && S.festa();   // antes dos moradores: a fogueira já bloqueia o lugar dela
    S.mode === "prince" && S.spawnVillagers();
    // câmera e camadas de luz
    cam.setBounds(0, 0, S.W, S.H); cam.startFollow(S.hero, !0, .12, .12); cam.setZoom(Math.max(.8, cam.width / 1150)); cam.setBackgroundColor(0x1a2a14);
    __vCull(S);   // p216.157: só desenha o que está perto da câmera (eram ~800 peças desenhadas a cada quadro)
    S.night = S.add.rectangle(0, 0, S.W * 2, S.H * 2, 0x0a0a28, 0).setOrigin(0).setDepth(9e3);
    S.fireL = S.add.layer().setDepth(9001);
    // HUD (câmera fixa)
    S.ui = S.add.container(0, 0).setScrollFactor(0).setDepth(2e4);
    S.uiScale();
    // p216.143: objetivo no padrão do jogo — placa no alto, centralizada, com a lista do que falta e o marcador no mapa
    S.objBg = S.add.graphics(); S.objT = S.add.text(S.LW / 2, 9, "", { fontFamily: "Georgia, 'Times New Roman', serif", fontStyle: "bold", fontSize: "13px", color: "#f2d9a0", stroke: "#100806", strokeThickness: 3, align: "center", lineSpacing: 3 }).setOrigin(.5, 0);
    S.hpT = S.add.text(10, 8, "", { fontFamily: "Georgia, serif", fontSize: "15px", color: "#e05050", stroke: "#100806", strokeThickness: 3 });
    S.hint = S.add.text(S.LW / 2, S.LH - 6, "", { fontFamily: "Georgia, 'Times New Roman', serif", fontStyle: "bold", fontSize: "12px", color: "#ece2cc", stroke: "#100806", strokeThickness: 4 }).setOrigin(.5, 1);
    S.prompt = S.add.text(0, 0, "", { fontFamily: "Georgia, serif", fontStyle: "bold", fontSize: "21px", color: "#fff3c8", stroke: "#100806", strokeThickness: 5 }).setOrigin(.5, 1).setDepth(19000);
    S.objArrow = S.add.text(0, 0, "➤", { fontFamily: "Georgia, serif", fontSize: "16px", color: "#ffd24a", stroke: "#100806", strokeThickness: 3 }).setOrigin(.5).setVisible(!1);
    S.objMark = S.add.text(0, 0, "!", { fontFamily: "Georgia, serif", fontStyle: "bold", fontSize: "20px", color: "#ffd24a", stroke: "#100806", strokeThickness: 4 }).setOrigin(.5, 1).setDepth(19001).setVisible(!1);
    S.tweens.add({ targets: S.objMark, scale: { from: .9, to: 1.15 }, duration: 520, yoyo: !0, repeat: -1 });
    S.objD = S.add.text(0, 0, "", { fontFamily: "Georgia, 'Times New Roman', serif", fontStyle: "bold", fontSize: "11px", color: "#ffe9a8", stroke: "#100806", strokeThickness: 3 }).setOrigin(.5).setVisible(!1);
    S.areaT = S.add.text(S.LW / 2, 74, "", { fontFamily: "Georgia, 'Times New Roman', serif", fontStyle: "bold italic", fontSize: "16px", color: "#f7e6b8", stroke: "#100806", strokeThickness: 4 }).setOrigin(.5).setAlpha(0);
    S.tagT = S.add.text(0, 0, "", { fontFamily: "Georgia, 'Times New Roman', serif", fontStyle: "bold", fontSize: "17px", color: "#f2d9a0", stroke: "#100806", strokeThickness: 5, align: "center" }).setOrigin(.5, 1).setDepth(19000);
    S.ui.add([S.objBg, S.objT, S.hpT, S.hint, S.objArrow, S.objD, S.areaT]);
    S.setupWeather(); S.isNight && S.setNight(!0);
    S.setupInput(); S.setupTouch();
    S.dlgBox(); S.state = {}; S.busy = !1;
    S.game.audioEngine?.music?.("hub-theme"); S.game.audioEngine?.startAmbience?.(S.mode === "prince" && !(S.startAct >= 2) ? "festa" : "hub");
    S.events.once("shutdown", () => { try { window.__dubStop?.() } catch (e) { } });
    S.cameras.main.fadeIn(900, 0, 0, 0);
    if (S.isKing) { S.startMemory(); return }
    if (S.startAct >= 2) S.toAct2(!0); else S.time.delayedCall(400, () => S.opening(() => S.titleCard(__vT(__VL.ui.title), __vT(__VL.ui.subtitle), () => S.titleCard(__vT(__VL.ui.act1), "", () => S.say("a1_intro", () => { S.state.a1 = 1; S.setObj("o_mill"); S.hint.setText(S.keysHint()); S.time.delayedCall(9000, () => S.hint.setText("")) })))));
  }
  // sonho no Refúgio: tela escura, a voz do Rei, o fragmento da coroa
  dream() {
    const S = this, cam = S.cameras.main; cam.setBackgroundColor(0x05050a); cam.fadeIn(1200);
    S.ui = S.add.container(0, 0).setScrollFactor(0).setDepth(2e4); S.uiScale(); S.k = null;
    const mist = []; for (let i = 0; i < 14; i++) { const m = S.add.image(Math.random() * cam.width, Math.random() * cam.height, "light").setTint(0x8aa0c8).setAlpha(.08).setScale(2 + Math.random() * 2).setBlendMode(j.BlendModes.ADD); S.tweens.add({ targets: m, x: "+=" + (60 + Math.random() * 80), alpha: { from: .04, to: .12 }, duration: 5000 + Math.random() * 4000, yoyo: !0, repeat: -1 }); mist.push(m) }
    S.setupInput(); S.dlgBox(); S.busy = !0; S.state = {};
    S.time.delayedCall(1300, () => {
      const lines = __VL.scenes.dream, kingL = lines.filter(l => l[0] === "king"), heroL = lines.filter(l => l[0] === "hero");
      __VL.scenes.__d1 = kingL; __VL.scenes.__d2 = heroL;
      S.say("__d1", () => {
        cam.flash(600, 255, 230, 160);
        const fr = S.add.image(cam.width / 2, cam.height * .42, "light").setTint(0xffd27a).setBlendMode(j.BlendModes.ADD).setScale(.6);
        const pc = S.add.star(cam.width / 2, cam.height * .42, 5, 8, 18, 0xe8c060).setStrokeStyle(2, 0x7a5a20);
        S.tweens.add({ targets: [fr, pc], scale: "*=1.15", duration: 700, yoyo: !0, repeat: -1 }); S.tweens.add({ targets: pc, angle: 360, duration: 6000, repeat: -1 });
        S.time.delayedCall(900, () => S.say("__d2", () => __vDv(S, "dv_dream", () => { __vSet({ dream: 1 }); S.time.delayedCall(400, () => { cam.fadeOut(900); S.time.delayedCall(950, () => { const cb = S.onDone; S.scene.stop(); cb?.() }) }) })));
      });
    });
  }
  // ── entrada ────────────────────────────────────────────────────────────────────────────────────
  setupInput() {
    const K = this.input.keyboard, k = s => K.addKey(s);
    this.k = { up: k("W"), dn: k("S"), lf: k("A"), rt: k("D"), u2: k("UP"), d2: k("DOWN"), l2: k("LEFT"), r2: k("RIGHT"), run: k("SHIFT"), jump: k("SPACE"), j2: k("K"), atk: k("J"), a2: k("Z"), use: k("E"), u3: k("ENTER") };
    this.input.keyboard?.on("keydown", e => { this.__dev = "keyboard"; if ((e.code === "Escape" || e.code === "KeyP") && !this.__pause) this.pauseMenu() });
    this.input.on("pointerdown", p => { if (p.wasTouch) { this.__dev = "touch"; return } this.__dev = "keyboard"; if (this.dlg.vis) this.dlgNext(); else if (p.leftButtonDown() && !this.__tOn) this.attack() });
    this.input.gamepad && (this.input.gamepad.once("connected", () => { }));
    this.prevPad = {};
  }
  /* p216.159: controles de toque no MESMO padrão do resto do jogo — o joystick e os botões redondos com a moldura
     dourada (classes do jogo Ud/ne, skins ui2), tamanho/opacidade/canhoto das Configurações, mesmo lugar na tela. */
  setupTouch() {
    const S = this, touch = (S.sys.game.device.input.touch);
    if (!touch) return;
    const LW = S.LW, LH = S.LH; S.tBtns = [];
    let set = {}; try { set = Kt() || {} } catch (e) {}
    const k = (typeof Gd !== "undefined" && Gd[set.touchSize || "medium"]) || 1, op = set.touchOpacity ?? .6, lefty = set.leftyMode === !0;
    let ins = { top: 0, right: 0, bottom: 0, left: 0 }; try { ins = Pa(S) } catch (e) {}
    const act = { ATTACK: () => S.attack(), JUMP: () => S.jump(), INTERACT: () => S.use(), PAUSE: () => S.pauseMenu() };
    const mgr = { device: "touch", touch: { held: new Set(), axis: { x: 0, y: 0 } }, markTouchConsumed() { S.__tHit = S.time.now }, setDevice() {},
      touchPress(a) { S.__tHit = S.time.now; if (S.__pause) return; if (S.dlg.vis && a !== "PAUSE") { S.dlgNext(); return } act[a]?.() } };
    const adopt = o => { for (const q of o.parts) { if (!q) continue; S.ui.add(q); S.tBtns.push(q); q.setAlpha && q !== o.zone && q.setAlpha(op) } return o };
    const sx = f => lefty ? LW - f - ins.right : f + ins.left, ex = f => lefty ? f + ins.left : LW - f - ins.right, pm = lefty ? -1 : 1;
    // joystick (lado esquerdo inteiro, aparece onde o dedo toca)
    S.joyO = adopt(new Ud(S, mgr, { x: sx(84 * k), y: LH - 84 * k - ins.bottom, radius: 42 * k, side: lefty ? "right" : "left", deadZone: set.touchDeadZone ?? .16,
      onMove: v => { S.joy.dx = v.x; S.joy.dy = v.y }, onRelease: () => { S.joy.dx = S.joy.dy = 0 } }));
    S.joyO.zone.setSize(LW / 2, LH); S.joyO.zone.setPosition(lefty ? LW / 2 : 0, 0); S.joyO.zone.input && S.joyO.zone.input.hitArea.setSize(LW / 2, LH);
    S.joy = { base: S.joyO.base, knob: S.joyO.thumb, dx: 0, dy: 0 };
    const h = ex(104 * k), u = LH - 85 * k - ins.bottom;
    const B = (o, x, y, r) => { const b = adopt(new ne(S, mgr, o)); b.setRadius(r * k); b.setPosition(x, y); return b };
    S.tAtk = B({ x: 0, y: 0, r: 24, icon: "icon-touch-attack", action: "ATTACK", color: 1123599, ring: 5221971, sublabel: __L3("ATAQUE", "ATTACK", "ATAQUE") }, h + pm * 20 * k, u + 8 * k, 28);
    S.tJmp = B({ x: 0, y: 0, r: 22, icon: "icon-touch-dash", action: "JUMP", color: 2756365, ring: 14172224, sublabel: __L3("PULAR", "JUMP", "SALTAR") }, h - pm * 48 * k, u + 44 * k, 22);
    S.tUse = B({ x: 0, y: 0, r: 20, label: "!", action: "INTERACT", color: 1985070, ring: 5221971, sublabel: __L3("USAR", "USE", "USAR") }, h - pm * 56 * k, u - 30 * k, 22);
    S.tPauseO = adopt(new La(S, mgr, { x: LW / 2, y: LH - 16 - ins.bottom, label: "▌▌ " + __L3("PAUSA", "PAUSE", "PAUSA"), action: "PAUSE" }));
    S.tPause = S.tPauseO.text; S.hint?.setY(LH - 32 - ins.bottom);   // a dica sobe para não ficar embaixo do botão de pausa
    // o toque é resolvido aqui, em coordenadas da interface (a câmera desta cena tem zoom e o teste de clique do Phaser
    // erra dentro do contêiner da interface): botão → ação; metade esquerda → joystick; durante a fala → avança
    const btns = [S.tAtk, S.tJmp, S.tUse]; btns.forEach(b => b.circle.removeInteractive()); S.joyO.zone.removeInteractive(); S.tPause.removeInteractive();
    S.input.on("pointerdown", p => {
      if (S.__pause) return; if (S.dlg.vis) { S.__tDlgHid === !0 && S.dlgNext(); return } if (!S.__tVis) return;
      const x = p.x / S.PTs, y = p.y / S.PTs;
      const T = S.tPause, hw = T.displayWidth / 2 + 8, hh = T.displayHeight / 2 + 8; if (Math.abs(x - T.x) < hw && Math.abs(y - T.y) < hh) { S.pauseMenu(); return }
      for (const b of btns) if (Math.hypot(x - b.circle.x, y - b.circle.y) < b.r * 1.3) { b.pointerId = p.id; b.circle.setFillStyle(b.ringColor, .5); mgr.touchPress(b.action); return }
      const J = S.joyO; if (J.pointerId == null && (lefty ? x > LW / 2 : x < LW / 2)) { J.pointerId = p.id; J.base.setPosition(x, y); J.thumb.setPosition(x, y) }
    });
    S.events.on("update", () => { try { __joySync(S.joyO) } catch (e) {} });
    S.touchOn = !0;
  }
  padState() {
    // controle lido direto do navegador (o plugin de controle do Phaser não está ligado no jogo)
    let g = null; try { g = Array.from(navigator.getGamepads?.() || []).find(p => p && p.connected) } catch (e) {} if (!g) return null;
    const b = i => !!(g.buttons[i]?.pressed || (g.buttons[i]?.value ?? 0) > .5), ax = g.axes[0] ?? 0, ay = g.axes[1] ?? 0;
    return { x: Math.abs(ax) > .25 ? ax : (b(14) ? -1 : b(15) ? 1 : 0), y: Math.abs(ay) > .25 ? ay : (b(12) ? -1 : b(13) ? 1 : 0), a: b(0), b: b(1), x2: b(2), run: b(5) || b(7), st: b(9) };
  }
  // ── diálogo ────────────────────────────────────────────────────────────────────────────────────
  dlgBox() {
    // p216.143: mesma janela de fala do resto do jogo (Refúgio/taverna): moldura ui2-win, retrato à esquerda saindo da
    // janela, nome dourado, texto em Georgia e o ▼ piscando — em pixels lógicos (escala da interface do jogo)
    const S = this, LW = S.LW, LH = S.LH, px = 16, py = LH - 92, pw = LW - 32, ph = 82, F = "Georgia, 'Times New Roman', serif";
    const c = S.add.container(0, 0).setVisible(!1);
    const dim = S.add.rectangle(LW / 2, LH / 2, LW * 1.3, LH * 1.3, 0, .25);
    let bg; if (S.textures.exists("ui2-win")) bg = S.add.image(px - 4, py - 4, "ui2-win").setOrigin(0).setDisplaySize(pw + 8, ph + 8);
    else { bg = S.add.graphics(); bg.fillStyle(0x141113, .95).fillRoundedRect(px, py, pw, ph, 8).lineStyle(1, 0x8a2420, .9).strokeRoundedRect(px, py, pw, ph, 8) }
    const gl = S.add.image(px + 52, py - 6, "light").setBlendMode(j.BlendModes.ADD).setScale(.55).setAlpha(.3).setTint(0xffd580);
    const por = S.add.sprite(px + 56, py + ph - 3, "__DEFAULT").setOrigin(.5, 1);
    const nm = S.add.text(px + 118, py + 8, "", { fontFamily: F, fontStyle: "bold", fontSize: "14px", color: "#f2d9a0", stroke: "#120a08", strokeThickness: 3 });
    const tx = S.add.text(px + 118, py + 27, "", { fontFamily: F, fontSize: "13px", color: "#f4ecda", lineSpacing: 3, wordWrap: { width: pw - 134 }, stroke: "#0a0806", strokeThickness: 2 });
    const hint = S.add.text(px + pw - 10, py + ph - 8, "▼", { fontFamily: F, fontSize: "10px", color: "#c9a24a" }).setOrigin(1, 1);
    S.tweens.add({ targets: hint, alpha: .25, duration: 500, yoyo: !0, repeat: -1 });
    c.add([dim, bg, gl, por, nm, tx, hint]); S.ui.add(c);
    S.dlg = { c, por, nm, tx, vis: !1, list: null, i: 0, full: "", shown: 0 };
  }
  speaker(who) {
    const sp = __VL.speakers[who] || {}, S = this;
    if (who === "hero") { const nm = (typeof __HN !== "undefined" && __HN[S.cls]) || S.cls; return { name: String(nm).toUpperCase(), por: "hero-" + S.cls.toLowerCase() + "-p-talk", tex: this.textures.exists("mk4b-" + S.cls.toLowerCase()) ? "mk4b-" + S.cls.toLowerCase() : "__DEFAULT", sc: .9, cls: S.cls } }
    if (who === "narr") return { name: sp.name ? __vT(sp.name) : "AELRIC", por: "rei-p-talk", tex: "vk-aelric-king-idle", sc: .95 };
    if (who === "elyndra") return { name: sp.name ? __vT(sp.name) : "ELYNDRA", por: "guardia-p-talk", tex: "vk-elyndra-queen-idle", sc: .95 };
    const T = { aelric: ["vk-aelric-young-idle", .95], narr: ["vk-aelric-king-idle", .95], king: ["vk-aelric-king-idle", .95], mira: ["elf-1", .9], baker: ["vkv-camp-moca-1", .85], mom: ["vkv-camp-moca-2", .85], smith: ["peasant-1", .85], tico: ["menino", 1.1], bram: ["vkv-bram", .85], villager: ["vkv-camp-lavrador-1", .85], farmer: ["vkv-camp-lavrador-0", .85], council: ["vkv-camp-lavrador-2", .85], chief: ["vk-chief", 1.1], halvard: ["vk-aelric-king-idle", .95] }[who] || ["__DEFAULT", 1];
    return { name: sp.name ? __vT(sp.name) : who, tex: T[0], sc: T[1], dark: who === "halvard" || who === "king" };
  }
  say(scene, done) {
    const list = (__VL.scenes[scene] || []).map(([who, pt, en, es]) => ({ who, text: __vT([pt, en, es]) }));
    if (!list.length) { done?.(); return }
    const S = this; S.busy = !0; S.dlg.list = list; S.dlg.i = -1; S.dlg.done = done; S.dlg.vis = !0; S.dlg.c.setVisible(!0);
    try { window.__dubPrefetch?.(list.map(e => e.text)) } catch (e) { }
    S.dlgNext();
  }
  dlgNext() {
    const S = this, D = S.dlg;
    if (D.shown < D.full.length && D.i >= 0) { D.shown = D.full.length; D.tx.setText(D.full); return }
    D.i++;
    if (D.i >= D.list.length) { D.vis = !1; D.c.setVisible(!1); S.busy = !1; try { window.__dubStop?.() } catch (e) { } const d = D.done; D.done = null; D.full = ""; d?.(); return }
    const e = D.list[D.i], sp = S.speaker(e.who);
    D.nm.setText(sp.name);
    // retrato desenhado (herói da classe, Guardiã) quando existe; senão o próprio personagem, em pé, saindo da janela
    const pk = sp.por && S.textures.exists(sp.por) ? sp.por : null;
    if (pk) D.por.setTexture(pk).setOrigin(0, 1).setPosition(24, S.LH - 12).setScale(.78);
    else D.por.setTexture(sp.tex, 0).setOrigin(.5, .99).setPosition(72, S.LH - 13).setScale(sp.sc * .95);
    D.por.setVisible(sp.tex !== "__DEFAULT" || !!pk); sp.dark ? D.por.setTint(0x101018) : D.por.clearTint();
    window.__currentSpeaker = sp.cls || null;
    D.full = e.text; D.shown = 0; D.tx.setText("");
    try { window.__dub?.(e.text) } catch (er) { }
  }
  titleCard(a, b, done) {
    const S = this, cam = S.cameras.main;
    const LW = S.LW || cam.width, LH = S.LH || cam.height;
    const t1 = S.add.text(LW / 2, LH * .38, a, { fontFamily: "Georgia, 'Times New Roman', serif", fontStyle: "bold", fontSize: "26px", color: "#f2d9a0", stroke: "#100806", strokeThickness: 5 }).setOrigin(.5).setAlpha(0);
    const t2 = S.add.text(LW / 2, LH * .38 + 28, b, { fontFamily: "Georgia, 'Times New Roman', serif", fontStyle: "italic", fontSize: "14px", color: "#ece2cc", stroke: "#100806", strokeThickness: 3 }).setOrigin(.5).setAlpha(0);
    S.ui.add([t1, t2]); S.busy = !0;
    S.tweens.add({ targets: [t1, t2], alpha: 1, duration: 700, hold: 1600, yoyo: !0, onComplete: () => { t1.destroy(); t2.destroy(); S.busy = !1; done?.() } });
  }
  uiScale() { const S = this, cam = S.cameras.main, PT = typeof Pt !== "undefined" ? Pt : 2, z = cam.zoom; S.PTs = PT; S.LW = cam.width / PT; S.LH = cam.height / PT;
    S.uz = PT / z; S.uox = cam.width / 2 * (1 - 1 / z); S.uoy = cam.height / 2 * (1 - 1 / z); S.ui.setScale(S.uz).setPosition(S.uox, S.uoy) }
  setObj(k, extra = "") { this.objK = k; this.objX = extra; this.drawObj() }
  /* placa do objetivo: título + o que falta (no "ajude os moradores" mostra cada tarefa com ✓) */
  drawObj() {
    const S = this, k = S.objK; if (!S.objT) return;
    let t = k ? "◆ " + __vT(__VL.ui[k]) + (S.objX || "") : "";
    const st = S.state || {}, T = st.tasks || {}, L3 = (a, b, c) => { try { return __L3(a, b, c) } catch (e) { return a } };
    if (k && st.a1 === 2 && /^o_(square|bridge|tico)$/.test(k)) t = "◆ " + __vT(__VL.ui.o_square) + "\n" + [
      (T.bridge ? "✓ " : "· ") + L3("Ferreiro do outro lado do riacho", "The blacksmith across the stream", "El herrero al otro lado del arroyo"),
      (T.ticoDone ? "✓ " : "· ") + L3("Mãe do Tico, perto da praça", "Tico's mother, near the square", "La madre de Tico, cerca de la plaza"),
      (T.baker ? "✓ " : "· ") + L3("Padeira na barraca (opcional)", "Baker at her stall (optional)", "Panadera en su puesto (opcional)")].join("\n");
    const DET = { o_mill: L3("A trava fica na base do moinho, ao norte da praça", "The lock is at the base of the windmill, north of the square", "La traba está en la base del molino, al norte de la plaza"),
      o_tavern: L3("Bram, o taberneiro, chamou você — a taberna fica a leste", "Bram the innkeeper sent for you — the tavern is to the east", "Bram, el tabernero, te llamó — la taberna está al este"),
      o_rescue: L3("Vá até os moradores presos e guie todos até o poço", "Reach the trapped villagers and lead them to the well", "Llega a los aldeanos atrapados y guíalos al pozo"),
      o_chief: L3("Derrote o chefe dos Corvos antes que ele queime a vila", "Defeat the Crow chief before he burns the village", "Derrota al jefe de los Cuervos antes de que queme la aldea"),
      o_well: L3("Junte todos no poço da vila", "Gather everyone at the village well", "Reúne a todos en el pozo de la aldea"),
      o_mirror: L3("Gire cada espelho até a luz seguir de um para o outro", "Turn each mirror until the light passes from one to the next", "Gira cada espejo hasta que la luz pase de uno al otro"),
      o_pray: L3("A luz chegou — vá até o altar", "The light has arrived — go to the altar", "La luz llegó — ve al altar"),
      o_defend: L3("Derrote as sombras; Elyndra luta ao seu lado", "Defeat the shades; Elyndra fights at your side", "Derrota a las sombras; Elyndra lucha a tu lado"),
      o_gate: L3("O portão fica ao norte, na muralha", "The gate is to the north, in the wall", "La puerta está al norte, en la muralla"), o_gates2: L3("O portão fica ao norte, na muralha", "The gate is to the north, in the wall", "La puerta está al norte, en la muralla") };
    k && DET[k] && !t.includes("\n") && (t += "\n" + DET[k]);
    S.objT.setText(t); S.objBg.clear();
    if (t) { const w = S.objT.width + 22, h = S.objT.height + 10; S.objBg.fillStyle(0x140d0a, .82).fillRoundedRect(S.LW / 2 - w / 2, 4, w, h, 6).lineStyle(1, 0xc9a24a, .85).strokeRoundedRect(S.LW / 2 - w / 2, 4, w, h, 6) }
  }
  /* onde fica o objetivo agora (ponto no mapa) — vira o "!" que pula em cima e a seta na borda da tela */
  objTarget() {
    const S = this, st = S.state || {}, sp = S.M?.spots || {}, N = S.npcs || {}, T = st.tasks || {}, H = S.hero, near = a => a.filter(Boolean).sort((p, q) => Math.hypot(p[0] - H.x, p[1] - H.y) - Math.hypot(q[0] - H.x, q[1] - H.y))[0];
    switch (S.objK) {
      case "o_mill": return sp.millLever;
      case "o_square": case "o_bridge": case "o_tico":
        return near([!T.bridge && (T.smithTalk ? N.smith && [N.smith.x, N.smith.y] : sp.bridgeW), !T.mom && N.mom && [N.mom.x, N.mom.y], T.mom && !T.tico && N.tico && [N.tico.x, N.tico.y], !T.baker && N.baker && [N.baker.x, N.baker.y]]);
      case "o_tavern": return sp.tavernDoor && [sp.tavernDoor[0], sp.tavernDoor[1] + 30];
      case "o_rescue": return near((S.rescueNpcs || []).filter(r => !r.go).map(r => [r.s.x, r.s.y]).concat((S.runners || []).length && !(S.rescueNpcs || []).some(r => !r.go) ? [sp.well] : []));
      case "o_chief": return S.chief && !S.chief.dead && [S.chief.s.x, S.chief.s.y];
      case "o_well": return sp.well;
      case "o_gate": case "o_gates2": return sp.gate ? [sp.gate[0], (S.M.wallH || 192) + 60] : S.M.gateX && [S.M.gateX, (S.M.wallH || 192) + 120];
      case "o_mirror": { const m = (S.mirrors || []).find(m => m.aim !== 0); return m && [m.x, m.y] }
      case "o_pray": return sp.altar;
      case "o_defend": return near(S.enemies.filter(e => !e.dead).map(e => [e.s.x, e.s.y]));
      default: return null;
    }
  }
  updObj() {
    const S = this, tg = S.dlg?.vis || S.busy ? null : S.objTarget(), cam = S.cameras.main;
    if (!tg) { S.objMark?.setVisible(!1); S.objArrow?.setVisible(!1); return }
    const v = cam.worldView, inV = tg[0] > v.x + 10 && tg[0] < v.right - 10 && tg[1] - 60 > v.y && tg[1] < v.bottom - 10;
    S.objMark.setVisible(inV && !S.prompt.text).setPosition(tg[0], tg[1] - 78 + Math.sin(S.time.now / 220) * 3);
    if (inV) { S.objArrow.setVisible(!1); return }
    const cx = v.centerX, cy = v.centerY, a = Math.atan2(tg[1] - cy, tg[0] - cx), mx = S.LW / 2 - 18, my = S.LH / 2 - 24, k = Math.min(mx / Math.max(.001, Math.abs(Math.cos(a))), my / Math.max(.001, Math.abs(Math.sin(a))));
    // não deixa a seta subir para cima da placa do objetivo
    const ax = S.LW / 2 + Math.cos(a) * k, ay = Math.max(S.objT.text ? S.objT.height + 30 : 20, S.LH / 2 + Math.sin(a) * k);
    S.objArrow.setVisible(!0).setPosition(ax, ay).setRotation(a);
    const m = Math.round(Math.hypot(tg[0] - S.hero.x, tg[1] - S.hero.y) / 32);
    S.objD.setVisible(!0).setText(m + " m").setPosition(S.objArrow.x - Math.cos(a) * 18, S.objArrow.y - Math.sin(a) * 14);
  }
  /* p216.148: PAUSA (Esc / P / Start / botão II no toque) — continuar, sair da memória (volta ao Refúgio; o portal
     continua lá para tentar de novo) ou ir ao menu principal. Antes não havia saída: quem saía pelo navegador/app
     perdia a missão em andamento. */
  pauseMenu() {
    const S = this; if (S.__pause || !S.ui) return; S.__pause = 1;
    try { S.tweens.pauseAll(); S.time.paused = !0; window.__dubPause?.() } catch (e) {}
    const L3 = (a, b, c) => { try { return __L3(a, b, c) } catch (e) { return a } }, LW = S.LW || S.cameras.main.width, LH = S.LH || S.cameras.main.height, F = "Georgia, 'Times New Roman', serif";
    const fromHub = !!S.onDone && !!S.game.scene.getScene("Hub")?.sys?.isSleeping?.();
    const opts = [[L3("Continuar", "Resume", "Continuar"), "go"], fromHub && [L3("Sair da memória (voltar ao Refúgio)", "Leave the memory (back to the Refuge)", "Salir del recuerdo (volver al Refugio)"), "leave"], [L3("Menu principal", "Main menu", "Menú principal"), "menu"]].filter(Boolean);
    const c = S.add.container(0, 0); S.ui.add(c); const dv = S.dlg?.c?.visible; S.dlg?.c?.setVisible(!1);
    c.add(S.add.rectangle(LW / 2, LH / 2, LW * 1.4, LH * 1.4, 0, .6));
    c.add(S.add.text(LW / 2, LH * .26, L3("PAUSA", "PAUSED", "PAUSA"), { fontFamily: F, fontStyle: "bold", fontSize: "22px", color: "#f2d9a0", stroke: "#100806", strokeThickness: 4 }).setOrigin(.5));
    c.add(S.add.text(LW / 2, LH * .26 + 24, L3("O progresso desta memória só é guardado quando ela termina.", "Progress in this memory is only kept when it ends.", "El progreso de este recuerdo solo se guarda al terminarlo."), { fontFamily: F, fontStyle: "italic", fontSize: "10px", color: "#d8cdb4", stroke: "#100806", strokeThickness: 3 }).setOrigin(.5));
    let sel = 0; const bs = opts.map(([t], i) => { const y = LH * .44 + i * 34, bg = S.add.rectangle(LW / 2, y, 240, 26, 0x241a10, .95).setStrokeStyle(1, 0xd8b060), tx = S.add.text(LW / 2, y, t, { fontFamily: F, fontStyle: "bold", fontSize: "12px", color: "#f6e6c0", stroke: "#100806", strokeThickness: 3 }).setOrigin(.5);
      bg.setInteractive({ useHandCursor: !0 }).on("pointerover", () => { sel = i; paint() }).on("pointerdown", () => pick(i)); c.add([bg, tx]); return bg });
    const paint = () => bs.forEach((b, i) => b.setFillStyle(i === sel ? 0x6a4a1c : 0x241a10, .95)); paint();
    let pv = { y: 0, a: 1, st: 1, b: 1 }, done = !1;
    const kd = e => { if (/Arrow(Up|Down)|KeyW|KeyS/.test(e.code)) { sel = (sel + (/Up|KeyW/.test(e.code) ? opts.length - 1 : 1)) % opts.length; paint() } else if (/Enter|Space|KeyE/.test(e.code)) pick(sel); else if (e.code === "Escape" || e.code === "KeyP") pick(0) };
    const poll = setInterval(() => { if (done) return; const P = S.padState(); if (!P) return; const m = Math.abs(P.y) > .6 ? Math.sign(P.y) : 0; if (m && !pv.y) { sel = (sel + (m < 0 ? opts.length - 1 : 1)) % opts.length; paint() } if (P.a && !pv.a) pick(sel); if ((P.st && !pv.st) || (P.b && !pv.b)) pick(0); pv = { y: m, a: P.a, st: P.st, b: P.b } }, 50);
    S.input.keyboard?.on("keydown", kd);
    const pick = i => { if (done) return; done = !0; clearInterval(poll); S.input.keyboard?.off("keydown", kd); c.destroy(); dv && S.dlg?.c?.setVisible(!0); const what = opts[i][1];
      try { S.tweens.resumeAll(); S.time.paused = !1; window.__dubResume?.() } catch (e) {}
      if (what === "go") { S.time.delayedCall(120, () => { S.__pause = 0 }); return }
      try { window.__dubStop?.() } catch (e) {}
      if (what === "leave") { const cb = S.onDone; S.onDone = null; S.scene.stop(); cb?.(); return }
      const g = S.game; S.onDone = null; try { g.scene.stop("HubUI"); g.scene.stop("Hub"); g.audioEngine?.stopAmbience?.() } catch (e) {} S.scene.start("MainMenu");
    };
  }
  /* p216.147: Rei e Guardiã ainda sem folha de caminhada própria — enquanto andam, balançam e sobem a cada passo */
  stepFx(t) {
    const L = [this.hero, this.qn].filter(Boolean);
    for (const o of L) { const k = o.anims?.currentAnim?.key || "", w = /^(vk-ak-(walk|run)|vk-q-walk)$/.test(k) && o.anims.isPlaying;
      if (w) { const ph = t / (k.endsWith("run") ? 95 : 130); o.setOrigin(.5, .99 + Math.abs(Math.sin(ph)) * .028); o.setAngle(Math.sin(ph) * 2.4); o.__st = 1 }
      else if (o.__st) { o.__st = 0; o.setOrigin(.5, .99); o.setAngle(0) } }
  }
  /* nome em cima de quem está perto (os personagens com fala) e o nome do lugar quando se chega nele */
  updInfo() {
    const S = this, H = S.hero; if (!S.tagT || !H) return;
    S.objArrow.visible || S.objD.setVisible(!1);
    let best = null, bd = 120;
    if (!S.dlg.vis) for (const id in S.npcs || {}) { const n = S.npcs[id]; if (!n.visible) continue; const d = Math.hypot(n.x - H.x, n.y - H.y); if (d < bd) { bd = d; best = [id, n] } }
    if (best) { let nm = ""; try { nm = S.speaker(best[0]).name } catch (e) {} const ph = Math.min(best[1].displayHeight || 60, 74); S.tagT.setText(nm).setPosition(best[1].x, best[1].y - ph - 2).setVisible(!!nm && !S.prompt.text) } else S.tagT.setVisible(!1);
    const sp = S.M?.spots || {}; if (S.mode !== "prince" || !sp.millLever) return;
    const L3 = (a, b, c) => { try { return __L3(a, b, c) } catch (e) { return a } };
    const Z = [["millLever", 200, L3("Moinho de Hollin", "Hollin's Windmill", "Molino de Hollin")], ["festival", 240, L3("Praça da Festa", "Festival Square", "Plaza de la Fiesta")], ["bridgeW", 170, L3("Ponte do Riacho", "Stream Bridge", "Puente del Arroyo")],
      ["smith", 170, L3("Forja do Ferreiro", "Blacksmith's Forge", "Forja del Herrero")], ["tavernDoor", 220, L3("Taberna do Bram", "Bram's Tavern", "Taberna de Bram")], ["well", 170, L3("Poço da Vila", "Village Well", "Pozo de la Aldea")], ["gate", 260, L3("Portão de Valdrak", "Gate of Valdrak", "Puerta de Valdrak")]];
    let z = null; for (const [k, r, nm] of Z) if (sp[k] && Math.hypot(sp[k][0] - H.x, sp[k][1] - H.y) < r) { z = nm; break }
    if (z && z !== S.__area) { S.__area = z; S.tweens.killTweensOf(S.areaT); S.areaT.setText("— " + z + " —").setY(S.objT.height + 30).setAlpha(0); S.tweens.add({ targets: S.areaT, alpha: 1, duration: 400, yoyo: !0, hold: 2200 }) }
    else if (!z) S.__area = null;
  }
  /* aparelho usado agora (teclado, controle ou toque): botões de toque só aparecem no toque; textos de botão seguem o aparelho */
  dev() { return this.__dev || (this.sys.game.device.input.touch && !this.game.device?.os?.desktop ? "touch" : "keyboard") }
  btn(kind) { const d = this.dev(); return d === "gamepad" ? { use: "(A)", atk: "(X)", jump: "(B)" }[kind] : d === "touch" ? { use: "!", atk: "⚔", jump: "⤴" }[kind] : { use: "[E]", atk: "[J]", jump: "[Espaço]" }[kind] }
  keysHint() { const d = this.dev(), L3 = (a, b, c) => { try { return __L3(a, b, c) } catch (e) { return a } }, K = this.isKing;
    return d === "gamepad" ? L3(`Mover: analógico · Correr: RB · ${K ? "Defender" : "Pular"}: B · Atacar: X · Falar: A · Pausa: Start`, `Move: stick · Run: RB · ${K ? "Guard" : "Jump"}: B · Attack: X · Talk: A · Pause: Start`, `Mover: stick · Correr: RB · ${K ? "Defender" : "Saltar"}: B · Atacar: X · Hablar: A · Pausa: Start`)
      : d === "touch" ? L3("Mover: arraste à esquerda (até a borda corre) · botões à direita", "Move: drag on the left (to the edge to run) · buttons on the right", "Mover: arrastra a la izquierda (hasta el borde corre) · botones a la derecha") : __vT(__VL.ui[K ? "keysK" : "keys"]) + L3(" · Correr: Shift · Pausa: Esc", " · Run: Shift · Pause: Esc", " · Correr: Shift · Pausa: Esc") }
  // ── moradores (variações dos NPCs do jogo): andam, conversam e comentam a festa ───────────────────
  spawnVillagers() {
    const S = this, VM = S.cache.json.get("vk-vill") || {}, keys = Object.keys(VM).filter(k => /^(camp-|menino-)/.test(k)), R = Math.random;  // p216.143: só os camponeses (e as crianças) andam pela vila — ninguém do pacote da taberna na rua
    if (!keys.length) return; S.vill = [];
    const farmers = keys.filter(k => VM[k].farm), walkers = keys.filter(k => VM[k].walk && !VM[k].kid && !VM[k].farm), standers = (a => a.length ? a : keys.filter(k => !VM[k].kid && !VM[k].farm))(keys.filter(k => !VM[k].walk && !VM[k].kid)), kids = keys.filter(k => VM[k].kid);
    const pick = a => a[Math.floor(R() * a.length)];
    const GROUPS = [  // [x, y, raio, quantos, tipo]  tipo: w = anda · s = parado conversando · k = criança correndo
      [1600, 930, 230, 5, "w"], [1500, 1000, 40, 2, "s"], [1720, 880, 40, 2, "s"], [1600, 960, 200, 3, "k"],
      [1430, 1185, 30, 1, "s"], [1785, 1180, 30, 1, "s"], [1410, 800, 30, 1, "s"], [1800, 800, 40, 2, "s"],
      [600, 1120, 90, 3, "s"], [700, 1090, 140, 2, "w"], [1100, 900, 220, 3, "w"], [2150, 920, 220, 3, "w"],
      [1600, 450, 160, 3, "w"], [1600, 330, 60, 2, "s"], [1580, 1400, 260, 3, "w"], [380, 1950, 160, 3, "f"],
      [870, 2000, 140, 2, "f"], [240, 1520, 80, 1, "f"], [1060, 1720, 90, 1, "f"], [1600, 700, 120, 3, "w"], [2450, 940, 90, 2, "w"],
      [900, 1300, 160, 2, "w"], [2200, 1350, 160, 2, "w"], [900, 1820, 60, 1, "s"], [1130, 1950, 120, 2, "k"], [2860, 980, 60, 1, "s"],
      [2300, 1200, 160, 2, "w"], [1250, 640, 140, 2, "w"], [1950, 640, 140, 2, "w"], [1330, 1600, 130, 2, "w"]];
    for (const [gx, gy, rad, n, type] of GROUPS) for (let i = 0; i < n; i++) {
      const pool = type === "k" ? kids : type === "f" ? (farmers.length ? farmers : walkers) : type === "s" ? (R() < .6 ? standers : walkers) : walkers, k = pick(pool), f = VM[k];
      let x = gx, y = gy; for (let t = 0; t < 12; t++) { const a = R() * 6.28, d = R() * rad; x = gx + Math.cos(a) * d; y = gy + Math.sin(a) * d * .7; if (S.free(x, y) && S.free(x, y - 10)) break }
      const sc = __vScale(S, "vkv-" + k, f.kid ? "kid" : "adult") * (.95 + R() * .1), s = S.add.sprite(x, y, "vkv-" + k, 0).setOrigin(.5, .99).setScale(sc).setFlipX(R() < .5);
      s.play({ key: "vkv-i-" + k, startFrame: Math.floor(R() * Math.max(1, f.idle - 1)) });
      S.vill.push({ s, k, f, home: [gx, gy], rad, type, mob: f.walk && type !== "s", wait: 600 + R() * 4000, tgt: null, talk: 0 });
    }
    // conversas: quem está parado em grupo alterna entre parado e falando
    S.time.addEvent({ delay: 1600, loop: !0, callback: () => { for (const v of S.vill) if (!v.mob && v.s.visible && R() < .35) { const tk = v.f.walk ? "vkv-i-" + v.k : (v.s.anims.currentAnim?.key === "vkv-m-" + v.k ? "vkv-i-" + v.k : "vkv-m-" + v.k); v.s.play(tk, !0) } } });
  }
  updVillagers(dtMs, dt) {
    const S = this; if (!S.vill) return; const H = S.hero, CH = S.chatter || (S.chatter = [].concat(__VL.chatter || [], S.weather === "rain" ? __VL.chatter_rain || [] : [], S.weather === "snow" ? __VL.chatter_snow || [] : [], S.isNight ? __VL.chatter_night || [] : [])); S.bubCd = (S.bubCd || 0) - dtMs;
    for (const v of S.vill) {
      const s = v.s; if (!s.visible) continue; s.setDepth(s.y);
      if (v.bub) { v.bub.setPosition(s.x, s.y - s.displayHeight - 6); v.bubT -= dtMs; if (v.bubT <= 0) { v.bub.destroy(); v.bub = null } }
      if (CH && !v.bub && !S.busy && S.bubCd <= 0 && (v.cd = (v.cd || 0) - dtMs) <= 0 && Math.abs(H.x - s.x) < 90 && Math.abs(H.y - s.y) < 60) {
        S.bubCd = 2800;
        v.cd = 9000 + Math.random() * 8000; const line = CH[Math.floor(Math.random() * CH.length)];
        v.bub = S.add.text(s.x, s.y - s.displayHeight - 6, __vT(line), { fontFamily: "Georgia, serif", fontSize: "11px", color: "#2a1a10", backgroundColor: "#f4ead2", padding: { x: 5, y: 3 }, align: "center", wordWrap: { width: 170 } }).setOrigin(.5, 1).setDepth(19500); v.bubT = 2600;
        s.setFlipX(H.x < s.x);
      }
      if (!v.mob) continue;
      if (!v.tgt) { v.wait -= dtMs; if (v.wait > 0) continue; for (let t = 0; t < 6; t++) { const a = Math.random() * 6.28, d = Math.random() * v.rad, x = v.home[0] + Math.cos(a) * d, y = v.home[1] + Math.sin(a) * d * .7; if (S.free(x, y) && S.free(x, y - 10)) { v.tgt = [x, y]; break } } if (v.tgt) { s.play("vkv-m-" + v.k, !0); s.anims.timeScale = v.type === "k" ? 1.75 : 1.05 } else v.wait = 800; continue }
      const dx = v.tgt[0] - s.x, dy = v.tgt[1] - s.y, d = Math.hypot(dx, dy), sp = (v.type === "k" ? 95 : 48) * dt;
      if (d < 4) { v.tgt = null; v.wait = 1200 + Math.random() * 4500; (s.play("vkv-i-" + v.k, !0), s.anims.timeScale = 1); continue }
      const ox = s.x, oy = s.y; S.move(s, dx / d * sp, dy / d * sp, !1); s.setFlipX(dx < 0);
      if (Math.abs(s.x - ox) + Math.abs(s.y - oy) < sp * .2) { v.tgt = null; v.wait = 500; (s.play("vkv-i-" + v.k, !0), s.anims.timeScale = 1) }
    }
  }
  hideVillagers() { for (const v of S_VILL(this)) { v.s.setVisible(!1); v.bub?.destroy(); v.bub = null } }
  // ── clima: chuva, neve e noite ─────────────────────────────────────────────────────────────────
  setNight(on) {
    const S = this; if (S.weather === "mist" && !on) { S.night.fillColor = 0x6a7280; S.night.fillAlpha = .38; return }
    S.night.fillAlpha = on ? (S.weather === "rain" ? .64 : .6) : (S.weather === "rain" ? .16 : S.weather === "snow" ? .05 : 0);
    S.night.fillColor = S.weather === "snow" && !on ? 0xc8d8ff : 0x0a0a28;
    if (!on || S.nightLights) return; S.nightLights = [];
    const L = (S.cache.json.get("vk-lights") || {}).lights || [];
    for (const [x, y, t] of L) {
      const lamp = t === "lamp", g = S.add.image(x, y, "light").setBlendMode(j.BlendModes.ADD).setTint(lamp ? 0xffb860 : 0xffa848).setScale(lamp ? .62 : .42).setAlpha(lamp ? .5 : .34).setDepth(9003);
      S.tweens.add({ targets: g, alpha: { from: g.alpha * .75, to: g.alpha }, duration: 180 + Math.random() * 220, yoyo: !0, repeat: -1 }); S.nightLights.push(g);
    }
    S.heroGlow = S.add.image(0, 0, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffe2b0).setScale(.55).setAlpha(.18).setDepth(9004);
  }
  setupWeather() {
    const S = this, cam = S.cameras.main, w = cam.width, h = cam.height, R = Math.random;
    S.setNight(!1);
    if (S.weather === "mist") {   // névoa: bancos de neblina cinza arrastando pelo mapa
      S.fog = []; for (let i = 0; i < 16; i++) { const f = S.add.image((i % 4 + Math.random()) * S.W / 4, (Math.floor(i / 4) + Math.random()) * S.H / 4, "light").setTint(0xc8ccd4).setAlpha(.22 + Math.random() * .12).setScale(2.6 + Math.random() * 2) .setDepth(8990); /* p216.157: eram 46 bancos enormes sobrepostos (cada pixel da tela pintado ~5×); 16 espalhados dão a mesma névoa */ f.vx = 8 + Math.random() * 14; S.fog.push(f) }
      return;
    }
    if (S.weather === "clear") return;
    const g = S.wxG = S.add.graphics(); S.ui.addAt(g, 0); S.wx = [];
    const n = S.weather === "rain" ? 260 : 190;
    for (let i = 0; i < n; i++) S.wx.push({ x: R() * w, y: R() * h, v: S.weather === "rain" ? 520 + R() * 300 : 30 + R() * 45, l: S.weather === "rain" ? 8 + R() * 10 : 1 + Math.floor(R() * 3), ph: R() * 6 });
    // som: chuva sintetizada (ruído filtrado) ou o vento da neve do jogo
    try {
      const E = S.game.audioEngine, C = E?.ctx; if (!C) return; const out = C.createGain(); out.gain.value = 0; out.connect(C.destination); S.wxOut = out;
      out.gain.linearRampToValueAtTime(S.weather === "rain" ? .16 : .22, C.currentTime + 2);
      if (S.weather === "rain") {
        const buf = C.createBuffer(1, C.sampleRate * 2, C.sampleRate), d = buf.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
        const src = C.createBufferSource(); src.buffer = buf; src.loop = !0; const bp = C.createBiquadFilter(); bp.type = "bandpass"; bp.frequency.value = 1400; bp.Q.value = .6;
        const lp = C.createBiquadFilter(); lp.type = "lowpass"; lp.frequency.value = 5200; src.connect(bp); bp.connect(lp); lp.connect(out); src.start(); S.wxSrc = src;
      } else {
        const go = buf => { if (!S.sys?.isActive?.() || !S.wxOut) return; const src = C.createBufferSource(); src.buffer = buf; src.loop = !0; src.connect(out); src.start(); S.wxSrc = src };
        if (window.__gsWindBuf) go(window.__gsWindBuf); else { const ogg = (new Audio).canPlayType("audio/ogg; codecs=vorbis"); fetch("assets/audio/ambient/snow-wind." + (ogg ? "ogg" : "mp3")).then(r => r.arrayBuffer()).then(b => C.decodeAudioData(b)).then(b => { window.__gsWindBuf = b; go(b) }).catch(() => { }) }
      }
      S.events.once("shutdown", () => { try { S.wxSrc?.stop() } catch (e) { } try { S.wxOut?.disconnect() } catch (e) { } S.wxOut = null });
    } catch (e) { }
  }
  updWeather(dtMs) {
    const S = this, g = S.wxG; S.heroGlow?.setPosition(S.hero.x, S.hero.y - 30);
    if (S.fog) for (const f of S.fog) { f.x += f.vx * dtMs / 1000; if (f.x > S.W + 300) f.x = -300 }
    if (!g) return; const cam = S.cameras.main, w = cam.width, h = cam.height, dt = dtMs / 1000, t = S.time.now / 1000; g.clear();
    if (S.weather === "rain") {
      g.lineStyle(1, 0xb8d0ff, .55);
      for (const p of S.wx) { p.y += p.v * dt; p.x -= p.v * .22 * dt; if (p.y > h) { p.y = -20; p.x = Math.random() * (w + 80) } if (p.x < -20) p.x += w + 40; g.lineBetween(p.x, p.y, p.x + p.l * .22, p.y - p.l) }
      // respingos no chão perto do herói
      if (Math.random() < .6) { const wv = cam.worldView, x = wv.x + Math.random() * wv.width, y = wv.y + Math.random() * wv.height, r = S.add.ellipse(x, y, 4, 2).setStrokeStyle(1, 0xd0e0ff, .6).setDepth(y); S.tweens.add({ targets: r, scaleX: 3, scaleY: 3, alpha: 0, duration: 380, onComplete: () => r.destroy() }) }
      if (S.isNight || S.state?.a2) { S.thT = (S.thT ?? 6000 + Math.random() * 9000) - dtMs; if (S.thT <= 0) { S.thT = 8000 + Math.random() * 12000; cam.flash(160, 210, 220, 255); S.time.delayedCall(220, () => cam.flash(90, 180, 190, 230)) } }
    } else {
      g.fillStyle(0xffffff, .9);
      for (const p of S.wx) { p.y += p.v * dt; p.x += Math.sin(t * 1.2 + p.ph) * 14 * dt - 6 * dt; if (p.y > h) { p.y = -6; p.x = Math.random() * w } if (p.x < -6) p.x += w + 12; if (p.x > w + 6) p.x -= w + 12; g.fillRect(p.x, p.y, p.l, p.l) }
    }
  }
  // ── mundo ──────────────────────────────────────────────────────────────────────────────────────
  block(x0, y0, x1, y1) { const G = this.G; for (let r = Math.max(0, Math.floor(y0 / G)); r <= Math.floor(y1 / G); r++) { const R = this.coll[r]; if (!R) continue; for (let c = Math.max(0, Math.floor(x0 / G)); c <= Math.floor(x1 / G); c++) if (c < R.length && R[c] !== "2") R[c] = "1" } }
  /* o herói não atravessa gente: moradores, personagens e quem está sendo resgatado (elipse nos pés) */
  bodyHit(x, y) {
    const S = this, hit = s => s && s.visible && s.active && s !== S.hero && Math.abs(s.x - x) < 13 && Math.abs(s.y - y) < 7;
    for (const id in S.npcs || {}) if (hit(S.npcs[id])) return !0;
    for (const v of S.vill || []) if (hit(v.s)) return !0;
    for (const d of S.dancers || []) if (hit(d)) return !0;
    for (const r of S.rescueNpcs || []) if (!r.go && hit(r.s)) return !0;
    return !1;
  }
  cell(x, y) { const r = this.coll[Math.floor(y / this.G)]; return r ? r[Math.floor(x / this.G)] ?? "1" : "1" }
  free(x, y, air) { const c = this.cell(x, y); return c === "0" || c === "3" || (air && c === "2") }
  jump() { const S = this; if (S.isKing) { if (S.busy || S.dead || S.guardT > 0) return; S.guardT = 600; S.inv = Math.max(S.inv, 600); S.hero.play(S.AP + "jump", !0); return }
    if (S.busy || S.jumpT > 0 || S.dead) return; S.jumpT = 560; S.hero.play(S.AP + "jump", !0); S.game.audioEngine?.sfx?.("sfx-ui-tab") }
  attack() {
    const S = this; if (S.busy || S.atkT > 0 || S.dead) return; S.atkT = 420; S.hero.play(S.AP + (Math.random() < .5 ? "attack1" : "attack2"), !0);
    S.game.audioEngine?.sfx?.("sfx-sword-swing");
    const hx = S.hero.x + S.face * 46, hy = S.hero.y - 14;
    for (const e of S.enemies) if (!e.dead && Math.abs(e.s.x - hx) < 52 && Math.abs(e.s.y - hy) < 34) S.hitEnemy(e);
  }
  use() {
    const S = this; if (S.dlg.vis) { S.dlgNext(); return } if (S.busy || !S.near) return;
    const n = S.near; S.near = null; S.prompt.setText(""); n.fn();
  }
  hitEnemy(e) {
    const S = this; e.hp--; e.s.setTint(0xffffff).setTintMode?.(j.TintModes.FILL); S.time.delayedCall(90, () => { if (e.s?.scene) { e.s.setTintMode?.(j.TintModes.MULTIPLY); e.s.clearTint(); e.chief && e.s.setTint(0xc8a0a0) } });
    const dx = Math.sign(e.s.x - S.hero.x) || 1; e.kx = dx * 260; e.stun = 260;
    S.game.audioEngine?.sfx?.("sfx-hit");
    if (e.hp <= 0) { e.dead = !0; e.s.play(e.shade ? "vk-s-die" : e.chief ? "vk-c-die" : "vk-r-die"); S.tweens.add({ targets: e.s, alpha: 0, delay: 900, duration: 500, onComplete: () => e.s.destroy() }); e.onDie?.() }
  }
  hurt(n) {
    const S = this; if (S.inv > 0 || S.dead || S.busy) return; S.hp -= n; S.inv = 900; S.hero.play(S.AP + "hurt", !0); S.cameras.main.shake(120, .004);
    if (S.hp <= 0) { S.dead = !0; S.hero.play(S.AP + "dead"); S.time.delayedCall(1300, () => { S.cameras.main.fadeOut(500); S.time.delayedCall(520, () => { S.hint.setText(__vT(__VL.ui.down)); S.restartAct2() }) }) }
  }
  spawnRaider(x, y, chief) {
    const S = this, s = S.add.sprite(x, y, chief ? "vk-chief" : "vk-raider", 0).setOrigin(.5, .97).setScale(__vScale(S, chief ? "vk-chief" : "vk-raider") * (chief ? 1.12 : 1));
    chief && s.setTint(0xc8a0a0); s.play(chief ? "vk-c-walk" : "vk-r-walk");
    const e = { s, hp: chief ? 9 : 3, chief, cd: 800 + Math.random() * 600, kx: 0, stun: 0 }; S.enemies.push(e); return e;
  }
  move(o, dx, dy, air) { const S = this, me = o === S.hero && !air && !S.auto; let nx = o.x + dx, ny = o.y + dy;
    if (S.free(nx, o.y, air) && S.free(nx, o.y - 8, air) && !(me && S.bodyHit(nx, o.y) && !S.bodyHit(o.x, o.y))) o.x = nx;
    if (S.free(o.x, ny, air) && S.free(o.x, ny - 8, air) && !(me && S.bodyHit(o.x, ny) && !S.bodyHit(o.x, o.y))) o.y = ny }
  update(t, dtMs) {
    { const P = this.padState(); if (P?.st && !this.__stPrev && !this.__pause) this.pauseMenu(); this.__stPrev = !!P?.st }
    if (this.__pause) return;
    if (this.mode === "dream" || this.mode === "final") { const D = this.dlg; if (!D) return; if (this.k && (Phaser_JD(this.k.use) || Phaser_JD(this.k.u3) || Phaser_JD(this.k.jump))) this.dlgNext(); const P = this.padState(); if (P && P.a && !this.prevPad.a) this.dlgNext(); this.prevPad = P || {}; if (D.vis && D.shown < D.full.length) { D.shown = window.__dubType ? window.__dubType(D.full, D.shown, 1) : D.shown + 1; D.tx.setText(D.full.slice(0, D.shown)) } return }
    const S = this, dt = Math.min(dtMs, 50) / 1000, H = S.hero, k = S.k, pad = S.padState();
    // botões do controle (borda de subida)
    if (pad) { const P = S.prevPad; if (pad.a && !P.a) S.dlg.vis ? S.dlgNext() : (S.near ? S.use() : 0); if (pad.x2 && !P.x2) S.attack(); if (pad.b && !P.b) S.jump(); S.prevPad = pad;
      (pad.a || pad.b || pad.x2 || pad.run || Math.abs(pad.x) > .3 || Math.abs(pad.y) > .3) && (S.__dev = "gamepad") }
    // p216.143: botões de toque só com toque; marcador do objetivo; destrava se ficar "ocupado" sem fala por muito tempo
    if (S.tBtns) { const on = S.dev() === "touch", vis = on && !S.dlg.vis && !S.__pause; if (on !== S.__tOn || vis !== S.__tVis) { S.__tOn = on; S.__tVis = vis; S.__tDlgHid = on && S.dlg.vis; S.tBtns.forEach(o => o.setVisible(vis)); if (!vis && S.joy) { S.joy.dx = S.joy.dy = 0; S.joyO && (S.joyO.pointerId = null, S.joyO.setHome(S.joyO.homeX, S.joyO.homeY)) } } }
    S.night && S.night.setVisible(S.night.fillAlpha > .005);   // p216.160: com alfa 0 ele ainda pintava um retângulo do tamanho da tela
    S.updObj(); S.updInfo(); S.stepFx(t);
    if (S.__devShown !== S.dev() && S.hint.text && S.hint.text === S.__hintTxt) S.hint.setText(S.keysHint()); S.__devShown = S.dev(); S.__hintTxt = S.hint.text;
    if (S.busy && !S.dlg.vis && !S.__cine) { S.__busyT = (S.__busyT || 0) + dtMs; if (S.__busyT > 30000) { S.__busyT = 0; S.busy = !1; console.warn("[valdrak] destravado: ocupado sem fala por 30 s") } } else S.__busyT = 0;
    if (Phaser_JD(k.use) || Phaser_JD(k.u3)) S.dlg.vis ? S.dlgNext() : S.use();
    if (Phaser_JD(k.atk) || Phaser_JD(k.a2)) S.attack();
    if (Phaser_JD(k.jump) || Phaser_JD(k.j2)) S.dlg.vis ? S.dlgNext() : S.jump();
    // texto do diálogo acompanhando a voz
    const D = S.dlg; if (D.vis && D.shown < D.full.length && !((S.__twF = (S.__twF || 0) + 1) & 1)) { D.shown = window.__dubType ? window.__dubType(D.full, D.shown, 2) : Math.min(D.full.length, D.shown + 2); D.tx.setText(D.full.slice(0, D.shown)) }
    S.inv = Math.max(0, S.inv - dtMs); S.atkT = Math.max(0, S.atkT - dtMs); S.guardT = Math.max(0, (S.guardT || 0) - dtMs);
    const air = S.jumpT > 0;
    if (air) { S.jumpT -= dtMs; const p = 1 - S.jumpT / 560; H.__jy = -Math.sin(Math.PI * Math.min(1, p)) * 34; if (S.jumpT <= 0) { S.jumpT = 0; H.__jy = 0; if (S.cell(H.x, H.y) === "2") { S.hint.setText(__vT(__VL.ui.fell)); S.time.delayedCall(1800, () => S.hint.text === __vT(__VL.ui.fell) && S.hint.setText("")); H.setPosition(S.lastSafe[0], S.lastSafe[1]); S.game.audioEngine?.sfx?.("sfx-splash") } } }
    let mx = 0, my = 0;
    if (!S.busy && !S.dead && !S.auto) {
      mx = (k.lf.isDown || k.l2.isDown ? -1 : 0) + (k.rt.isDown || k.r2.isDown ? 1 : 0); my = (k.up.isDown || k.u2.isDown ? -1 : 0) + (k.dn.isDown || k.d2.isDown ? 1 : 0);
      if (pad && (pad.x || pad.y)) { mx = pad.x; my = pad.y }
      if (S.joy && (S.joy.dx || S.joy.dy)) { mx = S.joy.dx; my = S.joy.dy }
    }
    if (S.auto) { const [tx, ty] = S.auto, dx = tx - H.x, dy = ty - H.y, d = Math.hypot(dx, dy); if (d < 6) { const cb = S.autoCb; S.auto = null; S.autoCb = null; cb?.() } else { mx = dx / d; my = dy / d } }
    const m = Math.hypot(mx, my); const run = (k.run.isDown || pad?.run || m > .9 && (S.joy?.id != null || S.joyO?.pointerId != null)) && !S.auto;   // p216.164: no toque, empurrar o analógico até a borda corre (príncipe e Rei)
    if (m > .05) {
      const sp = (run ? 230 : 150) * Math.min(1, m) / Math.max(1, m) * (S.atkT > 0 ? .35 : 1);
      S.move(H, mx * sp * dt, my * sp * dt, air || S.auto);
      if (Math.abs(mx) > .1) S.face = mx < 0 ? -1 : 1;
      // p216.137: o príncipe anda virado para a direção do movimento (frente, costas, diagonais; oeste = espelho)
      const dir8 = S.AP === "vk-ay-" && S.anims.exists("vk-ay-w-s") ? (Math.abs(my) < .38 * m ? "e" : Math.abs(mx) < .38 * m ? (my < 0 ? "n" : "s") : my < 0 ? "ne" : "se") : null;
      S.vdir = dir8;
      const wk = dir8 && (!run || dir8 !== "e") ? "vk-ay-w-" + dir8 : S.AP + (run ? "run" : "walk");
      if (!air && S.atkT <= 0 && S.inv < 600) { H.anims.currentAnim?.key !== wk && H.play(wk); H.anims.timeScale = dir8 && run && dir8 !== "e" ? 1.5 : 1 }
    } else if (!air && S.atkT <= 0 && S.inv < 600 && !S.dead) {
      H.anims.timeScale = 1;
      if (S.vdir && S.vdir !== "e" && S.AP === "vk-ay-") { const T = "vk-ay-w-" + S.vdir; (H.texture.key !== T || H.anims.isPlaying) && (H.anims.stop(), H.setTexture(T, 0)) }
      else H.anims.currentAnim?.key !== S.AP + "idle" && H.play(S.AP + "idle");
    }
    if (!air && S.cell(H.x, H.y) !== "2") S.lastSafe = [H.x, H.y];
    H.setFlipX(S.face < 0); H.setDepth(H.y); H.y += 0; H.setY(H.y);
    if (H.__jy) H.y += 0;
    H.displayOriginY = H.height * .99 - (H.__jy || 0) / H.scaleY;
    S.hShadow.setPosition(H.x, H.y - 2).setDepth(H.y - 1).setScale(air ? .7 : 1);
    S.hpT.setText((S.state.a2 && !S.state.a3) || S.state.fight ? "♥".repeat(Math.max(0, S.hp)) + "♡".repeat(Math.max(0, S.maxHp - S.hp)) : "");
    for (const id in S.npcs) { const n = S.npcs[id]; n.setDepth(n.y) }
    // seguidores (Ato III)
    let prev = H; for (const f of S.followers) { const dx = prev.x - f.x, dy = prev.y - f.y, d = Math.hypot(dx, dy), mv = d > 46; if (mv) { f.x += dx / d * (d - 46) * Math.min(1, dt * 6); f.y += dy / d * (d - 46) * Math.min(1, dt * 6) }
      const want = mv && d > 50 ? f.wkA : f.idA; want && f.anims.currentAnim?.key !== want && S.anims.exists(want) && f.play(want, !0); Math.abs(dx) > 2 && f.setFlipX(dx < 0); f.setDepth(f.y); prev = f }
    S.mode === "mem3" && S.updQueen(dtMs); S.updEnemies(dtMs, dt); S.updRunners(dt); S.updVillagers(dtMs, dt); S.updWeather(dtMs); S.triggers();
  }
  updEnemies(dtMs, dt) {
    const S = this, H = S.hero;
    for (const e of S.enemies) {
      if (e.dead) continue; const s = e.s;
      if (e.stun > 0) { e.stun -= dtMs; S.move(s, e.kx * dt, 0, !1); e.kx *= .85; continue }
      const tgt = H, dx = tgt.x - s.x, dy = tgt.y - s.y, d = Math.hypot(dx, dy);
      s.setFlipX(dx < 0); s.setDepth(s.y);
      if (e.atk) { e.atk -= dtMs; if (e.atk <= 0) { e.atk = 0; if (Math.abs(H.x - s.x) < 58 && Math.abs(H.y - s.y) < 30 && !S.jumpT) S.hurt(e.chief ? 2 : 1); s.play(e.shade ? "vk-s-walk" : e.chief ? "vk-c-walk" : "vk-r-walk") } continue }
      e.cd -= dtMs;
      if (d < 50 && e.cd <= 0) { e.atk = 520; e.cd = e.chief ? 1100 : 1500; s.play(e.shade ? "vk-s-atk" : e.chief ? "vk-c-atk" : "vk-r-atk", !0) }
      else if (d > 40 && d < 900 && !S.busy) { const sp = e.chief ? 95 : 105; S.move(s, dx / d * sp * dt, dy / d * sp * dt, !1); s.anims.currentAnim?.key.endsWith("walk") || s.play(e.shade ? "vk-s-walk" : e.chief ? "vk-c-walk" : "vk-r-walk") }
    }
  }
  updRunners(dt) {
    const S = this; if (!S.runners) return;
    for (const r of S.runners) { if (r.safe) continue; const [tx, ty] = S.M.spots.well; if (Math.hypot(tx - r.s.x, ty - r.s.y) < 30) { r.safe = !0; S.tweens.add({ targets: r.s, alpha: 0, scale: r.s.scale * .6, duration: 500 }); S.saved++; S.setObj("o_rescue", ` (${S.saved}/4)`); S.checkRescue(); continue }
      if (!r.path) r.path = S.pathTo(r.s.x, r.s.y, tx, ty) || [[tx, ty]]; const wp = r.path[0], dx = wp[0] - r.s.x, dy = wp[1] - r.s.y, d = Math.hypot(dx, dy) || 1, st = 105 * dt;
      if (d <= st) { r.s.x = wp[0]; r.s.y = wp[1]; r.path.length > 1 ? r.path.shift() : (r.path = [[tx, ty]]) } else { r.s.x += dx / d * st; r.s.y += dy / d * st } r.s.setFlipX(dx < 0); r.s.setDepth(r.s.y) }
  }
  /* p216.164: caminho na grade de colisão (BFS, 8 direções sem cortar quina), simplificado por linha de visão.
     Moradores fugindo, gente indo ao portão e quem anda por roteiro deixam de atravessar casas. */
  pathTo(x0, y0, x1, y1) {
    const S = this, G = S.G, C = S.coll, H = C.length, W = C[0].length, ok = (c, r) => r >= 0 && r < H && c >= 0 && c < W && (C[r][c] === "0" || C[r][c] === "3") && (r === 0 || C[r - 1][c] === "0" || C[r - 1][c] === "3");
    const nearOk = (c, r) => { if (ok(c, r)) return [c, r]; for (let d = 1; d < 8; d++) for (let a = -d; a <= d; a++) for (const [cc, rr] of [[c + a, r - d], [c + a, r + d], [c - d, r + a], [c + d, r + a]]) if (ok(cc, rr)) return [cc, rr]; return null };
    const s0 = nearOk(Math.floor(x0 / G), Math.floor(y0 / G)), s1 = nearOk(Math.floor(x1 / G), Math.floor(y1 / G)); if (!s0 || !s1) return null;
    const prev = new Int32Array(W * H).fill(-1), q = new Int32Array(W * H); let h = 0, t = 0; const st = s0[1] * W + s0[0], en = s1[1] * W + s1[0]; prev[st] = st; q[t++] = st;
    const D = [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]];
    while (h < t) { const i = q[h++]; if (i === en) break; const c = i % W, r = (i / W) | 0;
      for (const [dc, dr] of D) { const nc = c + dc, nr = r + dr, ni = nr * W + nc; if (!ok(nc, nr) || prev[ni] >= 0) continue; if (dc && dr && (!ok(c + dc, r) || !ok(c, r + dr))) continue; prev[ni] = i; q[t++] = ni } }
    if (prev[en] < 0) return null;
    const pts = []; for (let i = en; ; i = prev[i]) { pts.push([(i % W) * G + G / 2, ((i / W) | 0) * G + G / 2]); if (i === st) break } pts.reverse();
    const los = (a, b) => { const n = Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / (G / 2)); for (let k = 1; k < n; k++) { const x = a[0] + (b[0] - a[0]) * k / n, y = a[1] + (b[1] - a[1]) * k / n; if (!ok(Math.floor(x / G), Math.floor(y / G))) return !1 } return !0 };
    const out = [pts[0]]; let a = 0; while (a < pts.length - 1) { let b = pts.length - 1; while (b > a + 1 && !los(pts[a], pts[b])) b--; out.push(pts[b]); a = b }
    out.shift(); out.length && (out[out.length - 1] = [x1, y1]); return out.length ? out : [[x1, y1]];
  }
  near2(x, y, r = 60) { return Math.hypot(this.hero.x - x, this.hero.y - y) < r }
  offer(x, y, label, fn) { this.near = { fn }; this.prompt.setText(this.btn("use") + " " + label).setPosition(x, y - 90) }
  triggers() {
    const S = this, sp = S.M.spots, st = S.state, N = S.npcs, ui = __VL.ui;
    S.near = null; if (S.busy) { S.prompt.setText(""); return }
    if (S.isKing) { S.memTriggers(); S.near || S.prompt.setText(""); return }
    // Ato I
    if (st.a1 === 1 && S.near2(sp.millLever[0], sp.millLever[1], 70)) S.offer(sp.millLever[0], sp.millLever[1], __vT(ui.pull), () => { S.busy = !0; S.cameras.main.shake(200, .003); S.game.audioEngine?.sfx?.("sfx-door"); S.time.delayedCall(600, () => { S.busy = !1; S.say("a1_mill", () => { st.a1 = 2; st.tasks = st.tasks || {}; S.setObj("o_square"); S.walkTo(N.mira, sp.festival[0] - 85, sp.festival[1] + 60, 9000, "vk-mira-walk", "vk-mira-idle") }) }) });
    if (st.a1 === 2) {
      st.tasks = st.tasks || {};
      if (!st.tasks.baker && S.near2(N.baker.x, N.baker.y)) S.offer(N.baker.x, N.baker.y, __vT(ui.talk), () => S.say("a1_baker", () => { st.tasks.baker = 1 }));
      if (!st.tasks.smithTalk && S.near2(sp.bridgeW[0], sp.bridgeW[1], 120)) { st.tasks.smithTalk = 1; S.say("a1_smith", () => S.setObj("o_bridge")) }
      if (st.tasks.smithTalk && !st.tasks.bridge && S.near2(N.smith.x, N.smith.y, 80)) S.offer(N.smith.x, N.smith.y, __vT(ui.talk), () => S.say("a1_smith_done", () => { st.tasks.bridge = 1; S.nextTask() }));
      if (!st.tasks.mom && S.near2(N.mom.x, N.mom.y)) S.offer(N.mom.x, N.mom.y, __vT(ui.talk), () => S.say("a1_mom", () => { st.tasks.mom = 1; S.setObj("o_tico") }));
      if (st.tasks.mom && !st.tasks.tico && S.near2(N.tico.x, N.tico.y)) S.offer(N.tico.x, N.tico.y, __vT(ui.talk), () => S.say("a1_tico", () => { st.tasks.tico = 1; S.walkTo(N.tico, N.mom.x + 30, N.mom.y + 6, 2600, "vk-tico-walk", "vk-tico-idle"); S.time.delayedCall(2700, () => S.say("a1_mom_done", () => { st.tasks.ticoDone = 1; S.nextTask() })) }));
    }
    if (st.a1 === 3 && S.near2(sp.tavernDoor[0], sp.tavernDoor[1] + 40, 130)) S.offer(sp.tavernDoor[0], sp.tavernDoor[1], __vT(ui.talk), () => S.say("a1_tavern", () => S.lanterns(() => S.toAct2())));
    // Ato II
    if (st.a2 === 2 && S.near2(sp.well[0], sp.well[1], 90)) S.offer(sp.well[0], sp.well[1], __vT(ui.talk), () => S.say("a2_well", () => S.toAct3()));
    if (st.a2 === 1 && S.rescueNpcs) for (const r of S.rescueNpcs) if (!r.go && S.near2(r.s.x, r.s.y, 70)) S.offer(r.s.x, r.s.y, __vT(ui.help), () => { const first = !S.saidRescue && r.i === 0; first && (S.saidRescue = !0); const go = () => { r.go = !0; S.runners.push(r); S.anims.exists(r.walk) && r.s.play(r.walk, !0); r.s.anims.timeScale = 1.35 }; first ? S.say("a2_rescue", go) : go() });
    // Ato III
    if (st.a3 === 1 && S.hero.y < S.M.wallH + 260 && Math.abs(S.hero.x - sp.gate[0]) < 200) { st.a3 = 2; S.gateScene() }
    S.near || S.prompt.setText("");
  }
  nextTask() { const t = this.state.tasks; if (t.bridge && t.ticoDone) { this.state.a1 = 3; this.setObj("o_tavern") } else this.setObj(t.bridge ? "o_tico" : t.mom ? "o_bridge" : "o_square") }
  // final no Refúgio (depois de libertar o Rei): contar a verdade ou guardar o segredo
  finale() {
    const S = this, cam = S.cameras.main, W = cam.width, H = cam.height; S.mkAnims(); cam.setBackgroundColor(0x07060c); cam.fadeIn(1200);
    S.ui = S.add.container(0, 0).setScrollFactor(0).setDepth(2e4); S.uiScale();
    S.setupInput(); S.dlgBox(); S.busy = !0; S.state = {};
    const glow = S.add.image(W / 2, H * .55, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffd27a).setScale(2.2).setAlpha(.25);
    S.tweens.add({ targets: glow, alpha: { from: .18, to: .32 }, duration: 1600, yoyo: !0, repeat: -1 });
    const k = S.add.sprite(W / 2, H * .7, "vk-aelric-king-idle", 0).setOrigin(.5, .99).setScale(1.6).setAlpha(0); k.play("vk-ak-idle");
    S.tweens.add({ targets: k, alpha: .92, duration: 1600 });
    const end = () => S.time.delayedCall(600, () => { cam.fadeOut(1100); S.time.delayedCall(1150, () => { const cb = S.onDone; S.scene.stop(); cb?.() }) });
    const pick = truth => {
      __vSet({ fin: 1, truth: truth ? 1 : 0 });
      if (truth) S.say("fin_truth", () => { S.tweens.add({ targets: k, alpha: 0, duration: 1500 }); S.time.delayedCall(800, () => S.say("fin_narr", end)) });
      else S.say("fin_secret", () => { __vSet({ crown: 1 }); window.__vkGiveCrown = 1; S.titleCard(__vT(__VL.ui.crown), __vT(__VL.ui.crownD), () => { S.tweens.add({ targets: k, alpha: 0, duration: 1500 }); end() }) });
    };
    S.time.delayedCall(1500, () => S.say("fin_intro", () => __vDv(S, "dv_final", () => S.choice([__vT(__VL.ui.choiceTruth), __vT(__VL.ui.choiceSecret)], i => pick(i === 0)))));
  }
  // duas opções (toque, mouse, teclado 1/2 ou setas+Enter, controle)
  choice(opts, cb) {
    const S = this, cam = S.cameras.main, W = cam.width, H = cam.height, bs = []; let sel = 0, done = !1;
    const fin = i => { if (done) return; done = !0; bs.forEach(b => b.destroy()); S.input.keyboard?.off("keydown", kd); cb(i) };
    const paint = () => bs.forEach((b, i) => b.list[0].setFillStyle(i === sel ? 0x6a4a1c : 0x241a10, .95));
    opts.forEach((t, i) => {
      const y = H * .18 + i * 64, bg = S.add.rectangle(0, 0, Math.min(460, W * .8), 50, 0x241a10, .95).setStrokeStyle(2, 0xd8b060),
        tx = S.add.text(0, 0, t, { fontFamily: "Georgia, serif", fontSize: "18px", color: "#f6e6c0" }).setOrigin(.5),
        c = S.add.container(W / 2, y, [bg, tx]).setDepth(2e4 + 5).setScrollFactor(0);
      bg.setInteractive({ useHandCursor: !0 }).on("pointerdown", () => fin(i)).on("pointerover", () => { sel = i; paint() }); bs.push(c);
    });
    const kd = e => { const c = e.code; if (c === "Digit1") fin(0); else if (c === "Digit2") fin(1); else if (/Arrow(Up|Down)|KeyW|KeyS/.test(c)) { sel = 1 - sel; paint() } else if (/Enter|Space|KeyE/.test(c)) fin(sel) };
    S.input.keyboard?.on("keydown", kd); paint();
    // controle: direcional ou analógico troca a opção, A confirma (ignora o A que ainda estava apertado do diálogo)
    let pv = { m: 0, a: !!S.padState()?.a }; const pu = () => { if (done) return; const P = S.padState(); if (P) { const m = Math.abs(P.y) > .6 ? 1 : 0; if (m && !pv.m) { sel = 1 - sel; paint() } if (P.a && !pv.a) fin(sel); pv = { m, a: P.a } } S.time.delayedCall(50, pu) }; pu();
  }
  // ── memórias do rei adulto ──────────────────────────────────────────────────────────────────────
  startMemory() {
    const S = this, M = S.M, U = __VL.ui, m = S.mode, t = { mem1: ["mem1", "memsub1"], mem2: ["mem2", "memsub2"], mem3: ["mem3", "memsub3"] }[m];
    S.state = { mem: 1 }; S.busy = !0;
    S.hint.setText(S.keysHint()); S.time.delayedCall(9000, () => S.hint.setText(""));
    const go = () => S.titleCard(__vT(U[t[0]]), __vT(U[t[1]]), () => S["begin_" + m]());
    S.time.delayedCall(400, go);
  }
  queen(x, y) { const S = this; const q = S.add.sprite(x, y, "vk-elyndra-queen-idle", 0).setOrigin(.5, .99).setScale(__vScale(S, "vk-aelric-king-idle", "king") * .96); q.play("vk-q-idle"); q.setDepth(y); return q }
  /* ══ p216.145: a festa da colheita (bandeirinhas, lanternas de papel, roda de dança no poço, fogueira) ══ */
  festa() {
    const S = this, VM = S.cache.json.get("vk-vill") || {}; try { typeof __FX !== "undefined" && __FX.tex(S) } catch (e) {}
    if (!S.anims.exists("torch-flame-burn") && S.textures.exists("torch-flame")) S.anims.create({ key: "torch-flame-burn", frames: S.anims.generateFrameNumbers("torch-flame", { start: 0, end: S.textures.get("torch-flame").frameTotal > 10 ? 15 : 5 }), frameRate: 14, repeat: -1 });
    // varais de bandeirinhas presos no alto dos quatro postes de luz da praça, cruzando sobre o poço
    const P = [[1460, 816], [1740, 816], [1735, 996], [1470, 996]];
    S.buntS = [[P[0], P[1], 24], [P[3], P[2], 24], [P[0], P[2], 34], [P[1], P[3], 34]];
    S.buntG = S.add.graphics().setDepth(8990); S.lants = [];
    S.buntS.forEach(([a, b], si) => { const L = Math.hypot(b[0] - a[0], b[1] - a[1]); for (let d = 34; d < L - 20; d += 52) { const t = d / L, g = S.add.image(0, 0, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffb050).setScale(.11).setAlpha(0).setDepth(9003); S.lants.push({ si, t, g, c: [0xff6040, 0xffd060, 0xff9a30][S.lants.length % 3] }) } });
    /* p216.163: as bandeirinhas eram um Graphics redesenhado: o Phaser emitia ~140 chamadas de desenho por quadro só
       para elas (o resto da vila inteira usa ~7). Agora são pintadas num canvas (1 imagem), repintado ~10×/s. */
    const BX = 1430, BY = 800, BW = 340, BH = 260, bk = "vk-bunt-" + Date.now(), bt = S.textures.createCanvas(bk, BW, BH), bc = bt.getContext();
    S.buntG.destroy(); S.buntG = S.add.image(BX, BY, bk).setOrigin(0).setDepth(8990); S.__buntK = bk;
    const hx = c => "#" + c.toString(16).padStart(6, "0");
    S.drawBunt = tm => {
      const G = bc, COL = [0xc8323c, 0xf2c94c, 0x3c78c8, 0x4caf50, 0xf4ecda]; G.clearRect(0, 0, BW, BH);
      const pt = (si, t) => { const [[ax, ay], [bx, by], sag] = S.buntS[si], w = Math.sin(tm / 900 + si) * 2; return [ax + (bx - ax) * t - BX, ay + (by - ay) * t + Math.sin(Math.PI * t) * (sag + w) - BY] };
      S.buntS.forEach((sd, si) => {
        G.strokeStyle = "rgba(58,42,26,.9)"; G.lineWidth = 2; G.beginPath(); for (let k = 0; k <= 24; k++) { const [x, y] = pt(si, k / 24); k ? G.lineTo(x, y) : G.moveTo(x, y) } G.stroke();
        const L = Math.hypot(sd[1][0] - sd[0][0], sd[1][1] - sd[0][1]);
        for (let d = 10, n = 0; d < L - 8; d += 17, n++) { const [x, y] = pt(si, d / L), f = Math.sin(tm / 260 + n * 1.7) * 1.6; G.fillStyle = hx(COL[(n + si) % 5]); G.beginPath(); G.moveTo(x - 6, y); G.lineTo(x + 6, y); G.lineTo(x + f, y + 13); G.closePath(); G.fill(); G.strokeStyle = "rgba(42,26,16,.5)"; G.lineWidth = 1; G.stroke() }
      });
      for (const l of S.lants) { const [x, y] = pt(l.si, l.t); G.fillStyle = "#3a2a1a"; G.fillRect(x - 1, y, 2, 4); G.fillStyle = hx(S.__lit ? l.c : 0xd8c8a0); G.beginPath(); G.roundRect ? G.roundRect(x - 6, y + 4, 12, 14, 4) : G.rect(x - 6, y + 4, 12, 14); G.fill(); G.strokeStyle = "rgba(90,58,32,.8)"; G.lineWidth = 1; G.stroke();
        if (S.__lit) { G.fillStyle = "rgba(255,244,192,.95)"; G.fillRect(x - 2, y + 7, 4, 8) } l.g.setPosition(x + BX, y + BY + 11) }
      bt.refresh();
    };
    S.drawBunt(0);
    // roda de dança em volta do poço: camponeses de mãos dadas, pulinho no passo
    const keys = Object.keys(VM).filter(k => /^camp-/.test(k) && VM[k].walk && !VM[k].kid && !VM[k].farm && !/^camp-moca-[12]$/.test(k));
    S.dancers = []; S.danceA = 0;
    for (let i = 0; i < 6 && keys.length; i++) { const k = keys[i % keys.length], t = "vkv-" + k; if (!S.textures.exists(t)) continue;
      const d = S.add.sprite(1600, 925, t, 0).setOrigin(.5, .99).setScale(__vScale(S, t, "adult")); S.anims.exists("vkv-m-" + k) && d.play({ key: "vkv-m-" + k, timeScale: 1.25 }); d.ph = i / 6 * Math.PI * 2; S.dancers.push(d) }
    // fogueira da festa (acesa de dia, cresce quando as lanternas acendem)
    const fx = 1790, fy = 950; S.block(fx - 18, fy - 12, fx + 18, fy + 2);
    S.textures.exists("hub-campfire") && S.add.image(fx, fy, "hub-campfire").setOrigin(.5, 1).setDepth(fy - 2);
    S.bonfire = S.textures.exists("torch-flame") ? S.add.sprite(fx, fy - 6, "torch-flame", 0).setOrigin(.5, 1).setScale(2.4).setDepth(fy).play("torch-flame-burn") : null;
    S.bonGlow = S.add.image(fx, fy - 14, "light").setBlendMode(j.BlendModes.ADD).setTint(0xff9a40).setScale(.7).setAlpha(.35).setDepth(9002);
    S.tweens.add({ targets: S.bonGlow, alpha: { from: .25, to: .45 }, duration: 380, yoyo: !0, repeat: -1 });
    S.events.on("update", S.__festaUpd = (t, dt) => {
      if (!S.dancers) return; S.danceA += dt / 1000 * .55; (S.__bf = (S.__bf || 0) + 1) % 6 || S.drawBunt(t);
      for (const d of S.dancers) { const a = S.danceA + d.ph, x = 1600 + Math.cos(a) * 80, y = 922 + Math.sin(a) * 52; d.setFlipX(-Math.sin(a) < 0).setPosition(x, y - Math.abs(Math.sin(t / 150 + d.ph)) * 3).setDepth(y) }
    });
  }
  festaOff() { const S = this; S.__festaUpd && S.events.off("update", S.__festaUpd); S.__festaUpd = null;   // sem a função, off() tiraria TODOS os "update" da cena (relógio e animações param)
    for (const d of S.dancers || []) d.destroy(); S.dancers = null; S.buntG?.destroy(); S.__buntK && S.textures.exists(S.__buntK) && S.textures.remove(S.__buntK); for (const l of S.lants || []) l.g.destroy(); S.lants = []; }
  /* som solto de um ambiente (ElevenLabs) tocado na hora certa, no canal de AMBIENTE */
  amb1(file, vol = 1) {
    const E = this.game.audioEngine; if (!E?.ctx || !E.ambientBus) return;
    fetch("assets/audio/ambient/bioma/" + file).then(r => r.arrayBuffer()).then(a => new Promise((ok, ko) => E.ctx.decodeAudioData(a, ok, ko))).then(b => { const s = E.ctx.createBufferSource(), g = E.ctx.createGain(); s.buffer = b; g.gain.value = vol; s.connect(g); g.connect(E.ambientBus); s.start() }).catch(() => {});
  }
  /* abertura: o Rei velho narra sobre a vila enquanto a câmera passa pelo moinho, pela praça em festa e pelo castelo */
  opening(done) {
    const S = this, cam = S.cameras.main, LW = S.LW, LH = S.LH, sp = S.M.spots;
    const top = S.add.rectangle(LW / 2, 0, LW, 52, 0).setOrigin(.5, 0), bot = S.add.rectangle(LW / 2, LH, LW, 30, 0).setOrigin(.5, 1); S.ui.addAt([top, bot], 0);
    S.objBg?.setVisible(!1); cam.stopFollow(); cam.centerOn(sp.millLever[0] + 120, sp.millLever[1] - 40);
    S.time.delayedCall(300, () => cam.pan(sp.festival[0], sp.festival[1] + 40, 9000, "Sine.easeInOut", !0, (c, p) => { p >= 1 && cam.pan(sp.gate[0], (S.M.wallH || 192) + 120, 6000, "Sine.easeInOut") }));
    S.time.delayedCall(2200, () => S.amb1("festa-e0.mp3", .8));
    S.say("a0_open", () => {
      cam.pan(S.hero.x, S.hero.y, 1100, "Sine.easeInOut", !0, (c, p) => { if (p < 1) return; cam.startFollow(S.hero, !0, .12, .12); S.objBg?.setVisible(!0);
        S.tweens.add({ targets: [top, bot], alpha: 0, duration: 500, onComplete: () => { top.destroy(); bot.destroy() } }); done() });
    });
  }
  /* entardecer: as lanternas da praça acendem uma a uma, a fogueira cresce, o povo comemora… e o sino toca */
  lanterns(done) {
    const S = this, cam = S.cameras.main, sp = S.M.spots; if (!S.lants?.length) { done(); return }
    S.busy = !0; S.setObj(null); cam.fadeOut(700);
    S.time.delayedCall(720, () => {
      S.night.fillColor = 0x2a1840; S.night.fillAlpha = .42;
      S.hero.setPosition(1600, 1060); S.npcs.mira?.setPosition(1560, 1066).setVisible(!0);
      cam.fadeIn(700); cam.stopFollow(); cam.pan(1600, 920, 900, "Sine.easeInOut");
      S.lants.forEach((l, i) => S.time.delayedCall(900 + i * 140, () => { S.__lit = 1; S.tweens.add({ targets: l.g, alpha: { from: 0, to: .7 }, duration: 260 }); S.tweens.add({ targets: l.g, alpha: .45, duration: 700 + Math.random() * 500, yoyo: !0, repeat: -1, delay: 300 }) }));
      const tLit = 900 + S.lants.length * 140;
      S.time.delayedCall(tLit, () => { S.bonfire && S.tweens.add({ targets: S.bonfire, scale: 3.6, duration: 700 }); S.tweens.add({ targets: S.bonGlow, scale: 1.4, duration: 700 }); S.amb1("festa-e0.mp3", 1); S.amb1("festa-e5.mp3", .8);
        S.say("a1_lanterns", () => {
          S.game.audioEngine?.startAmbience?.("invasao"); S.amb1("invasao-e1.mp3", 1.1); S.time.delayedCall(900, () => S.amb1("invasao-e3.mp3", 1));
          cam.shake(700, .004); S.tweens.add({ targets: S.night, fillAlpha: .6, duration: 1200 });
          S.time.delayedCall(1500, () => { cam.startFollow(S.hero, !0, .12, .12); S.busy = !1; done() });
        });
      });
    });
  }
  /* incêndio: chamas animadas em cachos, brasas subindo e fumaça escura — por cima da noite, para brilhar */
  fire(x, y) {
    const S = this; try { typeof __FX !== "undefined" && __FX.tex(S) } catch (e) {}
    if (!S.anims.exists("torch-flame-burn") && S.textures.exists("torch-flame")) S.anims.create({ key: "torch-flame-burn", frames: S.anims.generateFrameNumbers("torch-flame", { start: 0, end: S.textures.get("torch-flame").frameTotal > 10 ? 15 : 5 }), frameRate: 14, repeat: -1 });
    const R = Math.random;
    if (S.textures.exists("torch-flame")) for (let i = 0; i < 4; i++) { const f = S.add.sprite(x + (i - 1.5) * 16 + (R() - .5) * 8, y + (R() - .5) * 10, "torch-flame", 0).setOrigin(.5, 1).setScale(2.2 + R() * 1.4).setDepth(9001).setAlpha(.95); f.play({ key: "torch-flame-burn", randomFrame: !0, timeScale: .8 + R() * .5 }) }
    const g = S.add.image(x, y - 20, "light").setTint(0xff7a20).setBlendMode(j.BlendModes.ADD).setScale(1.3).setAlpha(.5).setDepth(9002);
    S.tweens.add({ targets: g, alpha: { from: .32, to: .55 }, scale: { from: 1.2, to: 1.4 }, duration: 260 + R() * 200, yoyo: !0, repeat: -1 });
    try {
      S.textures.exists("fx2-smoke") && S.add.particles(x, y - 50, "fx2-smoke", { frequency: 260, lifespan: { min: 2200, max: 3200 }, speedY: { min: -40, max: -24 }, speedX: { min: -8, max: 14 }, scale: { start: .9, end: 2.6 }, alpha: { start: .38, end: 0 }, tint: 0x1a1414, x: { min: -30, max: 30 } }).setDepth(9001);
      S.textures.exists("fx2-dot") && S.add.particles(x, y - 30, "fx2-dot", { frequency: 120, lifespan: { min: 900, max: 1600 }, speedY: { min: -90, max: -40 }, speedX: { min: -25, max: 25 }, scale: { start: .5, end: 0 }, alpha: { start: 1, end: 0 }, tint: [0xffd060, 0xff8020], blendMode: "ADD", x: { min: -30, max: 30 } }).setDepth(9003);
    } catch (e) {}
  }
  walkTo(spr, x, y, ms, animW, animI, cb) { const S = this; animW && spr.play(animW, !0);
    let P = null; try { P = S.coll && S.pathTo(spr.x, spr.y, x, y) } catch (e) {} if (!P || !P.length) P = [[x, y]];
    let tot = 0, px = spr.x, py = spr.y; const L = P.map(([qx, qy]) => { const d = Math.hypot(qx - px, qy - py); px = qx; py = qy; tot += d; return d }); tot = tot || 1;
    const step = i => { if (i >= P.length || !spr.active) { animI && spr.active && spr.play(animI, !0); cb?.(); return } const [qx, qy] = P[i]; spr.setFlipX(qx < spr.x);
      S.tweens.add({ targets: spr, x: qx, y: qy, duration: Math.max(60, ms * L[i] / tot), onUpdate: () => spr.setDepth(spr.y), onComplete: () => step(i + 1) }) }; step(0) }
  crowd(n, cx, cy, rx, ry, opt = {}) {
    const S = this, VM = S.cache.json.get("vk-vill") || {}, keys = Object.keys(VM).filter(k => /^(camp-|menino-)/.test(k)), R = Math.random, out = [];
    for (let i = 0; i < n; i++) {
      const KK = opt.keys || keys, k = KK[Math.floor(R() * KK.length)], f = VM[k], x = cx + (R() - .5) * 2 * rx, y = cy + (R() - .5) * 2 * ry;
      const s = S.add.sprite(x, y, "vkv-" + k, 0).setOrigin(.5, .99).setScale(__vScale(S, "vkv-" + k, f.kid ? "kid" : "adult") * (.95 + R() * .1)).setFlipX(R() < .5).setDepth(y);
      s.play({ key: "vkv-i-" + k, startFrame: Math.floor(R() * Math.max(1, f.idle - 1)) }); s.vk = k; s.vf = f;
      if (opt.weak && R() < .35) { s.setAngle(R() < .5 ? 88 : -88).setOrigin(.5, .7); s.anims.stop() }    // caídos pela névoa
      opt.tint && s.setTint(opt.tint); out.push(s);
    }
    return out;
  }
  // 1) A Névoa: o rei atravessa o reino cinzento até os portões, onde o povo morre do lado de fora
  begin_mem1() {
    const S = this, sp = S.M.spots; S.hero.setPosition(1600, 1500); S.busy = !1;
    S.crowd(34, 1600, 330, 260, 70, { weak: !0, tint: 0xb8bcc4 });
    S.farmer = S.crowd(1, 1560, 1180, 1, 1, { tint: 0xc8ccd4, keys: ["camp-lavrador-0"] })[0];
    S.council = S.add.sprite(1500, 250, "vkv-camp-lavrador-2", 0).setOrigin(.5, .99).setScale(__vScale(S, "vkv-camp-lavrador-2")).setTint(0xd0c8ff).setDepth(250);
    S.council.play("vkv-i-camp-lavrador-2");
    S.qn = S.queen(1700, 252); S.qn.setFlipX(!0);
    S.say("m1_start", () => { S.state.m = 1; S.setObj("o_gates2") });
  }
  // 2) A Voz: o enigma de luz no templo e a oração no altar
  begin_mem2() {
    const S = this, sp = S.M.spots; S.busy = !1; S.hero.setPosition(sp.start[0], sp.start[1]);
    S.mirrors = sp.mirrors.map(([x, y], i) => { const g = S.add.graphics().setDepth(y); const base = S.add.image(x, y, "vk-tprops", "col").setOrigin(.5, 1).setScale(.5).setDepth(y - 1); return { x, y, g, aim: 1 + (i % 2), i } });
    S.beam = S.add.graphics().setDepth(8800).setBlendMode(j.BlendModes.ADD);
    // cada espelho mira em um de três alvos; a corrente certa leva a luz do sol ao altar
    S.mTargets = [[sp.mirrors[1], [700, 300], [1400, 400]], [sp.mirrors[2], [1350, 950], [1220, 260]], [sp.altar, [400, 1000], [1200, 1000]]];
    S.drawBeam(); S.state.m = 1; S.setObj("o_mirror");
  }
  drawBeam() {
    const S = this, sp = S.M.spots, b = S.beam; b.clear();
    let from = sp.sun, ok = !0, path = [sp.sun, sp.mirrors[0]];
    for (let i = 0; i < 3; i++) { const m = S.mirrors[i], tgt = S.mTargets[i][m.aim]; path.push(tgt); if (m.aim !== 0) { ok = !1; break } }
    for (let i = 0; i < path.length - 1; i++) { const [a, c] = [path[i], path[i + 1]]; b.lineStyle(10, 0xffe2a0, .18).lineBetween(a[0], a[1], c[0], c[1]); b.lineStyle(3, 0xfff4d0, .8).lineBetween(a[0], a[1], c[0], c[1]) }
    for (const m of S.mirrors) { m.g.clear(); const tgt = S.mTargets[m.i][m.aim], ang = Math.atan2(tgt[1] - m.y, tgt[0] - m.x); m.g.fillStyle(0x7a5a20, 1).fillRect(m.x - 3, m.y - 60, 6, 40); m.g.fillStyle(0xd8b050, 1).fillCircle(m.x, m.y - 66, 14); m.g.fillStyle(0xfff6d8, 1).fillCircle(m.x + Math.cos(ang) * 4, m.y - 66 + Math.sin(ang) * 4, 9) }
    if (ok && !S.state.lit) { S.state.lit = 1; S.cameras.main.flash(500, 255, 240, 200); S.altarGlow = S.add.image(sp.altar[0], sp.altar[1] - 60, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffe0a0).setScale(1.2).setAlpha(.6).setDepth(8801); S.setObj("o_pray") }
  }
  // 3) A Noite das Portas: o eco, os portões abertos, as sombras e o sacrifício
  begin_mem3() {
    const S = this, M = S.M; S.busy = !0; S.hero.setPosition(M.gateX - 60, M.wallH + 120); S.face = 1;
    S.people = S.crowd(36, M.gateX, M.wallH + 420, 300, 120);
    S.qn = S.queen(M.gateX + 70, M.wallH + 120); S.qn.setFlipX(!0);
    S.cameras.main.pan(M.gateX, M.wallH + 200, 600);
    S.time.delayedCall(700, () => S.say("m3_echo", () => {
      // os grandes portões se abrem (vão escuro por cima da madeira) e o povo entra
      const open = S.add.rectangle(M.gateX, M.wallH, 140, 120, 0x0c0a12, 1).setOrigin(.5, 1).setDepth(M.wallH - 1).setAlpha(0);
      S.tweens.add({ targets: open, alpha: 1, duration: 900 }); S.cameras.main.shake(500, .003); S.game.audioEngine?.sfx?.("sfx-door");
      S.people.forEach((p, i) => S.time.delayedCall(300 + i * 90, () => { S.walkTo(p, M.gateX + (Math.random() - .5) * 60, M.wallH + 10, 2600 + Math.random() * 900, "vkv-m-" + p.vk, null, () => S.tweens.add({ targets: p, alpha: 0, duration: 300 })) }));
      S.tweens.add({ targets: S.night, fillAlpha: .42, duration: 3000 });
      S.time.delayedCall(4200, () => S.say("m3_child", () => S.riseShades()));
    }));
  }
  riseShades() {
    const S = this, M = S.M; S.cameras.main.shake(900, .008); S.cameras.main.flash(300, 120, 0, 40);
    S.cracks = S.add.graphics().setDepth(-9000);
    for (let i = 0; i < 9; i++) { let x = M.gateX + (Math.random() - .5) * 500, y = M.wallH + 120 + Math.random() * 320; S.cracks.lineStyle(4, 0xa02040, .9); S.cracks.beginPath(); S.cracks.moveTo(x, y); for (let k = 0; k < 6; k++) { x += (Math.random() - .5) * 70; y += (Math.random() - .5) * 40; S.cracks.lineTo(x, y) } S.cracks.strokePath() }
    S.time.delayedCall(800, () => S.say("m3_rise", () => {
      S.busy = !1; S.state.fight = 1; S.hp = S.maxHp = 8; S.kills = 0; S.setObj("o_defend", " (0/10)");
      const wave = () => { if (!S.state.fight) return; if (S.enemies.filter(e => !e.dead).length < 4) S.spawnShade(); S.time.delayedCall(1700, wave) }; wave();
    }));
  }
  spawnShade() {
    const S = this, M = S.M, x = M.gateX + (Math.random() - .5) * 520, y = M.wallH + 150 + Math.random() * 300;
    const s = S.add.sprite(x, y, "vk-shade", 0).setOrigin(.5, .9).setScale(.75).setAlpha(0); s.play("vk-s-walk"); S.tweens.add({ targets: s, alpha: 1, duration: 500 });
    const gl = S.add.image(x, y - 30, "light").setTint(0xa01040).setBlendMode(j.BlendModes.ADD).setScale(.45).setAlpha(.5).setDepth(y - 1); s.on("destroy", () => gl.destroy()); { const fU = () => { if (gl.active && s.active) gl.setPosition(s.x, s.y - 30).setAlpha(s.alpha * .5); else S.events.off("update", fU) }; S.events.on("update", fU) };
    const e = { s, hp: 2, shade: !0, cd: 900, kx: 0, stun: 0, onDie: () => { S.kills++; S.setObj("o_defend", ` (${Math.min(10, S.kills)}/10)`); S.kills >= 10 && S.absorb() } }; S.enemies.push(e); return e;
  }
  updQueen(dtMs) {
    const S = this, q = S.qn; if (!q || !S.state.fight) return; q.cd = (q.cd || 0) - dtMs;
    const tgt = S.enemies.filter(e => !e.dead).sort((a, b) => Math.hypot(a.s.x - q.x, a.s.y - q.y) - Math.hypot(b.s.x - q.x, b.s.y - q.y))[0];
    if (!tgt) return; const d = Math.hypot(tgt.s.x - q.x, tgt.s.y - q.y); q.setFlipX(tgt.s.x < q.x); q.setDepth(q.y);
    if (d > 60) { const sp = 90 * dtMs / 1000; S.move(q, (tgt.s.x - q.x) / d * sp, (tgt.s.y - q.y) / d * sp, !1); q.anims.currentAnim?.key !== "vk-q-walk" && q.play("vk-q-walk") }
    else if (q.cd <= 0) { q.cd = 1400; q.play("vk-q-atk", !0); q.once("animationcomplete", () => q.play("vk-q-idle")); S.time.delayedCall(250, () => { if (!tgt.dead) S.hitEnemy(tgt) }) }
    // de tempos em tempos protege o rei com o escudo mágico
    if ((S.shieldCd = (S.shieldCd || 6000) - dtMs) <= 0) { S.shieldCd = 9000; const fx = S.add.sprite(S.hero.x, S.hero.y - 30, "vk-elyndra-queen-shield", 0).setDepth(S.hero.y + 2).setScale(1.2); fx.play("vk-q-shield"); fx.once("animationcomplete", () => fx.destroy()); S.inv = Math.max(S.inv, 1500) }
  }
  absorb() {
    const S = this, M = S.M, H = S.hero; if (S.state.absorb) return; S.state.absorb = 1; S.state.fight = 0; S.busy = !0; S.setObj(null);
    for (const e of S.enemies) if (!e.dead) { e.dead = !0; S.tweens.add({ targets: e.s, x: H.x, y: H.y - 30, alpha: 0, scale: .2, duration: 1600, onComplete: () => e.s.destroy() }) }
    S.say("m3_absorb", () => {
      H.play("vk-ak-special", !0); S.cameras.main.shake(1600, .01);
      for (let i = 0; i < 70; i++) { const a = Math.random() * 6.28, r = 200 + Math.random() * 260, p = S.add.image(H.x + Math.cos(a) * r, H.y - 30 + Math.sin(a) * r * .6, "light").setTint(0x6a1040).setBlendMode(j.BlendModes.ADD).setScale(.15 + Math.random() * .15).setDepth(9100); S.tweens.add({ targets: p, x: H.x, y: H.y - 30, alpha: 0, duration: 900 + Math.random() * 900, delay: Math.random() * 600, onComplete: () => p.destroy() }) }
      S.time.delayedCall(2100, () => { S.cameras.main.flash(900, 255, 255, 255); S.cracks?.destroy(); S.tweens.add({ targets: S.night, fillAlpha: .3, duration: 1500 });
        S.walkTo(S.qn, H.x + 50, H.y + 6, 800, "vk-q-walk", "vk-q-talk", () => S.say("m3_end", () => { S.cameras.main.fadeOut(1400); S.time.delayedCall(1500, () => { S.cameras.main.setBackgroundColor(0x000000); S.children.list.forEach(o => o !== S.ui && o.setVisible?.(!1)); S.cameras.main.fadeIn(400); S.say("m3_hero", () => S.finishMemory()) }) })) });
    });
  }
  memTriggers() {
    const S = this, st = S.state, sp = S.M.spots, U = __VL.ui, H = S.hero;
    if (S.mode === "mem1") {
      if (st.m === 1 && !st.farmer && S.near2(S.farmer.x, S.farmer.y, 90)) { st.farmer = 1; S.say("m1_farmer") }
      if (st.m === 1 && H.y < S.M.wallH + 300 && Math.abs(H.x - S.M.gateX) < 260) { st.m = 2; S.busy = !0; S.auto = [S.M.gateX, S.M.wallH + 120]; S.autoCb = () => { S.face = 1; S.qn.play("vk-q-talk"); S.say("m1_gate", () => S.finishMemory()) } }
    }
    if (S.mode === "mem2") {
      if (!st.lit) for (const m of S.mirrors) if (S.near2(m.x, m.y, 70)) S.offer(m.x, m.y - 60, __vT(U.turn), () => { m.aim = (m.aim + 1) % 3; S.game.audioEngine?.sfx?.("sfx-ui-tab"); S.drawBeam() });
      if (st.lit && !st.prayed && S.near2(sp.altar[0], sp.altar[1], 110)) S.offer(sp.altar[0], sp.altar[1] - 40, __vT(U.pray), () => {
        st.prayed = 1; S.hero.play("vk-ak-idle2"); S.cameras.main.flash(300, 40, 0, 30);
        S.say("m2_pray", () => { S.qn = S.queen(sp.queen[0], sp.queen[1]); S.walkTo(S.qn, sp.altar[0] + 60, sp.altar[1] + 70, 2400, "vk-q-walk", "vk-q-talk", () => S.say("m2_queen", () => S.finishMemory())) });
      });
    }
  }
  finishMemory() {
    const S = this, k = { mem1: "m1", mem2: "m2", mem3: "m3" }[S.mode]; __vSet({ [k]: 1 });
    try { window.__chronAdd?.(__vT(__VL.ui[S.mode]), __vT(__VL.ui["memsub" + S.mode.slice(3)])) } catch (e) { }
    S.titleCard(__vT(__VL.ui.end), "", () => { S.cameras.main.fadeOut(900); S.time.delayedCall(950, () => { const cb = S.onDone; S.scene.stop(); cb?.() }) });
  }
  // ── atos ───────────────────────────────────────────────────────────────────────────────────────
  toAct2(skipTalk) {
    const S = this, sp = S.M.spots; S.busy = !0; S.state.a1 = 4;
    S.cameras.main.fadeOut(800); S.time.delayedCall(820, () => {
      S.setNight(!0);
      for (const id in S.npcs) if (id !== "mira" && id !== "bram") S.npcs[id].setVisible(!1);
      S.hideVillagers();
      // p216.146: na frente do poço (antes a Mira ficava escondida atrás dele e o herói nascia dentro)
      S.npcs.mira.setPosition(sp.festival[0] - 50, sp.festival[1] + 92).setVisible(!0); S.npcs.bram.setPosition(sp.festival[0] + 55, sp.festival[1] + 92);
      S.hero.setPosition(sp.festival[0], sp.festival[1] + 130);
      // fogo nas plantações e casas
      S.festaOff(); S.game.audioEngine?.startAmbience?.("invasao");
      for (const [x, y] of [[300, 1900], [600, 1950], [900, 1870], [1095, 585], [2105, 575], [2380, 1345], [1880, 1345], [2100, 1700], [1430, 680], [1790, 680], [1470, 1060]]) S.fire(x, y);   // p216.146: nas plantações e nos TELHADOS (antes ficavam na porta, em cima de quem estava preso)
      for (const [x, y] of []) { const f = S.add.image(x, y, "light").setTint(0xff7a20).setBlendMode(j.BlendModes.ADD).setScale(1.6).setAlpha(.7).setDepth(9002); S.tweens.add({ targets: f, alpha: { from: .45, to: .85 }, scale: { from: 1.4, to: 1.8 }, duration: 260 + Math.random() * 200, yoyo: !0, repeat: -1 }) }
      S.cameras.main.fadeIn(700); S.busy = !1;
      S.titleCard(__vT(__VL.ui.act2), "", () => S.say("a2_alarm", () => S.startRaid()));
    });
  }
  startRaid() {
    const S = this, sp = S.M.spots; S.state.a2 = 1; S.hp = S.maxHp; S.saved = 0; S.runners = []; S.saidRescue = S.saidRescue || !1;
    S.npcs.mira.setVisible(!1); S.npcs.bram.setVisible(!1);
    const tex = [["vkv-camp-lavrador-1", "vkv-i-camp-lavrador-1", "vkv-m-camp-lavrador-1"], ["vkv-camp-moca-0", "vkv-i-camp-moca-0", "vkv-m-camp-moca-0"], ["vkv-camp-rapaz-1", "vkv-i-camp-rapaz-1", "vkv-m-camp-rapaz-1"], ["menino", "vk-tico-idle", "vk-tico-walk"]];
    S.rescueNpcs = sp.rescue.slice(0, 4).map(([x, y], i) => { const s = S.add.sprite(x, y, tex[i][0], 0).setOrigin(.5, .99).setScale(__vScale(S, tex[i][0], i === 3 ? "kid" : "adult")); s.play(tex[i][1]); return { s, i, walk: tex[i][2] } });
    S.setObj("o_rescue", " (0/4)");
    const waves = () => { if (S.state.a2 !== 1) return; const alive = S.enemies.filter(e => !e.dead).length; if (alive < 5) { const [rx, ry] = sp.raidFrom; S.spawnRaider(rx + (Math.random() - .5) * 500, ry - 300 + Math.random() * 200) } S.time.delayedCall(4200, waves) };
    for (let i = 0; i < 3; i++) S.spawnRaider(sp.raidFrom[0] - 300 + i * 220, sp.raidFrom[1] - 420); waves();
  }
  checkRescue() {
    const S = this; if (S.saved === 2 && !S.chief) { const [x, y] = S.M.spots.raidFrom; S.chief = S.spawnRaider(x - 600, y - 500, !0); S.chief.onDie = () => { S.chiefDown = !0; S.checkRescue() }; S.cameras.main.pan(S.chief.s.x, S.chief.s.y, 700, "Sine.easeInOut", !0); S.busy = !0; S.time.delayedCall(800, () => { S.busy = !1; S.say("a2_chief", () => { S.cameras.main.pan(S.hero.x, S.hero.y, 400); S.setObj("o_chief") }) }) }
    if (S.saved >= 4 && S.chiefDown) { S.state.a2 = 2; S.setObj("o_well"); for (const e of S.enemies) if (!e.dead) { e.dead = !0; S.tweens.add({ targets: e.s, alpha: 0, duration: 800, onComplete: () => e.s.destroy() }) } }
    else if (S.saved >= 4 && S.chief && !S.chiefDown) S.setObj("o_chief");
  }
  restartAct2() {
    const S = this; for (const e of S.enemies) e.s?.destroy(); S.enemies = []; S.chief = null; S.chiefDown = !1; (S.rescueNpcs || []).forEach(r => r.s.destroy()); S.rescueNpcs = null; S.runners = [];
    S.dead = !1; S.hero.setPosition(S.M.spots.festival[0], S.M.spots.festival[1] + 130); S.cameras.main.fadeIn(600); S.startRaid();
  }
  toAct3() {
    const S = this, sp = S.M.spots; S.state.a2 = 3; S.busy = !0;
    S.cameras.main.fadeOut(700); S.time.delayedCall(720, () => {
      const g = [["elf-1", "vk-mira-idle", "vk-mira-walk"], ["vkv-camp-rapaz-1", "vkv-i-camp-rapaz-1", "vkv-m-camp-rapaz-1"], ["vkv-camp-moca-3", "vkv-i-camp-moca-3", "vkv-m-camp-moca-3"]];
      S.followers = g.map(([t, a, w], i) => { const s = S.add.sprite(S.hero.x - 40 * (i + 1), S.hero.y + 10, t, 0).setOrigin(.5, .99).setScale(__vScale(S, t)); s.play(a); s.idA = a; s.wkA = w; return s });
      S.cameras.main.fadeIn(600); S.busy = !1; S.titleCard(__vT(__VL.ui.act3), "", () => { S.state.a3 = 1; S.setObj("o_gate") });
      S.spawnRaider(sp.raidFrom[0] - 900, sp.raidFrom[1] - 900);
    });
  }
  gateScene() {
    const S = this, sp = S.M.spots, H = S.hero; S.busy = !0; S.setObj(null);
    for (const e of S.enemies) if (!e.dead) { e.dead = !0; e.s.setVisible(!1) }
    S.auto = [sp.gate[0], S.M.wallH + 70]; S.autoCb = () => {
      S.face = 1; S.busy = !0;
      const king = S.add.sprite(sp.wallTop[0] + 70, sp.wallTop[1] + 40, "vk-aelric-king-idle", 0).setOrigin(.5, 1).setScale(__vScale(S, "vk-aelric-king-idle", "king")).setTint(0x101018).setDepth(5e3); king.play("vk-k-idle");
      S.cameras.main.pan(sp.gate[0], S.M.wallH - 20, 900, "Sine.easeInOut");
      S.time.delayedCall(1000, () => S.say("a3_gates", () => {
        const rope = S.add.rectangle(H.x + 10, S.M.wallH - 150, 3, 10, 0x8a6a3c).setOrigin(.5, 0).setDepth(6e3);
        S.tweens.add({ targets: rope, height: H.y - (S.M.wallH - 150), duration: 900, onComplete: () => {
          S.tweens.add({ targets: [H, S.hShadow], y: "-=170", duration: 1800, ease: "Sine.easeIn" }); S.tweens.add({ targets: rope, height: 20, duration: 1800 });
          S.time.delayedCall(900, () => { S.cameras.main.fadeOut(1400, 0, 0, 0) });
          S.time.delayedCall(2500, () => { for (const f of S.followers) f.setVisible(!1); S.say("a3_after", () => S.reveal()) });
        } });
      }));
    };
  }
  reveal() {
    const S = this, cam = S.cameras.main;
    S.textures.exists("vh-ground") ? 0 : 0;
    const go = () => {
      const im = S.add.image(cam.width / 2, cam.height / 2, S.textures.exists("vh-ground") ? "vh-ground" : "vk-ground", S.textures.exists("vh-ground") ? (S.textures.get("vh-ground").has("top") || S.textures.get("vh-ground").add("top", 0, 0, 0, 1024, 704), "top") : undefined).setDisplaySize(cam.width, cam.height).setAlpha(0);
      S.ui.add(im); S.ui.sendToBack(im); cam.fadeIn(1200);
      S.tweens.add({ targets: im, alpha: 1, duration: 1800, onComplete: () => S.say("a3_reveal", () => __vDv(S, "dv_prince", () => S.finish())) });
    };
    if (!S.textures.exists("vh-ground")) { S.load.image("vh-ground", "assets/pixel-art/hub/village/ground.png"); S.load.once("complete", go); S.load.start() } else go();
  }
  finish() {
    const S = this; __vSet({ prince: 1 });
    try { window.__chronAdd?.(__vT(["O PRÍNCIPE DE VALDRAK", "THE PRINCE OF VALDRAK", "EL PRÍNCIPE DE VALDRAK"]), __vT(["Aelric viu o pai cumprir a lei dos portões e deixar o povo do lado de fora. Naquela noite jurou nunca fazer igual.", "Aelric watched his father obey the law of the gates and leave the people outside. That night he swore never to do the same.", "Aelric vio a su padre cumplir la ley de las puertas y dejar al pueblo afuera. Esa noche juró no hacer nunca lo mismo."])) } catch (e) { }
    S.titleCard(__vT(__VL.ui.end), "", () => { S.cameras.main.fadeOut(900); S.time.delayedCall(950, () => { const cb = S.onDone; S.scene.stop(); cb?.() }) });
  }
}
function S_VILL(S) { return S.vill || [] }
function Phaser_JD(k) { return !!k && j.Input.Keyboard.JustDown(k) }
window.__valdrakNow = function (cls, onDone, act, mode) {
  const game = window.__DED_GAME; if (!game) return;
  game.scene.getScene("ValdrakAntiga") || game.scene.add("ValdrakAntiga", __ValdrakAntiga, !1);
  game.scene.run("ValdrakAntiga", { classId: cls || window.__heroCls, onDone, act, mode }); game.scene.bringToTop("ValdrakAntiga");
};
/* Refúgio: depois da metade dos selos, o sonho com o Rei (uma vez) e o portal-eco dourado. Cada visita abre UMA etapa:
   o arco do príncipe (≥5 portais), depois as memórias do rei (≥6, ≥7, ≥8) e, com o Rei libertado, o final. */
if (typeof Xt !== "undefined" && !Xt.valdrak_crown) Xt.valdrak_crown = { name: "Coroa de Valdrak", type: "accessory", slot: "accessory", icon: "icon-crys-fortress", minRarity: "LEGENDARY", stats: { maxHp: 8, defense: 4, critChance: 8, maxMana: 20 }, value: 500, desc: "A coroa de Aelric. Pesa como uma promessa cumprida." };
function __vkKingFreed(S, n) { try { const c = JSON.parse(localStorage.getItem("depthgate:collectibles") || "{}"); return n >= __HUBD.length || !!window.__vkForceFinal || Object.keys(c).some(k => /valdrak|fortress|castle/i.test(k)) && n >= __HUBD.length - 1 } catch (e) { return n >= __HUBD.length } }
/* p216.136: no Refúgio não existe mochila (S.inventory) — __hubProg quebrava ali e as missões do Rei nunca abriam.
   Conta os portais concluídos pelo save da campanha: masmorras concluídas, lista de portais e cristais guardados. */
function __vkProg(S) {
  if (S?.inventory) { try { return __hubProg(S).n } catch (e) { } }
  const L = new Set(S?.completedDungeons || []);
  try {
    const c = typeof __cData === "function" ? __cData(S) : null, d = c?.d, sl = c?.sl ?? S?.retSlot ?? 1;
    for (const id of [...(d?.campaign?.completedDungeons || []), ...(d?.completedDungeons || [])]) L.add(id);
    const cls = String(d?.player?.classId || S?.game?.registry?.get("hub:classId") || "").toUpperCase();
    for (const k of ["depthgate:portals:slot_" + sl, cls && "depthgate:portals:" + sl + ":" + cls]) if (k) for (const id of JSON.parse(localStorage.getItem(k) || "[]")) L.add(id);
    const its = [...(d?.player?.items || []), ...Object.values(d?.player?.equipment || {})].filter(Boolean).map((q) => q.id);
    for (const id of __HUBD) if (typeof __CRY !== "undefined" && its.includes(__CRY[id])) L.add(id);
  } catch (e) { }
  return __HUBD.filter((id) => L.has(id)).length;
}
/* p216.166/167: toda a linha de Valdrak (sonho, arco do príncipe, memórias do Rei e final) oculta até o PixelLab
   gerar as animações do Rei redesenhado (andar, correr, atacar, defender). Para reabrir: __VK_KING_OFF = !1. */
const __VK_KING_OFF = !0;
function __vkNext(S) {
  const r = __vkNext0(S); return __VK_KING_OFF && !window.__vkKingTest ? null : r;
}
function __vkNext0(S) {
  const st = __vGet(); let n = __vkProg(S);
  // p216.148: etapa já liberada e não concluída (o jogador entrou e saiu no meio) volta sempre — não depende de recontar
  { const done = { prince: "prince", mem1: "m1", mem2: "m2", mem3: "m3", final: "fin" }; if (st.pend && done[st.pend] && !st[done[st.pend]]) return st.pend }
  if (window.__vkForce) n = Math.max(n, window.__vkForce === !0 ? 9 : window.__vkForce);
  const half = Math.ceil(__HUBD.length / 2);
  if (n < half) return null;
  if (!st.prince) return "prince";
  if (!st.m1) return n >= half + 1 ? "mem1" : null;
  if (!st.m2) return n >= half + 2 ? "mem2" : null;
  if (!st.m3) return n >= half + 3 ? "mem3" : null;
  if (!st.fin) return __vkKingFreed(S, n) ? "final" : null;
  return null;
}
function __vkHub(S) {
  const st = __vGet(), mode = __vkNext(S);
  if (st.crown && !st.crownGiven || window.__vkGiveCrown) S.time.delayedCall(800, () => __vkCrown(S));
  if (!mode) return;
  const cls = String(S.classDef?.id || window.__heroCls || "WARRIOR").toUpperCase();
  const run = (m, after) => { m !== "dream" && __vSet({ pend: m }); S.__busy = !0; S.scene.sleep(); window.__valdrakNow(cls, () => { try { S.scene.wake(); S.__busy = !1 } catch (e) { } after?.() }, 1, m) };
  const portal = () => {
    if (S.__vkPortal) return; const sp = S.M?.spots?.campfire || [512, 458], x = sp[0] + 96, y = sp[1] - 6;
    const p = S.__vkPortal = S.add.sprite(x, y, "hub-portal", 0).setOrigin(.5, 1).setDepth(y).setTint(mode === "final" ? 0xfff0c0 : 0xffd27a).setScale(.9);
    S.anims.exists("hub-portal-a") && p.play("hub-portal-a");
    const gl = S.add.image(x, y - 30, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffc860).setScale(.5).setAlpha(.45).setDepth(y - 1);
    S.tweens.add({ targets: gl, alpha: { from: .3, to: .6 }, duration: 900, yoyo: !0, repeat: -1 });
    const lb = mode === "final" ? __L3("O Rei de Valdrak", "The King of Valdrak", "El Rey de Valdrak") : mode === "prince" ? __L3("Eco de Valdrak", "Echo of Valdrak", "Eco de Valdrak") : __L3("Memória do Rei", "The King's Memory", "Recuerdo del Rey");
    S.inters.push({ area: "out", id: "vk-portal", x, y: y + 4, r: 34, label: lb, desc: __L3("Um fragmento da coroa brilha aqui.", "A crown fragment glows here.", "Un fragmento de la corona brilla aquí."),
      act: () => run(mode, () => { const k = { prince: "prince", mem1: "m1", mem2: "m2", mem3: "m3", final: "fin" }[mode]; if (__vGet()[k]) { p.destroy(); gl.destroy(); S.inters = S.inters.filter(o => o.id !== "vk-portal"); S.__vkPortal = null; __vGet().crown && __vkCrown(S) } }) });
  };
  if (mode === "prince" && !st.dream) S.time.delayedCall(1500, () => run("dream", portal)); else portal();
}
function __vkCrown(S) {
  const st = __vGet(); if (st.crownGiven) { window.__vkGiveCrown = 0; return }
  try {   // o Refúgio não tem inventário vivo: a coroa entra no save, como as armas da forja
    const it = { id: "valdrak_crown", rarity: "LEGENDARY", seed: Date.now() }; let ok = !1;
    if (S.fromForest) { const c = __cData(S); if (c?.d) { c.d.player = c.d.player || {}; (c.d.player.items = c.d.player.items || []).push(it); localStorage.setItem(Wt("campaign", c.sl), JSON.stringify(c.d)); ok = !0 } }
    else { const sl = S.game.registry.get("save:slot") || 1, e = Nn(sl); if (e.ok) { e.data.player = e.data.player || {}; (e.data.player.items = e.data.player.items || []).push(it); localStorage.setItem(Wt("endless", sl), JSON.stringify(e.data)); ok = !0 } }
    if (!ok) return; __vSet({ crownGiven: 1 }); window.__vkGiveCrown = 0; S.game.audioEngine?.sfx?.("sfx-epic-drop");
    S.__say?.(S.playerX, S.playerY - 50, __L3("Coroa de Valdrak guardada na sua mochila.", "Crown of Valdrak stored in your pack.", "Corona de Valdrak guardada en tu mochila."), 3600, "#ffd27a") } catch (e) { console.warn("coroa", e) }
}
if (typeof $o !== "undefined") { const _m = $o.prototype.create; $o.prototype.create = function (...a) { try { const v = this.scene.get("ValdrakAntiga"); if (v && (v.sys.isActive() || v.sys.isPaused() || v.sys.isSleeping())) { v.onDone = null; this.scene.stop("ValdrakAntiga") } } catch (e) {} return _m.apply(this, a) } }
{ const _c = Fl.prototype.create; Fl.prototype.create = function (...a) { const r = _c.apply(this, a); try { __vkHub(this) } catch (e) { console.warn("valdrak hub", e) } return r } }
