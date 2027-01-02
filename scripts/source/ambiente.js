/* ══ Ambientes realistas dos cenários procedurais (p216.17–18): Catacumbas, Ruínas, Fortaleza do Dragão e Glacial ══
   • Luz com relevo: os blocos de pedra do piso e das paredes ganham um "mapa de relevo" (normal map) feito aqui
     mesmo a partir da arte (altura = brilho do pixel, rejunte fundo e pedra alta). A tocha do herói e as tochas
     da masmorra iluminam esse relevo com a luz do Phaser 4 — o brilho e a sombra nas frestas mudam conforme a
     luz anda. Só no gráfico ALTO (é o efeito mais pesado).
   • Sombras de contato: o chão escurece encostado nas paredes e nos cantos; manchas de umidade, rachaduras e
     poças com reflexo — tudo pintado uma vez num canvas da fase (meia resolução), sem custo por quadro.
   • Sombras projetadas: herói, inimigos e pets projetam sombra para o lado oposto da tocha mais próxima; a sombra
     estica e gira quando passam por ela.
   • Detalhes: teias nos cantos, pó caindo do teto, gotas pingando nas poças.
   • Ruínas: musgo e capim nas frestas, raízes nas paredes, fachos de luz do dia entrando por buracos do teto
     (com luz fria no relevo). Fortaleza do Dragão: veios de lava brilhando nas rachaduras (pulsam e iluminam o
     relevo), marcas de queimado e de garras. Glacial: geada no pé das paredes (em vez de sombra), montinhos de
     neve, piso de gelo com brilhos que piscam perto da luz, névoa fria rasteira e bafo de vapor do herói e dos
     inimigos.
   Gráfico MÉDIO: contato + manchas + sombras projetadas; BAIXO: nada.  */
const __AMB = {
  catacombs: {
    tiles: "tiles-catacombs", top: "walltop-catacombs", face: "wallface-catacombs",
    amb: 0x9aa0ac, hero: 0xffe2c4, heroI: .85, torch: 0xffb070, torchI: .5, dimHalo: 1, esc: .4,      // p216.464: pedra neutra e luz contida (antes as luzes somadas estouravam em amarelo)
    stain: "28,20,14", wet: "40,52,58", crack: "10,7,5",
    webs: .35, drips: 1, dust: 1,
  },
  ruins: {
    tiles: "tiles-ruins", top: "walltop-ruins", face: "wallface-ruins",
    amb: 0x96a290, hero: 0xffd8a0, heroI: 1.6, torch: 0xffb060, stain: "16,30,12", wet: "26,54,22", crack: "8,12,6",
    webs: .12, drips: 0, dust: 1, moss: 1, shafts: 1,
  },
  fortress: {
    tiles: "tiles-fortress", top: "walltop-fortress", face: "wallface-fortress",
    amb: 0xb29684, hero: 0xffc890, torch: 0xff7a30, stain: "22,8,4", wet: "30,10,4", crack: "40,12,2",
    webs: 0, drips: 0, dust: 0, lava: 1, scorch: 1,
  },
  frozen: {
    tiles: "tiles-frozen", top: "walltop-frozen", face: "wallface-frozen",
    amb: 0x627494, hero: 0xffe0b8, heroI: .14, torchI: .16, torch: 0xffb070, stain: "150,190,230", wet: "190,225,255", crack: "60,90,130",
    webs: 0, drips: 0, dust: 0, frost: 1, ice: 1, breath: 1, fog: 1,
  },
  /* deserto (p216.83): céu aberto — sem relevo de tocha, sem musgo nem fachos; sombras de contato macias e quentes,
     halos de luz contidos (areia clara estoura com brilho ADD) e uma correção de cor que tira o excesso de saturação */
  desert: {
    tiles: "tiles-ruins", top: "walltop-ruins", face: "wallface-ruins",
    amb: 0xd8ccb8, hero: 0xfff0d8, torch: 0xffc080, stain: "120,86,52", wet: "112,82,52", crack: "90,62,38", ink: "64,40,22",
    webs: 0, drips: 0, dust: 0, soft: 1, noRelief: 1, noCrack: 1, dimHalo: 1, grade: 1,
  },
};

function __ambBiome(S) {
  const D = S.dungeon, k = D?.groundLayer?.tileset?.[0]?.image?.key || "";
  const id = String(S.levelId || D?.level?.id || ""), bt = String(D?.level?.biome || S.level?.biome || "").toLowerCase();
  if (id === "temple" || /desert/.test(id + bt)) return "desert";
  for (const b in __AMB) if (__AMB[b].tiles === k) return b;
  return null;
}

/* normal map a partir do brilho: rejunte (escuro) fundo, face da pedra (clara) alta */
function __ambNormal(S, key, strength) {
  const tex = S.textures.get(key);
  if (!tex || tex.__ambN) return;
  const src = tex.getSourceImage(), w = src.width, h = src.height;
  const cv = document.createElement("canvas"); cv.width = w; cv.height = h;
  const g = cv.getContext("2d"); g.drawImage(src, 0, 0);
  const id = g.getImageData(0, 0, w, h), d = id.data, H = new Float32Array(w * h);
  for (let i = 0; i < w * h; i++) H[i] = d[i * 4 + 3] < 8 ? 0 : (d[i * 4] * .3 + d[i * 4 + 1] * .59 + d[i * 4 + 2] * .11) / 255;
  // suaviza 1 px (pedra arredondada, sem chiado)
  const B = new Float32Array(w * h);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    let s = 0, n = 0;
    for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const xx = x + i, yy = y + j; if (xx >= 0 && yy >= 0 && xx < w && yy < h) { s += H[yy * w + xx] * (i || j ? 1 : 2); n += i || j ? 1 : 2 } }
    B[y * w + x] = s / n;
  }
  const at = (x, y) => B[Math.min(h - 1, Math.max(0, y)) * w + Math.min(w - 1, Math.max(0, x))];
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const dx = (at(x + 1, y) - at(x - 1, y)) * strength, dy = (at(x, y + 1) - at(x, y - 1)) * strength;
    let nx = -dx, ny = -dy, nz = 1; const L = Math.hypot(nx, ny, nz); nx /= L; ny /= L; nz /= L;
    const o = (y * w + x) * 4;
    d[o] = (nx * .5 + .5) * 255; d[o + 1] = (ny * .5 + .5) * 255; d[o + 2] = (nz * .5 + .5) * 255; d[o + 3] = 255;
  }
  g.putImageData(id, 0, 0);
  try { tex.setDataSource(cv); tex.__ambN = 1 } catch (e) { console.warn("[ambiente] normal", key, e) }
}

