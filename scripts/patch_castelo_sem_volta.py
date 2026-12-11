"""p216.300 — Castelo de Valdrak é ponto sem retorno: a tela de derrota não oferece mais "VOLTAR À FLORESTA" no castelo
e retreatToForest() recusa sair de lá (proteção extra). Idempotente."""
import pathlib, sys
P = pathlib.Path(__file__).resolve().parent.parent / 'assets' / 'index-D6qIWtA7-p209.js'
s = P.read_text(encoding='utf-8')
A = '(__HUBD.includes(i?.levelId)||i?.levelId==="castle")?[{label:__L3("VOLTAR À FLORESTA"'
B = '__HUBD.includes(i?.levelId)?[{label:__L3("VOLTAR À FLORESTA"'
C = 'retreatToForest(){const g=this.scene.get("Game");if(!g)return;'
D = 'retreatToForest(){const g=this.scene.get("Game");if(!g)return;if(g.level?.id==="castle"||g.level?.castle2)return;/*__CASTSEMVOLTA__*/'
if '__CASTSEMVOLTA__' in s: print('já aplicado'); sys.exit(0)
assert s.count(A) == 1 and s.count(C) == 1
s = s.replace(A, B).replace(C, D)
P.write_text(s, encoding='utf-8'); print('ok')
