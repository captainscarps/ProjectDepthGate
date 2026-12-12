"""p216.307 — item CONQUISTAS no menu principal (logo depois de COLECIONÁVEIS / antes de CÓDICE). Re-executável."""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "assets" / "index-D6qIWtA7-p209.js"
s = P.read_text(encoding="utf-8")
A = 'action:()=>__collectiblesOpen(this)},{label:__L3("CÓDICE","CODEX","CÓDICE"),enabled:!0'
B = 'action:()=>__collectiblesOpen(this)},/*__ACHMENU__*/{label:__L3("CONQUISTAS","ACHIEVEMENTS","LOGROS"),enabled:!0,action:()=>window.__achOpen?.()},{label:__L3("CÓDICE","CODEX","CÓDICE"),enabled:!0'
if "/*__ACHMENU__*/" in s: print("já aplicado")
else:
    assert s.count(A) == 1, s.count(A)
    P.write_text(s.replace(A, B), encoding="utf-8"); print("ok")
