#!/usr/bin/env python3
"""Esconde a opção de dublagem em português nos ajustes (fica English / Desligado). Idempotente."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = '[["pt","Português"],["en","English"],["off","set.off"]]'
NEW = '[["en","English"],["off","set.off"]]'
for base in (ROOT, os.path.join(ROOT, "Projeto atualizado")):
    b = os.path.join(base, "assets", "index-D6qIWtA7-p209.js")
    if not os.path.isfile(b): continue
    s = open(b, encoding="utf-8").read()
    if OLD in s:
        assert s.count(OLD) == 1
        s = s.replace(OLD, NEW); open(b, "w", encoding="utf-8").write(s); print("opção PT removida:", os.path.relpath(b, ROOT))
    else:
        print("já aplicado:", os.path.relpath(b, ROOT))
