/* ══ Modo Horda (p216.387) ═════════════════════════════════════════════════════════════════════════════════════════════
   Segundo modo do quadro de batalha, na mesma arena do coliseu (coliseu.tpl.js).
   • O herói entra no nível 1, sem equipamento e sem habilidades. A Guardiã oferece as armas do Ferreiro que a classe usa e as seis armaduras
     da forja: escolhe uma de cada, que só existem ali dentro.
   • Dez hordas. Cada uma vencida vale 3 níveis (as cartas de habilidade dos níveis 1, 5, 10 e 15 abrem normalmente) e cura o herói.
   • A cada horda os inimigos ficam 2x mais fortes: 1,5x vida e 1,33x dano (1,5 · 1,33 = 2). O número deles também sobe, de 5 a 18.
   • Sem saque, XP, ouro, conquistas ou bestiário. Ao sair, o herói de verdade (nível, itens, habilidades, vida, poções) volta como estava.
   • No fim, a tela mostra se o desafio foi concluído, o tempo de luta e até onde o herói chegou. Recorde: <história>:arena → HORDA { h, t, w }. */
const __HD = { N: 10, up: 3, hp: 26, hpK: 1.5, dmg: 1.6, dmgK: 4 / 3, n: [5, 6, 7, 8, 9, 10, 12, 14, 16, 18], max: 10 };
/* [nome pt/en, comuns, líderes]; peso: vida e dano em relação ao inimigo médio da horda */
const __HDW = [
  ["Bando de goblins", "Goblin band", ["GOBLIN", "GOBLIN", "GOBLIN_ARCHER"], []],
  ["Mortos do campo de ossadas", "Dead of the boneyard", ["SKELETON", "SKELETON_ARCHER", "SKELETON_WARRIOR"], []],
  ["Saqueadores do gelo", "Frost raiders", ["FROST_GOBLIN", "FROST_GOBLIN_ARCHER", "ICE_SKELETON"], []],
  ["Assombração", "The haunting", ["GHOST", "SKELETON_SPEARMAN", "SKELETON_MAGE"], ["SKELETON_LEGIONARY"]],
  ["Orcs e trolls", "Orcs and trolls", ["ORC_WARRIOR", "ORC_WARRIOR", "GOBLIN_ASSASSIN"], ["TROLL", "CYCLOPS"]],
  ["Feras da neve", "Beasts of the snow", ["FROST_WOLF", "ICE_SKELETON", "FROST_GOBLIN_ARCHER"], ["YETI", "ICE_ELEMENTAL"]],
  ["Legião demoníaca", "Demon legion", ["DEMON", "DEMON_CASTER", "SHADOW_DEMON_1"], ["SHADOW_DEMON_2", "SHADOW_DEMON_2"]],
  ["Filhos do vulcão", "Children of the volcano", ["MB_ASH_SPIRIT", "MB_CINDER_STALKER", "MB_CRYSTAL_SAGE"], ["MB_MAGMA_BRUTE", "MB_METEORO"]],
  ["Ninhada dos dragões", "Dragon brood", ["DRAGON_WYRMLING", "HARPY", "DRAGON_PRIEST"], ["DRAGON_KNIGHT", "DRAGON_DRAKE"]],
  ["A última horda", "The last horde", ["SHADOW_DEMON_1", "DRAGON_WYRMLING_SHADOW", "ORC_WARRIOR", "MB_CINDER_STALKER"], ["DRAGON_KNIGHT", "MB_BASALT_COLOSSUS", "FROST_DEMON"]]];
const __HDR = { GOBLIN_ARCHER: .7, SKELETON_ARCHER: .7, FROST_GOBLIN_ARCHER: .7, SKELETON_MAGE: .7, GHOST: .7, DEMON_CASTER: .75, MB_CRYSTAL_SAGE: .8, DRAGON_PRIEST: .8, HARPY: .7, GOBLIN_ASSASSIN: .8, ORC_WARRIOR: 1.3, FROST_WOLF: 1.2, SKELETON_WARRIOR: 1.2 };
const __hdRec = S => __clRec(S).HORDA || { h: 0, t: 0, w: 0 };
const __hdHint = S => { const r = __hdRec(S); return r.w ? __cbL(`Concluído ${r.w === 1 ? "1 vez" : r.w + " vezes"}. Melhor tempo: ${__clTime(r.t)}`, `Completed ${r.w === 1 ? "once" : r.w + " times"}. Best time: ${__clTime(r.t)}`) : r.h ? __cbL(`Recorde: ${r.h} de ${__HD.N} hordas vencidas`, `Record: ${r.h} of ${__HD.N} hordes defeated`) : __cbL("Comece do nível 1 e resista a 10 hordas", "Start at level 1 and withstand 10 hordes") };

/* ───── quadro: escolha do modo ───── */
function __clModes(S, boss, horde, back) {
  __cbPanel(S, { id: "modos", title: __cbL("QUADRO DE BATALHA", "BATTLE BOARD"), sub: __cbL("Aqui nada se perde e nada se ganha, além da prática.", "Nothing is lost here and nothing is gained but practice."), back,
    items: [{ label: __cbL("Enfrente os chefes", "Face the bosses"), sub: __cbL("Lute de novo com quem já derrotou, inclusive no Modo Infinito", "Fight again those you have defeated, Endless Mode included") }, { label: __cbL("Modo Horda", "Horde Mode"), sub: __hdHint(S) }, { label: __cbL("Voltar", "Back"), sub: "" }],
    pick: i => i === 0 ? __clBoard(S, boss, () => __clModes(S, boss, horde, back)) : i === 1 ? horde() : back?.() });
}

