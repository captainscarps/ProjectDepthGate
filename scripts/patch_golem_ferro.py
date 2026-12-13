"""Golem de Ferro (modelo do Rafael, build_golem_ferro.py) como chefe do Modo Infinito. Aplica-se ao bundle ATUAL
(idempotente). A fase Cidade das Engrenagens foi retirada (p216.339): quem tinha save dentro dela volta à floresta
(this.__egVolta; o reposicionamento fica em scripts/source/golem-ferro.js)."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUNDLE = os.path.join(ROOT, "assets", "index-D6qIWtA7-p209.js")
s = open(BUNDLE, encoding="utf-8").read()
if "Yt.IRON_GOLEM||" in s: print("já aplicado — nada a fazer"); raise SystemExit(0)
def rep(old, new):
    global s
    n = s.count(old); assert n == 1, f"esperava 1 ocorrência, achei {n}: {old[:90]!r}"
    s = s.replace(old, new)
rep('Yt.MAGMA_TITAN||(Yt.MAGMA_TITAN=',
    'Yt.IRON_GOLEM||(Yt.IRON_GOLEM={...Yt.LAVA_GOLEM,name:"Golem de Ferro",subtitle:"O Senhor da Fenda",texture:"boss-iron-golem",'
    'scale:.52,bodySize:64,maxHp:84,speed:56,phase2:{...Yt.LAVA_GOLEM.phase2,tint:16769222}});Yt.MAGMA_TITAN||(Yt.MAGMA_TITAN=')
rep('this.load.spritesheet("boss-magma-titan","assets/pixel-art/bosses/boss-magma-titan.png",{frameWidth:128,frameHeight:128});',
    'this.load.spritesheet("boss-magma-titan","assets/pixel-art/bosses/boss-magma-titan.png",{frameWidth:128,frameHeight:128});'
    'this.load.spritesheet("boss-iron-golem","assets/pixel-art/bosses/boss-iron-golem.png",{frameWidth:256,frameHeight:256});')
rep('"boss.LAVA_GOLEM":"Lava Golem"', '"boss.LAVA_GOLEM":"Lava Golem","boss.IRON_GOLEM":"Iron Golem"')
rep('"boss.LAVA_GOLEM":"Gólem de Lava"', '"boss.LAVA_GOLEM":"Gólem de Lava","boss.IRON_GOLEM":"Gólem de Hierro"')
rep('PALE_DRAGON:["Esta montanha é o meu ninho.',
    'IRON_GOLEM:["Eu achei a brecha. Agora estas profundezas são engrenagem da minha fenda.","As caldeiras… esfriam… mas a fenda… lembra…"],PALE_DRAGON:["Esta montanha é o meu ninho.')
# entra no "saco" de chefes do Infinito
rep('"DG_DOURADO","CERBERUS","SATYR_SISTERS",...Object.values(M)]', '"DG_DOURADO","CERBERUS","SATYR_SISTERS","IRON_GOLEM",...Object.values(M)]')
# save dentro da fase retirada: volta para a floresta
rep('else this.levelId=i.levelId??Zn,', 'else this.levelId=(i.levelId==="engrenagem"?(this.__egVolta=!0,"forest"):i.levelId)??Zn,')
open(BUNDLE, "w", encoding="utf-8").write(s); print("golem de ferro aplicado")
