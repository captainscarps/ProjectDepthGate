"""p216.428 — auditoria das animações de movimento de todos os heróis e skins. Mede as folhas (não presume nada) e grava:
  ferramentas/animacoes.json   lista que a página ferramentas/animacoes.html mostra
  docs/auditoria-animacoes.md  tabela por herói e skin
Para cada direção: linha existe? quantos quadros diferentes? os 8 quadros não são cópia do perfil? a corrida é diferente da caminhada?"""
import glob, json, os
import numpy as np
from PIL import Image
C = "assets/pixel-art/characters/"
NOME = {"warrior": "Guerreiro", "archer": "Arqueiro", "mage": "Maga", "rogue": "Ladina", "necromancer": "Necromante", "shaman": "Xamã (Araí)", "berserker": "Samurai", "druid": "Druida", "hunter": "Caçador", "scarps": "Scarps", "dan": "Dan"}
SK = {"pack": "Original", "nh": "Lendária (cabeça descoberta)", "kyudo": "Kyudo", "rubro": "Samurai Rubro", "oni": "Oni", "ronin": "Ronin", "corvo": "Corvo", "selvagem": "Selvagem", "urso": "Forma: urso", "tigre": "Forma: tigre", "pantera": "Forma: pantera", "javali": "Forma: javali", "lobisomem": "Forma: lobisomem",
      "lobo": "Lobo", "vendaval": "Vendaval", "ossos": "Ossário", "esmeralda": "Esmeralda", "penas": "Penas", "dh": "Caçador de Dragão", "saqueador": "Saqueador", "templario": "Templário", "marinho": "Casaca da Marinha", "musgo": "Musgo", "negro": "Bandeira Negra", "aco": "Aço Frio", "carvao": "Fuligem", "exo": "Exoesqueleto"}
cel = lambda a, i, W: a[i // W * 128:i // W * 128 + 128, i % W * 128:i % W * 128 + 128]
def cx(q): m = q[..., 3] > 60; return m
def igual(p, q):
    m, n = cx(p), cx(q); u = (m | n).sum(); same = (m & n & (np.abs(p[..., :3].astype(int) - q[..., :3].astype(int)).max(2) < 12)).sum(); return same / max(1, u)
out, md = [], ["# Animações de movimento por herói e skin", "", "Gerada por `python3 scripts/auditoria_animacoes.py`. Cada célula mostra caminhada/corrida: quadros diferentes no ciclo. As diagonais e o lado para a esquerda são o espelho da direita, como no resto do jogo.", "", "| Personagem | Skin | Frente | Costas | Lateral | Diagonal frente | Diagonal costas | Parado |", "|---|---|---|---|---|---|---|---|"]
ruim = 0
for f in sorted(glob.glob(C + "*-dirs.png")):
    n = os.path.basename(f)[:-9]; h, s = n.split("-", 1); J = json.load(open(C + h + "-pack.json")); a = np.array(Image.open(f).convert("RGBA")); t = s.startswith("pack-t"); W = a.shape[1] // 128
    bn = f"{C}{h}-{'pack-' + s[5:] if t else s}-body.png"; B = np.array(Image.open(bn).convert("RGBA")); BW = B.shape[1] // 128; P = {k: [cel(B, i, BW) for i in J["map"][k]] for k in ("idle", "walk", "run")}
    dif = lambda L: sum(1 for i, q in enumerate(L) if cx(q).sum() > 300 and all(igual(q, L[j]) < .985 for j in range(i)))
    nome = "Camada " + str(int(s[-1]) + 1) if t else SK.get(s, s); R = {"folha": n, "heroi": NOME[h], "skin": nome, "walk": J["map"]["walk"], "run": J["map"]["run"], "idle": J["map"]["idle"], "body": os.path.basename(bn), "bw": BW, "dir": {}, "erros": []}
    for r, d in enumerate(("Frente", "Costas", "Diagonal frente", "Diagonal costas")):
        w = [cel(a, r * W + c, W) for c in range(1, 9)]; u = [cel(a, (r + 4) * W + c, W) for c in range(1, 9)]; nw, nu = dif(w), dif(u); R["dir"][d] = [nw, nu]
        lado = max(igual(q, p) for q in w + u for p in P["walk"] + P["run"] + P["idle"][:1])
        if nw < 5: R["erros"].append(f"{d}: caminhada com {nw} quadros")
        if nu < 5: R["erros"].append(f"{d}: corrida com {nu} quadros")
        if lado > .9: R["erros"].append(f"{d}: usa o desenho de lado")
        if max(igual(x, y) for x in w for y in u) > .97 and np.mean([max(igual(x, y) for y in w) for x in u]) > .95: R["erros"].append(f"{d}: corrida igual à caminhada")
    R["dir"]["Lateral"] = [dif(P["walk"]), dif(P["run"])]
    if np.mean([max(igual(x, y) for y in P["walk"]) for x in P["run"]]) > .95: R["erros"].append("Lateral: corrida igual à caminhada")
    R["parado"] = a.shape[0] // 128 >= 9; R["parado"] or R["erros"].append("sem respiração parada")
    ruim += bool(R["erros"]); out.append(R); D = R["dir"]; c = lambda k: "/".join(map(str, D[k]))
    md.append(f"| {NOME[h]} | {nome} | {c('Frente')} | {c('Costas')} | {c('Lateral')} | {c('Diagonal frente')} | {c('Diagonal costas')} | {'sim' if R['parado'] else 'não'} |"); R["erros"] and print(n, R["erros"])
md += ["", f"Folhas conferidas: {len(out)}. Com problema: {ruim}."]; os.makedirs("docs", exist_ok=True); open("docs/auditoria-animacoes.md", "w").write("\n".join(md) + "\n"); json.dump(out, open("ferramentas/animacoes.json", "w"), ensure_ascii=False, separators=(",", ":")); print(len(out), "folhas,", ruim, "com problema")
