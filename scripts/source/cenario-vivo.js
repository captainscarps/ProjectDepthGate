/* ══ Cenário vivo (p216.414) ═══════════════════════════════════════════════════════════════════════════════════════
   Seis efeitos, todos em pixel art e sem borrar a tela:
   1. REFLEXO: herói, inimigos, companheiros, chefes, objetos, tochas e as margens aparecem de cabeça para baixo na água,
      no gelo e nas poças, com ondulação. As máscaras de água ficam em assets/pixel-art/agua (<nome>-m.png = onde há
      água, <nome>-r.webp = margem já espelhada), em meia resolução. Tudo é desenhado numa textura do tamanho da tela,
      recortado pela terra e mostrado em faixas de 4 px que balançam. Só trabalha com água à vista.
   2. LUZ VOLUMÉTRICA: feixes presos ao mapa, com poeira subindo dentro; some com chuva e neblina e fica azulada à noite.
   3. DISPERSÃO: a luz das tochas se espalha numa bruma com textura, e névoa rasteira com a cor do lugar.
   4. SOMBRA NO FORMATO: cada objeto do cenário projeta a própria silhueta no chão.
   5. VARIAÇÃO DO CHÃO: um ruído suave (multiplicado) quebra a repetição do piso; um único retângulo, sem custo de memória.
   6. RASTRO DO DASH: borrão contínuo na direção do movimento, com as cores do personagem; vale para investidas de inimigos.
   Qualidade gráfica: baixa = só o rastro · média = sem bruma, poeira nem reflexo de objetos · alta = tudo.
   Desligar para comparar: window.__cvOff = 1 antes de entrar na fase.                                                  */
const __CV_AGUA = {"forest":[["forest-0",3220,100,680,488,"agua"],["forest-1",1428,2004,212,148,"agua"],["forest-2",2484,788,86,278,"agua"]],"bosque":[["bosque",3256,28,266,1238,"agua"]],"rio":[["rio",0,0,3072,2304,"agua"]],"hub":[["hub-0",80,96,236,84,"agua"],["hub-1",0,796,1024,324,"agua"]],"ruins":[["ruins",1368,1768,318,334,"agua"]],"glacial":[["glacial",1296,1888,404,242,"gelo"]],"temple":[["temple",944,696,254,140,"agua"]],"castle":[["castle-0",0,1012,1920,188,"agua"],["castle-1",116,1280,434,306,"agua"]],"rio2":[["rio2",0,0,5120,2048,"mar"]]};
/* a: força do feixe · f: cor · int: só dentro de salas · n: névoa [cor, força] */
const __CV_CEU = {
  forest: { f: 0xfff0b4, a: .24, c: 1 }, bosque: { f: 0xe0ffb0, a: .26, c: 1, n: [0x90c8a0, .1] }, rio: { f: 0xfff6d8, a: .13, c: 1 },
  hub: { f: 0xfff2c4, a: .13, c: 1 }, castle: { f: 0xfff0c8, a: .18, c: 1 }, castelo: { f: 0xc8a8ff, a: .2, int: 1, n: [0x7a58b0, .12] },
  morta: { f: 0xb8c4ff, a: .2, n: [0x9a98c4, .2] }, cripta: { f: 0xb4c4ff, a: .2, n: [0x8e96c0, .08] }, bruxa: { f: 0xb4c4ff, a: .16, n: [0x8e96c0, .07] },
  ruins: { f: 0xf2ffc8, a: .24, int: 1, n: [0x9cc4a0, .07] }, catacombs: { f: 0xb8ccff, a: .17, int: 1, n: [0x9a8c7c, .09] },
  dorf_cave: { f: 0xc8b8ff, a: .16, int: 1, n: [0x8c8ca8, .14] },
  fortress: { f: 0xff9a50, a: .12, int: 1, n: [0x9a4a30, .12] }, vulcao: { n: [0xa04a28, .12] }, rift: { f: 0xc8a0ff, a: .2, n: [0x9a78d0, .16] },
  glacial: { f: 0xd8ecff, a: .08, int: 1, sp: 1 }, frozen: { f: 0xd8ecff, a: .08, int: 1, sp: 1 }, temple: { f: 0xfff0d0, a: .07 }, desert: { f: 0xfff0d0, a: .07 },
  coliseu: { f: 0xfff0c4, a: .13 }, industrial: { f: 0xffc890, a: .15, n: [0x9a8070, .1] }, rio2: { n: [0x7890c0, .16] }, graveyard: { f: 0xb8c4ff, a: .2, n: [0x9098b8, .08] },
};
/* poças do Bosque: o azul chapado do pacote vira água escura de mata, com margem de lama e borda clara */
function __cvPocaMata(S, o) {
  const k = "cv-pm-" + o.texture.key + "-" + o.frame.name;
  if (!S.textures.exists(k)) {
    const f = o.frame, w = f.cutWidth, h = f.cutHeight, cv = document.createElement("canvas"); cv.width = w; cv.height = h;
    const g = cv.getContext("2d", { willReadFrequently: true }); g.drawImage(f.source.image, f.cutX, f.cutY, w, h, 0, 0, w, h);
    const im = g.getImageData(0, 0, w, h), a = im.data, A = new Uint8Array(w * h); for (let i = 0; i < A.length; i++) A[i] = a[i * 4 + 3] > 90 ? 1 : 0;
    const D = new Uint8Array(w * h).fill(9), em = (x, y) => x >= 0 && y >= 0 && x < w && y < h && A[y * w + x];
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (A[y * w + x]) { let d = 9; for (let j = -4; j <= 4; j++) for (let i = -4; i <= 4; i++) if (!em(x + i, y + j)) d = Math.min(d, Math.max(Math.abs(i), Math.abs(j))); D[y * w + x] = d }
    for (let i = 0; i < A.length; i++) { if (!A[i]) { a[i * 4 + 3] = 0; continue } const d = D[i], y = i / w | 0, c = d <= 1 ? [58, 46, 30] : d === 2 ? [96, 134, 118] : d <= 4 ? [44, 88, 88] : [30, 68 + (y % 5 === 0 ? 6 : 0), 78]; a[i * 4] = c[0]; a[i * 4 + 1] = c[1]; a[i * 4 + 2] = c[2]; a[i * 4 + 3] = d <= 1 ? 170 : 235 }
    g.putImageData(im, 0, 0); S.textures.addCanvas(k, cv);
  }
  const sx = o.scaleX, sy = o.scaleY; o.setTexture(k).setScale(sx, sy).clearTint();
}
function __cvCeu(S, hub) {
  if (hub) return __CV_CEU.hub;
  const id = String(S.levelId || ""), D = S.dungeon;
  if (id === "castle" && (S.level?.rooms || []).some((r) => /por[aã]o/i.test(r.name || r.title || r.id))) return { ...__CV_CEU.castelo, f: 0 };      // porão: não entra luz de cima
  if (id === "castle") return /^(f|b)/.test(String(S.castleFloor || S.level?.castleFloor || "")) || S.level?.rooms?.some((r) => /^[tsf]-/.test(r.id)) ? __CV_CEU.castelo : __CV_CEU.castle;
  if (__CV_CEU[id]) return __CV_CEU[id];
  const t = String(S.level?.biome || S.level?.themeId || "").toLowerCase();
  for (const k in __CV_CEU) if (t.includes(k)) return __CV_CEU[k];
  return null;
}

