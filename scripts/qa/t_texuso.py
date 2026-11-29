"""Varredura de uso de texturas: percorre menu, escolha de herói (todas as classes), Refúgio, prólogos, todas as fases,
castelo, infinito, Valdrak (todas as memórias) e o navio; a cada 0,4 s anota a textura de tudo que está na tela das
cenas ativas. No fim: texturas carregadas que nunca apareceram (descontando as que as tabelas de inimigos/chefes citam)
e as imagens pedidas ao servidor. Relatório: /tmp/qa/texuso.json"""
import sys,time,json; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from lib import *
SAMPLER = """(()=>{const seen=window.__texSeen=window.__texSeen||{};const walk=(l)=>{for(const o of l){if(!o)continue;const k=o.texture?.key;if(k&&k!=='__DEFAULT'&&k!=='__MISSING')seen[k]=1;
 if(o.list)walk(o.list);if(o.layer?.tilemapLayer||o.tileset){(o.tileset||[]).forEach?.(t=>t.image&&(seen[t.image.key]=1))}if(o.type==='TilemapLayer'||o.type==='TilemapGPULayer'){(o.tileset||[]).forEach(t=>t?.image&&(seen[t.image.key]=1))}
 if(o.type==='ParticleEmitter'&&o.texture)seen[o.texture.key]=1;if(o.frames&&o.type==='ParticleEmitter')o.frames.forEach(f=>f?.texture&&(seen[f.texture.key]=1))}};
 for(const s of window.__DED_GAME.scene.getScenes(true)){try{walk(s.children.list)}catch(e){}}return Object.keys(seen).length})()"""