function __ambTex(S) {
  if (S.textures.exists("amb-cast")) return;
  const mk = (k, w, h, fn) => { const t = S.textures.createCanvas(k, w, h), g = t.getContext(); fn(g, w, h); t.refresh() };
  mk("amb-cast", 32, 64, (g) => {               // sombra projetada: base na origem (topo), some na ponta
    const q = g.createLinearGradient(0, 0, 0, 64); q.addColorStop(0, "rgba(0,0,0,.85)"); q.addColorStop(.6, "rgba(0,0,0,.3)"); q.addColorStop(1, "rgba(0,0,0,0)");
    g.fillStyle = q; g.beginPath(); g.ellipse(16, 22, 11, 22, 0, 0, Math.PI * 2); g.fill();
  });
  mk("amb-drop", 2, 4, (g) => { g.fillStyle = "rgba(190,220,235,.9)"; g.fillRect(0, 0, 2, 3); g.fillStyle = "rgba(255,255,255,1)"; g.fillRect(0, 0, 1, 1) });
  mk("amb-ring", 16, 8, (g) => { g.strokeStyle = "rgba(200,230,255,.8)"; g.lineWidth = 1; g.beginPath(); g.ellipse(8, 4, 6, 2.5, 0, 0, Math.PI * 2); g.stroke() });
  mk("amb-dust", 3, 3, (g) => { g.fillStyle = "rgba(220,205,180,.8)"; g.fillRect(1, 0, 1, 3); g.fillRect(0, 1, 3, 1) });
}

