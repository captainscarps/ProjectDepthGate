#!/usr/bin/env python3
"""Ilhas ampliadas (p216.229): arquipélago 3×3 com 9 ilhas maiores (antes 6, mapa 72×42 → 96×72 blocos).
Reescreve no bundle a definição da fase rio (salas, corredores = pontes, portão do chefe e início) e grava a geometria
usada por scripts/build_ilhas.py (scripts/art-src/ilhas/rio_geo.json).
As 6 salas antigas mantêm nome, inimigos e enfeites (posições levadas proporcionalmente para o retângulo novo); as 3 novas
ganham inimigos da região. Desafios, selos e relicário são distribuídos pelo próprio jogo a partir das salas.
Uso: python3 scripts/build_ilhas_fase.py"""
import os, json, re, random
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "assets/index-D6qIWtA7-p209.js"); SRC = os.path.join(ROOT, "scripts/art-src/ilhas")
OLD = {r["id"]: r for r in json.load(open(os.path.join(SRC, "rio_salas_antigas.json")))}
W, H = 96, 72; rnd = random.Random(11)
# id: (nome, x, y, w, h)  — colunas x≈6/37/69, linhas y≈5/29/52
NEW = {
 "rio-00": ("Corredeira", 6, 5, 19, 15), "rio-10": ("Pedra do Eco", 37, 6, 20, 14), "rio-20": ("Ilha da Górgona", 69, 4, 21, 17),
 "rio-03": ("Remanso Calmo", 6, 29, 19, 15), "rio-13": ("Ruínas Submersas", 37, 30, 20, 14), "rio-21": ("Rochedo Partido", 69, 30, 21, 14),
 "rio-01": ("Margem das Ilhas", 6, 52, 19, 14), "rio-12": ("Praia do Naufrágio", 37, 53, 20, 13), "rio-22": ("Enseada dos Corais", 69, 53, 21, 13),
}
SRCMAP = {"rio-00": "rio-00", "rio-10": "rio-10", "rio-20": "rio-20", "rio-03": "rio-11", "rio-21": "rio-21", "rio-01": "rio-01"}
NEWFOES = {"rio-13": ["ORC_WARRIOR", "HARPY", "PYRO_CULTIST", "CYCLOPS", "GOBLIN_ARCHER", "ORC_WARRIOR"],
           "rio-12": ["PYRO_ASHBLADE", "GOBLIN_ARCHER", "ORC_WARRIOR", "CYCLOPS", "HARPY"],
           "rio-22": ["CYCLOPS", "PYRO_ASHBLADE", "HARPY", "ORC_WARRIOR", "DEMON_CASTER", "GOBLIN_ARCHER"]}
def mapxy(c, r, o, n):   # posição proporcional do retângulo antigo para o novo (mantém 1 bloco de folga)
    fx = (c - o["x"] + .5) / o["w"]; fy = (r - o["y"] + .5) / o["h"]
    return max(n[0] + 1, min(n[0] + n[2] - 2, int(n[0] + fx * n[2]))), max(n[1] + 1, min(n[1] + n[3] - 2, int(n[1] + fy * n[3])))
rooms = []
for rid, (name, x, y, w, h) in NEW.items():
    n = (x, y, w, h); R = {"id": rid, "name": name, "rect": {"x": x, "y": y, "w": w, "h": h}, "ambient": 0.32, "walls": [], "enemies": [], "decor": []}
    if rid in SRCMAP:
        o = OLD[SRCMAP[rid]]; orc = o["rect"]
        for e in o["enemies"]:
            c, r = mapxy(e["col"], e["row"], orc, n); R["enemies"].append({**e, "col": c, "row": r})
        for d in o["decor"]:
            if d.get("type") == "torch":
                c, _ = mapxy(d["col"], orc["y"], orc, n); R["decor"].append({**d, "col": c, "row": y - 1}); continue
            c, r = mapxy(d["col"], d["row"], orc, n); R["decor"].append({**d, "col": c, "row": r})
        if o.get("boss"):
            R["boss"] = o["boss"]; R["bossCol"], R["bossRow"] = x + w // 2, y + h // 2 - 1
        # salas maiores: um ou dois inimigos a mais (da mesma sala)
        if o["enemies"]:
            for k in range(2 if w * h > 280 else 1):
                e = rnd.choice(o["enemies"]); R["enemies"].append({"type": e["type"], "col": x + 2 + rnd.randrange(w - 4), "row": y + 2 + rnd.randrange(h - 4)})
    else:
        for t in NEWFOES[rid]: R["enemies"].append({"type": t, "col": x + 2 + rnd.randrange(w - 4), "row": y + 2 + rnd.randrange(h - 4)})
        for k in range(10):
            tex = rnd.choice(["nr-stone1", "nr-stone3", "nr-stone4"]) if k < 4 else rnd.choice(["nr-grass2", "nr-grass14", "nr-grass17", "nr-grass19"])
            d = {"type": "sprite", "tex": tex, "col": x + 1 + rnd.randrange(w - 2), "row": y + 1 + rnd.randrange(h - 2), "solid": k < 4}
            if k < 4: d.update({"bw": 18, "bh": 10})
            R["decor"].append(d)
        for f in (.3, .7): R["decor"].append({"type": "torch", "col": x + int(w * f), "row": y - 1})
    rooms.append(R)
