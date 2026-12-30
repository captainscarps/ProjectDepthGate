"""
Heróis andando para cima, para baixo e nas diagonais (folhas *-dirs.png geradas em scripts/hero_dirs/).
Código em scripts/source/hero-dirs.js. Re-executável. "--remover" desliga.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUNDLE = os.path.join(ROOT, "assets", "index-D6qIWtA7-p209.js")
MIRROR = os.path.join(ROOT, "Projeto atualizado", "assets", "index-D6qIWtA7-p209.js")
SRC = open(os.path.join(ROOT, "scripts", "source", "hero-dirs.js"), encoding="utf-8").read()
s = open(BUNDLE, encoding="utf-8").read()
T = "/*__HERODIRS__*/"
onde = s.index(T) if T in s else len(s)   # p216.428: troca no mesmo lugar (a ordem dos módulos importa)
while T in s:
    a = s.index(T); b = s.index(T, a + 1); s = s[:a] + s[b + len(T):]
import sys
if "--remover" not in sys.argv:  # com --remover só tira o bloco do jogo (os heróis voltam ao perfil em todas as direções)
    s = s[:onde] + T + "\n" + SRC + "\n" + T + s[onde:]
for p in (BUNDLE, MIRROR):
    if os.path.isdir(os.path.dirname(p)):
        open(p, "w", encoding="utf-8").write(s)
print("direções dos heróis", "removidas" if "--remover" in sys.argv else "aplicadas")