/* ── texturas (feitas uma vez) ── */
function __cvTex(S) {
  const X = S.textures; if (X.exists("cv-ruido")) return;
  const mk = (k, w, h, fn) => { const t = X.createCanvas(k, w, h), g = t.getContext(); fn(g, w, h); t.refresh(); return t };
  /* ruído fBm que se repete sem emenda */
  let sd = 90210; const rnd = () => ((sd = (sd * 1664525 + 1013904223) >>> 0) / 4294967296);
  const campo = (w, h, base, oit) => { const o = new Float32Array(w * h); let amp = 1, tot = 0;
    for (let q = 0, n = base; q < oit; q++, n *= 2, amp *= .5) { const m = Math.max(1, Math.round(n * h / w)), G = Float32Array.from({ length: n * m }, rnd); tot += amp;
      for (let y = 0; y < h; y++) { const fy = y / h * m, y0 = fy | 0, a = fy - y0, sy = a * a * (3 - 2 * a), y1 = (y0 + 1) % m;
        for (let x = 0; x < w; x++) { const fx = x / w * n, x0 = fx | 0, b = fx - x0, sx = b * b * (3 - 2 * b), x1 = (x0 + 1) % n;
          const p = G[y0 * n + x0] * (1 - sx) + G[y0 * n + x1] * sx, r = G[y1 * n + x0] * (1 - sx) + G[y1 * n + x1] * sx; o[y * w + x] += (p * (1 - sy) + r * sy) * amp } } }
    for (let i = 0; i < o.length; i++) o[i] /= tot; return o };
  const pinta = (g, w, h, F, fn) => { const id = g.createImageData(w, h), d = id.data; for (let i = 0; i < w * h; i++) { const c = fn(F, i, i % w, (i / w) | 0); d[i * 4] = c[0]; d[i * 4 + 1] = c[1]; d[i * 4 + 2] = c[2]; d[i * 4 + 3] = c[3] } g.putImageData(id, 0, 0) };
  /* chão: manchas largas (claro/escuro e quente/frio) + desgaste miúdo bem fraco */
  { const A = campo(512, 512, 4, 5), B = campo(512, 512, 3, 3), M = campo(512, 512, 64, 2);
    mk("cv-ruido", 512, 512, (g, w, h) => pinta(g, w, h, A, (F, i) => { let v = 1 - Math.max(0, .62 - F[i]) * .62; v -= Math.max(0, M[i] - .66) * .28; const q = (B[i] - .5) * .14; v = Math.min(1, v); const p = (z) => Math.max(0, Math.min(255, Math.round(z * 64) * 4)); return [p(v + Math.min(0, q)), p(v - Math.abs(q) * .25), p(v - Math.max(0, q)), 255] })) }
  /* névoa e bruma */
  { const N = campo(256, 128, 5, 4); mk("cv-nevoa", 256, 128, (g, w, h) => pinta(g, w, h, N, (F, i) => { const v = Math.max(0, F[i] - .4) * 2.6; return [255, 255, 255, Math.min(255, v * v * 255) | 0] })) }
  { const N = campo(128, 128, 5, 4); mk("cv-bruma", 128, 128, (g, w, h) => pinta(g, w, h, N, (F, i, x, y) => { const r = Math.hypot(x - 63.5, y - 63.5) / 64, k = Math.max(0, 1 - r); return [255, 255, 255, (k * k * (.35 + 1.5 * Math.max(0, F[i] - .32)) * 235) | 0] })) }
  /* cáusticas da água: linhas finas onde o ruído cruza o meio */
  { const N = campo(128, 128, 7, 2), P = campo(128, 128, 9, 2); mk("cv-caus", 128, 128, (g, w, h) => pinta(g, w, h, N, (F, i) => { const v = Math.max(0, 1 - Math.abs(F[i] - P[i]) * 16); return [255, 255, 255, v > .72 ? 210 : v > .4 ? 90 : 0] })) }
  /* feixe: vários raios de larguras diferentes, macios nas bordas, some em cima e embaixo */
  { const N = campo(160, 320, 6, 3); mk("cv-feixe", 160, 320, (g, w, h) => pinta(g, w, h, N, (F, i, x, y) => {
      const t = y / h, ab = .55 + t * .45; let v = 0;
      for (const [c, l, f] of [[.26, .1, .75], [.45, .05, .5], [.6, .13, 1], [.8, .045, .55]]) { const cx = .5 + (c - .5) * ab, d = Math.abs(x / w - cx) / (l * ab); if (d < 1) v = Math.max(v, f * (1 - d * d) * (1 - d * d)) }
      const env = Math.min(1, t * 3.2) * Math.min(1, (1 - t) * 4.2); return [255, 255, 255, (v * env * (.6 + F[i] * .7) * 200) | 0] })) }
  mk("cv-mote", 4, 4, (g) => { g.fillStyle = "rgba(255,255,255,.9)"; g.fillRect(1, 1, 2, 2); g.fillStyle = "rgba(255,255,255,.4)"; g.fillRect(0, 1, 4, 2); g.fillRect(1, 0, 2, 4) });
  mk("cv-poca", 128, 56, (g) => { const q = g.createRadialGradient(64, 28, 0, 64, 28, 64); q.addColorStop(0, "rgba(255,255,255,.8)"); q.addColorStop(.5, "rgba(255,255,255,.3)"); q.addColorStop(1, "rgba(255,255,255,0)"); g.save(); g.translate(0, 28 * (1 - 28 / 64)); g.scale(1, 28 / 64); g.fillStyle = q; g.fillRect(0, -36, 128, 128); g.restore() });
  mk("cv-raio", 20, 64, (g) => { for (let y = 0; y < 64; y += 2) { const k = 1 - y / 64, l = 3 + (rnd() * 7 * (.4 + k)) | 0; g.fillStyle = `rgba(255,255,255,${(.75 * k * (.55 + rnd() * .45)).toFixed(2)})`; g.fillRect(10 - (l >> 1) + ((rnd() - .5) * 4 | 0), y, l, 2) } });
  mk("cv-glint", 7, 5, (g) => { g.fillStyle = "rgba(255,255,255,.95)"; g.fillRect(2, 2, 3, 1); g.fillStyle = "rgba(255,255,255,.45)"; g.fillRect(0, 2, 7, 1); g.fillRect(3, 1, 1, 3) });
  mk("cv-risco", 48, 3, (g) => { const q = g.createLinearGradient(0, 0, 48, 0); q.addColorStop(0, "rgba(255,255,255,0)"); q.addColorStop(1, "rgba(255,255,255,.9)"); g.fillStyle = q; g.fillRect(0, 1, 48, 1); g.fillStyle = "rgba(255,255,255,.25)"; g.fillRect(24, 0, 24, 3) });
  mk("cv-branco", 4, 4, (g) => { g.fillStyle = "#fff"; g.fillRect(0, 0, 4, 4) });
}

