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
    return r } } } catch (e) {}
