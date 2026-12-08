"""p216.287 — gera version.json (versão publicada) e grava a versão no index.html.
Chamado por build_asset_versions.py (passo 3 da rotina de publicação), então não precisa rodar à parte.
- Versão e cache vêm do cabeçalho do LEIA-ME.txt ("(versão p216.NNN · cache ...)").
- O jogo aberto consulta version.json de tempos em tempos; se for diferente da versão com que abriu, mostra o aviso
  "Nova versão disponível — toque para atualizar".
- assets/novidades.json alimenta o botão Novidades do menu (10 primeiras). Se a versão atual não estiver lá, entra
  automaticamente com o título do LEIA-ME (vale escrever um texto para o jogador depois)."""
import datetime, json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
leia = open(os.path.join(R, "LEIA-ME.txt"), encoding="utf-8").read()
m = re.search(r"\(versão (p[\d.]+) · cache ([^)]+)\)", leia)
ver, cache = m.group(1), m.group(2)
N = os.path.join(R, "assets", "novidades.json")
nov = json.load(open(N, encoding="utf-8"))
if not any(i.get("v") == ver for i in nov["itens"]):
    t = re.search(r"^" + re.escape(ver.upper()) + r" — (.+)$", leia, re.M)
    tit = (t.group(1) if t else "Atualização").strip().capitalize()
    nov["itens"].insert(0, {"v": ver, "data": datetime.date.today().strftime("%d/%m/%Y"), "titulo": tit, "linhas": []})
    json.dump(nov, open(N, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("novidades.json: entrada automática para", ver, "— escreva as linhas para o jogador")
for d in (R, os.path.join(R, "Projeto atualizado")):
    if os.path.isdir(d):
        json.dump({"v": ver, "cache": cache}, open(os.path.join(d, "version.json"), "w", encoding="utf-8"))
ix = os.path.join(R, "index.html"); h = open(ix, encoding="utf-8").read()
tag = f'<meta name="dg-version" content="{ver}">'
h2 = re.sub(r'<meta name="dg-version" content="[^"]*">', tag, h) if 'name="dg-version"' in h else h.replace("<head>", "<head>\n  " + tag, 1)
h2 != h and open(ix, "w", encoding="utf-8").write(h2)
print("version.json:", ver)
