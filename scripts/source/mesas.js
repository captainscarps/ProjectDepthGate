/* ══ Mesas sólidas por inteiro (p216.417) ═══════════════════════════════════════════════════════════════════════════
   As mesas só tinham colisão numa faixa junto dos pés. Vindo de cima, o herói descia até essa faixa e o tampo cobria o
   corpo dele. Agora o tampo inteiro é sólido, em todas as fases: o herói para na borda de cima, de corpo inteiro.
   Mesa nova: ponha a chave (textura|quadro) em __MESAS. A borda do tampo sai do desenho (primeira linha larga), então
   velas e livros em cima da mesa não contam. A varredura se repete porque algumas entram depois (navio, Valdrak). */
const __MESAS = [/^mb-props\|(mesa|escrivaninha|bancada|balcao|cama)/, /^cab-moveis\|(mesa|escrivaninha)/, /^cf-p-(keytable|banquet|bier)\|/, /^vd-banquete\|/, /^nvt?-table\|/, /^wh-props\|(potions-table|round-table)/];
const __mesaBox = {};
function __mesaForma(o, id) {      // [esquerda, topo do tampo, direita, base] em pixels do quadro
  if (__mesaBox[id]) return __mesaBox[id]; const f = o.frame, w = f.cutWidth, h = f.cutHeight;
  try { const c = document.createElement("canvas"); c.width = w; c.height = h; const x = c.getContext("2d", { willReadFrequently: true }); x.drawImage(f.source.image, f.cutX, f.cutY, w, h, 0, 0, w, h);
    const d = x.getImageData(0, 0, w, h).data, L = []; let mx = 0;
    for (let y = 0; y < h; y++) { let a = -1, b = -1; for (let i = 0; i < w; i++) if (d[(y * w + i) * 4 + 3] > 90) { a < 0 && (a = i); b = i } L.push([a, b]); a >= 0 && (mx = Math.max(mx, b - a + 1)) }
    const cheia = ([a, b]) => a >= 0 && b - a + 1 >= mx * .6, t = L.findIndex(cheia); let b = h - 1; while (b > t && L[b][0] < 0) b--;
    const xs = L.filter(cheia); return __mesaBox[id] = [Math.min(...xs.map(v => v[0])), t, Math.max(...xs.map(v => v[1])) + 1, b + 1] } catch (e) { return __mesaBox[id] = [0, 0, w, h] } }
function __mesasSetup(S) {
  const G = S.dungeon?.solids; if (!G || S.__mesas) return; const M = S.__mesas = new Map();
  const passo = () => { const P = S.player; if (!S.sys.isActive() || !P) return;
    for (const [o, z] of M) if (!o.active) { try { G.remove(z, !0, !0) } catch (e) {} M.delete(o) }
    for (const o of S.children.list) {
      if (o.type !== "Image" || M.has(o) || !o.texture || o.originY !== 1 || o.scaleY < 0 || o.flipY || o.depth < 5) continue;      // depth < 5: sombra no chão
      const id = o.texture.key + "|" + (o.frame?.name ?? ""); if (!__MESAS.some(r => r.test(id))) continue;
      const [a, t, b, f] = __mesaForma(o, id), k = o.scaleY, W = o.displayWidth, x0 = o.x - W * o.originX, e = o.flipX ? o.frame.cutWidth - b : a;
      const x = x0 + e * k + 2, w = (b - a) * k - 4, y = o.y - (o.frame.cutHeight - t) * k + 2, h = (f - t) * k - 4; if (w < 8 || h < 8) continue;
      const B = P.body; if (B && B.right > x && B.x < x + w && B.bottom > y && B.y < y + h && !P.dead) continue;      // herói em cima agora: espera ele sair
      const z = S.add.zone(x + w / 2, y + h / 2, w, h); S.physics.add.existing(z, !0); G.add(z); /keytable/.test(id) && (z.__vd = 1);      // a mesa das chaves continua à vista no Castelo de Valdrak: valdrak.js não desliga a colisão dela
      M.set(o, z) } };
  passo(); S.time.addEvent({ delay: 1500, loop: !0, callback: () => { try { passo() } catch (e) {} } });
  S.events.once("shutdown", () => { S.__mesas = null });
}
{ const C0 = Sd.prototype.create;
  Sd.prototype.create = function () { const r = C0.apply(this, arguments);
    try { this.time.delayedCall(350, () => { try { __mesasSetup(this) } catch (e) { console.warn("[mesas]", e) } }) } catch (e) {}
    return r } }
