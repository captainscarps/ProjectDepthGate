"""Cthulhu como chefe da Maré (rio2) — folha em assets/pixel-art/bosses/boss-cthulhu.png (build_cthulhu.py).
Sem fala: só grunhidos (sons em assets/audio/sfx/cthulhu-*.mp3, tocados por scripts/source/rio-mare.js).
Aplica-se ao bundle ATUAL (idempotente); mesmo molde de patch_franky.py."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUNDLE = os.path.join(ROOT, "assets", "index-D6qIWtA7-p209.js")
s = open(BUNDLE, encoding="utf-8").read()
if "Yt.CTHULHU||" in s: print("já aplicado — nada a fazer"); raise SystemExit(0)
def rep(old, new):
    global s
    n = s.count(old); assert n == 1, f"esperava 1 ocorrência, achei {n}: {old[:90]!r}"
    s = s.replace(old, new)
DEF = ('Yt.CTHULHU||(Yt.CTHULHU={...Yt.LAVA_GOLEM,name:"Cthulhu",subtitle:"O Sonho que Espera no Abismo",texture:"boss-cthulhu",'
 'scale:1.55,bodySize:98,maxHp:170,contactDamage:3,speed:58,xp:2600,gold:{min:320,max:520},attackCooldownMs:1250,'
 'attacks:{SLAM:{damage:4,range:104,width:120,telegraphMs:620,recoverMs:520},CLAW:{damage:4,range:92,width:140,maxDist:140,telegraphMs:520,recoverMs:440},'
 'ROCKS:{damage:3,radius:56,count:4,spacing:84,staggerMs:220,telegraphMs:720,recoverMs:700},TAIL_SWEEP:{damage:4,radius:160,maxDist:180,telegraphMs:700,recoverMs:560},'
 'ROAR:{damage:2,radius:240,maxDist:270,telegraphMs:620,recoverMs:500,knockback:3},SHOCKWAVE:{damage:4,radius:200,telegraphMs:900,recoverMs:700},'
 'CHARGE:{damage:4,speed:430,length:340,durationMs:650,telegraphMs:700,recoverMs:700}},'
 'attackPools:{1:["SLAM","CLAW","ROCKS","TAIL_SWEEP"],2:["SLAM","CLAW","ROCKS","TAIL_SWEEP","ROAR","SHOCKWAVE"],3:["SLAM","CLAW","ROCKS","TAIL_SWEEP","ROAR","SHOCKWAVE","CHARGE"]},'
 'phases:[{at:.66,label:"A MARÉ SOBE",speedMult:1.2,cooldownMult:.8,damageMult:1.2,tint:13691135,ambient:.95},{at:.33,label:"O DESPERTAR",speedMult:1.4,cooldownMult:.6,damageMult:1.4,tint:14731519,ambient:1}]});')
rep('Yt.MAGMA_TITAN||(Yt.MAGMA_TITAN=', DEF + 'Yt.MAGMA_TITAN||(Yt.MAGMA_TITAN=')
rep('this.load.spritesheet("boss-iron-golem","assets/pixel-art/bosses/boss-iron-golem.png",{frameWidth:256,frameHeight:256});',
    'this.load.spritesheet("boss-iron-golem","assets/pixel-art/bosses/boss-iron-golem.png",{frameWidth:256,frameHeight:256});'
    'this.load.spritesheet("boss-cthulhu","assets/pixel-art/bosses/boss-cthulhu.png",{frameWidth:256,frameHeight:256});')
rep('"boss.FRANKY":"Franky"', '"boss.FRANKY":"Franky","boss.CTHULHU":"Cthulhu"') if s.count('"boss.FRANKY":"Franky"') == 1 else None
if s.count('"boss.FRANKY":"Franky"') == 2:
    s = s.replace('"boss.FRANKY":"Franky"', '"boss.FRANKY":"Franky","boss.CTHULHU":"Cthulhu"')
open(BUNDLE, "w", encoding="utf-8").write(s); print("cthulhu aplicado")