/* ───── peças do Ferreiro ───── */
const __HD_ST = { damage: ["Dano", "Damage"], magicDamage: ["Poder mágico", "Magic power"], defense: ["Defesa", "Defense"], maxHp: ["Vida", "Health"], critChance: ["Chance de crítico", "Critical chance", "%"], blockChance: ["Chance de bloqueio", "Block chance", "%"], speed: ["Velocidade", "Speed"], maxMana: ["Recurso", "Resource"], cooldownReduction: ["Tempo de recarga", "Cooldown", "%", -1], lifesteal: ["Roubo de vida", "Life steal", "%"] };
function __hdStats(it) {
  const L = Object.entries(__HD_ST).filter(([k]) => it.stats?.[k]).map(([k, d]) => { const v = it.stats[k], n = d[2] && Math.abs(v) < 1 ? Math.round(v * 100) : v; return `${d[3] ? "-" : "+"}${n}${d[2] || ""} ${__cbL(d[0], d[1])}` }), a = it.slot === "weapon" && it.attackSpeed;
  a && L.push(a >= 1.15 ? __cbL("Golpes rápidos", "Fast strikes") : a <= .8 ? __cbL("Golpes lentos", "Slow strikes") : __cbL("Ritmo equilibrado", "Balanced pace")); return L;
}
/* só entram no cálculo do herói os atributos que o jogo usa: os "Add" viram o atributo de verdade, a recarga volta a ser fração, e o bloqueio
   só vale para quem usa escudo. Sem sorteio (semente 0): a mesma peça tem sempre os mesmos números. */
function __hdItem(S, id) {
  const it = S.lootSystem.makeItem(id, "UNIQUE", 0), t = it.stats, b = Xt[id].stats || {}, m = bt.LEGENDARY.mult;
  if (b.maxHpAdd) t.maxHp = b.maxHpAdd * m; if (b.speedAdd) t.speed = b.speedAdd * m; delete t.recarga; if (b.cooldownReduction) t.cooldownReduction = Math.min(.5, b.cooldownReduction); delete t.dodgeChance; delete t.attackRangeAdd; if (!S.classDef.starterOffhand) delete t.blockChance; return it;
}
const __hdArms = { WARRIOR: "m", BERSERKER: "m", ROGUE: "m", ARCHER: "r", HUNTER: "r", SHAMAN: "r", MAGE: "g", NECROMANCER: "g", DRUID: "g" }, __hdForge = { m: ["cataclysm", "eclipse", "shadowfangs", "aegis"], r: ["starfall"], g: ["abyss_scepter"] };
function __hdWeapons(S) {
  const c = S.classDef.id, F = (__hdForge[__hdArms[c]] || []).map(k => "unique_forge_" + k), A = (window.__arsList?.(S) || []).map(q => q.id);
  return [...A, ...F].filter(id => Xt[id]).map(id => __hdItem(S, id)).filter(it => Ee(c, it));
}
const __hdArmors = S => Object.keys(window.__FARM || {}).filter(id => Xt[id]).map(id => __hdItem(S, id)).filter(it => Ee(S.classDef.id, it));
const __hdName = it => { const F = window.__FARM?.[it.id], A = window.__ARS?.[it.id]; if (F) return __cbL(F.name[0], F.name[1]); if (A) return __cbL(A.n[0], A.n[1]); try { return __T(St("item." + it.id, it.name)) } catch (e) { return it.name } };
const __hdDesc = it => { const d = String(it.desc || "").replace(/\s*(Arma do Ferreiro:[^.]*\.|Blacksmith[^.]*\.|(Quebra|Quebra-se)[^.]*run\.?)/g, "").trim(), t = __T(d); return __cbL(d, t !== d ? t : /[ãõçáéíóúâêô]| (de|da|do|que|em) /i.test(d) ? "" : d) };   // sem o aviso de quebra: aqui nada quebra
const __hdIcon = (ui, x, y, it, z) => { const im = ui.add.image(x, y, it.icon || "icon-sword"); __itSet(im, it, z); if (im.texture.key !== "items-hd") { im.setScale(z / Math.max(im.width, im.height)); it.tint && im.setTint(it.tint) } return im };

/* janela-base das telas do modo: fundo, moldura e teclado */
function __hdWin(S, W, H, fn) {
  const ui = S.scene.get("UI"); if (!ui || S.__cbOpen) return null; S.__cbOpen = 1; S.uiOpen = !0; S.physics?.pause?.(); S.player?.setVelocity?.(0, 0); S.game.audioEngine?.sfx?.("sfx-ui-open");
  const x0 = Math.round(_ / 2 - W / 2), y0 = Math.round(st / 2 - H / 2), R = ui.add.container(0, 0).setDepth(9970), dim = ui.add.rectangle(_ / 2, st / 2, _ * 1.5, st * 1.5, 0x050403, .78).setInteractive(), bg = ui.add.graphics(), hl = ui.add.graphics(); R.add([dim, bg, hl]);
  bg.fillStyle(0x2a1210, .99).fillRoundedRect(x0, y0, W, H, 9).lineStyle(2, 0xc9a24a, .95).strokeRoundedRect(x0, y0, W, H, 9).lineStyle(1, 0x6a3426, .9).strokeRoundedRect(x0 + 4, y0 + 4, W - 8, H - 8, 7);
  const q = { ui, R, bg, hl, x0, y0, lock: performance.now() + 400, shut: !1, tx: (x, y, s, o) => { const t = ui.add.text(x, y, s, { fontFamily: "Georgia, 'Times New Roman', serif", fontSize: "9.5px", color: "#f3e8c8", stroke: "#0a0604", strokeThickness: 2, ...o }); R.add(t); return t },
    close: then => { if (q.shut) return; q.shut = !0; window.removeEventListener("keydown", key, !0); window.__padUI = Math.max(0, (window.__padUI || 0) - 1); R.destroy(); S.__cbOpen = 0; S.uiOpen = !1; S.physics?.resume?.(); S.__uiClosedAt = performance.now(); S.__uiClosedF = S.game.loop.frame; then?.() } };
  const key = ev => { if (q.shut || /^F\d+$/.test(ev.key)) return; ev.stopImmediatePropagation?.(); ev.preventDefault?.(); if (performance.now() < q.lock || ev.isTrusted === !1 && /^[qQeE]$/.test(ev.key)) return; q.key?.(ev.key, ev.repeat) };
  window.addEventListener("keydown", key, !0); window.__padUI = (window.__padUI || 0) + 1; ui.events.once("shutdown", () => q.close()); fn(q); return q;
}