/* Refúgio (forja e taverna): lá a colisão é uma grade do espaço da posição do herói (pés = y + feetOff). Onde o pé pisaria em
   cima de um móvel que é desenhado NA FRENTE do herói, o quadradinho vira sólido (antes a mesa redonda da taverna e a
   bancada de armaduras da forja escondiam o herói inteiro). A saída fica sempre livre. */
function __mesasGrade(rows, g, FO, w, h, pinta, livres) {
  const c = document.createElement("canvas"); c.width = w; c.height = h; const x = c.getContext("2d", { willReadFrequently: true }); pinta(x); const d = x.getImageData(0, 0, w, h).data;
  const novo = rows.map((r, gy) => { let s = ""; for (let gx = 0; gx < r.length; gx++) { if (r[gx] !== "0") { s += r[gx]; continue } let n = 0;
    for (let j = 1; j < g; j += 2) for (let i = 1; i < g; i += 2) { const X = gx * g + i, Y = gy * g + j + FO; X < w && Y < h && d[(Y * w + X) * 4 + 3] > 120 && n++ }
    s += n >= g * g / 8 && !livres.some(([a, b]) => Math.abs(gx * g + g / 2 - a) < 22 && Math.abs(gy * g + g / 2 - b) < 26) ? "1" : "0" } return s });
  /* o que ficou sem caminho até a entrada vira sólido também: ninguém entra em bolso fechado */
  const fila = [], v = new Set(), [a, b] = livres[0], s0 = [Math.floor(a / g), Math.floor(b / g)]; for (let k = 0; k < 8 && !fila.length; k++) for (const e of [-k, k]) if (novo[s0[1] + e]?.[s0[0]] === "0") { fila.push([s0[0], s0[1] + e]); break }
  if (!fila.length) return rows; v.add(fila[0].join()); while (fila.length) { const [p, q] = fila.pop(); for (const [i, k] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const t = [p + i, q + k]; if (novo[t[1]]?.[t[0]] === "0" && !v.has(t.join())) { v.add(t.join()); fila.push(t) } } }
  return novo.map((r, gy) => [...r].map((e, gx) => e === "0" && !v.has(gx + "," + gy) ? "1" : e).join("")) }
{ const C1 = Fl.prototype.create;
  Fl.prototype.create = function () { const r = C1.apply(this, arguments);
    try { const M = this.M, I = M?.interior, FO = M?.feetOff ?? 24;
      if (I?.coll && !I.medida && !I.__mesas && this.textures.exists("vh-intf")) { I.__mesas = 1; const f = this.textures.getFrame("vh-intf", 0);
        I.coll = __mesasGrade(I.coll, M.g, FO, I.w, I.h, x => { x.drawImage(f.source.image, f.cutX + 116, f.cutY + 168, 204, 36, 116, 168, 204, 36); x.fillRect(104, 118, 32, 16); x.fillRect(208, 126, 16, 30)/* tina e bancada de ferramentas: o herói subia nelas */ }/* só os móveis: nem a parede de baixo nem as tochas */, [[I.spawn[0] - I.x, I.spawn[1] - I.y], [I.door[0] - I.x, I.door[1] - I.y]]);
        for (const i of this.inters || []) if (i.area === "in" && (i.id === "rack" || i.id === "tub")) i.r = Math.max(i.r, 46) }
      const J = this.cache.json.get("tv-map"), T = this.__tvI;
      if (T?.coll && J?.props && this.textures.exists("tv-props")) T.coll = __mesasGrade(J.coll, J.g || M.g, J.feetOff || 0, J.w, J.h, x => { for (const [k, px, py] of J.props) { const f = this.textures.getFrame("tv-props", k); f && x.drawImage(f.source.image, f.cutX, f.cutY, f.cutWidth, f.cutHeight, Math.round(px - f.cutWidth / 2), py - f.cutHeight, f.cutWidth, f.cutHeight) } }, [J.spawn, J.door])
    } catch (e) { console.warn("[mesas] refúgio", e) }
    return r } }
