"""Franky (a criatura costurada) como chefe do Modo Infinito — folha em assets/pixel-art/bosses/boss-franky.png (build_franky.py),
voz da fala em chefes_falas.json. Aplica-se ao bundle ATUAL (idempotente); mesmo molde do Golem de Ferro."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUNDLE = os.path.join(ROOT, "assets", "index-D6qIWtA7-p209.js")
s = open(BUNDLE, encoding="utf-8").read()
if "Yt.FRANKY||" in s: print("já aplicado — nada a fazer"); raise SystemExit(0)
def rep(old, new):
    global s
    n = s.count(old); assert n == 1, f"esperava 1 ocorrência, achei {n}: {old[:90]!r}"
    s = s.replace(old, new)
rep('Yt.MAGMA_TITAN||(Yt.MAGMA_TITAN=',
    'Yt.FRANKY||(Yt.FRANKY={...Yt.LAVA_GOLEM,name:"Franky",subtitle:"A Criatura Costurada",texture:"boss-franky",'
    'scale:.62,bodySize:44,maxHp:72,speed:60,phase2:{...Yt.LAVA_GOLEM.phase2,tint:13434828}});Yt.MAGMA_TITAN||(Yt.MAGMA_TITAN=')
rep('this.load.spritesheet("boss-iron-golem","assets/pixel-art/bosses/boss-iron-golem.png",{frameWidth:256,frameHeight:256});',
    'this.load.spritesheet("boss-iron-golem","assets/pixel-art/bosses/boss-iron-golem.png",{frameWidth:256,frameHeight:256});'
    'this.load.spritesheet("boss-franky","assets/pixel-art/bosses/boss-franky.png",{frameWidth:256,frameHeight:256});')
rep('"boss.IRON_GOLEM":"Iron Golem"', '"boss.IRON_GOLEM":"Iron Golem","boss.FRANKY":"Franky"')
rep('"boss.IRON_GOLEM":"Gólem de Hierro"', '"boss.IRON_GOLEM":"Gólem de Hierro","boss.FRANKY":"Franky"')
rep('IRON_GOLEM:["Eu achei a brecha.',
    'FRANKY:["Franky… não pediu… para nascer. Mas Franky vai terminar… o que vocês começaram.","Frio… escuro… de novo… ao menos… Franky… descansa…"],IRON_GOLEM:["Eu achei a brecha.')
rep('"SATYR_SISTERS","IRON_GOLEM",...Object.values(M)]', '"SATYR_SISTERS","IRON_GOLEM","FRANKY",...Object.values(M)]')
open(BUNDLE, "w", encoding="utf-8").write(s); print("franky aplicado")
