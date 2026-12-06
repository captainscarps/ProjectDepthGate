/* ══ p216.246: Castelo de Valdrak — a festa interrompida e a corrupção do Observador ════════════════════════════════════
   Conceito aprovado: scripts/art-src/valdrak/conceito-*.png. Peças isoladas do PixelLab (scripts/gerar_valdrak.py →
   scripts/build_valdrak.py → assets/pixel-art/valdrak/vd-*.png), no tamanho do jogo, postas por cima do castelo montado:
   • Fora: o olho do Observador acima do portão da torre, tentáculos subindo pela fachada e saindo do fosso, estandartes
     rasgados; no Pátio de Armas a festa interrompida (estátua do rei derrubada, barracas tombadas, frutas, bandeirolas e
     lanternas caídas, mesa virada); na Clareira e na Trilha o que o povo deixou ao fugir (tendas, fogueira apagada,
     trouxas, carroça).
   • Dentro: o banquete abandonado no Grande Salão (cadeiras caídas, louça), tapeçarias rasgadas nas paredes.
   • Corrupção: veias roxas desenhadas pelo jogo (galhos que partem das paredes e do portão), mais fortes conforme se
     chega ao Trono e ao Porão; pulsam devagar.
   Regras do cenário: nada passa por cima de parede (só o ¼ de cima de um objeto em pé pode ficar diante da face da
   parede de cima), nada sobre portas, escadas, livros de salvar ou outros objetos; peças sólidas têm colisão na base.
   As sombras soltas do ambiente (meias-luas e manchas) não são mais pintadas no castelo (ambiente.js). */
const __VD_KEYS = ["olho", "tentaculo1", "rei_caido", "barraca1", "barraca2", "frutas", "bandeirolas", "lanternas", "mesa_virada", "estandarte",
  "tenda", "fogueira", "trouxas", "carroca", "banquete", "cadeira", "louca", "tapecaria"];
// corrupção por sala (0 nada … 4 tomada)
const __VD_CORR = { "x-patio": 2, "t-salao": 1, "t-arsenal": 1, "t-galeria": 1, "t-capela": 2, "t-biblioteca": 2, "t-antecamara": 3, "t-trono": 4,
  "s-escada": 2, "s-celas": 3, "s-cripta": 4, "s-passagem": 3 };
{ const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments);
    try { const L = this.load, op = L.path; L.setPath("");
      for (const k of __VD_KEYS) this.textures.exists("vd-" + k) || L.image("vd-" + k, `assets/pixel-art/valdrak/vd-${k}.png`);
      L.setPath(op) } catch (e) {}
    return r } }
