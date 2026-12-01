import sys,time,json; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from lib import *
G="window.__DED_GAME.scene.getScene('Game')"; H="window.__DED_GAME.scene.getScene('Hub')"
INFO=f"()=>{{const S={G};const P=S.player;const eq=S.inventory?.equipment||{{}};return {{lvl:S.stats?.level,gold:S.stats?.gold,eq:Object.values(eq).filter(Boolean).map(i=>i.id),nv:!!S.isNavio,mate:!!S.__nvSt?.mate,hp:S.player?.hp,c:Math.round(S.player?.x/32),r:Math.round(S.player?.y/32),vis:S.player?.visible,a:S.player?.alpha,st:S.state}}}}"
SAVE="()=>{const k='dungeon-crawler:save:c1';const d=JSON.parse(localStorage.getItem(k)||'{}');return {k,lvl:d.player?.level,gold:d.player?.gold,lv:d.campaign?.levelId,eq:Object.values(d.player?.inventory?.equipment||{}).filter(Boolean).map(i=>i.id||i)}}"
with sync_playwright() as p:
    q=QA(p); q.boot(); q.ev("()=>{window.__gtDone=()=>true;localStorage.removeItem('depthgate:story:1');window.__DED_GAME.registry.set('save:slot',1)}")
    q.start('Game',{'levelId':'forest','classId':'WARRIOR','slot':1}); time.sleep(10)
    q.ev(f"()=>{{const S={G};S.stats.level=8;S.stats.gold=777;S.requestSave(10)}}"); time.sleep(2)
    print('save', q.ev(SAVE)); print('forest', q.ev(INFO))
    q.ev("()=>{const g=window.__DED_GAME;g.registry.set('hub:fromForest',{slot:1});g.registry.set('save:slot',1)}")
    q.start('Hub',{'fromForest':True,'slot':1}); time.sleep(10)
    q.ev(f"()=>{{const h={H};const t=h.inters.find(o=>o.id==='scarps');h.playerX=t.x-24;h.playerY=t.y+6;h.rig.container.setPosition(h.playerX,h.playerY)}}"); time.sleep(1)
    print('hp no save', q.ev("()=>JSON.parse(localStorage.getItem('dungeon-crawler:save:c1')).player.hp"))
    q.key('KeyE'); time.sleep(1)
    for i in range(14): q.key('Enter'); time.sleep(.35); q.key('Enter'); time.sleep(.4)
    for t in range(6): time.sleep(.5); print('navio', q.ev(INFO))
    q.shot('ns_conves'); print(q.ev(f"()=>{{const S={G};const c=S.cameras.main;return [c.scrollX,c.scrollY,c.zoom,!!c._follow,S.player.x,S.player.y]}}"))
    print(q.ev(f"()=>{{const S={G};S.stats.gold=900;S.stats.level=9;const a=window.__dbgNvSave(S);return [a,S.state,window.__DED_GAME.registry.get('mode')]}}")); time.sleep(2); print('save no navio', q.ev(SAVE))
    q.ev(f"()=>{{const S={G};S.player.hp=0;S.player.dead=!0;S.onGameOver()}}"); time.sleep(5)
    print('depois de morrer', q.ev("()=>window.__DED_GAME.scene.getScenes(true).map(s=>s.sys.settings.key)"), q.ev(SAVE)); q.shot('ns_morte')
