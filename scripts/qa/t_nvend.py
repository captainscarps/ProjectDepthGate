import sys,time,json; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from lib import *
with sync_playwright() as p:
    q=QA(p); q.boot(); q.ev("()=>{window.__gtDone=()=>true;localStorage.setItem('depthgate:story:1',JSON.stringify({q_navio:1}));const g=window.__DED_GAME;g.registry.set('save:slot',1);g.registry.set('nv:key','depthgate:story:1');window.__navioNow('WARRIOR')}")
    time.sleep(10)
    q.ev("()=>{const S=window.__DED_GAME.scene.getScene('Game');const P=S.player;P.takeDamage=()=>{};P.hurt=()=>{};S.__nvSt.go={done:false,rift:{scale:1,alpha:1},riftGl:{scale:1,alpha:1}};window.__dbgNvEnd(S)}")
    for i in range(24): time.sleep(.6); q.key('Enter')
    time.sleep(14)
    print(q.ev("()=>({sc:window.__DED_GAME.scene.getScenes(true).map(s=>s.sys.settings.key),st:JSON.parse(localStorage.getItem('depthgate:story:1')||'{}').q_navio})"))
    q.shot('nv_volta')
    time.sleep(6); H="window.__DED_GAME.scene.getScene('Hub')"
    q.ev(f"()=>{{const h={H};const t=h.inters.find(o=>o.id==='tobias');h.playerX=t.x-24;h.playerY=t.y+6;h.rig.container.setPosition(h.playerX,h.playerY)}}"); time.sleep(1)
    q.key('KeyE'); time.sleep(1.5); q.shot('nv_tobias_fim')
    for i in range(8): q.key('Enter'); time.sleep(.4); q.key('Enter'); time.sleep(.5)
    time.sleep(2); print(q.ev("()=>JSON.parse(localStorage.getItem('depthgate:story:1')||'{}').q_navio"))
