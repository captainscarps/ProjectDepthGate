/* ══ Cabana do Lago Sereno: interior e funções (p216.384) ═══════════════════════════════════════════════════════════
   • Quatro salas no canto livre do mapa da floresta (colunas 103–130, linhas 47–66), ligadas à porta da cabana por escurecer de tela.
   • CAMA — dormir até de manhã: vida cheia, poções de vida no máximo (as da Herborista não têm máximo) e o relógio do mundo vai para as 7h; vale uma vez por portal concluído
     (não acumula). Dormir 6 h: vida cheia e o relógio avança 6 horas, sem limite. Relógio, luz do dia e rotina dos moradores: rotina.js.
   • BONECOS — alvos de verdade (inimigos sem IA que não morrem nem dão XP): recebem todos os golpes, habilidades e efeitos. Mostram
     último golpe, total e dano por segundo. Na sala, o recurso fica cheio e as recargas caem para no máximo 0,6 s.
   • LIVRO — cristais, colecionáveis e a magia do clima: sol, tempestade, outono e inverno por 5 minutos, também nas outras fases ao
     ar livre. Na floresta, outono e inverno repintam o mapa (cópias das texturas, feitas aos poucos e apagadas no fim).
   • PORTAL — só mostra os destinos, trocando devagar; não leva a lugar nenhum.
   Estado por herói e espaço salvo: <chave da história>:cabana = { n: noite, s: portais na última noite de 12 h, m: clima, u: até quando }.
   Mapa e dados: scripts/build_cabana_interior.py (gera este arquivo a partir de cabana.tpl.js). */
const __CABD = {"img":[3280,1488],"rooms":[["cab_quarto",103,47,13,9],["cab_magia",117,47,14,9],["cab_cozinha",103,57,13,9],["cab_armas",117,57,14,9]],"walls":{"cab_quarto":[[103,47,13,2]],"cab_magia":[[117,47,14,2]],"cab_cozinha":[[103,57,9,2],[114,57,2,2]],"cab_armas":[[117,57,2,2],[121,57,10,2]]},"corr":[[112,56,2,1],[119,56,2,1],[116,61,1,2],[108,66,2,1]],"in":[3488,2080],"out":[108,66],"props":[["cama",3504,1636,66,62],["criado",3440,1606,26,14],["criado2",3568,1606,26,14],["armario",3661,1594,50,16],["estante",3341,1592,56,14],["bau",3350,1778,48,18],["lareira",3414,1914,84,18],["despensa",3334,1912,52,14],["fogao",3542,1914,62,16],["caldeirao",3475,1926,32,14],["mesa",3498,2016,92,26],["lenha",3334,1968,24,12],["balde",3334,2016,22,12],["saco",3686,1920,16,8],["caixa",3677,2102,22,12],["suporte1",4013,1944,52,14],["suporte2",4099,1944,62,14],["alvo",4163,1988,34,12],["arcos",3789,1975,46,14],["estante1",3782,1592,56,14],["estante2",3845,1592,56,14],["estante3",4091,1592,56,14],["estante4",4154,1592,56,14],["escrivaninha",3827,1703,80,22],["astrolabio",4141,1652,24,12],["cristal1",3891,1618,26,12],["cristal2",4051,1618,26,12],["livros1",3904,1732,40,12],["livros2",4077,1671,30,12],["livros3",4138,1735,40,12],["livros4",3773,1645,30,12],["atril",4045,1735,26,12],["velas",4096,1728,14,10],["arco",3968,1618,104,22]],"bed":[3504,1636],"fire":[3414,1890],"win":[[3395,1540],[3608,1540],[3499,1860]],"dum":[[3971,2038],[4054,2032]],"book":[3827,1702],"arena":[3928,1898],"portal":[3939,1515,58,88,3968,1618],"tint":[3705343,16729167,10414847,11982847,16741958,16729549],"dest":[["Cidadela Glacial","Glacial Citadel"],["Vulcão de Cinzas","Ash Volcano"],["Ilhas","Islands"],["Floresta Morta","Dead Forest"],["Deserto Esquecido","Forgotten Desert"],["Castelo de Valdrak","Valdrak Castle"]],"velas":[[3440,1566],[3568,1566],[4096,1684],[3852,1650]]};
const __cbL = (p, e) => __L3(p, e, e);
try {
  const F = ki.forest, N = { cab_quarto: "Quarto da Cabana", cab_magia: "Sala de Magia", cab_cozinha: "Cozinha da Cabana", cab_armas: "Armas e Treino" };
  for (const [id, x, y, w, h] of __CABD.rooms) F.rooms.push({ id, name: N[id], rect: { x, y, w, h }, ambient: .8, banner: null, walls: __CABD.walls[id].map(([x, y, w, h]) => ({ x, y, w, h })), enemies: [], decor: [] });
  for (const [x, y, w, h] of __CABD.corr) F.corridors.push({ x, y, w, h });
  Object.assign(__TR.en, { "Lago Sereno": "Serene Lake", "Quarto da Cabana": "Cabin Bedroom", "Sala de Magia": "Magic Room", "Cozinha da Cabana": "Cabin Kitchen", "Armas e Treino": "Armory & Training" });
} catch (e) { console.warn("[cabana]", e) }

/* ───── estado ───── */
const __cbKey = S => __stKey(S) + ":cabana";
function __cbGet(S) { try { return JSON.parse(localStorage.getItem(__cbKey(S)) || "{}") } catch (e) { return {} } }
function __cbSet(S, o) { const d = Object.assign(__cbGet(S), o); try { localStorage.setItem(__cbKey(S), JSON.stringify(d)) } catch (e) {} return d }
const __cbCamp = S => S?.game?.registry?.get("mode") === "campaign" && !S.level?.endless && !S.isRift;
const __cbHub = S => S instanceof Fl;
const __cbIn = S => __cbHub(S) ? S.area !== "out" : /^cab_/.test(S?.roomManager?.activeRoom?.id || "") || (S?.player?.y > 1440 && S?.player?.x > 3200 && S?.levelId === "forest");
const __CB_OUT = ["forest", "bosque", "rio", "morta", "temple", "ruins", "glacial", "vulcao"];
const __cbMagic = S => { if (__cbHub(S) && !S.fromForest) return null; const d = __cbGet(S); return d.m && d.u > Date.now() ? d.m : null };
const __cbDone = S => __HUBD.filter(id => __isPortalDone(S, id)).length;

