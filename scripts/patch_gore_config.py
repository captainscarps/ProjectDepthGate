"""p216.288 — opção SANGUE nas Configurações (aba GERAL): Desligado / Moderado / Pesado (padrão Pesado).
Lida por scripts/source/gore.js (settings.gore = "off" | "moderate" | "heavy"). Idempotente."""
import os, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(R, "assets", "index-D6qIWtA7-p209.js")
s = open(B, encoding="utf-8").read()
if '{key:"gore",' in s: print("já aplicado"); raise SystemExit(0)
def rep(o, n):
    global s; assert s.count(o) == 1, (s.count(o), o[:60]); s = s.replace(o, n)
rep('{key:"damageNumbers",labelKey:"set.dmgNumbers",type:"toggle"},', '{key:"damageNumbers",labelKey:"set.dmgNumbers",type:"toggle"},{key:"gore",labelKey:"set.gore",type:"choice",options:[["off","set.off"],["moderate","set.goreMod"],["heavy","set.goreHeavy"]]},')
rep('["language","voiceLang","screenShake","damageNumbers"]', '["language","voiceLang","screenShake","damageNumbers","gore"]')
rep('screenShake:!0,damageNumbers:!0,pixelPerfect:!0,', 'screenShake:!0,damageNumbers:!0,gore:"heavy",pixelPerfect:!0,')
for a, b in [('"set.dmgNumbers":"NÚMEROS DE DANO"', '"set.gore":"SANGUE","set.goreMod":"MODERADO","set.goreHeavy":"PESADO"'),
             ('"set.dmgNumbers":"DAMAGE NUMBERS"', '"set.gore":"BLOOD","set.goreMod":"MODERATE","set.goreHeavy":"HEAVY"'),
             ('"set.dmgNumbers":"NÚMEROS DE DAÑO"', '"set.gore":"SANGRE","set.goreMod":"MODERADA","set.goreHeavy":"INTENSA"')]:
    rep(a, a + "," + b)
open(B, "w", encoding="utf-8").write(s)
M = os.path.join(R, "Projeto atualizado", "assets", "index-D6qIWtA7-p209.js")
os.path.isdir(os.path.dirname(M)) and shutil.copyfile(B, M)
print("OK — opção Sangue")
