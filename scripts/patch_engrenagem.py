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
rep('const __HUBD=["temple","catacombs","ruins","glacial","fortress","bosque","rio","morta","vulcao"]',
    'const __HUBD=["temple","catacombs","ruins","glacial","fortress","bosque","rio","morta","vulcao","engrenagem"]')
rep('morta:"crystal_morta",vulcao:"crystal_vulcao"}', 'morta:"crystal_morta",vulcao:"crystal_vulcao",engrenagem:"crystal_engrenagem"}')
rep('morta:11179730,vulcao:16734754}', 'morta:11179730,vulcao:16734754,engrenagem:14263361}')
rep('const PORTALS_CFG=[["glacial",-72],["catacombs",-108],["vulcao",-36],["castle",-144],["morta",0],["bosque",180],["rio",36],["temple",144],["ruins",72],["fortress",108]];',
    'const PORTALS_CFG=[["morta",0],["rio",32.7],["ruins",65.5],["fortress",98.2],["engrenagem",130.9],["temple",163.6],["bosque",196.4],["castle",229.1],["catacombs",261.8],["glacial",294.5],["vulcao",327.3]];')
rep('crystal_vulcao:{name:"Cristal de Magma"',
    'crystal_engrenagem:{name:"Cristal de Engrenagem",type:"quest",icon:"icon-crys-fortress",minRarity:"LEGENDARY",stats:{},value:0,desc:"Item de missão: não pode ser vendido nem descartado."},crystal_vulcao:{name:"Cristal de Magma"')
# 5) dificuldade
rep('morta:3,vulcao:3.5};', 'morta:3,vulcao:3.5,engrenagem:3.8};')
rep('fortress: 8,\n    vulcao: 8,', 'fortress: 8,\n    vulcao: 8,\n    engrenagem: 8,')
rep('    vulcao:    { hp: 32, dmg: 4.6, bHp: 220, bDmg: 6.0, bNm: "Dragão Pálido" },',
    '    vulcao:    { hp: 32, dmg: 4.6, bHp: 220, bDmg: 6.0, bNm: "Dragão Pálido" },\n    engrenagem:{ hp: 33, dmg: 4.7, bHp: 230, bDmg: 6.1, bNm: "Golem de Ferro" },')
# 6) chefe provisório: Golem de Ferro (Golem de Lava pintado de ferro) — troca pelo modelo novo depois
rep('Yt.MAGMA_TITAN||(Yt.MAGMA_TITAN=',
    'Yt.IRON_GOLEM||(Yt.IRON_GOLEM={...Yt.LAVA_GOLEM,name:"Golem de Ferro",subtitle:"O Senhor da Fenda",texture:"boss-iron-golem",'
    'scale:2.3,bodySize:34,maxHp:84,speed:56,phase2:{...Yt.LAVA_GOLEM.phase2,tint:16753720}});Yt.MAGMA_TITAN||(Yt.MAGMA_TITAN=')
rep('this.load.spritesheet("boss-magma-titan","assets/pixel-art/bosses/boss-magma-titan.png",{frameWidth:128,frameHeight:128});',
    'this.load.spritesheet("boss-magma-titan","assets/pixel-art/bosses/boss-magma-titan.png",{frameWidth:128,frameHeight:128});'
    'this.load.spritesheet("boss-iron-golem","assets/pixel-art/bosses/boss-iron-golem.png",{frameWidth:128,frameHeight:128});')
rep('"boss.LAVA_GOLEM":"Lava Golem"', '"boss.LAVA_GOLEM":"Lava Golem","boss.IRON_GOLEM":"Iron Golem"')
rep('"boss.LAVA_GOLEM":"Gólem de Lava"', '"boss.LAVA_GOLEM":"Gólem de Lava","boss.IRON_GOLEM":"Gólem de Hierro"')
rep('PALE_DRAGON:["Esta montanha é o meu ninho.',
    'IRON_GOLEM:["Eu achei a brecha. Agora esta cidade é engrenagem da minha fenda.","As caldeiras… esfriam… mas a fenda… lembra…"],PALE_DRAGON:["Esta montanha é o meu ninho.')
rep('"lvl.morta":"Dead Forest"', '"lvl.morta":"Dead Forest","lvl.engrenagem":"City of Gears"')
rep('"lvl.morta":"Bosque Muerto"', '"lvl.morta":"Bosque Muerto","lvl.engrenagem":"Ciudad de los Engranajes"')
# 7) códice
rep('"glacial","vulcao","fortress","bosque","rio","morta","cripta","bruxa"])this.load.image("codex-map-"+m',
    '"glacial","vulcao","engrenagem","fortress","bosque","rio","morta","cripta","bruxa"])this.load.image("codex-map-"+m')
# 8) textos de abertura / encerramento
PT = ('engrenagem:{title:"CIDADE DAS ENGRENAGENS",intro:["O portal se abriu num cais de uma cidade movida a vapor, cheia de canos de latão e caldeiras.",'
      '"Um golem de ferro achou uma brecha entre os mundos e rasgou uma fenda que invadiu a fábrica e a cidade.",'
      '"Pela rachadura roxa vêm criaturas que não são daqui. O coração da fenda bate na fornalha da fábrica."],'
      'postBoss:["O Golem de Ferro desaba e as caldeiras esfriam.","A fenda se fecha, e o Cristal de Engrenagem gira em suas mãos, enfraquecendo os selos do Castelo de Valdrak."]},')
EN = ('engrenagem:{title:"CITY OF GEARS",intro:["The portal opened onto the pier of a steam-driven city full of brass pipes and boilers.",'
      '"An iron golem found a breach between worlds and tore open a rift that overran the factory and the city.",'
      '"Creatures from elsewhere pour out of the purple crack. The heart of the rift beats in the factory furnace."],'
      'postBoss:["The Iron Golem collapses and the boilers grow cold.","The rift closes, and the Gear Crystal turns in your hands, weakening the seals of Valdrak Castle."]},')
ES = ('engrenagem:{title:"CIUDAD DE LOS ENGRANAJES",intro:["El portal se abrió en el muelle de una ciudad movida a vapor, llena de tuberías de latón y calderas.",'
      '"Un gólem de hierro halló una brecha entre los mundos y abrió una grieta que invadió la fábrica y la ciudad.",'
      '"Por la grieta morada llegan criaturas de otro lugar. El corazón de la grieta late en el horno de la fábrica."],'
      'postBoss:["El Gólem de Hierro se desploma y las calderas se enfrían.","La grieta se cierra, y el Cristal de Engranaje gira en tus manos, debilitando los sellos del Castillo de Valdrak."]},')
rep('fortress:{title:"FORTALEZA DOS DRAGÕES"', PT + 'fortress:{title:"FORTALEZA DOS DRAGÕES"')
rep('fortress:{title:"DRAGON FORTRESS"', EN + 'fortress:{title:"DRAGON FORTRESS"')
rep('fortress:{title:"FORTALEZA DE LOS DRAGONES"', ES + 'fortress:{title:"FORTALEZA DE LOS DRAGONES"')
open(BUNDLE, "w", encoding="utf-8").write(s)
print("engrenagem aplicada")
