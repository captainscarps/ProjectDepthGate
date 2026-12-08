"""p216.287 — confere se cada bloco do bundle é igual ao arquivo-fonte que o gerou (scripts/source/*.js).
Uso: python3 scripts/verificar_fontes.py [--diff]
Lista os blocos IGUAIS e os DIFERENTES. "Diferente" quer dizer que alguém mexeu direto no bundle (ou na fonte sem
rodar o patch): rodar o patch daquele bloco desfaria a mudança. Blocos aninhados (um marcador dentro de outro) são
ignorados na comparação. Ver scripts/MAPA-DO-CODIGO.md."""
import ast, os, re, sys, difflib
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = open(os.path.join(R, "assets", "index-D6qIWtA7-p209.js"), encoding="utf-8").read()
SRC = os.path.join(R, "scripts", "source")
def blocks_of(script):
    t = open(os.path.join(R, "scripts", script), encoding="utf-8").read()
    m = re.search(r"^BLOCKS\s*=\s*(\[.*\])", t, re.M)
    if m: return [(a, [b]) for a, b in ast.literal_eval(m.group(1))]
    m = re.search(r"^PARTS\s*=\s*(\[.*?\])$", t, re.M); mk = re.search(r'T\s*=\s*"(/\*__[A-Z0-9_]+__\*/)"', t)
    if m and mk: return [(mk.group(1), ast.literal_eval(m.group(1)))]
    return []
MAP = []
for sc in ["patch_book_ui.py", "patch_endless_trees.py"]: MAP += [(sc, a, b) for a, b in blocks_of(sc)]
MAP += [("patch_ajustes.py", "/*__AJUSTES__*/", ["ajustes.js"]), ("patch_arctic_prologue.py", "/*__ARC__*/", ["arctic-prologue.js"]),
        ("patch_voice_webaudio.py", "/*__VWA__*/", ["voice-webaudio.js"])]
def inner(T):
    ps = [m.start() for m in re.finditer(re.escape(T), B)]
    if len(ps) < 2: return None
    a, b = max(((ps[i], ps[i + 1]) for i in range(0, len(ps) - 1, 2)), key=lambda q: q[1] - q[0])   # o maior par
    x = B[a + len(T):b]
    x = re.sub(r'\ntry\{wt\.scene\.add\("ArcticPrologue",__ArcticPrologue,!1\)\}catch\(e\)\{\}\n/\*§\*/$', "", x)
    for M in sorted(set(re.findall(r"/\*__[A-Z0-9_]+__\*/", x))):
        while x.count(M) >= 2: i = x.index(M); j = x.index(M, i + 1); x = x[:i] + x[j + len(M):]
    return x
def norm(s): return "\n".join(l.rstrip() for l in s.strip().splitlines() if l.strip())
iguais, dif, falta = 0, [], []
for sc, T, files in MAP:
    x = inner(T)
    if x is None: falta.append((sc, T)); continue
    try: src = "\n".join(open(os.path.join(SRC, f), encoding="utf-8").read() for f in files)
    except FileNotFoundError as e: falta.append((sc, T + " sem fonte " + str(e.filename))); continue
    if norm(src) == norm(x): iguais += 1
    else:
        d = list(difflib.unified_diff(norm(src).splitlines(), norm(x).splitlines(), "fonte", "bundle", lineterm="", n=0))
        dif.append((sc, T, files, len([l for l in d if l[:1] in "+-" and l[:3] not in ("+++", "---")]), d))
print(f"blocos iguais à fonte: {iguais}")
for sc, T, files, n, d in dif:
    print(f"DIFERENTE  {T:24} {sc:26} {','.join(files)[:60]}  ({n} linhas)")
    if "--diff" in sys.argv: print("\n".join(l[:220] for l in d[:60]))
for sc, T in falta: print(f"sem bloco  {T} ({sc})")
sys.exit(1 if dif else 0)
