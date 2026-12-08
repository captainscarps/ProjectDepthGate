"""p216.282 — tela "O QUE VOCÊ FAZ?" do desfecho: botões mais largos (196 px), mais espaço entre eles e o texto do botão
encolhe até caber ("ENFRENTAR A GUARDIÃ" vazava para fora). A descrição embaixo acompanha a largura. Idempotente."""
import os, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(R, "assets", "index-D6qIWtA7-p209.js")
s = open(B, encoding="utf-8").read()
a = s.index("function __choice(ui,S,cb){"); b = s.index("cb(opts[sel][0])};paint()}", a) + len("cb(opts[sel][0])};paint()}")
f = s[a:b]
if "/*esc282*/" in f: print("já aplicado"); raise SystemExit(0)
g = f.replace("(k-(opts.length-1)/2)*168", "(k-(opts.length-1)/2)*204")
g = g.replace("setDisplaySize(160,40)", "setDisplaySize(196,40)").replace("rectangle(x,y,160,40,", "rectangle(x,y,196,40,").replace("zone(x,y,160,40)", "zone(x,y,196,40)")
g = g.replace("wordWrap:{width:150}", "wordWrap:{width:186}")
g = g.replace("R.add([b,t,d,z]);return{b,t}", "R.add([b,t,d,z]);/*esc282*/for(let fs=14;fs>9&&t.width>146;fs--)t.setFontSize(fs);return{b,t}")
assert g.count("196,40") >= 3 and "/*esc282*/" in g, "padrões"
s = s[:a] + g + s[b:]
open(B, "w", encoding="utf-8").write(s)
M = os.path.join(R, "Projeto atualizado", "assets", "index-D6qIWtA7-p209.js")
os.path.isdir(os.path.dirname(M)) and shutil.copyfile(B, M)
print("OK — escolha final")