/* ───── noite: azul multiplicado por cima do cenário (vale em qualquer qualidade gráfica) e um lampião suave no herói ───── */
const __cbVeil = (S, c) => { const k = S.cameras.main, q = S.add.rectangle(k.width / 2, k.height / 2, k.width * 1.4, k.height * 1.4, c, 1).setScrollFactor(0).setDepth(8984).setBlendMode(j.BlendModes.MULTIPLY); q.__lzSkip = 1; return q };
const __cbLamp = S => S.add.image(0, 0, "light").setBlendMode(j.BlendModes.ADD).setTint(0xffb060).setScale(1.5).setAlpha(.3).setDepth(8986);
function __cbLight(S) {   // a cor vem da hora (rotina.js): amanhece e anoitece aos poucos
  const m = __cbMagic(S), ins = __cbIn(S), sol = m === "sol" || m === "outono", h = __REL.h(S), forte = S.levelId === "vulcao" || S.levelId === "morta", cor = sol ? 0xffffff : __REL.cor(h, forte ? .35 : 0), esc = sol ? 0 : __REL.escuro(h), on = cor !== 0xffffff && !ins, night = esc > .3;
  const Z = S.__cbN || (S.__cbN = {}); if (on && !Z.v) { Z.v = __cbVeil(S, cor); Z.l = __cbLamp(S) } if (Z.v) { Z.v.setVisible(on); on && Z.c !== cor && Z.v.setFillStyle(Z.c = cor, 1); Z.l.setVisible(on && esc > .15).setAlpha(.3 * esc) }
  const key = ins + "|" + night; if (S.__cbLk === key) return; S.__cbLk = key;
  S.__lz?.amb?.setVisible?.(!ins); for (const w of S.__cb?.lit || []) w.setVisible(night && !ins); for (const w of S.__cb?.panes || []) w.setVisible(night);
}

/* ───── estações: cópias repintadas das texturas da floresta ───── */
const __CB_FOL = /^(frb-\d|frt-|fr-tree|fr-bush|lago-cabana|fz-(chao|pecas)|fp-(tree|fern|flower|moss|oval|curved|mega|autumn))/;
function __cbPaint(S, key, mode) {
  const nk = key + "~" + mode; if (S.textures.exists(nk)) return nk;
  const src = S.textures.get(key)?.getSourceImage?.(); if (!src?.width) return null;
  const w = src.width, h = src.height, tex = S.textures.createCanvas(nk, w, h), g = tex.getContext("2d", { willReadFrequently: !0 }); g.drawImage(src, 0, 0);
  const I = g.getImageData(0, 0, w, h), d = I.data, cab = key === "lago-cabana", win = mode === "inverno";
  const [, bi, bj] = /-(\d+)-(\d+)$/.exec(key) || [0, 0, 0], ox = /^(frb|bqb|fz-chao)/.test(key) ? bi * 512 : key.length * 37, oy = /^(frb|bqb|fz-chao)/.test(key) ? bj * 512 : key.length * 53;
  const built_ = /^(vh-|rf-deco|fz-pecas)/.test(key);
  for (let i = 0, p = 0; i < d.length; i += 4, p++) {
    if (d[i + 3] < 8) continue; const r = d[i], gg = d[i + 1], b = d[i + 2], l = (r * .3 + gg * .59 + b * .11);
    const straw = cab && (p / w | 0) < h * .66 && gg > b + 28 && r > 70 && r - gg < 26, water = !cab && b > gg + 3 && b > r + 26, tuft = r <= gg + 3 && gg > b + 24, leaf = !water && !cab && (gg > r + 5 && gg >= b - 5 || tuft && l < 150), grass = leaf && b < gg * .74, soil = !leaf && !water && !cab && !built_ && r > gg + 14 && gg > b;
    if (win) {
      if (straw) { const t = Math.min(1, Math.max(0, (l - 62) / 46)); d[i] = r + (222 - r) * t * .9; d[i + 1] = gg + (232 - gg) * t * .9; d[i + 2] = b + (246 - b) * t * .9 }
      else if (grass || tuft) { const k = 128 + l * .74; d[i] = k * .93; d[i + 1] = k * .985; d[i + 2] = Math.min(255, k * 1.07) }
      else if (leaf) { const t = Math.min(1, Math.max(0, (l - 74) / 48)); d[i] = (l * .72) * (1 - t) + 226 * t; d[i + 1] = (l * .84) * (1 - t) + 236 * t; d[i + 2] = (l * 1.02 + 8) * (1 - t) + 248 * t }
      else if (soil) { d[i] = r * .55 + 92; d[i + 1] = gg * .55 + 100; d[i + 2] = b * .55 + 112 }
      else if (water) { d[i] = r * .72 + 46; d[i + 1] = gg * .76 + 48; d[i + 2] = b * .8 + 46 }
    } else if (leaf) {
      const X = ox + p % w, Y = oy + (p / w | 0);
      if (grass) { d[i] = Math.min(255, l * 1.3); d[i + 1] = l * 1.0; d[i + 2] = l * .54 }
      else { const n = Math.sin(X * .043 + Math.sin(Y * .031) * 2.1) + Math.sin(Y * .057 + X * .017 + 1.3), a = n < -.55 ? [1.62, .56, .4] : n < .45 ? [1.72, .92, .36] : [1.66, 1.24, .42]; d[i] = Math.min(255, l * a[0] + 6); d[i + 1] = Math.min(255, l * a[1]); d[i + 2] = l * a[2] }
    }
  }
  if (win && (key === "rf-ground" || built_)) for (let i = 0; i < d.length; i += 4) if (!built_ || d[i + 2] > 190) { d[i] *= .8; d[i + 1] *= .85; d[i + 2] *= .92 }   // o Refúgio tem muita luz de fogo por cima: neve menos estourada
  g.putImageData(I, 0, 0); tex.refresh(); const T0 = S.textures.get(key); for (const n of T0.getFrameNames()) { const f = T0.get(n); tex.add(n, 0, f.cutX, f.cutY, f.cutWidth, f.cutHeight) } return nk;
}
/* devolve a textura original; se ela não estiver mais na memória, esconde o pedaço, baixa de novo e só então mostra */
function __cbOrig(S, o) {
  const k = o.__cb0; o.__cb0 = null; if (S.textures.exists(k)) { o.setTexture(k, o.frame.name); return }
  o.setVisible(!1); const L = S.load, op = L.path, u = new Map(window.__LAZY || []).get(k) || (/^fz-/.test(k) ? `assets/pixel-art/fazenda/${k.slice(3)}.png` : `assets/pixel-art/forest-open/${k}.png`); let n = 0;
  const put = () => { if (o.active && !o.__cb0) o.setTexture(k).setVisible(!0) }; S.textures.once("addtexture-" + k, () => setTimeout(put, 0));   // relógio do navegador: o da cena para durante falas e menus
  const ask = () => { if (!S.sys.isActive() || S.textures.exists(k) || n++ > 30) return; let b = 0; try { __hBypass++; b = 1 } catch (e) {} try { L.setPath(""); L.image(k, u + (n > 1 ? "?rt=" + n : "")) } finally { L.setPath(op); if (b) try { __hBypass-- } catch (e) {} } L.isLoading() || L.start(); setTimeout(ask, 2500) }; ask();
}
function __cbSeason(S, mode, now) {
  const Q = S.__cbSe || (S.__cbSe = { mode: null, t: 0 }), v = S.cameras.main.worldView; mode = mode === "outono" || mode === "inverno" ? mode : null;
  if (Q.mode !== mode) { Q.mode = mode; for (const o of S.children.list) if (o.__cb0) __cbOrig(S, o)
    const T = S.textures; S.time.delayedCall(60, () => { for (const k of T.getTextureKeys()) if (/~(outono|inverno)$/.test(k) && !k.endsWith("~" + (S.__cbSe?.mode || "-"))) T.remove(k) });
    for (const f of S.__fl?.flowers || []) f.setAlpha(mode === "inverno" ? 0 : f.grass ? .9 : 1); (S.__fl?.leaves || []).forEach((f, k) => f.setTint(mode === "outono" ? [0xe07a2a, 0xc8482a, 0xe8b23a][k % 3] : [0x9cc46a, 0xc9b25a, 0x6f9a4a][k % 3])) }
  if (!mode || __cbIn(S) && !now) return;
  const t0 = performance.now(), L = []; for (const o of S.children.list) { if (o.__cb0 || o.type !== "Image" || !o.texture || !__CB_FOL.test(o.texture.key)) continue;
    const x = o.x - o.displayOriginX, y = o.y - o.displayOriginY, dx = Math.max(v.x - x - o.width, x - v.right, 0), dy = Math.max(v.y - y - o.height, y - v.bottom, 0), k = dx + dy; k < 520 && L.push([k, o]) }
  L.sort((a, b) => a[0] - b[0]); for (const [k, o] of L) { if (performance.now() - t0 > (now ? 400 : 7) && !(k === 0 && !now && performance.now() - t0 < 24)) break; const key = o.texture.key, nk = __cbPaint(S, key, mode); if (nk) { o.__cb0 = key; o.setTexture(nk, o.frame.name) } }
}

