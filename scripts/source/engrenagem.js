/* ══ p216.333: Cidade das Engrenagens — cenário Steampunk (11º portal do Refúgio) ════════════════════════════════════
   O mapa é pintado (scripts/build_engrenagem_map.py → assets/pixel-art/engrenagem/egb-<x>-<y>.png, pedaços de 512 px
   desenhados com escala 0,625; o que fica em pé vem em peças egf-* desenhadas por cima do herói pela altura). A fase em si (salas, paredes, portas,
   chefe) entra no bundle por scripts/patch_engrenagem.py. Aqui:
   • carrega os pedaços só quando a fase é a das Engrenagens e os desenha no lugar do chão de blocos;
   • a porta grande da fábrica leva ao Salão da Fornalha (e o portão do salão traz de volta, fora da luta com o chefe);
     a câmera fica presa na área em que o herói está;
   • luz dos lampiões, janelas e fornalhas; a Fenda roxa pulsa e solta faíscas; vapor saindo das chaminés. */
const __EG = { id: "engrenagem", meta: "egb-meta" };
const __egOn = S => (S.level?.id ?? S.dungeon?.level?.id) === __EG.id && !S.isEndless;
{const P0 = Sd.prototype.preload; Sd.prototype.preload = function () { const r = P0.apply(this, arguments);
  try { const D = this.scene.settings.data || {}, lv = D.levelId ?? D.restore?.campaign?.levelId;
    if (lv === __EG.id && !D.endless) { const L = this.load, op = L.path; L.setPath("");
      for (const k of ["eg-thorn-h", "eg-thorn-v"]) this.textures.exists(k) || L.image(k, `assets/pixel-art/engrenagem/${k}.png`);
      const addChunks = () => { const M = this.cache.json.get(__EG.meta); if (!M) return;
        for (const [x, y] of M.have) { const k = `egb-${x}-${y}`; this.textures.exists(k) || L.image(k, `assets/pixel-art/engrenagem/${k}.png`) }
        for (const k of new Set(M.front.map(f => f[2]))) this.textures.exists(k) || L.image(k, `assets/pixel-art/engrenagem/${k}.png`) };
      if (this.cache.json.exists(__EG.meta)) addChunks();
      else { L.once("filecomplete-json-" + __EG.meta, addChunks); L.json(__EG.meta, "assets/pixel-art/engrenagem/egb-meta.json") }
      L.setPath(op) } } catch (e) { console.warn("[engrenagem]", e) }
  return r } }

function __egBaked(B) {
  const d = B.scene, M = d.cache.json.get(__EG.meta);
  if (!M || !M.have.length || !d.textures.exists(`egb-${M.have[0][0]}-${M.have[0][1]}`)) { B.groundLayer?.setVisible?.(!0); B.wallLayer?.setVisible?.(!0); return !1 }
  B.groundLayer?.setVisible?.(!1); d.cameras.main.setBackgroundColor(M.bg);
  const Z = M.chunk * M.scale;
  for (const [x, y] of M.have) d.textures.exists(`egb-${x}-${y}`) && d.add.image(x * Z, y * Z, `egb-${x}-${y}`).setOrigin(0).setScale(M.scale).setDepth(-2);
  // o que fica em pé (arcos, portões, postes, árvores, prédios): por cima do herói quando ele passa por trás
  for (const [x, y, k] of M.front) d.textures.exists(k) && d.add.image(x, y, k).setOrigin(.5, 1).setScale(M.scale).setDepth(y);
  try { __egFx(d, M) } catch (e) { console.warn("[engrenagem fx]", e) }
  return !0;
}
try { if (typeof __frBaked === "function") { const F0 = __frBaked; __frBaked = function (B) { return B.level?.id === __EG.id ? __egBaked(B) : F0.apply(this, arguments) } } } catch (e) {}