/* canvas da fase: sombras de contato + manchas + rachaduras + poças (meia resolução, uma vez) */
function __ambPaint(S, C, R) {
  const D = S.dungeon, T = dt, cols = D.cols, rows = D.rows, G = D.grid;
  const reforma = !D.level?.endless && typeof __RFM === "object" && __RFM[D.level?.id] && S.textures.exists(`rfm-${D.level.id}-p`), col1 = reforma ? __rfmUm(D.level.id) : null;     // fases com arte nova
  const solid = (c, r) => c < 0 || r < 0 || c >= cols || r >= rows || G[r][c] !== 0 && !col1?.has(c + "," + r);
  const poc = new Map, cabe = (c, r) => { if (!reforma) return !0; const q = __RFM_S[D.level.id].salas.find(q => c >= q.r[0] && c < q.r[0] + q.r[2] && r >= q.r[1] && r < q.r[1] + q.r[3]); if (!q) return !/^(catacombs|ruins)$/.test(D.level.id) && r > 48; if (poc.get(q.id)) return !1; const x = (c + .5) * T, y = (r + .5) * T; for (const b of S.physics.world.staticBodies) if (b.enable && b.x < x + 62 && b.right > x - 62 && b.y < y + 46 && b.bottom > y - 40) return !1; poc.set(q.id, 1); return !0 };     // uma poça por sala, longe dos objetos
  const pronto = /^(castle|vulcao|kagoshima|mata|dunmere|irkal|severin)$/.test(D.level?.id || "");   // cenário montado: sombra e veios já estão na arte (p216.412: no Vulcão a sombra por bloco desenhava um quadrado em volta das poças e os veios passavam por cima das pedras)
  const K = .5, W = pronto ? 4 : Math.ceil(cols * T * K), H = pronto ? 4 : Math.ceil(rows * T * K);
  const key = "amb-floor-" + (D.level?.id || "x");
  if (S.textures.exists(key)) S.textures.remove(key);
  const tex = S.textures.createCanvas(key, W, H), g = tex.getContext(), t = T * K;
  const puddles = [];
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    if (solid(c, r)) continue;
    // p216.235: na floresta assada das Ruínas (rfb) as "paredes" são árvores e o lago — sombras quadradas por bloco
    // ficavam como manchas na água; lá a sombra já vem pintada no chão
    if (D.level?.id === "ruins" && r >= (D.__rfRow ?? 49) - 1) continue;
    // p216.246: Castelo de Valdrak (fora e dentro) já vem com a sombra das paredes pintada no cenário montado
    // (scripts/castle/build_castle.py); por cima disso estas manchas e meias-luas ficavam sem sentido
    if (pronto) continue;
    const x = c * t, y = r * t;
    // contato com as paredes: em cima (a face da parede faz sombra comprida), dos lados e embaixo
    const ink = C.frost ? "70,100,160" : C.ink || "0,0,0", fk = C.frost ? .55 : C.soft ? .6 : 1;      // na neve a sombra é azul
    const sh = (x0, y0, x1, y1, a) => { const q = g.createLinearGradient(x0, y0, x1, y1); q.addColorStop(0, `rgba(${ink},${a * fk})`); q.addColorStop(1, `rgba(${ink},0)`); g.fillStyle = q; g.fillRect(x, y, t, t) };
    if (solid(c, r - 1)) sh(x, y, x, y + t * .9, .5);
    if (solid(c - 1, r)) sh(x, y, x + t * .55, y, .38);
    if (solid(c + 1, r)) sh(x + t, y, x + t * .45, y, .38);
    if (solid(c, r + 1)) sh(x, y + t, x, y + t * .7, .22);
    // cantos internos: mais escuros (oclusão)
    const corner = (cx, cy, a) => { const q = g.createRadialGradient(cx, cy, 0, cx, cy, t * .8); q.addColorStop(0, `rgba(${ink},${a})`); q.addColorStop(1, `rgba(${ink},0)`); g.fillStyle = q; g.fillRect(x, y, t, t) };
    if (solid(c - 1, r - 1) && solid(c - 1, r) && solid(c, r - 1)) corner(x, y, .35);
    if (solid(c + 1, r - 1) && solid(c + 1, r) && solid(c, r - 1)) corner(x + t, y, .35);
    // umidade perto das paredes, manchas soltas, rachaduras
    const nearWall = solid(c, r - 1) || solid(c - 1, r) || solid(c + 1, r);
    if (R() < (nearWall ? .22 : .06)) {
      const cx = x + R() * t, cy = y + R() * t, rr = t * (.4 + R() * .9);
      for (let k = 0; k < 3; k++) {
        const ox = cx + (R() - .5) * rr, oy = cy + (R() - .5) * rr * .6, q = g.createRadialGradient(ox, oy, 0, ox, oy, rr * (.5 + R() * .5));
        q.addColorStop(0, `rgba(${nearWall ? C.wet : C.stain},${.22 + R() * .12})`); q.addColorStop(1, `rgba(${C.stain},0)`);
        g.fillStyle = q; g.fillRect(ox - rr, oy - rr, rr * 2, rr * 2);
      }
    }
    if (!C.noCrack && R() < .05) {
      g.strokeStyle = `rgba(${C.crack},.55)`; g.lineWidth = .6; g.beginPath();
      let px = x + R() * t, py = y + R() * t; g.moveTo(px, py);
      for (let k = 0; k < 4 + R() * 4; k++) { px += (R() - .5) * 7; py += (R() - .5) * 7; g.lineTo(px, py) }
      g.stroke();
    }
    // ruínas: musgo e capim nas frestas
    if (C.moss && R() < (nearWall ? .5 : .12)) {
      for (let k = 0; k < 2 + R() * 5; k++) {
        const gx = x + R() * t, gy = y + (nearWall && solid(c, r - 1) ? R() * t * .5 : R() * t);
        g.strokeStyle = `rgba(${[[70, 120, 40], [96, 150, 52], [52, 96, 34]][(R() * 3) | 0].join(",")},.85)`; g.lineWidth = .6;
        g.beginPath(); g.moveTo(gx, gy); g.lineTo(gx + (R() - .5) * 2, gy - 1.5 - R() * 2.5); g.stroke();
      }
    }
    // fortaleza: marcas de queimado e de garras
    if (C.scorch && R() < .03) {
      const cx = x + R() * t, cy = y + R() * t, rr = t * (.8 + R() * 1.2), q = g.createRadialGradient(cx, cy, 0, cx, cy, rr);
      q.addColorStop(0, "rgba(6,3,2,.55)"); q.addColorStop(.6, "rgba(20,8,4,.25)"); q.addColorStop(1, "rgba(20,8,4,0)");
      g.fillStyle = q; g.fillRect(cx - rr, cy - rr, rr * 2, rr * 2);
    }
    if (C.scorch && R() < .012) {
      const cx = x + R() * t, cy = y + R() * t, a = R() * Math.PI;
      g.strokeStyle = "rgba(12,6,4,.6)"; g.lineWidth = .8;
      for (let k = -1; k <= 1; k++) { g.beginPath(); g.moveTo(cx + Math.cos(a + 1.57) * k * 2.2, cy + Math.sin(a + 1.57) * k * 2.2); g.lineTo(cx + Math.cos(a) * 9 + Math.cos(a + 1.57) * k * 2.8, cy + Math.sin(a) * 9 + Math.sin(a + 1.57) * k * 2.8); g.stroke() }
    }
    // glacial: montinhos de neve no pé das paredes
    if (C.frost && solid(c, r - 1) && !(S.textures.exists("rfm-glacial-p") && !S.level?.endless) && R() < .45) {
      const cx = x + R() * t, cy = y + t * .18, rx = t * (.3 + R() * .5);
      g.fillStyle = "rgba(236,246,255,.75)"; g.beginPath(); g.ellipse(cx, cy, rx, rx * .38, 0, 0, Math.PI * 2); g.fill();
      g.fillStyle = "rgba(180,205,230,.5)"; g.beginPath(); g.ellipse(cx, cy + rx * .22, rx * .9, rx * .16, 0, 0, Math.PI); g.fill();
    }
    if (C.drips && !solid(c, r - 1) && !solid(c, r + 1) && !solid(c - 1, r) && !solid(c + 1, r) && R() < .012) puddles.push({ x: (c + .2 + R() * .6) * T, y: (r + .2 + R() * .6) * T, s: .7 + R() * .6 });
  }
  // p216.414: gelo e poças viram espelho (cenario-vivo.js): máscara branca do tamanho da pintura
  let espelho = null; const marca = (blobs, ey, tipo) => { if (!espelho) { const cv = document.createElement("canvas"); cv.width = W; cv.height = H; espelho = { cv, g: cv.getContext("2d", { willReadFrequently: true }), t: tipo } } const m = espelho.g; m.fillStyle = "#fff"; for (const [x, y, rr] of blobs) { m.beginPath(); m.ellipse(x, y, rr, rr * ey, 0, 0, Math.PI * 2); m.fill() } };
  // poças grandes, de forma irregular (Catacumbas e Ruínas)
  if ((C.drips || C.moss) && !pronto) {
    for (let r = 2; r < rows - 2; r += 3) for (let c = 2; c < cols - 2; c += 3) {
      if (solid(c, r) || (D.level?.id === "ruins" && r >= (D.__rfRow ?? 49) - 2) || R() > .16) continue;
      const cx = (c + .5) * t, cy = (r + .5) * t, blobs = [];
      for (let k = 0; k < 4 + R() * 4; k++) blobs.push([cx + (R() - .5) * t * 2, cy + (R() - .5) * t * 1.1, t * (.22 + R() * .42)]);
      if (!blobs.every(([x, y, rr]) => [[0, 0], [rr, 0], [-rr, 0], [0, rr], [0, -rr]].every(([a, b]) => !solid(Math.floor((x + a) / t), Math.floor((y + b) / t))))) continue; if (!cabe(c, r)) continue;
      /* forma: soma das manchas + ondulação, pixel a pixel; a pedra continua aparecendo no fundo da água */
      const x0 = Math.floor(cx - t * 2.2), y0 = Math.floor(cy - t * 1.6), w2 = Math.ceil(t * 4.4), h2 = Math.ceil(t * 3.2), f1 = R() * 9, f2 = R() * 9, M2 = new Uint8Array(w2 * h2);
      for (let b = 0; b < h2; b++) for (let a = 0; a < w2; a++) { let v = 0; const X = x0 + a, Y = y0 + b; for (const [x, y, rr] of blobs) { const q = ((X - x) / rr) ** 2 + ((Y - y) / (rr * .55)) ** 2; if (q < 2.4) v += (1 - q / 2.4) ** 2 } v += (Math.sin(X * .55 + f1) + Math.sin(Y * .8 + f2 + X * .2) + Math.sin(X * .23 - Y * .5 + f1)) * .035; if (v > .3 && !solid(Math.floor(X / t), Math.floor(Y / t))) M2[b * w2 + a] = v > .42 ? 2 : 1 }
      const em = (a, b) => a >= 0 && b >= 0 && a < w2 && b < h2 && M2[b * w2 + a]; marca([], 1, "poca"); espelho.g.fillStyle = "#fff";
      for (let b = 0; b < h2; b++) for (let a = 0; a < w2; a++) { const X = x0 + a, Y = y0 + b, m = em(a, b);
        if (!m) { if (em(a, b + 1) || em(a, b - 1)) { g.fillStyle = "rgba(0,0,0,.28)"; g.fillRect(X, Y, 1, 1) } continue }
        g.fillStyle = C.moss ? (m > 1 ? "rgba(8,24,22,.62)" : "rgba(12,30,22,.5)") : (m > 1 ? "rgba(8,13,22,.66)" : "rgba(12,15,20,.52)"); g.fillRect(X, Y, 1, 1);
        if (!em(a, b + 1)) { g.fillStyle = C.moss ? "rgba(170,205,170,.3)" : "rgba(190,205,225,.3)"; g.fillRect(X, Y, 1, 1) } else espelho.g.fillRect(X, Y, 1, 1) }
    }
  }
  // glacial: lençóis de gelo liso (formas irregulares que atravessam vários quadros) e dunas de neve
  if (C.ice) {
    for (let r = 2; r < rows - 2; r += 3) for (let c = 2; c < cols - 2; c += 3) {
      if (solid(c, r) || R() > .1) continue;
      const cx = (c + .5) * t, cy = (r + .5) * t, blobs = [];
      for (let k = 0; k < 3 + R() * 4; k++) blobs.push([cx + (R() - .5) * t * 2.4, cy + (R() - .5) * t * 1.6, t * (.5 + R() * .7)]);
      const ok = blobs.every(([x, y, rr]) => !solid(Math.floor(x / t), Math.floor(y / t)) && !solid(Math.floor((x + rr) / t), Math.floor(y / t)) && !solid(Math.floor((x - rr) / t), Math.floor(y / t)) && !solid(Math.floor(x / t), Math.floor((y + rr * .6) / t)) && !solid(Math.floor(x / t), Math.floor((y - rr * .6) / t)));
      if (!ok || !cabe(c, r)) continue;
      if (D.level?.id === "glacial" && D.groundLayer?.getTileAt?.(c, r) == null) continue;      // na mata nevada o lago já é gelo
      /* p216.414: forma única e irregular (antes eram elipses com o contorno aparecendo por dentro) */
      const x0 = Math.floor(cx - t * 2.6), y0 = Math.floor(cy - t * 2), w2 = Math.ceil(t * 5.2), h2 = Math.ceil(t * 4), f1 = R() * 9, f2 = R() * 9, M2 = new Uint8Array(w2 * h2);
      for (let b = 0; b < h2; b++) for (let a = 0; a < w2; a++) { let v = 0; const X = x0 + a, Y = y0 + b; for (const [x, y, rr] of blobs) { const q = ((X - x) / rr) ** 2 + ((Y - y) / (rr * .62)) ** 2; if (q < 2) v += (1 - q / 2) ** 2 } v += (Math.sin(X * .45 + f1) + Math.sin(Y * .7 + f2 + X * .15) + Math.sin(X * .2 - Y * .4 + f1)) * .04; if (v > .26 && !solid(Math.floor(X / t), Math.floor(Y / t))) M2[b * w2 + a] = 1 }
      const em = (a, b) => a >= 0 && b >= 0 && a < w2 && b < h2 && M2[b * w2 + a]; marca([], 1, "gelo"); espelho.g.fillStyle = "#fff";
      for (let b = 0; b < h2; b++) for (let a = 0; a < w2; a++) { const X = x0 + a, Y = y0 + b;
        if (!em(a, b)) { if (em(a, b + 1) || em(a, b - 1) || em(a - 1, b) || em(a + 1, b)) { g.fillStyle = "rgba(236,247,255,.5)"; g.fillRect(X, Y, 1, 1) } continue }
        const u = (a + b * 2) / (w2 + h2 * 2), d1 = (X + Y * 1.3 + f1 * 5) % 23, fx = d1 < 1.6 || (d1 > 4 && d1 < 4.8);
        g.fillStyle = !em(a, b - 1) ? "rgba(70,112,170,.9)" : fx ? "rgba(214,236,252,.75)" : `rgba(${150 - u * 50 | 0},${198 - u * 44 | 0},${238 - u * 24 | 0},.8)`; g.fillRect(X, Y, 1, 1); espelho.g.fillRect(X, Y, 1, 1) }
      g.strokeStyle = "rgba(235,248,255,.75)"; g.lineWidth = .5;                       // rachaduras
      for (let k = 0; k < 2; k++) { let px = cx + (R() - .5) * t, py = cy + (R() - .5) * t * .5; g.beginPath(); g.moveTo(px, py); for (let n = 0; n < 5; n++) { px += (R() - .5) * 6; py += (R() - .5) * 4; if (em(Math.floor(px) - x0, Math.floor(py) - y0)) g.lineTo(px, py) } g.stroke() }
    }
    for (let k = 0; k < cols * rows / 14; k++) {                                          // dunas: sombra azul macia
      const c = (R() * cols) | 0, r = (R() * rows) | 0; if (solid(c, r)) continue;
      const x = (c + R()) * t, y = (r + R()) * t, rr = t * (1 + R() * 1.5), q = g.createRadialGradient(x, y + rr * .3, 0, x, y + rr * .3, rr);
      q.addColorStop(0, "rgba(110,140,195,.16)"); q.addColorStop(1, "rgba(110,140,195,0)"); g.fillStyle = q; g.fillRect(x - rr, y - rr, rr * 2, rr * 2);
    }
  }
  // poças: escuras, com borda clara (reflexo do teto)
  for (const p of puddles) {
    const x = p.x * K, y = p.y * K, rx = 7 * p.s, ry = 3.2 * p.s;
    g.fillStyle = "rgba(14,18,22,.55)"; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2); g.fill();
    g.fillStyle = "rgba(120,150,170,.18)"; g.beginPath(); g.ellipse(x - rx * .25, y - ry * .3, rx * .5, ry * .35, 0, 0, Math.PI * 2); g.fill();
  }
  // deserto: desfoca a camada inteira (reduz e amplia com suavização, 2 vezes) — sem quadrados de azulejo
  if (C.soft) {
    for (const f of [4, 3]) {
      const sw = Math.max(1, Math.ceil(W / f)), sh2 = Math.max(1, Math.ceil(H / f)), tmp = document.createElement("canvas");
      tmp.width = sw; tmp.height = sh2; const tg = tmp.getContext("2d"); tg.imageSmoothingEnabled = true; tg.imageSmoothingQuality = "high";
      tg.drawImage(tex.getSourceImage(), 0, 0, sw, sh2);
      g.save(); g.globalCompositeOperation = "copy"; g.imageSmoothingEnabled = true; g.imageSmoothingQuality = "high"; g.drawImage(tmp, 0, 0, W, H); g.restore();
    }
  }
  tex.refresh();
  const im = S.add.image(0, 0, key).setOrigin(0).setScale(1 / K).setDepth(.5);
  im.__lzSkip = 1; pronto && im.setVisible(!1);
  // p216.412: a pintura do chão ficava na memória depois de sair da fase (até 18 MB cada; no Infinito, uma por profundidade)
  S.events.once("shutdown", () => { const X = S.textures, velhas = [key, key + "-lava"].map((k) => [k, X.exists(k) ? X.get(k) : null]); setTimeout(() => { for (const [k, t] of velhas) try { t && X.exists(k) && X.get(k) === t && X.remove(k) } catch (e) {} }, 1200) });
  // fortaleza: veios de lava nas rachaduras (camada ADD que pulsa) e pontos de luz
  let lava = null; const lavaPts = [];
  if (C.lava && !pronto) {
    const lk = key + "-lava";
    if (S.textures.exists(lk)) S.textures.remove(lk);
    const lt = S.textures.createCanvas(lk, W, H), lg = lt.getContext();
    for (let r = 1; r < rows - 1; r++) for (let c = 1; c < cols - 1; c++) {
      if (solid(c, r) || R() > .045) continue;
      let px = (c + R()) * t, py = (r + R()) * t; const pts = [[px, py]];
      let ang = R() * Math.PI * 2;                     // rachadura: segue numa direção, com quebras curtas
      for (let k = 0; k < 5 + R() * 7; k++) { ang += (R() - .5) * 1.1; const st = 3 + R() * 4; px += Math.cos(ang) * st; py += Math.sin(ang) * st; pts.push([px, py]) }
      for (const [w, col] of [[3.2, "rgba(255,70,10,.28)"], [1.6, "rgba(255,130,30,.75)"], [.7, "rgba(255,230,140,.95)"]]) {
        lg.strokeStyle = col; lg.lineWidth = w; lg.lineJoin = "round"; lg.beginPath(); lg.moveTo(pts[0][0], pts[0][1]);
        for (const q of pts.slice(1)) lg.lineTo(q[0], q[1]);
        lg.stroke();
      }
      g.strokeStyle = "rgba(20,6,2,.7)"; g.lineWidth = 2.4; g.beginPath(); g.moveTo(pts[0][0], pts[0][1]); for (const q of pts.slice(1)) g.lineTo(q[0], q[1]); g.stroke();
      if (R() < .5) lavaPts.push({ x: pts[pts.length >> 1][0] / K, y: pts[pts.length >> 1][1] / K, type: "LAVA" });
    }
    tex.refresh(); lt.refresh();
    lava = S.add.image(0, 0, lk).setOrigin(0).setScale(1 / K).setDepth(.6).setBlendMode(j.BlendModes.ADD);
    lava.__lzSkip = 1;
    S.tweens.add({ targets: lava, alpha: { from: .65, to: 1 }, duration: 1600, yoyo: true, repeat: -1, ease: "Sine.easeInOut" });
  }
  return { im, puddles, key, lava, lavaPts, espelho };
}