/* ───── clima por magia ───── */
const __CB_W = { sol: "clear", tempestade: "storm", outono: "clear", inverno: "snow" };
function __cbSky(S) {
  const W = S.__weatherManager, m = __cbMagic(S), ins = __cbIn(S), K = S.__cbK || (S.__cbK = {});
  if (W) {
    for (const o of [W.darkOverlay, W.cloudContainer, W.rainGraphics, W.groundGfx]) o?.setVisible?.(!ins);
    const want = ins ? "clear" : m ? __CB_W[m] : null;
    if (want) { if (!K.f) { K.f = 1; K.w0 = W.weather } if (W.weather !== want) W.applyWeatherState(want); W.nextTransitionTime = W.time + 40 }
    else if (K.f) { K.f = 0; W.applyWeatherState(K.w0 || "clear"); W.nextTransitionTime = W.time + 60 }
  }
  for (const f of S.__fl?.leaves || []) f.setVisible(!ins);
  if (K.m !== m) { const had = K.m; K.m = m; K.veil?.destroy(); K.em?.destroy(); K.veil = K.em = null;
    const cam = S.cameras.main, full = (c, a, add) => { const q = S.add.rectangle(cam.width / 2, cam.height / 2, cam.width * 1.2, cam.height * 1.2, c, a).setScrollFactor(0).setDepth(8985); add && q.setBlendMode(j.BlendModes.ADD); q.__lzSkip = 1; return q };
    if (m === "sol") K.veil = full(0xffc860, .1, 1); else if (m === "outono") K.veil = full(0xff9a40, .07, 1); else if (m === "inverno") K.veil = full(0x9cc4ff, .08, 1);
    if (m === "outono" && S.textures.exists("fl-px")) K.em = S.add.particles(0, 0, "fl-px", { x: 0, y: 0, lifespan: 5200, speedX: { min: -46, max: -12 }, speedY: { min: 22, max: 48 }, rotate: { start: 0, end: 360 }, scaleX: { min: 1.2, max: 2.2 }, scaleY: { min: .8, max: 1.4 }, tint: [0xe07a2a, 0xc8482a, 0xe8b23a, 0xb8582a], alpha: { start: .95, end: .5 }, frequency: 110, emitZone: { type: "random", source: new j.Geom.Rectangle(0, 0, 760, 300) }, maxAliveParticles: 60 }).setDepth(9040);
    if (had && !m && !ins) S.game.events.emit("ui:banner", __cbL("A MAGIA DO CLIMA PASSOU", "THE WEATHER SPELL HAS FADED"), "#cfe6ff") }
  K.veil?.setVisible(!ins); if (K.em) { K.em.setVisible(!ins); const v = S.cameras.main.worldView; K.em.setPosition(v.x - 20, v.y - 90) }
}
{ const C0 = Sd.prototype.create; Sd.prototype.create = function () { const r = C0.apply(this, arguments);
  try { if (__cbCamp(this) && __CB_OUT.includes(this.levelId)) { const S = this; let a = 0, b = 0;
      const up = (t, ms) => { try { S.__cbN?.l?.setPosition(S.player.x, S.player.y - 6); if ((b += ms) > 33) { b = 0; __cbSeason(S, __cbMagic(S)); const K = S.__cbK; if (K?.em) { const v = S.cameras.main.worldView; K.em.setPosition(v.x - 20, v.y - 90) } } if ((a += ms) > 300) { a = 0; __cbSky(S); __cbLight(S) } } catch (e) { S.__cbErr || (S.__cbErr = 1, console.warn("[clima]", e)) } };
      S.__cbLk = null; S.__cbN = null; S.__cbSe = null; S.__cbK = null; S.events.on("update", up); S.events.once("shutdown", () => { S.events.off("update", up); try { for (const k of S.textures.getTextureKeys()) /~(outono|inverno)$/.test(k) && S.textures.remove(k) } catch (e) {} });
      S.levelId === "forest" && __cbBuild(S) } } catch (e) { console.warn("[cabana]", e) } return r } }
/* noite, clima e estações no Refúgio: scripts/source/refugio-clima.js */

/* ───── texturas ───── */
{ const P0 = Sd.prototype.preload; Sd.prototype.preload = function () { const r = P0.apply(this, arguments);
  try { const D = this.scene.settings.data || {}, lv = D.levelId ?? D.restore?.campaign?.levelId; if (lv === "forest" && !D.endless) { const L = this.load, FO = "assets/pixel-art/forest-open/";
      this.textures.exists("cab-int") || L.image("cab-int", FO + "cab-int.png"); this.textures.exists("cab-destinos") || L.image("cab-destinos", FO + "cab-destinos.png"); this.textures.exists("cab-moveis") || L.atlas("cab-moveis", FO + "cab-moveis.png", FO + "cab-moveis.json") } } catch (e) {}
  return r } }

