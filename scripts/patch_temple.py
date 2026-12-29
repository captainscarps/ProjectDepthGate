"""Troca no pacote o bloco do Templo dos Irmãos por scripts/source/temple.js (esse arquivo não passa por patch_book_ui.py)."""
import glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INI, FIM = "/* ══ Templo dos Irmãos ══", "window.__dgTP = __TP;"
novo = open(os.path.join(ROOT, "scripts/source/temple.js"), encoding="utf-8").read()
novo = novo[novo.index(INI):novo.index(FIM) + len(FIM)]
f = glob.glob(os.path.join(ROOT, "assets/index-*-p209.js"))[0]
s = open(f, encoding="utf-8").read()
assert s.count(INI) == 1 and s.count(FIM) == 1, "marcas do templo no pacote"
s = s[:s.index(INI)] + novo + s[s.index(FIM) + len(FIM):]
open(f, "w", encoding="utf-8").write(s)
print("templo atualizado no pacote")
