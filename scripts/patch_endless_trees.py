"""
Árvores de Habilidades do Modo Infinito: cada herói escolhe no nível 3 a árvore defensiva ou a ofensiva
(a outra fica trancada até o fim da run). Dados, motor, habilidades novas, ganchos, itens e tela em
scripts/source/et-*.js. Re-executável.
"""
import base64
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUNDLE = os.path.join(ROOT, "assets", "index-D6qIWtA7-p209.js")
MIRROR = os.path.join(ROOT, "Projeto atualizado", "assets", "index-D6qIWtA7-p209.js")
PARTS = ["et-data.js", "et-engine.js", "et-abilities.js", "et-hooks.js", "et-items.js", "skill-picks.js", "skill-vfx.js", "endless-biomes.js", "fx-lib.js", "boss-fx.js", "elyndra.js", "graveyard.js", "witch-quest.js", "portals.js", "hero-portraits.js", "temple.js", "quests.js"]
SRC = "\n".join(open(os.path.join(ROOT, "scripts", "source", p), encoding="utf-8").read() for p in PARTS)
s = open(BUNDLE, encoding="utf-8").read()
T = "/*__ENDLESSTREES__*/"
# p216.287: troca o bloco NO LUGAR e preserva os blocos de outros scripts que foram parar dentro dele (DORF_CAVES, NAVIO,
# NEW_NPCS_REGISTRY, QUESTS2…). Antes o bloco era apagado e recolocado no fim — levava esses blocos junto e mudava a ordem,
# por isso o script "não podia ser rodado". Cada bloco aninhado volta logo depois do mesmo trecho de código que o precedia.
# --verificar: não grava; só diz se rodar mudaria o bundle.
import re as _re
NEW = None
if s.count(T) == 2:
    a = s.index(T); b = s.index(T, a + 1); inner = s[a + len(T):b]
    nest = []   # (posição no texto sem os aninhados, bloco)
    rest = inner
    while True:
        m = _re.search(r"/\*__[A-Z0-9_]+__\*/", rest)
        if not m: break
        M = m.group(0); i = m.start(); j = rest.index(M, i + len(M)) + len(M)
        nest.append((i, rest[i:j])); rest = rest[:i] + rest[j:]
    body = "\n" + SRC + "\n"
    if rest != body:   # a fonte mudou: leva cada posição para a linha equivalente da fonte nova
        import difflib as _dl
        RL = rest.split("\n"); BL = body.split("\n"); starts = [0]
        for l in RL[:-1]: starts.append(starts[-1] + len(l) + 1)
        bst = [0]
        for l in BL[:-1]: bst.append(bst[-1] + len(l) + 1)
        lmap = {}
        for tag, i1, i2, j1, j2 in _dl.SequenceMatcher(None, RL, BL, autojunk=False).get_opcodes():
            for k in range(i1, i2): lmap[k] = (j1 + (k - i1) if tag == "equal" else j1, tag == "equal")
        def remap(off):
            ln = max(k for k, st in enumerate(starts) if st <= off); col = off - starts[ln]
            j, eq = lmap.get(ln, (len(BL) - 1, False)); return bst[min(j, len(BL) - 1)] + (col if eq else 0)
        nest = [(remap(o), blk) for o, blk in nest]
    for _, off, blk in sorted(((k, o, b) for k, (o, b) in enumerate(nest)), key=lambda q: (q[1], q[0]), reverse=True): body = body[:off] + blk + body[off:]
    s = s[:a] + T + body + T + s[b + len(T):]
else:
    s = s + T + "\n" + SRC + "\n" + T
# teclado/gamepad da interface: a tela das árvores recebe as teclas antes da loja e da árvore da classe
M = "/*__ETKEY__*/"
while M in s:
    a0 = s.index(M); b0 = s.index(M, a0 + 1); inner = s[a0 + len(M):b0]; k0 = inner.rfind("/*§")
    s = s[:a0] + base64.b64decode(inner[k0 + 3:inner.rindex("*/")]).decode("utf-8") + s[b0 + len(M):]
OK = "if(this.shopUI.open){this.shopUI.handleKey(e);return}"
NK = "if(this.__etp?.open){this.__etp.handleKey(e);return}" + OK
assert s.count(OK) == 1, "cadeia de teclas da interface"
s = s.replace(OK, M + NK + "/*§" + base64.b64encode(OK.encode()).decode() + "*/" + M)
import sys as _sys
if "--verificar" in _sys.argv:
    cur = open(BUNDLE, encoding="utf-8").read(); print("sem mudanças" if cur == s else f"MUDARIA o bundle ({len(cur)} → {len(s)} caracteres)"); raise SystemExit(0)
for p in (BUNDLE, MIRROR):
    if os.path.isdir(os.path.dirname(p)):
        open(p, "w", encoding="utf-8").write(s)
print("árvores do modo infinito:", len(SRC), "caracteres")