# ── temas das ilhas: objetos sólidos (enfeites com colisão e profundidade pela altura) ─────────────────────────────────────
# textura → (arquivo, altura na tela); as texturas rib-p<n> são gravadas por build_ilhas.py (lista em ilhas_props.json)
IL = "scripts/art-src/ilhas"
PT = {"tenda1": (f"{IL}/barracas/opcoes-0.png", 112), "tenda2": (f"{IL}/barracas/opcoes-2.png", 108), "fogueira": ("assets/pixel-art/aldeia/fogueira.png", 54),
      "arco1": (f"{IL}/arco/opcoes-1.png", 124), "arco2": (f"{IL}/arco/opcoes-3.png", 120), "pilar1": (f"{IL}/pilares/opcoes-0.png", 92),
      "pilar2": (f"{IL}/pilares/opcoes-2.png", 88), "pilar3": (f"{IL}/pilares/opcoes-3.png", 90), "naufragio": (f"{IL}/naufragio/opcoes-2.png", 170),
      "runas": (f"{IL}/runas/opcoes-3.png", 150), "bandeira": ("assets/pixel-art/props/banner.png", 86), "barril": ("assets/pixel-art/props/barrel.png", 34),
      "caixote": ("assets/pixel-art/props/crate.png", 30)}
KEY = {k: f"rib-p{15 + i}" for i, k in enumerate(PT)}
SOL = {"tenda1": (84, 26), "tenda2": (80, 26), "fogueira": (30, 12), "arco1": (96, 18), "arco2": (90, 18), "pilar1": (30, 14), "pilar2": (32, 14),
       "pilar3": (32, 14), "naufragio": (170, 44), "bandeira": (18, 10), "barril": (20, 10), "caixote": (22, 10)}
TEMA = {   # (peça, fração x, fração y) dentro da sala; longe do centro e das linhas das pontes
 "rio-03": [("tenda1", .2, .25), ("tenda2", .8, .22), ("fogueira", .3, .62), ("barril", .12, .7), ("caixote", .17, .76), ("barril", .86, .7)],
 "rio-10": [("arco1", .2, .2), ("pilar1", .82, .2), ("pilar3", .14, .82), ("pilar2", .86, .8)],
 "rio-13": [("arco2", .82, .2), ("pilar2", .18, .22), ("pilar1", .16, .8), ("pilar3", .84, .82)],
 "rio-12": [("naufragio", .2, .82), ("barril", .78, .78), ("caixote", .84, .74), ("barril", .88, .84)],
 "rio-20": [("runas", .5, .62, "flat"), ("arco1", .5, .08), ("bandeira", .3, .1), ("bandeira", .7, .1), ("pilar1", .12, .3), ("pilar3", .88, .3), ("pilar2", .14, .85), ("pilar1", .86, .85)],
 "rio-00": [("pilar3", .85, .2)], "rio-22": [("caixote", .15, .25), ("barril", .2, .2)],
}
for R in rooms:
    q = R["rect"]
    for it in TEMA.get(R["id"], []):
        k, fx, fy = it[:3]; c, r = q["x"] + int(fx * q["w"]), q["y"] + int(fy * q["h"])
        if len(it) > 3:   # plano no chão (círculo de runas): sem colisão, por baixo de tudo
            R["decor"].append({"type": "sprite", "tex": KEY[k], "col": c, "row": r, "solid": False, "flat": True, "depth": 1}); continue
        bw, bh = SOL[k]; R["decor"] = [d for d in R["decor"] if not (d.get("type") == "sprite" and abs(d["col"] - c) <= 2 and abs(d["row"] - r) <= 2)]
        R["decor"].append({"type": "sprite", "tex": KEY[k], "col": c, "row": r, "solid": True, "bw": bw, "bh": bh})
    if R["id"] == "rio-20":   # o chefe nasce no centro do círculo de runas
        R["bossCol"], R["bossRow"] = q["x"] + q["w"] // 2, q["y"] + int(.62 * q["h"]) - 1