function __egFx(S, M) {
  const ADD = j.BlendModes.ADD;
  // luzes quentes (as maiores primeiro; o resto só brilha na pintura)
  M.glow.slice(0, 70).forEach(([x, y, s], i) => {
    S.lighting?.addLight?.({ x, y, radius: 34 + s * 16, intensity: .85, flicker: .5, color: 16758848 });
    const g = S.add.image(x, y, "light").setBlendMode(ADD).setTint(16753720).setScale(.07 + s * .03).setAlpha(.32).setDepth(9e3);
    S.tweens.add({ targets: g, alpha: .18, duration: 700 + (i % 7) * 140, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" });
  });
  // a Fenda: brilho roxo que pulsa ao longo da rachadura e faíscas subindo
  for (const pts of M.rifts) {
    for (let k = 0; k < pts.length; k++) {
      const [x, y] = pts[k], g = S.add.image(x, y, "light").setBlendMode(ADD).setTint(9647082).setScale(.32).setAlpha(.28).setDepth(.9);
      S.tweens.add({ targets: g, alpha: .1, scale: .24, duration: 1300 + k * 170, yoyo: !0, repeat: -1, ease: "Sine.easeInOut" });
      k % 2 || S.lighting?.addLight?.({ x, y, radius: 70, intensity: .8, flicker: .9, color: 9647082 });
    }
    const ev = S.time.addEvent({ delay: 240, loop: !0, callback: () => {
      const cam = S.cameras.main, i = Math.floor(Math.random() * (pts.length - 1)), t = Math.random(), a = pts[i], b = pts[i + 1];
      const x = a[0] + (b[0] - a[0]) * t, y = a[1] + (b[1] - a[1]) * t;
      if (!cam.worldView.contains(x, y)) return;
      const p = S.add.rectangle(x + (Math.random() - .5) * 10, y, 2, 2, Math.random() < .5 ? 13209855 : 16767231, .95).setBlendMode(ADD).setDepth(y + 40);
      S.tweens.add({ targets: p, y: y - 26 - Math.random() * 34, x: p.x + (Math.random() - .5) * 16, alpha: 0, duration: 1100 + Math.random() * 700, onComplete: () => p.destroy() });
    } });
    S.events.once("shutdown", () => ev.remove());
  }
  // vapor das chaminés (fumaça clara que sobe devagar)
  const cham = M.steam || [];
  const sv = S.time.addEvent({ delay: 420, loop: !0, callback: () => {
    const cam = S.cameras.main;
    for (const [x, y] of cham) { if (!cam.worldView.contains(x, y + 40) || Math.random() < .45) continue;
      const p = S.add.image(x + (Math.random() - .5) * 6, y, "light").setTint(14474456).setAlpha(.0).setScale(.05).setDepth(9001);
      S.tweens.add({ targets: p, y: y - 40 - Math.random() * 20, x: p.x + 8 + Math.random() * 10, scale: .14 + Math.random() * .06, alpha: { from: .34, to: 0 }, duration: 2400 + Math.random() * 900, onComplete: () => p.destroy() }) } } });
  S.events.once("shutdown", () => sv.remove());
}

/* ── a porta da fábrica e o portão do Salão da Fornalha ── */
function __egArea(S, inside) {
  const M = S.cache.json.get(__EG.meta), T = 32, a = M.areas[inside ? "int" : "out"];
  S.cameras.main.setBounds(a[0] * T, a[1] * T, a[2] * T, a[3] * T); S.__egIn = !!inside;
}
function __egGo(S, inside) {
  const M = S.cache.json.get(__EG.meta), cam = S.cameras.main, P = S.player; if (!M || S.__egBusy) return;
  S.__egBusy = 1; S.uiOpen = !0; P.setVelocity?.(0, 0); S.audioRef?.play?.(Ct.DOOR_OPEN); cam.fadeOut(420, 0, 0, 0);
  S.time.delayedCall(440, () => {
    const [x, y] = inside ? M.inside : [M.door[0], M.door[1] + 46];
    P.setPosition(x, y); P.setVelocity?.(0, 0); __egArea(S, inside); cam.centerOn(x, y); cam.fadeIn(480);
    S.uiOpen = !1; S.time.delayedCall(900, () => S.__egBusy = 0);
  });
}
{const C0 = Sd.prototype.create; Sd.prototype.create = function (...a) { const r = C0.apply(this, a);
  try { if (__egOn(this) && this.cache.json.get(__EG.meta)) {
    const S = this, M = S.cache.json.get(__EG.meta);
    __egArea(S, S.player.x < 32 * 32);
    // colisão fina (p216.336): a base de cada objeto da pintura em retângulos de 8 px (os blocos de 32 px só cobrem o
    // que está todo fechado); entram no grupo de sólidos que herói e inimigos já respeitam
    // grades de luta: na largura exata da passagem (arco da praça), no corredor entre as salas
    for (const d of S.roomManager?.doors || []) { const q = d.def?.px; if (!q) continue;
      const [x, y, w, h] = q; d.setPosition(x, y); d.setScale(w / 64, 1).setDepth(y + 40);
      try { const b = d.body, T = S.physics.world.staticTree; b.setSize(w, h, !1); T?.remove?.(b); b.position.set(x - w / 2, y - h / 2); b.updateCenter?.(); T?.insert?.(b) } catch (e) {} }
    const G = S.dungeon?.solids;
    if (G) for (const [x, y, w, h] of M.solid || []) { const z = S.add.zone(x + w / 2, y + h / 2, w, h); S.physics.add.existing(z, !0); G.add(z) }
    const hint = S.add.text(M.door[0], M.door[1] - 58, "", { fontFamily: "'Courier New', monospace", fontSize: "8px", fontStyle: "bold", color: "#ffd98a", stroke: "#1a0e06", strokeThickness: 3, align: "center" }).setOrigin(.5, 1).setDepth(9e3).setAlpha(0);
    hint.setText(__L3("FÁBRICA — entre pela porta", "FACTORY — go through the door", "FÁBRICA — entra por la puerta"));
    const U = () => { const P = S.player; if (!P?.active || P.dead || S.__egBusy || S.uiOpen) return;
      const dx = P.x - M.door[0], dy = P.y - M.door[1];
      hint.setAlpha(!S.__egIn && Math.abs(dx) < 70 && dy > -10 && dy < 110 ? 1 : 0);
      if (!S.__egIn && Math.abs(dx) < 30 && dy < 12 && dy > -30) __egGo(S, !0);
      else if (S.__egIn && Math.abs(P.x - M.inside[0]) < 52 && P.y > M.inside[1] + 40) {
        const b = S.boss; if (b && b.active && !b.dead) return;            // durante a luta com o chefe não dá para sair
        __egGo(S, !1) } };
    S.events.on("update", U); S.events.once("shutdown", () => S.events.off("update", U));
  } } catch (e) { console.warn("[engrenagem]", e) }
  return r } }
