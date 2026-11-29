#!/usr/bin/env python3
"""Lista arquivos de assets/ (imagens) que nenhum código do jogo referencia — nem pelo caminho, nem pelo nome, nem por
um modelo de caminho com ${...} (ex.: `assets/pixel-art/characters/${a}-${r}-body.png`).
  python3 scripts/varrer_assets.py            → relatório em /tmp/assets-sem-uso.txt
"""
import os, re, json, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXT = (".png", ".jpg", ".jpeg", ".webp", ".gif")
files = []
for d, _, fs in os.walk(os.path.join(ROOT, "assets")):
    for f in fs:
        if f.lower().endswith(EXT): files.append(os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, "/"))
corpus = []
for p in ["index.html", "sw.js"] + [os.path.join("assets", f) for f in os.listdir(os.path.join(ROOT, "assets")) if f.endswith((".js", ".css"))]:
    fp = os.path.join(ROOT, p)
    if os.path.exists(fp): corpus.append(open(fp, encoding="utf-8", errors="ignore").read())
for d, _, fs in os.walk(os.path.join(ROOT, "assets")):   # atlas/manifestos json referenciam imagens
    for f in fs:
        if f.endswith(".json"): corpus.append(open(os.path.join(d, f), encoding="utf-8", errors="ignore").read())
C = "\n".join(corpus)
# modelos com ${...} ou concatenação "…/" + x + ".png"
tpls = set(re.findall(r"`([^`]{0,160}?\.(?:png|jpg|jpeg|webp))`", C)) | set(re.findall(r"\$\{[^}]+\}[^`'\"\s]{0,60}\.(?:png|jpg|webp)", C))
rx = []
for t in tpls:
    if "${" not in t: continue
    t = t.split("assets/")[-1]
    parts = re.split(r"\$\{[^}]*\}", t)
    lit = "".join(parts).replace(".png", "").replace(".jpg", "").replace(".webp", "")
    if len(lit.strip("/-_.")) < 4: continue          # genérico demais (ex.: `${P}${k}.png`): não serve de prova
    rx.append(re.compile(".*".join(re.escape(x) for x in parts) + "$"))
# concatenações: "x/" + v + "-sufixo.png"
cat = set(re.findall(r"[\"']([a-z0-9_\-]+\.(?:png|jpg|webp))[\"']", C))   # sufixos soltos
unused = []
for f in files:
    rel = f[len("assets/"):]; base = os.path.basename(f); stem = base.rsplit(".", 1)[0]
    if rel in C or base in C: continue
    if any(r.search(rel) for r in rx): continue
    if re.search(r"[\"'`/]" + re.escape(stem) + r"[\"'`]", C): continue   # chave igual ao nome do arquivo (carregado por nome)
    unused.append(f)
tot = sum(os.path.getsize(os.path.join(ROOT, f)) for f in unused)
open("/tmp/assets-sem-uso.txt", "w").write("\n".join(unused))
print(len(files), "imagens;", len(unused), "sem referência;", round(tot / 1048576, 1), "MB")
