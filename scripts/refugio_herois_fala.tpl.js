/* ══ Refúgio: os outros heróis falam (voz em inglês de cada classe) e variam as falas ══
   Antes só aparecia um balão ("NOME: texto") que nunca casava com a dublagem. Agora cada herói:
   1ª conversa = quem ele é; depois sorteia entre a fala de depois do portal dele, comentários sobre o ÚLTIMO portal
   que você acabou de concluir e frases soltas — nunca repete a mesma duas vezes seguidas. Gerado por scripts/build_refugio_herois.py. */
{
  const DATA = /*__DATA__*/null;
  const LANG = () => { try { const l = Kt?.("lang") ?? localStorage.getItem("lang"); return l === "es" ? "es" : l === "en" ? "en" : null } catch (e) { return null } };
  const slotOf = S => S.fromForest ? S.retSlot : (S.game.registry.get("save:slot") ?? 1);
  const lastPortal = S => {
    const sl = slotOf(S); let done = [], seen = null, last = null;
    try { done = JSON.parse(localStorage.getItem("depthgate:portals:slot_" + sl) || "[]") } catch (e) {}
    try { seen = JSON.parse(localStorage.getItem("depthgate:hubseen:slot_" + sl) || "null") } catch (e) {}
    try { last = localStorage.getItem("depthgate:lastportal:slot_" + sl) } catch (e) {}
    try {
      if (Array.isArray(seen)) { const nw = done.filter(x => !seen.includes(x)); if (nw.length) { last = nw[nw.length - 1]; localStorage.setItem("depthgate:lastportal:slot_" + sl, last) } }
      localStorage.setItem("depthgate:hubseen:slot_" + sl, JSON.stringify(done));
    } catch (e) {}
    return done.includes(last) ? last : null;
  };
  const show = (S, h, line, color) => {
    const L3 = __L3, txt = L3(line.pt, line.en, line.es); let d = 3600 + Math.min(2400, txt.length * 30), voiced = !1;
    try {
      if (window.__dub && window.__dubHas?.(line.pt)) {
        window.__currentSpeaker = h.id; window.__spk?.begin({ scene: S, id: h.id, get: () => h }); const r = window.__dub(line.pt); voiced = r !== !1;
        const vd = window.__dubDur?.(line.pt); if (vd && isFinite(vd)) d = Math.max(d, Math.round(vd * 1000 + 700));
        setTimeout(() => { if (window.__currentSpeaker === h.id) window.__currentSpeaker = null }, 700);
      }
    } catch (e) {}
    S.__say(h.x, h.y - 40, `${(__HN[h.id] ?? h.id).toUpperCase()}: ${txt}`, d, color, voiced ? null : (/ROGUE|MAGE|SHAMAN/.test(h.id) ? "female" : "male"));
  };
  Fl.prototype.__heroTalk = function (h) {
    h.face = { x: Math.sign(this.playerX - h.x) || 1, y: 0 };
    const st = (this.__hst ??= {}), s = (st[h.id] ??= { n: 0, rec: [] }), I = DATA.intro[h.id];
    if (!I) return;
    if (this.__lp === undefined) this.__lp = lastPortal(this);
    let pick, color = "#fff3c4";
    if (s.n === 0) pick = I.about;
    else {
      const pool = [];
      if (h.visited) pool.push({ l: I.after, g: 1 });
      pool.push({ l: I.about, w: 0 });
      if (this.__lp && DATA.portais[this.__lp]) for (const l of DATA.portais[this.__lp]) pool.push({ l, g: 0, w: 2 });
      for (const l of DATA.gerais) pool.push({ l, w: 1 });
      const cand = pool.filter(p => !s.rec.includes(p.l.pt)), arr = cand.length ? cand : pool, tot = arr.reduce((a, p) => a + (p.g === 1 ? 2 : (p.w ?? 1) || .3), 0);
      let r = Math.random() * tot; pick = arr[arr.length - 1];
      for (const p of arr) { r -= (p.g === 1 ? 2 : (p.w ?? 1) || .3); if (r <= 0) { pick = p; break } }
      if (pick.g === 1) color = "#b8f0a0"; else if (pick.g === 0) color = "#ffe08a";
      pick = pick.l;
    }
    s.n++; s.rec.push(pick.pt); if (s.rec.length > 4) s.rec.shift();
    show(this, h, pick, color);
  };
  window.__refHeroFala = { lastPortal };
}
