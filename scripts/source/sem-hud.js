/* ── p216.292: opção SEM HUD e aba TOQUE só com toque ──────────────────────────────────────────────────────
   1) Configurações → GERAL → "MOSTRAR HUD" (settings.hud, padrão ligado). Desligado, a interface de jogo some
      (vida, mana, XP, ouro, minimapa, barra de habilidades, missão, selos, barra de chefe, nome da área) para
      jogar ou gravar com a tela limpa. Só some na hora de desenhar: tudo continua funcionando e clicável, e os
      menus, diálogos, avisos (camadas acima de 560) e os botões de toque continuam aparecendo; as dicas do tutorial
      e o aviso de "salvo" também somem.
   2) A aba TOQUE das Configurações só aparece quando o jogo está sendo usado por toque (__isTouch). */
{
  const HUD_MIN = 99, HUD_MAX = 560;
  const escondidos = [];
  const temToque = () => { try { return typeof __isTouch === "function" ? __isTouch() : ("ontouchstart" in window || (navigator.maxTouchPoints ?? 0) > 0) } catch (e) { return false } };
  const semHud = g => (g.registry.get("settings") || {}).hud === false;
  const liga = g => {
    if (!g || g.__semHud) return; g.__semHud = 1;
    g.events.on("prerender", () => {
      if (!semHud(g)) return;
      const esc = o => { o.visible = false; escondidos.push(o) };
      const S = g.scene.getScene("UI");
      if (S?.sys.isActive()) {
        const extra = [S.tutorialToast, S.saveMsg];
        for (const o of S.children.list)
          if (o.visible && ((o.depth >= HUD_MIN && o.depth < HUD_MAX && o !== S.damageFlash && !S.__toqueObjs?.has(o) && !(o.depth >= 395 && o.depth < 420)) || extra.includes(o))) esc(o);
      }
      // Refúgio: a HUD é um container fixo na tela (camada 9600) na própria cena; os botões INVENTÁRIO/START
      // (HubUI, 9900) só somem fora do toque, onde o teclado faz o mesmo.
      const Hb = g.scene.getScene("Hub");
      if (Hb?.sys.isActive()) for (const o of Hb.children.list) if (o.visible && o.scrollFactorX === 0 && o.depth >= 9600 && o.depth < 9700) esc(o);
      const Hu = g.scene.getScene("HubUI");
      if (Hu?.sys.isActive() && !temToque()) for (const o of Hu.children.list) if (o.visible && o.depth >= 9900 && o.depth < 9902) esc(o);
    });
    g.events.on("postrender", () => { for (const o of escondidos) o.visible = true; escondidos.length = 0 });
  };
  // botões de toque continuam visíveis (são controle, não HUD): guarda o que o Hd cria ao montar
  for (const nome of Object.getOwnPropertyNames(Hd.prototype)) {
    const f = Hd.prototype[nome];
    if (nome === "constructor" || typeof f !== "function") continue;
    Hd.prototype[nome] = function () {
      const S = this.scene, L = S?.children?.list; if (!L) return f.apply(this, arguments);
      const n0 = L.length, r = f.apply(this, arguments);
      if (L.length > n0) { const T = S.__toqueObjs || (S.__toqueObjs = new Set()); for (let i = n0; i < L.length; i++) T.add(L[i]) }  // novos entram no fim da lista
      return r;
    };
  }
  const espera = setInterval(() => { const g = globalThis.__DED_GAME; if (g?.events) { liga(g); clearInterval(espera) } }, 500);

  const abaToque = V => V.cats?.findIndex(c => c.keys[0] === "touchControls") ?? -1;
  const S0 = Vn.prototype.show;
  Vn.prototype.show = function () {
    const k = abaToque(this), on = temToque();
    this.__semToque = !on && k >= 0;
    const c = this.catT?.[k];
    if (c) { c.t.setVisible(on); if (c.z?.input) c.z.input.enabled = on }
    if (this.__semToque && this.cat === k) this.cat = 0;
    const r = S0.apply(this, arguments);
    if (this.__semToque && this.cat === k) this.setCat(0);
    return r;
  };
  const C0 = Vn.prototype.setCat;
  Vn.prototype.setCat = function (n) {
    const k = abaToque(this), L = this.cats.length;
    if (this.__semToque && ((n % L) + L) % L === k) n = n > this.cat ? k + 1 : k - 1;
    return C0.call(this, n);
  };
}
