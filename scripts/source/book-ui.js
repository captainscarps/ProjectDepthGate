/* ── Menus em livro (kit "Pixel Journal – Book UI Kit", Antahonist) ─────────────────────────────────────────────
   As janelas do jogo (inventário e abas, habilidades, diário, relíquias, lojas…) passam a ser um livro de couro
   aberto, com páginas de papel, em vez do painel escuro:
   - __winSkin desenha o livro (janela larga = duas páginas com lombada; estreita = uma página com moldura de couro)
     do tamanho exato da janela, montado em 9 fatias a partir de book_spread.png.
   - tudo que está dentro da janela é "passado para o papel": textos claros viram tinta marrom, dourados viram
     carmim, fundos escuros viram papel envelhecido, bordas viram traço marrom (cores trocadas na hora em que são
     desenhadas, então vale para o que cada aba redesenha depois).
   - inventário: o livro abre com a animação do kit, cada troca de aba vira a página, a aba ativa ganha a fita
     vermelha e o conteúdo é arrumado para não cair na lombada.                                                     */
const __BKP = "pixel-art/book/";   // o carregador da cena de abertura já começa em assets/
/* retrato de quem pediu cada missão do diário */
const __QGIVER_IMG = {
  "qp-velha": "pixel-art/npc/velha-face.png", "qp-paje": "pixel-art/npc/paje-p-calm.png", "qp-bispo": "pixel-art/npc/bispo-p-calm.png",
  "qp-guardia": "pixel-art/story/guardia-p-calm.png", "qp-menino": "pixel-art/npc/menino-p-calm.png", "qp-alline": "pixel-art/npc/alline-p-calm.png",
  "qp-ferreiro": "pixel-art/npc/ferreiro-p-calm.png", "qp-carcereiro": "pixel-art/npc/carcereiro-p-calm.png", "qp-farias": "pixel-art/npc/farias-p-calm.png", "qp-h-archer": "pixel-art/heroes-p/archer-p-calm.png", "qp-h-berserker": "pixel-art/heroes-p/berserker-p-calm.png",
};
function __qGiver(q, G) {
  const L = (p, e) => __L3(p, e, p);
  const M = {
    bruxa: ["qp-guardia", L("A Guardiã", "The Guardian")], cerbero: ["qp-guardia", L("A Guardiã", "The Guardian")], paje: ["qp-paje", L("O Pajé", "The Shaman Elder")],
    bispo: ["qp-bispo", L("O Bispo", "The Bishop")], lamina: ["qp-guardia", L("A Guardiã", "The Guardian")],
    crianca: ["qp-menino", L("O menino perdido", "The lost boy")], gatos: ["qp-alline", "Alline"],
    aprendiz: ["qp-ferreiro", L("O Ferreiro", "The Blacksmith")], carcereiro: ["qp-carcereiro", L("Durgan, o carcereiro", "Durgan, the jailer")], espada: ["qp-farias", L("Farias, o taverneiro", "Farias, the innkeeper")],
  };
  if (q?.id === "irmaos") {
    let b = null;
    try { b = __QBRO[__Q.cls(G)]; } catch (e) {}
    return b ? ["qp-h-" + b.toLowerCase(), L("Seu irmão", "Your brother")] : null;
  }
  return M[q?.id] || null;
}
/* moldura com o retrato + "Pedida por" na página da direita do diário; devolve a altura usada */
function __qGiverDraw(S, add, x, y, q, G) {
  const g = __qGiver(q, G);
  if (!g || !S.textures.exists(g[0])) return null;
  const fr = add(S.add.image(x + 30, y + 30, "bk-slot_36").setDisplaySize(60, 60));
  const im = add(S.add.image(x + 30, y + 30, g[0]).setDisplaySize(52, 52));
  const lb = add(S.add.text(x + 68, y + 14, __L3("PEDIDA POR", "GIVEN BY", "PEDIDA POR"), { fontFamily: "PixelifySans, Georgia, serif", fontSize: "8px", color: "#8a7356" }));
  const nm = add(S.add.text(x + 68, y + 26, g[1], { fontFamily: "PixelifySans, Georgia, serif", fontSize: "11px", color: "#3b2416" }));
  return [fr, im, lb, nm];
}
const __BK_PARTS = ["book_spread", "panel_paper", "panel_paper_ornate", "panel_leather", "panel_inset", "banner_title",
  "divider", "close_button_normal", "close_button_hover", "slot_36", "slot_36_selected", "slot_36_locked",
  "button_leather_normal", "button_leather_hover", "button_red_normal", "button_green_normal", "ribbon_bookmark_red",
  "wax_seal", "checkbox_on", "checkbox_off", "list_row_selected", "list_row_normal", "bar_frame", "bar_fill_gold", "bar_fill_red", "corner_ornament_tl", "corner_ornament_tr", "corner_ornament_bl", "corner_ornament_br", "tooltip", "page_curl"];
(function () {
  const P0 = bo.prototype.preload;
  bo.prototype.preload = function () {
    P0.call(this);
    const L = this.load;
    for (const n of __BK_PARTS) L.image("bk-" + n, __BKP + n + ".png");
    L.spritesheet("bk-open", __BKP + "open_sheet.png", { frameWidth: 492, frameHeight: 336 });
    for (const d of ["forward", "backward"]) for (const l of ["page", "shadow"])
      L.spritesheet(`bk-flip-${d[0]}-${l}`, __BKP + `flip_${d}_fast_${l}.png`, { frameWidth: 492, frameHeight: 336 });
    for (const [k, f] of Object.entries(__QGIVER_IMG)) this.textures.exists(k) || L.image(k, f);
  };
})();
try { document.fonts?.load?.('10px "PixelifySans"'); } catch (e) {}
function __bkOk(S) { return S.textures.exists("bk-book_spread"); }

/* 9 fatias com o miolo e as bordas repetidos (o grão do papel se repete em vez de esticar) */
function __bk9(g, src, sx, sy, sw, sh, m, dx, dy, dw, dh) {
  const [L, T, R, B] = m, cw = sw - L - R, ch = sh - T - B, dcw = dw - L - R, dch = dh - T - B;
  const tile = (x0, y0, w0, h0, X, Y, W, H) => {
    for (let y = 0; y < H; y += h0) for (let x = 0; x < W; x += w0) {
      const ww = Math.min(w0, W - x), hh = Math.min(h0, H - y);
      g.drawImage(src, x0, y0, ww, hh, X + x, Y + y, ww, hh);
    }
  };
  g.drawImage(src, sx, sy, L, T, dx, dy, L, T);
  g.drawImage(src, sx + sw - R, sy, R, T, dx + dw - R, dy, R, T);
  g.drawImage(src, sx, sy + sh - B, L, B, dx, dy + dh - B, L, B);
  g.drawImage(src, sx + sw - R, sy + sh - B, R, B, dx + dw - R, dy + dh - B, R, B);
  tile(sx + L, sy, cw, T, dx + L, dy, dcw, T);
  tile(sx + L, sy + sh - B, cw, B, dx + L, dy + dh - B, dcw, B);
  tile(sx, sy + T, L, ch, dx, dy + T, L, dch);
  tile(sx + sw - R, sy + T, R, ch, dx + dw - R, dy + T, R, dch);
  tile(sx + L, sy + T, cw, ch, dx + L, dy + T, dcw, dch);
}
/* livro aberto de w×h (duas páginas) ou uma página só */
function __bkTex(S, w, h, single) {
  w = Math.round(w); h = Math.round(h);
  const key = `bk-${single ? "page" : "book"}-${w}x${h}`;
  if (S.textures.exists(key)) return key;
  const t = S.textures.createCanvas(key, w, h), g = t.getContext();
  g.imageSmoothingEnabled = !1;
  const src = S.textures.get("bk-book_spread").getSourceImage();
  if (single) {
    const lea = S.textures.get("bk-panel_leather").getSourceImage(), pap = S.textures.get("bk-panel_paper_ornate").getSourceImage();
    __bk9(g, lea, 0, 0, 48, 48, [7, 7, 7, 7], 0, 0, w, h);
    __bk9(g, pap, 0, 0, 48, 48, [9, 9, 9, 9], 6, 6, w - 12, h - 12);
  } else {
    const hw = Math.floor(w / 2);
    __bk9(g, src, 0, 0, 210, 264, [14, 14, 14, 18], 0, 0, hw, h);
    __bk9(g, src, 210, 0, 210, 264, [14, 14, 14, 18], hw, 0, w - hw, h);
  }
  t.refresh();
  t.setFilter(j.Textures.FilterMode.NEAREST);
  return key;
}