/* botão de confirmar dentro da ficha: tocar numa peça só mostra os atributos, quem confirma é o botão (ou Enter / A) */
function __hdBtn(ui, R, bg, x, y, w, h, label, fn) {
  const g = ui.add.graphics(), t = ui.add.text(x + w / 2, y + h / 2, label, { fontFamily: "Georgia, 'Times New Roman', serif", fontStyle: "bold", fontSize: "11.5px", color: "#fff2cc", stroke: "#0a0604", strokeThickness: 2 }).setOrigin(.5), z = ui.add.zone(x + w / 2, y + h / 2, w, h + 6).setInteractive({ useHandCursor: !0 });
  const paint = on => g.clear().fillStyle(on ? 0x8a3a1e : 0x6a2a18, 1).fillRoundedRect(x, y, w, h, 5).lineStyle(1.5, on ? 0xffe9a8 : 0xc9a24a, 1).strokeRoundedRect(x, y, w, h, 5); paint(0); R.add([g, t, z]);
  z.on("pointerover", () => paint(1)); z.on("pointerout", () => paint(0)); z.on("pointerdown", fn); return { show: v => { g.setVisible(v); t.setVisible(v); z.active = v; v ? z.setInteractive({ useHandCursor: !0 }) : z.disableInteractive() } };
}

/* escolha de uma peça: grade à esquerda, ficha à direita */
function __hdPick(S, cfg, pick, back) {
  const L = cfg.list, N = L.length, C = N > 16 ? 5 : N > 9 ? 4 : 3, CW = N > 16 ? 53 : N > 9 ? 66 : 88, CH = N > 16 ? 54 : N > 9 ? 56 : 68, rows = Math.ceil(N / C), W = 560, H = Math.max(316, 84 + rows * CH + 28);
  __hdWin(S, W, H, Q => { const { ui, R, bg, hl, x0, y0, tx } = Q, gx = x0 + 18, gy = y0 + 56, dx = gx + CW * C + 8, dw = x0 + W - 18 - dx, dh = H - 56 - 30; let sel = 0;
    tx(_ / 2, y0 + 10, cfg.title, { fontStyle: "bold", fontSize: "14px", color: "#ffe9a8", strokeThickness: 3 }).setOrigin(.5, 0); tx(_ / 2, y0 + 31, cfg.sub, { fontSize: "9px", color: "#e8c8a8" }).setOrigin(.5, 0);
    bg.fillStyle(0xe6d3a4, 1).fillRoundedRect(dx, gy, dw, dh, 5).lineStyle(1, 0x8a6a3a, 1).strokeRoundedRect(dx, gy, dw, dh, 5).fillStyle(0x3a1a18, 1).fillRoundedRect(dx + 10, gy + 10, 66, 66, 5).lineStyle(1, 0xa86a4a, .8).strokeRoundedRect(dx + 10, gy + 10, 66, 66, 5);
    tx(_ / 2, y0 + H - 19, __cbL(`Setas: escolher     Enter / A: ${cfg.verb[0]}     Esc / B: voltar`, `Arrows: choose     Enter / A: ${cfg.verb[1]}     Esc / B: back`), { fontSize: "8px", color: "#a8987a" }).setOrigin(.5, 0);
    L.forEach((it, i) => { const x = gx + i % C * CW, y = gy + (i / C | 0) * CH, w = CW - 5, h = CH - 5; bg.fillStyle(0x4a2420, 1).fillRoundedRect(x, y, w, h, 5).lineStyle(1, 0xc08a4a, .9).strokeRoundedRect(x, y, w, h, 5); R.add(__hdIcon(ui, x + w / 2, y + h / 2, it, h - 16));
      const z = ui.add.zone(x + w / 2, y + h / 2, w, h).setInteractive({ useHandCursor: !0 }); R.add(z); z.on("pointerdown", () => { if (performance.now() < Q.lock) return; sel = i; draw(); S.game.audioEngine?.sfx?.("sfx-ui-move") }) });
    let big = null; const T1 = tx(dx + 86, gy + 12, "", { fontStyle: "bold", fontSize: "13px", color: "#3a1a10", strokeThickness: 0, wordWrap: { width: dw - 96 } }), T2 = tx(dx + 86, gy + 46, "", { fontSize: "9px", fontStyle: "italic", color: "#7a4a1a", strokeThickness: 0 }).setText(cfg.kind), T3 = tx(dx + 12, gy + 86, "", { fontSize: "10px", fontStyle: "bold", color: "#2e5a2a", strokeThickness: 0, lineSpacing: 3 }), T4 = tx(dx + 12, gy + dh - 42, "", { fontSize: "9.5px", fontStyle: "italic", color: "#5a3a1c", strokeThickness: 0, lineSpacing: 2, wordWrap: { width: dw - 24 } }).setOrigin(0, 1);
    const draw = () => { sel = (sel + N) % N; window.__cbSel = [cfg.id, sel, N, L[sel].id]; const it = L[sel], x = gx + sel % C * CW, y = gy + (sel / C | 0) * CH; hl.clear().lineStyle(2, 0xffe9a8, 1).strokeRoundedRect(x - 1, y - 1, CW - 3, CH - 3, 6); R.bringToTop(hl); big?.destroy(); big = __hdIcon(ui, dx + 43, gy + 43, it, 54); R.add(big); T1.setText(__hdName(it)); T2.setY(T1.y + T1.height + 4); T3.setText(__hdStats(it).join("\n")); T4.setText(__hdDesc(it)) };
    const ok = () => { S.game.audioEngine?.sfx?.("sfx-ui-move"); Q.close(() => pick(L[sel])) }; __hdBtn(ui, R, bg, dx + 12, gy + dh - 35, dw - 24, 26, cfg.btn, () => performance.now() < Q.lock || ok());
    Q.key = (k, rep) => { const m = { ArrowLeft: -1, a: -1, A: -1, ArrowRight: 1, d: 1, D: 1, ArrowUp: -C, w: -C, W: -C, ArrowDown: C, s: C, S: C }[k]; if (m) { const n = sel + m; if (Math.abs(m) === 1 || n >= 0 && n < N) { sel = n; draw(); S.game.audioEngine?.sfx?.("sfx-ui-move") } } else if (/^(Enter| |e|E)$/.test(k)) rep || ok(); else if (/^(Escape|Backspace|q|Q)$/.test(k)) Q.close(back) }; draw() });
}