/* ───── a cabana ───── */
function __cbBuild(S) {
  const G = S.__lg; if (!G || S.__cb || !S.textures.exists("cab-int")) return; const C = S.__cb = { lit: [], panes: [], dum: [], shown: 0 }, ADD = j.BlendModes.ADD, L3 = __cbL;
  S.add.rectangle(3840, 1888, 1900, 900, 0x0c0908).setDepth(-1.5); S.add.image(__CABD.img[0], __CABD.img[1], "cab-int").setOrigin(0).setDepth(-1);
  for (const [n, x, y, w, h] of __CABD.props) { S.add.image(x, y, "cab-moveis", n).setOrigin(.5, 1).setDepth(y - 10); w && G.solid(x, y - h / 2 - 8, w, h) }
  const glow = (x, y, s, c, a, du = 420) => { const q = S.add.image(x, y, "light").setBlendMode(ADD).setTint(c).setScale(s).setAlpha(a).setDepth(8990); S.tweens.add({ targets: q, alpha: a * .62, scale: s * .94, duration: du + Math.random() * 160, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" }); return q };
  glow(__CABD.fire[0], __CABD.fire[1], .62, 0xff8a30, .34, 260); for (const [x, y] of __CABD.velas) glow(x, y, .2, 0xffc070, .4, 340);
  for (const [x, y] of __CABD.win) C.panes.push(S.add.rectangle(x, y, 13, 24, 0x0c1a4a, .62).setDepth(-.9).setVisible(!1));
  /* por fora: janelas acesas à noite */
  const [hx, hy] = __LG.cabin; for (const [dx, dy, s] of [[-83, -49, .13], [-55, -49, .13], [95, -81, .13], [-27, -105, .15]]) { const q = glow(hx + dx, hy + dy, s, 0xffb050, .3, 900); C.lit.push(q); q.setVisible(!1) }
  /* os vidros acendem de verdade: só os pontos azuis das janelas do desenho, em luz quente (a madeira da janela continua escura) */
  try { const VK = "lago-vidros"; if (!S.textures.exists(VK)) { const im = S.textures.get("lago-cabana").getSourceImage(), t = S.textures.createCanvas(VK, im.width, im.height), c = t.getContext("2d", { willReadFrequently: !0 }); c.drawImage(im, 0, 0); const I = c.getImageData(0, 0, im.width, im.height), p = I.data;
      const W = [[58, 238, 72, 263], [86, 238, 100, 263], [236, 206, 250, 231], [104, 188, 137, 200]];
      for (let y = 0; y < im.height; y++) for (let x = 0; x < im.width; x++) { const i = (y * im.width + x) * 4, w = W.find(b => x >= b[0] && x <= b[2] && y >= b[1] && y <= b[3]); if (!w || !(p[i + 2] > p[i] + 6 && p[i + 2] > p[i + 1] + 6)) { p[i + 3] = 0; continue }
        const k = (y - w[1]) / (w[3] - w[1]), l = p[i + 2] > 135 ? 1 : .86; p[i] = 255 * l; p[i + 1] = (214 - 46 * k) * l; p[i + 2] = (128 - 62 * k) * l; p[i + 3] = 255 }
      c.putImageData(I, 0, 0); t.refresh() }
    const v = S.add.image(hx, hy, VK).setOrigin(.5, 1).setDepth(8991).setAlpha(.95).setVisible(!1); C.lit.push(v); S.tweens.add({ targets: v, alpha: .82, duration: 1300, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" }) } catch (e) { console.warn("[cabana] vidros", e) }
  /* portal: o destino gira e troca devagar */
  const [px, py, pw, ph, ax, ay] = __CABD.portal, PK = "cab-portal"; S.textures.exists(PK) && S.textures.remove(PK); const tex = S.textures.createCanvas(PK, pw, ph), g = tex.getContext("2d", { willReadFrequently: !0 });
  const DD = (() => { const c = document.createElement("canvas"); c.width = pw * 6; c.height = ph; const q = c.getContext("2d", { willReadFrequently: !0 }); q.drawImage(S.textures.get("cab-destinos").getSourceImage(), 0, 0); return [0, 1, 2, 3, 4, 5].map(i => q.getImageData(i * pw, 0, pw, ph).data) })(), OUT = g.createImageData(pw, ph);
  const ED = new Float32Array(pw * ph); for (let y = 0; y < ph; y++) for (let x = 0; x < pw; x++) { let d = 9; for (let k = 1; k < 7 && d > k; k++) for (const [a, b] of [[k, 0], [-k, 0], [0, k], [0, -k]]) { const X = x + a, Y = y + b; if (X < 0 || Y < 0 || X >= pw || Y >= ph || DD[0][(Y * pw + X) * 4 + 3] < 128) { d = k; break } } ED[y * pw + x] = Math.max(0, 1 - (d - 1) / 6) }
  S.add.image(px, py, PK).setOrigin(0).setDepth(ay - 12); const pg = S.add.image(px + pw / 2, py + ph / 2 + 12, "light").setBlendMode(ADD).setScale(.95).setAlpha(.26).setDepth(8988); C.pi = 0; C.pm = 0; C.pt = 0; const mix = (a, b, t) => { const f = s => Math.round((a >> s & 255) * (1 - t) + (b >> s & 255) * t); return f(16) << 16 | f(8) << 8 | f(0) };
  const paint = t => { const A = DD[C.pi], B = DD[(C.pi + 1) % 6], o = OUT.data, m = C.pm, amp = .6 + 3 * Math.sin(Math.PI * m); let i = 0;
    for (let y = 0; y < ph; y++) { const sx = Math.round((Math.sin(y / 7 + t * 2.1) * 1.3 + Math.sin(y / 13 - t * 1.6)) * amp); for (let x = 0; x < pw; x++, i += 4) { if (DD[0][i + 3] < 128) { o[i + 3] = 0; continue }
        const q = (y * pw + Math.min(pw - 1, Math.max(0, x + sx))) * 4, dx = (x - pw / 2) / pw, dy = (y - ph / 2) / ph, rr = Math.sqrt(dx * dx + dy * dy) * 2, sw = .5 + .5 * Math.sin(Math.atan2(dy, dx) * 3 + rr * 9 - t * 2.4), th = rr * .75 + sw * .25, k = m <= 0 ? 0 : Math.min(1, Math.max(0, (m * 1.35 - th) / .12 + .5)), e = 4 * k * (1 - k), R = ED[y * pw + x], li = .94 + .12 * sw;
        const oq = A[q + 3] > 128 ? q : i; for (let c = 0; c < 3; c++) { const s = (A[oq + c] * (1 - k) + B[oq + c] * k) * li + e * [120, 168, 204][c]; o[i + c] = s * (1 - R * .6) + R * [150, 215, 250][c] } o[i + 3] = 255 } } g.putImageData(OUT, 0, 0); tex.refresh() }; paint(0);
  G.spot(ax, ay + 22, () => L3("Observar o portal", "Watch the portal"), z => { S.game.audioEngine?.sfx?.("sfx-ui-move"); const d = __CABD.dest[C.pm > .5 ? (C.pi + 1) % 6 : C.pi]; G.say(ax, ay + 6, L3(d[0], d[1])); S.time.delayedCall(900, () => G.say(ax, ay + 6, L3("Só mostra o caminho. Não há passagem.", "It only shows the way. There is no passage."))) });
  G.spot(__CABD.bed[0], __CABD.bed[1] + 6, () => L3("Dormir", "Sleep"), () => __cbBed(S)); G.spot(__CABD.bed[0] + 48, __CABD.bed[1] - 24, () => L3("Dormir", "Sleep"), () => __cbBed(S)); G.spot(__CABD.bed[0] - 48, __CABD.bed[1] - 24, () => L3("Dormir", "Sleep"), () => __cbBed(S));
  G.spot(__CABD.book[0], __CABD.book[1] + 4, () => L3("Ler o livro", "Read the book"), () => __cbBook(S));
  /* quadro a quadro: portal, bonecos, saída */
  let pa = 0; const tick = (t, ms) => { const P = S.player; if (!P) return; const ins = __cbIn(S), R = S.roomManager?.activeRoom?.id;
    if (ins) { C.pt += ms / 1e3; const cy = C.pt % 7.2; if (cy > 5.4) C.pm = (cy - 5.4) / 1.8; else if (C.pm) { C.pm = 0; C.pi = (C.pi + 1) % 6 }
      if (R === "cab_magia" && (pa += ms) > 60) { pa = 0; paint(C.pt); pg.setTint(mix(__CABD.tint[C.pi], __CABD.tint[(C.pi + 1) % 6], C.pm)) }
      if (!G.tp && !S.uiOpen && P.y / 32 > __CABD.out[1] + .15 && Math.abs(P.x / 32 - __CABD.out[0] - 1) < 1.4) { S.game.audioEngine?.sfx?.("sfx-door-open"); G.hop(__LG.door[0], __LG.door[1] + 26, 0, 1) } }
    __cbTrain(S, R === "cab_armas") };
  S.events.on("postupdate", tick); S.events.once("shutdown", () => { S.events.off("postupdate", tick); S.__cb = null });
  G.onHop = () => { S.__cbLk = null; try { S.cameras.main.preRender?.(); __cbSky(S); __cbLight(S); __cbSeason(S, __cbMagic(S), 1) } catch (e) {} };
}

/* ───── bonecos de treino ───── */
function __cbTrain(S, on) {
  const C = S.__cb; if (!C) return;
  if (on && !C.on) { C.on = 1; for (const [x, y] of __CABD.dum) { const n = S.spawnEnemy("GOBLIN", Math.floor(x / 32), Math.floor(y / 32), { eliteRoll: !1 }); if (!n) continue;
      const bx = x, by = y - 34; n.__dummy = 1; n.__bs = [1, 1]; n.anims?.stop(); n.setTexture("cab-moveis", "manequim").setOrigin(.5, .5).setScale(1).setAlpha(1).clearTint(); n.xp = 0; n.goldMult = 0; n.damage = 0; n.maxHp = n.hp = 1e5; n.damageTakenMult = 1; n.knockbackResist = 1; n.setPosition(bx, by);
      n.body.setSize(26, 40).setOffset((n.width - 26) / 2, n.height - 46); n.body.immovable = !0; n.body.moves = !1; n.hpBar?.clear().setVisible(!1); n.shadow?.setVisible(!1); n.hpTxt?.setVisible?.(!1);
      const tx = S.add.text(bx, by - 52, "", { ...Le, fontSize: "8px", align: "center", color: "#f2e6c8", stroke: "#120c08", strokeThickness: 3, backgroundColor: "rgba(18,12,8,.72)", padding: { x: 5, y: 3 } }).setOrigin(.5, 1).setDepth(9100), D = { n, tx, sum: 0, last: 0, t0: 0, t1: 0, w: 0, s: 1 }; C.dum.push(D);
      const hit = (v, dir) => { v = Math.max(1, Math.round(v || 0)); const t = S.time.now; if (t - D.t1 > 3500) { D.sum = 0; D.t0 = t } D.sum += v; D.last = v; D.t1 = t; D.w = 1; D.s = dir?.x ? Math.sign(dir.x) : S.player.x < bx ? 1 : -1 };
      n.takeDamage = function (v, dir) { hit(v, dir); this.hp = this.maxHp; if (Math.random() < .5) S.effectsRef?.burstTinted?.(bx, by - 8, 0xd8b070, 4) }; n.die = () => {}; n.setVelocity = function () { return this };
      n.update = function (dt) { this.hp = this.maxHp; this.dead = !1; this.setPosition(bx, by).setDepth(y - 10); D.w = Math.max(0, D.w - dt * 2.4); this.setRotation(Math.sin(S.time.now / 38) * .13 * D.w + D.s * .07 * D.w); this.body?.reset?.(bx, by); this.hpBar?.clear();
        const t = S.time.now, live = D.t1 && t - D.t1 < 6e3; tx.setVisible(!!live); if (live) { const sec = Math.max(1, (D.t1 - D.t0) / 1e3); tx.setText(`${__cbL("Golpe", "Hit")} ${D.last}   Total ${D.sum}\n${__cbL("Dano por segundo", "Damage per second")} ${Math.round(D.sum / sec)}`) } } }
    if (!C.shown) { C.shown = 1; S.game.events.emit("ui:banner", __cbL("SALA DE TREINO: HABILIDADES SEM CUSTO", "TRAINING ROOM: ABILITIES COST NOTHING"), "#ffd27a") } }
  else if (!on && C.on) { C.on = 0; for (const D of C.dum) { D.tx.destroy(); D.n.shadow?.destroy?.(); D.n.hpBar?.destroy?.(); D.n.hpTxt?.destroy?.(); D.n.active && D.n.destroy() } C.dum.length = 0 }
  for (const D of C.dum) { const n = D.n; n.anims?.stop(); n.texture.key !== "cab-moveis" && n.setTexture("cab-moveis", "manequim"); n.scaleX !== 1 && (n.setScale(1), n.setOrigin(.5, .5), n.body.setSize(26, 40).setOffset((n.width - 26) / 2, n.height - 46)) }
  if (on) { const r = S.resource; if (r?.def && r.current < r.max) { r.current = r.max; r.emit?.() } for (const s of S.abilities?.slots || []) if (s?.cooldown > .6) s.cooldown = .6 }
}

/* ───── janela: lista de opções, com texto ao lado quando cfg.book ───── */
function __cbPanel(S, cfg) {
  const ui = S.scene.get("UI"); if (!ui || S.__cbOpen) return; S.__cbOpen = 1; S.uiOpen = !0; S.physics?.pause?.(); S.player?.setVelocity?.(0, 0); S.game.audioEngine?.sfx?.("sfx-ui-open");
  const SER = "Georgia, 'Times New Roman', serif", it = cfg.items, book = !!cfg.book, n = it.length, vis = Math.min(n, book ? 10 : 6), bh = book ? 21 : 34, W = book ? 520 : 330, H = (book ? 62 + vis * (bh + 3) : 50 + n * (bh + 6)) + 24, cx = Math.round(_ / 2), cy = Math.round(st / 2), x0 = Math.round(cx - W / 2), y0 = Math.round(cy - H / 2), lw = book ? 190 : W - 40;
  const R = ui.add.container(0, 0).setDepth(9970), dim = ui.add.rectangle(cx, cy, _ * 1.5, st * 1.5, 0x050403, .72).setInteractive(), bg = ui.add.graphics(); R.add([dim, bg]);
  bg.fillStyle(0x140d08, .98).fillRoundedRect(x0, y0, W, H, 9).lineStyle(2, 0xc9a24a, .95).strokeRoundedRect(x0, y0, W, H, 9).lineStyle(1, 0x4a3620, .9).strokeRoundedRect(x0 + 4, y0 + 4, W - 8, H - 8, 7);
  const tx = (x, y, s, o) => { const t = ui.add.text(x, y, s, { fontFamily: SER, fontSize: "9.5px", color: "#f3e8c8", stroke: "#0a0604", strokeThickness: 2, ...o }); R.add(t); return t };
  tx(cx, y0 + 11, cfg.title, { fontStyle: "bold", fontSize: "13px", color: "#ffe9a8", strokeThickness: 3 }).setOrigin(.5, 0); cfg.sub && tx(cx, y0 + 29, cfg.sub, { fontSize: "8.5px", color: "#d9c79a", align: "center", wordWrap: { width: W - 40 } }).setOrigin(.5, 0);
  let sel = cfg.sel || 0, top = 0, shut = !1; const lock = performance.now() + 350, ly = y0 + (book ? 34 : 52), rows = [];
  if (book) { bg.fillStyle(0xe6d3a4, 1).fillRoundedRect(x0 + lw + 26, ly, W - lw - 42, H - 34 - 24, 4).lineStyle(1, 0x8a6a3a, 1).strokeRoundedRect(x0 + lw + 26, ly, W - lw - 42, H - 34 - 24, 4) }
  const bx = x0 + lw + 38, bw = W - lw - 66, T1 = book && tx(bx, ly + 10, "", { fontStyle: "bold", fontSize: "12px", color: "#3a2210", strokeThickness: 0, wordWrap: { width: bw } }), T2 = book && tx(bx, ly + 40, "", { fontSize: "8.5px", fontStyle: "italic", color: "#7a4a1a", strokeThickness: 0, wordWrap: { width: bw } }), T3 = book && tx(bx, ly + 56, "", { fontSize: "9.5px", color: "#2e1c0e", strokeThickness: 0, lineSpacing: 3, wordWrap: { width: bw } });
  for (let k = 0; k < vis; k++) { const y = ly + k * (bh + (book ? 3 : 6)), g = ui.add.graphics(); R.add(g); const a = tx(x0 + 28, y + (book ? 5 : 5), "", { fontStyle: "bold", fontSize: book ? "9px" : "10.5px" }), b = book ? null : tx(x0 + 28, y + 19, "", { fontSize: "8.5px", color: "#d9c79a" }), z = ui.add.zone(x0 + 20 + lw / 2, y + bh / 2, lw, bh).setInteractive({ useHandCursor: !0 }); R.add(z);
    z.on("pointerover", () => { if (top + k < n) { sel = top + k; draw() } }); z.on("pointerdown", () => { if (performance.now() < lock || top + k >= n) return; sel = top + k; draw(); ok() }); rows.push({ g, a, b, y }) }
  tx(cx, y0 + H - 17, __cbL(cfg.pick ? "Enter / A: escolher     Esc / B: voltar" : "Esc / B: voltar", cfg.pick ? "Enter / A: choose     Esc / B: back" : "Esc / B: back"), { fontSize: "8px", color: "#a8987a" }).setOrigin(.5, 0); const more = tx(x0 + 20 + lw / 2, ly - 1, "", { fontSize: "7px", color: "#c9a24a" }).setOrigin(.5, 1);
  dim.on("pointerdown", () => performance.now() > lock && back());
  function draw() { sel = (sel + n) % n; if (sel < top) top = sel; if (sel >= top + vis) top = sel - vis + 1; window.__cbSel = [cfg.id, sel, n];
    rows.forEach((r, k) => { const o = it[top + k], on = top + k === sel; r.g.clear().fillStyle(on ? 0x5a3a14 : 0x24180e, .97).fillRoundedRect(x0 + 20, r.y, lw, bh, 4).lineStyle(on ? 2 : 1, on ? 0xffe9a8 : 0x7a5a2a, .95).strokeRoundedRect(x0 + 20, r.y, lw, bh, 4);
      r.a.setText(o.label).setColor(o.off ? on ? "#b8a88c" : "#8a7d68" : on ? "#ffffff" : o.color || "#f3e8c8"); r.b?.setText(o.sub || "").setColor(o.off ? on ? "#f0b48a" : "#c08a6a" : "#d9c79a"); r.a.setScale(Math.min(1, (lw - 16) / r.a.width)); r.b?.setScale(Math.min(1, (lw - 16) / Math.max(1, r.b.width))) });
    if (book) { const o = it[sel]; T1.setText(o.label); T2.setText(o.sub || "").setY(T1.y + T1.height + 4); T3.setText(o.text || "").setY(T2.y + (o.sub ? T2.height + 8 : 0)).setScale(1); more.setText(n > vis ? `${sel + 1} / ${n}` : "") } }
  function close(then) { if (shut) return; shut = !0; window.removeEventListener("keydown", key, !0); window.__padUI = Math.max(0, (window.__padUI || 0) - 1); R.destroy(); S.__cbOpen = 0; S.uiOpen = !1; S.physics?.world && S.physics.resume(); S.__uiClosedAt = performance.now(); S.__uiClosedF = S.game.loop.frame; then?.() }
  function back() { close(cfg.back) } function ok() { const o = it[sel]; if (!cfg.pick) return; if (o.off) { S.game.audioEngine?.sfx?.("sfx-ui-move"); return } close(() => cfg.pick(sel, o)) }
  function key(ev) { if (shut) return;  const k = ev.key; let h = !0; if (performance.now() < lock || ev.isTrusted === !1 && /^[qQeE]$/.test(k)) { ev.stopImmediatePropagation?.(); return }
    if (/^(ArrowUp|ArrowLeft|w|W|a|A)$/.test(k)) { sel--; draw() } else if (/^(ArrowDown|ArrowRight|s|S|d|D)$/.test(k)) { sel++; draw() } else if (/^(Enter| |e|E)$/.test(k)) ev.repeat || ok(); else if (/^(Escape|Backspace|q|Q)$/.test(k)) back(); else h = !/^F\d+$/.test(k); h && (ev.stopImmediatePropagation?.(), ev.preventDefault?.()) }
  window.addEventListener("keydown", key, !0); window.__padUI = (window.__padUI || 0) + 1; ui.events.once("shutdown", () => close()); draw();
}

/* ───── cama ───── */
function __cbBed(S) {
  const d = __cbGet(S), n = __cbDone(S), can = n > (d.s || 0), h = __REL.h(S), seis = (h + 6) % 24, T = __REL.txt;
  __cbPanel(S, { id: "cama", sel: can ? 0 : 1, title: __cbL("DESCANSAR", "REST"), sub: __cbL(`São ${T(h)}, ${__REL.periodo(h)}.`, `It is ${T(h)}, ${__REL.periodo(h)}.`),
    items: [{ label: __cbL("Dormir até de manhã", "Sleep until morning"), off: !can, sub: can ? __cbL("Recupera a vida e as poções, as árvores voltam e você acorda às 7h", "Restores health and potions, trees grow back and you wake at 07:00") : n ? __cbL("Conclua mais um portal para dormir a noite toda de novo", "Complete one more portal to sleep the whole night again") : __cbL("Conclua um portal para poder dormir a noite toda", "Complete a portal to be able to sleep the whole night") },
      { label: __cbL("Dormir 6 horas", "Sleep 6 hours"), sub: __cbL(`Recupera a vida, as árvores voltam e você acorda às ${T(seis)}`, `Restores health, trees grow back and you wake at ${T(seis)}`) }, { label: __cbL("Ficar acordado", "Stay awake"), sub: "" }],
    pick: i => { if (i > 1) return; const cam = S.cameras.main, P = S.player; S.uiOpen = !0; P.setVelocity(0, 0); cam.fadeOut(700, 0, 0, 0); S.game.audioEngine?.sfx?.("sfx-ui-close");
      const U = S.scene.get("UI"), tt = U?.add.text(Math.round(_ / 2), Math.round(st / 2), i ? __cbL("6 horas depois…", "6 hours later…") : __cbL("Na manhã seguinte…", "The next morning…"), { fontFamily: "Georgia, serif", fontStyle: "italic", fontSize: "16px", color: "#f2e0b0", stroke: "#000", strokeThickness: 3 }).setOrigin(.5).setDepth(9980).setAlpha(0); tt && U.tweens.add({ targets: tt, alpha: 1, delay: 650, duration: 400, hold: 900, yoyo: !0, onComplete: () => tt.destroy() });
      S.time.delayedCall(2500, () => { __mtSleep(S); P.hp = P.maxHp; S.game.events.emit("hud:hp", P.hp, P.maxHp); if (!i) { S.potions.count = S.potions.max; S.game.events.emit("hud:potions", S.potions.count, S.potions.max); __cbSet(S, { s: n }); __REL.ate(S, __RT_T.acorda) } else __REL.soma(S, 360);
        S.__cbLk = null; __cbLight(S); cam.fadeIn(900, 0, 0, 0); S.uiOpen = !1; S.effects?.burstTinted?.(P.x, P.y - 8, 0x8ae0b0, 16); S.requestSave?.(400); const N = __cbGet(S).n; S.game.events.emit("ui:banner", N ? __cbL("A NOITE CAIU", "NIGHT HAS FALLEN") : __REL.h(S) < 12 ? __cbL("AMANHECEU", "MORNING HAS COME") : __cbL("VOCÊ DESCANSOU", "YOU FEEL RESTED"), N ? "#9ab8ff" : "#ffd98a") }) } });
}

/* ───── livro ───── */
const __CB_CRY = [
  ["forest_crystal_1", "Cristal Esmeralda I", "Emerald Crystal I", "Bosque Umbrío", "Gloomwood", "Nasceu da seiva mais antiga de Eldervale e guarda a força das raízes que mantêm fechada a primeira fenda. Quem o toca ouve a mata respirar.", "Born from the oldest sap of Eldervale. It holds the strength of the roots that keep the first rift shut. Whoever touches it hears the woods breathe."],
  ["forest_crystal_2", "Cristal Esmeralda II", "Emerald Crystal II", "Campo de Ossadas", "Boneyard", "Ficou enterrado sob os ossos de quem tentou atravessar antes da hora. Guarda a memória da floresta: tudo o que caiu ali continua dentro dele.", "It lay buried under the bones of those who tried to cross too soon. It holds the memory of the forest: everything that fell there still lives inside it."],
  ["forest_crystal_3", "Cristal Esmeralda III", "Emerald Crystal III", "Caverna de Cristal", "Crystal Cave", "O último dos três. Cresceu no escuro, sem nunca ver o sol. Com os outros dois, desfaz os espinhos e desperta o Coração da Floresta.", "The last of the three. It grew in the dark and never saw the sun. Together with the other two, it unravels the thorns and wakes the Heart of the Forest."],
  ["temple", "Cristal do Santuário", "Sanctuary Crystal", "Deserto Esquecido", "Forgotten Desert", "Um pedaço de sol preso em pedra. Os construtores do templo o usavam para empurrar as sombras para longe das muralhas. Ainda é quente ao toque.", "A piece of the sun trapped in stone. The temple builders used it to push shadows away from the walls. It is still warm to the touch."],
  ["catacombs", "Cristal das Catacumbas", "Catacombs Crystal", "Catacumbas", "Catacombs", "Selado junto com os Primeiros Paladinos, que trancaram os portões por dentro. A luz dele é pálida e nunca vacila, como a promessa que eles fizeram.", "Sealed together with the First Paladins, who locked the gates from the inside. Its light is pale and never wavers, like the vow they made."],
  ["ruins", "Cristal das Ruínas", "Ruins Crystal", "Ruínas Antigas", "Ancient Ruins", "Lembra-se de todas as eras ao mesmo tempo. De perto, dá para ver um herói de outro século refletido no lugar do próprio rosto.", "It remembers every age at once. Look closely and you may see a hero from another century reflected in place of your own face."],
  ["glacial", "Cristal Glacial", "Glacial Crystal", "Cidadela Glacial", "Glacial Citadel", "O frio que congelou um exército inteiro cabe dentro dele. Não derrete, não racha e deixa geada na mão de quem o carrega.", "The cold that froze an entire army fits inside it. It does not melt, does not crack, and leaves frost on the hand that carries it."],
  ["fortress", "Cristal Dracônico", "Draconic Crystal", "Fortaleza dos Dragões", "Dragon Fortress", "Temperado nos fossos de lava da Grande Forja Real. Dizem que o coração de um dragão bate no mesmo ritmo do seu brilho.", "Tempered in the lava pits of the Great Royal Forge. They say a dragon's heart beats to the same rhythm as its glow."],
  ["bosque", "Cristal Amazônico", "Amazonian Crystal", "Profundezas Amazônicas", "Amazonian Depths", "Verde como folha molhada. A selva o alimenta com chuva, e ele retribui com vida: onde ele está, as plantas crescem da noite para o dia.", "Green as a wet leaf. The jungle feeds it with rain and it gives life back: wherever it rests, plants grow overnight."],
  ["rio", "Cristal das Ilhas", "Islands Crystal", "Ilhas e Águas Profundas", "Islands and Deep Waters", "Guarda o som do mar dentro de si. Puxa as marés e guia os barcos perdidos, mas também chama o que dorme no fundo.", "It carries the sound of the sea inside. It pulls the tides and guides lost ships, but it also calls to what sleeps below."],
  ["morta", "Cristal das Almas", "Crystal of Souls", "Floresta Morta", "Dead Forest", "Cada brilho é alguém que não terminou de dizer o que queria. Tratado com respeito, o cristal acalma os mortos; usado com raiva, acorda todos eles.", "Each glimmer is someone who never finished what they had to say. Treated with respect, it calms the dead. Used in anger, it wakes them all."],
  ["vulcao", "Cristal de Magma", "Magma Crystal", "Vulcão de Cinzas", "Ash Volcano", "Parece apagado até que alguém o sopre. Guarda a brasa do Dragão Pálido, que ainda pesa sobre a montanha.", "It looks dead until someone breathes on it. It keeps the ember of the Pale Dragon, whose weight still rests on the mountain."]];
function __cbBook(S, sel) {
  const m = __cbMagic(S), left = m ? Math.max(1, Math.ceil((__cbGet(S).u - Date.now()) / 6e4)) : 0, WN = { sol: ["Dia ensolarado", "Sunny day"], tempestade: ["Tempestade", "Storm"], outono: ["Dia de outono", "Autumn day"], inverno: ["Inverno", "Winter"] };
  __cbPanel(S, { id: "livro", sel, title: __cbL("LIVRO DOS PORTAIS", "BOOK OF THE GATES"), sub: __cbL("As páginas viram sozinhas até o assunto que você procura.", "The pages turn by themselves to the subject you seek."),
    items: [{ label: __cbL("Cristais", "Crystals"), sub: __cbL("Os doze cristais e o que cada um guarda", "The twelve crystals and what each one holds") }, { label: __cbL("Colecionáveis", "Collectibles"), sub: __cbL("As relíquias escondidas em cada região", "The relics hidden in each region") },
      { label: __cbL("Magia do clima", "Weather magic"), color: "#a8d8ff", sub: m ? __cbL(`Ativa: ${WN[m][0].toLowerCase()} (${left === 1 ? "falta" : "faltam"} ${left} min)`, `Active: ${WN[m][1].toLowerCase()} (${left} min left)`) : __cbL("Mude o tempo lá fora por 5 minutos", "Change the weather outside for 5 minutes") }],
    pick: i => i === 0 ? __cbPanel(S, { id: "cristais", book: 1, title: __cbL("CRISTAIS", "CRYSTALS"), back: () => __cbBook(S, 0), items: __CB_CRY.map(([id, p, e, lp, le, tp, te]) => { const has = /^forest/.test(id) ? __hasItem(S, id) || __forestCount(S) >= 3 || __stFlag(S, "forest_done") : __isPortalDone(S, id); return { label: __cbL(p, e), color: has ? "#bff0c8" : null, sub: __cbL(lp, le) + (has ? __cbL("  ·  em seu poder", "  ·  yours") : __cbL("  ·  ainda não encontrado", "  ·  not found yet")), text: __cbL(tp, te) } }) })
      : i === 1 ? __cbPanel(S, { id: "colecao", book: 1, title: __cbL("COLECIONÁVEIS", "COLLECTIBLES"), back: () => __cbBook(S, 1), items: __CAMPAIGN_RELICS.map(r => { const has = __hasRelic(r.id); return { label: __T(r.name), color: has ? "#bff0c8" : null, sub: __T(r.mapName) + (has ? __cbL("  ·  resgatado", "  ·  recovered") : __cbL("  ·  ainda não encontrado", "  ·  not found yet")), text: __T(r.desc) + "\n\n" + __T(r.curiosity) } }) })
      : __cbPanel(S, { id: "clima", title: __cbL("MAGIA DO CLIMA", "WEATHER MAGIC"), sub: __cbL("Dura 5 minutos e vale para os lugares ao ar livre.", "Lasts 5 minutes and works in outdoor places."), back: () => __cbBook(S, 2),
        items: [["sol", "Céu aberto e luz quente, mesmo à noite", "Clear sky and warm light, even at night"], ["tempestade", "Chuva forte, vento e relâmpagos", "Heavy rain, wind and lightning"], ["outono", "Folhas douradas e vermelhas caindo", "Golden and red leaves falling"], ["inverno", "Neve cobrindo a mata e o telhado", "Snow covering the woods and the roof"]].map(([k, p, e]) => ({ k, label: __cbL(...WN[k]), sub: __cbL(p, e) })).concat(m ? [{ k: "", label: __cbL("Desfazer a magia", "Undo the spell"), sub: __cbL("O tempo volta ao normal", "The weather returns to normal") }] : []),
        pick: (q, o) => { __cbSet(S, { m: o.k, u: o.k ? Date.now() + 3e5 : 0 }); S.__cbLk = null; S.audio?.play?.("sfx-cast-charge"); const [x, y] = __CABD.book, c = { sol: 0xffd060, tempestade: 0x7aa8ff, outono: 0xff8a3a, inverno: 0xd8f0ff }[o.k] || 0xc8a8ff; S.effects?.burstTinted?.(x, y - 40, c, 26); S.cameras.main.flash(260, c >> 16 & 255, c >> 8 & 255, c & 255);
          o.k && S.game.events.emit("ui:banner", __cbL("LÁ FORA: ", "OUTSIDE: ") + o.label.toUpperCase(), "#" + c.toString(16).padStart(6, "0")) } }) });
}
