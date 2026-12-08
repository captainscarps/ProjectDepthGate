"""p216.280 — Missões da Floresta da Cripta separadas.
"O Cérbero da Podridão" (pedida pela Guardiã) é a missão de ir à Cripta; "A Velha da Cabana" só vira missão quando a
Guardiã descobre o envenenamento (wqRev). Sai o falso "MISSÃO SECUNDÁRIA CONCLUÍDA: A VELHA DA CABANA" ao comer a
fruta; entram "MISSÃO CONCLUÍDA" ao matar o Cérbero e ao matar a bruxa.
Aplica no bundle e nos fontes (quests.js e witch-quest.js são montados por patch_endless_trees.py, que NÃO se roda).
Idempotente."""
import os, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD_Q = '''  { id: "bruxa", title: "A Velha da Cabana", st: (S) => !__WQ.f(S, "wqCrQ") ? null : __WQ.f(S, "wqCure") ? ["done", "A bruxa caiu e o feitiço se desfez."] : __WQ.f(S, "wqRev") ? ["on", "Derrote a Bruxa das Sepulturas na porta da casa dela."] : !__WQ.f(S, "wqCrDone") ? ["on", "Derrote o Cérbero da Podridão na Floresta da Cripta."] : __WQ.f(S, "wqEat") ? ["on", "Você comeu a fruta da senhora… algo não parece certo."] : ["done", "A Floresta da Cripta está em paz."] },'''
NEW_Q = '''  { id: "cerbero", title: "O Cérbero da Podridão", st: (S) => !__WQ.f(S, "wqCrQ") ? null : __WQ.f(S, "wqCrDone") ? ["done", "O Cérbero caiu e as portas dos mortos se fecharam."] : ["on", "A Guardiã pediu: derrote o Cérbero da Podridão na Floresta da Cripta."] },
  { id: "bruxa", title: "A Velha da Cabana", st: (S) => !(__WQ.f(S, "wqRev") || __WQ.f(S, "wqCure")) ? null : __WQ.f(S, "wqCure") ? ["done", "A bruxa caiu e o feitiço da fruta se desfez."] : ["on", "A senhora da cabana era uma bruxa e te envenenou com a fruta. Derrote a Bruxa das Sepulturas na porta da casa dela."] },'''
OLD_B = '''        S.time.delayedCall(1800, () => S.scene.isActive() && S.game.events.emit("ui:banner", "MISSÃO SECUNDÁRIA CONCLUÍDA: A VELHA DA CABANA", "#8ae0b0"));\n'''
OLD_C = '''__WQ.f(S, "wqCrDone", !0); S.requestSave?.(10);'''
NEW_C = '''__WQ.f(S, "wqCrDone", !0); S.game.events.emit("ui:banner", "MISSÃO CONCLUÍDA: O CÉRBERO DA PODRIDÃO", "#8ae0b0"); S.requestSave?.(10);'''
OLD_W = '''    S.game.events.emit("ui:banner", "O FEITIÇO SE DESFEZ — A FRUTA PERDEU O EFEITO", "#c8ff9a");\n'''
NEW_W = OLD_W + '''    S.time.delayedCall(2600, () => S.scene.isActive() && S.game.events.emit("ui:banner", "MISSÃO CONCLUÍDA: A VELHA DA CABANA", "#8ae0b0"));\n'''
OLD_G = '''bruxa: ["qp-velha", L("A Velha da Cabana", "The Old Woman of the Cabin")],'''
NEW_G = '''bruxa: ["qp-guardia", L("A Guardiã", "The Guardian")], cerbero: ["qp-guardia", L("A Guardiã", "The Guardian")],'''
EDITS = [(OLD_Q, NEW_Q), (OLD_B, ""), (OLD_C, NEW_C), (OLD_W, NEW_W), (OLD_G, NEW_G)]
def apply(path, only=None):
    s = open(path, encoding="utf-8").read(); n = 0
    for o, nw in EDITS:
        if only is not None and o not in only: continue
        if nw and nw in s: continue
        if o in s: s = s.replace(o, nw, 1); n += 1
    open(path, "w", encoding="utf-8").write(s); return n
B = os.path.join(R, "assets", "index-D6qIWtA7-p209.js")
print("bundle", apply(B))
for f in ["quests.js", "witch-quest.js", "book-ui.js"]:
    print(f, apply(os.path.join(R, "scripts", "source", f)))
M = os.path.join(R, "Projeto atualizado", "assets", "index-D6qIWtA7-p209.js")
os.path.isdir(os.path.dirname(M)) and shutil.copyfile(B, M)