/* tela final */
function __hdEnd(S, r, A) {
  const W = 470, H = 306; __hdWin(S, W, H, Q => { const { ui, R, bg, hl, x0, y0, tx } = Q, cx = _ / 2, L3 = __cbL, win = r.win; Q.lock = performance.now() + 900;
    tx(cx, y0 + 12, win ? L3("DESAFIO CONCLUÍDO!", "CHALLENGE COMPLETED!") : L3("FIM DO DESAFIO", "CHALLENGE OVER"), { fontStyle: "bold", fontSize: "19px", color: win ? "#ffd24a" : "#f0a08a", strokeThickness: 4 }).setOrigin(.5, 0);
    tx(cx, y0 + 38, win ? L3("As dez hordas caíram diante de você.", "All ten hordes fell before you.") : L3(`Você caiu na horda ${r.at}: ${__HDW[r.at - 1][0].toLowerCase()}.`, `You fell in horde ${r.at}: ${__HDW[r.at - 1][1].toLowerCase()}.`), { fontSize: "10px", color: "#e8c8a8" }).setOrigin(.5, 0);
    /* trilha das hordas */
    const pw = (W - 60) / __HD.N, py = y0 + 76; bg.lineStyle(2, 0x6a3426, 1).lineBetween(x0 + 30 + pw / 2, py, x0 + W - 30 - pw / 2, py); if (r.won > 1) bg.lineStyle(2, 0xd8a83a, 1).lineBetween(x0 + 30 + pw / 2, py, x0 + 30 + pw * (r.won - .5), py);
    for (let k = 0; k < __HD.N; k++) { const x = x0 + 30 + pw * (k + .5), ok = k < r.won, bad = !win && k === r.at - 1; bg.fillStyle(ok ? 0xd8a83a : bad ? 0xa83a2a : 0x180c0a, 1).fillCircle(x, py, 12).lineStyle(1.5, ok ? 0xffe9a8 : bad ? 0xf0a08a : 0x6a3426, 1).strokeCircle(x, py, 12); tx(x, py, String(k + 1), { fontStyle: "bold", fontSize: "11px", color: ok ? "#3a1a08" : bad ? "#ffe0d8" : "#8a6a50", strokeThickness: 0 }).setOrigin(.5) }
    /* ficha */
    const by = y0 + 100, bh = 118; bg.fillStyle(0xe6d3a4, 1).fillRoundedRect(x0 + 18, by, W - 36, bh, 5).lineStyle(1, 0x8a6a3a, 1).strokeRoundedRect(x0 + 18, by, W - 36, bh, 5); const ink = { color: "#3a1a10", strokeThickness: 0 };
    tx(x0 + 34, by + 10, L3("Tempo do desafio", "Challenge time"), { ...ink, fontSize: "9px", fontStyle: "italic", color: "#7a4a1a" }); tx(x0 + 34, by + 21, __clTime(r.t), { ...ink, fontStyle: "bold", fontSize: "26px" });
    tx(x0 + 34, by + 56, r.isRec ? win ? L3("Novo recorde de tempo!", "New best time!") : L3(`Novo recorde: ${r.won} ${r.won === 1 ? "horda" : "hordas"}!`, `New record: ${r.won} ${r.won === 1 ? "horde" : "hordes"}!`) : win ? L3(`Melhor tempo: ${__clTime(r.rec.t)}`, `Best time: ${__clTime(r.rec.t)}`) : L3(`Recorde: ${r.rec.h} de ${__HD.N} hordas`, `Record: ${r.rec.h} of ${__HD.N} hordes`), { ...ink, fontSize: "9.5px", fontStyle: "bold", color: r.isRec ? "#a83a1a" : "#7a4a1a" });
    const rows = [[L3("Hordas vencidas", "Hordes defeated"), `${r.won} / ${__HD.N}`], [L3("Nível alcançado", "Level reached"), r.lv], [L3("Inimigos derrotados", "Enemies defeated"), r.kills], [L3("Chefes derrotados", "Bosses defeated"), r.bosses], ...(win ? [] : [[L3("Inimigos restantes", "Enemies remaining"), r.left]])]; const rh = rows.length > 4 ? 13.4 : 16; rows.forEach(([a, b], k) => { tx(x0 + 190, by + 8 + k * rh, a, { ...ink, fontSize: "10px" }); tx(x0 + W - 34, by + 8 + k * rh, String(b), { ...ink, fontSize: "10.5px", fontStyle: "bold" }).setOrigin(1, 0) });
    bg.lineStyle(1, 0xb89a62, 1).lineBetween(x0 + 30, by + 80, x0 + W - 30, by + 80); [[r.weapon, x0 + 44], [r.armor, x0 + W / 2 + 10]].forEach(([it, x]) => { if (!it) return; bg.fillStyle(0x3a1a18, 1).fillRoundedRect(x - 13, by + 86, 26, 26, 4); R.add(__hdIcon(ui, x, by + 99, it, 22)); const t = tx(x + 19, by + 99, __hdName(it), { ...ink, fontSize: "9.5px", fontStyle: "bold" }).setOrigin(0, .5); t.setScale(Math.min(1, 172 / t.width)) });
    const B = [[L3("Tentar de novo", "Try again"), A.again], [L3("Quadro de batalha", "Battle board"), A.board], [L3("Voltar para a cabana", "Return to the cabin"), A.home]], bw = 136, gap = 9, bx = cx - (bw * 3 + gap * 2) / 2, yy = y0 + H - 74; let sel = 0;
    B.forEach(([l, fn], k) => { const x = bx + k * (bw + gap); bg.fillStyle(0x4a2420, 1).fillRoundedRect(x, yy, bw, 30, 5).lineStyle(1, 0xc08a4a, 1).strokeRoundedRect(x, yy, bw, 30, 5); tx(x + bw / 2, yy + 15, l, { fontStyle: "bold", fontSize: "10.5px" }).setOrigin(.5); const z = ui.add.zone(x + bw / 2, yy + 15, bw, 30).setInteractive({ useHandCursor: !0 }); R.add(z); z.on("pointerover", () => { sel = k; draw() }); z.on("pointerdown", () => { if (performance.now() < Q.lock) return; sel = k; Q.close(fn) }) });
    tx(cx, y0 + H - 32, L3("Seu nível, seus itens, sua vida e suas poções já voltaram como estavam.", "Your level, items, health and potions are already back as they were."), { fontSize: "8.5px", color: "#ffe0a0" }).setOrigin(.5, 0);
    const draw = () => { sel = (sel + 3) % 3; window.__cbSel = ["horda-fim", sel, 3, r]; hl.clear().lineStyle(2, 0xffe9a8, 1).strokeRoundedRect(bx + sel * (bw + gap) - 2, yy - 2, bw + 4, 34, 6); R.bringToTop(hl) };
    Q.key = (k, rep) => { if (/^(ArrowLeft|ArrowUp|a|A|w|W)$/.test(k)) { sel--; draw(); S.game.audioEngine?.sfx?.("sfx-ui-move") } else if (/^(ArrowRight|ArrowDown|d|D|s|S)$/.test(k)) { sel++; draw(); S.game.audioEngine?.sfx?.("sfx-ui-move") } else if (/^(Enter| |e|E)$/.test(k)) rep || Q.close(B[sel][1]); else if (/^(Escape|Backspace|q|Q)$/.test(k)) Q.close(A.rest) }; draw() });
}