function __ambSetup(S) {
  const b = __ambBiome(S);
  if (!b || S.__amb || window.__ambOff) return;
  const C = __AMB[b], D = S.dungeon, Q = () => (window.__gfxQ ? window.__gfxQ() : 2);
  if (Q() < 1) return;
  __ambTex(S);
  let seed = 0; for (const ch of String(D.level?.seed ?? D.level?.id ?? "x") + b) seed = (seed * 31 + ch.charCodeAt(0)) >>> 0;
  const R = () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296);
  const A = { b, C, objs: [], lights: [], casts: new Map(), relief: false, litObjs: [], litT: 0 };
  S.__amb = A;
  const T = dt, G = D.grid, solid = (c, r) => c < 0 || r < 0 || c >= D.cols || r >= D.rows || G[r][c] !== 0;

  // 1) chão: contato, manchas, poças
  const P = __ambPaint(S, C, R);
  A.objs.push(P.im); A.agua = P.espelho;
  if (P.lava) A.objs.push(P.lava);
  A.extraLights = P.lavaPts.slice(0, 40).map((p) => ({ ...p, col: 0xff5a18, r: 120, i: .9 }));

  // ruínas: fachos de luz do dia entrando por buracos do teto (um por sala grande, no meio do chão)
  if (C.shafts) {
    if (!S.textures.exists("amb-shaft")) {
      const st = S.textures.createCanvas("amb-shaft", 64, 160), sg = st.getContext();
      const q = sg.createLinearGradient(0, 0, 0, 160); q.addColorStop(0, "rgba(255,250,215,0)"); q.addColorStop(.25, "rgba(255,250,215,.35)"); q.addColorStop(1, "rgba(255,250,215,.6)");
      sg.fillStyle = q; sg.beginPath(); sg.moveTo(22, 0); sg.lineTo(42, 0); sg.lineTo(60, 160); sg.lineTo(4, 160); sg.closePath(); sg.fill();
      const e = sg.createRadialGradient(32, 150, 0, 32, 150, 30); e.addColorStop(0, "rgba(255,250,220,.55)"); e.addColorStop(1, "rgba(255,250,220,0)");
      sg.fillStyle = e; sg.fillRect(0, 110, 64, 50); st.refresh();
    }
    for (const rm of (D.level?.rooms || [])) {
      const rc = rm.rect || rm.def?.rect || rm; if (!rc || rc.w < 6 || rc.h < 5 || R() > .7) continue;
      const fx = (rc.x + rc.w * (.3 + R() * .4)) * T, fy = (rc.y + rc.h * (.4 + R() * .3)) * T;
      const sh = S.add.image(fx, fy, "amb-shaft").setOrigin(.5, 1).setBlendMode(j.BlendModes.ADD).setAlpha(.4).setVisible(!!window.__cvOff).setDepth(9002).setRotation(-.18).setScale(1.2, 1.4);
      sh.__lzSkip = 1; window.__cvOff ? A.objs.push(sh) : sh.setScale(.01);   // p216.414: os feixes agora são do cenario-vivo.js
      S.tweens.add({ targets: sh, alpha: { from: .28, to: .42 }, duration: 3000 + R() * 2000, yoyo: true, repeat: -1, ease: "Sine.easeInOut" });
      A.extraLights.push({ x: fx, y: fy - 10, col: 0xfff2d0, r: 170, i: .8, type: "SUN" });
    }
  }

  // deserto: correção de cor na câmera do mundo (menos saturação, um pouco menos de contraste quente)
  if (C.grade) {
    try {
      const cam = S.cameras.main, fx = cam.filters?.internal?.addColorMatrix?.();
      if (fx) {
        fx.colorMatrix.saturate(-.24); fx.colorMatrix.brightness(.97, true);
        A.grade = fx;
        S.events.once("shutdown", () => { try { cam.filters.internal.remove(fx) } catch (e) {} });
      }
    } catch (e) { console.warn("[ambiente] cor deserto", e) }
  }
  // glacial: os halos de luz da fase (feitos para piso escuro) estouram na neve branca — ficam bem mais fracos
  if (C.frost || C.dimHalo) {
    const dim = () => { for (const o of S.children.list) if (o.texture?.key === "light" && (o.blendMode === 1 || o.blendMode === "ADD") && !o.__ambDim) { o.__ambDim = 1; if (o.displayWidth > 140) { o.setVisible(false); A.hidden = (A.hidden || []).concat(o) } else o.setScale(o.scaleX * .5, o.scaleY * .5) } };
    dim(); S.time.delayedCall(1500, dim);
  }
  // glacial: névoa fria rasteira (poucas manchas grandes que derivam devagar)
  if (C.fog) {
    if (!S.textures.exists("amb-fog")) {
      const ft = S.textures.createCanvas("amb-fog", 128, 64), fg = ft.getContext();
      for (let k = 0; k < 9; k++) { const x = 20 + Math.random() * 88, y = 18 + Math.random() * 28, r = 14 + Math.random() * 18, q = fg.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, "rgba(205,225,250,.14)"); q.addColorStop(1, "rgba(225,240,255,0)"); fg.fillStyle = q; fg.fillRect(0, 0, 128, 64) }
      ft.refresh();
    }
    const v = S.cameras.main.worldView;
    for (let k = 0; k < 4; k++) {
      const f = S.add.image(v.x + R() * v.width, v.y + R() * v.height, "amb-fog").setScale(2.5 + R() * 2, 1.4 + R()).setAlpha(.05 + R() * .05).setDepth(8980);
      f.__lzSkip = 1; f.__fx = (R() < .5 ? -1 : 1) * (4 + R() * 6); A.objs.push(f); (A.fog = A.fog || []).push(f);
    }
  }
  // glacial: brilhos do gelo e bafo de vapor
  if (C.ice && !S.textures.exists("amb-glint")) {
    const gt = S.textures.createCanvas("amb-glint", 7, 7), gg = gt.getContext();
    gg.fillStyle = "rgba(255,255,255,1)"; gg.fillRect(3, 0, 1, 7); gg.fillRect(0, 3, 7, 1); gg.fillStyle = "rgba(200,235,255,.8)"; gg.fillRect(2, 2, 3, 3); gt.refresh();
  }
  if (C.breath && !S.textures.exists("amb-puff")) {
    const pt = S.textures.createCanvas("amb-puff", 16, 16), pg = pt.getContext(), q = pg.createRadialGradient(8, 8, 0, 8, 8, 8);
    q.addColorStop(0, "rgba(240,248,255,.7)"); q.addColorStop(1, "rgba(240,248,255,0)"); pg.fillStyle = q; pg.fillRect(0, 0, 16, 16); pt.refresh();
  }

  // 2) teias nos cantos internos de cima
  if (C.webs && S.textures.exists("web")) {
    for (let r = 1; r < D.rows; r++) for (let c = 1; c < D.cols - 1; c++) {
      if (solid(c, r) || !solid(c, r - 1)) continue;
      const L = solid(c - 1, r), Rr = solid(c + 1, r);
      if ((L || Rr) && R() < C.webs) {
        const w = S.add.image(c * T + (L ? 2 : T - 2), r * T + 2, "web").setOrigin(L ? 0 : 1, 0).setFlipX(!L).setAlpha(.55).setScale(.8 + R() * .3).setDepth(2);
        w.__lzSkip = 1; A.objs.push(w);
      }
    }
  }

  // glacial: montes de neve e cristais de gelo encostados nas paredes (só enfeite, sem colisão)
  if (C.frost) {
    const keys = ["snow-pile", "ice-crystal"].filter((k) => S.textures.exists(k));
    if (keys.length) for (let r = 1; r < D.rows - 1; r++) for (let c = 1; c < D.cols - 1; c++) {
      if (solid(c, r) || !(solid(c, r - 1) || solid(c - 1, r) || solid(c + 1, r)) || R() > .07) continue;
      const k = keys[(R() * keys.length) | 0], x = c * T + T * (.25 + R() * .5), y = r * T + T * (solid(c, r - 1) ? .55 : .6 + R() * .3);
      const novo = S.textures.exists("rfm-glacial-p") && !S.level?.endless && (k === "ice-crystal" ? ["cristal2", "cristal2", "cristal"] : ["monte", "monte2", solid(c, r - 1) && !solid(c - 1, r) && !solid(c + 1, r) ? "monteG" : "monte2"])[(R() * 3) | 0];   // arte nova da Cidadela Glacial
      const o = (novo ? S.add.image(x, y, "rfm-glacial-p", novo) : S.add.image(x, y, k).setScale(k === "ice-crystal" ? .55 + R() * .25 : .6 + R() * .3)).setOrigin(.5, 1).setFlipX(R() < .5).setDepth(y);
      A.objs.push(o);
    }
  }

  // 3) gotas pingando nas poças
  if (C.drips && P.puddles.length) {
    const drip = () => {
      if (!S.__amb || !S.sys.isActive()) return;
      const v = S.cameras.main.worldView, vis = P.puddles.filter((p) => v.contains(p.x, p.y));
      if (vis.length) {
        const p = vis[(R() * vis.length) | 0], d = S.add.image(p.x, p.y - 70, "amb-drop").setDepth(p.y + 1).setAlpha(.9);
        d.__lzSkip = 1;
        S.tweens.add({ targets: d, y: p.y, duration: 420, ease: "Quad.easeIn", onComplete: () => {
          d.destroy();
          const ring = S.add.image(p.x, p.y, "amb-ring").setDepth(1).setScale(.3).setAlpha(.8); ring.__lzSkip = 1;
          S.tweens.add({ targets: ring, scale: 1.2 * p.s, alpha: 0, duration: 700, onComplete: () => ring.destroy() });
        } });
      }
      A.dripT = S.time.delayedCall(700 + R() * 1600, drip);
    };
    A.dripT = S.time.delayedCall(900, drip);
  }

  // 4) pó caindo do teto, de vez em quando, perto das paredes
  if (C.dust) {
    const dust = () => {
      if (!S.__amb || !S.sys.isActive()) return;
      const v = S.cameras.main.worldView;
      const c = Math.floor((v.x + R() * v.width) / T), r = Math.floor((v.y + R() * v.height) / T);
      if (!solid(c, r) && solid(c, r - 1)) {
        for (let k = 0; k < 5 + R() * 5; k++) {
          const p = S.add.image(c * T + R() * T, r * T - 4, "amb-dust").setDepth(9001).setAlpha(.7); p.__lzSkip = 1;
          S.tweens.add({ targets: p, y: p.y + 30 + R() * 30, x: p.x + (R() - .5) * 10, alpha: 0, duration: 1400 + R() * 900, delay: k * 60, onComplete: () => p.destroy() });
        }
      }
      A.dustT = S.time.delayedCall(1800 + R() * 3000, dust);
    };
    A.dustT = S.time.delayedCall(2000, dust);
  }

  // 5) luz com relevo (gráfico alto)
  const relief = (on) => {
    if (on === A.relief) return;
    A.relief = on;
    const layers = [D.groundLayer, D.wallLayer, ...S.children.list.filter((o) => o.texture && (o.texture.key === C.top || o.texture.key === C.face))];
    if (on) {
      for (const k of [C.tiles, C.top, C.face]) __ambNormal(S, k, k === C.tiles ? 3.2 : 2.6);
      S.lights.enable().setAmbientColor(C.amb);
      for (const o of layers) o?.setLighting?.(true);
      A.hero = S.lights.addLight(0, 0, 300, C.hero, C.heroI || 1.9, 90);
      A.lights = (D.lightSources || D.torches || []).map((t) => { const L = S.lights.addLight(t.x, t.y, 210, C.torch, C.torchI || 1.3, 50); L.__f = R() * 10; L.__b = C.torchI || 1.3; return L });
      for (const e of A.extraLights || []) { const L = S.lights.addLight(e.x, e.y, e.r, e.col, e.i, 60); L.__f = R() * 10; L.__b = e.i; L.__steady = e.type === "SUN"; A.lights.push(L) }
      if (S.__lz) S.__lz.C = { ...S.__lz.C, d: Math.min(S.__lz.C.d, C.esc ?? .18) };   // a luz com relevo já escurece: a camada de sombra alivia
    } else {
      for (const o of S.children.list) o.__ambLit = 0;
      for (const o of layers) o?.setLighting?.(false);
      for (const o of A.litObjs) o.active && o.setLighting?.(false);
      A.litObjs.length = 0;
      for (const L of [A.hero, ...A.lights]) L && S.lights.removeLight(L);
      A.hero = null; A.lights = [];
      S.lights.disable();
      if (S.__lz) S.__lz.C = __lzCfg(S) || S.__lz.C;
    }
  };
  // relevo: só no gráfico alto e fora de celular/tablet (ou em aparelho com 8+ núcleos)
  const strong = () => !(("ontouchstart" in window) || (navigator.maxTouchPoints || 0) > 0) || (navigator.hardwareConcurrency || 4) >= 8;
  A.apply = () => { const q = Q(); relief(q >= 2 && strong() && !C.noRelief); for (const o of A.objs) o.setVisible(q >= 1) };
  try { A.apply() } catch (e) { console.warn("[ambiente] relevo", e); A.relief = false }

  // tudo o que está no mundo (herói, inimigos, objetos) recebe a mesma luz: sem isso ficariam "acesos" no escuro
  const litScan = () => {
    const walk = (list) => {
      for (const o of list) {
        if (o.list) { if (o !== S.playerVisual?.container) walk(o.list); continue }   // o herói carrega a tocha: fica com a cor dele
        if (o.__ambLit || o.__lzSkip || (o.type !== "Image" && o.type !== "Sprite") || !o.setLighting) continue;
        if (o.blendMode === 1 || o.scrollFactorX === 0 || o.depth >= 8000) { o.__ambLit = 1; continue }
        const k = o.texture?.key || "";
        if (/^(lz-|amb-|light$|__)/.test(k)) { o.__ambLit = 1; continue }
        o.setLighting(true); o.__ambLit = 1; A.litObjs.push(o);
      }
    };
    walk(S.children.list);
    if (A.litObjs.length > 600) A.litObjs = A.litObjs.filter((o) => o.active);
  };

  // 6) sombras projetadas + tremulação das luzes
  let t = 0;
  const near = (x, y) => {
    let best = null, bd = 1e9;
    for (const s of [...(D.lightSources || D.torches || []), ...(A.extraLights || [])]) { const d = (s.x - x) ** 2 + (s.y - y) ** 2; if (d < bd) { bd = d; best = s } }
    return bd < 260 * 260 ? [best, Math.sqrt(bd)] : null;
  };
  const castFor = (o) => {
    if (!o || !o.active || o.dead) { const c = A.casts.get(o); if (c) { c.destroy(); A.casts.delete(o) } return }
    const n = near(o.x, o.y);
    let c = A.casts.get(o);
    if (!n) { c && c.setVisible(false); return }
    if (!c) { c = S.add.image(0, 0, "amb-cast").setOrigin(.5, 0).setDepth(1); c.__lzSkip = 1; A.casts.set(o, c) }
    const [s, d] = n, ang = Math.atan2(o.y - s.y, o.x - s.x);
    c.setVisible(true).setPosition(o.x, o.y + 10).setRotation(ang - Math.PI / 2)
      .setScale(.75, Math.min(1.8, .55 + d / 120)).setAlpha(Math.max(0, .85 - d / 320));
  };
  const step = (_, dtMs) => {
    if (!S.sys.isActive() || !S.player) return;
    t += dtMs;
    if (A.relief && (A.litT -= dtMs) <= 0) { A.litT = 400; litScan() }
    if (A.relief && A.hero) {
      A.hero.x = S.player.x - 6; A.hero.y = S.player.y - 34;   // a tocha fica acima do ombro: luz por cima, sem estourar o herói
      A.hero.intensity = (C.heroI || 1.9) + Math.sin(t * .011) * .05 + Math.sin(t * .029) * .04;
      // só as 4 tochas mais perto do herói ficam acesas no shader (cada luz custa em todos os pixels iluminados)
      if ((A.selT = (A.selT || 0) - dtMs) <= 0) {
        A.selT = 300;
        const px = S.player.x, py = S.player.y;
        const ord = A.lights.slice().sort((a, b) => ((a.x - px) ** 2 + (a.y - py) ** 2) - ((b.x - px) ** 2 + (b.y - py) ** 2));
        ord.forEach((L, i) => { L.visible = i < 4 && (L.x - px) ** 2 + (L.y - py) ** 2 < 520 * 520 });
      }
      for (const L of A.lights) if (!L.__steady) L.intensity = L.__b + (Math.sin(t * .013 + L.__f) * .12 + Math.sin(t * .031 + L.__f) * .06) * Math.min(1, L.__b);
    }
    if (A.fog) {
      const v = S.cameras.main.worldView;
      for (const f of A.fog) {
        f.x += f.__fx * dtMs / 1000;
        if (f.x < v.x - 260) f.x = v.right + 200; else if (f.x > v.right + 260) f.x = v.x - 200;
        if (f.y < v.y - 120 || f.y > v.bottom + 120) f.y = v.y + R() * v.height;
      }
    }
    if (C.ice && Q() >= 1 && (A.glT = (A.glT || 0) - dtMs) <= 0) {      // gelo: brilho que pisca perto do herói
      A.glT = 140 + R() * 220;
      const a = R() * Math.PI * 2, d = 30 + R() * 150, x = S.player.x + Math.cos(a) * d, y = S.player.y + Math.sin(a) * d * .7;
      const c = Math.floor(x / T), r = Math.floor(y / T);
      if (!solid(c, r)) {
        const gl = S.add.image(x, y, "amb-glint").setBlendMode(j.BlendModes.ADD).setDepth(2).setScale(0).setAlpha(.9); gl.__lzSkip = 1;
        S.tweens.add({ targets: gl, scale: .6 + R() * .5, duration: 220, yoyo: true, onComplete: () => gl.destroy() });
      }
    }
    if (C.breath && Q() >= 1 && (A.brT = (A.brT || 0) - dtMs) <= 0) {   // frio: bafo de vapor
      A.brT = 700;
      const who = [S.player, ...(S.enemies?.getChildren?.() || []).filter((e) => e.active && !e.dead && S.cameras.main.worldView.contains(e.x, e.y))].filter((o) => R() < .45);
      for (const o of who.slice(0, 4)) {
        const fx = o.facing?.x ?? (o.flipX ? -1 : 1) ?? 1;
        const p = S.add.image(o.x + fx * 6, o.y - 14, "amb-puff").setDepth(o.y + 2).setScale(.25).setAlpha(.75); p.__lzSkip = 1;
        S.tweens.add({ targets: p, x: p.x + fx * 10, y: p.y - 8, scale: .9, alpha: 0, duration: 900, onComplete: () => p.destroy() });
      }
    }
    if (Q() >= 1) {
      castFor(S.player);
      for (const e of S.enemies?.getChildren?.() || []) castFor(e);
      if (S.__petObj) castFor(S.__petObj);
      for (const [o, c] of A.casts) if (!o.active) { c.destroy(); A.casts.delete(o) }
    }
  };
  S.events.on("update", step);
  S.events.once("shutdown", () => {
    S.events.off("update", step);
    for (const c of A.casts.values()) c.destroy();
    try { S.lights.disable() } catch (e) {}
    S.__amb = null;
  });
}

(function () {
  const C0 = Sd.prototype.create;
  Sd.prototype.create = function () {
    const r = C0.apply(this, arguments);
    if (this.levelId === "coliseu" || this.levelId === "industrial" || this.levelId === "kagoshima" || this.levelId === "mata" || this.levelId === "dunmere" || this.levelId === "irkal" || this.levelId === "severin") return r;   // cenário próprio (chão já vem com sombras e desgaste desenhados)
    try { this.time.delayedCall(90, () => { try { __ambSetup(this) } catch (e) { console.warn("[ambiente]", e) } }) } catch (e) {}
    return r;
  };
  const hook = () => { const g = window.__DED_GAME; if (!g) return setTimeout(hook, 500); g.events.on("settings:changed", () => { try { g.scene.getScene("Game")?.__amb?.apply?.() } catch (e) {} }) };
  hook();
})();