/* ── troca de cores: tema escuro → papel ── */
const __bkHSL = c => {
  const r = (c >> 16 & 255) / 255, g = (c >> 8 & 255) / 255, b = (c & 255) / 255, mx = Math.max(r, g, b), mn = Math.min(r, g, b);
  const L = (mx + mn) / 2, d = mx - mn, S = d ? d / (1 - Math.abs(2 * L - 1)) : 0;
  let H = 0;
  if (d) H = mx === r ? ((g - b) / d + 6) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4;
  return [H * 60, S, L];
};
const __bkDark = (c, k) => ((c >> 16 & 255) * k << 16) | ((c >> 8 & 255) * k << 8) | ((c & 255) * k);
const __bkGold = (H, S) => S > .35 && H >= 28 && H <= 62;
const __bkFromHSL = (H, S, L) => {
  const C = (1 - Math.abs(2 * L - 1)) * S, X = C * (1 - Math.abs((H / 60) % 2 - 1)), m = L - C / 2;
  const [r, g, b] = H < 60 ? [C, X, 0] : H < 120 ? [X, C, 0] : H < 180 ? [0, C, X] : H < 240 ? [0, X, C] : H < 300 ? [X, 0, C] : [C, 0, X];
  return (Math.round((r + m) * 255) << 16) | (Math.round((g + m) * 255) << 8) | Math.round((b + m) * 255);
};
function __bkFill(c, a) {
  const [H, S, L] = __bkHSL(c);
  if (L < .3 && L >= .1 && S >= .4 && (__bkGold(H, S) || H < 28 || (H > 80 && H < 170))) return [__bkFromHSL(H, Math.min(__bkGold(H, S) || H < 28 ? .5 : .22, S), .72), a * .8];   // destaque escuro colorido → tinta clara da mesma cor
  if (L < .16) return [0xc3a06c, a * .42];                 // fundo/escaninho escuro → papel mais escuro
  if (L < .42 && S < .4) return [0xae8a5a, a * .55];
  if (__bkGold(H, S)) return [0xb8862f, a];                // destaque dourado → ouro velho
  return [c, a];
}
function __bkLine(c, a) {
  const [H, S, L] = __bkHSL(c);
  if (__bkGold(H, S)) return [0x9a6a1c, a];
  if (S < .35) return [0x7a5634, Math.max(a, .55)];
  return [__bkDark(c, .7), a];
}
const __bkHex = c => "#" + (c >>> 0).toString(16).padStart(6, "0").slice(-6);
function __bkCssToInt(s) {
  if (typeof s !== "string") return null;
  const m = s.trim().match(/^#([0-9a-f]{3}|[0-9a-f]{6})$/i);
  if (!m) return null;
  const h = m[1].length === 3 ? m[1].split("").map(x => x + x).join("") : m[1];
  return parseInt(h, 16);
}
function __bkText(css) {
  const c = __bkCssToInt(css);
  if (c == null) return css;
  const [H, S, L] = __bkHSL(c);
  if (S < .25 || L > .78) return L > .62 ? "#3b2416" : L > .38 ? "#6b4a2e" : "#4a3020";   // claro/creme → tinta
  if (__bkGold(H, S)) return L > .45 ? "#8b1d16" : "#7a4a10";
  return __bkHex(__bkDark(c, L > .5 ? .55 : .8));
}
/* Graphics: comandos já gravados também trocam de cor */
let __BKCMD = null;
function __bkCmds(S) {
  if (__BKCMD) return __BKCMD;
  const g = S.add.graphics(), b = g.commandBuffer, code = f => { b.length = 0; f(); return b[0]; }, M = {};
  const add = (f, n) => { const k = code(f); k != null && (M[k] = n); };
  add(() => g.fillStyle(1, 1), "F"); add(() => g.lineStyle(1, 1, 1), "L"); add(() => g.fillGradientStyle(1, 1, 1, 1, 1), "G");
  const n = {}, cnt = (f, k) => { b.length = 0; f(); n[b[0]] = b.length - 1; };
  cnt(() => g.fillStyle(1, 1)); cnt(() => g.lineStyle(1, 1, 1)); cnt(() => g.fillGradientStyle(1, 1, 1, 1, 1));
  cnt(() => g.beginPath()); cnt(() => g.closePath()); cnt(() => g.fillPath()); cnt(() => g.strokePath());
  cnt(() => g.fillRect(0, 0, 1, 1)); cnt(() => g.moveTo(0, 0)); cnt(() => g.lineTo(1, 1));
  cnt(() => g.fillTriangle(0, 0, 1, 0, 0, 1)); cnt(() => g.strokeTriangle(0, 0, 1, 0, 0, 1));
  cnt(() => g.arc(0, 0, 1, 0, 1)); cnt(() => g.save()); cnt(() => g.restore());
  cnt(() => g.translateCanvas(1, 1)); cnt(() => g.scaleCanvas(1, 1)); cnt(() => g.rotateCanvas(1));
  g.destroy();
  return (__BKCMD = { M, n });
}
function __bkRecolorBuf(S, o) {
  const C = __bkCmds(S), b = o.commandBuffer;
  if (!b) return;
  for (let i = 0; i < b.length;) {
    const k = b[i], t = C.M[k], n = C.n[k];
    if (n == null) return;                       // comando desconhecido: para (não arrisca desalinhar)
    if (t === "F") { const m = __bkFill(b[i + 1], b[i + 2]); b[i + 1] = m[0]; b[i + 2] = m[1]; }
    else if (t === "L") { const m = __bkLine(b[i + 2], b[i + 3]); b[i + 2] = m[0]; b[i + 3] = m[1]; }
    else if (t === "G") { for (let q = 1; q <= 4; q++) b[i + q] = __bkFill(b[i + q], 1)[0]; }
    i += n + 1;
  }
}
(function () {
  const GP = j.GameObjects.Graphics.prototype, f0 = GP.fillStyle, l0 = GP.lineStyle, g0 = GP.fillGradientStyle;
  GP.fillStyle = function (c, a = 1) { if (this.__paper && !this.__bkRaw) { const m = __bkFill(c, a); return f0.call(this, m[0], m[1]); } return f0.call(this, c, a); };
  GP.lineStyle = function (w, c, a = 1) { if (this.__paper && !this.__bkRaw) { const m = __bkLine(c, a); return l0.call(this, w, m[0], m[1]); } return l0.call(this, w, c, a); };
  GP.fillGradientStyle = function (a, b, c, d, al, ...r) {
    if (this.__paper) { const F = x => __bkFill(x, 1)[0]; return g0.call(this, F(a), F(b), F(c), F(d), al, ...r); }
    return g0.call(this, a, b, c, d, al, ...r);
  };
  const TP = j.GameObjects.Text.prototype, c0 = TP.setColor, st0 = TP.setStroke, sh0 = TP.setShadow, bg0 = TP.setBackgroundColor;
  TP.setColor = function (c) { return c0.call(this, this.__paper && !this.__bkBtn ? __bkText(c) : c); };
  TP.setStroke = function (c, w) { return this.__paper ? st0.call(this, "#000000", 0) : st0.call(this, c, w); };
  TP.setShadow = function (...a) { return this.__paper ? this : sh0.apply(this, a); };
  TP.setBackgroundColor = function (c) { return bg0.call(this, this.__paper && c ? "#6e3b22" : c); };
})();
function __bkPaperize(S, o, root) {
  if (!o || o.__noPaper) return;
  if (o.type === "Container") { for (const c of o.list) __bkPaperize(S, c, root); return; }
  if (o.__paper) return;
  o.__paper = 1;
  if (o.type === "Graphics") __bkRecolorBuf(S, o);
  else if (o.type === "Text") {
    const st = o.style;
    if (st.backgroundColor) {             // botão de texto: couro com letra clara
      o.__bkBtn = 1;
      o.setBackgroundColor("#6e3b22");
      o.setColor("#f6e7c8");
    } else o.setColor(st.color);
    st.strokeThickness && o.setStroke("#000", 0);
    try { st.shadowBlur || st.shadowOffsetX ? (o.style.setShadow(0, 0, "#000", 0, !1, !1), o.updateText()) : 0; } catch (e) {}
  } else if ((o.type === "Rectangle" || o.type === "Arc") && o.isFilled && o.width < _ * .9) {
    const m = __bkFill(o.fillColor, o.fillAlpha);
    o.setFillStyle(m[0], m[1]);
    o.isStroked && o.setStrokeStyle(o.lineWidth, __bkLine(o.strokeColor, o.strokeAlpha)[0], o.strokeAlpha);
  }
}
/* raízes com livro: a cada quadro passa para o papel o que apareceu de novo (barato: quem já foi marcado é pulado) */
function __bkTrack(S, root) {
  (S.__bkRoots ||= new Set()).add(root);
  if (S.__bkHook) return;
  S.__bkHook = 1;
  /* p216.122: o ouvinte de "update" não saía no shutdown — ao voltar à mesma cena (Refúgio de novo) ele rodava com
     a lista apagada e dava erro TODO quadro ("S.__bkRoots is not iterable"); o erro interrompia a atualização da
     cena e o Refúgio ficava parado (escurecido/congelado). Agora sai junto e é protegido. */
  const up = () => { const R = S.__bkRoots; if (!R) return; for (const r of R) { try { if (r.active && r.visible) __bkPaperize(S, r, r) } catch (e) {} } };
  S.events.on("update", up);
  S.events.once("shutdown", () => { S.events.off("update", up); S.__bkRoots = null; S.__bkHook = 0; });
}

/* __winSkin: o livro no lugar do painel escuro */
__winSkin = function (S, root, x, y, w, h, idx = 1) {
  if (!__bkOk(S)) return !1;
  const single = w < 560 || h > w * 1.05, pad = single ? 6 : 8;   // duas páginas só nas janelas feitas em duas colunas
  const key = __bkTex(S, w + pad * 2, h + pad * 2, single);
  const img = S.add.image(x - pad, y - pad, key).setOrigin(0);
  img.__noPaper = 1;
  root.addAt(img, idx);
  root.__bk = { x: x - pad, y: y - pad, w: w + pad * 2, h: h + pad * 2, single, img };
  __bkTrack(S, root);
  return !0;
};

/* ── animações do livro ── */
function __bkAnims(S) {
  const A = S.anims;
  if (A.exists("bk-open")) return;
  A.create({ key: "bk-open", frames: A.generateFrameNumbers("bk-open", { start: 2, end: 15 }), frameRate: 26 });
  for (const d of ["f", "b"]) for (const l of ["page", "shadow"])
    A.create({ key: `bk-flip-${d}-${l}`, frames: A.generateFrameNumbers(`bk-flip-${d}-${l}`), frameRate: 22 });
}
/* toca os quadros contando o tempo com o atraso de cada quadro limitado: um tranco (montar a janela na primeira
   vez) não pula a animação inteira */
function __bkPlay(S, spr, from, to, ms, done) {
  let t = 0, f = from;
  spr.setFrame(f);
  const U = (_, dt) => {
    if (!spr.active) { S.events.off("update", U); return; }
    t += Math.min(dt, 120);   // tempo real: em aparelho lento (poucos quadros por segundo) a animação não se arrasta
    while (t >= ms && f < to) { t -= ms; spr.setFrame(++f); }
    if (f >= to && t >= ms) { S.events.off("update", U); done?.(); }
  };
  S.events.on("update", U);
}
/* sprite do kit encaixado no livro desenhado (o quadro tem 36 px de margem e o livro 420×264 dentro) */
function __bkFit(S, spr, B, depth) {
  const sx = B.w / 420, sy = B.h / 264;
  spr.setOrigin(0).setScale(sx, sy).setPosition(B.x - 36 * sx, B.y - 36 * sy).setDepth(depth);
  spr.texture.setFilter(j.Textures.FilterMode.NEAREST);
  return spr;
}
function __bkOpenAnim(S, root, done) {
  const B = root.__bk;
  if (!B) { done?.(); return; }
  __bkAnims(S);
  const ox = root.x, oy = root.y, s = __bkFit(S, S.add.sprite(0, 0, "bk-open", 2), { ...B, x: B.x + ox, y: B.y + oy }, (root.depth || 0) + 1);
  root.setAlpha(0);
  let fin = !1;
  const end = () => {
    if (fin) return; fin = !0;
    s.active && s.destroy();
    root.scene && S.tweens.add({ targets: root, alpha: 1, duration: 120 });
    done?.();
  };
  __bkPlay(S, s, 2, 15, 38, end);
  // rede de segurança: a página aparece mesmo se a animação travar (aba em segundo plano, quadro perdido)
  setTimeout(() => { if (!fin && root.scene && root.visible) end(); }, 1200);
}
function __bkFlip(S, root, fwd) {
  const B = root.__bk;
  if (!B || B.single || !root.scene || !root.visible) return;   // p216.175: livro já fechado/destruído não vira página
  __bkAnims(S);
  const d = fwd ? "f" : "b", BB = { ...B, x: B.x + root.x, y: B.y + root.y }, dep = (root.depth || 0) + 2;
  const sh = __bkFit(S, S.add.sprite(0, 0, `bk-flip-${d}-shadow`, 0), BB, dep), pg = __bkFit(S, S.add.sprite(0, 0, `bk-flip-${d}-page`, 0), BB, dep + .1);
  const last = Math.max(0, (S.textures.get(`bk-flip-${d}-page`)?.frameTotal ?? 8) - 2);   // p216.122: a folha tem 7 quadros (0–6); pedir o 7 enchia o console de avisos
  __bkPlay(S, sh, 0, last, 42);
  __bkPlay(S, pg, 0, last, 42, () => { sh.destroy(); pg.destroy(); });
}

/* ── inventário (abas) ── */
(function () {
  const show0 = Cd.prototype.show;
  Cd.prototype.show = function () {
    const was = this.open;
    show0.apply(this, arguments);
    if (!was && this.root?.__bk) {
      this.__tw?.stop?.();                 // a entrada antiga (sobe e aparece) dá lugar ao livro abrindo
      this.root.setY(0);
      __bkDiaryTab(this, !1);             // o diário refaz a lista a cada abertura (missões mudam)
      __bkTabs(this);
      __bkGrid(this);
      __bkOpenAnim(this.ui, this.root);
    }
  };
  const ref0 = Cd.prototype.refresh;
  Cd.prototype.refresh = function () {
    const r = ref0.apply(this, arguments);
    this.root?.__bk && __bkGrid(this);
    return r;
  };
  const tab0 = __invTab;
  __invTab = function (C, k) {
    const prev = C.__tab, open = C.open && C.root?.visible && C.root.alpha > .9;
    tab0(C, k);
    if (C.root?.__bk) {
      __bkTabs(C);
      __bkSpine(C);
      if (open && prev != null && prev !== C.__tab) __bkFlip(C.ui, C.root, C.__tab > prev || (prev === C.__tabT.length - 1 && C.__tab === 0));
    }
  };
})();
/* ficha do item no livro: um cartão de pergaminho opaco na página do lado oposto ao que foi tocado — item do
   inventário (página da direita) abre a ficha na página da esquerda, item vestido (esquerda) abre na da direita.
   Assim a ficha nunca cobre a grade nem os espaços que a pessoa está percorrendo, e dá para ler tudo. */
{
  const T2 = __invTip;
  __invTip = function (C) {
    const B = C.root?.__bk;
    if (!B || B.single) return T2.apply(this, arguments);
    const half = B.w / 2, botLim = B.y + B.h - 18, top = C.selected?.source === "equip" && C.invTitle ? Math.round(C.invTitle.y + C.invTitle.height + 2) : B.y + 40;
    C.__tipLim = botLim;               // a página toda é da ficha: só passa para duas colunas se não couber mesmo
    const r = T2.apply(this, arguments);
    try {
      const g = C.__tipG, parts = [C.tipName, C.tipMeta, C.tipLock, C.tipStats, C.tipDesc, C.tipSet, C.cmpTitle, C.cmpText].filter(o => o && o.visible && o.text);
      if (!g || !parts.length || !C.selectedItem()) return r;
      const onLeft = C.selected?.source !== "equip";
      const px0 = onLeft ? B.x + 18 : B.x + half + 14, px1 = onLeft ? B.x + half - 14 : B.x + B.w - 18;
      let x0 = Math.min(...parts.map(o => o.x)), x1 = Math.max(...parts.map(o => o.x + o.width)), y0 = Math.min(...parts.map(o => o.y)), y1 = Math.max(...parts.map(o => o.y + o.height));
      const w = Math.min(px1 - px0, Math.max(200, x1 - x0 + 24)), h = y1 - y0 + 18;
      const bx = Math.round(px0 + (px1 - px0 - w) / 2), by = Math.round(Math.max(top, Math.min(top + 6, botLim - h)));
      const dx = bx + 12 - x0, dy = by + 9 - y0;
      for (const o of parts) o.setPosition(Math.round(o.x + dx), Math.round(o.y + dy));
      g.__bkRaw = 1;
      g.clear()
        .fillStyle(0x3b2416, .22).fillRoundedRect(bx + 3, by + 4, w, h, 5)
        .fillStyle(0xf6e9c8, 1).fillRoundedRect(bx, by, w, h, 5)
        .lineStyle(2, 0x6e4a2a, 1).strokeRoundedRect(bx + 1, by + 1, w - 2, h - 2, 5)
        .lineStyle(1, 0xb8862f, .7).strokeRoundedRect(bx + 4, by + 4, w - 8, h - 8, 3);
      g.__bkRaw = 0;
      C.root.bringToTop(g);
      for (const o of parts) C.root.bringToTop(o);
      for (const b of [C.actionBtn, C.dropBtn, C.forgeBtn, C.closeBtn, C.closeBtn?.__bkX]) b && C.root.bringToTop(b);
    } catch (e) {}
    return r;
  };
}
/* setas no inventário: os espaços vestidos ficam em duas colunas (elmo, armadura, botas, acessório 2 | arma, escudo,
   acessório 1) e a grade fica à direita delas — as setas andam pelo que se vê, não pela ordem antiga dos espaços */
{
  const COLS = [["helmet", "armor", "boots", "accessory2"], ["weapon", "offhand", "accessory1"]];
  const hk0 = Cd.prototype.handleKey;
  Cd.prototype.handleKey = function (k) {
    try {
      if (this.open && this.__bkDia && (k === "ArrowUp" || k === "ArrowDown" || k === "w" || k === "s")) {
        this.__bkDia.pick((this.__bkDia.cur < 0 ? 0 : this.__bkDia.cur) + (k === "ArrowUp" || k === "w" ? -1 : 1), !0, 1);
        return !0;
      }
      const arrows = { ArrowUp: [0, -1], ArrowDown: [0, 1], ArrowLeft: [-1, 0], ArrowRight: [1, 0] };
      const v = arrows[k];
      if (!v || !this.open || !this.__sk || (this.__logicalTab ?? this.__tab ?? 0) !== 0 || typeof __EQPOS === "undefined") return hk0.apply(this, arguments);
      const inv = this.gs().inventory, per = 5, rows = Math.ceil(inv.capacity / per), f = this.focus ?? (this.focus = this.firstFocus());
      if (f.area === "inv") {
        const c = f.index % per, r = Math.floor(f.index / per);
        if (!(v[0] < 0 && c === 0)) return hk0.apply(this, arguments);
        const col = COLS[1];
        this.focus = { area: "equip", index: se.indexOf(col[Math.min(r, col.length - 1)]) };
        this.refresh();
        return !0;
      }
      const name = se[f.index], ci = COLS[0].includes(name) ? 0 : 1, ri = Math.max(0, COLS[ci].indexOf(name));
      if (v[1]) {
        const col = COLS[ci];
        this.focus = { area: "equip", index: se.indexOf(col[(ri + v[1] + col.length) % col.length]) };
      } else if (v[0] > 0 && ci === 1) {
        this.focus = { area: "inv", index: Math.min(ri, rows - 1) * per };
      } else if (v[0] > 0 || (v[0] < 0 && ci === 1)) {
        const col = COLS[1 - ci];
        this.focus = { area: "equip", index: se.indexOf(col[Math.min(ri, col.length - 1)]) };
      }
      this.refresh();
      return !0;
    } catch (e) { return hk0.apply(this, arguments); }
  };
}
/* aba de poções no livro: os dois espaços de poção na página da esquerda (um embaixo do outro) e a bolsa da
   herborista na página da direita — nada mais cruza a dobra do meio */
if (typeof __potDraw === "function") {
  const PD0 = __potDraw;
  __potDraw = function (C) {
    const r = PD0.apply(this, arguments);
    try {
      const B = C.root?.__bk;
      if (!B || B.single || !C.__potC?.visible) return r;
      const mid = B.x + B.w / 2, LX = B.x + 24, LW = mid - 18 - LX, RX = mid + 18, RW = B.x + B.w - 24 - RX;
      const g = C.__potG, top = B.y + 44, S = C.gs(), H = __hbGet(S), k2 = H.s || "p";
      g.clear();
      const cards = [[C.__potS1, top, 14174826], [C.__potS2, top + 96, 16765514]];
      for (const [o, y, col] of cards) {
        g.fillStyle(1182736, .94).fillRoundedRect(LX, y, LW, 84, 6).lineStyle(1.5, col, .85).strokeRoundedRect(LX + .5, y + .5, LW - 1, 83, 6);
        o.ic.setPosition(LX + 36, y + 42); o.tt.setPosition(LX + 72, y + 9); o.nm.setPosition(LX + 72, y + 28); o.ct.setPosition(LX + 72, y + 46); o.ky.setPosition(LX + 72, y + 62);
        o.tt.setWordWrapWidth?.(LW - 80); o.nm.setWordWrapWidth?.(LW - 80);
      }
      C.__potH.setPosition(RX, top).setWordWrapWidth(RW).setFontSize("10px");
      const y0 = top + C.__potH.height + 10, RH = 42;
      C.__potR.forEach((o, n) => {
        const y = y0 + n * (RH + 4), on = n === C.__pSel;
        g.fillStyle(on ? 3813406 : 2366992, on ? .95 : .7).fillRoundedRect(RX, y, RW, RH, 5);
        on && g.lineStyle(1.5, 16765514, .9).strokeRoundedRect(RX + .5, y + .5, RW - 1, RH - 1, 5);
        o.ic.setPosition(RX + 18, y + RH / 2);
        o.nm.setPosition(RX + 36, y + 4).setFontSize("9px");
        o.ds.setPosition(RX + 36, y + 17).setWordWrapWidth(RW - 44).setFontSize("8px");
        o.ct.setPosition(RX + RW - 6, y + 4).setFontSize("9px");
        // p216.303: "◆ no slot 2" vai para o canto de baixo, embaixo do "na bolsa" — ao lado ele batia no nome comprido
        o.eq.setFontSize("8px").setOrigin(1, 0).setPosition(RX + RW - 6, y + RH - 14);
        o.ds.setWordWrapWidth(RW - 44 - (o.eq.text ? o.eq.width + 10 : 0));
        const z = C.__potC.list.find((q) => q.type === "Zone" && q.__potN === n) || (() => { const zs = C.__potC.list.filter((q) => q.type === "Zone"); zs[n] && (zs[n].__potN = n); return zs[n] })();
        z && (z.setPosition(RX, y), z.setSize(RW, RH), z.input?.hitArea?.setTo?.(0, 0, RW, RH));
        // nome comprido não pode passar por baixo do "na bolsa"
        const room = RW - 44 - o.ct.width - 8;
        o.nm.width > room && o.nm.setFontSize("8px"); o.nm.width > room && o.nm.setFontSize("7px");
      });
      C.__potT.setPosition(RX + RW / 2, B.y + B.h - 22).setOrigin(.5, 1).setWordWrapWidth(RW).setAlign("center");
    } catch (e) {}
    return r;
  };
}
/* abas: a ativa ganha a fita vermelha do kit; as outras ficam como tinta */
function __bkTabs(C) {
  const S = C.ui, T = C.__tabT;
  if (!T) return;
  C.__tabG?.clear();
  C.__bkRib ||= (() => { const r = S.add.nineslice(0, 0, "bk-banner_title", undefined, 80, 17, 11, 11, 4, 6).setOrigin(.5); r.__noPaper = 1; C.root.add(r); return r; })();
  T.forEach((o, n) => {
    o.__bkBtn = n === C.__tab ? 1 : 0;
    o.setColor(n === C.__tab ? "#ffffff" : "#5a3a22");   // p216.168: ativa em branco, com contorno escuro (contraste na fita vermelha)
    o.setFontFamily?.("PixelifySans, Georgia, serif");
    n === C.__tab ? o.setStroke?.("#3a0c08", 3) : o.setStroke?.("#000000", 0);
  });
  __bkClose(S, C.root, C.closeBtn);
  __bkTabLayout(C);
  const t = T[C.__tab];
  if (t) {
    /* a fita não pode passar do meio do espaço até a aba vizinha (senão cobre o nome dela) */
    /* p216.168: a fita tem pontas inclinadas de 11 px de cada lado: o nome precisa caber entre elas */
    const pad = Math.max(13, Math.min(17, Math.floor((C.__bkGap ?? 34) / 2) - 1));
    C.__bkRib.setVisible(!0).setSize(t.width + pad * 2, 20).setPosition(t.x + t.width / 2, t.y + 1);
    C.root.bringToTop(C.__bkRib);
    C.root.bringToTop(t);
  }
}
/* a aba de Crônicas saiu: no lugar dela (campanha) fica o Diário de missões. As abas se dividem entre as duas
   páginas, centradas em cada uma, longe da dobra do meio (e do selo de fechar) — nada de nome cortado pela lombada */
const __bkEndless = C => C.ui?.game?.registry?.get("mode") === "endless" || !!C.gs?.()?.level?.endless;
function __bkTabLayout(C) {
  const B = C.root.__bk, T = C.__tabT;
  if (!B || B.single || !T?.length) return;
  if (!__bkEndless(C) && T[3] && !T[3].__bkDia) { T[3].__bkDia = 1; T[3].setText(__L3("DIÁRIO", "JOURNAL", "DIARIO")); }
  const mid = B.x + B.w / 2, nL = Math.ceil(T.length / 2);
  /* entre duas abas precisa sobrar espaço para a fita da aba ativa; se os nomes (inglês/espanhol) não couberem,
     a fonte das abas diminui um ponto por vez — a mesma nas duas páginas, para não ficarem desiguais */
  const MIN_GAP = 30, L = T.slice(0, nL), R = T.slice(nL), xL = [B.x + 16, mid - 20], xR = [mid + 20, B.x + B.w - 46];
  const wid = arr => arr.reduce((a, o) => a + o.width, 0);
  const fits = (arr, [x0, x1]) => wid(arr) + MIN_GAP * Math.max(0, arr.length - 1) <= x1 - x0;
  for (const o of T) { o.__bkFs ??= parseFloat(o.style?.fontSize) || 10; o.setFontSize(o.__bkFs); }
  for (let k = 0; k < 4 && !(fits(L, xL) && fits(R, xR)); k++)
    for (const o of T) o.setFontSize(Math.max(7, (parseFloat(o.style.fontSize) || o.__bkFs) - 1));
  const place = (arr, [x0, x1]) => {
    const free = x1 - x0 - wid(arr);
    let gap = free / (arr.length + 1);
    if (gap < MIN_GAP) gap = Math.min(MIN_GAP, free / Math.max(1, arr.length - 1));
    gap = Math.max(8, Math.min(30, gap));
    let x = x0 + (x1 - x0 - wid(arr) - gap * (arr.length - 1)) / 2;
    for (const o of arr) { o.setX(Math.round(x)); x += o.width + gap; }
    return gap;
  };
  C.__bkGap = Math.min(place(L, xL), place(R, xR));
}
/* Diário dentro do livro: lista à esquerda (marcada quando concluída), a missão escolhida à direita */
function __bkDiaryTab(C, on) {
  const D = C.__bkDia;
  if (!on) { if (D) for (const o of D.objs) o.destroy(); C.__bkDia = null; return; }
  if (D) return;
  const B = C.root.__bk, S = C.ui, G = S.scene.get("Game");
  if (!B || B.single) return;
  const PX = "PixelifySans, Georgia, serif", SER = "Georgia, 'Times New Roman', serif", objs = [];
  const add = o => { o.__noPaper = 1; C.root.add(o); objs.push(o); return o; };
  let rows = [];
  try { rows = __QLIST.map(q => [q, q.st(G)]).filter(([, st]) => st).sort((a, b) => (a[1][0] === "done") - (b[1][0] === "done")); } catch (e) {}
  const mid = B.x + B.w / 2, lx = B.x + 26, lw = mid - lx - 22, rx = mid + 22, rw = B.x + B.w - 26 - rx, top = B.y + 44;
  const nDone = rows.filter(r => r[1][0] === "done").length;
  add(S.add.text(lx, top, __L3(`Ativas: ${rows.length - nDone}    Concluídas: ${nDone}`, `Active: ${rows.length - nDone}    Done: ${nDone}`, `Activas: ${rows.length - nDone}    Hechas: ${nDone}`), { fontFamily: PX, fontSize: "9px", color: "#5a3a22" }));
  const sel = add(S.add.nineslice(0, 0, "bk-list_row_selected", undefined, lw + 8, 20, 3, 3, 3, 3).setOrigin(0, .5).setVisible(!1));
  const RH = 21, ry0 = top + 26, maxRows = Math.max(1, Math.floor((B.y + B.h - 30 - ry0) / RH));
  const items = rows.slice(0, maxRows).map(([q, [st]], k) => {
    const y = ry0 + k * RH, done = st === "done";
    add(S.add.image(lx + 8, y, done ? "bk-checkbox_on" : "bk-checkbox_off"));
    const t = add(S.add.text(lx + 20, y, q.title, { fontFamily: PX, fontSize: "10px", color: done ? "#8a7356" : "#3b2416" }).setOrigin(0, .5));
    if (t.width > lw - 22) t.setFontSize("9px");
    const z = add(S.add.zone(lx - 4, y - 10, lw + 8, 20).setOrigin(0).setInteractive({ useHandCursor: !0 }));
    z.on("pointerdown", () => pick(k, !0, 1));
    return { y };
  });
  if (!rows.length) add(S.add.text(lx + lw / 2, ry0 + 20, __L3("Nenhuma missão ainda.\nExplore e converse com quem encontrar.", "No quests yet.\nExplore and talk to whoever you meet.", "Sin misiones aún."), { fontFamily: SER, fontSize: "10px", color: "#6b4a2e", align: "center" }).setOrigin(.5, 0));
  let gv = null;
  const tT = add(S.add.text(rx, top, "", { fontFamily: PX, fontSize: "14px", color: "#3b2416", wordWrap: { width: rw } }));
  const tS = add(S.add.text(rx, top + 22, "", { fontFamily: PX, fontSize: "9px", color: "#a32418" }));
  const dv = add(S.add.image(rx + rw / 2, top + 40, "bk-divider").setScale(2, 1));
  const box = add(S.add.nineslice(rx, top + 50, "bk-panel_inset", undefined, rw, 120, 2, 2, 2, 2).setOrigin(0));
  const tD = add(S.add.text(rx + 10, top + 60, "", { fontFamily: SER, fontSize: "11px", color: "#3b2416", lineSpacing: 5, wordWrap: { width: rw - 20 } }));
  const seal = add(S.add.image(rx + rw - 16, top + 200, "bk-wax_seal").setScale(2).setVisible(!1));
  const pick = (k, flip, user) => {
    if (!items.length) return;
    k = (k + items.length) % items.length;
    if (k === C.__bkDia?.cur) return;
    flip && C.__bkDia.cur >= 0 && __bkFlip(S, C.root, k > C.__bkDia.cur);
    C.__bkDia.cur = k;
    const [q, [st, txt]] = rows[k], done = st === "done";
    user && !done && window.__qFocusSet?.(G, q.id);
    sel.setVisible(!0).setPosition(lx - 4, items[k].y);
    gv?.forEach(o => { o.destroy(); objs.splice(objs.indexOf(o), 1); });
    gv = __qGiverDraw(S, add, rx, top - 4, q, G);
    tT.setText(q.title).setY(gv ? top + 62 : top);
    tS.setText(done ? __L3("CONCLUÍDA", "COMPLETED", "COMPLETADA") : __L3("EM ANDAMENTO", "IN PROGRESS", "EN CURSO") + (window.__qFocusId?.(G) === q.id ? __L3("  ·  NO PAINEL", "  ·  TRACKED", "  ·  EN EL PANEL") : "")).setColor(done ? "#3d6b2a" : "#a32418").setY(tT.y + tT.height + 4);
    dv.setY(tS.y + 18); box.setY(dv.y + 10);
    tD.setText(txt).setY(box.y + 10);
    const maxH = B.y + B.h - 24 - box.y;
    tD.setFontSize("11px"); if (tD.height + 22 > maxH) tD.setFontSize("9px");
    box.setSize(rw, Math.min(maxH, Math.max(60, tD.height + 22)));
    seal.setVisible(done).setY(Math.min(box.y + box.height + 16, B.y + B.h - 22));
  };
  C.__bkDia = { objs, cur: -1, pick, n: items.length };
  items.length ? pick(0) : (dv.setVisible(!1), box.setVisible(!1));
}
/* abas de página inteira (crônicas, habilidades, poções, deck): a grade do inventário some — antes ficava atrás de
   um fundo escuro opaco, que no papel não existe mais */
function __bkGrid(C) {
  const lt = C.__logicalTab ?? 0, full = lt !== 0, on = !full;   // a grade é só da aba de equipamento
  C.__chBg?.setVisible(!1);
  C.slotsG?.setVisible(on);
  C.invTitle?.setVisible(on);
  for (const g of C.gridUi || []) { g.zone?.setVisible(on); if (full) g.icon.setVisible(!1); }
  C.__bkGridOff = full;
  try { __bkRight(C, lt); } catch (e) {}
  try {
    const dia = lt === 3 && !__bkEndless(C) && C.open !== !1;
    if (dia) { C.__big?.setVisible(!1); C.__sbZ?.setVisible(!1); C.__dragZ?.setVisible(!1); C.__sbG?.clear(); }
    __bkDiaryTab(C, dia);
  } catch (e) {}
}
/* página da direita das abas de texto: a identificação do que está na página da esquerda */
const __BK_STATS = [
  ["damage", "Dano", "Damage", "força de cada golpe físico.", "strength of each physical hit."],
  ["magicDamage", "Dano mágico", "Magic damage", "força das magias e habilidades arcanas.", "power of spells and arcane skills."],
  ["defense", "Defesa", "Defense", "tira uma parte do dano de cada golpe recebido.", "removes part of the damage of every hit you take."],
  ["maxHp", "Vida", "Health", "quanto você aguenta antes de cair.", "how much you can take before falling."],
  ["speed", "Velocidade", "Speed", "rapidez para andar e fugir dos golpes.", "how fast you move and dodge."],
  ["critChance", "Crítico", "Crit", "chance de acertar um golpe crítico; o x mostra quanto ele multiplica.", "chance of a critical hit; the x shows its multiplier."],
  [null, "Atq/s", "Atk/s", "golpes por segundo.", "attacks per second."],
  [null, "Bloqueio", "Block", "chance de aparar o golpe com o escudo.", "chance to parry a hit with the shield."],
  ["maxMana", "Recurso", "Resource", "fúria, mana ou energia da sua classe, gasta nas habilidades.", "your class's rage, mana or energy, spent on skills."],
];
function __bkRight(C, lt) {
  const B = C.root?.__bk, S = C.ui;
  if (!B || B.single) return;
  const show = lt === 1 || lt === 2;
  if (!C.__bkR) {
    if (!show) return;
    const x = Math.round(B.x + B.w / 2 + 18), w = Math.round(B.w / 2 - 40);
    const PX = "PixelifySans, Georgia, serif", SER = "Georgia, 'Times New Roman', serif";
    const t = S.add.text(x, B.y + 36, "", { fontFamily: PX, fontSize: "11px", color: "#8b1d16" });
    const dv = S.add.image(x + w / 2, B.y + 54, "bk-divider").setScale(2, 1);
    const b = S.add.text(x, B.y + 62, "", { fontFamily: SER, fontSize: "9px", color: "#3b2416", lineSpacing: 3, wordWrap: { width: w } });
    for (const o of [t, dv, b]) { o.__noPaper = 1; C.root.add(o); }
    C.__bkR = { t, dv, b, x, w };
  }
  const R = C.__bkR, pt = __L3("pt", "en", "es") !== "en";
  for (const o of [R.t, R.dv, R.b]) o.setVisible(show);
  if (!show) return;
  const L = (a, b) => pt ? a : b;
  if (lt === 1) {
    R.t.setText(L("O QUE CADA ATRIBUTO FAZ", "WHAT EACH STAT DOES"));
    const eq = C.gs?.()?.inventory?.equipment || {}, tot = {};
    for (const it of Object.values(eq)) if (it?.stats) for (const [k, v] of Object.entries(it.stats)) tot[k] = (tot[k] || 0) + v;
    const lines = __BK_STATS.map(([k, p, e, dp, de]) => `${L(p, e)}${k && tot[k] ? `  (+${tot[k]} ${L("do equipamento", "from gear")})` : ""} — ${L(dp, de)}`);
    R.b.setText(lines.join("\n"));
  } else {
    R.t.setText(L("MISSÕES EM ANDAMENTO", "QUESTS IN PROGRESS"));
    const G = S.scene.get("Game"), out = [];
    try {
      for (const q of (typeof __QLIST !== "undefined" ? __QLIST : [])) {
        const st = q.st(G);
        if (!st || st[0] === "done") continue;
        const txt = String(st[1] || "").replace(/\s+/g, " ");
        out.push(`◆ ${q.title}\n${txt.length > 150 ? txt.slice(0, 148) + "…" : txt}`);
        if (out.length >= 4) break;
      }
    } catch (e) {}
    R.b.setText(out.length ? out.join("\n\n") : L("Nenhuma missão em andamento.\nAbra o Diário [L] para ver as concluídas.", "No quests in progress.\nOpen the Journal [L] to see completed ones."));
  }
  const max = B.y + B.h - 20 - R.b.y;
  R.b.setFontSize("9px");
  if (R.b.height > max) R.b.setFontSize("8px");
}
/* o conteúdo da aba de equipamento não pode cair na lombada: a grade vai inteira para a página da direita */
function __bkSpine(C) {
  const B = C.root.__bk;
  if (!B || B.single || !C.gridUi) return;
  const gx = Math.round(B.x + B.w / 2 + 16);
  if (C.gridUi[0]?.pos?.x !== gx) {
    for (let d = 0; d < C.gridUi.length; d++) {
      const g = C.gridUi[d], x = gx + d % 5 * 44, y = 66 + Math.floor(d / 5) * 44;
      g.pos = { x, y };
      g.icon.setPosition(x + 20, y + 20);
      g.zone?.setPosition(x, y);
    }
  }
  C.invTitle.setX(gx);
  let bx = gx;
  for (const b of [C.actionBtn, C.dropBtn, C.forgeBtn]) if (b) { b.setX(bx); bx += b.width + 8; }
}

/* botão de fechar do kit (selo vermelho) no lugar do ✕ escuro; o botão original continua recebendo o toque */
function __bkClose(S, root, btn) {
  if (!btn || btn.__bkX) return;
  const b = btn.getBounds?.(), B = root.__bk;
  if (!b || !B) return;
  const cx = Math.min(b.centerX - root.x, B.x + B.w - 12), cy = Math.max(b.centerY - root.y, B.y + 12);
  const im = S.add.image(cx, cy, "bk-close_button_normal").setScale(2);
  im.__noPaper = 1;
  root.add(im);
  btn.__bkX = im;
  btn.setAlpha(.001);
  btn.on?.("pointerover", () => im.setTexture("bk-close_button_hover"));
  btn.on?.("pointerout", () => im.setTexture("bk-close_button_normal"));
  const vis0 = btn.setVisible;
  btn.setVisible = function (v) { im.setVisible(v); return vis0.call(this, v); };
}

/* ── diário de missões: página da esquerda com a lista (marcada quando concluída), da direita com a missão ── */
{
  const D0 = __qDiary;
  __qDiary = function (S) {
    const ui = S.scene.get("UI");
    if (ui?.__qDia && !ui.__qDia.scene) ui.__qDia = null;   // p216.175: referência de um diário destruído (troca de cena/morte)
    if (!ui || ui.__qDia) return;
    if (!__bkOk(ui)) return D0(S);
    const PX = "PixelifySans, Georgia, serif", SER = "Georgia, 'Times New Roman', serif";
    const W = 560, H = 318, x0 = Math.round((_ - W) / 2), y0 = Math.round((st - H) / 2), sp = x0 + W / 2;
    const R = ui.add.container(0, 0).setDepth(9850);
    ui.__qDia = R;
    const dim = ui.add.rectangle(_ / 2, st / 2, _ * 1.3, st * 1.3, 0, .6).setInteractive();
    dim.__noPaper = 1;
    R.add(dim);
    __winSkin(ui, R, x0, y0, W, H, 1);
    R.__bk && (R.__bk.img.__noPaper = 1);
    const add = o => { o.__noPaper = 1; R.add(o); return o; };
    const rows = __QLIST.map(q => [q, q.st(S)]).filter(([, s]) => s)
      .sort((a, b) => (a[1][0] === "on" ? 0 : 1) - (b[1][0] === "on" ? 0 : 1));
    const nOn = rows.filter(r => r[1][0] !== "done").length, nDone = rows.length - nOn;
    // página da esquerda
    const lx = x0 + 16, lw = W / 2 - 30;
    add(ui.add.nineslice(x0 + W / 4, y0 + 18, "bk-banner_title", undefined, 150, 17, 11, 11, 4, 6));
    add(ui.add.text(x0 + W / 4, y0 + 17, __L3("DIÁRIO DE MISSÕES", "QUEST LOG", "DIARIO DE MISIONES"), { fontFamily: PX, fontSize: "9px", color: "#fbe9c6" }).setOrigin(.5));
    const sel = add(ui.add.nineslice(0, 0, "bk-list_row_selected", undefined, lw, 20, 3, 3, 3, 3).setOrigin(0, .5).setVisible(!1));
    const RH = 22, ry0 = y0 + 46, maxRows = Math.floor((H - 110) / RH);
    const items = rows.slice(0, maxRows).map(([q, [state]], k) => {
      const y = ry0 + k * RH, done = state === "done";
      add(ui.add.image(lx + 10, y, done ? "bk-checkbox_on" : "bk-checkbox_off"));
      const t = add(ui.add.text(lx + 22, y, q.title, { fontFamily: PX, fontSize: "10px", color: done ? "#8a7356" : "#3b2416" }).setOrigin(0, .5));
      const line = ui.add.graphics();
      line.__noPaper = 1;
      line.fillStyle(0x9a7a52, .45);
      for (let x = lx; x < lx + lw; x += 4) line.fillRect(x, y + 10, 2, 1);
      R.add(line);
      const z = add(ui.add.zone(lx, y - 10, lw, 20).setOrigin(0).setInteractive({ useHandCursor: !0 }));
      z.on("pointerdown", () => pick(k, 0, 1));
      return { y, t };
    });
    if (!rows.length)
      add(ui.add.text(lx + lw / 2, ry0 + 20, __L3("Nenhuma missão ainda.\nExplore e converse com quem encontrar.", "No quests yet.\nExplore and talk to whoever you meet.", "Sin misiones aún."), { fontFamily: SER, fontSize: "10px", color: "#6b4a2e", align: "center" }).setOrigin(.5, 0));
    add(ui.add.text(lx + 4, y0 + H - 46, __L3(`Ativas: ${nOn}    Concluídas: ${nDone}`, `Active: ${nOn}    Done: ${nDone}`, `Activas: ${nOn}    Hechas: ${nDone}`), { fontFamily: PX, fontSize: "9px", color: "#5a3a22" }));
    add(ui.add.nineslice(lx, y0 + H - 28, "bk-bar_frame", undefined, lw, 10, 3, 3, 3, 3).setOrigin(0, .5));
    rows.length && nDone && add(ui.add.nineslice(lx + 4, y0 + H - 28, "bk-bar_fill_gold", undefined, Math.max(6, (lw - 8) * nDone / rows.length), 6, 2, 2, 2, 2).setOrigin(0, .5));
    // página da direita
    const rx = sp + 16, rw = W / 2 - 32;
    const tT = add(ui.add.text(rx, y0 + 20, "", { fontFamily: PX, fontSize: "15px", color: "#3b2416", wordWrap: { width: rw } }));
    const tS = add(ui.add.text(rx, y0 + 42, "", { fontFamily: PX, fontSize: "9px", color: "#a32418" }));
    const dv = add(ui.add.image(rx + rw / 2, y0 + 64, "bk-divider").setScale(2, 1));
    const box = add(ui.add.nineslice(rx, y0 + 76, "bk-panel_inset", undefined, rw, 120, 2, 2, 2, 2).setOrigin(0));
    const tD = add(ui.add.text(rx + 10, y0 + 86, "", { fontFamily: SER, fontSize: "11px", color: "#3b2416", lineSpacing: 5, wordWrap: { width: rw - 20 } }));
    const seal = add(ui.add.image(rx + rw - 14, y0 + 212, "bk-wax_seal").setScale(2).setVisible(!1));
    add(ui.add.text(sp + W / 4, y0 + H - 22, __L3("↑↓ escolher  ·  [L] / B ou toque fora para fechar", "↑↓ choose  ·  [L] / B or tap outside to close", "↑↓ elegir  ·  [L] / B o toca fuera para cerrar"), { fontFamily: PX, fontSize: "8px", color: "#8a7356" }).setOrigin(.5));
    let cur = -1, gv = null;
    const pick = (k, flip, user) => {
      if (!items.length || k === cur) return;
      k = (k + items.length) % items.length;
      if (flip && cur >= 0) __bkFlip(ui, R, k > cur);
      cur = k;
      const [q, [state, txt]] = rows[k], done = state === "done";
      user && !done && window.__qFocusSet?.(S, q.id);   // p216.175: a missão escolhida no diário vai para o painel do canto
      sel.setVisible(!0).setPosition(lx - 4, items[k].y);
      gv?.forEach(o => o.destroy());
      gv = __qGiverDraw(ui, add, rx, y0 + 14, q, S);
      tT.setText(q.title).setY(gv ? y0 + 80 : y0 + 20);
      tS.setText(done ? __L3("CONCLUÍDA", "COMPLETED", "COMPLETADA") : __L3("EM ANDAMENTO", "IN PROGRESS", "EN CURSO") + (window.__qFocusId?.(S) === q.id ? __L3("  ·  NO PAINEL", "  ·  TRACKED", "  ·  EN EL PANEL") : "")).setColor(done ? "#3d6b2a" : "#a32418");
      tS.setY(tT.y + tT.height + 4);
      dv.setY(tS.y + 18);
      box.setY(dv.y + 10);
      tD.setText(txt).setY(box.y + 10);
      box.setSize(rw, Math.max(60, tD.height + 22));
      seal.setVisible(done).setY(box.y + box.height + 16);
    };
    items.length ? pick(0) : (dv.setVisible(!1), box.setVisible(!1));
    __bkOpenAnim(ui, R);
    const was = !!S.uiOpen;
    S.uiOpen = !0;
    try { S.physics?.pause?.(); } catch (e) {}
    const close = () => {
      if (ui.__qDia !== R) { window.removeEventListener("keydown", kd); return; }
      R.destroy(); ui.__qDia = null;
      window.removeEventListener("keydown", kd);
      S.uiOpen = was;
      try { was || S.physics?.resume?.(); } catch (e) {}
      S.__uiClosedAt = performance.now();
    };
    const kd = e => {
      // p216.175: se o diário sumiu sem fechar (morte, troca de cena), a escuta sai — antes ficava viva e, num diálogo,
      // o analógico (que vira ↑/↓) folheava um livro que não estava mais na tela
      if (ui.__qDia !== R || !R.scene) { window.removeEventListener("keydown", kd); return; }
      const k = e.key;
      if (k === "l" || k === "L" || k === "Escape") close();
      else if (k === "ArrowDown" || k === "s" || k === "S") pick(cur + 1, 1, 1);
      else if (k === "ArrowUp" || k === "w" || k === "W") pick(cur - 1, 1, 1);
    };
    R.once("destroy", () => { window.removeEventListener("keydown", kd); ui.__qDia === R && (ui.__qDia = null); });
    setTimeout(() => R.scene && window.addEventListener("keydown", kd), 50);
    dim.on("pointerdown", close);
  };
}

/* escolha de habilidade ao subir de nível: cada carta vira uma folha de papel com moldura */
{
  const d0 = __SPPanel.prototype.draw;
  __SPPanel.prototype.draw = function () {
    d0.apply(this, arguments);
    const U = this.U;
    if (!__bkOk(U) || !this.cards) return;
    for (const c of this.cards) {
      const p = U.add.image(0, 0, __bkTex(U, c.__w, 240, !0));
      p.__noPaper = 1;
      c.addAt(p, 0);
      __bkPaperize(U, c, c);
    }
    this.select?.(this.sel ?? 0);
  };
}

/* cenas inteiras (relíquias…): o livro entra logo acima do fundo escurecido e a cena toda vai para o papel */
function __bkScene(S, x, y, w, h, single) {
  if (!__bkOk(S)) return null;
  const pad = single ? 6 : 8, key = __bkTex(S, w + pad * 2, h + pad * 2, single);
  const img = S.add.image(x - pad, y - pad, key).setOrigin(0);
  img.__noPaper = 1;
  try { S.children.moveTo(img, 1); } catch (e) {}
  const root = { type: "Container", active: !0, visible: !0, get list() { return S.children.list; } };
  root.__bk = { x: x - pad, y: y - pad, w: w + pad * 2, h: h + pad * 2, single, img };
  __bkTrack(S, root);
  __bkPaperize(S, root, root);
  return root;
}
{
  const c0 = __CollectiblesScene.prototype.create;
  __CollectiblesScene.prototype.create = function () {
    c0.apply(this, arguments);
    if (!__bkOk(this)) return;
    const pw = 580, ph = 320, px = this.cx - pw / 2, py = this.cy - ph / 2;
    this.panelG?.clear();
    this.detailsX += 14; this.detailsW -= 14;
    if (!this.__bkRD) { this.__bkRD = 1; const RD = this.renderDetails; this.renderDetails = function () { const sp = __softPanel; __softPanel = () => {}; try { return RD.apply(this, arguments) } finally { __softPanel = sp } } }
    try { this.renderDetails(); } catch (e) {}
    const root = __bkScene(this, px, py, pw, ph, !1);
    /* p216.119: dividido em páginas como os outros livros — nada atravessa a lombada: título e contagem na página da
       esquerda (em cima da grade), "REGISTRO DA RELÍQUIA" no alto da direita e a ficha sem o painel por fora */
    try {
      const L = px + pw / 4 + 4, R = px + pw * 3 / 4 - 2;
      for (const o of this.children.list) {
        if (o.type !== "Text") continue;
        if (/✦/.test(o.text) && Math.abs(o.y - (py + 22)) < 2) o.setPosition(L, py + 20).setFontSize(12);
        else if (Math.abs(o.y - (py + 38)) < 2) { o.setOrigin(.5, 0).setPosition(L, py + 31).setFontSize(7).setAlign("center").setWordWrapWidth(pw / 2 - 48); o.setLineSpacing?.(1) }
      }
      const hd = this.add.text(R, py + 20, __L3("REGISTRO DA RELÍQUIA", "RELIC RECORD", "REGISTRO DE LA RELIQUIA"), { fontFamily: "PixelifySans, Georgia, serif", fontStyle: "bold", fontSize: "12px", color: "#8b1d16" }).setOrigin(.5);
      hd.__bkCF = 1; hd.__ucC = 1; hd.__noPaper = 1;
      const ln = this.add.graphics(); ln.__noPaper = 1; ln.lineStyle(1, 0x8b1d16, .45).lineBetween(R - 80, py + 32, R + 80, py + 32).lineBetween(L - 80, py + 54, L + 80, py + 54);
    } catch (e) {}
    /* p216.118: no padrão dos outros livros (inventário): títulos e rótulos na letra de pixel, textos longos em
       Georgia, o selo vermelho no fechar e sem o botão VOLTAR escuro (Esc / B / o selo fecham). Roda depois do
       ajuste do estilo moderno (que trocava tudo por letra lisa em negrito). */
    let n = -1;
    const fix = () => {
      let c = this.children.list.length; for (const o of this.children.list) o.list && (c += o.list.length * 1e3);
      if (c === n) return; n = c;
      const walk = (l) => { for (const o of l) {
        if (o.list) { walk(o.list); continue }
        if (o.type !== "Text" || o.__bkCF) continue; o.__bkCF = 1;
        const t = String(o.text || "");
        if (t === "✕") continue;   // selo vermelho: padrão geral no fim deste arquivo
        if (/VOLTAR|BACK|VOLVER/.test(t)) { o.setVisible(!1); o.disableInteractive?.(); continue }
        const it = /italic/.test(o.style?.fontStyle || ""), body = it || t.length > 40;
        o.setFontFamily(body ? "Georgia, 'Times New Roman', serif" : "PixelifySans, Georgia, serif").setFontStyle(it ? "italic" : body ? "normal" : "bold");
        /✦/.test(t) && o.setColor("#8b1d16");
      } };
      walk(this.children.list);
    };
    this.events.on("postupdate", fix); this.events.once("shutdown", () => this.events.off("postupdate", fix));
  };
}

/* configurações: uma página grande de papel no lugar da tela escura (a lista atravessa a tela toda) */
{
  const b0 = Vn.prototype.build;
  Vn.prototype.build = function () {
    b0.apply(this, arguments);
    const S = this.scene, R = this.root;
    if (!__bkOk(S) || !R) return;
    const P = R.list[1];
    P?.clear?.();
    this.__hdr?.setVisible(!1);
    const x = 8, y = 2, w = _ - 16, h = st - 4;
    const img = S.add.image(x, y, __bkTex(S, w, h, !0)).setOrigin(0);
    img.__noPaper = 1;
    R.addAt(img, 1);
    R.__bk = { x, y, w, h, single: !0, img };
    __bkTrack(S, R);
  };
}
/* Hall da Fama (arquivo à parte, assets/hall-of-fame-ui.js): carrega depois do jogo, então o ajuste espera por ele */
(function hof() {
  const H = window.HallOfFameUI;
  if (!H) { setTimeout(hof, 400); return; }
  if (H.prototype.__bk) return;
  H.prototype.__bk = 1;
  const b0 = H.prototype.build;
  H.prototype.build = function () {
    const was = this.built;
    b0.apply(this, arguments);
    if (was || !__bkOk(this.ui)) return;
    const S = this.ui, R = this.root, x = 24, y = 10, w = 592, h = 340;
    const img = S.add.image(x, y, __bkTex(S, w, h, !0)).setOrigin(0);
    img.__noPaper = 1;
    R.addAt(img, 1);
    R.__bk = { x, y, w, h, single: !0, img };
    __bkTrack(S, R);
  };
})();

/* ── p216.119: o selo vermelho do livro é o botão de fechar PADRÃO — todo "✕" de qualquer tela (Bestiário, Códice,
   configurações, lojas, painéis do Refúgio…) ganha o selo por cima; o ✕ original continua recebendo o toque e fica
   invisível. A cada quadro o selo acompanha a posição, a visibilidade e a transparência do ✕. ── */
{
  const K = "bk-close_button_normal", KH = "bk-close_button_hover";
  const sync = (o) => {
    const im = o.__seal; if (!im || !im.scene) return;
    const show = o.visible && o.active && (!o.parentContainer || o.parentContainer.visible);
    im.setVisible(show); if (!show) return;
    if (o.alpha > .01) { o.__sealA = o.alpha; o.alpha = .001 }
    im.alpha = o.__sealA ?? 1;
    const cx = o.x + (.5 - o.originX) * o.width * o.scaleX, cy = o.y + (.5 - o.originY) * o.height * o.scaleY;
    let X = cx, Y = cy;
    if (!o.parentContainer && typeof _ !== "undefined") { const m = 8 * im.scaleX; X = Math.min(Math.max(X, m), _ - m); Y = Math.min(Math.max(Y, m), st - m) }
    im.x !== X && (im.x = X); im.y !== Y && (im.y = Y);
    if (!o.parentContainer) { im.setDepth(o.depth + .01); im.setScrollFactor(o.scrollFactorX, o.scrollFactorY) }
  };
  const make = (S, o) => {
    if (!S.textures.exists(K)) return;
    const h = Math.max(o.height * o.scaleY, 16), sc = Math.max(1.25, Math.min(2, h * .8 / 14));
    const im = S.make.image({ x: 0, y: 0, key: K, add: !1 }).setScale(sc); im.__noPaper = 1;
    if (o.parentContainer) { const C = o.parentContainer; C.addAt(im, C.getIndex(o) + 1) } else S.add.existing(im);
    o.__seal = im; o.__sealA = o.alpha || 1;
    o.on?.("pointerover", () => im.scene && im.setTexture(KH)); o.on?.("pointerout", () => im.scene && im.setTexture(K));
    o.once?.("destroy", () => { try { im.destroy() } catch (e) {} });
    (S.__seals ||= new Set()).add(o);
    if (!S.__sealUp) { S.__sealUp = 1; const up = () => { for (const t of S.__seals) t.scene ? sync(t) : S.__seals.delete(t) }; S.events.on("postupdate", up); S.events.once("shutdown", () => { S.events.off("postupdate", up); S.__sealUp = 0; S.__seals.clear() }) }
    sync(o);
  };
  const scan = () => {
    const g = window.__DED_GAME; if (!g?.scene) return;
    for (const S of g.scene.getScenes(!0)) {
      const walk = (l) => { for (const o of l) { if (o.list) { walk(o.list); continue }
        if (o.type === "Text" && !o.__seal && !o.__bkX && o.alpha > .01 && String(o.text).trim() === "✕") { try { make(S, o) } catch (e) {} } } };
      try { walk(S.children.list) } catch (e) {}
    }
  };
  setInterval(scan, 250);
}