json.dump({KEY[k]: v for k, v in PT.items()}, open(os.path.join(SRC, "ilhas_props.json"), "w"))
RR = {r["id"]: r["rect"] for r in rooms}
def hcor(a, b, wid=3):   # ponte horizontal entre a (esquerda) e b (direita), na faixa vertical comum
    A, Bq = RR[a], RR[b]; y0 = max(A["y"], Bq["y"]) + 3; y1 = min(A["y"] + A["h"], Bq["y"] + Bq["h"]) - 3
    yy = (y0 + y1) // 2 - wid // 2; return {"x": A["x"] + A["w"], "y": yy, "w": Bq["x"] - (A["x"] + A["w"]), "h": wid}
def vcor(a, b, wid=3):   # ponte vertical entre a (em cima) e b (embaixo)
    A, Bq = RR[a], RR[b]; x0 = max(A["x"], Bq["x"]) + 3; x1 = min(A["x"] + A["w"], Bq["x"] + Bq["w"]) - 3
    xx = (x0 + x1) // 2 - wid // 2; return {"x": xx, "y": A["y"] + A["h"], "w": wid, "h": Bq["y"] - (A["y"] + A["h"])}
corr = [vcor("rio-03", "rio-01"), hcor("rio-01", "rio-12"), vcor("rio-00", "rio-03"), hcor("rio-00", "rio-10"), vcor("rio-10", "rio-13"),
        hcor("rio-03", "rio-13"), hcor("rio-13", "rio-21"), hcor("rio-12", "rio-22"), vcor("rio-21", "rio-22"), vcor("rio-13", "rio-12"),
        vcor("rio-20", "rio-21", 2)]
bc = corr[-1]; doors = [{"col": bc["x"], "row": RR["rio-21"]["y"] - 1, "orientation": "h", "rooms": ["rio-20", "rio-21"], "model": "gate"}]
ent = RR["rio-01"]; spawn = {"col": ent["x"] + ent["w"] // 2, "row": ent["y"] + ent["h"] // 2 + 2}
body = ('world:' + json.dumps({"cols": W, "rows": H}, separators=(",", ":")) + ',rooms:' + json.dumps(rooms, ensure_ascii=False, separators=(",", ":")) +
        ',corridors:' + json.dumps(corr, separators=(",", ":")) + ',doors:' + json.dumps(doors, separators=(",", ":")) + ',playerSpawn:' + json.dumps(spawn, separators=(",", ":")) + ',next:null}')
s = open(B, encoding="utf-8").read(); i = s.index('rio:{id:"rio",name:"Ilhas",theme:'); a = s.index('world:', i); e = s.index(',next:null}', a) + len(',next:null}')
s = s[:a] + body + s[e:]; open(B, "w", encoding="utf-8").write(s)
# geometria para o build_ilhas.py
grid = [["#"] * W for _ in range(H)]
for q in [r["rect"] for r in rooms] + corr:
    for yy in range(q["y"], q["y"] + q["h"]):
        for xx in range(q["x"], q["x"] + q["w"]): grid[yy][xx] = "."
json.dump({"world": {"cols": W, "rows": H}, "rooms": [{"id": r["id"], "name": r["name"], "rect": r["rect"], "boss": r.get("boss")} for r in rooms],
           "corr": corr, "doors": doors, "spawn": spawn, "grid": ["".join(g) for g in grid]}, open(os.path.join(SRC, "rio_geo.json"), "w"), ensure_ascii=False)
print("salas", len(rooms), "pontes", len(corr), "início", spawn, "portão", doors[0]); [print(c) for c in corr]
