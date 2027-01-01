/* ══ Relógio do mundo e rotina dos moradores (p216.447) ═════════════════════════════════════════════════════════════════
   1. RELÓGIO: um só para o jogo inteiro, guardado junto do estado da cabana (<chave da história>:cabana, campo r = minutos desde o 1º dia).
      Anda nas fases, na Floresta, na Fazenda e no Refúgio; para em falas, lojas e pausa. A noite antiga (n) passou a sair dele.
   2. MORADORES: cada um tem casa, posto e horários (rotina-dados.js). Andam de verdade: A* na grade do mapa, pelas portas, uma pessoa por vez em cada
      porta, desviando de quem cruza. O desenho de trabalho de cada um (bigorna, barraca…) é o que já existia; na rua entra a folha de caminhada.
   3. Ao entrar num mapa, a posição de cada um é CALCULADA pela hora (em casa, no posto ou no meio do caminho): nada recomeça do zero.
   4. ESTABELECIMENTOS fecham na hora; a porta continua respondendo, com a caixa de fala do jogo. Missão pendente segura o responsável no posto.
   Nada aqui é específico de um morador: região nova = dados novos + um adaptador (__rtRefugio, __rtFazenda).                                 */
const __REL = {
  m: null, k: null, sv: 0,
  chave(S) { return __cbKey(S) },
  min(S) { const k = this.chave(S); if (this.k !== k || this.m == null) { let d = {}; try { d = JSON.parse(localStorage.getItem(k) || "{}") } catch (e) {} this.k = k; this.m = typeof d.r === "number" ? d.r : (d.n ? 21 : __RT_T.inicio) * 60 } return this.m },
  h(S) { return this.min(S) / 60 % 24 },
  dia(S) { return Math.floor(this.min(S) / 1440) },
  noite(h) { return h >= __RT_T.noite || h < __RT_T.amanhecer },
  salva(S) { this.sv = 0; this.min(S); __cbSet(S, {}) },
  /* pula para a próxima vez que der `h` horas (sempre para a frente) */
  ate(S, h) { const m = this.min(S), d = ((h * 60 - m % 1440) % 1440 + 1440) % 1440 || 1440; this.m = m + d; this.salva(S); return d },
  soma(S, min) { this.m = this.min(S) + min; this.salva(S) },
  passo(S, ms) { this.min(S); this.m += ms / 1e3 * __RT_T.minSeg * (this.noite(this.h(S)) ? __RT_T.noiteX : 1); if ((this.sv += ms) > 8e3) this.salva(S) },
  txt(h) { const t = Math.floor(((h % 24) + 24) % 24 * 60 + 1e-6); return String(t / 60 | 0).padStart(2, "0") + ":" + String(t % 60).padStart(2, "0") },
  periodo(h) { const T = __RT_T; return h < T.amanhecer ? __cbL("madrugada", "small hours") : h < T.manha ? __cbL("amanhecer", "dawn") : h < T.tarde ? __cbL("manhã", "morning") : h < T.entardecer ? __cbL("tarde", "afternoon") : h < T.noite ? __cbL("entardecer", "dusk") : __cbL("noite", "night") },
  /* cor que multiplica o cenário ao ar livre, de hora em hora */
  COR: [[0, 0x5c6cb4], [4.6, 0x6272b8], [5.5, 0x9a8ec6], [6.2, 0xf0c2b0], [7.1, 0xffffff], [16.8, 0xffffff], [17.7, 0xffd9ae], [18.5, 0xe4a69c], [19.3, 0x8c88c8], [20.3, 0x6c7cc0], [24, 0x5c6cb4]],
  cor(h, suave = 0) { const C = this.COR; let i = 1; while (i < C.length - 1 && C[i][0] < h) i++; const [a, x] = C[i - 1], [b, y] = C[i], t = Math.max(0, Math.min(1, (h - a) / (b - a || 1))), f = s => { const p = x >> s & 255, q = y >> s & 255, v = p + (q - p) * t; return Math.round(v + (255 - v) * suave) }; return f(16) << 16 | f(8) << 8 | f(0) },
  escuro(h) { const c = this.cor(h); return Math.max(0, Math.min(1, (255 - (c >> 16 & 255)) / 147)) },
};
{ const G0 = __cbGet; __cbGet = function (S) { const d = G0(S); try { d.r = __REL.min(S); d.n = __REL.noite(d.r / 60 % 24) ? 1 : 0 } catch (e) {} return d } }

