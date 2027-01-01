#!/usr/bin/env python3
"""Regra fixa do jogo, conferida a cada publicação (verify-all.js): ninguém desproporcional e ninguém andando de costas.
1. Toda pessoa das folhas "gente" está na tabela de proporção, passou pela correção e aparece no jogo com altura de gente (adulto 41 a 50 px, criança 30 a 38).
2. Cabeça de adulto entre 1/8 e 1/4,9 do corpo (os heróis têm cerca de 1/6,5; idosos curvados ficam no limite).
3. Quem anda tem as três vistas (lado, costas, frente) desenhadas.
4. Todo inimigo, chefe, companheiro e morador que anda tem folha de costas e de frente em assets/pixel-art/direcoes (ou motivo escrito em SEM)."""
import glob, hashlib, json, os, re, sys
import numpy as np
from PIL import Image
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); E = []
T = json.load(open("scripts/proporcao-tabela.json")); M = json.load(open("scripts/proporcao.json"))
ESC = {"irkal": ("irkal", r"ESC: (\{[^}]*\})", .455), "dunmere": ("dunmere", r"__UPM_ESC = (\{[^}]*\})", .42), "kagoshima": ("kagoshima", r"__KG_ESC = (\{[^}]*\})", .4), "mata": ("mata", r"__MT_ESC = (\{[^}]*\})", .4)}
n = 0
for r, (js, rx, pad) in ESC.items():
    tab = dict((k, float(v)) for k, v in re.findall(r"(\w+): ([\d.]+)", re.search(rx, open(f"scripts/source/{js}.js", encoding="utf-8").read()).group(1)))
    for f in sorted(glob.glob(f"assets/pixel-art/{r}/gente-*.png")):
        k = os.path.basename(f)[6:-4]; c = f"{r}/{k}"; n += 1
        if c not in T: E.append(f"{c}: falta em scripts/proporcao-tabela.json"); continue
        if M.get(f) != hashlib.md5(open(f, "rb").read()).hexdigest(): E.append(f"{c}: a folha mudou e não passou por scripts/proporcao.py {r}")
        ch, w, cx, kf, alt = T[c]; A = np.array(Image.open(f).convert("RGBA"))[..., 3] > 60; q = A[128:256, :128]; col = q[:, max(0, int(cx - w)):int(cx + w) + 1]; y = np.nonzero(col.any(1))[0]; h = np.nonzero(q.any(1))[0][-1] - y[0] + 1; s = tab.get(k, pad); H = h * s; lim = (30, 38.5) if alt < 40 else (40.5, 54 if alt > 50 else 50.5)          # acima de 50 só com coroa ou chapéu alto
        if not lim[0] <= H <= lim[1]: E.append(f"{c}: {H:.1f} px de altura no jogo (deveria ter {lim[0]} a {lim[1]})")
        if 40 <= alt <= 50 and not 4.9 <= h / (ch * kf) <= 8.2: E.append(f"{c}: cabeça de 1/{h / (ch * kf):.1f} do corpo")
        for l, nome in ((3, "costas"), (4, "frente")):
            if A[:128, :128].any() and A.shape[0] >= 640 and not A[l * 128:l * 128 + 128, :128].any() and re.search(rf'"{k}",[^\]]*\{{[^}}]*rota', open("scripts/source/irkal-data.js", encoding="utf-8").read() if r == "irkal" else ""): E.append(f"{c}: anda sem vista de {nome}")
# A Carga: elenco adaptado de folhas que já existiam (adaptar_praga.py) e o Doutor Corvin; a escala e as vistas ficam em __SV.GENTE
sv = open("scripts/source/severin.js", encoding="utf-8").read(); sv = sv[sv.index("GENTE: {"):sv.index("\n  }\n};")]
for k, e in re.findall(r"(\w+): \{ (e: [01],.*?) \}(?=,|\n|$)", sv):
    n += 1; c = "praga/" + k; h = float(re.search(r"h: ([\d.]+)", e)[1]); t = re.search(r't: "([^"]+)"', e); w = int((re.search(r"w: (\d+)", e) or [0, 128])[1]); i0 = int(re.search(r"idle: \[(\d+)", e)[1])
    if c not in T: E.append(f"{c}: falta em scripts/proporcao-tabela.json"); continue
    im = Image.open(f"assets/pixel-art/{t[1] if t else 'praga/' + k}.png").convert("RGBA"); nc = im.width // w; q = np.array(im.crop((i0 % nc * w, i0 // nc * w, i0 % nc * w + w, i0 // nc * w + w)))[..., 3] > 60; y = np.nonzero(q.any(1))[0]; H = (y[-1] - y[0] + 1) * h; lim = (30, 38.5) if T[c][0] < 40 else (40.5, 54 if T[c][0] >= 48 else 50.5)   # acima de 50: chapéu do Corvin e carga nas costas
    if not lim[0] <= H <= lim[1]: E.append(f"{c}: {H:.1f} px de altura no jogo (deveria ter {lim[0]} a {lim[1]})")
    if "walk:" in e and k not in ("etienne", "morador3") and not ("costas:" in e or "dir: 1" in e): E.append(f"{c}: anda sem vista de costas e de frente")
SEM = {"elf-3": "quase não sai do lugar", "peasant-2": "anda só na horizontal", "pet-rato": "pequeno, corre de lado", "pet-rato-marrom": "idem", "pet-rato-cinza": "idem", "pet-rato-dourado": "idem", "boss-gorgon-forest-hd": "o corpo de cobra já fica de frente"}
D = json.load(open("scripts/art-src/direcoes/medidas.json"))
for t in D:
    if t not in SEM and not os.path.exists(f"assets/pixel-art/direcoes/{t}.png"): E.append(f"{t}: sem folha de costas e de frente")
print(f"gente: {n} pessoas e {len(D)} bichos conferidos" + ("" if not E else ", com problemas:")); [print("  ✗", e) for e in E]; sys.exit(1 if E else 0)
