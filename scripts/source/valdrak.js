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
  "tenda", "fogueira", "trouxas", "carroca", "banquete", "cadeira", "louca", "tapecaria",
  "tentaculo_g1", "caixotes", "barril", "banca", "carrinho", "bandeirola_g", "toldo", "lanterna_g"];
// corrupção por sala (0 nada … 4 tomada)
const __VD_CORR = { "x-patio": 2, "t-salao": 1, "t-arsenal": 1, "t-galeria": 1, "t-capela": 2, "t-biblioteca": 2, "t-antecamara": 3, "t-trono": 4,
  "s-escada": 2, "s-celas": 3, "s-cripta": 4, "s-passagem": 3 };
{ const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments);
    try { const L = this.load, op = L.path; L.setPath("");
      for (const k of __VD_KEYS) this.textures.exists("vd-" + k) || L.image("vd-" + k, `assets/pixel-art/valdrak/vd-${k}.png`);
      this.textures.exists("vd-patio") || L.image("vd-patio", "assets/pixel-art/valdrak/vd-patio.png");
      this.textures.exists("vd-pupila") || L.image("vd-pupila", "assets/pixel-art/valdrak/vd-pupila.png");
      if (typeof __VD_SALAS !== "undefined") for (const k in __VD_SALAS) this.textures.exists("vd-" + k) || L.image("vd-" + k, `assets/pixel-art/valdrak/vd-${k}.png`);
      if (typeof __VD_SALAS_OLHOS !== "undefined") for (const k in __VD_SALAS_OLHOS) for (const E of __VD_SALAS_OLHOS[k]) this.textures.exists(E.k) || L.image(E.k, `assets/pixel-art/valdrak/${E.k}.png`);
      this.textures.exists("vd-s-celas-grade") || L.image("vd-s-celas-grade", "assets/pixel-art/valdrak/vd-s-celas-grade.png");
      if (typeof __VD_SALAS_TETO !== "undefined") for (const k in __VD_SALAS_TETO) for (const [, , tk] of __VD_SALAS_TETO[k]) this.textures.exists(tk) || L.image(tk, `assets/pixel-art/valdrak/${tk}.png`);
      L.setPath(op) } catch (e) {}
    return r } }
