/* ══ p216.264: feras novas do Caçador (habilidades de invocar) ══════════════════════════════════════════════════════════
   Aproveitam desenhos que já existiam, com cor nova (scripts/build_onca_urso.py, sem gastar créditos):
   • Onça-Pintada (nível 5, ao lado de Tiro Certeiro e Armadilha): a Pantera Negra do Druida em pelagem dourada com
     rosetas — rápida, morde forte, fica 16 s. → assets/pixel-art/enemies/v2/hunter-onca.png
   • Urso-Pardo (nível 10, ao lado de Saraivada e Mergulho do Falcão): o Urso Glacial em pelo marrom, sem os espinhos de
     gelo — lento, aguenta muito e bate pesado, fica 18 s. → assets/pixel-art/enemies/v2/hunter-urso.png
   Cada uma é uma fera só por vez (como o lobo); as três podem estar juntas. Ícones: os da Forma de Onça e de Urso. */
const __CF = {
  ONCA_COMPANION: { type: "HUNTER_ONCA", tex: "hunter-onca", nome: "Onça-Pintada", base: "HUNTER_HOUND", esc: 1.1, body: 18, size: "small",
    pt: ["Onça-Pintada", "Chama uma onça-pintada por 16s: rápida, morde forte e salta nos inimigos. Uma por vez."],
    en: ["Jaguar", "Calls a jaguar for 16s: fast, bites hard and pounces on enemies. One at a time."],
    es: ["Jaguar", "Llama a un jaguar durante 16s: rápido, muerde fuerte y salta sobre los enemigos. Uno a la vez."],
    def: { cost: 35, cooldown: 14, minion: { type: "HUNTER_ONCA", hpMult: 2.6, damageMult: .75, bossDamageMult: .55, speed: 225, lifetimeSec: 16, attackRange: 28, attackCooldown: 1, max: 1 } } },
  URSO_COMPANION: { type: "HUNTER_URSO", tex: "hunter-urso", nome: "Urso-Pardo", base: "FROST_WOLF", si: .6, body: 22, size: "medium",
    pt: ["Urso-Pardo", "Chama um urso-pardo por 18s: lento, aguenta muito e dá patadas pesadas. Um por vez."],
    en: ["Brown Bear", "Calls a brown bear for 18s: slow, very tough and hits with heavy swipes. One at a time."],
    es: ["Oso Pardo", "Llama a un oso pardo durante 18s: lento, muy resistente y da zarpazos pesados. Uno a la vez."],
    def: { cost: 40, cooldown: 18, minion: { type: "HUNTER_URSO", hpMult: 5, damageMult: 1, bossDamageMult: .6, speed: 140, lifetimeSec: 18, attackRange: 34, attackCooldown: 1.5, max: 1 } } },
};
try {
  const H = ee.HUNTER_HOUND;
  for (const [id, F] of Object.entries(__CF)) {
    const B = ee[F.base] || H, t = F.tex + "-v2";
    try { Si[t] = F.si ?? (Si[H.texture] ?? .38) * F.esc } catch (e) {}   // urso: ~¾ da altura do herói (a escala do inimigo vinha menor nos companheiros)
    ee[F.type] = { ...H, name: F.nome, texture: t, sizeClass: F.size, bodySize: F.body, anims: B.anims || H.anims };
    Ye[id] = { ...Ye.WOLF_COMPANION, id, name: F.pt[0], desc: F.pt[1], icon: "ix-" + id, ...F.def };
    try { _s[`abn.${id}`] = F.en[0]; _s[`abd.${id}`] = F.en[1]; Io[`abn.${id}`] = F.es[0]; Io[`abd.${id}`] = F.es[1] } catch (e) {}
    try { typeof __HPV_MIN !== "undefined" && (__HPV_MIN[F.type] = F.tex) } catch (e) {}
  }
  const P = Ps.HUNTER; P[5].includes("ONCA_COMPANION") || P[5].push("ONCA_COMPANION"); P[10].includes("URSO_COMPANION") || P[10].push("URSO_COMPANION");
} catch (e) { console.warn("[feras do caçador]", e) }
{ const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments);
    try { const L = this.load, op = L.path; L.setPath("");
      for (const [id, F] of Object.entries(__CF)) {
        this.textures.exists(F.tex + "-v2") || L.spritesheet(F.tex + "-v2", `assets/pixel-art/enemies/v2/${F.tex}.png`, { frameWidth: 128, frameHeight: 128 });
        this.textures.exists("ix-" + id) || L.image("ix-" + id, `assets/pixel-art/ui/icons/${id}.png`) }
      L.setPath(op) } catch (e) {}
    return r } }
/* p216.341: andar das feras do Caçador sem travar. Os quadros das duas folhas não batiam com as animações que o jogo
   montava sozinho para ela (andava com quadros repetidos e corria com quadros de parada). O urso já andava certo (folha com
   andar 0–7). A onça agora tem andar 0–5, correr 40–45 e parada 8–13, todos com quadros distintos. */
const __CF_AN = {
  "hunter-onca-v2": { idle: [[8, 9, 10, 11, 12, 13], 7, -1], walk: [[0, 1, 2, 3, 4, 5], 11, -1], run: [[40, 41, 42, 43, 44, 45], 15, -1], hurt: [[24, 25, 26, 27], 14, 0],
    death: [[32, 33, 34, 35, 36, 37, 38, 39], 12, 0], alert: [[8, 9], 6, 0], windup: [[16, 17, 18, 19], 8, 0], strike: [[20, 21, 22, 23], 14, 0],
    attack: [[16, 17, 18, 19, 20, 21, 22, 23], 12, 0], recover: [[23], 8, 0] } };
function __cfAnims(A) {
  try { for (const [tex, M] of Object.entries(__CF_AN)) for (const [n, [fr, rate, rep]] of Object.entries(M)) {
      const k = `${tex}-${n}`; A.exists(k) && A.remove(k); A.create({ key: k, frames: fr.map(f => ({ key: tex, frame: f })), frameRate: rate, repeat: rep }) } } catch (e) {}
}
{ const C1 = Sd.prototype.create; Sd.prototype.create = function () { const r = C1.apply(this, arguments); try { __cfAnims(this.anims) } catch (e) {} return r } }