/* ───── o desafio ───── K: funções da arena (coliseu.tpl.js) ───── */
function __hdRun(S, Z, K) {
  const P = S.player, G = S.game, I = S.inventory, L3 = __cbL, { CX, CY, A, B, E0, ev } = K, H = Z.hd = { n: 0, won: 0, t: 0, kills: 0, list: [], queue: [], st: "escolha" }, say = (k, c) => { const t = __clT(k); try { __dub(t) } catch (e) {} K.talk("guardia", t, c || "#ffe9a8", 4200) };
  /* o herói de verdade fica guardado inteiro: os objetos são trocados, não alterados */
  const real = { items: I.items, eq: I.equipment, sk: S.skillState, lv: S.stats.level, xp: S.stats.xp, gold: S.stats.gold, buffs: S.stats.buffs, pot: S.potions.count, hp: P.hp, res: S.resource?.current };
  const refresh = () => { S.stats.recompute(); I.emitChanged(); S.stats.emitXp(); E0.call(ev, "hud:gold", S.stats.gold); E0.call(ev, "hud:potions", S.potions.count, S.potions.max); try { S.scene.get("UI").refreshSkillsAlert?.() } catch (e) {} };
  const noPicks = () => { try { const U = S.scene.get("UI"), q = U && __spUI(U); if (q) { q.queue.length = 0; clearTimeout(q.__t) } } catch (e) {} };
  const pets = () => { for (const m of (S.minions || []).slice()) if (m?.active) { try { m.shadow?.destroy?.(); m.hpBar?.destroy?.(); m.destroy() } catch (e) {} } if (Array.isArray(S.minions)) S.minions.length = 0 };
  const strip = () => { noPicks(); const e = {}; for (const k of Object.keys(real.eq)) e[k] = null; I.items = []; I.equipment = e; S.skillState = zh(S.classDef.id); S.abilities.setEquipped(S.skillState.equipped); S.stats.buffs = []; S.stats.level = 1; S.stats.xp = 0; S.potions.count = 3; if (S.classDef.starterOffhand) e.offhand = S.lootSystem.makeItem(S.classDef.starterOffhand, "COMMON"); refresh() };
  const end = () => { if (H.off) return; H.off = 1; noPicks(); pets(); foes(); I.items = real.items; I.equipment = real.eq; S.skillState = real.sk; S.abilities.setEquipped(real.sk.equipped); S.stats.buffs = real.buffs; S.stats.level = real.lv; S.stats.xp = real.xp; S.stats.gold = real.gold; S.potions.count = real.pot; refresh(); P.hp = Math.min(P.maxHp, real.hp); E0.call(ev, "hud:hp", P.hp, P.maxHp); if (S.resource && real.res != null) { S.resource.current = real.res; S.resource.emit?.() } H.hud?.destroy(); Z.hd = null };
  const drop = n => { n.shadow?.destroy?.(); n.hpBar?.destroy?.(); n.hpTxt?.destroy?.(); n.destroy() };
  const foes = () => { K.clear(); H.queue = []; for (const n of H.list) if (n.active) { S.effects?.burstTinted?.(n.x, n.y - 8, 0xc8b0ff, 14); drop(n) } H.list = []; for (const n of S.enemies?.getChildren?.().slice() || []) drop(n) };
  /* ── escolha das peças ── */
  const W = __hdWeapons(S), R = __hdArmors(S);
  const armory = () => __hdPick(S, { id: "horda-arma", title: L3("ESCOLHA SUA ARMA", "CHOOSE YOUR WEAPON"), btn: L3("ESCOLHER ESTA ARMA", "CHOOSE THIS WEAPON"), sub: L3("Selecione uma arma para ver os atributos. Ela é sua até o fim do desafio.", "Select a weapon to see its stats. It is yours until the challenge ends."), kind: L3("Arma única do Ferreiro", "Unique weapon by the Blacksmith"), verb: ["escolher", "choose"], list: W }, w => { H.weapon = w; __hdPick(S, { id: "horda-armadura", title: L3("ESCOLHA SUA ARMADURA", "CHOOSE YOUR ARMOR"), btn: L3("ESCOLHER E COMEÇAR", "CHOOSE AND BEGIN"), sub: L3("Selecione uma armadura para ver os atributos. Ela é sua até o fim do desafio.", "Select an armor to see its stats. It is yours until the challenge ends."), kind: L3("Armadura única do Ferreiro", "Unique armor by the Blacksmith"), verb: ["começar", "begin"], list: R }, a => { H.armor = a; begin() }, armory) }, () => { end(); K.rest(); __clModes(S, K.boss, K.horde, K.rest) });
  const begin = () => { strip(); I.equipment.weapon = H.weapon; I.equipment.armor = H.armor; refresh(); K.heal(); S.effects?.burstTinted?.(P.x, P.y - 10, 0xffd27a, 26); S.effects?.shockwaveRing?.(P.x, P.y, 60); S.audioRef?.play?.(Ct.EQUIP); hud(); H.st = "cartas"; H.w = 900; prep(3); picks() };
  /* cartas de habilidade: só pede de novo se não há nenhuma aberta nem na fila (repetida, ela voltaria a aparecer depois de escolhida) */
  const cards = () => { try { const q = S.scene.get("UI").__etp; return !!q && (q.open || q.queue?.length > 0) } catch (e) { return !1 } }, picks = () => { try { cards() || __spCheck(S, 350) } catch (e) {} };
  /* ── placar ── */
  const hud = () => { const ui = S.scene.get("UI"), F = "Georgia, 'Times New Roman', serif", c = H.hud = ui.add.container(_ / 2, 12).setDepth(400), g = ui.add.graphics(); g.fillStyle(0x140a08, .78).fillRoundedRect(-92, -6, 184, 42, 6).lineStyle(1, 0xc9a24a, .9).strokeRoundedRect(-92, -6, 184, 42, 6); c.add(g);
    H.h1 = ui.add.text(0, 7, "", { fontFamily: F, fontSize: "12px", fontStyle: "bold", color: "#ffe9a8", stroke: "#0a0604", strokeThickness: 3 }).setOrigin(.5); H.h2 = ui.add.text(0, 23, "", { fontFamily: F, fontSize: "9.5px", color: "#f3e8c8", stroke: "#0a0604", strokeThickness: 2 }).setOrigin(.5); c.add([H.h1, H.h2]); paint() };
  const left = () => H.queue.length + H.list.length;
  const paint = () => { if (!H.hud?.active) return; const a = L3(`HORDA ${Math.max(1, H.n)} DE ${__HD.N}`, `HORDE ${Math.max(1, H.n)} OF ${__HD.N}`), k = left(), b = (H.st === "luta" ? k === 1 ? L3("Resta 1 inimigo", "1 enemy left") : L3(`Restam ${k} inimigos`, `${k} enemies left`) : H.st === "fim" ? H.won >= __HD.N ? L3("Todas vencidas", "All defeated") : L3("Fim do desafio", "Challenge over") : L3("Prepare-se", "Get ready")) + "   ·   " + __clTime(H.t / 1e3); H.h1.text !== a && H.h1.setText(a); H.h2.text !== b && H.h2.setText(b);
    /* desce para não cobrir INVENTÁRIO e PAUSA (toque) nem a barra do chefe */
    let y = 12; try { const U = S.scene.get("UI"), T = U.touchControls; if (T?.visible) for (const q of [T.startBtn?.text, T.selectBtn?.text]) if (q?.visible) { const r = q.getBounds(); r.y < 80 && r.right > _ / 2 - 96 && (y = Math.max(y, r.bottom + 14)) } const B = U.bossBar; if (B?.visible) y = Math.max(y, B.subtitle ? 64 : 54) } catch (e) {} Math.abs(H.hud.y - y) > .5 && H.hud.setY(H.hud.y + (y - H.hud.y) * .3) };
  /* ── chefes: de 2 a 4 hordas sorteadas (da 3ª em diante) trazem um chefe sorteado, sem repetir. Os da história só depois de derrotados ── */
  const pool = __CL.ret.filter(k => Yt[k] && !/^(GUARDIAN_FALLEN|SATYR_SISTERS)$/.test(k) && (!/^(CASTLE_LORD|CTHULHU|GASPAR_CORVO|BISPO_CAIDO|ESPIRITO_LAMINA|WITCH_CRONE|SEREIA_[AB]|CERBERUS_ROT)$/.test(k) || __clBeat(S, k))).sort(() => Math.random() - .5);
  H.boss = {}; H.rdy = {}; H.bk = 0; [3, 4, 5, 6, 7, 8, 9, 10].sort(() => Math.random() - .5).slice(0, 2 + (Math.random() * 3 | 0)).forEach((n, i) => { pool[i] && (H.boss[n] = pool[i]) });
  const prep = n => { const k = H.boss[n]; k && !H.rdy[k] && K.load(k, () => { H.rdy[k] = 1 }) };
  const bossIn = () => { const k = H.boss[H.n], d = Yt[k]; if (!S.textures.exists(d.texture)) return; const n0 = H.n - 1, L = K.bossAt(k), b = L[0]; if (!b) return;
    b.maxHp = b.hp = Math.round(__HD.hp * __HD.hpK ** n0 * (16 - n0 / 1.8)); b.damageTakenMult = 1; b.bossDamageMult = __HD.dmg * __HD.dmgK ** n0 * 1.5 / 3; b.__chefe = 1; H.list.push(b); E0.call(ev, "boss:hp", b.hp, b.maxHp, 1); K.cheer(1, .5); K.snd(3, .45);
    E0.call(ev, "ui:banner", L3(`UM CHEFE ENTROU NA ARENA: ${__clName(k).toUpperCase()}`, `A BOSS HAS ENTERED THE ARENA: ${__clName(k).toUpperCase()}`), "#ff6a5a") };
  const bossOut = b => { H.bk++; if (S.boss === b) S.boss = null; Z.bs = []; try { S.scene.get("UI").bossBar.hide() } catch (e) {} E0.call(ev, "ui:banner", L3("CHEFE DERROTADO!", "BOSS DEFEATED!"), "#ffd24a"); K.cheer(1, .5) };
  /* ── hordas ── */
  const wave = () => { const n = ++H.n, ch = H.boss[n], [pt, en, com, lead0] = __HDW[n - 1], lead = ch ? [] : lead0, q = []; for (let k = 0; k < (ch ? Math.round(__HD.n[n - 1] * .75) : __HD.n[n - 1] - lead.length); k++) q.push([com[k % com.length], 0]); lead.forEach((t, k) => q.splice(Math.round(q.length * (k + 1) / (lead.length + .6)), 0, [t, 1])); ch && q.splice(Math.round(q.length * .4), 0, ["CHEFE", 2]); H.queue = q; H.list = []; H.st = "luta"; H.sp = 500; K.cheer(1, .4); K.snd(3, .35); S.cameraSys?.shake?.(.005, 260);
    E0.call(ev, "ui:banner", L3(`HORDA ${n}: ${pt.toUpperCase()}`, `HORDE ${n}: ${en.toUpperCase()}`), "#ff9a6a"); S.audioRef?.setCombat?.(!0); if (n === 1) try { S.audioRef?.playMusic?.("boss-ambience") } catch (e) {} if (n === 1) S.time.delayedCall(600, () => H.off || say("hd2")) };
  const spawn = () => { if (H.queue[0][1] === 2) { if (!H.rdy[H.boss[H.n]]) { if (H.queue.length > 1) H.queue.push(H.queue.shift()); return } H.queue.shift(); return bossIn() }
    const [t, boss] = H.queue.shift(), n0 = H.n - 1; let x = CX, y = CY; for (let k = 0; k < 24; k++) { const a = Math.random() * 6.283, r = .6 + Math.random() * .22; x = CX + Math.cos(a) * A * r; y = CY + Math.sin(a) * B * r; if (Math.hypot(x - P.x, y - P.y) > 170 && !S.dungeon.isWallAtWorld(x, y)) break }
    const n = S.spawnEnemy(t, Math.floor(x / 32), Math.floor(y / 32), boss ? { elite: !0, eliteRoll: !1 } : { eliteRoll: !1 }); if (!n) return; const w = __HDR[t] || 1, base = n.data_?.damage || 1, hp = Math.round(__HD.hp * __HD.hpK ** n0 * w * (boss ? 2.6 : 1)), dm = __HD.dmg * __HD.dmgK ** n0 * (boss ? 1.35 : w < 1 ? .85 : 1);
    n.maxHp = n.hp = hp; n.damage = dm; n.dmgScale = dm / base; n.damageTakenMult = 1; n.xp = 0; n.goldMult = 0; n.__horda = 1; if (n.ai) { n.ai.cfg = { ...n.ai.cfg, detectionRange: 3e3, loseTargetRange: 6e3 }; n.ai.aggro = !0 } H.list.push(n); n.eliteLabel?.setText?.("★ " + __T(n.data_.name));
    const al = n.alpha || 1; n.setAlpha(0); S.tweens.add({ targets: n, alpha: al, duration: 380 }); S.effects?.shockwaveRing?.(n.x, n.y, boss ? 54 : 30); S.effects?.burstTinted?.(n.x, n.y, 0xc8a0ff, boss ? 24 : 12) };
  const clearWave = () => { H.won = H.n; for (const n of S.enemies?.getChildren?.().slice() || []) if (n.active && !n.dead) { S.effects?.burstTinted?.(n.x, n.y - 8, 0xc8b0ff, 10); drop(n) } prep(H.n + 1); prep(H.n + 2); S.audioRef?.setCombat?.(!1); K.cheer(1, .45); if (H.n >= __HD.N) return finish(!0); H.st = "cartas"; H.w = 2600; E0.call(ev, "ui:banner", L3(`HORDA ${H.n} VENCIDA`, `HORDE ${H.n} DEFEATED`), "#ffd24a");
    S.time.delayedCall(1100, () => { if (H.off || H.st !== "cartas") return; S.stats.level += __HD.up; S.stats.recompute(); S.potions.count = Math.min(S.potions.max, S.potions.count + 1); E0.call(ev, "hud:potions", S.potions.count, S.potions.max); E0.call(ev, "rpg:levelup", S.stats.level); S.stats.emitXp(); if (S.resource) { S.resource.current = S.resource.max; S.resource.emit?.() } H.rp = 1500; H.w = 2200 }) };
  const finish = win => { H.st = "fim"; __clBusy(S); P.invuln = 60; const t = Math.round(H.t / 100) / 10, D = __clRec(S), o = D.HORDA || { h: 0, t: 0, w: 0 }, isRec = win ? !o.w || t < o.t : !o.w && H.won > o.h, n = { h: Math.max(o.h, H.won), t: win && (!o.w || t < o.t) ? t : o.t, w: o.w + (win ? 1 : 0) }; D.HORDA = n; try { localStorage.setItem(__clRKey(S), JSON.stringify(D)) } catch (e) {}
    const r = { win, won: H.won, at: Math.min(__HD.N, H.n), t, lv: S.stats.level, kills: H.kills, bosses: H.bk, left: left(), weapon: H.weapon, armor: H.armor, rec: win || o.w ? { h: n.h, t: n.t } : n, isRec };
    const show = () => { if (!K.live()) return; end(); S.uiOpen = !1; K.follow(); Z.state = "espera"; P.invuln = 2; try { S.audioRef?.playMusic?.(S.level.theme.music.explore) } catch (e) {} __hdEnd(S, r, { again: () => K.horde(), board: () => __clModes(S, K.boss, K.horde, K.rest), home: () => __clBack(S), rest: K.rest }) };
    if (win) { S.audioRef?.play?.(Ct.BOSS_VICTORY); K.snd(2, .7); K.confetti(); E0.call(ev, "ui:banner", L3("DEZ HORDAS VENCIDAS!", "TEN HORDES DEFEATED!"), "#ffd24a"); S.time.delayedCall(900, () => K.live() && say("hd3")); S.time.delayedCall(4200, show) }
    else { S.effects?.shockwaveRing?.(P.x, P.y, 80); S.effects?.burstTinted?.(P.x, P.y - 10, 0xffe9a8, 30); K.snd(3, .6); foes(); K.ray(); say("hd4"); __say(S, P.x, P.y - 62, __clT("hd4"), "#ffe9a8", 3e3); S.time.delayedCall(900, K.heal); S.time.delayedCall(3300, show) } };
  H.die = () => { if (H.st !== "fim") finish(!1) }; H.end = end;
  H.tick = ms => { if (H.off) return; if (S.time.paused) { paint(); return } if (H.st === "luta" && !S.uiOpen) { H.t += ms; const b = H.list.length; for (const n of H.list) n.__chefe && !n.__fim && (n.dead || !n.active) && (n.__fim = 1, bossOut(n)); H.list = H.list.filter(n => n.active && !n.dead); H.kills += b - H.list.length;
      /* ninguém foge da arena: quem for parar fora dela (golpe forte, salto, teleporte) volta para a borda e continua a luta */
      for (const n of H.list) { if (n.__chefe) continue; const u = (n.x - CX) / A, v = (n.y - CY) / B, r = Math.hypot(u, v); if (r <= .97) { n.__fora = 0; continue } if ((n.__fora = (n.__fora || 0) + ms) < 700 && r < 1.3) continue; n.__fora = 0; const a = r > 0 && r < 2.5 ? Math.atan2(v, u) : Math.random() * 6.283; n.body?.reset(CX + Math.cos(a) * A * .8, CY + Math.sin(a) * B * .8); n.setPosition(CX + Math.cos(a) * A * .8, CY + Math.sin(a) * B * .8) }
      if (H.queue.length && H.list.length < __HD.max && (H.sp -= ms) <= 0) { H.sp = H.list.length < 4 ? 220 : 620; spawn() } if (!H.queue.length && !H.list.length) clearWave() }
    else if (H.st === "cartas" && !S.uiOpen) { let p = 0; try { p = __spPending(S).length } catch (e) {} if (cards()) return paint(); if (!p && (H.w -= ms) <= 0) wave(); else if (p && (H.rp = (H.rp || 0) - ms) <= 0) { H.rp = 2500; picks() } } paint() };
  try { if (S.tutorial) S.tutorial.onElite = () => {} } catch (e) {}   // a dica de elite fala em recompensas, que aqui não existem
  H.dbg = { prep, bossIn, wave, finish, strip, begin, foes }; Z.state = "horda"; Z.key = null; K.heal(); say("hd1"); S.time.delayedCall(500, () => H.off || armory());
}
/* nomes de sala em inglês no canto da tela e no mapa (as salas da cabana só tinham o nome em português) */
try { for (const [p, e] of Object.entries({ "Coliseu da Guardiã": "Guardian's Coliseum", "Morada do Descanso": "Haven of Rest", "Quarto da Cabana": "Cabin Bedroom", "Sala de Magia": "Magic Room", "Cozinha da Cabana": "Cabin Kitchen", "Armas e Treino": "Armory & Training" })) _s["rn." + p] = e } catch (e) {}
try { Object.assign(__TR.en, { "Legionário Esquelético": "Skeletal Legionary", "Troll": "Troll", "Ciclope": "Cyclops", "Yeti": "Yeti", "Golem de Cristal": "Crystal Golem", "Demônio Voraz das Sombras": "Ravenous Shadow Demon", "Bruto de Magma": "Magma Brute", "Besta Meteórica": "Meteor Beast", "Cavaleiro Dracônico": "Dragon Knight", "Draco Colérico": "Wrathful Drake", "Colosso de Basalto": "Basalt Colossus", "Bruto de Gelo": "Ice Brute" }) } catch (e) {}
/* dentro do coliseu, nível e peças emprestadas não valem conquistas */
try { const a = __achHero, b = __achForge; __achHero = function (S) { if (S?.levelId === "coliseu") return; return a.apply(this, arguments) }; __achForge = function (S) { if (S?.levelId === "coliseu") return; return b.apply(this, arguments) } } catch (e) { console.warn("[horda]", e) }
try { window.__hdDbg = S => ({ w: __hdWeapons(S).map(i => [__hdName(i), __hdStats(i).join(", "), Object.keys(i.stats).filter(k => !__HD_ST[k]).join(), i.attackSpeed]), a: __hdArmors(S).map(i => [__hdName(i), __hdStats(i).join(", "), Object.keys(i.stats).filter(k => !__HD_ST[k]).join()]) }) } catch (e) {}   // testes