/* quantos pixels vazios existem embaixo do desenho (para o reflexo e a sombra encostarem no pé) */
const __cvPe = (() => {
  const mem = new Map(), cv = document.createElement("canvas"), g = cv.getContext("2d", { willReadFrequently: true });
  return (f) => {
    const k = f.texture.key + "|" + f.name; let v = mem.get(k); if (v) return v;
    v = { b: 0, l: 0, r: f.width, w: f.width };
    try {
      const w = f.cutWidth, h = f.cutHeight; cv.width = w; cv.height = h; g.drawImage(f.source.image, f.cutX, f.cutY, w, h, 0, 0, w, h);
      const d = g.getImageData(0, 0, w, h).data; let y = h - 1;
      for (; y > 0; y--) { let n = 0; for (let x = 0; x < w; x++) d[(y * w + x) * 4 + 3] > 90 && n++; if (n >= Math.max(2, w * .03)) break }
      let l = w, r = 0; const y0 = Math.max(0, y - Math.max(2, h * .14 | 0)); for (let yy = y0; yy <= y; yy++) for (let x = 0; x < w; x++) if (d[(yy * w + x) * 4 + 3] > 90) { x < l && (l = x); x > r && (r = x) }
      v = { b: (f.realHeight ?? h) - (f.y || 0) - (y + 1), l: (f.x || 0) + l, r: (f.x || 0) + r + 1, w: f.realWidth ?? w };
    } catch (e) {}
    if (mem.size > 4000) mem.clear(); mem.set(k, v); return v;
  };
})();

const __CV_NAO = /shadow|sombra|^light$|glow|^lz-|^amb-|^cv-|^web|particle|spark|beam|slash|ring|floor|ground|carpet|tapete|smoke|fog|mist|walltop|wallface|^bk-|quadro|decal|crack/i;

