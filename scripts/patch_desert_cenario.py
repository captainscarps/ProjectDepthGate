#!/usr/bin/env python3
"""Re-embute no bundle o cenário do deserto (salas/decoração com colisão + lista de props)
a partir de scripts/desert_level.json. Idempotente: pode rodar quantas vezes precisar."""
import json, os, re, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUNDLE = os.path.join(ROOT, "assets/index-D6qIWtA7-p209.js")
LV = json.load(open(os.path.join(ROOT, "scripts/desert_level.json"), encoding="utf-8"))
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
s = open(BUNDLE, encoding="utf-8").read()
a = s.index("tl_temple=[")
b = s.index(",ol_temple=", a)
s = s[:a] + "tl_temple=" + J(LV["rooms"]) + s[b:]
pat = re.compile(r'for\(const f of\[("ds-[^\]]*)\]\)this\.load\.image\(f,`assets/pixel-art/newmaps/\$\{f\}\.png`\);')
assert len(pat.findall(s)) == 1, "loop de props não encontrado"
s = pat.sub(lambda m: f'for(const f of{J(LV["props"])})this.load.image(f,`assets/pixel-art/newmaps/${{f}}.png`);', s)
open(BUNDLE, "w", encoding="utf-8").write(s)
print("OK — cenário do deserto atualizado")
MIRROR = os.path.join(ROOT, "Projeto atualizado", "assets", "index-D6qIWtA7-p209.js")
if os.path.isdir(os.path.dirname(MIRROR)):
    shutil.copyfile(BUNDLE, MIRROR)
