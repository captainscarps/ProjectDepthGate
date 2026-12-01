import sys,time,json; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from lib import *
G="window.__DED_GAME.scene.getScene('Game')"
KILL=f"()=>{{const S={G};S.player.hp=S.player.maxHp=99;S.enemies.getChildren().forEach(e=>{{if(e.active&&!e.dead&&e!==S.boss2)try{{e.takeDamage(999,{{x:1,y:0}})}}catch(_){{}}}});return {{p:S.__nvSt.p,en:S.enemies.getChildren().filter(e=>e.active&&!e.dead).length,dlg:!!S.scene.get('UI')?.__dlgOpen,mate:!!S.__nvSt.mate,ins:S.__nvInside||null,zc:S.__nvSt.zc,f:S.__nvSt.fired,met:S.__nvSt.met,wv:S.__nvSt.wv,boss:!!S.__nvSt.boss,u7:!!S.__nvSt.U7,px:Math.round(S.player.x/32),py:Math.round(S.player.y/32)}}}}"
def run(q,n=10):
    r=None
    for i in range(n): q.key('Enter'); time.sleep(.6); r=q.ev(KILL)
    return r
with sync_playwright() as p:
    q=QA(p); q.boot(); q.ev("()=>{window.__gtDone=()=>true;const g=window.__DED_GAME;g.registry.set('save:slot',1);window.__navioNow('WARRIOR')}")
    time.sleep(9)
    q.ev(f"()=>{{const S={G};S.player.setPosition(80*32,39*32)}}"); time.sleep(1.5); q.shot('et_conves')
    print('conves', run(q,14))
    q.ev(f"()=>{{const S={G};S.__nvSt.p=4;clearInterval(S.__nvSt.waveT);window.__nvDbg.bow(S)}}"); time.sleep(2); q.shot('et_proa')
    print('proa', run(q,16))
    q.ev(f"()=>{{const S={G};S.__nvSt.p=6;window.__nvDbg.lower(S)}}"); time.sleep(1)
    q.ev(f"()=>{{const S={G};const z=S.dungeon.objects.find(o=>o.interactLabel&&/Descer/.test(o.interactLabel));z&&z.interact()}}"); time.sleep(3)
    print('inferior', run(q,10)); q.shot('et_inferior')
    q.ev(f"()=>{{const S={G};S.__nvSt.p=7;window.__nvDbg.hold(S)}}"); time.sleep(1)
    q.ev(f"()=>{{const S={G};const z=S.dungeon.objects.find(o=>o.interactLabel&&/porão/.test(o.interactLabel));z&&z.interact()}}"); time.sleep(3)
    q.ev(f"()=>{{const S={G};S.player.setPosition(98*32,104*32)}}"); time.sleep(1)
    print('porao', run(q,6)); q.shot('et_porao')
    print('porao2', run(q,14)); q.shot('et_porao2')
    print([e for e in q.errs if 'logo' not in e][-5:])
