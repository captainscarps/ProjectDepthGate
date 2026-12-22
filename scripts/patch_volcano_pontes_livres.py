"""
Vulcão de Cinzas — libera o chão das pontes que estava desenhado mas bloqueado (paredes invisíveis).
O tabuleiro de pedra (BRp) é maior que a área caminhável: sobravam faixas de piso bloqueado, e na Fenda Ardente o
lago de lava sumiu sob o piso mas continuava bloqueando um retângulo no meio. Estes tiles passam a ser caminháveis.
Idempotente. Atualiza o bundle (rooms/corridors da fase "vulcao") e scripts/volcano_level.json.
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUNDLE = os.path.join(ROOT, "assets", "index-D6qIWtA7-p209.js")
LJSON = os.path.join(ROOT, "scripts", "volcano_level.json")
ADD = [[55, 5], [56, 5], [57, 5], [10, 11], [10, 12], [56, 25], [57, 25], [58, 25], [59, 25], [19, 31], [20, 31], [21, 31], [61, 32], [41, 33], [61, 33], [63, 33], [41, 34], [61, 34], [63, 34], [41, 35], [45, 35], [61, 35], [63, 35], [10, 36], [45, 36], [63, 36], [10, 37], [45, 37], [10, 38], [69, 38], [10, 39], [69, 39], [57, 47], [58, 47], [59, 47], [64, 47], [65, 47], [66, 47], [67, 47], [68, 47], [69, 47], [76, 47], [77, 47], [78, 47], [57, 48], [58, 48], [59, 48], [64, 48], [65, 48], [66, 48], [67, 48], [68, 48], [69, 48], [75, 48], [76, 48], [77, 48], [78, 48], [57, 49], [58, 49], [59, 49], [64, 49], [65, 49], [66, 49], [67, 49], [68, 49], [69, 49], [75, 49], [76, 49], [77, 49], [78, 49], [57, 50], [58, 50], [59, 50], [60, 50], [74, 50], [75, 50], [76, 50], [77, 50], [78, 50], [57, 51], [58, 51], [59, 51], [60, 51], [74, 51], [75, 51], [76, 51], [77, 51], [78, 51], [57, 52], [58, 52], [59, 52], [60, 52], [61, 52], [73, 52], [74, 52], [75, 52], [76, 52], [77, 52], [78, 52]]  # (col, row)
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))


def runs(tiles):
    out, rows = [], {}
    for c, r in tiles: rows.setdefault(r, []).append(c)
    for r in sorted(rows):
        cs = sorted(rows[r]); c0 = prev = cs[0]
        for c in cs[1:] + [None]:
            if c is None or c != prev + 1:
                out.append({"x": c0, "y": r, "w": prev - c0 + 1, "h": 1}); c0 = c
            prev = c
    return out


def fix(rooms, corridors):
    add = {tuple(t) for t in ADD}
    inrect = lambda q, c, r: q["x"] <= c < q["x"] + q["w"] and q["y"] <= r < q["y"] + q["h"]
    for rm in rooms:
        wl = set()
        for w in rm["walls"]:
            for r in range(w["y"], w["y"] + w["h"]):
                for c in range(w["x"], w["x"] + w["w"]): wl.add((c, r))
        wl -= add
        rm["walls"] = runs(wl)
    have = set()
    for q in [rm["rect"] for rm in rooms] + corridors:
        for r in range(q["y"], q["y"] + q["h"]):
            for c in range(q["x"], q["x"] + q["w"]): have.add((c, r))
    extra = sorted(t for t in add if t not in have)
    return rooms, corridors + runs(extra), len(extra)


s = open(BUNDLE, encoding="utf-8").read()
a = s.index('vulcao:{id:"vulcao"')
i = s.index("rooms:[", a) + 6
dec = json.JSONDecoder()
rooms, e1 = dec.raw_decode(s[i:])
j = i + e1
assert s[j:j + 11] == ",corridors:"
corr, e2 = dec.raw_decode(s[j + 11:])
rooms, corr2, n = fix(rooms, corr)
if corr2 == corr and n == 0:
    print("vulcão: pontes já liberadas")
else:
    s = s[:i] + J(rooms) + ",corridors:" + J(corr2) + s[j + 11 + e2:]
    open(BUNDLE, "w", encoding="utf-8").write(s)
    print("bundle: +%d trechos de corredor" % (len(corr2) - len(corr)))
L = json.load(open(LJSON, encoding="utf-8"))
L["rooms"], L["corridors"], _ = fix(L["rooms"], L["corridors"])
json.dump(L, open(LJSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
