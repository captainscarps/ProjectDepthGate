"""Anexa scripts/source/limpeza-assets.js ao bundle (bloco com marcador, re-executável)."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "assets", "index-D6qIWtA7-p209.js")
SRC = open(os.path.join(ROOT, "scripts", "source", "limpeza-assets.js"), encoding="utf-8").read()
s = open(B, encoding="utf-8").read(); T = "/*__LIMPEZA__*/"
while T in s:
    a = s.index(T); b = s.index(T, a + 1); s = s[:a] + s[b + len(T):]
open(B, "w", encoding="utf-8").write(s + T + "\n" + SRC + "\n" + T)
print("limpeza de assets")
