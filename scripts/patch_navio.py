#!/usr/bin/env python3
"""Missão do navio do Capitão Scarps: liga a fase própria (isNavio) à cena Game e anexa scripts/source/navio.js.
Re-executável (marcadores /*__NAVIO__*/). Depois: node --check (cópia .mjs)."""
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B = os.path.join(ROOT, "assets", "index-D6qIWtA7-p209.js")
s = open(B, encoding="utf-8").read()
M = "/*__NAVIO__*/"
# 1) ramo de início do nível (antes do ramo do Rift)
a = '/*__DORF_CAVES__*/else if(i.isRift){'
ins = (M + 'else if(i.isNavio){this.isNavio=!0;this.originMode=i.originMode||"campaign";this.levelDepth=1;this.classDef=pe[i.classId||"WARRIOR"];'
       'if(this.restoreData){this.restoreData={...this.restoreData,campaign:{...(this.restoreData.campaign||{}),rooms:{},roomId:null},world:{openedChests:[]}}}'
       'this.level=__buildNavioLevel({});this.levelId="navio";ki.navio=this.level;}' + M)
if M + 'else if(i.isNavio)' not in s:
    assert s.count(a) == 1; s = s.replace(a, ins + a)
# 2) desenho próprio (antes do das Cavernas Dorf)
b = '/*__DORF_CAVES__*/if (id === "dorf_cave") {'
ins2 = M + 'if (id === "navio") { try { if (__navioBake(this)) return } catch (e) { console.warn("[navio]", e) } }' + M
if M + 'if (id === "navio")' not in s:
    assert s.count(b) == 1; s = s.replace(b, ins2 + b)
# 3) bloco da missão
T = "/*__NAVIOSRC__*/"; SRC = open(os.path.join(ROOT, "scripts", "source", "navio.js"), encoding="utf-8").read().strip()
LINES = json.load(open(os.path.join(ROOT, "scripts", "navio_lines.json"), encoding="utf-8"))
SRC = SRC.replace("/*__NVLINES__*/null/*__NVLINES_END__*/", json.dumps(LINES, ensure_ascii=False, separators=(",", ":")))
if s.count(T) == 2: i = s.index(T); k = s.index(T, i + 1) + len(T); s = s[:i] + T + "\n" + SRC + "\n" + T + s[k:]
else: s = s.rstrip() + "\n" + T + "\n" + SRC + "\n" + T + "\n"
open(B, "w", encoding="utf-8").write(s); print("navio:", len(SRC), "caracteres")
