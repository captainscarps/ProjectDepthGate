/* p216.355 — Fala do chefe antes da batalha.
   Quando o chefe aparece, o jogo pausa (como numa conversa), a barra de cinema desce, o chefe fala uma vez num balão com a voz
   monstruosa dele (saindo da posição dele — dialogo-espacial.js) e a luta começa. Toque/Espaço/Enter/botão pula.
   Uma vez por chefe e por save (nas mortes seguintes ele não repete). A Elyndra mantém as falas dela (ajustes.js).
   Dados e vozes: scripts/build_chefes_fala.py + scripts/chefes_falas.json. window.__noBossSpeech=1 desliga.
   p216.393: no coliseu de treino e no Modo Infinito os chefes não falam (nem as últimas palavras): a luta começa direto. */
{
  const DATA = {"FOREST_ENT": {"pt": "Minhas raízes beberam esta terra por mil invernos. Você é só uma folha seca, e o vento vai te levar.", "en": "My roots have drunk this soil for a thousand winters. You are only a dry leaf, and the wind will carry you away.", "es": "Mis raíces han bebido esta tierra por mil inviernos. Solo eres una hoja seca, y el viento te llevará.", "col": "#b6d98a"}, "FOX_WITCH": {"pt": "Você acordou meus mortos, pequeno herói. Valdrak sussurra seu nome há muito tempo. Chegue mais perto. Venha para a minha corte de ossos.", "en": "You woke my dead, little hero. Valdrak has whispered your name for a very long time. Come closer. Join my court of bones.", "es": "Has despertado a mis muertos, pequeño héroe. Valdrak susurra tu nombre desde hace mucho. Acércate. Ven a mi corte de huesos.", "col": "#c9a0ff"}, "WILD_ENT": {"pt": "Os marinheiros que ousaram me olhar ainda enfeitam esta praia. Venha, valente. Olhe nos meus olhos.", "en": "The sailors who dared look at me still decorate this shore. Come, brave one. Look into my eyes.", "es": "Los marineros que osaron mirarme aún adornan esta playa. Ven, valiente. Mírame a los ojos.", "col": "#9be0a8"}, "ANCIENT_COLOSSUS": {"pt": "Estas ruínas já foram um templo. Agora são o meu ninho de pedra. Todo herói que entrou aqui virou parede. Você será o próximo.", "en": "These ruins were a temple once. Now they are my stone nest. Every hero who came here became part of the wall. You will be next.", "es": "Estas ruinas fueron un templo. Ahora son mi nido de piedra. Todo héroe que entró aquí se volvió pared. Tú serás el próximo.", "col": "#d8c8a0"}, "RIVER_TENGU": {"pt": "Ladrão de vento, invasor do meu rio! Minhas asas cortam mais fundo que a sua lâmina. Corra, se tiver coragem.", "en": "Thief of wind, trespasser in my river! My wings cut deeper than your blade. Run, if you have the courage.", "es": "¡Ladrón del viento, intruso en mi río! Mis alas cortan más hondo que tu espada. Corre, si tienes valor.", "col": "#ff9a8a"}, "ANHANGA": {"pt": "As almas desta mata são minhas. Cada uma que você ferir volta para cobrar. Aqui, quem caça vira caça.", "en": "The souls of this forest are mine. Every one you wound returns to collect. Here, the hunter becomes the prey.", "es": "Las almas de este bosque son mías. Cada una que hieras vuelve a cobrar. Aquí, el cazador se vuelve presa.", "col": "#ffb070"}, "BOIUNA": {"pt": "Envenenaram o meu rio, e a água lembrou. Agora o rio vem cobrar. Cada gota é a minha fúria.", "en": "They poisoned my river, and the water remembered. Now the river collects. Every drop is my fury.", "es": "Envenenaron mi río, y el agua lo recordó. Ahora el río viene a cobrar. Cada gota es mi furia.", "col": "#7fe0b0"}, "ANUBIS": {"pt": "Mortal. A areia lembra cada passo seu. Seu coração será pesado aqui, e vai pesar menos que uma pena. Ajoelhe-se, ou seja enterrado com os outros.", "en": "Mortal. The sand remembers every step you take. Your heart will be weighed here, and it will be found light. Kneel, or be buried with the rest.", "es": "Mortal. La arena recuerda cada paso que das. Tu corazón será pesado aquí, y pesará menos que una pluma. Arrodíllate, o serás enterrado con los demás.", "col": "#ffd36a"}, "IRON_GOLEM": {"pt": "Intruso. A fenda não é sua. Fui forjado para esmagar, e não conheço outra coisa.", "en": "Intruder. The rift is not yours. I was forged to crush, and I know nothing else.", "es": "Intruso. La grieta no es tuya. Fui forjado para aplastar, y no conozco otra cosa.", "col": "#c0c8d0"}, "FRANKY": {"pt": "Franky foi costurado com pedaços de mortos e deixado no escuro. Agora Franky devolve a dor, um osso de cada vez.", "en": "Franky was stitched together from the dead and left in the dark. Now Franky gives the pain back, one bone at a time.", "es": "Franky fue cosido con pedazos de muertos y dejado en la oscuridad. Ahora Franky devuelve el dolor, hueso por hueso.", "col": "#9cbf5a"}, "MAGMA_TITAN": {"pt": "Eu sou o coração desta montanha. Cada batida minha é uma erupção. Sinta o calor, pequeno. Será a última coisa que você vai sentir.", "en": "I am the heart of this mountain. Every beat of mine is an eruption. Feel the heat, little one. It will be the last thing you feel.", "es": "Soy el corazón de esta montaña. Cada latido mío es una erupción. Siente el calor, pequeño. Será lo último que sientas.", "col": "#ff8a3a"}, "PALE_DRAGON": {"pt": "Nasci dentro da pedra, entre lava e escuridão. O céu desta caldeira é meu. Olhe as cinzas em que você vai se tornar.", "en": "I was born inside the stone, between lava and darkness. The sky of this caldera is mine. Look at the ashes you will become.", "es": "Nací dentro de la piedra, entre lava y oscuridad. El cielo de esta caldera es mío. Mira las cenizas en que te convertirás.", "col": "#e0d0c0"}, "DRAGON_ANCIENT": {"pt": "Queimei reinos antes de os seus avós nascerem. O seu fogo é uma faísca. Venha ver o que sobra quando um mundo acaba.", "en": "I burned kingdoms before your grandparents were born. Your fire is a spark. Come and see what remains when a world ends.", "es": "Quemé reinos antes de que nacieran tus abuelos. Tu fuego es una chispa. Ven a ver lo que queda cuando un mundo termina.", "col": "#ff8a5a"}, "REAPER": {"pt": "Espero por você desde o seu primeiro suspiro. Todo nome chega ao meu livro. Hoje é o seu.", "en": "I have waited for you since your first breath. Every name reaches my book. Today it is yours.", "es": "Te espero desde tu primer suspiro. Todo nombre llega a mi libro. Hoy es el tuyo.", "col": "#b8c0d8"}, "ABYSS_GUARDIAN": {"pt": "Ninguém sai do abismo. Estes corredores são o meu labirinto, e o eco dos perdidos é a minha canção. Venha. Eu gosto da perseguição.", "en": "No one leaves the abyss. These halls are my labyrinth, and the echo of the lost is my song. Come. I love the chase.", "es": "Nadie sale del abismo. Estos pasillos son mi laberinto, y el eco de los perdidos es mi canción. Ven. Me gusta la persecución.", "col": "#ff9a6a"}, "SEREIA_A": {"pt": "Ouça, marinheiro. O mar canta e a fenda responde. Pare de lutar… e afunde.", "en": "Listen, sailor. The sea sings and the rift answers. Stop fighting… and sink.", "es": "Escucha, marinero. El mar canta y la grieta responde. Deja de luchar… y húndete.", "col": "#8fd8ff"}, "SEREIA_B": {"pt": "Minha irmã canta, e eu rasgo. Você não vai gostar do que vem depois da canção.", "en": "My sister sings, and I tear. You will not like what comes after the song.", "es": "Mi hermana canta, y yo desgarro. No te gustará lo que viene después de la canción.", "col": "#ff8aa8"}, "CASTLE_LORD": {"pt": "Vi o primeiro portal se abrir. Verei o último se fechar. Você é um grão de areia no meu olhar. Tente me fazer piscar.", "en": "I watched the first portal open. I will watch the last one close. You are a grain of sand in my gaze. Try to make me blink.", "es": "Vi abrirse el primer portal. Veré cerrarse el último. Eres un grano de arena en mi mirada. Intenta hacerme parpadear.", "col": "#ffc8ff"}, "DG_ESMERALDA": {"pt": "Meu fogo verde não se apaga com água. Corra, e eu chamo isso de caçada.", "en": "My green fire does not die in water. Run, and I will call it a hunt.", "es": "Mi fuego verde no se apaga con agua. Corre, y yo lo llamaré cacería.", "col": "#7aff9a"}, "DG_ABISSAL": {"pt": "A luz nunca chegou onde eu nasci. Hoje ela morre com você.", "en": "Light never reached where I was born. Today it dies with you.", "es": "La luz nunca llegó donde nací. Hoy muere contigo.", "col": "#c08aff"}, "DG_SAFIRA": {"pt": "O céu antes da tempestade tem a minha cor. Você é o trovão que eu vim apagar.", "en": "The sky before the storm has my color. You are the thunder I came to put out.", "es": "El cielo antes de la tormenta tiene mi color. Tú eres el trueno que vine a apagar.", "col": "#8ac8ff"}, "DG_DOURADO": {"pt": "Tudo o que brilha aqui é meu. Os seus ossos também vão brilhar.", "en": "Everything that shines here is mine. Your bones will shine too.", "es": "Todo lo que brilla aquí es mío. Tus huesos también brillarán.", "col": "#ffd84a"}, "LAVA_GOLEM": {"pt": "Acordei com as brasas. Sou o fogo que a montanha esqueceu de apagar. Queime.", "en": "I woke with the embers. I am the fire the mountain forgot to put out. Burn.", "es": "I woke with the embers. I am the fire the mountain forgot to put out. Burn.", "col": "#ff8a3a"}, "FROST_WARDEN": {"pt": "Guardo este silêncio congelado há dez mil invernos. Fique, e o gelo cuidará de você.", "en": "I have guarded this frozen silence for ten thousand winters. Stay, and the ice will keep you.", "es": "I have guarded this frozen silence for ten thousand winters. Stay, and the ice will keep you.", "col": "#a8e0ff"}, "CTHULHU": {"pt": "Dormi sob as ondas antes de suas estrelas acenderem. A maré trouxe você ao meu sonho. Agora desperte… e afogue-se.", "en": "I slept beneath the waves before your stars were lit. The tide brought you into my dream. Now wake, and drown.", "es": "I slept beneath the waves before your stars were lit. The tide brought you into my dream. Now wake, and drown.", "col": "#7fe0b0"}, "BEHOLDER": {"pt": "Todos os meus olhos contaram seus pecados. Agora todos estão abertos. Não pisque.", "en": "Every one of my eyes has counted your sins. Now they are all open. Do not blink.", "es": "Every one of my eyes has counted your sins. Now they are all open. Do not blink.", "col": "#e0a0ff"}, "CERBERUS": {"pt": "Três gargantas, uma só fome. Os portões do inferno são meus, e você bateu à porta errada.", "en": "Three throats, one hunger. The gates of hell are mine, and you have knocked on the wrong door.", "es": "Three throats, one hunger. The gates of hell are mine, and you have knocked on the wrong door.", "col": "#ff6a4a"}, "SATYR_SISTER_1": {"pt": "Meus espinhos esperaram muito tempo pelo seu sangue, pequeno caçador. Chegue mais perto. Deixe as sarças te beijarem.", "en": "My thorns have waited a long season for your blood, little hunter. Come closer. Let the briars kiss you.", "es": "My thorns have waited a long season for your blood, little hunter. Come closer. Let the briars kiss you.", "col": "#b0e07a"}, "SATYR_SISTER_2": {"pt": "Os espinhos da minha irmã furam, mas meus chifres quebram. Sirvo à sombra da floresta, e esta noite ela tem fome.", "en": "My sister's thorns pierce, but my horns break. I serve the shadow of the forest, and tonight it hungers.", "es": "My sister's thorns pierce, but my horns break. I serve the shadow of the forest, and tonight it hungers.", "col": "#c090ff"}};
  if (DATA && !window.__bsOn) {
    window.__bsOn = 1;
    const seen = (window.__bsSeen = window.__bsSeen || {});
    const mute = (S) => !!(window.__noBossSpeech || S?.__cl || S?.levelId === "coliseu" || S?.levelId === "kagoshima" || S?.levelId === "mata" || S?.levelId === "dunmere" || S?.levelId === "irkal" || S?.levelId === "severin" || S?.level?.endless || S?.mode === "endless" || S?.game?.registry?.get?.("mode") === "endless");
    const SLOW = { DRAGON_ANCIENT: 1, PALE_DRAGON: 1, FROST_WARDEN: 1 };     // têm cena de chegada: esperam o aviso "boss:spawned"
    const L3 = (d) => { try { return __L3(d.pt, d.en, d.es) } catch (e) { return d.pt } };
    const idOf = (S, b) => String(S.slot ?? S.game?.registry?.get?.("slot") ?? "") + "|" + String(S.game?.registry?.get?.("mode") || "") + "|" + b.typeKey;
    const live = (S) => !!(S?.sys?.isActive?.() && S.state === "playing" && S.player && !S.player.dead && !S.game?.registry?.get?.("cutscene"));

    function speakOne(S, b, done) {
      const d = DATA[b.typeKey], text = L3(d), col = d.col || "#ffd2a8";
      let fin = false, bub = null, upd = null, tmr = null, keyH = null, ptrH = null, padPrev = false;
      const name = String(b.data_?.name || "");
      const cleanup = () => {
        try { S.events.off("update", upd) } catch (e) {}
        try { S.input.keyboard.off("keydown", keyH) } catch (e) {}
        try { S.input.off("pointerdown", ptrH) } catch (e) {}
        clearTimeout(tmr);
        try { const t = bub; bub = null; t && S.tweens.add({ targets: t, alpha: 0, duration: 260, onComplete: () => t.destroy() }) } catch (e) {}
      };
      const finish = (skip) => {
        if (fin) return; fin = true;
        if (skip) { try { window.__dubStop?.() } catch (e) {} }
        try { window.__spk?.end?.(skip ? "pular" : "fim") } catch (e) {}
        cleanup(); setTimeout(() => done(), skip ? 80 : 420);
      };
      /* balão: nome + texto que aparece junto com a voz */
      try {
        const bg = S.add.graphics(), nm = S.add.text(0, 0, name.toUpperCase(), { fontFamily: "Georgia, serif", fontStyle: "bold", fontSize: "8px", color: col, stroke: "#0a0608", strokeThickness: 3 }).setResolution(2);
        const tx = S.add.text(0, 0, text, { fontFamily: "Georgia, 'Times New Roman', serif", fontStyle: "italic", fontSize: "9px", color: "#f6ecd8", stroke: "#0a0608", strokeThickness: 3, wordWrap: { width: 196 }, lineSpacing: 2 }).setResolution(2);
        const w = Math.max(tx.width, nm.width) + 16, h = tx.height + nm.height + 16;
        bg.fillStyle(0x0a0608, .82).fillRoundedRect(0, 0, w, h, 6).lineStyle(1.5, Phaser.Display.Color.HexStringToColor(col).color, .9).strokeRoundedRect(0, 0, w, h, 6);
        nm.setPosition(8, 6); tx.setPosition(8, 8 + nm.height); tx.setText("");
        bub = S.add.container(0, 0, [bg, nm, tx]).setDepth(9600).setAlpha(0); bub.__w = w; bub.__h = h;
        S.tweens.add({ targets: bub, alpha: 1, duration: 260 });
        let cur = 0, t0 = performance.now();
        upd = () => {
          if (fin || !bub) return;
          const cam = S.cameras.main, v = cam.worldView, hh = b.displayHeight ?? 60;
          let x = v.x + (v.width - w) / 2, y = v.bottom - h - v.height * .26;   // faixa de legenda embaixo: nunca cobre o HUD de cima nem a cabeça de chefes enormes
          x = Math.max(v.x + 6, Math.min(v.right - w - 6, x)); y = Math.max(v.y + v.height * .3, Math.min(v.bottom - h - v.height * .2, y));
          bub.setPosition(x, y);
          const step = Math.max(1, Math.round((performance.now() - t0) / 1000 * 22) - cur);
          cur = window.__dubType ? window.__dubType(text, cur, 1 + Math.floor(step / 3)) : Math.min(text.length, cur + 1);
          tx.setText(text.slice(0, cur));
          try { const gp = (navigator.getGamepads?.() || [])[0], pr = !!gp?.buttons?.some(q => q.pressed); if (pr && !padPrev && performance.now() - t0 > 700) finish(true); padPrev = pr } catch (e) {}
        };
        S.events.on("update", upd);
      } catch (e) { console.warn("[chefe-fala] balão", e) }
      /* pular */
      const t0 = performance.now();
      keyH = (ev) => { if (performance.now() - t0 > 500 && /^(Space|Enter|Escape|KeyE)$/.test(ev?.code || "")) finish(true) };
      ptrH = () => { if (performance.now() - t0 > 700) finish(true) };
      try { S.input.keyboard.on("keydown", keyH); S.input.on("pointerdown", ptrH) } catch (e) {}
      /* voz: sai da posição do chefe (cine = a distância não corta, só o pan) */
      let voiced = false;
      try {
        if (window.__dubHas?.(text)) {
          voiced = true; window.__spk?.begin({ scene: S, id: "boss:" + b.typeKey, get: () => b, cine: true });
          __dub(text, (ok) => { if (!ok) { voiced = false; tmr = setTimeout(() => finish(false), Math.min(9000, 1800 + text.length * 55)) } else finish(false) });
        }
      } catch (e) { voiced = false }
      const dur = (window.__dubDur?.(text) || 0) * 1000;
      tmr = setTimeout(() => finish(false), voiced ? Math.max(4000, dur + 3500) : Math.min(9000, 1800 + text.length * 55));
      const cut = () => { if (!fin) { fin = true; try { window.__dubStop?.() } catch (e) {} cleanup(); done(true) } };
      S.events.once("shutdown", cut); S.game.events.once("state:gameover", cut);   // caiu no meio da fala: as faixas de cinema saem de cima dos botões
    }

    /* o chefe precisa aparecer ANTES de falar: espera ele ficar visível e leva a câmera até ele; depois devolve ao herói */
    function focus(S, b, cb) {
      try {
        const cam = S.cameras.main; let tries = 0;
        if (!S.__bsCam) S.__bsCam = { f: cam._follow, lx: cam.lerp.x, ly: cam.lerp.y, ox: cam.followOffset.x, oy: cam.followOffset.y };
        const go = () => {
          if (!S.sys?.isActive?.() || !b.active || b.dead) return cb();
          if ((b.visible === false || b.alpha < .5) && tries++ < 24) return setTimeout(go, 150);
          const v = cam.worldView, mx = v.width * .2, my = v.height * .2;
          if (b.x > v.x + mx && b.x < v.right - mx && b.y > v.y + my && b.y < v.bottom - my) return intro(S, b, cb);
          cam.stopFollow(); cam.pan(b.x, b.y, 700, "Sine.easeInOut", true);
          setTimeout(() => intro(S, b, cb), 800);
        };
        go();
      } catch (e) { cb() }
    }
    /* rugido de entrada (chefes HD): toca a animação "intro" e só então começa a fala */
    function intro(S, b, cb) {
      try {
        const a = S.anims.get(`${b.data_?.texture}-intro`);
        if (!a || !a.frames.length || b.dead) return setTimeout(cb, 250);
        const ms = a.frames.length / a.frameRate * 1e3;
        b.play(a.key, true); b.__bgUntil = S.time.now + ms + 150;
        setTimeout(cb, ms + 200);
      } catch (e) { cb() }
    }
    function unfocus(S) {
      try {
        const c = S.__bsCam; if (!c) return; S.__bsCam = null;
        const cam = S.cameras.main; cam.stopFollow(); cam.pan(S.player.x, S.player.y, 450, "Sine.easeInOut", true);
        setTimeout(() => { try { cam.startFollow(c.f || S.player, cam.roundPixels, c.lx, c.ly, c.ox, c.oy) } catch (e) {} }, 480);
      } catch (e) {}
    }

    function run(S, list) {
      S.__bsBusy = true;
      const was = { ui: !!S.uiOpen, ph: !!S.physics?.world?.isPaused };
      const ui = S.scene.get?.("UI"); let bars = [];
      try {
        const w = _, h = st, bh = Math.round(h * .085);
        for (const top of [true, false]) { const r = ui.add.rectangle(w / 2, top ? -bh / 2 : h + bh / 2, w * 1.1, bh, 0, 1).setDepth(9650); bars.push(r); ui.tweens.add({ targets: r, y: top ? bh / 2 : h - bh / 2, duration: 380, ease: "Sine.easeOut" }) }
      } catch (e) { bars = [] }
      S.uiOpen = true; try { S.physics.pause(); S.player.setVelocity(0, 0); list.forEach(b => b.setVelocity?.(0, 0)) } catch (e) {}
      try { S.game.events.emit("boss:speech", true) } catch (e) {}
      const end = (gone) => {
        S.__bsBusy = false; unfocus(S);
        try { bars.forEach(r => { const up = r.y < 100; ui.tweens.add({ targets: r, y: up ? -r.height : r.y + r.height, duration: 300, onComplete: () => r.destroy() }) }) } catch (e) {}
        if (gone) return;
        S.uiOpen = was.ui; try { was.ph || S.physics.resume() } catch (e) {}
        try { S.game.events.emit("boss:speech", false) } catch (e) {}
      };
      const next = (i) => {
        if (S.state !== "playing" || S.player?.dead) return end(true);
        if (i >= list.length) return end(false);
        const b = list[i]; if (!b || b.dead || !S.sys?.isActive?.()) return next(i + 1);
        focus(S, b, () => speakOne(S, b, (gone) => gone ? end(true) : next(i + 1)));
      };
      next(0);
    }

    function trigger(S, tries) {
      try {
        if (mute(S) || !S?.sys?.isActive?.() || S.__bsBusy) return;
        const L = (S.__bsL || []).filter(b => b && b.active !== false && !b.dead && DATA[b.typeKey] && !seen[idOf(S, b)]);
        if (!L.length) return;
        if (!live(S) || S.uiOpen) { if ((tries | 0) < 8) S.time.delayedCall(600, () => trigger(S, (tries | 0) + 1)); return }
        S.__bsL = []; L.forEach(b => seen[idOf(S, b)] = 1);
        run(S, L);
      } catch (e) { console.warn("[chefe-fala]", e) }
    }

    /* registra os chefes que nascem e espera o aviso de início da luta */
    { const SB = Sd.prototype.spawnBoss; Sd.prototype.spawnBoss = function (key) {
        const r = SB.apply(this, arguments);
        try { const S = this; if (mute(S)) return r; (S.__bsL ||= []);
          for (const b of [S.boss, S.boss2]) if (b && DATA[b.typeKey] && !S.__bsL.includes(b)) S.__bsL.push(b);
          if (!S.__bsHook) { S.__bsHook = 1;
            const on = () => S.time.delayedCall(450, () => trigger(S)); S.game.events.on("boss:spawned", on);
            S.events.once("shutdown", () => { S.game.events.off("boss:spawned", on); S.__bsHook = 0; S.__bsBusy = false; S.__bsL = [] }) }
          S.time.delayedCall(SLOW[key] ? 11000 : 1800, () => trigger(S));
        } catch (e) { console.warn("[chefe-fala] spawn", e) }
        return r } }

    /* as falas curtas antigas (só texto) dos chefes que ganharam fala completa saem; as últimas palavras ficam */
    try { if (typeof __bossLine === "function" && !__bossLine.__bs) { const BL0 = __bossLine;
        __bossLine = function (S, key, k) { if (S?.__cl || S?.levelId === "coliseu") return; if (k === 0 && DATA[key] && !window.__noBossSpeech && typeof __BLINES === "object" && __BLINES[key]) { const L = __BLINES[key], sv = L[0]; L[0] = null; try { return BL0.apply(this, arguments) } finally { L[0] = sv } } return BL0.apply(this, arguments) };
        __bossLine.__bs = 1 } } catch (e) {}
  }
}
