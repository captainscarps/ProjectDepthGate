/* ══ Desempenho (p216.114) ═══════════════════════════════════════════════════════════════════════════════════════
   No navegador do celular o jogo rodava com poucos quadros por segundo. Medindo uma fase do Modo Infinito: ~960
   objetos desenhados por quadro e ~800 deles FORA da tela (paredes, topos de parede, ossos, tochas da fase inteira).
   O Phaser só deixa de desenhar o que está fora da câmera nos mapas de tiles; o resto ele processa um por um, todo
   quadro. Agora:
   • RECORTE: imagens e sprites PARADOS do cenário (fora de grupos, que andam com a câmera normal) guardam a própria
     caixa; se a caixa está fora da vista da câmera (com folga), não são desenhados naquele quadro. Mexeu (posição,
     escala, giro, quadro) → a caixa deixa de valer até a próxima medição, então nada some por engano.
   • CELULAR (toque): a queda automática de qualidade gráfica (luz.js) age mais cedo — abaixo de 40 FPS por 3 s
     baixa um nível nesta sessão (no PC continua 26 FPS por 5 s); e telas de 120 Hz ficam limitadas a ~60 quadros/s.
   • MEMÓRIA DE VÍDEO (p216.115): no iPhone o Safari fechava a aba ("Um problema ocorreu repetidamente") — o jogo
     enviava TODAS as imagens para a placa de vídeo já no carregamento (~800 MB no menu, ~1 GB no Refúgio: chefes,
     cinemáticas, folhas de todos os 14 heróis, livro, códice…). Agora uma imagem só vai para a placa de vídeo na
     primeira vez que é desenhada, e a que fica 25 s sem ser desenhada sai de lá (a imagem original continua guardada
     e volta na hora se for usada de novo). window.__noTexEvict = 1 desliga a remoção.                                                    */
{
  const TOUCH = (() => { try { return matchMedia("(pointer:coarse)").matches || navigator.maxTouchPoints > 0 && /Android|iPhone|iPad|Mobile/i.test(navigator.userAgent) } catch (e) { return !1 } })();
  if (TOUCH) { window.__gfxMinFps = window.__gfxMinFps || 40; window.__gfxDropMs = window.__gfxDropMs || 3000 }
  const M = 48, GO = j.GameObjects;
  for (const C of [GO.Image, GO.Sprite]) {
    const P = C?.prototype; if (!P || P.__cull) continue;
    const W0 = P.willRender;
    P.willRender = function (cam) {
      const b = this.__cb;
      if (b && !window.__noCull && this.x === b[4] && this.y === b[5] && this.scaleX === b[6] && this.scaleY === b[7] && this.rotation === b[8] && this.frame === b[9]) {
        const v = cam.worldView;
        if (b[2] < v.x - M || b[0] > v.x + v.width + M || b[3] < v.y - M || b[1] > v.y + v.height + M) return !1;
      }
      return W0.call(this, cam);
    };
    P.__cull = 1;
  }
  /* mede as caixas (só o que está solto na cena, rolando junto com a câmera) */
  const scan = (S) => {
    const L = S.children?.list; if (!L) return;
    for (let i = 0; i < L.length; i++) {
      const o = L[i];
      if (!(o instanceof GO.Image || o instanceof GO.Sprite) || o.scrollFactorX !== 1 || o.scrollFactorY !== 1 || o.parentContainer || o.__noCull) continue;
      const b = o.__cb;
      if (b && o.x === b[4] && o.y === b[5] && o.scaleX === b[6] && o.scaleY === b[7] && o.rotation === b[8] && o.frame === b[9]) continue;
      try { const r = o.getBounds(); o.__cb = [r.x, r.y, r.right, r.bottom, o.x, o.y, o.scaleX, o.scaleY, o.rotation, o.frame] } catch (e) { o.__cb = null }
    }
  };
  const hook = () => {
    const g = window.__DED_GAME; if (!g?.events) return setTimeout(hook, 400);
    let t = 0;
    /* celular com tela de 90/120 Hz: o jogo tentava 120 quadros por segundo (dobro de trabalho, esquenta e engasga);
       limitado a ~60 */
    /* p216.116: o limitador do Phaser repassava ao jogo o tempo que sobrava E guardava a mesma sobra para o próximo
       quadro — o tempo contava em dobro e o jogo ficava ~1,5× ACELERADO no celular. Agora: a sobra é zerada (o jogo
       recebe exatamente o tempo real) e o limite só liga se a tela realmente roda acima de 100 Hz. */
    try {
      const L = g.loop;
      L.stepLimitFPS = function (s) {
        this.now = s; let r = Math.max(0, s - this.lastTime); this.rawDelta = r; this.time += r;
        this.delta += r; s >= this.nextFpsUpdate && this.updateFPS(s); this.framesThisSecond++;
        if (this.delta >= this._limitRate) { const d = Math.min(this.delta, this._min || 200); this.delta = 0; this.callback(s, d) }
        this.lastTime = s; this.frame++;
      };
      if (TOUCH && !window.__noFpsCap) {
        let n = 0; const t0 = performance.now(), probe = () => { if (++n < 120) return requestAnimationFrame(probe); const hz = n * 1000 / (performance.now() - t0); window.__rafHz = Math.round(hz); hz > 100 && L.setFPSLimit(62) };
        setTimeout(() => requestAnimationFrame(probe), 3000);
      }
    } catch (e) {}
    g.events.on("poststep", (time, d) => {
      if ((t -= d) > 0) return; t = 400;
      for (const k of ["Game", "Hub", "ArcticPrologue", "ReturnJourney", "Traversal"]) { try { const S = g.scene.getScene(k); if (S?.sys?.isActive()) { scan(S); /Prologue|Journey/.test(k) && __camCull(S) } } catch (e) {} }   // p216.412: prólogo e volta também (desenhavam ~2.700 peças por quadro)
    });
  };
  hook();
}
/* memória de vídeo: envio na primeira vez que a textura é usada + remoção das que ficaram paradas */
{
  const Wr = j.Renderer?.WebGL?.Wrappers, TW = Wr?.WebGLTextureWrapper?.prototype, UW = Wr?.WebGLTextureUnitsWrapper?.prototype;
  if (TW && UW && !TW.__lazy) {
    const isSrc = (p) => typeof HTMLImageElement !== "undefined" && p instanceof HTMLImageElement || typeof ImageBitmap !== "undefined" && p instanceof ImageBitmap;
    const C0 = TW.createResource;
    TW.createResource = function () {
      if (!window.__noLazyTex && !this.isRenderTexture && isSrc(this.pixels) && !this.__made) { this.__ev = 1; window.__texLive && window.__texLive.add(this); return }
      this.__made = 1; this.__ev = 0;
      return C0.apply(this, arguments);
    };
    let tick = 0; const live = window.__texLive = new Set();
    const B0 = UW.bind;
    UW.bind = function (o, a, n, s) {
      if (o) {
        o.__lu = tick;
        if (o.__ev && o.renderer) { o.__ev = 0; o.__made = 1; live.add(o); try { C0.call(o) } catch (e) {} if (a !== 0) this.units[0] = void 0 }
      }
      return B0.apply(this, arguments);
    };
    TW.__lazy = 1;
    /* trocar o filtro (pixel art = NEAREST) de uma textura que ainda não foi enviada só anota; antes isso a enviava inteira */
    const RP = j.Renderer?.WebGL?.WebGLRenderer?.prototype;
    if (RP && !RP.__lazyF) {
      const F0 = RP.setTextureFilter;
      RP.setTextureFilter = function (w, f) { if (w?.__ev) { const gl = this.gl, m = f === 0 ? gl.LINEAR : gl.NEAREST; w.minFilter = w.magFilter = m; return this } return F0.apply(this, arguments) };
      RP.__lazyF = 1;
    }
    /* a cada 5 s: tira da placa de vídeo o que não foi desenhado nos últimos 25 s (só imagens/canvas comuns) */
    const hookT = () => {
      const g = window.__DED_GAME; if (!g?.events) return setTimeout(hookT, 500);
      g.events.on("poststep", () => { tick = g.loop.frame });
      setInterval(() => {
        try {
          if (window.__noTexEvict || document.visibilityState !== "visible") return;
          const R = g.renderer, gl = R?.gl; if (!gl || gl.isContextLost()) return;
          const units = R.glTextureUnits?.units || [], idle = (window.__texIdleS || 25) * Math.max(30, g.loop.actualFps || 60);
          for (const w of live) {
            if (!w.renderer) { live.delete(w); continue }
            if (w.__ev || w.isRenderTexture || !w.webGLTexture || units.includes(w)) continue;
            const p = w.pixels; if (!(isSrc(p) || p instanceof HTMLCanvasElement)) continue;
            if (tick - (w.__lu ?? 0) < idle || w.width * w.height < 128 * 128) continue;
            gl.deleteTexture(w.webGLTexture); w.webGLTexture = null; w.__ev = 1;
          }
        } catch (e) {}
      }, 5000);
    };
    hookT();
    /* canvas também entram na lista (texturas derivadas das armaduras, textos grandes) */
    const C1 = TW.createResource;
    TW.createResource = function () { const r = C1.apply(this, arguments); try { this.webGLTexture && !this.isRenderTexture && live.add(this) } catch (e) {} return r };
  }
}
/* p216.391: flocos de neve e areia ao vento — eram ~250 formas geométricas criadas, animadas e destruídas sem parar.
   Agora são imagens reaproveitadas (desenhadas juntas) movidas por uma só rotina. */
