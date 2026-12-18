/* ══ Diálogo espacial dos NPCs (p216.354) ══════════════════════════════════════════════════════════════
   A voz de um NPC sai da posição DELE, não do jogador, e tem um ciclo de vida de verdade:
   • INÍCIO: quem fala declara a origem (window.__spk.begin({scene, get:()=>({x,y})})) logo antes de window.__dub.
     No Refúgio isso é automático: __say(x,y,…) usa o ponto do balão, __do() guarda o NPC com quem o jogador
     interagiu (para as janelas de conversa) e a fala dos heróis passa o próprio herói.
   • VOLUME: a voz passa por um ganho e um pan estéreo próprios, atualizados todo quadro pela distância até o
     jogador (curva suave: cheio perto, cai aos poucos, inaudível longe). Voltou a chegar perto → sobe de novo.
   • ALCANCE: passou do limite, o diálogo acaba (voz parada, balão apagado). Trocou de área do Refúgio (entrou/saiu
     da forja, taverna…), idem.
   • TRANSIÇÃO TEM PRIORIDADE: fadeOut da câmera da cena, scene.start/restart/switch/stop/sleep de qualquer cena que
     não seja só interface → o diálogo acaba NA HORA, antes da transição. Vale também para voz de personagem que
     não tem posição (herói, janelas de história) quando vem da fase/Refúgio que está sendo deixado.
   • Um canal só (o __dub já interrompe a fala anterior): dois NPCs nunca falam juntos; o balão do anterior some.
   • Encerrar limpa tudo: voz parada sem disparar o "ao terminar" da fala antiga, referências soltas, fala pendente
     cancelada (o __dubStop já invalida o que ainda estava carregando).
   window.__spk.state() devolve o estado para os testes; window.__noSpk = 1 desliga tudo.                    */
{
  const SPK = (window.__spk = window.__spk || { cur: null, pend: null, log: [], cfg: { near: .18, far: .55, stop: .68, tau: 140 } });
  if (!SPK.__on) {
    SPK.__on = 1;
    const OVERLAY = new Set(["UI", "HubUI", "LazyMaps"]);          // cenas que só desenham interface por cima
    const OWN_AUDIO = new Set(["Cutscene", "ArcticPrologue", "MainMenu", "ClassSelect", "Preload", "Boot"]);   // cuidam da própria voz
    const G = () => window.__DED_GAME;
    const now = () => performance.now();
    const vol = () => { try { return typeof __dubVol === "function" ? __dubVol() : 1 } catch (e) { return 1 } };
    const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
    const log = (r, c) => { SPK.log.push({ r, id: c?.id || null, sp: !!c?.sp, t: Math.round(now()), tx: String(c?.txt || "").slice(0, 36) }); if (SPK.log.length > 30) SPK.log.shift() };

    /* ── jogador e distância ── */
    const playerOf = (S) => { try { if (S.playerX != null) return { x: S.playerX, y: S.playerY }; const p = S.player; return p && p.x != null ? { x: p.x, y: p.y } : null } catch (e) { return null } };
    const vwOf = (S) => { try { return S.cameras.main.worldView.width || 320 } catch (e) { return 320 } };
    const gainAt = (d, vw) => {
      const C = SPK.cfg, n = Math.max(40, vw * C.near), f = Math.max(n + 40, vw * C.far);
      if (d <= n) return 1; if (d >= f) return 0;
      const s = (d - n) / (f - n), e = s * s * (3 - 2 * s);          // smoothstep: sem degrau no começo nem no fim
      return Math.pow(1 - e, 1.35);
    };
    const measure = (c) => {
      const S = c.S, pl = playerOf(S), np = c.get ? c.get() : null; if (!pl || !np) return null;
      const dx = np.x - pl.x, dy = np.y - pl.y, vw = vwOf(S), d = Math.hypot(dx, dy * 1.1);
      return { d, vw, k: c.cine ? Math.max(.85, gainAt(d, vw)) : gainAt(d, vw), pan: clamp(dx / (vw * .5), -1, 1) * .7 };   // cine (fala de chefe com o jogo pausado): a distância não corta a voz, só dá o pan
    };

    /* ── liga/desliga um diálogo ── */
    const ownerScene = () => { const g = G(); if (!g) return null; for (const k of ["Hub", "Game"]) { try { if (g.scene.isActive(k)) return g.scene.getScene(k) } catch (e) {} } return null };
    const skOf = (S) => { try { return S?.sys?.settings?.key || null } catch (e) { return null } };
    const dropRefs = (c) => { try { c.H && Object.defineProperty(c.H, "_src", { configurable: true, writable: true, value: c.H._src }); } catch (e) {} try { c.H && Object.defineProperty(c.H, "_html", { configurable: true, writable: true, value: c.H._html }) } catch (e) {} c.H = c.S = c.get = c.pre = c.panN = c.el = c.bubble = null };
    /* acabou sozinha (ou foi substituída): só solta as referências, o balão segue o próprio tempo */
    const release = (c, why) => { if (SPK.cur === c) SPK.cur = null; log(why, c); dropRefs(c) };
    /* encerramento forçado: para a voz, apaga o balão, solta tudo */
    const end = (why) => {
      const c = SPK.cur; SPK.pend = null; if (!c) return;
      SPK.cur = null; const b = c.bubble, S = c.S;
      try { c.H && (c.H.onended = null) } catch (e) {}
      try { window.__dubStop?.() } catch (e) {}
      try { if (b?.active) { b.destroy(); if (S && S.__bub === b) S.__bub = null } } catch (e) {}
      log(why, c); dropRefs(c);
    };
    SPK.end = end;

    const apply = (c, m, instant) => {
      if (!m) return;
      const v = Math.max(0, Math.min(1, vol() * c.ks));
      try {
        if (c.pre) { const t = c.pre.context.currentTime; instant ? (c.pre.gain.cancelScheduledValues(t), c.pre.gain.value = v) : c.pre.gain.setTargetAtTime(v, t, .05); c.panN && (c.panN.pan.value = m.pan) }
        if (c.el) c.el.volume = v;
      } catch (e) {}
    };
    const bind = (H, em) => {
      const S = em.scene, c = { H, S, txt: H._text, sk: skOf(S), id: em.id || "npc", get: em.get || null, sp: !!em.get, cine: !!em.cine, t0: now(), area: S.area, ks: 1, bubble: em.bubble || null, pre: null, panN: null, el: null };
      SPK.cur = c;
      let m = null; if (c.sp) { m = measure(c); c.ks = m ? m.k : 1 }
      let sv = H._src, hv = H._html;
      Object.defineProperty(H, "_src", { configurable: true, get() { return sv }, set(s) { sv = s; if (c.H !== H || !s || !c.sp) return; try { const ctx = s.context, pre = ctx.createGain(); s.disconnect(); pre.gain.value = Math.max(0, vol() * c.ks); let out = pre; if (ctx.createStereoPanner) { const p = ctx.createStereoPanner(); p.pan.value = m ? m.pan : 0; pre.connect(p); out = p; c.panN = p } out.connect(ctx.destination); s.connect(pre); c.pre = pre } catch (e) {} } });
      Object.defineProperty(H, "_html", { configurable: true, get() { return hv }, set(a) { hv = a; if (c.H !== H || !a || !c.sp) return; c.el = a; try { a.volume = Math.max(0, Math.min(1, vol() * c.ks)) } catch (e) {} } });
      log("inicio", c);
      return c;
    };

    /* ── onde a voz entra e sai: a propriedade __DUB.a guarda a fala em andamento ── */
    const D = window.__DUB;
    if (D && !Object.getOwnPropertyDescriptor(D, "a")?.get) {
      let cur = D.a;
      Object.defineProperty(D, "a", {
        configurable: true, enumerable: true, get() { return cur },
        set(v) {
          const old = cur; cur = v;
          try {
            if (window.__noSpk) return;
            const c = SPK.cur;
            if (!v) { if (c && c.H === old) release(c, "fim"); return }
            if (c && c.H !== v) release(c, "substituida");
            const p = SPK.pend;
            if (p && p.text === v._text && now() - p.t < 6000) { SPK.pend = null; bind(v, p.em); return }
            const S = ownerScene();                                   // voz sem posição (herói, janela de história): só segue a cena
            if (S && !OWN_AUDIO.has(skOf(S))) bind(v, { scene: S, id: "global" });
          } catch (e) {}
        },
      });
    }

    /* ── declarar a origem + embrulhar o __dub (o da janela e o do módulo) ── */
    SPK.begin = (em) => { if (em?.scene) SPK.pend = { em, text: null, t: now() } };
    const hubWho = (H) => {
      if (!H?.__hubDlgO) return null;                                 // janela de conversa aberta: o NPC é o último com quem o jogador interagiu (ou o mais perto)
      const w = H.__spkWho, ok = w && w.area === H.area && now() - w.t < 120000;
      if (ok) return { scene: H, id: w.id, get: w.pos };
      let best = null, bd = 1e9; const pl = playerOf(H); if (!pl) return null;
      for (const o of H.inters || []) { if (o.area !== H.area || /^(door|exit|portal|sign|cave_portal|dummy|pesca)/.test(o.id)) continue; let t = null; try { t = o.dyn?.() } catch (e) {} const x = t ? t.x : o.x, y = t ? t.y : o.y; if (!x && !y) continue; const d = Math.hypot(x - pl.x, y - pl.y); d < bd && (bd = d, best = { x, y, id: o.id, o }) }
      return best && bd < 150 ? { scene: H, id: best.id, get: () => { let t = null; try { t = best.o.dyn?.() } catch (e) {} return t ? { x: t.x, y: t.y } : { x: best.x, y: best.y } } } : null;
    };
    const wrapDub = (base) => {
      if (typeof base !== "function" || base.__spk) return base;
      const W = function (text) {
        try {
          if (!window.__noSpk) {
            if (!SPK.pend) { const H = window.__DED_GAME?.scene?.getScene?.("Hub"); if (H?.sys?.isActive?.()) { const em = hubWho(H); em && (SPK.pend = { em, text: null, t: now() }) } }
            if (SPK.pend) { SPK.pend.text = String(text); SPK.pend.t = now() }
          }
        } catch (e) {}
        const r = base.apply(this, arguments);
        try { if (r === false && SPK.pend && SPK.pend.text === String(text)) SPK.pend = null } catch (e) {}
        return r;
      };
      W.__spk = 1; return W;
    };
    try { window.__dub = wrapDub(window.__dub) } catch (e) {}
    try { __dub = wrapDub(__dub) } catch (e) {}

    /* ── Refúgio: balão de fala, interação e troca de área ── */
    try {
      const P = Fl.prototype, S0 = P.__say;
      if (S0 && !S0.__spk) {
        P.__say = function (x, y) {
          let own = !1;
          try { const c = SPK.cur; const young = c && c.S === this && now() - c.t0 < 800; if (!young && !SPK.pend && !window.__noSpk) { SPK.pend = { em: { scene: this, id: "fala", get: () => ({ x, y: y + 30 }) }, text: null, t: now() }; own = !0 } } catch (e) {}
          const o = S0.apply(this, arguments);
          try { if (own && SPK.pend && SPK.pend.em.id === "fala" && SPK.pend.text == null) SPK.pend = null; const c = SPK.cur; if (c && c.S === this && !c.bubble && now() - c.t0 < 1500) c.bubble = o } catch (e) {}
          return o;
        };
        P.__say.__spk = 1;
      }
      const Dd = P.__do;
      if (Dd && !Dd.__spk) {
        P.__do = function (o) {
          try { if (o && !o.dummy) { const dyn = o.dyn; this.__spkWho = { id: o.id, area: o.area, t: now(), pos: () => { let t = null; try { t = dyn?.() } catch (e) {} return t ? { x: t.x, y: t.y } : { x: o.x, y: o.y } } } } } catch (e) {}
          return Dd.apply(this, arguments);
        };
        P.__do.__spk = 1;
      }
      const A0 = P.__area;
      if (A0 && !A0.__spk) { P.__area = function () { try { end("area") } catch (e) {} return A0.apply(this, arguments) }; P.__area.__spk = 1 }
    } catch (e) {}

    /* ── transição: prioridade sobre qualquer diálogo ── */
    const leaving = (key, why) => { try { const c = SPK.cur; if (!c || window.__noSpk) return; if (key && OVERLAY.has(key)) return; if (OWN_AUDIO.has(c.sk)) return; end(why) } catch (e) {} };
    try {
      const SP = j.Scenes.ScenePlugin.prototype, SM = j.Scenes.SceneManager.prototype;
      for (const n of ["start", "restart", "switch", "stop", "sleep", "transition"]) {
        const f = SP[n]; if (typeof f !== "function" || f.__spk) continue;
        SP[n] = function (a) { leaving(typeof a === "string" ? a : this.key, "cena:" + n); return f.apply(this, arguments) }; SP[n].__spk = 1;
      }
      for (const n of ["start", "stop", "switch", "sleep"]) {
        const f = SM[n]; if (typeof f !== "function" || f.__spk) continue;
        SM[n] = function (a) { leaving(typeof a === "string" ? a : null, "cena:" + n); return f.apply(this, arguments) }; SM[n].__spk = 1;
      }
      const CP = j.Cameras.Scene2D.Camera.prototype, F0 = CP.fadeOut;
      if (F0 && !F0.__spk) { CP.fadeOut = function () { try { const c = SPK.cur; c && this.scene === c.S && leaving(null, "fade") } catch (e) {} return F0.apply(this, arguments) }; CP.fadeOut.__spk = 1 }
    } catch (e) {}

    /* ── a cada quadro: distância → volume e pan; fora do alcance ou cena inativa → encerra ── */
    const hook = () => {
      const g = G(); if (!g?.events) return setTimeout(hook, 400);
      let last = now();
      g.events.on("poststep", () => {
        const c = SPK.cur; if (!c) { last = now(); return }
        const t = now(), dt = Math.min(200, t - last); last = t;
        try {
          if (window.__noSpk) return;
          if (!c.S?.sys?.isActive?.()) return end("cena inativa");
          if (c.S.area !== c.area) return end("area");
          if (!c.sp) return;
          const m = measure(c); if (!m) return;
          if (!c.cine && m.d > vwOf(c.S) * SPK.cfg.stop) return end("alcance");
          c.ks += (m.k - c.ks) * (1 - Math.exp(-dt / SPK.cfg.tau));      // suaviza: sem degrau mesmo se o jogador corre
          apply(c, m, false);
        } catch (e) {}
      });
    };
    hook();

    SPK.state = () => { const c = SPK.cur; return c ? { id: c.id, sp: c.sp, scene: c.sk, k: +c.ks.toFixed(3), routed: !!(c.pre || c.el), bubble: !!c.bubble?.active, text: c.H?._text?.slice(0, 40) } : null };
  }
}
