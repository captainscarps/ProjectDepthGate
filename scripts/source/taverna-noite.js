/* ══ Taverna à noite (p216.460) ══
   O Farias e a Maria vão para casa, mas o saguão fica aberto: os heróis dormem debruçados nas mesas (arte parada, hub/taverna/dorme.png) e dois fregueses ficaram por ali.
   Quem dorme vem da rotina de cada um (rotina-dados.js, lugares d_*: p = onde chega andando). Aqui ficam o desenho, as velas, a penumbra, os "z" e o que cada um murmura. */
const __TN = {
  /* quem: [x, y do braço, escala, base da mesa (profundidade)] em pixels do salão */
  G: { WARRIOR: [146, 166, .17, 189], MAGE: [178, 166, .155, 189], BERSERKER: [236, 166, .19, 189], ARCHER: [268, 166, .15, 189], HUNTER: [146, 210, .17, 233], DRUID: [178, 210, .165, 233], SHAMAN: [80, 179, .165, 196], ROGUE: [312, 147, .15, 164], NECROMANCER: [336, 179, .145, 196] },
  F: { fregues: [104, 209, .15, 272], freguesa: [252, 210, .125, 233] },
  V: [[162, 171, 189], [252, 171, 189], [162, 214, 233], [322, 151, 164], [91, 183, 196], [120, 214, 272]], C: [[182, 173, 189], [229, 172, 189], [326, 184, 196], [186, 216, 233]],
  S: { WARRIOR: ["…mais cinco minutos, Majestade…", "…five more minutes, Your Majesty…"], MAGE: ["…o espelho… não, o outro espelho…", "…the mirror… no, the other mirror…"], BERSERKER: ["…Hayato, larga o meu arroz…", "…Hayato, put down my rice…"], ARCHER: ["…eu não peguei o arroz…", "…I didn't take the rice…"],
    HUNTER: ["…deita, lobo. Deita…", "…down, wolf. Down…"], DRUID: ["…as raízes estão ótimas, obrigado…", "…the roots are fine, thank you…"], SHAMAN: ["…vovó, o rio está cantando…", "…grandma, the river is singing…"], ROGUE: ["…não fui eu… já estava aberto…", "…wasn't me… it was already open…"], NECROMANCER: ["…um de cada vez… falem um de cada vez…", "…one at a time… speak one at a time…"],
    fregues: ["…só mais uma, Farias… só mais uma…", "…just one more, Farias… just one more…"], freguesa: ["…o mapa está de cabeça para baixo…", "…the map is upside down…"] },
};
{ const P0 = bo.prototype.preload; bo.prototype.preload = function () { const r = P0.apply(this, arguments); try { const L = this.load, op = L.path; L.setPath(""); this.textures.exists("tv-dorme") || L.atlas("tv-dorme", "assets/pixel-art/hub/taverna/dorme.png", "assets/pixel-art/hub/taverna/dorme.json"); L.setPath(op) } catch (e) {} return r } }
function __tvNoite(H) {
  const J = H.cache.json.get("tv-map"); if (!J || !H.textures.exists("tv-dorme") || !H.__rt) return; try { H.textures.get("tv-dorme").setFilter(j.Textures.FilterMode.LINEAR) } catch (e) {}
  const X = __TV_X, Y = __TV_Y, FO = J.feetOff || 0, TOP = Y + J.h, L = __cbL, ADD = j.BlendModes.ADD, im = (f, x, y, s, b) => H.add.image(X + x, Y + y, "tv-dorme", f).setOrigin(.5, 1).setScale(s).setDepth(Y + b - FO + .3).setVisible(!1), B = {}, dia = H.children.list.filter(o => o.texture?.key === "light" && o.depth === TOP + 61);
  const zs = (x, y) => [0, 1, 2].map(k => { const z = H.add.image(X + x, Y + y, "tv-dorme", "z").setScale(.2 + k * .07).setDepth(TOP + 62).setVisible(!1); z.b = [X + x + 6 + k * 4.5, Y + y - 3 - k * 5, k]; return z });
  for (const [id, q] of [...Object.entries(__TN.G), ...Object.entries(__TN.F)]) { const s = im(id.toLowerCase(), ...q); s.z = zs(q[0], q[1] - s.displayHeight); s.on = 0; B[id] = s }
  const penumbra = H.add.rectangle(X, Y, J.w, J.h, 0x0a0e28).setOrigin(0).setDepth(TOP + 60.5).setAlpha(0), luzes = [];
  for (const [x, y, b] of __TN.V) { luzes.push(Object.assign(im("vela", x, y, .19, b + .1).setVisible(!0).setAlpha(0), { m: 1 }), Object.assign(H.add.image(X + x, Y + y - 6, "light").setBlendMode(ADD).setTint(0xffa850).setScale(.26).setAlpha(0).setDepth(TOP + 61), { m: .17, t: x })) }
  for (const [x, y, b] of __TN.C) luzes.push(Object.assign(im("caneca", x, y, .16, b + .1).setVisible(!0).setAlpha(0), { m: 1 }));
  const mostra = (id, on) => { const s = B[id]; if (!s || s.on === on) return; s.on = on; s.setVisible(!!on); for (const z of s.z) z.setVisible(!!on) };
  H.__tvDorme = mostra; H.__tvOnde = id => { const q = __TN.G[id]; return q ? [X + q[0], Y + q[1] - FO] : null };
  const murmura = id => { const s = B[id]; if (!s) return; H.__say(s.x, s.y - s.displayHeight - 4, L(...__TN.S[id]), 2600, "#c8ccf4") }; H.__tvSonho = murmura;
  const ints = Object.entries(__TN.F).map(([id, q]) => { const o = { area: "x", id: "dorme-" + id, x: X + q[0], y: Y + q[1] - FO, r: 30, label: L("FREGUÊS", "PATRON"), desc: L("Ouvir", "Listen"), act: () => murmura(id) }; H.inters.push(o); return [id, o] });
  const bil = { area: "x", id: "bilhete", x: X + J.spots.counter[0], y: Y + J.spots.counter[1] - FO, r: 26, label: L("BILHETE NO BALCÃO", "NOTE ON THE COUNTER"), desc: L("Ler", "Read"), act: () => { H.__hubDlgO || H.__hubDlg([{ name: L("BILHETE DO FARIAS", "NOTE FROM FARIAS"), por: "farias", e: "smile", t: L("“Eu e a Maria fomos dormir. Deixei o saguão aberto: quem volta dos portais merece um teto. Não acordem ninguém e apaguem as velas.”", "“Maria and I have gone to bed. I left the hall open: anyone back from the portals deserves a roof. Don't wake anyone, and put the candles out.”") }]) } }; H.inters.push(bil);
  let k = null, pov = null; const up = (t, ms) => { const h = __REL.h(H), nt = h >= 21.9 || h < 6.4, povo = h >= 22.4 || h < 6.2; if (k == null) k = nt ? 1 : 0; k += Math.max(-1, Math.min(1, (nt ? 1 : 0) - k)) * Math.min(1, ms / 1400);
    if (povo !== pov && (pov == null || !H.__tv)) { pov = povo; for (const id in __TN.F) mostra(id, povo ? 1 : 0) }                 // ninguém aparece nem some na frente do jogador
    const dentro = !!H.__tv; for (const [id, o] of ints) o.area = dentro && B[id].on ? "in" : "x"; bil.area = dentro && nt && H.__tvG && !H.__tvG.farias.visible ? "in" : "x"; if (!dentro) return;
    penumbra.setAlpha(.5 * k); for (const l of dia) l.setAlpha(.22 * (1 - .8 * k)); for (const l of luzes) l.setAlpha(l.m * k * (l.t ? .92 + .08 * Math.sin(t * .009 + l.t) : 1));
    for (const id in B) if (B[id].on) for (const z of B[id].z) { const u = (t / 3600 + z.b[2] * .12 + B[id].x * .013) % 1; z.setPosition(z.b[0] + Math.sin(u * 6.28) * .8, z.b[1] - u * 2.2).setAlpha(.55 + .4 * Math.sin(u * 3.14)) } };
  const dica = () => { if (H.__tv && H.__tvG && !H.__tvG.farias.visible && !H.prompt?.visible && H.hint?.active && /Farias/.test(H.hint.text)) H.hint.setText(k > .5 ? L("O Farias foi dormir. Fale baixo e saia pela porta", "Farias has gone to bed. Keep your voice down and leave through the door") : L("O Farias ainda não chegou. Saia pela porta", "Farias isn't here yet. Leave through the door")) }; H.events.on("postupdate", dica);
  H.events.on("update", up); H.events.once("shutdown", () => { H.events.off("update", up); H.events.off("postupdate", dica); H.__tvDorme = H.__tvSonho = H.__tvOnde = null });
}
{ const C0 = Fl.prototype.create; Fl.prototype.create = function () { const r = C0.apply(this, arguments); try { __tvNoite(this) } catch (e) { console.warn("[taverna] noite", e) } return r } }
