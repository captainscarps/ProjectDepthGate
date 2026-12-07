"""p216.277 — Bestiário: a descrição não invade mais a linha "Derrotados" nem o número da página.
A descrição encolhe a letra (9 → 7) e o espaço entre linhas até caber antes de y=300; a linha de derrotados fica
fixa em y=304 (texto curto e traduzido) e o número da página continua em y=319. Idempotente."""
import os, re, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "assets", "index-D6qIWtA7-p209.js")
s = open(B, encoding="utf-8").read()
if "/*bk-rodape*/" in s: print("já aplicado"); raise SystemExit(0)
a = s.index('const loreT = this.T(L, X + 2, by + bh + 8, lore')
b = s.index('{ ox: .5, st: "italic" });', s.index('const kY = Math.min(314', a)) + len('{ ox: .5, st: "italic" });')
old = s[a:b]
new = old[:0] + '''/*bk-rodape*/let loreT = null;
    for (const [fs, ls] of [[9, 2], [8.5, 2], [8, 1.5], [7.5, 1], [7, .5], [6.5, 0]]) { loreT && loreT.destroy(); loreT = this.T(L, X + 2, by + bh + 8, lore, fs, __BK_INK, { st: "italic", ww: PW - 4, ls }); if (by + bh + 8 + loreT.height <= 300) break }
''' + old[old.index('const rawKd'):old.index('const kTxt')] + '''const kTxt = tot > 0 ? `${__L3("Derrotados", "Defeated", "Derrotados")}: ${tot}  ·  ${__L3("Campanha", "Campaign", "Campaña")} ${cK}  ·  ${__L3("Infinito", "Endless", "Infinito")} ${eK}` : __L3("Ainda não derrotado", "Not yet defeated", "Aún no derrotado");
    this.T(L, X + PW / 2, 304, kTxt, 7.5, tot ? __BK_INK : __BK_FAINT, { ox: .5, st: "italic" });'''
s = s[:a] + new + s[b:]
# "Onde encontrar" longo (ex.: Legionário Esqueleto) passava do número da página: vira uma linha só com "·" e encolhe
o2 = 'const wt = this.T(R, X + 4, y, e.boss ? wl.join("  ·  ") : wl.map(s => "•  " + s).join("\\n"), 8.5, __BK_INK, { ww: PW - 8, ls: 2 });'
assert s.count(o2) == 1, "onde encontrar"
s = s.replace(o2, o2.replace("const wt", "let wt") + ' for (const fs of [8.5, 8, 7.5, 7]) { if (y + wt.height <= 312) break; wt.destroy(); wt = this.T(R, X + 4, y, wl.join("  ·  "), fs, __BK_INK, { ww: PW - 8, ls: 1 }) }')
open(B, "w", encoding="utf-8").write(s)
M = os.path.join(ROOT, "Projeto atualizado", "assets", "index-D6qIWtA7-p209.js")
os.path.isdir(os.path.dirname(M)) and shutil.copyfile(B, M)
print("OK — rodapé do bestiário")
