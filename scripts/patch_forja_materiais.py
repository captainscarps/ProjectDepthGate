"""Forja de itens da mochila (__openForge, dentro do bundle): custo em madeira e água na campanha (materiais.js). Re-executável."""
import os
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "index-D6qIWtA7-p209.js")
s = open(B, encoding="utf-8").read()
if "const needMats = " in s: print("já aplicado"); raise SystemExit
def r(a, b):
    global s
    i = s.index("function __openForge("); k = s.index(a, i); assert k - i < 40000, a[:60]
    s = s[:k] + b + s[k + len(a):]
r("  // Botão fechar (X)", """  // materiais: quanto o herói tem (só na campanha) — materiais.js
  const mOn = __mtOn(S), mIc = (o, x, y, k, h) => o.add(__mtImg(ui, x, y, k, h)), mTx = (o, x, y, s, c, z) => o.add(ui.add.text(x, y, s, { ...Le, fontStyle: "bold", fontSize: z || "9px", color: c, stroke: "#0a0604", strokeThickness: 2 }).setOrigin(0, .5));
  const needMats = c => { tSub.setText(__mtMiss(S, c)).setColor("#ff9a7a"); S.audioRef?.play?.("sfx-door-locked") };

  // Botão fechar (X)""")
r("rowsContainer.removeAll(!0);", """rowsContainer.removeAll(!0);
    if (mOn) { const d = __mtGet(S); mIc(rowsContainer, x0 + 24, y0 + 20, "mat-w", 15); mTx(rowsContainer, x0 + 34, y0 + 20, String(d.w), "#ffe9a8", "10px"); mIc(rowsContainer, x0 + 62, y0 + 20, "mat-a", 15); mTx(rowsContainer, x0 + 72, y0 + 20, String(d.a), "#ffe9a8", "10px") }""")
r("const canForge = count >= 3;", "const cost = mOn ? __MT_FUSE[rar.key] : null, canForge = count >= 3 && __mtHas(S, cost);")
r("rowsContainer.add(tCount);", """rowsContainer.add(tCount);
      if (cost) { const d = __mtGet(S), my = ry + (rowH - 4) / 2; mIc(rowsContainer, x0 + 232, my, "mat-w", 12); mTx(rowsContainer, x0 + 240, my, String(cost[0]), d.w >= cost[0] ? "#e6d7b0" : "#ff8a6a"); mIc(rowsContainer, x0 + 256, my, "mat-a", 12); mTx(rowsContainer, x0 + 264, my, String(cost[1]), d.a >= cost[1] ? "#e6d7b0" : "#ff8a6a") }""")
r("if (matched.length < 3) return;", """if (matched.length < 3) return;
    if (mOn && !__mtPay(S, __MT_FUSE[rarKey])) { needMats(__MT_FUSE[rarKey]); return }""")
open(B, "w", encoding="utf-8").write(s); print("ok")