function __fleck(S, x, y, w, h, col) {
  const T = S.textures; if (!T.exists("fk-dot")) { const c = T.createCanvas("fk-dot", 16, 16), g = c.getContext(); g.fillStyle = "#fff"; g.beginPath(); g.arc(8, 8, 8, 0, 7); g.fill(); c.refresh(); const b = T.createCanvas("fk-bar", 4, 4), q = b.getContext(); q.fillStyle = "#fff"; q.fillRect(0, 0, 4, 4); b.refresh() }
  if (!S.__fk) { const K = S.__fk = { on: [], off: [] }, up = (_, ms) => { const L = K.on; for (let i = L.length - 1; i >= 0; i--) { const c = L[i]; if (!c.active) { L[i] = L[L.length - 1]; L.pop(); continue } c.x += c.__vx * ms; c.y += c.__vy * ms; if ((c.__t -= ms) <= 0) { c.setVisible(!1); K.off.push(c); L[i] = L[L.length - 1]; L.pop() } } };
    S.events.on("update", up); S.events.once("shutdown", () => { S.events.off("update", up); S.__fk = null }) }
  let c; while ((c = S.__fk.off.pop()) && !c.active); if (!c) { c = S.add.image(0, 0, "fk-dot"); c.__lzSkip = 1 }
  return c.setTexture(h ? "fk-bar" : "fk-dot").setPosition(x, y).setDisplaySize(h ? w : w * 2, h || w * 2).setTint(col).setRotation(0).setVisible(!0);
}
function __fleckGo(S, c, x, y, ms) { c.__vx = (x - c.x) / ms; c.__vy = (y - c.y) / ms; c.__t = ms; c.__culled = !1; S.__fk.on.push(c) }
/* p216.457: as Catacumbas e as fases de missão não estavam na lista de mapas por fase: entrar nelas baixava e guardava os mapas de TODAS as
   outras (uns 165 MB de imagens). Nenhuma usa esses mapas (medido fase a fase); só o Coliseu usa as árvores da Floresta. */