PARTE=sys.argv[1] if len(sys.argv)>1 else 'fases'
LV=['forest','templo','temple','catacombs','ruins','glacial','fortress','bosque','rio','morta','vulcao','bruxa']
with sync_playwright() as p:
    q=QA(p); req=set(); q.pg.on("request", lambda r: req.add(r.url.split('?')[0].split('5300/')[-1]) if r.resource_type=="image" or r.url.split('?')[0].endswith(('.png','.jpg','.webp')) else None)
    q.pg.goto("http://localhost:5300/", wait_until="load")
    for i in range(40): time.sleep(.5); q.ev(SAMPLER) if q.ev("()=>!!window.__DED_GAME") else None   # intro e carregamento
    q.pg.mouse.click(q.w//2, q.h*.42); time.sleep(1)
    def samp(sec):
        t=time.time()
        while time.time()-t<sec: q.ev(SAMPLER); time.sleep(.4)
    samp(4)
    def dump(tag):
        seen=q.ev("()=>Object.keys(window.__texSeen)")
        loaded=q.ev("()=>{const T=window.__DED_GAME.textures;return T.getTextureKeys().map(k=>{let mb=0;for(const s of T.get(k).source)mb+=s.width*s.height*4/1048576;return [k,+mb.toFixed(2),(T.get(k).source[0]?.image?.src||'').split('5300/')[1]||'']})}")
        data=q.ev("()=>{const out=new Set();const scan=(o)=>{if(!o||typeof o!=='object')return;for(const v of Object.values(o)){if(v&&typeof v==='object'){v.texture&&out.add(v.texture);v.icon&&out.add(v.icon)}}};try{scan(ee)}catch(e){}try{scan(Yt)}catch(e){}try{scan(Xt)}catch(e){}return [...out]}")
        json.dump({"seen":seen,"loaded":loaded,"data":data,"req":sorted(req),"errs":q.errs[-60:]},open(f'/tmp/qa/texuso-{tag}.json','w')); print('salvo',tag,len(seen),len(loaded))
    def settle():
        for _ in range(25):
            st=q.ev("()=>{const g=window.__DED_GAME,S=g.scene.getScene('Game'),u=g.scene.getScene('UI');if(!S?.sys?.isActive())return 'no';return (S.uiOpen||u?.__dlgOpen||u?.__etp?.open)?'busy':'ok'}")
            if st!='busy': return
            q.key("Enter"); q.ev(SAMPLER); time.sleep(.5)
    if PARTE=='valdrak':
        q.ev("()=>{const g=window.__DED_GAME;g.scene.getScenes(true).forEach(s=>{const k=s.sys.settings.key;if(k!=='LazyMaps')g.scene.stop(k)})}")
        for m in ['prince','mem1','mem2','mem3','dream','final']:
            q.ev(f"()=>window.__valdrakNow('WARRIOR',null,1,'{m}')"); time.sleep(12)
            for i in range(10): q.key("Enter"); samp(.8)
            q.ev("()=>window.__DED_GAME.scene.stop('ValdrakAntiga')"); time.sleep(1); print('valdrak',m,q.ev(SAMPLER)); sys.stdout.flush()
        q.ev("()=>window.__navioNow('WARRIOR')"); time.sleep(12); samp(4); dump('valdrak'); raise SystemExit
    # escolha de herói: todas as classes
    q.start('ClassSelect',{}); time.sleep(5); samp(2)
    for i in range(12): q.key("ArrowRight"); samp(1.6)
    # Refúgio
    q.start('Hub',{'classId':'WARRIOR','slot':1}); time.sleep(10)
    for k in ("KeyD","KeyS","KeyA","KeyW","KeyD"):
        q.pg.keyboard.down(k); samp(1.2); q.pg.keyboard.up(k)
    samp(3)
    # prólogos / cenas
    for scn,d in [('ArcticPrologue',{'classId':'WARRIOR'}),('Cutscene',{}),('Traversal',{'classId':'WARRIOR'}),('Bestiary',{})]:
        try: q.start(scn,d); time.sleep(6); samp(4)
        except Exception as e: print('cena',scn,e)
    plan=[('Game',{'levelId':l,'classId':c,'slot':1}) for l,c in zip(LV,['WARRIOR','BERSERKER','ARCHER','HUNTER','DRUID','NECROMANCER','MAGE','ROGUE','SHAMAN','WARRIOR','MAGE','ARCHER'])]
    plan+=[('Game',{'levelId':'castle','classId':'WARRIOR','slot':1,'castleFloor':f}) for f in ('ext','f0','b1')]
    plan+=[('Game',{'endless':True,'classId':'MAGE','mode':'endless'})]
    for scn,d in plan:
        q.start(scn,d); time.sleep(10); settle(); samp(1)
        for k in ("KeyD","KeyS","KeyA","KeyW"):
            q.pg.keyboard.down(k); samp(.8); q.pg.keyboard.up(k)
        q.key("KeyJ"); samp(1); dump('fases'); print('fase',d.get('levelId') or 'infinito', q.ev(SAMPLER)); sys.stdout.flush()
    # Valdrak e navio
    q.ev("()=>{const g=window.__DED_GAME;g.scene.getScenes(true).forEach(s=>{const k=s.sys.settings.key;if(k!=='LazyMaps')g.scene.stop(k)})}")
    for m in ['prince','mem1','mem2','mem3','dream','final']:
        q.ev(f"()=>window.__valdrakNow('WARRIOR',null,1,'{m}')"); time.sleep(12)
        for i in range(10): q.key("Enter"); samp(.8)
        q.ev("()=>window.__DED_GAME.scene.stop('ValdrakAntiga')"); time.sleep(1); print('valdrak',m,q.ev(SAMPLER)); sys.stdout.flush()
    q.ev("()=>window.__navioNow('WARRIOR')"); time.sleep(12); samp(4)
    seen=q.ev("()=>Object.keys(window.__texSeen)")
    loaded=q.ev("()=>{const T=window.__DED_GAME.textures;return T.getTextureKeys().map(k=>{let mb=0;for(const s of T.get(k).source)mb+=s.width*s.height*4/1048576;return [k,+mb.toFixed(2),(T.get(k).source[0]?.image?.src||'').split('5300/')[1]||'']})}")
    data=q.ev("()=>{const out=new Set();const scan=(o)=>{if(!o||typeof o!=='object')return;for(const v of Object.values(o)){if(v&&typeof v==='object'){v.texture&&out.add(v.texture);v.icon&&out.add(v.icon)}}};try{scan(ee)}catch(e){}try{scan(Yt)}catch(e){}try{scan(Xt)}catch(e){}return [...out]}")
    json.dump({"seen":seen,"loaded":loaded,"data":data,"req":sorted(req),"errs":q.errs[-60:]},open('/tmp/qa/texuso.json','w'))
    print('vistas',len(seen),'carregadas',len(loaded),'tabelas',len(data),'pedidas',len(req))