function __vdRand(s) { return () => (s = (s * 1103515245 + 12345) & 2147483647, s / 2147483647) }
// o olho acompanha o herói: a pupila (recortada da pintura) anda dentro da íris; às vezes ele pisca
const __VD_GRADE_D = 240;
function __vdOlho(S, E, key) {
  const pu = S.add.image(E.x, E.y, key).setDepth(-1.4);
  const lid = S.add.ellipse(E.x, E.y, E.rx * 2 + 4, 2, 0x1a0f22).setDepth(-1.35).setVisible(!1);
  S.events.on("update", () => { const P = S.player; if (!P || !pu.active) return;
    const dx = P.x - E.x, dy = P.y - E.y, d = Math.hypot(dx, dy) || 1, k = Math.min(1, d / 220);
    pu.x += (E.x + dx / d * E.mx * k - pu.x) * .12; pu.y += (E.y + dy / d * E.my * k - pu.y) * .12 });
  const blink = () => { if (!pu.active) return; lid.setVisible(!0).setSize(E.rx * 2 + 4, 2);
    S.tweens.add({ targets: lid, height: E.ry * 2 + 4, duration: 90, yoyo: !0, onUpdate: () => lid.setSize(E.rx * 2 + 4, lid.height), onComplete: () => lid.setVisible(!1) });
    S.time.delayedCall(2500 + Math.random() * 4000, blink) }; S.time.delayedCall(2000 + Math.random() * 3000, blink) }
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
  // p216.247: como no conceito — fendas largas, quebradas em ângulo, borda escura, miolo magenta aceso e brilho em volta
  const vein = (x, y, ang, len, wd, depth) => {
    let px = x, py = y; const pts = [[px, py]];
    for (let i = 0; i < len; i += 6) { ang += (R() - .5) * 1.1; px += Math.cos(ang) * 6; py += Math.sin(ang) * 6; pts.push([px, py]);
      if (depth < 3 && R() < .14) vein(px, py, ang + (R() < .5 ? -1 : 1) * (.6 + R() * .7), len * (.3 + R() * .35), wd * .62, depth + 1) }
    for (const [lw, col] of [[wd * 3 + 2, "rgba(120,30,200,.12)"], [wd * 1.8 + 1, "rgba(14,3,22,.96)"], [Math.max(1, wd * .7), "rgba(160,50,240,1)"], [Math.max(.6, wd * .26), "rgba(250,180,255,.9)"]]) {
      g.lineWidth = lw; g.strokeStyle = col; g.lineCap = "round"; g.lineJoin = "miter"; g.beginPath(); g.moveTo(pts[0][0], pts[0][1]); for (const p of pts) g.lineTo(p[0], p[1]); g.stroke() } };
  const okFloor = (x, y) => !solidT(Math.floor(x / T), Math.floor(y / T));
  g.save();
  // recorta o desenho só no chão andável (veia não passa por cima de parede)
  g.beginPath(); for (let r = 0; r < G.length; r++) for (let c = 0; c < G[0].length; c++) if (!solidT(c, r)) g.rect(c * T, r * T, T, T); g.clip();
  for (const rm of S.level.rooms || []) { const n = __VD_CORR[rm.id] || 0; if (!n || (fid === "ext" && S.textures.exists("vd-patio")) || (typeof __VD_SALAS !== "undefined" && __VD_SALAS[rm.id] && S.textures.exists("vd-" + rm.id))) continue; const Rc = rm.rect;
    for (let i = 0; i < n * 2; i++) {   // partem da base das paredes e dos cantos
      const side = R(), x = (Rc.x + .5 + R() * (Rc.w - 1)) * T;
      let sx, sy, a;
      if (side < .55) { sx = x; sy = (Rc.y + 1) * T; for (let r = Rc.y; r < Rc.y + Rc.h; r++) if (okFloor(sx, r * T + 4)) { sy = r * T + 2; break } a = Math.PI / 2 }
      else if (side < .78) { sx = (Rc.x + 1) * T; sy = (Rc.y + 1 + R() * (Rc.h - 2)) * T; a = 0 }
      else { sx = (Rc.x + Rc.w - 1) * T; sy = (Rc.y + 1 + R() * (Rc.h - 2)) * T; a = Math.PI }
      vein(sx, sy, a + (R() - .5) * .8, 60 + n * 30 + R() * 60, 2.4 + n * .45, 0) } }
  if (fid === "ext" && !S.textures.exists("vd-patio")) for (let i = 0; i < 6; i++) vein(960 + (R() - .5) * 50, 420, Math.PI / 2 + (R() - .5) * 2.4, 150 + R() * 150, 3.8, 0);   // do portão
  g.restore(); tex.refresh();
  const vi = S.add.image(0, 0, key).setOrigin(0).setDepth(1.5);
  const vg = S.add.image(0, 0, key).setOrigin(0).setDepth(1.55).setBlendMode(j.BlendModes.ADD).setAlpha(.12);
  S.tweens.add({ targets: vg, alpha: .35, duration: 1700, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" });
  vi.__lzSkip = vg.__lzSkip = 1;
  // ── peças
  // ── clima: crepúsculo roxo por cima de tudo (mais forte no castelo do que na mata; no Porão, mais escuro)
  const dusk = (y0, y1, col) => { const r = S.add.rectangle(0, y0, W, y1 - y0, col, 1).setOrigin(0).setDepth(9000).setBlendMode(j.BlendModes.MULTIPLY); r.__lzSkip = 1; return r };
  if (fid === "ext") { S.textures.exists("vd-patio") || dusk(0, 32 * T, 0xa8a2b8) } else dusk(0, H, fid === "b1" ? 0xb4aac4 : 0xd0c8dc);
  const glow = (x, y, sc, col, a) => { const l = S.add.image(x, y, "light").setBlendMode(j.BlendModes.ADD).setTint(col).setScale(sc).setAlpha(a).setDepth(9001); l.__lzSkip = 1;
    S.tweens.add({ targets: l, alpha: a * .55, duration: 1500 + R() * 800, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" }); return l };
  if (fid === "ext" && S.textures.exists("vd-patio")) {
    // p216.248: o Pátio de Armas inteiro é UMA cena pintada (scripts/gerar_valdrak_patio.py → vd-patio.png) por cima
    // do cenário montado; os adereços antigos do pátio saem (o livro de salvar, a grade, as portas e o cristal ficam)
    S.add.image(__VD_PATIO.x, __VD_PATIO.y, "vd-patio").setOrigin(0).setDepth(-1.5);
    const inP = (o) => o.x >= __VD_PATIO.x && o.x < __VD_PATIO.x + __VD_PATIO.w && o.y >= __VD_PATIO.y && o.y < __VD_PATIO.y + __VD_PATIO.h;
    for (const o of [...S.children.list]) { const k = o.texture?.key || "";
      if (inP(o) && /^(cf-p-(knight|obelisk|halberds|urns|pillar|rack|stones|rubble|bucket|axeblock)|torch-base|torch-flame|vd-)/.test(k) && k !== "vd-patio") { o.setVisible(!1); o.body && (o.body.enable = !1) } }
    for (const z of D.solids?.getChildren?.() ?? []) if (inP(z) && z.type === "Zone") z.body && (z.body.enable = !1);
    for (const [x, y, w, h] of __VD_SOLID) { const z = S.add.zone(x, y, w, h); S.physics.add.existing(z, !0); SG.add(z) }
    // o olho acompanha o herói: a pupila (recortada da pintura) anda dentro da íris; às vezes ele pisca
    __vdOlho(S, __VD_OLHO, "vd-pupila"); glow(__VD_OLHO.x, __VD_OLHO.y, .35, 0xb040ff, .4);
    // o povo que fugiu (Clareira e Trilha) e tentáculos saindo do fosso
    put("tenda", 800, 1645, { solid: 50 }); put("tenda", 1130, 1650, { solid: 50, flip: 1 }); put("fogueira", 960, 1700, { solid: 26 });
    put("trouxas", 870, 1735, { floor: 1 }); put("carroca", 1190, 1770, { solid: 52 }); put("trouxas", 935, 1950, { floor: 1, flip: 1 });
    put("barril", 1060, 1600, { solid: 22 }); put("caixotes", 760, 1760, { solid: 54 });
    for (const [x, f] of [[560, 0], [1500, 1]]) put("tentaculo_g1", x, 1150, { wall: 1, depth: 1150, flip: f, s: .8 });
  } else {
    // p216.249: salas pintadas como cena (valdrak-salas.js); o andar inteiro recebe o tom delas por baixo, para corredores
    // e salas ainda não pintadas não ficarem claros ao lado (sem "remendo")
    const pint = Object.entries(typeof __VD_SALAS !== "undefined" ? __VD_SALAS : {}).filter(([k, v]) => v.f === fid && S.textures.exists("vd-" + k));
    if (pint.length) { const t = S.add.rectangle(0, 0, W, H, 0xdba4ed, 1).setOrigin(0).setDepth(-1.8).setBlendMode(j.BlendModes.MULTIPLY); t.__lzSkip = 1 }
    for (const [k, v] of pint) { S.add.image(v.x, v.y, "vd-" + k).setOrigin(0).setDepth(-1.5);
      const rm = S.level.rooms.find(r => r.id === k)?.rect; if (!rm) continue;
      const inR = o => o.x >= rm.x * T && o.x < (rm.x + rm.w) * T && o.y >= (rm.y - 3) * T && o.y < (rm.y + rm.h) * T;
      // os adereços do castelo podem ser criados depois desta camada: some com eles agora e de novo por alguns segundos
      const esconde = () => { for (const o of [...S.children.list]) { const tk = o.texture?.key || "";
        if (o.visible && inR(o) && ((/^(cf-p-|cf-banner|cf-shield|cf-chandelier|torch-base|vd-)/.test(tk) && !/lectern|chest|stair|key|door|vd-lustre|vd-pupila|^vd-[ts]-/.test(tk) && tk !== "vd-" + k) || o.type === "Ellipse" || /shadow|sombra/.test(tk))) { o.setVisible(!1); o.body && (o.body.enable = !1) } }
        // p216.252: TODA colisão antiga dentro da sala sai (deixava paredes invisíveis onde não há nada pintado);
        // ficam só as das peças pintadas (__vd) e os bloqueios de porta
        for (const z of D.solids?.getChildren?.() ?? []) if (inR(z) && !z.__vd && !(z.texture?.key === "light" && z.displayWidth >= 64)) z.body && (z.body.enable = !1) };   // "light" pequeno = base invisível de móvel antigo; largo = bloqueio de porta
      esconde(); for (const t of [400, 1200, 2500, 5000]) S.time.delayedCall(t, esconde);
      for (const [x, y, w, h] of (__VD_SALAS_SOL[k] || [])) { const z = S.add.zone(x, y, w, h); z.__vd = 1; S.physics.add.existing(z, !0); SG.add(z) }
      // lustres e o que pende do teto: o mesmo recorte da pintura, desenhado acima dos personagens (passa-se por baixo)
      // p216.257: grade da frente das celas de cima (scripts/build_celas_grade.py) — na frente de quem está dentro da cela
      // (pés acima da base da grade) e atrás de quem está no corredor; a base fica em y≈250
      k === "s-celas" && S.textures.exists("vd-s-celas-grade") && (S.add.image(640, 184, "vd-s-celas-grade").setOrigin(0).setDepth(__VD_GRADE_D).__vdGrade = 1);
      for (const [x, y, tk] of (typeof __VD_SALAS_TETO !== "undefined" ? __VD_SALAS_TETO[k] || [] : []))
        S.textures.exists(tk) && S.add.image(x, y, tk).setOrigin(0).setDepth(8980);
      // olhos pintados na parede (Sala do Trono): a pupila segue o herói e pisca, como o olho do pátio
      for (const E of (typeof __VD_SALAS_OLHOS !== "undefined" ? __VD_SALAS_OLHOS[k] || [] : [])) S.textures.exists(E.k) && (__vdOlho(S, E, E.k), glow(E.x, E.y, .3, 0xb040ff, .35)) }   // acima de todos, abaixo da luz (9000)
    if (pint.length) return;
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

// p216.252: portas e portões do castelo com a arte nova (portas.js): grade levadiça do portão, porta de carvalho com
// placas na entrada do brasão. Fechada = quadro de trancada (correntes); ao abrir, anima e some. Sem frestas: a arte
// cobre a largura toda da passagem (antes uma imagem esticada deixava ver o chão pelos lados).
const __VD_PORTAS = { "cf-portcullis": "portao", "cf-gate": "portao", "cf-crestdoor": "fortaleza" };
function __vdPortas(S) {
  for (const o of [...S.children.list]) { const st = __VD_PORTAS[o.texture?.key]; if (!st || o.__vdP) continue;
    const key = `door3-${st}-h`; if (!S.textures.exists(key)) continue; o.__vdP = 1;
    const w = o.displayWidth, x = o.x, y = o.y, d = o.depth;
    const n = S.add.sprite(x, y + 2, key, 4).setOrigin(.5, 1).setDisplaySize(w + 8, w + 8).setDepth(d); n.__vdP = 1;
    o.setVisible(!1);
    // quando o jogo tira a porta antiga (destrancou), a nova abre com animação e some
    const watch = S.time.addEvent({ delay: 120, loop: !0, callback: () => { if (o.active && o.alpha > .98) return; watch.remove();
      let f = 4; const step = () => { f = f === 4 ? 1 : f + 1; n.setFrame(f); if (f < 3) S.time.delayedCall(140, step); else S.tweens.add({ targets: n, alpha: 0, delay: 500, duration: 500, onComplete: () => n.destroy() }) };
      n.setFrame(0); S.time.delayedCall(160, step) } }) } }
{ const C1 = Sd.prototype.create; Sd.prototype.create = function () { const r = C1.apply(this, arguments);
    try { if (this.levelId === "castle") for (const t of [300, 1200, 3000]) this.time.delayedCall(t, () => __vdPortas(this)) } catch (e) {}
    return r } }