function __cvSetup(S, hub) {
  if (S.__cv || window.__cvOff) return;
  __cvTex(S);
  const T = dt, cam = S.cameras.main, Q = () => window.__gfxQ(),
    /* p216.434: a água segue a qualidade ESCOLHIDA; a queda automática por lentidão não apaga mais o reflexo no meio do jogo (só desenha em quadros alternados) */
    QA = () => { let q = "high"; try { q = Kt().quality || "high" } catch (e) {} return q === "low" ? 0 : q === "medium" ? 1 : 2 }, ADD = j.BlendModes.ADD, X = S.textures;
  const V = S.__cv = { regs: [], cand: [], t: 0 }, objs = [];
  const novo = (k, d, o = {}) => { const i = S.add.image(0, 0, k).setDepth(d).setVisible(!1); i.__lzSkip = 1; i.__noCull = 1; i.__ambLit = 1; o.add && i.setBlendMode(ADD); objs.push(i); return i };
  const D = S.dungeon, b0 = cam.getBounds?.(), W = D ? D.cols * T : b0?.width || 1024, H = D ? D.rows * T : b0?.height || 1120;
  const livre = (x, y) => !D || !D.isWallAtWorld?.(x, y), C = __cvCeu(S, hub);

  /* 5 ── variação do chão */
  const ruido = S.add.tileSprite(0, 0, W, H, "cv-ruido").setOrigin(0).setDepth(hub ? -45 : S.levelId === "navio" ? -1.8 : .45).setBlendMode(2);
  ruido.setTileScale(hub ? 1 : 2); ruido.__lzSkip = 1; ruido.__ambLit = 1; objs.push(ruido);

  /* 1 ── água */
  const id = hub ? "hub" : S.level?.endless ? "" : String(S.levelId || "");
  const poeReg = (r, cv, aviso) => {            // cv: branco = água, meia resolução
    const g = cv.getContext("2d"), w = cv.width, h = cv.height, I = g.getImageData(0, 0, w, h), d = I.data, m = r.m = new Uint8Array(w * h), cw = r.cw = Math.ceil(w / 8), gr = r.g = new Uint8Array(cw * Math.ceil(h / 8));
    for (let i = 0; i < w * h; i++) { const a = d[i * 4 + 3] > 40 && d[i * 4] > 120; if (a) { m[i] = 1; gr[((i / w / 8) | 0) * cw + ((i % w) >> 3)] = 1 } d[i * 4] = d[i * 4 + 1] = d[i * 4 + 2] = 255; d[i * 4 + 3] = a ? 255 : 0 }
    r.mw = w; r.mh = h; const k = r.terra = "cv-terra-" + r.k; X.exists(k) && X.remove(k); const t = X.createCanvas(k, w, h); t.getContext().putImageData(I, 0, 0); t.refresh(); V.regs.push(r);
  };
  const agua = V.agua = (x, y) => { for (const r of V.regs) { const a = (x - r.x) >> 1, b = (y - r.y) >> 1; if (a >= 0 && b >= 0 && a < r.mw && b < r.mh && r.m[b * r.mw + a]) return r } return null };
  const perto = (x, y, w, h) => { for (const r of V.regs) { const x0 = Math.max(0, (x - r.x) >> 4), x1 = Math.min(r.cw - 1, (x + w - r.x) >> 4), y0 = Math.max(0, (y - r.y) >> 4), y1 = (y + h - r.y) >> 4; for (let b = y0; b <= y1; b++) for (let a = x0; a <= x1; a++) if (r.g[b * r.cw + a]) return r } return null };
  V.addAgua = (k, x, y, cv, t) => { if (!S.sys.isActive() && !S.sys.isPaused?.()) return; try { poeReg({ k, x, y, w: cv.width * 2, h: cv.height * 2, t }, cv) } catch (e) { console.warn("[cenário] água", e) } };
  if (__CV_AGUA[id] && !(id === "castle" && C !== __CV_CEU.castle)) for (const [k, x, y, w, h, t] of __CV_AGUA[id]) {
    const im = new Image(), rf = new Image(), base = "assets/pixel-art/agua/" + k, v = window.__assetV?.(base) || "";
    im.onload = () => { if (S.__cv !== V) return; const cv = document.createElement("canvas"); cv.width = im.width; cv.height = im.height; cv.getContext("2d").drawImage(im, 0, 0); V.addAgua(k, x, y, cv, t);
      rf.onload = () => { if (S.__cv !== V) return; const rk = "cv-margem-" + k; X.exists(rk) || X.addImage(rk, rf); const r = V.regs.find((r) => r.k === k); r && (r.margem = rk) }; rf.src = base + "-r.webp" };
    im.src = base + "-m.png";
  }
  /* rios do Modo Infinito: o mapa é sorteado, então a máscara sai da própria pintura */
  if (/erio/.test(String(S.level?.biome || ""))) S.time.delayedCall(400, () => { try {
    const o = S.children.list.find((o) => /^ekb/.test(o.texture?.key || "")); if (!o) return; const src = o.texture.getSourceImage(), w = Math.ceil(W / 2), h = Math.ceil(H / 2), cv = document.createElement("canvas"); cv.width = w; cv.height = h; const g = cv.getContext("2d", { willReadFrequently: true }); g.imageSmoothingEnabled = !1; g.drawImage(src, 0, 0, w, h);
    const I = g.getImageData(0, 0, w, h), d = I.data; for (let i = 0; i < d.length; i += 4) { const r = d[i], v = d[i + 1], b = d[i + 2], a = b > r + 18 && b >= v - 10 && b > 45; d[i] = a ? 255 : 0; d[i + 3] = 255 } g.putImageData(I, 0, 0); V.addAgua("erio", 0, 0, cv, "agua") } catch (e) { console.warn("[cenário] erio", e) } });

  /* poças e lençóis de gelo pintados pelo ambiente.js */
  S.time.delayedCall(60, () => { let P = id === "mansao" ? null : S.__amb?.agua;      /* mansão: escura demais para o espelho valer 18 MB */ const L = S.children.list.filter((o) => o.type === "Image" && /^(nb-water|water-pool|frozen-pool)/.test(o.texture?.key || "") && o.visible);
    if (L.length && !P) { const cv = document.createElement("canvas"); cv.width = Math.ceil(W / 2); cv.height = Math.ceil(H / 2); P = { cv, t: "agua" } }
    if (L.length) { const g = P.cv.getContext("2d", { willReadFrequently: true }), t = document.createElement("canvas"), tg = t.getContext("2d");
      for (const o of L) { const f = o.frame, w = Math.max(1, o.displayWidth / 2 | 0), h = Math.max(1, o.displayHeight / 2 | 0); t.width = w; t.height = h; tg.imageSmoothingEnabled = !1; tg.globalCompositeOperation = "source-over"; tg.drawImage(f.source.image, f.cutX, f.cutY, f.cutWidth, f.cutHeight, 0, 0, w, h); tg.globalCompositeOperation = "source-in"; tg.fillStyle = "#fff"; tg.fillRect(0, 0, w, h);
        g.drawImage(t, Math.round((o.x - o.displayWidth * o.originX) / 2), Math.round((o.y - o.displayHeight * o.originY) / 2)); o.__cvS = 1;
        if (/^nb-water/.test(f.texture.key)) { o.setDepth(.66); __cvPocaMata(S, o); o.__shadow?.setVisible(!1); const c = somb.get(o); c && c.destroy(); somb.delete(o) } } }      // poças do bosque: ficam no chão, com cor de água
    if (P) V.addAgua("chao", 0, 0, P.cv, P.t) });

  const vw = Math.ceil(cam.width / cam.zoom / 4) * 4 + 24, vh = Math.ceil(cam.height / cam.zoom / 4) * 4 + 24;
  let rt = null, mk0 = null; const faixas = [], pool = [], TIPO = { agua: { a: .62, c: 0xa8cce8, o: 1.5, caus: .14 }, mar: { a: .62, c: 0x86a4d8, o: 2.2, caus: .1 }, gelo: { a: .5, c: 0xc4e0fa, o: 0, caus: 0 }, poca: { a: .62, c: 0xc0d0e0, o: .7, caus: 0 } };
  const abreRt = () => {
    const k = "cv-rt-" + (hub ? "h" : "g"); X.exists(k) && X.remove(k); rt = X.addDynamicTexture(k, vw, vh); V.rtk = k;
    { const m = k + "-m"; X.exists(m) && X.remove(m); mk0 = X.addDynamicTexture(m, vw, vh); V.rtm = m }      // recorte: branco onde NÃO há água
    for (let i = 0; i < vh / 4; i++) { rt.add(i, 0, 0, i * 4, vw, 4); const f = novo(k, hub ? -44 : .72); f.setFrame(i).setOrigin(0); faixas.push(f) }
    const mk = (k) => { const i = S.make.image({ key: k, add: !1 }); objs.push(i); return i };
    V.im = { rec: mk("cv-rt-" + (hub ? "h" : "g") + "-m").setOrigin(0), caus: [0, 1].map(() => { const t = S.make.tileSprite({ x: 0, y: 0, width: vw, height: vh, key: "cv-caus", add: !1 }).setOrigin(0); objs.push(t); return t }) };
    for (let i = 0; i < 40; i++) pool.push(mk("cv-branco"));
  };
  /* quem pode refletir: tudo o que está em pé no mundo, perto da água */
  const principal = (c) => { let m = null, a = 0; for (const o of c.list) if (o.visible && (o.type === "Sprite" || o.type === "Image") && o.alpha > .3 && !__CV_NAO.test(o.texture.key)) { const z = Math.abs(o.displayWidth * o.displayHeight); if (z > a) { a = z; m = o } } return m };
  const heroi = () => hub ? S.rig : S.playerVisual;
  const varre = () => {
    const v = cam.worldView, L = []; V.luz = [];
    for (const o of S.children.list) {
      if (!o.visible || o.__lzSkip || o.__cvR || o.scrollFactorX !== 1 || o.depth >= 8000 || o.x < v.x - 120 || o.x > v.right + 120 || o.y < v.y - 200 || o.y > v.bottom + 60) continue;
      const cont = o.type === "Container"; if (!cont && o.type !== "Image" && o.type !== "Sprite") continue;
      const k = o.texture?.key || "";
      if (!cont && __LZ_HOT.test(k) && !/base/i.test(k) && perto(o.x - 8, o.y, 16, 90)) V.luz.length < 10 && V.luz.push(o);
      if (o.blendMode === 1 || o.blendMode === 2 || (!cont && (o.depth < 3 && !hub || o.depth < -30 || __CV_NAO.test(k) || o.displayHeight < 9 || o.displayWidth > 420))) continue;
      const w = cont ? 40 : o.displayWidth, h = cont ? 48 : o.displayHeight, pe = cont ? o.y : o.y + h * (1 - o.originY);
      if (QA() < 2 && !cont && !o.body) continue;
      if (perto(o.x - w / 2, pe - 14, w, Math.min(130, h))) L.push(o);
    }
    V.cand = L;
  };
  let np = 0;
  const reflete = (o, sx, sy, x, y, ox, oy, tp, al) => {
    if (np >= pool.length) return; const f = o.frame, p = pool[np]; if (!f || !f.source?.image) return;
    const pe = __cvPe(f), h = f.realHeight * Math.abs(sy), base = y + h * (1 - o.originY) - pe.b * Math.abs(sy) - 1; np++;
    p.setTexture(o.texture.key, f.name).setOrigin(o.originX, 1 - o.originY).setScale(Math.abs(sx), Math.abs(sy) * .92).setFlip(o.flipX !== sx < 0, !0).setRotation(-o.rotation).setTint(tp.c).setAlpha(tp.a * al);
    p.setPosition(Math.round(x - ox), Math.round(base + (base - y) * .92 - oy)); rt.draw(p, 0, 0);
  };
  const desenha = (dtMs) => {
    /* p216.434: todas as águas à vista entram juntas. Antes só a primeira da lista era desenhada: com o rio aparecendo no canto da tela,
       o lago ao lado perdia o reflexo e o brilho de repente. */
    const v = cam.worldView, vis = (r) => { if (!(r.x < v.right && r.x + r.w > v.x && r.y < v.bottom && r.y + r.h > v.y)) return !1; const x0 = Math.max(0, (v.x - r.x) >> 4), x1 = Math.min(r.cw - 1, (v.right - r.x) >> 4), y0 = Math.max(0, (v.y - r.y) >> 4), y1 = Math.min((r.g.length / r.cw | 0) - 1, (v.bottom - r.y) >> 4); for (let b = y0; b <= y1; b++) for (let a = x0; a <= x1; a++) if (r.g[b * r.cw + a]) return !0; return !1 };
    const RS = QA() < 1 ? [] : V.regs.filter(vis), r = RS.find((r) => r.t !== "poca" && r.k !== "chao") || RS[0];
    if (!r) { if (V.on) { V.on = !1; for (const f of faixas) f.setVisible(!1) } return }
    if (window.__gfxDrop != null && V.on && (V.par = !V.par)) return;
    if (!rt) abreRt();
    const tp = TIPO[r.t] || TIPO.agua, ox = (Math.floor(v.x / 4) - 2) * 4, oy = (Math.floor(v.y / 4) - 2) * 4, Y = V.im;
    if ((V.vt = (V.vt || 0) - dtMs) <= 0) { V.vt = 260; varre() }
    rt.clear(); np = 0;
    /* uma imagem por água: o desenho só é feito no render(), reaproveitar a mesma imagem deixaria valer só a última */
    const peca = (q, c, k) => (q[c] || (q[c] = S.make.image({ key: k, add: !1 }).setOrigin(0).setScale(2), objs.push(q[c]), q[c])).setPosition(q.x - ox, q.y - oy);
    for (const q of RS) if (q.margem) rt.draw(peca(q, "iM", q.margem), 0, 0);
    if (tp.caus && QA() > 1) Y.caus.forEach((c, i) => { c.setAlpha(tp.caus * (i ? .55 : 1) * (.85 + .15 * Math.sin(V.t * .0011 + i * 2))); c.tilePositionX = ox + Math.round(V.t * (i ? -.007 : .009)); c.tilePositionY = oy + Math.round(V.t * (i ? .006 : .003)); c.setTint(r.t === "mar" ? 0x8ab4e0 : 0xd8f4ff); rt.draw(c, 0, 0) });
    const hv = heroi(), pv = S.player || { x: S.playerX, y: S.playerY };
    const L = V.cand.slice().sort((a, b) => a.y - b.y);
    for (const o of L) {
      if (!o.active || !o.visible) continue;
      if (o.type === "Container") { if (hv && o === hv.container) continue; const m = principal(o); m && reflete(m, m.scaleX * o.scaleX, m.scaleY * o.scaleY, o.x + m.x * o.scaleX, o.y + m.y * o.scaleY, ox, oy, tp, o.alpha * m.alpha) }
      else if (o !== S.player) reflete(o, o.scaleX, o.scaleY, o.x, o.y, ox, oy, tp, o.alpha);
    }
    if (hv?.container?.visible && perto(pv.x - 40, pv.y - 20, 80, 110)) { const c = hv.container, m = hv.mk2?.visible ? hv.mk2 : principal(c); m && reflete(m, m.scaleX * c.scaleX, m.scaleY * c.scaleY, c.x + m.x * c.scaleX, c.y + m.y * c.scaleY, ox, oy, tp, c.alpha) }
    for (const o of V.luz) { if (np >= pool.length || !o.active) break; const p = pool[np++], fl = .8 + .2 * Math.sin(V.t * .012 + o.x); p.setTexture("cv-raio").setOrigin(.5, 0).setFlip(!1, !1).setRotation(0).setScale(1 + .15 * Math.sin(V.t * .007 + o.x), 1.25).setTint(/crystal|cristal|portal|run/i.test(o.texture.key) ? 0xc8b0ff : 0xffb060).setAlpha(.8 * fl).setPosition(Math.round(o.x - ox), Math.round(o.y + 12 - oy)); rt.draw(p, 0, 0) }
    /* recorte: um molde branco com todas as águas à vista furadas; o que cai fora delas é apagado */
    mk0.clear(); mk0.fill(0xffffff, 1); for (const q of RS) mk0.erase(peca(q, "iT", q.terra), 0, 0); mk0.render();
    rt.erase(Y.rec, 0, 0);
    rt.render(); V.on = !0;
    for (let i = 0; i < faixas.length; i++) { const wy = oy + i * 4; faixas[i].setVisible(!0).setPosition(ox + (tp.o ? Math.round(Math.sin(V.t * .0022 + wy * .19) * tp.o * .7 + Math.sin(V.t * .0013 + wy * .07) * tp.o * .5) : 0), wy) }
    if (tp.caus && (V.gt = (V.gt || 0) - dtMs) <= 0) { V.gt = 150; for (let k = 0; k < 7; k++) { const x = v.x + Math.random() * v.width, y = v.y + Math.random() * v.height; if (agua(x, y) && agua(x - 6, y) && agua(x + 6, y)) { const gl = S.add.image(x, y, "cv-glint").setDepth(hub ? -43 : .74).setAlpha(0).setBlendMode(ADD); gl.__lzSkip = 1; gl.__ambLit = 1; S.tweens.add({ targets: gl, alpha: r.t === "mar" ? .5 : .85, duration: 260 + Math.random() * 300, yoyo: !0, onComplete: () => gl.destroy() }); break } } }
  };

  /* 2 ── luz volumétrica: um feixe por célula do mapa, sempre no mesmo lugar */
  const feixes = [], CEL = hub ? 210 : 330, hash = (a, b, k) => { let n = (a * 374761393 + b * 668265263 + k * 982451653) | 0; n = Math.imul(n ^ n >>> 13, 1274126177); return ((n ^ n >>> 16) >>> 0) / 4294967296 }, cel = new Map(), esc = hub ? .55 : 1;
  const ceuAberto = () => { if (!C?.c) return [1, C?.f]; const w = String(S.__weatherManager?.weather || "clear").toLowerCase(); let nt = !1; try { nt = !!__cbGet(S)?.n && (hub ? !!S.__rcN : !0) } catch (e) {} const k = /storm|tempest|rain|chuva|heavy/.test(w) ? 0 : /drizzle|garoa|fog|mist|neblina|cloud/.test(w) ? .35 : 1; return [k * (nt ? .7 : 1), nt ? 0xb0c4ff : C.f] };
  const luzes = (dtMs) => {
    if (!C?.a) return; const q = Q(), v = cam.worldView, fora = hub && S.area !== "out";
    if ((V.ct = (V.ct || 0) - dtMs) <= 0) { V.ct = 500; V.ceu = ceuAberto() }
    const [k0, cor] = V.ceu, mt = S.__mt, k = mt ? mt.dentro ? 0 : k0 * (/podre|caipora/.test(S.roomManager?.activeRoom?.id || S.roomManager?.currentRoom?.id || "") && !mt.cura ? .35 : 1) : k0, vis = q >= 1 && k > 0 && !fora; V.fk = (V.fk ?? k) + (k - (V.fk ?? k)) * Math.min(1, dtMs / 1500); let n = 0;
    if (vis || V.fk > .02) for (let b = Math.floor((v.y - 60) / CEL); b <= Math.floor((v.bottom + 200) / CEL); b++) for (let a = Math.floor((v.x - 120) / CEL); a <= Math.floor((v.right + 120) / CEL); a++) {
      const kk = a + "," + b; let c = cel.get(kk);
      if (!c) { c = { on: hash(a, b, 1) < (C.int ? .72 : .6), x: (a + .2 + hash(a, b, 2) * .6) * CEL, y: (b + .25 + hash(a, b, 3) * .6) * CEL, s: (.75 + hash(a, b, 4) * .6) * esc, f: hash(a, b, 5) * 9, i: .65 + hash(a, b, 6) * .5 }; if (c.on && (C.int || D) && !(livre(c.x, c.y) && livre(c.x - 24, c.y) && livre(c.x + 24, c.y))) c.on = !1; cel.set(kk, c) }
      if (!c.on || n >= 7 || q < 1) continue;
      const F = feixes[n] || (feixes[n] = { i: novo("cv-feixe", 8986, { add: 1 }).setOrigin(.5, 1), p: novo("cv-poca", hub ? -9 : 2.4, { add: 1 }), m: Array.from({ length: 7 }, () => novo("cv-mote", 8987, { add: 1 })) }); n++;
      const res = .72 + .28 * Math.sin(V.t * .00055 + c.f) , al = C.a * c.i * res * V.fk, rot = .3 + .015 * Math.sin(V.t * .0003 + c.f);
      F.i.setVisible(!0).setPosition(c.x, c.y + 8).setRotation(rot).setScale(c.s, c.s * .95).setTint(cor).setAlpha(Math.min(1, al * 2.1));
      F.p.setVisible(!C.sp).setPosition(c.x, c.y).setScale(c.s * .95).setTint(cor).setAlpha(Math.min(1, al * .95));
      F.m.forEach((m, z) => { if (q < 2) return m.setVisible(!1); const L = 210 * c.s, u = ((V.t * (.000045 + z * .000006) + hash(a, b, 20 + z)) % 1), d = L * u, l = (hash(a, b, 40 + z) - .5) * 70 * c.s * (1 - u * .4) + Math.sin(V.t * .0009 + z * 2 + c.f) * 5; m.setVisible(!0).setPosition(c.x + Math.sin(rot) * d + Math.cos(rot) * l, c.y - Math.cos(rot) * d + Math.sin(rot) * l).setScale((.5 + hash(a, b, 60 + z) * .6) * (hub ? .7 : 1)).setTint(cor).setAlpha(Math.sin(u * Math.PI) * .85 * V.fk) });
    }
    for (let i = n; i < feixes.length; i++) { const F = feixes[i]; if (F.i.visible) { F.i.setVisible(!1); F.p.setVisible(!1); for (const m of F.m) m.setVisible(!1) } }
  };

  /* 3 ── dispersão: bruma em volta das tochas e névoa rasteira */
  const brumas = [], nv = C?.n && !hub ? S.add.tileSprite(0, 0, vw, vh, "cv-nevoa").setOrigin(0).setDepth(8981).setTint(C.n[0]).setAlpha(C.n[1]).setVisible(!1) : null;
  if (nv) { nv.setTileScale(3, 2.4); nv.__lzSkip = 1; nv.__ambLit = 1; objs.push(nv) }
  const dispersa = () => {
    const q = Q(), v = cam.worldView;
    if (nv) { nv.setVisible(q >= 1); if (nv.visible) { nv.setPosition(Math.floor(v.x) - 6, Math.floor(v.y) - 6); nv.tilePositionX = (nv.x + V.t * .007) / 3; nv.tilePositionY = (nv.y + Math.sin(V.t * .00021) * 14) / 2.4; nv.setAlpha(C.n[1] * (.85 + .15 * Math.sin(V.t * .0004))) } }
    const Z = S.__lz; let n = 0;
    if (q >= 2 && Z?.on && Z.C.d >= .15) for (const h of Z.hot) { if (!h.hot || n >= 8 || !h.o.active || !h.o.visible) continue; const b = brumas[n] || (brumas[n] = novo("cv-bruma", 8994, { add: 1 })), o = h.o; n++; const roxo = /crystal|cristal|portal|rune|runa/i.test(o.texture?.key || ""); b.setVisible(!0).setPosition(o.x, o.y - 4).setRotation(V.t * .00009 * (n & 1 ? 1 : -1) + o.x).setScale(h.r * (__lzCfg(S)?.h ? 2.5 : 3) * (1 + .04 * Math.sin(V.t * .006 + o.x)) / 128).setAlpha(__lzCfg(S)?.h ? .2 : .34).setTint(roxo ? 0xb090ff : __lzCfg(S)?.g || 0xffb060) }
    for (let i = n; i < brumas.length; i++) brumas[i].visible && brumas[i].setVisible(!1);
  };

  /* 4 ── sombra no formato: a silhueta do objeto deitada no chão, no lugar da bolinha escura */
  const somb = new Map(), semS = /^(industrial|castle|navio|mansao|coliseu|kagoshima|mata|dunmere|irkal|severin)$/.test(id);   // cenários montados: a sombra já está na arte
  /* p216.421: a céu aberto a sombra é a silhueta deitada para baixo e para a direita (luz de cima, à esquerda, a mesma pintada no chão da
     floresta, do lago e da fazenda), em qualquer nível de gráfico; a elipse que existia embaixo do objeto sai */
  /* p216.435: padrão único (o mesmo de scripts/sombra_chao.py, usado nos mapas pintados). A sombra nasce na BASE VISÍVEL de cada coluna do desenho, não na última
     linha da imagem: pedra irregular, ossada ou raiz não ficam mais com a mancha solta embaixo. [para o lado, para baixo, altura que conta] */
  const sol = !!C && !C.int && !hub, CATS = { arvore: [.4, .2, 150], pedra: [.3, .1, 90], casa: [.34, .12, 170], objeto: [.24, .09, 60], movel: [.13, .05, 34], deitado: [.4, .3, 6] },
    catDe = (k, w, h) => /skel|bone|ossad|osso|rib|carca|espinha|fallen|log|tronco-ca/i.test(k) ? "deitado" : !sol ? "movel" : /tree|arv|pine|pinh|palm|mega|curved|oval|autumn|dead-?tree|stump5/i.test(k) && h > 40 ? "arvore" : /rock|roch|stone|pedra|boulder|ruin|pillar|statue|tomb|grave|cryst|run[ae]/i.test(k) ? "pedra" : /house|casa|cabana|hut|cabin|tent|tenda|barn|mill/i.test(k) ? "casa" : h > 150 && w < h ? "pedra" : "objeto";
  const geo = new Map(), silh = (o) => { const f = o.frame, cat = catDe(f.texture.key, f.realWidth, f.realHeight), k = "cv-cast-" + f.texture.key + "|" + f.name + (o.flipX ? "<" : "") + "|" + cat; if (X.exists(k) && geo.has(k)) return k;
    const w = f.realWidth || f.width, h = f.realHeight || f.height, [kx, ky, alto] = CATS[cat], cv = document.createElement("canvas"); cv.width = w; cv.height = h; const g0 = cv.getContext("2d", { willReadFrequently: !0 }); if (o.flipX) { g0.translate(w, 0); g0.scale(-1, 1) } g0.drawImage(f.source.image, f.cutX, f.cutY, f.cutWidth, f.cutHeight, f.x || 0, f.y || 0, f.cutWidth, f.cutHeight);
    const a = g0.getImageData(0, 0, w, h).data, op = (x, y) => a[(y * w + x) * 4 + 3] > 90, B = new Float32Array(w).fill(-1); let fim = 0; for (let x = 0; x < w; x++) for (let y = h - 1; y >= 0; y--) if (op(x, y)) { B[x] = y; y > fim && (fim = y); break }
    const lim = cat === "arvore" ? Math.max(5, h * .06) : cat === "casa" ? Math.max(8, h * .07) : cat === "deitado" ? h : Math.max(7, h * .42), ch = []; for (let x = 0; x < w; x++) B[x] >= 0 && fim - B[x] <= lim && ch.push(x);
    if (!ch.length) return null; const L = new Float32Array(w); if (cat === "arvore") { const m = ch.map(x => B[x]).sort((p, q) => p - q)[ch.length >> 1]; L.fill(m) } else for (let x = 0, i = 0; x < w; x++) { while (i < ch.length - 1 && ch[i + 1] <= x) i++; const p = ch[i], q = ch[Math.min(i + 1, ch.length - 1)]; L[x] = x <= p || p === q ? B[p] : B[p] + (B[q] - B[p]) * (x - p) / (q - p) }
    let mn = h; for (const v of L) v < mn && (mn = v); const y0 = Math.floor(mn) - 2, W2 = Math.ceil(w + kx * alto) + 4, H2 = Math.ceil(fim - y0 + ky * alto) + 5, M = new Uint8Array(W2 * H2);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (op(x, y)) { const t = Math.max(0, Math.min(alto, L[x] - y)), u = Math.round(x + kx * t), v = Math.round(L[x] + ky * t - y0); M[v * W2 + u] = 1; M[v * W2 + u + 1] = 1; v + 1 < H2 && (M[(v + 1) * W2 + u] = 1) }
    const t = X.exists(k) ? X.get(k) : X.createCanvas(k, W2, H2), g = t.getContext(), I = g.createImageData(W2, H2), d = I.data; for (let i = 0; i < M.length; i++) if (M[i]) { d[i * 4] = 10; d[i * 4 + 1] = 16; d[i * 4 + 2] = 14; d[i * 4 + 3] = 190 }
    if (cat !== "deitado") for (const x of ch) for (let e = 0; e < 2; e++) { const i = ((Math.round(B[x]) - y0 + 1 + e) * W2 + x) * 4; if (i + 3 < d.length) { d[i] = 6; d[i + 1] = 10; d[i + 2] = 10; d[i + 3] = 255 } }      // linha de contato no pé
    g.putImageData(I, 0, 0); t.refresh(); geo.set(k, { y: y0 - h }); return k };
  const semTudo = semS && !/^(kagoshima|mata|dunmere|irkal|severin)$/.test(id);
  const sombras = (ms) => {
    if ((V.st = (V.st || 0) - ms) > 0) return; V.st = 700; const q = sol || Q() >= 1; if (semTudo || hub) return;
    for (const [o, z] of somb) if (!o.active) { z.destroy(); somb.delete(o) } else z.setVisible(q && o.visible && o.alpha > .4 && Math.abs(o.x - z.__x) + Math.abs(o.y - z.__y) < 2);
    if (!q) return; let EL = null; const elip = () => EL || (EL = S.children.list.filter((e) => e.type === "Ellipse" && e.visible && e.depth > .9 && e.depth < 2 && !e.fillColor));
    for (const o of S.children.list) {
      if (o.__cvS || o.type !== "Image" && o.type !== "Sprite" || o.__lzSkip) continue;
      if (o.type === "Sprite" && (o.anims?.currentAnim || o.body?.moves)) { const e = o.__shadow; if (e?.setPosition && e.active !== !1 && !e.__pe && o.frame?.source?.image) { e.__pe = 1; const m = __cvPe(o.frame), sy = Math.abs(o.scaleY); e.setPosition(o.x + 1, o.y + o.displayHeight * (1 - o.originY) - m.b * sy - 1); const lw = (m.r - m.l) * Math.abs(o.scaleX) * 1.15; e.setDisplaySize?.(Math.max(10, Math.min(e.displayWidth, lw)), Math.max(5, Math.min(e.displayHeight, lw * .34))) } o.__cvS = 1; continue }   // bichos e portais: a sombra sobe para o pé do desenho
      o.__cvS = 1; const k = o.texture?.key || "", h = o.displayHeight, pe = o.y + h * (1 - o.originY);
      if (k === "__MISSING" || o.blendMode || o.scrollFactorX !== 1 || o.depth < 3 || o.depth >= 8000 || h < 15 || h > 420 || o.displayWidth > 420 || Math.abs(o.depth - pe) > 70 || o.alpha < .6 || o.rotation || __CV_NAO.test(k) || S.enemies?.contains?.(o)) continue;
      const f = o.frame; if (!f?.source?.image) continue; const m = __cvPe(f), sy = Math.abs(o.scaleY), base = pe - m.b * sy - 2, e = .3;
      if (perto(o.x - 4, base + 2, 8, 6) && agua(o.x, base + 5)) continue;      // na água quem aparece é o reflexo
      if (id === "forest" && /^frt-/.test(k)) continue;      // as árvores da floresta já têm a sombra pintada no chão
      const c = silh(o); if (!c) continue; const sx = Math.abs(o.scaleX), z = S.add.image(o.x - o.displayWidth * (o.flipX ? 1 - o.originX : o.originX), pe + geo.get(c).y * sy, c).setOrigin(0, 0).setScale(sx, sy).setAlpha(sol ? .5 : .46).setDepth(1.14);
      z.__lzSkip = 1; z.__ambLit = 1; z.__x = o.x; z.__y = o.y; objs.push(z); somb.set(o, z); o.__shadow && o.__shadow.setVisible?.(!1);
      if (sol) for (const e of elip()) if (Math.abs(e.x - o.x) < 14 && Math.abs(e.y - base) < 16) e.setVisible(!1);
      o.once("destroy", () => { try { z.destroy() } catch (e) {} somb.delete(o) });
    }
  };

  /* 6 ── rastro */
  const fan = Array.from({ length: 48 }, () => { const i = novo("cv-branco", 0); i.__v = 0; return i }), risc = Array.from({ length: 6 }, () => novo("cv-risco", 0, { add: 1 })); let fi = 0, ri = 0; const ult = new Map();
  const copia = (m, x, y, sx, sy, dp, a, ms) => { const g = fan[fi = (fi + 1) % fan.length]; if (!m?.frame) return; g.setTexture(m.texture.key, m.frame.name).setOrigin(m.originX, m.originY).setPosition(x, y).setScale(sx, sy).setFlip(m.flipX, m.flipY).setRotation(m.rotation).setDepth(dp - 1).setVisible(!0).setAlpha(a); m.isTinted && !hub ? g.setTint(m.tintTopLeft) : g.clearTint(); g.__v = g.__m = ms; g.__a = a };
  const rastro = (dtMs) => {
    for (const g of fan) if (g.__v > 0) { g.__v -= dtMs; g.__v <= 0 ? g.setVisible(!1) : g.setAlpha(g.__a * (g.__v / g.__m)) }
    for (const g of risc) if (g.__v > 0) { g.__v -= dtMs; g.__v <= 0 ? g.setVisible(!1) : g.setAlpha(.55 * g.__v / g.__m).setScale(g.__sx * g.__v / g.__m, 1) }
    const hv = heroi(), c = hv?.container; if (c) hv.__pv = [c.x, c.y];      // posição já desenhada: o fantasma do dash nasce na altura certa
    const on = c && (hub ? S.__dashT > 0 : S.player?.dashTimer > 0);
    if (on) {
      const m = hv.mk2?.visible ? hv.mk2 : principal(c), u = V.dl || [c.x, c.y], d = Math.hypot(c.x - u[0], c.y - u[1]), ps = hub ? 2.5 : 4, nn = Math.min(9, Math.floor(d / ps));
      if (m && nn) { for (let i = 1; i <= nn; i++) { const k = i / nn; copia(m, u[0] + (c.x - u[0]) * k + m.x * c.scaleX, u[1] + (c.y - u[1]) * k + m.y * c.scaleY, m.scaleX * c.scaleX, m.scaleY * c.scaleY, c.depth, .24, 240) }
        if ((V.rt = (V.rt || 0) - dtMs) <= 0) { V.rt = 34; const g = risc[ri = (ri + 1) % risc.length], an = Math.atan2(c.y - u[1], c.x - u[0]); g.__sx = (hub ? .45 : .9) + Math.random() * .5; g.__v = g.__m = 170; g.setOrigin(1, .5).setPosition(c.x, c.y - (hub ? 3 : 4) - Math.random() * (hub ? 9 : 22)).setRotation(an).setScale(g.__sx, 1).setDepth(c.depth - 1).setAlpha(.55).setVisible(!0) }
        V.dl = [c.x, c.y] } else V.dl = V.dl || u;
    } else V.dl = null;
    if (!hub && Q() >= 1) for (const e of S.enemies?.getChildren?.() || []) { const vb = e.body?.velocity, vel = vb ? Math.hypot(vb.x, vb.y) : 0; if (!e.active || e.dead || vel < 230 || !e.visible) { ult.delete(e); continue } const u = ult.get(e); if (!u) { ult.set(e, [e.x, e.y]); continue } const d = Math.hypot(e.x - u[0], e.y - u[1]); if (d > 7 && d < 160) { copia(e, (e.x + u[0]) / 2, (e.y + u[1]) / 2, e.scaleX, e.scaleY, e.depth, .2, 170); copia(e, u[0], u[1], e.scaleX, e.scaleY, e.depth, .16, 170); ult.set(e, [e.x, e.y]) } }
  };

  const passo = (_, ms) => { if (!S.sys.isActive()) return; V.t += ms; try { ruido.setVisible(Q() >= 1 && !(hub && S.area !== "out")); desenha(ms); luzes(ms); dispersa(); sombras(ms); rastro(ms) } catch (e) { if (!V.err) { V.err = 1; console.warn("[cenário vivo]", e) } } };
  S.events.on("postupdate", passo);
  S.events.once("shutdown", () => {
    S.events.off("postupdate", passo); S.__cv = null; const ks = V.regs.flatMap((r) => [r.terra, r.margem]).filter(Boolean).concat(V.rtk || [], V.rtm || []);
    for (const o of objs) try { o.scene && o.destroy() } catch (e) {} const ts = ks.map((k) => [k, X.exists(k) ? X.get(k) : null]); setTimeout(() => { for (const [k, t] of ts) try { t && X.exists(k) && X.get(k) === t && X.remove(k) } catch (e) {} }, 900);
  });
}
{
  const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments); try { this.time.delayedCall(130, () => { try { __cvSetup(this, !1) } catch (e) { console.warn("[cenário vivo]", e) } }) } catch (e) {} return r };
  const H0 = Fl.prototype.create; Fl.prototype.create = function () { const r = H0.apply(this, arguments); try { this.time.delayedCall(130, () => { try { __cvSetup(this, !0) } catch (e) { console.warn("[cenário vivo] refúgio", e) } }) } catch (e) {} return r };
}