/* ───── o relógio anda em toda cena jogável; parado quando há fala, loja, menu ou pausa ───── */
{ const liga = (C, parado) => { const C0 = C.prototype.create; C.prototype.create = function () { const r = C0.apply(this, arguments), S = this;
    try { const f = (t, ms) => { try { if (!parado(S)) __REL.passo(S, Math.min(100, ms)) } catch (e) { S.__relE || (S.__relE = 1, console.warn("[relógio]", e)) } }; S.events.on("update", f); S.events.once("shutdown", () => { S.events.off("update", f); try { __REL.salva(S) } catch (e) {} }) } catch (e) { console.warn("[relógio]", e) } return r } };
  liga(Sd, S => S.uiOpen || S.state && S.state !== "playing" || S.transitioning || S.player?.dead); liga(Fl, H => H.panel || H.__pz || H.__hubDlgO || H.__busy) }

/* ───── navegação: grade de passagem + A* (8 direções), sem cortar quina, preferindo chão batido e longe das paredes ───── */
function __rtNav(x0, y0, w, h, cel, livre, custo) {
  const W = Math.ceil(w / cel), A = Math.ceil(h / cel), N = W * A, L = new Uint8Array(N), C = new Float32Array(N);
  const V = { x0, y0, cel, W, A, L, refaz() { for (let j = 0; j < A; j++) for (let i = 0; i < W; i++) L[j * W + i] = livre(x0 + (i + .5) * cel, y0 + (j + .5) * cel) ? 1 : 0; for (let j = 0; j < A; j++) for (let i = 0; i < W; i++) { const k = j * W + i; let n = 0; if (L[k]) for (let b = -1; b <= 1; b++) for (let a = -1; a <= 1; a++) { const X = i + a, Y = j + b; (X < 0 || Y < 0 || X >= W || Y >= A || !L[Y * W + X]) && n++ } C[k] = 1 + n * .22 + (custo ? custo(x0 + (i + .5) * cel, y0 + (j + .5) * cel) : 0) } },
    em(x, y) { const i = Math.floor((x - x0) / cel), j = Math.floor((y - y0) / cel); return i < 0 || j < 0 || i >= W || j >= A ? -1 : j * W + i },
    ok(x, y) { const k = this.em(x, y); return k >= 0 && L[k] === 1 },
    pt(k) { return [x0 + (k % W + .5) * cel, y0 + ((k / W | 0) + .5) * cel] },
    perto(x, y, R = 12) { const k0 = this.em(x, y); if (k0 >= 0 && L[k0]) return k0; const ci = Math.floor((x - x0) / cel), cj = Math.floor((y - y0) / cel); let b = -1, bd = 1e9; for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) { const X = ci + i, Y = cj + j; if (X < 0 || Y < 0 || X >= W || Y >= A || !L[Y * W + X]) continue; const d = i * i + j * j; d < bd && (bd = d, b = Y * W + X) } return b },
    reta(a, b) { const d = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.ceil(d / (cel * .4)); let c0 = 0; for (let i = 0; i <= n; i++) { const k = this.em(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n); if (k < 0 || !L[k]) return !1; c0 = Math.max(c0, C[k]) } return c0 },
    /* devolve os pontos do caminho ou null; `evita` = [[x, y, raio]…] encarece lugares ocupados */
    rota(de, ate, evita) { const s = this.perto(de[0], de[1]), e = this.perto(ate[0], ate[1]); if (s < 0 || e < 0) return null; if (s === e) return [ate];
      const g = new Float32Array(N).fill(1e9), pai = new Int32Array(N).fill(-1), fe = new Uint8Array(N), ei = e % W, ej = e / W | 0, hp = [], hf = []; const H = k => { const a = Math.abs(k % W - ei), b = Math.abs((k / W | 0) - ej); return Math.max(a, b) + .414 * Math.min(a, b) };
      const poe = (k, f) => { let i = hp.length; hp.push(k); hf.push(f); while (i) { const p = i - 1 >> 1; if (hf[p] <= f) break; hp[i] = hp[p]; hf[i] = hf[p]; i = p } hp[i] = k; hf[i] = f }, tira = () => { const r = hp[0], k = hp.pop(), f = hf.pop(), n = hp.length; if (n) { let i = 0; for (;;) { let c = 2 * i + 1; if (c >= n) break; c + 1 < n && hf[c + 1] < hf[c] && c++; if (hf[c] >= f) break; hp[i] = hp[c]; hf[i] = hf[c]; i = c } hp[i] = k; hf[i] = f } return r };
      const ex = evita?.length ? k => { const [x, y] = this.pt(k); let z = 0; for (const [a, b, r] of evita) if (Math.hypot(x - a, y - b) < r) z += 14; return z } : null;
      g[s] = 0; poe(s, H(s)); let achou = !1;
      while (hp.length) { const k = tira(); if (fe[k]) continue; fe[k] = 1; if (k === e) { achou = !0; break } const i = k % W, j = k / W | 0;
        for (let b = -1; b <= 1; b++) for (let a = -1; a <= 1; a++) { if (!a && !b) continue; const X = i + a, Y = j + b; if (X < 0 || Y < 0 || X >= W || Y >= A) continue; const n = Y * W + X; if (!L[n] || fe[n] || a && b && (!L[j * W + X] || !L[Y * W + i])) continue; const q = g[k] + (a && b ? 1.414 : 1) * (C[n] + (ex ? ex(n) : 0)); if (q < g[n]) { g[n] = q; pai[n] = k; poe(n, q + H(n)) } } }
      if (!achou) return null; const P = []; for (let k = e; k >= 0 && k !== s; k = pai[k]) P.unshift(this.pt(k));
      /* estica os trechos retos: menos quinas, sem passar por cima de nada nem colar na parede */
      const Q = []; let a = de, i = 0; while (i < P.length) { let u = i; for (let t = Math.min(P.length - 1, i + 14); t > i; t--) { const c = this.reta(a, P[t]); if (c !== !1 && c < 1.7) { u = t; break } } Q.push(P[u]); a = P[u]; i = u + 1 }
      if (this.L[this.em(ate[0], ate[1])] === 1) Q[Q.length - 1] = ate; return Q } };
  V.refaz(); return V }

