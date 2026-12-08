"""p216.292 — opção MOSTRAR HUD nas Configurações (aba GERAL), padrão ligado.
Lida por scripts/source/sem-hud.js (settings.hud === false esconde a interface de jogo). Idempotente."""
import os, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(R, "assets", "index-D6qIWtA7-p209.js")
s = open(B, encoding="utf-8").read()
if '{key:"hud",' in s: print("já aplicado"); raise SystemExit(0)
def rep(o, n):
    global s; assert s.count(o) == 1, (s.count(o), o[:60]); s = s.replace(o, n)
rep('["off","set.off"],["moderate","set.goreMod"],["heavy","set.goreHeavy"]]},',
    '["off","set.off"],["moderate","set.goreMod"],["heavy","set.goreHeavy"]]},{key:"hud",labelKey:"set.hud",type:"toggle"},')
rep('["language","voiceLang","screenShake","damageNumbers","gore"]', '["language","voiceLang","screenShake","damageNumbers","gore","hud"]')
rep('damageNumbers:!0,gore:"heavy",', 'damageNumbers:!0,gore:"heavy",hud:!0,')
for a, b in [('"set.gore":"SANGUE"', '"set.hud":"MOSTRAR HUD"'),
             ('"set.gore":"BLOOD"', '"set.hud":"SHOW HUD"'),
             ('"set.gore":"SANGRE"', '"set.hud":"MOSTRAR HUD"')]:
    rep(a, a + "," + b)
open(B, "w", encoding="utf-8").write(s)
M = os.path.join(R, "Projeto atualizado", "assets", "index-D6qIWtA7-p209.js")
os.path.isdir(os.path.dirname(M)) and shutil.copyfile(B, M)
print("OK — opção Mostrar HUD")
