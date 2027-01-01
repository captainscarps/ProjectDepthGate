#!/usr/bin/env python3
"""Corpos que faltavam: objetos em pé que o herói atravessava, medidos nas regiões prontas (auditoria de 01/01/2027).
Entrada: pasta com tud_<fase>.json (objetos, corpos e mapa de passo de 8 px tirados do jogo). Saída: scripts/source/corpos-dados.js.
Cada corpo só entra se não tirar nenhum pedaço da fase, objeto de interação ou personagem do alcance do herói.
Uso: python3 scripts/build_corpos.py <pasta>"""
import json, os, re, sys
import numpy as np
import scipy.ndimage as nd
P = sys.argv[1]; T = [  # textura|quadro, [fração da largura, altura], sobreposição mínima
 (r"^frt-|^am-tree|^fp-(tree|autumn|willow)|\|arvore|\|arv-|\|arv\d|\|(pin[AB]|car[ABC])|^rmb-p|^rib-p(4|5|14)\b|^nat-|\|nat-(palm|banan|suma)", (.2, 11), .25),
 (r"^ds-(deadtree|palmeira)", (.24, 10), .2), (r"^ds-(cact|boulder|rockpile|caixas|carroca|pilares|obelisco|estatua|tenda|house|tower|boat|costelas|log)", (.8, -.24), .2),
 (r"\|(tamareira|palma)$", (.18, 9), .3), (r"\|(lamp\d|poste\d?|lpB|placaD|placaE|bandC|rubroB|azulB|lampadas|mastro)$|^gya-lantern1", (.34, 9), .3),
 (r"\|(pot\d|chair|lenhaP|jarro_cinza|calice|vela_prata|planta\d|jun1|correntes|tear|peixes|incensoA|braseiro|nv_lanterna|blocos|muroP\d|cerca\d|eng2|balan|flC|vasosA|vasoB|bonsaiE)$|^scenery-statue|^fire-crystal|^cf-p-(grave|bucket)|^nvt-(coil|anchor)|^ald-rede", (.84, -.3), .3)]
out = {}
for f in sorted(os.listdir(P)):
    if not (f.startswith("tud_") and f.endswith(".json")): continue
    l = f[4:-5]; d = json.load(open(f"{P}/{f}"))
    if l in ("catacombs", "fortress", "ruins", "glacial", "templo") or not d.get("m"): continue
    c = d["cols"] * 4; m = np.frombuffer(d["m"].encode(), np.uint8).reshape(-1, c) - 48; livre = m == 2; lin = m.shape[0]; yy, xx = np.mgrid[:lin, :c] * 8 + 4; ok = []; nao = []
    def perto(M, x, y, r=34): j, i = int(y // 8), int(x // 8); k = r // 8; return M[max(0, j - k):j + k + 1, max(0, i - k):i + k + 1].any()
    alvo = [q for q in d["it"] + d["npc"] if perto(livre, *q)]; pj = d["pl"]
    for o in d["o"]:
        if len(o) < 9 or not livre.any(): continue
        k = f"{o[0]}|{o[1].split('#')[0]}" if o[1] else o[0]
        for r, (fw, fh), mi in T:
            if not re.search(r, k) or o[8] < mi: continue
            if l == "forest" and 3200 < o[2] < 4230 and o[3] < 900: break                          # as árvores do lago já têm corpo próprio (são cortadas)
            w = max(12, o[4] * fw); h = max(9, min(18, -fh * o[5])) if fh < 0 else fh; x, y = o[2] - w / 2, o[3] - h - 1
            if x - 12 < pj[0] < x + w + 12 and y - 12 < pj[1] < y + h + 12: break
            M = livre & ~((xx + 9 > x) & (xx - 9 < x + w) & (yy + 9 > y) & (yy - 9 < y + h)); lb, n = nd.label(M)
            if n: t = nd.sum(M, lb, range(1, n + 1)); G = lb == 1 + int(np.argmax(t))
            perd = M.sum() - G.sum() - (livre.sum() - livre_g if ok or nao else 0) if False else M.sum() - G.sum()
            ant, na = nd.label(livre); base = livre.sum() - nd.sum(livre, ant, range(1, na + 1)).max()
            if perd > base + 6 or any(not perto(M, *q) for q in alvo): nao.append(k); break
            livre = M; ok.append([round(o[2]), o[3], round(w), round(h)]); break
    if ok: out[l] = ok
    print(l, "corpos", len(ok), "recusados", nao)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "source", "corpos-dados.js"), "w").write("/* gerado por scripts/build_corpos.py: [x do pé, y do pé, largura, altura] */\nconst __CORPOS = " + json.dumps(out, separators=(",", ":")) + ";\n")