/* ───── motor ───── */
const __rtNome = n => Array.isArray(n) ? __cbL(...n) : n || "";
const __rtTit = n => n.toLowerCase().replace(/(^|\s)\S/g, c => c.toUpperCase());
const __rtHash = s => { let h = 2166136261; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619); return ((h ^ h >>> 13) >>> 0) / 4294967296 };
/* folhas de caminhada e casas: entram no carregamento do lugar */
const __RT_DIR = "assets/pixel-art/rotina/";
function __rtFila(L, X, reg) { const D = __RT_REG[reg]; for (const g of new Set(D.gente.map(a => a.g).filter(Boolean))) X.exists("rt-g-" + g) || L.spritesheet("rt-g-" + g, __RT_DIR + `g-${g}.png`, { frameWidth: 128, frameHeight: 128 }); X.exists("rt-fechado-p-talk") || L.image("rt-fechado-p-talk", __RT_DIR + "fechado.png") }
function __rtMotor(S, reg, ad) {
  const D = __RT_REG[reg], R = { S, reg, D, ad, at: [], por: {}, pt: {}, casa: {}, t0: null, log: [], noite: null }, ADD = j.BlendModes.ADD;
  const h = () => __REL.h(S), L3 = __cbL;
  R.h = h;
  /* ── casas e portas ── */
  const quadro = (o) => { const f = S.textures.getFrame(o.src ? o.src[0] : o.tex, o.src ? o.src[1] ?? void 0 : void 0); return f };
  const recorte = (o, k, r, pinta) => { if (S.textures.exists(k)) return k; const f = quadro(o), [x, y, w, hh] = r, t = S.textures.createCanvas(k, w, hh), c = t.getContext("2d", { willReadFrequently: !0 }); c.drawImage(f.source.image, f.cutX + x, f.cutY + y, w, hh, 0, 0, w, hh); if (pinta) { const I = c.getImageData(0, 0, w, hh); pinta(I.data); c.putImageData(I, 0, 0) } t.refresh(); return k };
  const acende = d => { for (let i = 0; i < d.length; i += 4) { const r = d[i], g = d[i + 1], b = d[i + 2], l = (r + g + b) / 765; if (b > r + 8 || b > g + 14 || l < .3 && b >= r - 12) { const k = .62 + l * .8; d[i] = Math.min(255, 255 * k); d[i + 1] = Math.min(255, 196 * k); d[i + 2] = Math.min(255, 96 * k) } } };
  const apaga = d => { for (let i = 0; i < d.length; i += 4) { const r = d[i], g = d[i + 1], b = d[i + 2]; if (r > 150 && g > 110 && r > b + 40) { const l = r / 255; d[i] = 46 * l; d[i + 1] = 56 * l; d[i + 2] = 92 * l } } };
  const monta = (id, o, prof) => {
    const f = o.tex || o.src ? quadro(o) : null, [ax, ay] = o.at || (o.src ? o.src.slice(2) : o.fora), w = f?.cutWidth || 0, hh = f?.cutHeight || 0, X = ax - Math.round(w / 2), Y = ay - hh, P = R.pt[id] = { id, o, fila: [], dono: null, ab: 0, alvo: 0, gente: new Set(), dentro: o.dentro || null };
    if (o.tex && S.textures.exists(o.tex)) { P.img = S.add.image(ax, ay, o.tex).setOrigin(.5, 1).setDepth(prof(ay)) }
    if (o.vao) { const [x, y, vw, vh] = o.vao; P.x = X + x + vw / 2; P.y = Y + y + vh + 1; const d = prof(ay);
      P.fundo = S.add.rectangle(X + x, Y + y, vw, vh, 0x1c1008).setOrigin(0).setDepth(d + .1).setVisible(!1); P.luz = S.add.rectangle(X + x + 1, Y + y + 2, vw - 2, vh - 3, 0xffb45a, .55).setOrigin(0).setDepth(d + .12).setVisible(!1);
      P.folha = S.add.image(X + x, Y + y, recorte(o, "rt-porta-" + id, o.vao)).setOrigin(0).setDepth(d + .4).setVisible(!1) } else { P.x = o.fora[0]; P.y = o.fora[1] }
    P.prof = prof(ay) + .3; P.frente = [P.x, P.y + (ad.recuo || 10)];
    P.vidros = (o.jan || o.acesa || []).map((r, i) => ({ s: o.jan ? S.add.image(X + r[0], Y + r[1], recorte(o, `rt-jan-${id}-${i}`, r, acende)).setOrigin(0).setDepth(prof(ay) + .05).setVisible(!1) : null, g: S.add.image(X + r[0] + r[2] / 2, Y + r[1] + r[3] / 2, "light").setBlendMode(ADD).setTint(0xffb860).setScale(ad.brilho || .13).setAlpha(.42).setDepth(8990).setVisible(!1) })); for (const v of P.vidros) v.g.__lzSkip = 1;
    P.escuros = (o.apaga || []).map((r, i) => S.add.image(X + r[0], Y + r[1], recorte(o, `rt-esc-${id}-${i}`, r, apaga)).setOrigin(0).setDepth(prof(ay) + .05).setVisible(!1)); return P };
  for (const id in D.casas) { try { R.casa[id] = monta(id, D.casas[id], ad.prof) } catch (e) { console.warn("[rotina] casa", id, e) } }
  for (const id in D.portas) { try { monta(id, D.portas[id], ad.prof) } catch (e) { console.warn("[rotina] porta", id, e) } }
  const portaDe = area => Object.values(R.pt).find(p => p.dentro?.[0] === area);
  /* ── moradores ── */
  const dados = a => a.d, lug = (a, k) => k === "casa" ? { casa: a.d.casa } : D.lugares[k];
  for (const d of D.gente) { if (d.se && !ad.existe?.(d.se, d) || d.heroi && !ad.existe?.("heroi", d)) continue;
    const a = { id: d.id, d, nome: __rtNome(d.n), st: "novo", vel: (d.vel || D.vel) * (.95 + __rtHash(d.id + "v") * .1), x: 0, y: 0, area: "fora", v: "frente", fx: 1, al: 1, passo: 0, ox: 0, esp: 0, av: null, k: null }; R.at.push(a); R.por[d.id] = a }
  const jit = (a, i) => { const dia = __REL.dia(S); return (__rtHash(a.id + dia + "-" + i) - .5) * 9 / 60 };                          // ± 4,5 min, sempre igual no mesmo dia
  /* o que a agenda manda agora: [lugar, horas desde a saída, lugar anterior] */
  const agenda = (a, H = h()) => { const r = a.d.rot; let i = -1; for (let k = 0; k < r.length; k++) if (H >= r[k][0] + jit(a, k)) i = k; const ant = (i < 0 ? r.length - 1 : i), t = i < 0 ? H + 24 - r[ant][0] - jit(a, ant) : H - r[i][0] - jit(a, i); return [r[ant][1], t, r[(ant + r.length - 1) % r.length][1]] };
  R.agenda = agenda; const quer = a => ad.missao?.(a) ? a.d.posto : agenda(a)[0];
  const area = l => l.casa ? "casa" : l.a || "fora";
  /* roteiro de um lugar ao outro: andar dentro, porta, andar fora, porta… */
  const roteiro = (a, de, ate, evita) => {
    const L = [], A = { area: de.area, p: [de.x, de.y] }, B = area(ate), via = ate.via || [];
    const anda = (ar, p, q, extra = []) => { const n = ad.nav(ar); if (!n) return !0; const r = n.rota(p, extra.length ? extra[extra.length - 1] : q, evita); if (!r) return !1; L.push({ t: "anda", ar, pts: [...r, ...extra.slice().reverse().slice(1), ...(extra.length ? [q] : []), ...(extra.length || Math.hypot(r[r.length - 1][0] - q[0], r[r.length - 1][1] - q[1]) < 1 ? [] : [q])] }); return !0 };
    const mesmo = !ate.casa && B === A.area; if (mesmo) return anda(B, A.p, ate.p, via) ? L : null;
    if (A.area === "casa") { const p = R.casa[a.d.casa]; L.push({ t: "sai", p }); A.p = p.frente }
    else if (A.area !== "fora") { const p = portaDe(A.area), v0 = de.via || []; if (!p) return null; const n = ad.nav(A.area), ini = v0.length ? v0[v0.length - 1] : A.p, r = n.rota(ini, [p.dentro[1], p.dentro[2]], evita); if (!r) return null; L.push({ t: "anda", ar: A.area, pts: [...v0, ...r, [p.dentro[1], p.dentro[2]]] }, { t: "sai", p }); A.p = p.frente }
    if (B === "casa") { const p = R.casa[ate.casa]; if (!anda("fora", A.p, p.frente)) return null; L.push({ t: "entra", p }); return L }
    if (B !== "fora") { const p = portaDe(B); if (!p || !anda("fora", A.p, p.frente)) return null; L.push({ t: "entra", p }); return anda(B, [p.dentro[1], p.dentro[2]], ate.p, via) ? L : null }
    return anda("fora", A.p, ate.p) ? L : null };
  R.roteiro = roteiro;
  const larga = a => { for (const k in R.pt) { const p = R.pt[k], i = p.fila.indexOf(a); i >= 0 && p.fila.splice(i, 1); p.gente.delete(a); p.dono === a && (p.dono = null) } };
  const chega = (a, k, l) => { a.k = k; a.rt = null; a.st = l.casa ? "casa" : "fica"; a.er = 0; a.ult = k; if (l.casa) { a.area = "casa"; a.al = 0; R.casa[l.casa].gente.add(a) } else { a.area = l.a || "fora"; [a.x, a.y] = l.p; a.v = l.v || "frente"; a.fx = l.d ? -1 : 1; a.al = 1 } a.ox = 0 };
  const parte = (a, k) => { const w = a.st === "fica" && ad.saida?.(a); if (w) { [a.x, a.y] = w; w[2] && (a.area = w[2]) } const l = lug(a, k), de = { area: a.area, x: a.x, y: a.y, via: a.st === "fica" && !w ? lug(a, a.k)?.via : null }, ev = R.at.filter(b => b !== a && b.st === "fica" && b.area === "fora").map(b => [b.x, b.y, 14]), r = roteiro(a, de, l, ev) || roteiro(a, de, l);
    if (!r) { a.er = (a.er || 0) + 1; a.esp = 4; a.er === 2 && (R.log.push([a.id, k, __REL.txt(h())]), console.warn("[rotina] sem caminho:", a.id, "→", k)); return !1 }
    R.pt[a.d.casa]?.gente.delete(a); a.k0 = a.k; a.k = k; a.rt = r; a.i = 0; a.j = 0; a.st = "anda"; a.er = 0; return !0 };
  /* põe cada um onde a hora manda: usado ao entrar no mapa e quando o tempo pula (dormir, descansar) */
  R.arruma = () => { for (const k in R.pt) { const p = R.pt[k]; p.fila.length = 0; p.dono = null; p.gente.clear(); p.ab = 0 }
    for (const a of R.at) { const [k, t, k0] = ad.missao?.(a) ? [a.d.posto, 99, a.d.posto] : agenda(a), l = lug(a, k), l0 = lug(a, k0); a.esp = 0; a.fala = 0; let seg = t * 60 / (__RT_T.minSeg * (__REL.noite(h()) ? __RT_T.noiteX : 1)) - .5;
      if (seg < 90 && k !== k0) { chega(a, k0, l0); if (parte(a, k)) { /* anda de mentira até o ponto do caminho em que ele já estaria */ let g = 0; while (seg > 0 && a.st !== "fica" && a.st !== "casa" && g++ < 4e3) { passo(a, .1, !0); seg -= .1 } continue } }
      larga(a); chega(a, k, l) } R.t0 = __REL.min(S); R.noite = null; for (const a of R.at) ad.mostra(a, R) };
  const PORTA = .75;
  function passo(a, s, mudo) {
    if (a.esp > 0) { a.esp -= s; a.passo = 0; return }
    const E = a.rt?.[a.i]; if (!E) { const k = a.k; larga(a); chega(a, k, lug(a, k)); return }
    if (E.t === "anda") { a.area = E.ar; const P = E.pts[a.j]; if (!P) { a.i++; a.j = 0; return }
      const dx = P[0] - a.x, dy = P[1] - a.y, d = Math.hypot(dx, dy), v = a.vel * s, prox = a.rt[a.i + 1], fim = a.j === E.pts.length - 1;
      if (prox?.t === "entra" && !mudo) { const p = prox.p; p.fila.includes(a) || d > 46 || !fim || p.fila.push(a); const pos = p.fila.indexOf(a), n = pos + (p.dono && p.dono !== a ? 1 : 0); if (n > 0 && fim && d < 16 + n * 13) { a.passo = 0; a.v = Math.abs(dx) > Math.abs(dy) ? "lado" : "costas"; a.v === "lado" && (a.fx = dx > 0 ? -1 : 1); return } }      // espera a vez, na fila da porta
      if (d <= v) { a.x = P[0]; a.y = P[1]; a.j++; a.passo = a.vel; if (a.j >= E.pts.length) { a.i++; a.j = 0 } return }
      const ux = dx / d, uy = dy / d; a.x += ux * v; a.y += uy * v; a.passo = a.vel; a.ux = ux; a.uy = uy;
      if (!mudo) { /* quem vem de frente: cada um abre para a sua direita, se houver espaço */ let ob = 0; const ve = (x, y, r) => { const qx = x - a.x, qy = y - a.y, f = qx * ux + qy * uy; f > -6 && f < r && Math.abs(qx * uy - qy * ux) < ad.corpo && (ob = 1) }; for (const b of R.at) b !== a && b.area === a.area && b.al > .3 && ve(b.x + (b.ox || 0), b.y + (b.oy || 0), 34); const P0 = ad.heroi?.(); P0 && P0[2] === a.area && ve(P0[0], P0[1], 30);
        const al = ob ? ad.corpo : 0, n = ad.nav(a.area), tx = -uy * al, ty = ux * al, q = Math.min(1, s * 5), ok = !al || !n || n.ok(a.x + tx, a.y + ty); a.ox += ((ok ? tx : 0) - a.ox) * q; a.oy = (a.oy || 0) + ((ok ? ty : 0) - (a.oy || 0)) * q }
      const lado = Math.abs(ux) > Math.abs(uy) * (a.v === "lado" ? .8 : 1.15); a.v = lado ? "lado" : uy < 0 ? "costas" : "frente"; if (Math.abs(ux) > .12) a.fx = ux > 0 ? -1 : 1; return }
    const p = E.p;                                                                                                                 // porta: um por vez
    if (!a.pt) { if (p.dono && p.dono !== a) { p.fila.includes(a) || p.fila.push(a); a.passo = 0; return } if (!mudo && p.fila.length && p.fila[0] !== a) { p.fila.includes(a) || p.fila.push(a); a.passo = 0; return } p.dono = a; const i = p.fila.indexOf(a); i >= 0 && p.fila.splice(i, 1); a.pt = { u: 0 }; if (!mudo) ad.somPorta?.(a, p) }
    const T = a.pt; T.u += s / PORTA; const u = Math.min(1, T.u), dentro = p.dentro, f = p.frente, alto = f[1] - p.y + 3; p.alvo = u < .8 ? 1 : 0; a.ox = a.oy = 0;
    if (E.t === "entra") { a.area = "fora"; a.v = "costas"; a.passo = u < .85 ? a.vel * .7 : 0; a.x = p.x; a.y = f[1] - alto * Math.min(1, u * 1.25); a.al = u < .55 ? 1 : Math.max(0, 1 - (u - .55) / .35) }
    else { if (u < .3 && dentro) { a.al = Math.max(0, 1 - u / .2) } else { a.area = "fora"; a.v = "frente"; const w = Math.max(0, (u - .3) / .7); a.passo = a.vel * .7; a.x = p.x; a.y = f[1] - alto * (1 - w); a.al = Math.min(1, w / .35) } }
    if (T.u >= 1) { a.pt = null; p.dono = null; p.alvo = 0; if (E.t === "entra" && dentro) { a.area = dentro[0]; a.x = dentro[1]; a.y = dentro[2]; a.al = 1 } else if (E.t === "sai") { a.al = 1; a.x = f[0]; a.y = f[1] } a.i++; a.j = 0; if (!a.rt[a.i]) { const k = a.k; larga(a); chega(a, k, lug(a, k)) } } }
  /* ── estabelecimentos ── */
  R.aberto = id => { const e = D.est[id], a = R.por[e.resp]; if (!a) return !0; if (ad.missao?.(a)) return !0; const H = h(); return H >= e.abre && H < e.fecha && !(a.st === "anda" && a.k !== "casa" && a.k0 === "casa" && H < e.abre + 1) };
  R.atende = id => { const a = R.por[D.est[id].resp]; return R.aberto(id) && (!a || a.st === "fica" && a.k === a.d.posto) };                                         // aberto e com o responsável no posto (na hora do almoço não há quem atenda)
  R.recado = id => { const e = D.est[id], a = R.por[e.resp], n = a.d.papel || e.papel, hr = e.abre + "h", hE = __REL.txt(e.abre), H = h(), q = __rtTit(a.nome), N = id === "barraca" ? L3("O vendedor", "The vendor") : a.id === "ziel" ? "Ziel" : q;
    if (H >= e.abre - 1.2 && H < e.abre + 1 && a.st === "anda") return L3(`Ainda está fechado. ${N} já saiu de casa e vem vindo. Abre às ${hr}.`, `Still closed. ${N} has already left home and is on the way. Opens at ${hE}.`);
    if (H >= e.abre && H < e.fecha) return L3(`${N} deu uma saída e já volta.`, `${N} has stepped out and will be right back.`);
    const vai = a.st === "anda" && a.k === "casa", foi = vai ? "está indo" : "já foi", went = vai ? "is heading" : "has gone";
    return { ferreiro: L3(`O estabelecimento está fechado. ${N}, o ferreiro, ${foi} para casa descansar. Volte pela manhã: a forja abre às ${hr}.`, `The establishment is closed. ${N}, the blacksmith, ${went} home to rest. Come back in the morning: the forge opens at ${hE}.`),
      comerciante: L3(`A barraca está fechada. ${N} encerrou o expediente e ${foi} para casa descansar. Volte pela manhã, a partir das ${hr}.`, `The stall is closed. ${N} is done for the day and ${went} home to rest. Come back in the morning, from ${hE}.`),
      herborista: L3(`O caldeirão está apagado. ${N} ${foi} para casa descansar. Volte pela manhã: ela atende a partir das ${hr}.`, `The cauldron is out. ${N} ${went} home to rest. Come back in the morning: she is here from ${hE}.`),
      taverneiro: L3(`A taverna fecha durante a noite. ${N} ${foi} para casa descansar. Ela abre às ${hr} e fica aberta até as ${e.fecha}h.`, `The tavern is closed during the night. ${N} ${went} home to rest. It opens at ${hE} and stays open until ${__REL.txt(e.fecha)}.`),
      fazendeiro: L3(`A fazenda está fechada. ${N} já terminou as atividades de hoje e foi descansar. Volte pela manhã, a partir das ${hr}.`, `The farm is closed. ${N} has finished today's work and gone to rest. Come back in the morning, from ${hE}.`) }[n] };
  R.batida = id => { const p = R.casa[id], G = [...p.gente].filter(a => a.nome), H = h(), dorme = H >= 22 || H < 6, n = G.map(a => __rtTit(a.nome)), L = n.length > 3 ? n.slice(0, 3).join(", ") + L3(" e outros", " and others") : n.length > 1 ? n.slice(0, -1).join(", ") + L3(" e ", " and ") + n[n.length - 1] : n[0];
    return !n.length ? L3("Ninguém responde. Todos estão fora a esta hora.", "No one answers. Everyone is out at this hour.") : n.length > 1 ? (dorme ? L3(`Silêncio. ${L} estão dormindo.`, `Silence. ${L} are asleep.`) : L3(`${L} estão em casa, descansando. Melhor não incomodar.`, `${L} are at home, resting. Better not to disturb them.`)) : (dorme ? L3(`Silêncio. ${L} está dormindo.`, `Silence. ${L} is asleep.`) : L3(`${L} está em casa, descansando. Melhor não incomodar.`, `${L} is at home, resting. Better not to disturb.`)) };
  R.conversa = a => { const H = h(), ini = a.st === "anda"; return ini && a.k === "casa" ? (H > 11 && H < 14 ? L3("Hora do almoço. Já volto ao trabalho.", "Lunchtime. I'll be back at work soon.") : L3("Por hoje chega. Vou para casa descansar; amanhã cedo estou de volta.", "That's enough for today. I'm heading home to rest; I'll be back early tomorrow.")) : ini && a.k0 === "casa" ? L3("Bom dia! Estou a caminho do trabalho.", "Good morning! I'm on my way to work.") : a.k === "almoco" ? L3("Um prato quente perto do fogo. Daqui a pouco eu volto.", "A hot meal by the fire. I'll be back in a little while.") : a.k === "canteiro" ? L3("As flores precisam de água antes do sol forte. Já vou para o caldeirão.", "The flowers need water before the strong sun. I'll be at the cauldron soon.") : a.k === "horta" || a.k === "girassois" ? L3("A horta está linda hoje. Cuidado para não pisar nos canteiros!", "The garden looks lovely today. Mind the beds!") : a.k === "vacas" || a.k === "galinhas" ? L3("Estou vendo se está tudo certo com os bichos.", "Just checking the animals are all right.") : ini ? L3("Não posso parar agora, estou a caminho.", "Can't stop now, I'm on my way.") : L3("Está tudo em ordem por aqui.", "All is well around here.") };
  /* ── a cada quadro ── */
  let lz = 0; R.tick = ms => { const s = Math.min(.05, ms / 1e3), m = __REL.min(S); if (R.t0 == null || Math.abs(m - R.t0) > 12) R.arruma(); R.t0 = m; const livre = !ad.ocupado?.();
    for (const a of R.at) { if (a.fala) { a.passo = 0; ad.mostra(a, R, s); continue }
      if (a.st === "fica" || a.st === "casa") { a.passo = 0; if (a.esp > 0) a.esp -= s; else if (livre) { const k = quer(a); k !== a.k && !(ad.preso?.(a)) && parte(a, k) } }
      else if (a.st === "anda") passo(a, s);
      ad.mostra(a, R, s) }
    for (const k in R.pt) { const p = R.pt[k]; p.ab += (p.alvo - p.ab) * Math.min(1, s * 14); const ab = p.ab > .04; if (p.folha) { p.fundo.setVisible(ab); p.luz.setVisible(ab && R.escuro > .3); p.folha.setVisible(ab).setScale(1 - .76 * p.ab, 1) } else ad.porta?.(p, ab) }
    if ((lz -= ms) <= 0) { lz = 400; const H = h(); R.escuro = __REL.escuro(H); const cedo = H >= 17.6 && H < 22.3 || H >= 5 && H < 6.9; for (const k in R.pt) { const p = R.pt[k], n = [...p.gente].length, es = k in D.portas && Object.entries(D.est).some(([e, q]) => (e === k) && R.aberto(e)); p.vidros.forEach((v, i) => { const on = R.escuro > .25 && (k in D.portas ? es : cedo ? n > 0 : n > 0 && (i === 0 || p.o.sempre && i === 3)); v.s?.setVisible(on); v.g.setVisible(on && (!ad.fora || ad.fora())) }); p.escuros.forEach(v => v.setVisible(H >= 21.5 || H < 5.3)) }
      const nt = __REL.noite(H); if (nt !== R.noite) { R.noite = nt; ad.noite?.(nt, R) } ad.est?.(R) } };
  /* boneco de caminhada, comum a todas as regiões */
  R.boneco = a => { if (a.s) return a.s; const g = a.d.g, K = "rt-g-" + g; if (!g || !S.textures.exists(K)) return null; const A = S.anims, alt = a.d.alt || (a.d.kid ? 19.5 : D.alt), esc = alt / __RT_H[g]; ["lado", "costas", "frente"].forEach((v, i) => { A.exists(`${K}-${v}`) || A.create({ key: `${K}-${v}`, frames: A.generateFrameNumbers(K, { start: i * 9 + 1, end: i * 9 + 8 }), frameRate: 9, repeat: -1 }) });
    a.esc = esc; a.sh = S.add.ellipse(0, 0, alt * .5, alt * .15, 0, .28); a.s = S.add.sprite(0, 0, K, 18).setOrigin(.5, 122 / 128).setScale(esc); a.s.__rt = 1; return a.s };
  R.prof = (a, d) => { const p = a.pt && a.area === "fora" && a.rt?.[a.i]?.p; return p && p.folha ? Math.max(d, p.prof) : d };                                        // na soleira: entre o escuro da porta e a folha
  R.desenha = (a, on, prof, dy = 0) => { prof = R.prof(a, prof); const s = R.boneco(a); if (!s) return; on = on && a.al > .02; s.setVisible(on); a.sh.setVisible(on); if (!on) return; const x = a.x + (a.ox || 0), y = a.y + (a.oy || 0), K = "rt-g-" + a.d.g, q = { lado: 0, costas: 1, frente: 2 }[a.v];
    s.setPosition(Math.round(x * 4) / 4, Math.round(y * 4) / 4 + dy).setDepth(prof).setAlpha(a.al).setFlipX(a.v === "lado" && a.fx < 0); a.sh.setPosition(x, y - .5 + dy).setDepth(prof - .5).setAlpha(a.al);
    if (a.passo > 0) { const k = `${K}-${a.v}`; if (s.anims.currentAnim?.key !== k || !s.anims.isPlaying) s.play({ key: k, startFrame: a.qf || 0 }); s.anims.timeScale = a.passo / (a.d.alt || (a.d.kid ? 19.5 : D.alt)) * 8 / .95 / 9; a.qf = (s.anims.currentFrame?.index || 1) - 1; s.setScale(a.esc) }
    else { s.anims.stop(); s.setFrame(q * 9); s.setScale(a.esc, a.esc * (1 + .012 * Math.sin(S.time.now / 480 + a.vel * 9))) } };
  return R }
window.__REL = __REL;
