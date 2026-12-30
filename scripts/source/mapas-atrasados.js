/* ══ p216.265: mapa da fase que não chegou a tempo ═══════════════════════════════════════════════════════════════════
   Ao entrar numa fase, o jogo espera os mapas pintados dela, mas desiste se a rede travar (para não ficar em tela preta)
   — e aí a fase abria com o chão de ladrilhos de reserva (aconteceu no Coração da Floresta). Agora, se o mapa não está
   lá na hora de montar, ele continua baixando em segundo plano e o cenário pintado entra assim que chega. */
try { if (typeof __frBaked === "function") {
  const F0 = __frBaked;
  __frBaked = function (B) {
    const r = F0.apply(this, arguments);
    try { if (r === !1 && !B.level?.castle2) {
      const d = B.scene, P = { forest: "frb", castle: "cab", bosque: "bqb", rio: "rib", morta: "mtb", temple: "dsb", vulcao: "vcb" }[B.level?.id];
      if (P && !d.__mapaAtras) { d.__mapaAtras = 1;
        const pre = P === "frb" ? ["frb", "frt"] : [P], L = (window.__LAZY || []).filter(([k]) => pre.includes(k.split("-")[0]) && !d.textures.exists(k));
        if (L.length || !d.cache.json.get(P + "-meta")) {
          const ld = d.load; for (const [k, u] of L) ld.image(k, u);
          if (!d.cache.json.get(P + "-meta")) { const base = P === "frb" ? "forest-open" : null; base && ld.json(P + "-meta", `assets/pixel-art/${base}/${P}-meta.json`) }
          ld.once("complete", () => { try { d.sys.isActive() && d.textures.exists(P + "-0-0") && F0.call(this, B) } catch (e) { console.warn("[mapa]", e) } });
          ld.start() } } } } catch (e) { console.warn("[mapa atrasado]", e) }
    /* p216.299: mapa montado PELA METADE — o primeiro pedaço estava lá, mas outros ainda baixando (ou liberados da
       memória) eram simplesmente pulados e o lado do cenário ficava vazio (Coração da Floresta). Agora cada pedaço
       que faltou é baixado na hora e entra no lugar certo assim que chega. */
    try { if (r !== !1 && !B.level?.castle2) {
      const d = B.scene, P = { forest: "frb", castle: "cab", bosque: "bqb", rio: "rib", morta: "mtb", temple: "dsb", vulcao: "vcb" }[B.level?.id],
        M = P && d.cache.json.get(P + "-meta");
      if (M) { const Z = M.chunk, falta = [], NM = new Set((window.__LAZY || []).map(q => q[0]));      // só o que existe (os cantos vazios do mapa não têm arquivo)
        for (let y = 0; y < M.rows; y++) for (let x = 0; x < M.cols; x++) { const k = `${P}-${x}-${y}`; d.textures.exists(k) || NM.has(k) && falta.push([k, x, y]) }
        if (falta.length) { console.warn("[mapa] pedaços faltando:", falta.length);
          const U = new Map(window.__LAZY || []), ld = d.load, put = (k, x, y) => { try { d.sys.isActive() && d.textures.exists(k) && !d.children.list.some(o => o.texture?.key === k || o.__cb0 === k) && d.add.image(x * Z, y * Z, k).setOrigin(0).setDepth(-2) } catch (e) {} };
          for (const [k, x, y] of falta) { d.textures.once("addtexture-" + k, () => put(k, x, y)); U.has(k) && ld.image(k, U.get(k)) }
          ld.once("complete", () => { for (const [k, x, y] of falta) put(k, x, y) });
          ld.isLoading() || ld.start();
          /* rede de segurança: confere de novo a cada segundo (até 1 min) e encaixa o que tiver chegado */
          /* (relógio do navegador, não o da cena: o da cena fica pausado durante falas e menus) */
          let n = 0; const tm = setInterval(() => { let ok = 0; if (!d.sys.isActive() && d.sys.settings.status !== 5) { clearInterval(tm); return }
            for (const [k, x, y] of falta) { put(k, x, y); d.children.list.some(o => o.texture?.key === k || o.__cb0 === k) && ok++ }
            /* p216.369: pedaço cujo download FALHOU (rede/cache do navegador no meio de uma atualização) nunca mais era pedido e ficava um
               buraco preto no chão. A cada 2 s, o que ainda falta é pedido de novo (com um sufixo para furar cache ruim). */
            if (ok < falta.length && n % 2 === 1 && !ld.isLoading()) { let q = 0;
              for (const [k] of falta) { if (d.textures.exists(k) || !U.has(k)) continue; try { ld.image(k, U.get(k) + (U.get(k).includes("?") ? "&" : "?") + "rt=" + n); q++ } catch (e) {} }
              q && ld.start() }
            if (ok >= falta.length || ++n > 60) clearInterval(tm) }, 1000);
          d.events.once("shutdown", () => clearInterval(tm)) } } } } catch (e) { console.warn("[mapa parcial]", e) }
    /* p216.369: rede de segurança geral — download que FALHA nunca era refeito (atualização do navegador no meio, rede ruim) e o chão
       ficava com buracos pretos ou de ladrilho de reserva. A cada 2 s (até ~3 min) o que falta é pedido de novo; se o mapa ainda não foi
       montado, ele é montado assim que os pedaços chegam. */
    try { if (!B.level?.castle2) {
      const d = B.scene, P = { forest: "frb", castle: "cab", bosque: "bqb", rio: "rib", morta: "mtb", temple: "dsb", vulcao: "vcb" }[B.level?.id];
      if (P && !d.__recov) { d.__recov = 1;
        const pre = P === "frb" ? ["frb", "frt"] : [P], U = new Map((window.__LAZY || []).filter(([k]) => pre.includes(k.split("-")[0]))); let n = 0, built = r !== !1;
        const tm = setInterval(() => { try {
          if (!d.sys.isActive() && d.sys.settings.status !== 5) { clearInterval(tm); return }
          const falta = [...U.keys()].filter(k => !d.textures.exists(k));
          if (!falta.length) { if (!built) { built = !0; F0.call(this, B) } clearInterval(tm); return }
          const ld = d.load;
          if (n % 2 === 1 && !ld.isLoading()) { for (const k of falta) { const u = U.get(k); try { ld.image(k, u + (u.includes("?") ? "&" : "?") + "rt=" + n) } catch (e) {} } ld.start() }
          if (++n > 90) clearInterval(tm) } catch (e) { clearInterval(tm) } }, 2000);
        d.events.once("shutdown", () => clearInterval(tm)) } } } catch (e) { console.warn("[mapa recup]", e) }
    return r } } } catch (e) {}
