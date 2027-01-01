"""Anexa scripts/source/limpeza-assets.js ao bundle (bloco com marcador, re-executável)."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "assets", "index-D6qIWtA7-p209.js")
SRC = open(os.path.join(ROOT, "scripts", "source", "limpeza-assets.js"), encoding="utf-8").read()
s = open(B, encoding="utf-8").read(); T = "/*__LIMPEZA__*/"; novo = T + "\n" + SRC + "\n" + T
if T in s: a = s.index(T); b = s.index(T, a + 1) + len(T); s = s[:a] + novo + s[b:]      # troca no lugar: outros blocos usam as constantes daqui
else: s += novo + "\n"
open(B, "w", encoding="utf-8").write(s)
print("limpeza de assets")