try { for (const k of ["catacombs", "cripta", "bruxa", "rio2", "mansao", "industrial", "kagoshima", "mata", "dunmere", "irkal", "severin"]) __LZ_LV[k] ||= []; __LZ_LV.coliseu ||= ["frt"] } catch (e) {}
/* p216.457: cada região de missão deixava a própria arte na memória depois da visita (60 a 130 MB cada; quem passava por todas somava uns 670 MB).
   Agora, ao entrar em outra fase ou no Refúgio, a arte das regiões que não servem ali é solta, com as animações dela; na volta, a própria região
   a carrega de novo. O que veio do menu (usado em todo lugar) nunca sai. */
{ const R = { kg: ["kagoshima"], mt: ["mata", "dunmere"], mto: ["mata"], up: ["dunmere", "irkal", "severin"], ik: ["irkal"], sv: ["severin"], mb: ["mansao", "industrial"], rmb: ["rio2"], ci: ["industrial"] }; let base = null;
  const solta = (S, lv) => { try { base ||= new Set(S.textures.getTextureKeys()); if (typeof __texFree !== "function") return;
    __texFree(S, t => { if (base.has(t)) return !1; if (t.startsWith("rfm-")) return !lv || !t.startsWith("rfm-" + lv + "-"); const i = t.indexOf("-"), d = i > 0 && R[t.slice(0, i)]; return !!d && !d.includes(lv) }) } catch (e) { console.warn("[memória] regiões", e) } };
  const P0 = Sd.prototype.preload; Sd.prototype.preload = function () { const D = this.scene?.settings?.data || {}; solta(this, D.endless ? null : D.levelId ?? D.restore?.campaign?.levelId); return P0?.apply(this, arguments) };
  const P1 = Fl.prototype.preload; Fl.prototype.preload = function () { solta(this, null); return P1?.apply(this, arguments) } }