/* p216.434: a causa do Coração da Floresta "de ladrilho" na volta do Refúgio. A cena da fase é sempre a mesma: quem tinha passado pelas Cavernas Dorf
   voltava com a marca isDorfCave ainda ligada (ela só era limpa depois, no create) e o carregamento pulava o mapa inteiro. E as marcas __mapaAtras e
   __recov também ficavam da visita anterior, então a rede de segurança só funcionava uma vez por sessão. Agora tudo é zerado ao entrar, e o pedaço
   cujo download falha é pedido de novo ainda na tela de carregamento, antes de a fase abrir. */
try { const P0 = Sd.prototype.preload, RX = /^(vcb|dsb|bqb|rib|mtb|gsb|frb|frt|rfb|cab)-\d+-\d+$|^(gsb-ext|frb-meta)$/;
  Sd.prototype.preload = function () {
    const D = this.scene.settings.data || {}; this.isDorfCave = !!D.isDorfCave; this.__mapaAtras = this.__recov = 0;
    const ld = this.load, N = new Map(), U = new Map(window.__LAZY || []), W = new Map();
    const erro = f => { const k = f?.key, n = (N.get(k) || 0) + 1; if (!RX.test(k || "") || n > 5) return; N.set(k, n);
      const u = U.get(k) || W.get(k) || String(f.url || "").split("?")[0]; if (!u) return; const v = u + (u.includes("?") ? "&" : "?") + "rt=" + n; console.warn("[mapa] de novo", k, n); try { f.type === "json" ? ld.json(k, v) : ld.image(k, v) } catch (e) {} };
    ld.on("loaderror", erro); this.events.once("create", () => ld.off("loaderror", erro)); this.events.once("shutdown", () => ld.off("loaderror", erro));
    const r = P0.apply(this, arguments);
    try { const lv = D.levelId ?? D.restore?.campaign?.levelId; lv === "forest" && !D.endless && !this.cache.json.get("frb-meta") && ld.json("frb-meta", "assets/pixel-art/forest-open/frb-meta.json") } catch (e) {}
    return r } } catch (e) { console.warn("[mapa] entrada", e) }