function __vdRand(s) { return () => (s = (s * 1103515245 + 12345) & 2147483647, s / 2147483647) }
function __vdBuild(S) {
  const D = S.dungeon, G = D?.grid, fid = S.level?.floorId; if (!G || !fid || S.__vd) return; S.__vd = 1;
  const T = dt, solidT = (c, r) => r < 0 || c < 0 || r >= G.length || c >= G[0].length || G[r][c] !== 0;
  const clear = (x0, y0, x1, y1) => { for (let r = Math.floor(y0 / T); r <= Math.floor((y1 - 1) / T); r++) for (let c = Math.floor(x0 / T); c <= Math.floor((x1 - 1) / T); c++) if (solidT(c, r)) return !1; return !0 };
  const fitsUp = (x, y, w, h) => clear(x - w / 2, y - h * .75, x + w / 2, y);
  const busy = [];
  for (const o of S.children.list) { const k = o.texture?.key || "";
    if ((o.type === "Image" || o.type === "Sprite") && /^(cf-|torch|chest|ruin-altar|icon-|merchant|door|portal)/.test(k)) busy.push([o.x, o.y, Math.max(30, Math.min(60, o.displayWidth * .6))]) }
  for (const o of D.objects || []) busy.push([o.x, o.y, 34]);
  const free = (x, y, r) => busy.every(([bx, by, br]) => Math.hypot(bx - x, by - y) > br + r);
  const SG = D.solids;
  // peça em pé/no chão: procura o lugar livre mais próximo (até 64 px) em que caiba inteira sobre o chão
  const put = (key, x0, y0, o = {}) => {
    const k = "vd-" + key; if (!S.textures.exists(k)) return null; const fr = S.textures.getFrame(k), sc = o.s ?? 1, w = fr.width * sc, h = fr.height * sc;
    let x = null, y = y0;
    if (o.wall) x = x0;
    else for (const dy of [0, 8, -8, 16, -16, 24, -24, 32]) for (const dx of [0, 8, -8, 16, -16, 24, -24, 32, -32, 48, -48, 64, -64]) {
      if (x != null) break; const xx = x0 + dx, yy = y0 + dy;
      if ((o.floor ? clear(xx - w / 2, yy - h, xx + w / 2, yy) : fitsUp(xx, yy, w, h)) && free(xx, yy - 8, Math.min(34, w * .4))) { x = xx; y = yy } }
    if (x == null) return null;
    const im = S.add.image(x, y, k).setOrigin(.5, 1).setScale(sc).setFlipX(!!o.flip).setDepth(o.depth ?? (o.floor ? 1.6 : y - 3));
    if (o.solid && SG) { const z = S.add.zone(x, y - 7, o.solid * sc, 12); S.physics.add.existing(z, !0); SG.add(z) }
    busy.push([x, y - 8, Math.max(20, w * .45)]); return im };
  // ── veias de corrupção: galhos roxos com miolo claro e brilho (uma textura por andar)
  const W = G[0].length * T, H = G.length * T, key = "vd-corr-" + fid;
  S.textures.exists(key) && S.textures.remove(key);
  const tex = S.textures.createCanvas(key, W, H), g = tex.getContext(), R = __vdRand(fid.length * 7919 + 13);
  const vein = (x, y, ang, len, wd, depth) => {
    let px = x, py = y; const pts = [[px, py]];
    for (let i = 0; i < len; i += 4) { ang += (R() - .5) * .7; px += Math.cos(ang) * 4; py += Math.sin(ang) * 4; pts.push([px, py]);
      if (depth < 2 && R() < .06) vein(px, py, ang + (R() < .5 ? -1 : 1) * (.5 + R() * .6), len * (.35 + R() * .3), wd * .65, depth + 1) }
    for (const [lw, col] of [[wd * 2.6 + 2, "rgba(70,18,110,.25)"], [wd * 1.5, "rgba(26,6,40,.95)"], [Math.max(1, wd * .7), "rgba(118,36,178,.92)"], [Math.max(.6, wd * .28), "rgba(206,120,255,.7)"]]) {
      g.lineWidth = lw; g.strokeStyle = col; g.lineCap = "round"; g.beginPath(); g.moveTo(pts[0][0], pts[0][1]); for (const p of pts) g.lineTo(p[0], p[1]); g.stroke() } };
  const okFloor = (x, y) => !solidT(Math.floor(x / T), Math.floor(y / T));
  g.save();
  // recorta o desenho só no chão andável (veia não passa por cima de parede)
  g.beginPath(); for (let r = 0; r < G.length; r++) for (let c = 0; c < G[0].length; c++) if (!solidT(c, r)) g.rect(c * T, r * T, T, T); g.clip();
  for (const rm of S.level.rooms || []) { const n = __VD_CORR[rm.id] || 0; if (!n) continue; const Rc = rm.rect;
    for (let i = 0; i < n * 2; i++) {   // partem da base das paredes e dos cantos
      const side = R(), x = (Rc.x + .5 + R() * (Rc.w - 1)) * T;
      let sx, sy, a;
      if (side < .55) { sx = x; sy = (Rc.y + 1) * T; for (let r = Rc.y; r < Rc.y + Rc.h; r++) if (okFloor(sx, r * T + 4)) { sy = r * T + 2; break } a = Math.PI / 2 }
      else if (side < .78) { sx = (Rc.x + 1) * T; sy = (Rc.y + 1 + R() * (Rc.h - 2)) * T; a = 0 }
      else { sx = (Rc.x + Rc.w - 1) * T; sy = (Rc.y + 1 + R() * (Rc.h - 2)) * T; a = Math.PI }
      vein(sx, sy, a + (R() - .5) * .8, 50 + n * 26 + R() * 50, 2.2 + n * .35, 0) } }
  if (fid === "ext") for (let i = 0; i < 5; i++) vein(960 + (R() - .5) * 40, 418, Math.PI / 2 + (R() - .5) * 1.6, 140 + R() * 170, 3.6, 0);   // do portão
  g.restore(); tex.refresh();
  const vi = S.add.image(0, 0, key).setOrigin(0).setDepth(1.5);
  const vg = S.add.image(0, 0, key).setOrigin(0).setDepth(1.55).setBlendMode(j.BlendModes.ADD).setAlpha(.08);
  S.tweens.add({ targets: vg, alpha: .3, duration: 1700, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" });
  vi.__lzSkip = vg.__lzSkip = 1;
  // ── peças
  if (fid === "ext") {
    put("olho", 960, 300, { wall: 1, depth: 3 });
    for (const [x, f] of [[548, 0], [786, 1], [1134, 0], [1372, 1]]) put("tentaculo1", x, 420, { wall: 1, depth: 3, flip: f, s: .9 });
    for (const x of [640, 1280]) put("estandarte", x, 404, { wall: 1, depth: 3 });
    put("rei_caido", 690, 620, { solid: 70 }); put("barraca1", 1262, 570, { solid: 60 }); put("barraca2", 1360, 700, { solid: 56, flip: 1 });
    put("mesa_virada", 590, 712, { solid: 44 }); put("frutas", 1205, 626, { floor: 1 }); put("frutas", 1300, 760, { floor: 1 });
    put("bandeirolas", 1040, 700, { floor: 1 }); put("bandeirolas", 790, 540, { floor: 1, flip: 1 }); put("lanternas", 1120, 610, { floor: 1 }); put("lanternas", 1080, 545, { floor: 1 });
    put("tenda", 800, 1645, { solid: 50 }); put("tenda", 1130, 1650, { solid: 50, flip: 1 }); put("fogueira", 960, 1700, { solid: 26 });
    put("trouxas", 870, 1735, { floor: 1 }); put("carroca", 1190, 1770, { solid: 52 }); put("trouxas", 935, 1950, { floor: 1, flip: 1 });
    for (const [x, f] of [[560, 0], [1500, 1]]) put("tentaculo1", x, 1144, { wall: 1, depth: 1144, flip: f, s: .8 });   // saindo do fosso
  } else {
    // banquete abandonado no lugar das mesas postas; cadeira caída e louça ao lado
    for (const o of [...S.children.list]) if (o.texture?.key === "cf-p-banquet" && S.textures.exists("vd-banquete")) {
      const by = o.y + (1 - o.originY) * o.displayHeight; o.setTexture("vd-banquete").setOrigin(.5, 1).setScale(1); o.y = by;
      put("cadeira", o.x + 60, by + 14, { solid: 18 }); put("louca", o.x - 34, by + 26, { floor: 1 }) }
    // tapeçarias rasgadas na parede de cima das salas
    for (const rm of S.level.rooms || []) { const Rc = rm.rect, cx = (Rc.x + Rc.w / 2) * T;
      let top = null; for (let r = Rc.y; r < Rc.y + Rc.h; r++) if (okFloor(cx, r * T + 4)) { top = r * T; break }
      if (top == null) continue;
      for (const fx of [.22, .78]) { const x = (Rc.x + Rc.w * fx) * T;
        if (okFloor(x, top + 4) && solidT(Math.floor(x / T), Math.floor((top - 4) / T)) && free(x, top - 20, 22)) put("tapecaria", x, top - 6, { wall: 1, depth: top - 1, s: .9 }) } }
  } }
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { if (this.levelId === "castle" && this.level?.floorId) { let n = 0; const ev = this.time.addEvent({ delay: 200, loop: !0, callback: () => {
        if (++n > 60 || this.__vd) return ev.remove(); if (this.__c2drawn || n > 25) { ev.remove(); try { __vdBuild(this) } catch (e) { console.warn("[valdrak]", e) } } } }) } } catch (e) {}
    return r } }
