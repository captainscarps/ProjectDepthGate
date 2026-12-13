"""Cidade das Engrenagens (cenário Steampunk) — 11º portal do Refúgio. Aplica-se sobre o bundle ATUAL (idempotente).
Requer: build_engrenagem_map.py final (scripts/engrenagem_level.json e assets/pixel-art/engrenagem/*) e
build_golem_ferro_provisorio.py (boss-iron-golem.png). O desenho da fase, a passagem da porta da fábrica e os efeitos
ficam em scripts/source/engrenagem.js."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUNDLE = os.path.join(ROOT, "assets", "index-D6qIWtA7-p209.js")
LV = json.load(open(os.path.join(ROOT, "scripts", "engrenagem_level.json"), encoding="utf-8"))
s = open(BUNDLE, encoding="utf-8").read()
if 'engrenagem:{id:"engrenagem"' in s:
    print("já aplicado — nada a fazer"); raise SystemExit(0)

def rep(old, new):
    global s
    n = s.count(old); assert n == 1, f"esperava 1 ocorrência, achei {n}: {old[:90]!r}"
    s = s.replace(old, new)

J = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
NAME = "Cidade das Engrenagens"
# 1) fase
rep('playerSpawn:{"col":40,"row":58},next:null}}',
    'playerSpawn:{"col":40,"row":58},next:null},'
    f'engrenagem:{{id:"engrenagem",name:"{NAME}",theme:{{...$n,id:"engrenagem",name:"{NAME}"}},world:{J(LV["world"])},rooms:{J(LV["rooms"])},'
    f'corridors:{J(LV["corridors"])},doors:{J(LV["doors"])},playerSpawn:{J(LV["spawn"])},next:null}}}}')
# 2) cenário pintado (o desenho é do engrenagem.js, que embrulha __frBaked)
rep('if(["castle","bosque","rio","morta","temple","vulcao"].includes(i)&&__frBaked(this))return;',
    'if(["castle","bosque","rio","morta","temple","vulcao","engrenagem"].includes(i)&&__frBaked(this))return;')
# 3) passagens trancadas: grade de ferro
rep('!a&&(i.level?.theme?.id??i.dungeon?.level?.theme?.id??i.levelId)==="vulcao"&&i.textures.exists("vc-thorn-h")',
    '!a&&(i.level?.theme?.id??i.dungeon?.level?.theme?.id??i.levelId)==="engrenagem"&&i.textures.exists("eg-thorn-h")&&(this.modelKey=null,this.__thorn=!0,this.setTexture(e?"eg-thorn-h":"eg-thorn-v"),this.setAlpha(0)),'
    '!a&&(i.level?.theme?.id??i.dungeon?.level?.theme?.id??i.levelId)==="vulcao"&&i.textures.exists("vc-thorn-h")')
# 4) Refúgio: 11º portal, cristal, cor; o anel passa a ter 11 portais
rep('morta:"crystal_morta",vulcao:"crystal_vulcao"}', 'morta:"crystal_morta",vulcao:"crystal_vulcao",engrenagem:"crystal_engrenagem"}')
rep('morta:11179730,vulcao:16734754}', 'morta:11179730,vulcao:16734754,engrenagem:14263361}')
# (p216.335) a Cidade das Engrenagens não fica no anel da floresta: o portal é o da praia do Refúgio (missao-dan.js)
rep('crystal_vulcao:{name:"Cristal de Magma"',
    'crystal_engrenagem:{name:"Cristal de Engrenagem",type:"quest",icon:"icon-crys-fortress",minRarity:"LEGENDARY",stats:{},value:0,desc:"Item de missão: não pode ser vendido nem descartado."},crystal_vulcao:{name:"Cristal de Magma"')
# 4b) o fim da fase é como o das masmorras da floresta (cristal → volta ao Coração), mesmo fora do anel
rep('if(__HUBD.includes(this.scene.levelId))__dropDungeonCrystal(this.scene,i);',
    'if(__HUBD.includes(this.scene.levelId)||this.scene.levelId==="engrenagem")__dropDungeonCrystal(this.scene,i);')
# 5) dificuldade
rep('morta:3,vulcao:3.5};', 'morta:3,vulcao:3.5,engrenagem:3.8};')
rep('fortress: 8,\n    vulcao: 8,', 'fortress: 8,\n    vulcao: 8,\n    engrenagem: 8,')
rep('    vulcao:    { hp: 32, dmg: 4.6, bHp: 220, bDmg: 6.0, bNm: "Dragão Pálido" },',
    '    vulcao:    { hp: 32, dmg: 4.6, bHp: 220, bDmg: 6.0, bNm: "Dragão Pálido" },\n    engrenagem:{ hp: 33, dmg: 4.7, bHp: 230, bDmg: 6.1, bNm: "Golem de Ferro" },')
# 6) chefe provisório: Golem de Ferro (Golem de Lava pintado de ferro) — troca pelo modelo novo depois
rep('Yt.MAGMA_TITAN||(Yt.MAGMA_TITAN=',
    'Yt.IRON_GOLEM||(Yt.IRON_GOLEM={...Yt.LAVA_GOLEM,name:"Golem de Ferro",subtitle:"O Senhor da Fenda",texture:"boss-iron-golem",'
    'scale:.52,bodySize:64,maxHp:84,speed:56,phase2:{...Yt.LAVA_GOLEM.phase2,tint:16769222}});Yt.MAGMA_TITAN||(Yt.MAGMA_TITAN=')
rep('this.load.spritesheet("boss-magma-titan","assets/pixel-art/bosses/boss-magma-titan.png",{frameWidth:128,frameHeight:128});',
    'this.load.spritesheet("boss-magma-titan","assets/pixel-art/bosses/boss-magma-titan.png",{frameWidth:128,frameHeight:128});'
    'this.load.spritesheet("boss-iron-golem","assets/pixel-art/bosses/boss-iron-golem.png",{frameWidth:256,frameHeight:256});')
rep('"boss.LAVA_GOLEM":"Lava Golem"', '"boss.LAVA_GOLEM":"Lava Golem","boss.IRON_GOLEM":"Iron Golem"')
rep('"boss.LAVA_GOLEM":"Gólem de Lava"', '"boss.LAVA_GOLEM":"Gólem de Lava","boss.IRON_GOLEM":"Gólem de Hierro"')
rep('PALE_DRAGON:["Esta montanha é o meu ninho.',
    'IRON_GOLEM:["O engenheiro quis fechar a minha brecha. Agora ele é engrenagem da minha fenda.","As caldeiras… esfriam… mas a fenda… lembra…"],PALE_DRAGON:["Esta montanha é o meu ninho.')
rep('"lvl.morta":"Dead Forest"', '"lvl.morta":"Dead Forest","lvl.engrenagem":"City of Gears"')
rep('"lvl.morta":"Bosque Muerto"', '"lvl.morta":"Bosque Muerto","lvl.engrenagem":"Ciudad de los Engranajes"')
# 7) códice
rep('"glacial","vulcao","fortress","bosque","rio","morta","cripta","bruxa"])this.load.image("codex-map-"+m',
    '"glacial","vulcao","engrenagem","fortress","bosque","rio","morta","cripta","bruxa"])this.load.image("codex-map-"+m')
# 8) textos de abertura / encerramento
PT = ('engrenagem:{title:"CIDADE DAS ENGRENAGENS",intro:["O portal da praia levou você à terra natal de Dan, o engenheiro do castelo: uma cidade a vapor de canos de latão e caldeiras.",'
      '"Dan voltou para cá para fechar a fenda que um Golem de Ferro abriu e invadiu a fábrica e a cidade. Ele não voltou.",'
      '"Siga pela praça, pela rua das caldeiras e pelo pátio da fábrica. Se ele ainda estiver vivo, está lá dentro, perto da fornalha."],'
      'postBoss:["O Golem de Ferro desaba e as caldeiras esfriam.","Dan está livre, e a fenda se fecha atrás de vocês."]},')
EN = ('engrenagem:{title:"CITY OF GEARS",intro:["The beach portal took you to the homeland of Dan, the castle engineer: a steam city of brass pipes and boilers.",'
      '"Dan came back to close the rift that an Iron Golem tore open, overrunning the factory and the city. He never returned.",'
      '"Go through the square, the boiler street and the factory yard. If he is still alive, he is inside, near the furnace."],'
      'postBoss:["The Iron Golem collapses and the boilers grow cold.","Dan is free, and the rift closes behind you."]},')
ES = ('engrenagem:{title:"CIUDAD DE LOS ENGRANAJES",intro:["El portal de la playa te llevó a la tierra natal de Dan, el ingeniero del castillo: una ciudad a vapor de tuberías de latón y calderas.",'
      '"Dan volvió para cerrar la grieta que abrió un Gólem de Hierro, que invadió la fábrica y la ciudad. Nunca regresó.",'
      '"Sigue por la plaza, la calle de las calderas y el patio de la fábrica. Si sigue vivo, está dentro, cerca del horno."],'
      'postBoss:["El Gólem de Hierro se desploma y las calderas se enfrían.","Dan está libre, y la grieta se cierra tras ustedes."]},')
rep('fortress:{title:"FORTALEZA DOS DRAGÕES"', PT + 'fortress:{title:"FORTALEZA DOS DRAGÕES"')
rep('fortress:{title:"DRAGON FORTRESS"', EN + 'fortress:{title:"DRAGON FORTRESS"')
rep('fortress:{title:"FORTALEZA DE LOS DRAGONES"', ES + 'fortress:{title:"FORTALEZA DE LOS DRAGONES"')
open(BUNDLE, "w", encoding="utf-8").write(s)
print("engrenagem aplicada")
