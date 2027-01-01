/* ── Refúgio jogável: vila do ferreiro ───────────────────────────────────────────────────────
   Mapa explorável (vista de cima), casa do ferreiro com interior, NPCs trabalhando
   (ferreiro forjando e andando pela oficina, curtidor no varal, aprendiz no balcão, cachorro),
   vendedor, santuário, mural, bonecos de treino, fogueira, portal e saída.
   Os painéis de melhoria (vendedor / ferreiro / santuário) são os mesmos do Refúgio antigo.     */
constructor(){super("Hub")}
preload(){const V="assets/pixel-art/hub/village/";this.textures.exists("peasant-1")||this.load.spritesheet("peasant-1","assets/pixel-art/npc/peasant-1.png",{frameWidth:128,frameHeight:128});this.textures.exists("peasant-3")||this.load.spritesheet("peasant-3","assets/pixel-art/npc/peasant-3.png",{frameWidth:128,frameHeight:128});this.textures.exists("elf-1")||this.load.spritesheet("elf-1","assets/pixel-art/npc/elf-1.png",{frameWidth:128,frameHeight:128});this.textures.exists("aprendiz")||this.load.spritesheet("aprendiz","assets/pixel-art/npc/aprendiz.png",{frameWidth:92,frameHeight:66});this.textures.exists("alline")||this.load.spritesheet("alline","assets/pixel-art/npc/alline.png",{frameWidth:120,frameHeight:180});for(const ex of["talk","calm","smile","sadness","aggression","special"])this.textures.exists("alline-p-"+ex)||this.load.image("alline-p-"+ex,"assets/pixel-art/npc/alline-p-"+ex+".png");for(const[k,w]of[["gato-a",100],["gato-d",100]])this.textures.exists(k)||this.load.spritesheet(k,"assets/pixel-art/npc/"+k+".png",{frameWidth:w,frameHeight:50});this.textures.exists("ferreiro")||this.load.spritesheet("ferreiro","assets/pixel-art/npc/ferreiro.png",{frameWidth:192,frameHeight:192});for(const ex of["talk","calm","smile","sadness","aggression","special"])this.textures.exists("ferreiro-p-"+ex)||this.load.image("ferreiro-p-"+ex,"assets/pixel-art/npc/ferreiro-p-"+ex+".png");this.load.setPath("assets/pixel-art/hub/"),this.load.image("hub-stall","stall.png"),this.load.image("hub-shrine","shrine.png"),this.load.image("hub-campfire","campfire.png"),this.load.image("hub-banner","banner.png"),this.textures.exists("hub-portal")||this.load.spritesheet("hub-portal","hub-portal2.png",{frameWidth:56,frameHeight:65}),this.load.setPath("");
const L=(k,f,w,h)=>this.textures.exists(k)||this.load.spritesheet(k,V+f,{frameWidth:w,frameHeight:h});
this.textures.exists("vh-ground")||this.load.image("vh-ground",V+"ground.png");this.textures.exists("vh-table")||this.load.image("vh-table",V+"house-table.png");this.textures.exists("vh-cart")||this.load.image("vh-cart",V+"house-cart.png");
this.textures.exists("vh-props")||this.load.atlas("vh-props",V+"props.png",V+"props.json");this.cache.json.exists("vh-map")||this.load.json("vh-map",V+"village.json");
L("vh-house","house.png",208,160);L("vh-int","interior.png",320,224);L("vh-intf","interior-front.png",320,224);L("vh-smoke","smoke.png",64,80);L("vh-girl","girl.png",32,48);
L("vh-smith-idle","smith-idle.png",48,48);L("vh-smith-walk","smith-walk.png",48,48);L("vh-smith-forge","smith-forge.png",48,48);L("vh-smith-fidle","smith-forge-idle.png",48,48);L("vh-smith-take","smith-take.png",48,48);L("vh-smith-leave","smith-leave.png",48,48);L("vh-anvil","anvil.png",48,48);
L("vh-hunter-tans","hunter-tans.png",48,48);L("vh-hunter-take","hunter-take.png",48,48);L("vh-hunter-leave","hunter-leave.png",48,48);L("vh-dog","dog.png",32,32);L("vh-herb-boil","herb-boiler.png",32,64);L("vh-herb-caul","herb-cauldron.png",32,48);this.textures.exists("dorf-portal-arch")||this.load.image("dorf-portal-arch","assets/pixel-art/deepcave/dorf-portal-arch.png");this.textures.exists("dorf-brazier")||this.load.spritesheet("dorf-brazier","assets/pixel-art/deepcave/dorf-brazier.png",{frameWidth:32,frameHeight:64});this.textures.exists("dorf-atlas")||this.load.image("dorf-atlas","assets/pixel-art/deepcave/dorf-atlas.png");this.cache.json.exists("dorf-atlas")||this.load.json("dorf-atlas","assets/pixel-art/deepcave/dorf-atlas.json");this.textures.exists("vh-herb-hut")||this.load.image("vh-herb-hut",V+"herb-hut.png");this.textures.exists("vh-herb-bed")||this.load.image("vh-herb-bed",V+"herb-bed.png");this.textures.exists("vh-herb-shelf")||this.load.image("vh-herb-shelf",V+"herb-shelf.png")}
__anims(){const A=this.anims,mk=(k,t,s,e,fr,rep)=>{A.exists(k)||A.create({key:k,frames:A.generateFrameNumbers(t,{start:s,end:e}),frameRate:fr,repeat:rep})};
mk("vh-house-c","vh-house",0,11,6.67,-1);mk("vh-house-o","vh-house",12,23,6.67,-1);mk("vh-int-a","vh-int",0,11,6.67,-1);mk("vh-intf-a","vh-intf",0,11,6.67,-1);mk("vh-smoke-a","vh-smoke",0,11,8,-1);mk("vh-girl-a","vh-girl",0,9,7,-1);
const D=["d","l","r","u"];D.forEach((d,i)=>{mk("vh-sw-"+d,"vh-smith-walk",i*6,i*6+5,9,-1);mk("vh-si-"+d,"vh-smith-idle",i*6,i*6+(d==="u"?1:5),5,-1);mk("vh-dw-"+d,"vh-dog",i*6,i*6+5,9,-1);mk("vh-di-"+d,"vh-dog",24+i*6,24+i*6+5,5,-1)});
mk("vh-sf","vh-smith-forge",0,5,8,-1);mk("vh-sfi","vh-smith-fidle",0,5,6,-1);mk("vh-st","vh-smith-take",0,2,8,0);mk("vh-sl","vh-smith-leave",0,2,8,0);
mk("vh-ht","vh-hunter-tans",0,5,6,-1);this.textures.exists("vh-herb-boil")&&mk("vh-herb-a","vh-herb-boil",0,11,7,-1);this.textures.exists("vh-herb-caul")&&mk("vh-herb-c","vh-herb-caul",0,11,7,-1);mk("vh-htk","vh-hunter-take",0,4,7,0);mk("vh-hlv","vh-hunter-leave",0,4,7,0);
this.textures.exists("peasant-1")&&(mk("peasant-1-idle","peasant-1",0,11,6),mk("peasant-1-talk","peasant-1",48,58,7));this.textures.exists("ferreiro")&&(mk("ferreiro-idle","ferreiro",0,11,6),mk("ferreiro-talk","ferreiro",48,58,7));this.textures.exists("peasant-3")&&(mk("peasant-3-idle","peasant-3",0,6,6),mk("peasant-3-talk","peasant-3",32,40,7));this.textures.exists("elf-1")&&(mk("elf-1-idle","elf-1",0,5,6),mk("elf-1-talk","elf-1",48,54,7));this.textures.exists("dorf-brazier")&&mk("dorf-brazier-a","dorf-brazier",0,5,8,-1);A.exists("hub-portal-a")||A.create({key:"hub-portal-a",frames:A.generateFrameNumbers("hub-portal",{start:0,end:13}),frameRate:10,repeat:-1})}
create(){le(this);try{typeof __qAnims==="function"&&__qAnims(this)}catch(_){}try{typeof __gtAnims==="function"&&__gtAnims(this)}catch(_){}this.game.audioEngine?.music("hub-theme"),this.game.audioEngine?.startAmbience("hub"),this.game.audioEngine?.setState("REFUGE");
const __F=this.game.registry.get("hub:fromForest");this.game.registry.remove("hub:fromForest");this.fromForest=!!__F;this.retSlot=__F?.slot??1;const M=this.M=this.cache.json.get("vh-map"),cam=this.cameras.main;cam.setZoom(Pt*1.9);const z=cam.zoom;this.__ox=cam.width/2*(1-1/z);this.__oy=cam.height/2*(1-1/z);this.__us=Pt/z;cam.setBackgroundColor(657681);this.__anims();this.meta=Xe();
const ADD=j.BlendModes.ADD,L3=__L3;this.area="out";this.inters=[];this.npcs=[];this.labels=[];this.title=null;this.shade=null;this.hud=null;this.smith=null;this.hunter=null;this.herb=null;this.panel=null;this.panelRows=null;this.__pz=null;this.__hs=null;this.__bub=null;this.dummies=[];
this.__busy=!1;this.__uiTap=!1;this.__caveWarned=!1;this.__alDiscTold=!1;this.alline=null;this.alCats=[];this.__apzTalking=!1;this.__apzMournSeen=!1;this.apzB=null;this.__hubDlgO=null;
/* chão, casa, props */
this.add.image(0,0,"vh-ground").setOrigin(0).setDepth(-50);const H=M.house;
this.house=this.add.sprite(H.x,H.y,"vh-house",0).setOrigin(0).setDepth(H.base);this.house.play("vh-house-c");this.doorOpen=!1;
this.add.image(H.table[0],H.table[2],"vh-table").setOrigin(0,1).setDepth(H.table[2]);this.add.image(H.cart[0],H.cart[2],"vh-cart").setOrigin(0,1).setDepth(H.cart[2]);
this.add.sprite(H.smoke[0],H.smoke[1],"vh-smoke",0).setOrigin(0).setDepth(H.base+2).setAlpha(.85).play("vh-smoke-a");
for(const[k,x,y]of M.props)this.add.image(x,y,"vh-props",k).setOrigin(.5,1).setDepth(k==="ring"||k==="rope"?-20:y);
const S=M.spots;
/* barraca + vendedor */
this.add.image(S.vendor[0],S.vendor[1]-8,"hub-stall").setOrigin(.5,1).setDepth(S.vendor[1]-9);
const vn=__vendorNpc(this,S.vendor[0],S.vendor[1]+6,S.vendor[1]+6);vn?vn.setScale(.34):this.add.image(S.vendor[0],S.vendor[1]+6,"merchant").setOrigin(.5,1).setDepth(S.vendor[1]+6);
/* santuário */
this.add.image(S.shrine[0],S.shrine[1],"hub-shrine").setOrigin(.5,1).setDepth(S.shrine[1]);this.__glow(S.shrine[0],S.shrine[1]-26,.3,16771496,.3,1400);
/* fogueira */
this.add.image(S.campfire[0],S.campfire[1],"hub-campfire").setOrigin(.5,1).setDepth(S.campfire[1]-2);this.add.sprite(S.campfire[0],S.campfire[1]-8,"torch-flame",0).play("torch-flame-burn").setScale(1.7).setOrigin(.5,1).setDepth(S.campfire[1]);this.__glow(S.campfire[0],S.campfire[1]-12,.85,16750130,.42,800);
this.time.addEvent({delay:320,loop:!0,callback:()=>{if(this.area!=="out")return;const e=this.add.rectangle(S.campfire[0]+j.Math.Between(-6,6),S.campfire[1]-14,2,2,16761418).setAlpha(.9).setDepth(S.campfire[1]+1).setBlendMode(ADD);this.tweens.add({targets:e,y:e.y-40-Math.random()*30,x:e.x+j.Math.Between(-10,10),alpha:0,duration:1700,onComplete:()=>e.destroy()})}});
/* portal */
const po=this.add.sprite(S.portal[0],S.portal[1]-6,"hub-portal",0).setOrigin(.5,1).setDepth(S.portal[1]).setScale(1.25).setTint(10125264);po.play("hub-portal-a");this.__glow(S.portal[0],S.portal[1]-34,.85,10125264,.42,1100);
/* postes de luz */
for(const[x,y]of M.lamps){const g=this.add.graphics().setDepth(y);g.fillStyle(0,.3).fillEllipse(x,y,12,4);g.fillStyle(3816992,1).fillRect(x-2,y-26,4,26);g.fillStyle(5922356,1).fillRect(x-1,y-26,1,26);g.fillStyle(2763306,1).fillRect(x-4,y-30,8,4);this.add.sprite(x,y-30,"torch-flame",0).play("torch-flame-burn").setOrigin(.5,1).setDepth(y+1);this.__glow(x,y-34,.42,16750130,.35,700+Math.random()*400)}
/* janelas da forja brilhando */
this.__glow(H.x+112,H.y+104,.3,16742954,.22,620);this.__glow(H.x+56,H.y+92,.18,16742954,.16,900);
/* interior */
const I=M.interior;this.add.sprite(I.x,I.y,"vh-int",0).setOrigin(0).setDepth(-40).play("vh-int-a");this.add.sprite(I.x,I.y,"vh-intf",0).setOrigin(0).setDepth(I.y+I.h+60).play("vh-intf-a");
this.__glow(I.x+176,I.y+104,1,16742954,.35,520,I.y+I.h+61);
/* NPCs */
this.__smith();this.__hunter();this.__girl();this.__dog();this.__allineInit();this.__herbInit();this.__heroesInit();this.__caveExplorerInit();
/* bonecos de treino */
this.dummies=[];for(const k of["dummy1","dummy2","dummy3"]){const p=S[k];const im=this.children.list.find(o=>o.texture?.key==="vh-props"&&o.frame?.name==="dummy"&&Math.abs(o.x-p[0])<2&&Math.abs(o.y-p[1])<2);im&&(im.setOrigin(.5,1),this.dummies.push(im))}
/* entardecer */
this.shade=this.add.rectangle(-200,-200,M.w+2000,M.h+800,1712178,.26).setOrigin(0).setDepth(9e3);
/* herói */
const cid=this.game.registry.get("hub:classId")??"WARRIOR";this.classDef=pe[cid]??pe.WARRIOR;this.playerX=M.spawn[0];this.playerY=M.spawn[1];this.rig=new Qe(this,this.classDef,{x:this.playerX,y:this.playerY,scale:.6,isPreview:!0});this.rig.container.setDepth(this.playerY);this.facing={x:0,y:1};this.fakeBody={velocity:{x:0,y:0}};this.path=null;this.pending=null;
/* pontos de interação */
this.__inters();
/* placas com nomes */
const lab=(x,y,t,c="#e8c873")=>{const o=this.add.text(x,y,t,{...Le,fontSize:"8px",color:c,stroke:"#120c08",strokeThickness:3}).setOrigin(.5,1).setScale(.7).setDepth(9100).setAlpha(.9);this.labels.push(o);return o};
lab(S.vendor[0],S.vendor[1]-62,W("hub.vendor"));lab(H.door[0],H.door[1]-40,L3("FORJA","FORGE","FORJA"));lab(S.shrine[0],S.shrine[1]-62,W("hub.shrine"));lab(S.portal[0],S.portal[1]-62,W("hub.portal"));lab(S.board[0],S.board[1]-46,L3("MURAL","NOTICE BOARD","TABLÓN"));lab(S.dummy2[0],S.dummy2[1]-52,L3("TREINO","TRAINING","ENTRENAMIENTO"));lab(S.sign[0],S.sign[1]-44,this.fromForest?L3("FLORESTA","FOREST","BOSQUE"):L3("SAÍDA","EXIT","SALIDA"),this.fromForest?"#9fe08a":"#e8c873");lab(S.hunter[0],S.hunter[1]-50,L3("CURTIDOR","TANNER","CURTIDOR"),"#cfe0a0");M.herb&&this.fromForest&&lab(M.herb.boiler[0],M.herb.boiler[1]-74,"SARAH","#b8f0a0");lab(836,566,L3("CAVERNAS DA MONTANHA DORF","DORF MOUNTAIN CAVES","CAVERNAS DE LA MONTAÑA DORF"),"#e8f4ff");
/* HUD */
this.hud=this.add.container(this.__ox,this.__oy).setScrollFactor(0).setDepth(9600).setScale(this.__us);const g=this.add.graphics();Dt(g,8,8,250,40);this.hud.add(g);this.hud.add(this.add.image(24,28,"icon-fragment"));this.fragText=this.add.text(38,16,"",{...ti,fontSize:"11px",color:"#b08ae0"});this.hud.add(this.fragText);this.forgeCoinHud=this.add.text(248,16,`◆ ${typeof window!=="undefined"&&window.__getForgeCoins?window.__getForgeCoins(this):0}`,{...ti,fontSize:"10px",color:"#7fb2ff"}).setOrigin(1,0);this.hud.add(this.forgeCoinHud);this.hud.add(this.add.text(38,32,this.fromForest?__L3("OURO · SÓ ESTA CAMPANHA","GOLD · THIS CAMPAIGN ONLY","ORO · SOLO ESTA CAMPAÑA"):__L3("FRAGMENTOS · MODO INFINITO","FRAGMENTS · ENDLESS MODE","FRAGMENTOS · MODO INFINITO"),{...Le,fontSize:"8px"}));
this.title=this.add.text(_/2,12,W("hub.title"),{...la,fontSize:"18px"}).setOrigin(.5,0);this.hud.add(this.title);this.hint=this.add.text(_/2,62,"",{...Le,fontSize:"10px",color:"#ffd24a",stroke:"#120c08",strokeThickness:3}).setOrigin(.5,1);this.hud.add(this.hint);
/* o botão START (pausa) fica na camada de controles (HubUI): aqui, dentro do HUD com zoom, o toque não acertava o botão */
this.prompt=this.add.text(0,0,"",{...Le,fontSize:"9px",color:"#fff3c4",backgroundColor:"#1a1410cc",padding:{x:5,y:3}}).setOrigin(.5,1).setScale(.7).setDepth(9500).setVisible(!1);
/* câmera */
this.__area("out",!0);
/* entrada */
this.input.on("pointerdown",p=>{if(this.panel||this.__busy)return;if(this.__uiTap){this.__uiTap=!1;return}if(this.__joyStart(p))return;if(!this.__tapMove)return;if(this.game.inputManager?.wasTouchConsumed?.())return;const sx=p.x/(cam.zoom||Pt),sy=p.y/(cam.zoom||Pt);if(sy<52&&(sx<262||sx>_-110))return;const wx=p.worldX,wy=p.worldY;const it=this.inters.filter(o=>o.area===this.area&&Math.hypot(o.x-wx,(o.y-wy)*.9)<(o.tap??26)).sort((a,b)=>Math.hypot(a.x-wx,a.y-wy)-Math.hypot(b.x-wx,b.y-wy))[0];
if(it){if(Math.hypot(it.x-this.playerX,it.y-this.playerY)<=it.r){this.__do(it);return}this.pending=it;this.__goto(it.ax??it.x,it.ay??it.y+14)}else{this.pending=null;this.__goto(wx,wy)}});
this.input.keyboard.on("keydown-ESC",()=>{this.__fn?.o?.active?this.__fnClose():this.__pz?this.__pzClose():this.panel?this.closePanel():this.__pzOpen()});this.input.keyboard.on("keydown-ENTER",()=>{this.__fn?.o?.active?this.__fnOk():this.__pz?this.__pzConfirm():this.__hs?this.__hsBuy():this.panel?(this.panelRows?.length?this.panelConfirm():this.closePanel()):this.tryInteract()});this.input.keyboard.on("keydown-SPACE",()=>{this.__pz&&this.__pzConfirm()});this.input.keyboard.on("keydown-E",()=>{this.panel||this.tryInteract()});this.input.keyboard.on("keydown-UP",()=>this.__fn?.o?.active?(this.__fn.ud?this.__fn.ud(-1):this.__fnNav(-1)):this.__pz?this.__pzNav(-1):this.__hs?this.__hsNav(-1):this.panelNav(-1)),this.input.keyboard.on("keydown-DOWN",()=>this.__fn?.o?.active?(this.__fn.ud?this.__fn.ud(1):this.__fnNav(1)):this.__pz?this.__pzNav(1):this.__hs?this.__hsNav(1):this.panelNav(1));this.input.keyboard.on("keydown-LEFT",()=>this.__fn?.o?.active?(this.__fn.lr?this.__fn.lr(-1):this.__fnNav(-1)):this.__hs&&this.__hsQty(-1));this.input.keyboard.on("keydown-RIGHT",()=>this.__fn?.o?.active?(this.__fn.lr?this.__fn.lr(1):this.__fnNav(1)):this.__hs&&this.__hsQty(1));
/* toques nos painéis (pausa, lojas, HUD): os filhos dos painéis fixos na tela precisam do mesmo "fixo na tela"
   do painel, senão o toque é calculado com a câmera (com zoom) e erra o botão */
this.refreshFragments();this.__combatHud();this.__joyInit();try{this.scene.get("HubUI")?this.scene.launch("HubUI"):this.scene.add("HubUI",__HubUI,!0);this.scene.bringToTop("HubUI")}catch(e){}this.events.once("shutdown",()=>{this.__busy=!1;try{this.scene.stop("HubUI")}catch(e){}});cam.fadeIn(400,0,0,0);
this.time.delayedCall(700,()=>this.__say(this.playerX,this.playerY-40,this.fromForest?L3("Bem-vindo ao Refúgio! A placa da FLORESTA leva você de volta.","Welcome to the Refuge! The FOREST sign takes you back.","¡Bienvenido al Refugio! El cartel del BOSQUE te lleva de vuelta."):L3("Bem-vindo ao Refúgio. Explore a vila!","Welcome to the Refuge. Explore the village!","Bienvenido al Refugio. ¡Explora la aldea!"),3000,"#ffe7a8"))}
__pzOpen(){if(this.panel||this.__busy)return;const L3=__L3,ff=this.fromForest,d=_/2,o=this.add.container(this.__ox,this.__oy).setDepth(9800).setScrollFactor(0).setScale(this.__us),a=this.add.rectangle(d,st/2,_,st,328450,.7).setInteractive(),n=this.add.graphics();
const opts=[[L3("Continuar","Resume","Continuar"),()=>this.__pzClose()]];this.__invHub&&opts.push([L3("Inventário","Inventory","Inventario"),()=>{this.__pzClose();this.time.delayedCall(60,()=>this.__invHub())}]);window.DepthGateUser&&opts.push([L3("Conta e amigos","Account & friends","Cuenta y amigos"),()=>{this.__pzClose();window.DepthGateUser.openModal()}]);ff&&opts.push([L3("Voltar à Floresta","Back to the Forest","Volver al Bosque"),()=>{this.__pzClose();this.__backToForest()}]);/* p216.130: SALVAR no Start do Refúgio, como no Start da run da campanha; sair para o menu também salva */opts.push([L3("Salvar","Save","Guardar"),()=>{this.__hubSave?.();this.__pzClose()}]);opts.push([L3("Salvar e ir ao menu","Save and go to menu","Guardar e ir al menú"),()=>{this.__hubSave?.(!0);this.__pzClose();this.exitToMenu()}]);
/* p216.40: a altura acompanha o número de opções (com Inventário e Conta e amigos o "Menu principal" saía da moldura) */
const H=58+opts.length*32+30,Y=st/2-H/2;Dt(n,d-140,Y,280,H);o.add([a,n]);__winSkin(this,o,d-140,Y,280,H,1)&&n.clear();
o.add(this.add.text(d,Y+22,L3("PAUSA","PAUSE","PAUSA"),la).setOrigin(.5));
const items=opts.map(([lb,fn],k)=>{const t=this.add.text(d,Y+58+k*32,lb,{...ti,fontSize:"12px"}).setOrigin(.5).setInteractive({useHandCursor:!0});Gt(t,40,10);t.on("pointerover",()=>{this.__pz&&(this.__pz.sel=k,this.__pzDraw())});t.on("pointerdown",(p,x,y,e)=>{e?.stopPropagation?.();this.__pz&&(this.__pz.sel=k,this.__pzConfirm())});o.add(t);return t});
o.add(this.add.text(d,Y+H-14,ff?L3("Seu progresso na campanha fica salvo.","Your campaign progress is saved.","Tu progreso en la campaña queda guardado."):L3(`Seu herói fica salvo no espaço ${this.game?.registry?.get?.("save:slot")||1}.`,`Your hero is saved in slot ${this.game?.registry?.get?.("save:slot")||1}.`,`Tu héroe queda guardado en el espacio ${this.game?.registry?.get?.("save:slot")||1}.`),{...Le,fontSize:"8px",color:"#a8a08a"}).setOrigin(.5));
this.__fixScroll?.(o);
this.panel=o;this.panelRows=null;this.__pz={sel:0,opts,items};this.__padPv={a:!0,x:!0,s:!0,u:!0,d:!0};this.__pzDraw();this.game.audioEngine?.sfx?.("sfx-ui-open")}
__pzDraw(){const P=this.__pz;if(!P)return;P.items.forEach((t,k)=>{const on=k===P.sel;t.setText(on?`»  ${P.opts[k][0]}  «`:P.opts[k][0]).setColor(on?"#ffd24a":"#d8cdb4")})}
__pzNav(dir){const P=this.__pz;if(!P)return;P.sel=(P.sel+dir+P.opts.length)%P.opts.length;this.__pzDraw();this.game.audioEngine?.sfx?.("sfx-ui-tab")}
__pzConfirm(){const P=this.__pz;if(!P)return;const opt=P.opts[P.sel];if(opt&&typeof opt[1]==="function"){this.game.audioEngine?.sfx?.("sfx-ui-confirm");opt[1]()}}
__pzClose(){this.closePanel();this.__padPv={a:!0,x:!0,s:!0};this.__stPv=!0}
__fixScroll(o){if(!o)return;for(const c of o.list||[]){c.scrollFactorX!==0&&c.setScrollFactor?.(0);c.list&&this.__fixScroll(c)}}
closePanel(){this.panel?.destroy?.();this.panel=null;this.__fn=null;this.panelRows=null;this.__pz=null;this.__hs=null;}
__backToForest(){if(this.__busy)return;this.__busy=!0;this.game.audioEngine?.sfx("sfx-endless-start");try{if(Dn(this.retSlot).ok){$o.prototype.continueGame.call(this,this.retSlot);return}}catch(e){}this.__busy=!1;this.exitToMenu()}
/* ── navegação por foco (gamepad/teclado) para painéis feitos só de botões clicáveis ── */
__fnAuto(o,closeObj,keepSel){
  const items=o.list.filter(x=>x.input?.enabled&&x.active&&!(x.type==="Rectangle"&&x.width>=_)&&!x.__fnSkip);
  if(!items.length)return;
  if(!this.__fnHl||!this.__fnHl.active||this.__fnHl.parentContainer!==o){this.__fnHl=this.add.graphics();o.add(this.__fnHl)}else o.bringToTop(this.__fnHl);
  const prev=this.__fn?.sel??0;
  this.__fn={o,items,sel:keepSel?Math.min(prev,items.length-1):0,close:closeObj};
  this.panelRows=null;this.__padPv={a:!0,x:!0,s:!0,u:!0,d:!0,l:!0,r:!0};
  this.__fnDraw();
}
__fnDraw(){const F=this.__fn,g=this.__fnHl;if(!F||!g?.active)return;g.clear();const b=F.items[F.sel];if(!b?.active)return;try{b.__onFocus?.()}catch(e){}
  const w=b.displayWidth||b.width||20,h=b.displayHeight||b.height||12,x=b.x-w*(b.originX??.5),y=b.y-h*(b.originY??.5);
  g.fillStyle(16765514,.1).fillRoundedRect(x-4,y-3,w+8,h+6,4);g.lineStyle(2,16765514,1).strokeRoundedRect(x-4,y-3,w+8,h+6,4);
  F.items.forEach(it=>it!==b&&it.emit?.("pointerout"));b.emit?.("pointerover")}
__fnNav(d){const F=this.__fn;if(!F)return;F.sel=(F.sel+d+F.items.length)%F.items.length;this.__fnDraw();this.game.audioEngine?.sfx?.("sfx-ui-move")}
__fnOk(){const F=this.__fn;const b=F?.items[F.sel];this.__fnByPad=1;try{b?.active&&b.emit("pointerdown",{x:b.x,y:b.y},0,0,{stopPropagation(){}})}finally{this.__fnByPad=0}}
__fnClose(){const F=this.__fn;if(F?.close?.active)F.close.emit("pointerdown",{},0,0,{stopPropagation(){}});else{this.__fn=null;this.closePanel();this.__busy=!1}}
__padPanel(){let g=null;try{g=Array.from(navigator.getGamepads?.()??[]).find(p=>p&&p.connected)}catch(e){}if(!g)return;const b=k=>!!(g.buttons[k]?.pressed||g.buttons[k]?.value>.5),ay=g.axes[1]??0,ax=g.axes[0]??0,now={u:b(12)||ay<-.6,d:b(13)||ay>.6,l:b(14)||ax<-.6,r:b(15)||ax>.6,a:b(0),x:b(1),s:b(9)||b(8)},pv=this.__padPv||{};this.__padPv=now;if(this.__fn&&!this.__fn.o?.active)this.__fn=null;if(this.__fn){const LR=this.__fn.lr,UD=this.__fn.ud;if(now.u&&!pv.u)UD?UD(-1):this.__fnNav(-1);if(now.d&&!pv.d)UD?UD(1):this.__fnNav(1);if(now.l&&!pv.l)LR?LR(-1):this.__fnNav(-1);if(now.r&&!pv.r)LR?LR(1):this.__fnNav(1);if(now.a&&!pv.a)this.__fnOk();else if((now.x&&!pv.x)||(now.s&&!pv.s))this.__fnClose();return}if(this.__pz){if(now.u&&!pv.u)this.__pzNav(-1);if(now.d&&!pv.d)this.__pzNav(1);if(now.a&&!pv.a)this.__pzConfirm();else if((now.x&&!pv.x)||(now.s&&!pv.s))this.__pzClose();return}if(this.__hs){if(now.u&&!pv.u)this.__hsNav(-1);if(now.d&&!pv.d)this.__hsNav(1);if(now.l&&!pv.l)this.__hsQty(-1);if(now.r&&!pv.r)this.__hsQty(1);if(now.a&&!pv.a)this.__hsBuy();if(now.x&&!pv.x)this.closePanel();return}if(now.u&&!pv.u)this.panelNav(-1);if(now.d&&!pv.d)this.panelNav(1);if(now.a&&!pv.a){this.panelRows?.length?this.panelConfirm():this.closePanel()}if(now.x&&!pv.x)this.closePanel()}
__glow(x,y,s,c,a,d,dp){const o=this.add.image(x,y,"light").setScale(s).setBlendMode(j.BlendModes.ADD).setTint(c).setAlpha(a).setDepth(dp??9001);this.tweens.add({targets:o,alpha:a*.55,duration:d,yoyo:!0,repeat:-1,ease:"Sine.easeInOut"});return o}
__area(a,instant){this.area=a;const cam=this.cameras.main,M=this.M,vw=cam.width/cam.zoom,vh=cam.height/cam.zoom;cam.stopFollow();
if(a==="out"){const bx=M.w<vw?(M.w-vw)/2:0,bw=Math.max(M.w,vw),by=M.h<vh?(M.h-vh)/2:0,bh=Math.max(M.h,vh);cam.setBounds(bx,by,bw,bh);cam.startFollow(this.rig.container,!0,instant?1:.14,instant?1:.14);this.shade?.setAlpha?.(.26);if(this.title?.active)try{this.title.setText(W("hub.title"))}catch(_){}}
else{const I=M.interior;cam.removeBounds?.();cam.useBounds=!1;cam.centerOn(I.x+I.w/2,I.y+I.h/2);this.shade?.setAlpha?.(.12);if(this.title?.active)try{this.title.setText(__L3("FORJA","FORGE","FORJA"))}catch(_){}}
for(const o of this.labels)o.setVisible(a==="out");this.rig?.container?.setScale(.6);/* p216.295: herói e ferreiro no mesmo tamanho dos outros moradores também dentro da forja */const sm=this.smith;this.smith?.f?.setScale(.2023)}
/* grade de colisão */
__solid(x,y){const M=this.M,g=M.g;if(this.area==="in"){const I=M.interior,gx=Math.floor((x-I.x)/g),gy=Math.floor((y-I.y)/g);const r=I.coll[gy];return!r||gx<0||gx>=r.length||r[gx]==="1"}const gx=Math.floor(x/g),gy=Math.floor(y/g),r=M.coll[gy];return!r||gx<0||gx>=r.length||r[gx]==="1"}
__free(x,y){return!this.__solid(x-3.5,y-1)&&!this.__solid(x+3.5,y-1)&&!this.__solid(x-3.5,y-5)&&!this.__solid(x+3.5,y-5)}
__goto(tx,ty){const M=this.M,g=M.g,I=M.interior,inn=this.area==="in",ox=inn?I.x:0,oy=inn?I.y:0,rows=inn?I.coll:M.coll,GH=rows.length,GW=rows[0].length;
const cell=(x,y)=>[Math.floor((x-ox)/g),Math.floor((y-oy-3)/g)],ok=(cx,cy)=>cy>=0&&cy<GH&&cx>=0&&cx<GW&&rows[cy][cx]!=="1"&&this.__free(ox+cx*g+g/2,oy+cy*g+g/2+3);
let[sx,sy]=cell(this.playerX,this.playerY),[ex,ey]=cell(tx,ty);
if(!ok(ex,ey)){let best=null,bd=1e9;for(let r=1;r<8&&!best;r++)for(let dy=-r;dy<=r;dy++)for(let dx=-r;dx<=r;dx++){const cx=ex+dx,cy=ey+dy;if(ok(cx,cy)){const d=dx*dx+dy*dy;d<bd&&(bd=d,best=[cx,cy])}}if(!best)return;[ex,ey]=best}
const K=(x,y)=>y*GW+x,open=[[sx,sy,0,Math.hypot(ex-sx,ey-sy)]],came=new Map,gs=new Map([[K(sx,sy),0]]);let n=0,found=!1;
while(open.length&&n++<9000){let bi=0;for(let i=1;i<open.length;i++)open[i][3]<open[bi][3]&&(bi=i);const[x,y]=open.splice(bi,1)[0];if(x===ex&&y===ey){found=!0;break}
for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){if(!dx&&!dy)continue;const nx=x+dx,ny=y+dy;if(!ok(nx,ny)||dx&&dy&&(!ok(x+dx,y)||!ok(x,y+dy)))continue;const ng=gs.get(K(x,y))+(dx&&dy?1.414:1),k=K(nx,ny);if(ng<(gs.get(k)??1e9)){gs.set(k,ng);came.set(k,[x,y]);open.push([nx,ny,ng,ng+Math.hypot(ex-nx,ey-ny)])}}}
if(!found){this.path=null;return}const P=[];let c=[ex,ey];while(c&&!(c[0]===sx&&c[1]===sy)){P.unshift([ox+c[0]*g+g/2,oy+c[1]*g+g/2+3]);c=came.get(K(c[0],c[1]))}
const out=[];for(let i=0;i<P.length;i++){if(i%2===1&&i<P.length-1)continue;out.push(P[i])}this.path=out}
/* pontos de interação */
__inters(){const M=this.M,S=M.spots,H=M.house,I=M.interior,L3=__L3,add=o=>this.inters.push({area:"out",r:30,...o});
add({id:"vendor",x:S.vendor[0],y:S.vendor[1]+6,ay:S.vendor[1]+22,r:34,label:W("hub.vendor"),desc:W("hub.vendorDesc"),act:()=>this.openMetaPanel(W("hub.vendor"),this.fromForest?L3("Ouro da sua campanha, mercadoria da boa.","Your campaign gold, fine goods.","Oro de tu campaña, buena mercancía."):W("hub.vendorQuote"),this.fromForest?["SATCHEL","ALCHEMY"]:["FORTUNE","SATCHEL"])});
add({id:"door",x:H.door[0],y:H.door[1],r:22,label:L3("FORJA","FORGE","FORJA"),desc:L3("Entrar na oficina do ferreiro","Enter the blacksmith's workshop","Entrar en el taller del herrero"),act:()=>this.__enter()});
/* (a aprendiz do pacote de arte saiu do Refúgio) */
add(this.fromForest?{id:"board",x:S.board[0],y:S.board[1],ay:S.board[1]+14,r:30,label:L3("MURAL","NOTICE BOARD","TABLÓN"),desc:L3("Ler os avisos","Read the notices","Leer los avisos"),act:()=>this.__board()}:{id:"board",x:S.board[0],y:S.board[1],ay:S.board[1]+14,r:30,label:L3("HALL DA FAMA","HALL OF FAME","SALÓN DE LA FAMA"),desc:L3("Ver as maiores expedições","See the greatest expeditions","Ver las mayores expediciones"),act:()=>this.__hallBoard()});
add({id:"shrine",x:S.shrine[0],y:S.shrine[1],ay:S.shrine[1]+14,r:34,label:W("hub.shrine"),desc:W("hub.shrineDesc"),act:()=>{this.game.audioEngine?.sfx("sfx-shrine-use");this.openMetaPanel(W("hub.shrine"),W("hub.shrineQuote"),this.fromForest?["VITALITY","SWIFTNESS"]:["VITALITY","SWIFTNESS","ALCHEMY","PRECISION","MIGHT"])}});
add({id:"campfire",x:S.campfire[0],y:S.campfire[1],ay:S.campfire[1]+16,r:34,label:L3("FOGUEIRA","CAMPFIRE","HOGUERA"),desc:L3("Descansar um pouco","Rest for a while","Descansar un poco"),act:()=>this.__rest()});
add({id:"portal",x:S.portal[0],y:S.portal[1]-8,ay:S.portal[1]+10,r:34,tap:40,label:W("hub.portal"),desc:this.fromForest?L3("Voltar ao Coração da Floresta (campanha)","Back to the Heart of the Forest (campaign)","Volver al Corazón del Bosque (campaña)"):W("hub.portalDesc"),act:()=>this.fromForest?this.__backToForest():this.enterPortal()});
add({id:"sign",x:S.sign[0],y:S.sign[1],ay:S.sign[1]+12,r:28,label:this.fromForest?L3("FLORESTA","FOREST","BOSQUE"):L3("SAÍDA","EXIT","SALIDA"),desc:this.fromForest?L3("Voltar ao Coração da Floresta","Back to the Heart of the Forest","Volver al Corazón del Bosque"):L3("Voltar ao menu","Back to the menu","Volver al menú"),act:()=>this.fromForest?this.__backToForest():this.exitToMenu()});
add({id:"cave_portal",x:836,y:642,ay:660,r:38,tap:44,label:L3("CAVERNAS DA MONTANHA DORF","DORF MOUNTAIN CAVES","CAVERNAS DE LA MONTAÑA DORF"),desc:L3("Explorar e minerar Pedra Cobalto","Explore and mine Cobalt Stone","Explorar y minar Piedra Cobalto"),act:()=>this.__enterDorfCave()});
M.herb&&add({id:"herb",x:M.herb.boiler[0],y:M.herb.boiler[1]-10,ay:M.herb.boiler[1]+16,r:46,tap:30,label:"SARAH",desc:L3("Comprar poções","Buy potions","Comprar pociones"),act:()=>this.__herbShop()});
add({id:"hunter",x:S.hunter[0],y:S.hunter[1],ay:S.hunter[1]+16,r:32,label:L3("CURTIDOR","TANNER","CURTIDOR"),desc:L3("Conversar","Talk","Hablar"),act:()=>this.__talk("hunter")});
add({id:"cabin",x:S.cabin[0]-12,y:S.cabin[1],ay:S.cabin[1]+12,r:26,label:L3("CABANA","CABIN","CABAÑA"),desc:L3("Bater na porta","Knock on the door","Llamar a la puerta"),act:()=>{this.game.audioEngine?.sfx("sfx-door-locked");this.__say(S.cabin[0]-12,S.cabin[1]-40,L3("Trancada. O curtidor guarda as peles lá dentro.","Locked. The tanner keeps his hides inside.","Cerrada. El curtidor guarda las pieles dentro."))}});
this.dummies.forEach((d,i)=>add({id:"dummy"+i,x:d.x,y:d.y,ay:d.y+14,r:30,label:L3("BONECO DE TREINO","TRAINING DUMMY","MUÑECO DE ENTRENAMIENTO"),desc:L3("Atacar","Attack","Atacar"),dummy:d,act:()=>this.__hit(d)}));
this.inters.push({area:"out",id:"dog",x:0,y:0,r:26,dyn:()=>this.dog,label:L3("CÃO","DOG","PERRO"),desc:L3("Fazer carinho","Pet","Acariciar"),act:()=>this.__pet()});
const ins=o=>this.inters.push({area:"in",r:30,...o});
ins({id:"smith",x:I.smith.anvil[0],y:I.smith.anvil[1]-6,ay:I.smith.anvil[1]+10,r:36,tap:30,dyn:()=>this.smith.walking?this.smith.w:null,label:__L3("RAFAEL · FERREIRO","RAFAEL · BLACKSMITH","RAFAEL · HERRERO"),desc:W("hub.smithDesc"),act:()=>this.__smithTalk()});
ins({id:"exit",x:I.door[0],y:I.door[1]-6,r:20,label:L3("SAIR","EXIT","SALIR"),desc:L3("Voltar para a vila","Back to the village","Volver a la aldea"),act:()=>this.__leave()});
ins({id:"forge",x:I.spots.forge[0],y:I.spots.forge[1],ay:I.spots.forge[1]+14,r:28,label:L3("FORNALHA","FURNACE","FRAGUA"),desc:L3("Olhar o fogo","Look at the fire","Mirar el fuego"),act:()=>{this.__sparks(I.spots.forge[0],I.spots.forge[1]-14,14);this.__say(I.spots.forge[0],I.spots.forge[1]-30,L3("O calor quase queima as sobrancelhas.","The heat almost singes your eyebrows.","El calor casi quema las cejas."))}});
ins({id:"rack",x:I.spots.rack[0],y:I.spots.rack[1],ay:I.spots.rack[1]-12,r:30,label:L3("ARMAS ÚNICAS","UNIQUE WEAPONS","ARMAS ÚNICAS"),desc:L3("Armaria do Ferreiro (Pedra Cobalto ◆)","Blacksmith Armory (Cobalt Stone ◆)","Armería del Herrero (Piedra Cobalto ◆)"),act:()=>this.__forgeWeaponsShop()});
ins({id:"tub",x:I.spots.tub[0],y:I.spots.tub[1],ay:I.spots.tub[1]-12,r:28,label:L3("TINA","QUENCH TUB","TINA"),desc:L3("Olhar a água","Look at the water","Mirar el agua"),act:()=>{this.__steam(I.spots.tub[0],I.spots.tub[1]-8);this.__say(I.spots.tub[0],I.spots.tub[1]-30,L3("A água ainda chia do último aço temperado.","The water still hisses from the last quench.","El agua aún chisporrotea del último temple."))}})}
nearestStation(){let best=null,bd=1e9;for(const o of this.inters){if(o.area!==this.area)continue;const t=o.dyn?.();if(o.dyn&&o.id==="dog"&&!t)continue;const x=t?t.x:o.x,y=t?t.y:o.y,d=Math.hypot(x-this.playerX,(y-this.playerY)*1.1);d<o.r&&d<bd&&(bd=d,best=o)}return best}
tryInteract(){const o=this.nearestStation();o?this.__do(o):this.__attack()}
__do(o){if(this.panel||this.__busy)return;this.path=null;this.pending=null;const t=o.dyn?.(),x=t?t.x:o.x,y=t?t.y:o.y,dx=x-this.playerX,dy=y-this.playerY;Math.abs(dx)>Math.abs(dy)?this.facing={x:Math.sign(dx)||1,y:0}:this.facing={x:0,y:Math.sign(dy)||1};o.id==="door"||o.id==="exit"||o.dummy||this.game.audioEngine?.sfx("sfx-class-select");o.act()}
/* entrar e sair da forja */
__enter(){if(this.__busy)return;this.__busy=!0;this.game.audioEngine?.sfx("sfx-door-open");const cam=this.cameras.main;cam.fadeOut(220,0,0,0);cam.once("camerafadeoutcomplete",()=>{const I=this.M.interior;this.playerX=I.spawn[0];this.playerY=I.spawn[1]-6;this.facing={x:0,y:-1};this.rig.container.setPosition(this.playerX,this.playerY);this.__area("in");cam.fadeIn(260,0,0,0);this.__busy=!1;this.time.delayedCall(400,()=>this.smith&&this.__say(this.smith.x,this.smith.y-44,__L3("Ah, um cliente! Chegue mais perto.","Ah, a customer! Come closer.","¡Ah, un cliente! Acércate."),2200,"#ffd9a0","old"))})}
__leave(){if(this.__busy)return;this.__busy=!0;this.game.audioEngine?.sfx("sfx-door-open");const cam=this.cameras.main;cam.fadeOut(220,0,0,0);cam.once("camerafadeoutcomplete",()=>{const D=this.M.house.door;this.playerX=D[0];this.playerY=D[1]+14;this.facing={x:0,y:1};this.rig.container.setPosition(this.playerX,this.playerY);this.__area("out",!0);this.time.delayedCall(30,()=>this.__area("out"));cam.fadeIn(260,0,0,0);this.__busy=!1})}
/* falas */
__say(x,y,t,d=2600,c="#fff3c4",v=null){try{if(typeof window!=="undefined"&&window.__dubHas?.(t)){window.__dub(t);const vd=window.__dubDur?.(t);if(vd&&isFinite(vd))d=Math.max(d,Math.round(vd*1000+700))}else if(v){const n=Math.min(9,Math.max(3,Math.round(String(t).split(/\s+/).length*.8)));for(let k=0;k<n;k++)this.time.delayedCall(k*(v==="old"?135:115)+Math.random()*30,()=>this.game.audioEngine?.sfx?.("sfx-vo-talk-"+v))}}catch(_){}this.__bub&&this.__bub.active&&this.__bub.destroy();const o=this.add.text(x,y,t,{...Le,fontSize:"9px",color:c,backgroundColor:"#120c08dd",padding:{x:6,y:4},align:"center",wordWrap:{width:220}}).setOrigin(.5,1).setScale(.7).setDepth(9550);this.__bub=o;this.tweens.add({targets:o,y:y-6,duration:240,ease:"Back.easeOut"});this.time.delayedCall(d,()=>o.active&&this.tweens.add({targets:o,alpha:0,duration:300,onComplete:()=>o.destroy()}));return o}
__talk(who){const L3=__L3,S=this.M.spots;this.__tk=this.__tk||{};const n=this.__tk[who]=(this.__tk[who]??-1)+1;
const lines={girl:[L3("O mestre está lá dentro. Ele forja melhor quando alguém elogia.","The master is inside. He forges better when praised.","El maestro está dentro. Forja mejor cuando lo elogian."),L3("Fragmentos abissais viram aço bom. Traga muitos!","Abyssal fragments make good steel. Bring plenty!","Los fragmentos abisales se vuelven buen acero. ¡Trae muchos!"),L3("Já tentou fundir itens? Pergunte na loja BARGANHAS.","Tried fusing items? Ask at the BARGAINS shop.","¿Probaste fundir objetos? Pregunta en la tienda BARGANHAS."),L3("Um dia eu vou forjar a minha própria espada.","One day I'll forge my own sword.","Algún día forjaré mi propia espada.")],
hunter:[L3("Couro de fera do Abismo não apodrece. Nem amolece.","Abyss beast hide never rots. Never softens.","El cuero de bestia del Abismo no se pudre. Ni se ablanda."),L3("Os bonecos de treino ali embaixo aguentam qualquer golpe.","The training dummies down there take any blow.","Los muñecos de abajo aguantan cualquier golpe."),L3("Esse cão me segue desde que voltei do bosque.","This dog has followed me since I came back from the woods.","Este perro me sigue desde que volví del bosque."),L3("Cuidado no portal. Nem tudo que sai de lá é bicho.","Careful at the portal. Not everything that comes out is a beast.","Cuidado en el portal. No todo lo que sale de ahí es una bestia.")]}[who];
const p=who==="girl"?S.girl:S.hunter;this.__say(p[0],p[1]-48,lines[n%lines.length],3200,who==="girl"?"#ffd9e6":"#dff0b8",who==="girl"?"kid":"male");if(who==="hunter"&&this.hunter)this.hunter.talk=2.5}
__board(){const L3=__L3;this.closePanel();const d=_/2,o=this.add.container(this.__ox,this.__oy).setDepth(9800).setScrollFactor(0).setScale(this.__us),a=this.add.rectangle(d,st/2,_,st,328450,.78).setInteractive(),n=this.add.graphics();Dt(n,d-200,36,400,276);o.add([a,n]);__winSkin(this,o,d-200,36,400,276,1)&&n.clear();
o.add(this.add.text(d,56,L3("MURAL DO REFÚGIO","REFUGE NOTICE BOARD","TABLÓN DEL REFUGIO"),la).setOrigin(.5));const notes=[L3("• O VENDEDOR troca fragmentos por fortuna e espaço na bolsa.","• The VENDOR trades fragments for fortune and bag space.","• El VENDEDOR cambia fragmentos por fortuna y espacio."),L3("• O FERREIRO (lá dentro da forja) melhora força e precisão.","• The BLACKSMITH (inside the forge) improves might and precision.","• El HERRERO (dentro de la forja) mejora fuerza y precisión."),L3("• O SANTUÁRIO concede bênçãos que duram para sempre.","• The SANCTUARY grants blessings that last forever.","• El SANTUARIO concede bendiciones permanentes."),L3("• O PORTAL leva às Profundezas sem fim (Modo Infinito).","• The PORTAL leads to the endless Depths (Endless Mode).","• El PORTAL lleva a las Profundidades sin fin (Modo Infinito)."),L3("• Teste seus golpes nos BONECOS DE TREINO.","• Test your blows on the TRAINING DUMMIES.","• Prueba tus golpes en los MUÑECOS DE ENTRENAMIENTO."),L3("• Procurado: quem trouxer o selo do Dragão Pálido.","• Wanted: whoever brings the Pale Dragon's seal.","• Se busca: quien traiga el sello del Dragón Pálido.")];
o.add(this.add.text(d-182,82,notes.join("\n\n"),{...Le,fontSize:"9px",color:"#e8dcc0",lineSpacing:2,wordWrap:{width:364}}).setOrigin(0,0));const s=this.add.text(d,292,W("hub.back"),{...ti,color:"#e08a7a"}).setOrigin(.5).setInteractive({useHandCursor:!0});Gt(s,16,12);s.on("pointerdown",()=>this.closePanel());o.add(s);this.__fixScroll?.(o);this.panel=o;this.panelRows=null;this.game.audioEngine?.sfx("sfx-ui-open")}
__hallBoard(tab){/* Modo Infinito: o mural vira o Hall da Fama (ranking local das runs: dungeon-crawler:endless-ranking) + aba AMIGOS (vitrines dos amigos) */const L3=__L3;this.closePanel();tab=tab||this.__hallTab||"local";this.__hallTab=tab;const d=_/2,o=this.add.container(this.__ox,this.__oy).setDepth(9800).setScrollFactor(0).setScale(this.__us),a=this.add.rectangle(d,st/2,_,st,328450,.78).setInteractive(),n=this.add.graphics();Dt(n,d-216,30,432,290);o.add([a,n]);__winSkin(this,o,d-216,30,432,290,1)&&n.clear();
o.add(this.add.text(d,50,L3("HALL DA FAMA","HALL OF FAME","SALÓN DE LA FAMA"),la).setOrigin(.5));o.add(this.add.text(d,68,L3("As maiores expedições às Profundezas sem fim","The greatest expeditions into the endless Depths","Las mayores expediciones a las Profundidades sin fin"),{...Le,fontSize:"8px",color:"#a89878"}).setOrigin(.5));
let list=[];if(tab==="friends"){const F=window.DGFriends,me=window.DepthGateUser?.getProfile?.()||{},mb=F?.myBest?.();list=(F?.accepted?.()||[]).filter(f=>f.class_id).map(f=>({classId:f.class_id,playerName:f.username,maxDepth:f.max_depth,maxLevel:f.level,enemiesKilled:null,score:f.score,date:f.show_updated}));mb&&list.push({classId:mb.classId,playerName:me.username||"Você",maxDepth:mb.maxDepth,maxLevel:mb.level,enemiesKilled:null,score:mb.score,date:mb.at,me:!0});list.sort((x,y)=>(y.score||0)-(x.score||0)||(y.maxDepth||0)-(x.maxDepth||0));list=list.slice(0,10)}else{try{list=JSON.parse(localStorage.getItem("dungeon-crawler:endless-ranking")||"[]")||[]}catch(e){list=[]}list=Array.isArray(list)?list.filter(r=>r&&typeof r==="object").sort((x,y)=>(y.score||0)-(x.score||0)||(y.depth||0)-(x.depth||0)).slice(0,10):[];}
const tabs=[["local",L3("MINHAS RUNS","MY RUNS","MIS RUNS")],["friends",L3("AMIGOS","FRIENDS","AMIGOS")]];tabs.forEach(([k,lbl],i)=>{const on=k===tab,t=this.add.text(i?d+150:d-150,302,(on?"● ":"")+lbl,{...Le,fontSize:"9px",color:on?"#a8740f":"#8a7f66",fontStyle:"bold"}).setOrigin(.5);if(!on){t.setInteractive({useHandCursor:!0});t.on("pointerdown",()=>this.__hallBoard(k))}o.add(t)});
const cls=id=>{try{const k=`class.${id}`,v=W(k);return v&&v!==k?v:String(id||"?")}catch(e){return String(id||"?")}},hero=id=>{try{return typeof __HN!=="undefined"&&__HN[id]?__HN[id]:cls(id)}catch(e){return cls(id)}},dt=v=>{try{const x=new Date(v);return isNaN(x)?"":`${String(x.getDate()).padStart(2,"0")}/${String(x.getMonth()+1).padStart(2,"0")}`}catch(e){return""}};
const C={pos:d-196,hero:d-168,depth:d+14,lvl:d+60,kills:d+106,score:d+174},hy=86,hs={...Le,fontSize:"8px",color:"#c9a24a",fontStyle:"bold"};
o.add([this.add.text(C.pos,hy,"#",hs),this.add.text(C.hero,hy,L3("HERÓI","HERO","HÉROE"),hs),this.add.text(C.depth,hy,L3("PROF.","DEPTH","PROF."),hs).setOrigin(.5,0),this.add.text(C.lvl,hy,L3("NÍV.","LVL","NIV."),hs).setOrigin(.5,0),this.add.text(C.kills,hy,L3("ABATES","KILLS","BAJAS"),hs).setOrigin(.5,0),this.add.text(C.score,hy,L3("PONTOS","SCORE","PUNTOS"),hs).setOrigin(1,0)]);
const ln=this.add.graphics();ln.lineStyle(1,9053216,.6).lineBetween(d-200,hy+13,d+204,hy+13);o.add(ln);
if(!list.length&&tab==="friends")o.add(this.add.text(d,170,L3("Nenhum amigo com herói no Modo Infinito ainda.\nAdicione amigos em CONTA E AMIGOS (menu Start).","No friends with an Endless hero yet.\nAdd friends in ACCOUNT & FRIENDS (Start menu).","Ningún amigo con héroe en el Modo Infinito aún.\nAñade amigos en CUENTA Y AMIGOS (menú Start)."),{...Le,fontSize:"9px",color:"#e8dcc0",align:"center",lineSpacing:4}).setOrigin(.5));
else if(!list.length)o.add(this.add.text(d,170,L3("Nenhuma expedição registrada ainda.\nDesça ao portal das Profundezas: cada queda entra para o mural.","No expedition recorded yet.\nEnter the Depths portal: every fall is written on the board.","Ninguna expedición registrada aún.\nEntra al portal de las Profundidades: cada caída queda en el tablón."),{...Le,fontSize:"9px",color:"#e8dcc0",align:"center",lineSpacing:4}).setOrigin(.5));
const medal=["#b07a08","#5f6b78","#9a4f22"];list.forEach((r,k)=>{const y=hy+19+k*18.5,c=k<3?medal[k]:"#3a2a1a",rs={...Le,fontSize:"9px",color:c};if(k%2===0){const b=this.add.rectangle(d+2,y+5,408,16,0,.18);o.add(b)}
const who=`${hero(r.classId)} · ${String(r.playerName||W("hof.player")).slice(0,12)}`;o.add([this.add.text(C.pos-(k<3?3:0),y-(k<3?1:0),k<3?["🥇","🥈","🥉"][k]:`${k+1}º`,{...rs,fontStyle:"bold",fontSize:k<3?"11px":"9px"}),this.add.text(C.hero,y,who.length>30?who.slice(0,29)+"…":who,rs),this.add.text(C.depth,y,String(r.maxDepth??r.depth??1),rs).setOrigin(.5,0),this.add.text(C.lvl,y,String(r.maxLevel??"—"),rs).setOrigin(.5,0),this.add.text(C.kills,y,r.enemiesKilled==null?"—":String(r.enemiesKilled),rs).setOrigin(.5,0),this.add.text(C.score,y,Number(r.score||0).toLocaleString("pt-BR"),{...rs,fontStyle:"bold"}).setOrigin(1,0)]);const t=dt(r.date);t&&o.add(this.add.text(C.score+6,y+1,t,{...Le,fontSize:"7px",color:"#8a7f66"}))});
const s=this.add.text(d,302,W("hub.back"),{...ti,color:"#e08a7a"}).setOrigin(.5).setInteractive({useHandCursor:!0});Gt(s,16,12);s.on("pointerdown",()=>this.closePanel());o.add(s);this.__fixScroll?.(o);this.panel=o;this.panelRows=null;this.__fnAuto?.(o,s);this.game.audioEngine?.sfx("sfx-ui-open");tab==="friends"&&(!this.__hallRfAt||Date.now()-this.__hallRfAt>20000)&&(this.__hallRfAt=Date.now(),window.DGFriends?.refresh?.().then(()=>{this.panel===o&&this.__hallBoard("friends")}).catch(()=>{}))}
__rest(){const S=this.M.spots,L3=__L3;this.game.audioEngine?.sfx("sfx-potion-use");this.__sparks(S.campfire[0],S.campfire[1]-14,16,16750130);this.__say(S.campfire[0],S.campfire[1]-34,[L3("O calor da fogueira afasta o frio das Profundezas.","The fire's warmth drives off the cold of the Depths.","El calor de la hoguera aleja el frío de las Profundidades."),L3("Você respira fundo. Por um momento, tudo está em paz.","You take a deep breath. For a moment, all is at peace.","Respiras hondo. Por un momento, todo está en paz."),L3("As brasas estalam como passos distantes.","The embers crackle like distant footsteps.","Las brasas crujen como pasos lejanos.")][Math.floor(Math.random()*3)],2800,"#ffd9a0")}
__pet(){const d=this.dog;if(!d)return;d.state="sit";d.t=3;d.s.play("vh-di-"+(this.playerX<d.x?"l":"r"),!0);for(let i=0;i<4;i++){const h=this.add.text(d.x+j.Math.Between(-8,8),d.y-22,"♥",{fontFamily:"monospace",fontSize:"9px",color:"#ff7a9a"}).setOrigin(.5).setDepth(9500);this.tweens.add({targets:h,y:h.y-22-i*4,alpha:0,delay:i*120,duration:800,onComplete:()=>h.destroy()})}this.game.audioEngine?.sfx("sfx-dog-happy")}
__hit(d){const dx=d.x-this.playerX;Math.abs(dx)>3&&(this.facing={x:Math.sign(dx),y:0});this.__attack()}
__sparks(x,y,n=10,c=16759610){for(let i=0;i<n;i++){const p=this.add.rectangle(x,y,1.5,1.5,c).setBlendMode(j.BlendModes.ADD).setDepth(9400);this.tweens.add({targets:p,x:x+j.Math.Between(-18,18),y:y-j.Math.Between(4,26),alpha:0,duration:380+Math.random()*400,onComplete:()=>p.destroy()})}}
__steam(x,y){for(let i=0;i<6;i++){const p=this.add.image(x+j.Math.Between(-8,8),y,"light").setScale(.05).setTint(13421772).setAlpha(.35).setDepth(9400);this.tweens.add({targets:p,y:y-24-Math.random()*14,scale:.12,alpha:0,delay:i*90,duration:900,onComplete:()=>p.destroy()})}}
/* explorador e portal da caverna Dorf no canto inferior direito do mapa */
__caveExplorerInit(){
  const M=this.M;
  if(!M)return;
  // Limpar células de colisão entre a praça e o canto inferior direito para caminho livre até o portal e NPC
  if(Array.isArray(M.coll)){
    for(let gy=70;gy<=85;gy++){
      if(!M.coll[gy])continue;
      const chars=M.coll[gy].split("");
      for(let gx=88;gx<=118;gx++)if(gx<chars.length)chars[gx]="0";
      M.coll[gy]=chars.join("");
    }
  }
  // Remover pedras e árvores que obstruíam a visão ou o caminho no canto inferior direito
  for(const o of [...this.children.list]){
    if(o?.texture?.key!=="vh-props")continue;
    const fn=o.frame?.name;
    if(
      (fn==="rock-b"&&Math.abs(o.x-840)<10&&Math.abs(o.y-640)<10)||
      (fn==="tree-c"&&Math.abs(o.x-760)<10&&Math.abs(o.y-600)<10)||
      (fn==="tree-s5"&&Math.abs(o.x-810)<10&&Math.abs(o.y-700)<10)||
      (fn==="tree-s2"&&Math.abs(o.x-860)<10&&Math.abs(o.y-700)<10)||
      (fn==="bush-b"&&Math.abs(o.x-916)<10&&Math.abs(o.y-600)<10)
    ){
      o.destroy();
    }
  }

  const cpX=836,cpY=646,ADD=j.BlendModes.ADD;
  this.cavePortalPos=[cpX,cpY];

  // Portal padrão branco e brilhante (o mesmo redemoinho que a Guardiã abre)
  if(this.textures?.exists?.("hub-portal")&&this.anims?.exists){
    const A=this.anims;
    A.exists("cave-portal-w")||A.create({key:"cave-portal-w",frames:A.generateFrameNumbers("hub-portal",{start:0,end:8}),frameRate:11,repeat:-1});
    this.add.ellipse(cpX,cpY-1,34,9,0,.32).setDepth(cpY-.3);
    const cpo=this.add.sprite(cpX,cpY,"hub-portal",0).setOrigin(.5,1).setDepth(cpY-.1).setScale(1).setTint(0xf2f7ff);
    cpo.play("cave-portal-w");
    const cpo2=this.add.sprite(cpX,cpY,"hub-portal",0).setOrigin(.5,1).setDepth(cpY-.05).setScale(1).setTint(0xffffff).setBlendMode(ADD).setAlpha(.35);
    cpo2.play("cave-portal-w");
    this.tweens.add({targets:cpo2,alpha:.7,duration:1100,yoyo:!0,repeat:-1,ease:"Sine.easeInOut"});
  }
  this.__glow(cpX,cpY-34,.5,0xffffff,.32,1100);
}
__enterDorfCave(){
  if(this.__busy)return;
  this.__busy=!0;
  this.game.audioEngine?.stinger?.("portal")||this.game.audioEngine?.sfx?.("portal");
  const isCamp=!!this.fromForest,sl=isCamp?(this.retSlot||1):(this.game.registry.get("save:slot")||1);
  let rData=null,eData=null;
  if(isCamp){try{const cr=Dn(sl);if(cr?.ok)rData=cr.data}catch(e){}}
  else{try{if(typeof Nn==="function"){const er=Nn(sl);if(er?.ok)eData=er.data}}catch(e){}}
  const cam=this.cameras.main;
  let entered=!1;
  const doStart=()=>{
    if(entered)return;
    entered=!0;
    this.__busy=!1;
    this.scene.stop("HubUI");
    this.scene.start("Game",{
      isDorfCave:!0,
      originMode:isCamp?"campaign":"endless",
      endless:!1,
      depth:1,
      freshSeed:Date.now()+"_"+Math.floor(Math.random()*1e9),
      slot:sl,
      classId:this.classDef?.id||"WARRIOR",
      restore:rData,
      restoreEndless:eData
    });
  };
  try{cam.fadeEffect?.reset?.()}catch(e){}
  cam.fadeOut(350,0,0,0);
  cam.once("camerafadeoutcomplete",doStart);
  setTimeout(doStart,420);
}

/* ── ferreiro: permanece na bigorna trabalhando e conversando como peasant-1 permanente ── */
__smith(){const I=this.M.interior,A=I.smith.anvil;const s=this.smith={x:A[0],y:A[1]-20,state:"forge",t:3,talk:0,walking:!1};
s.f=this.add.sprite(A[0],A[1]+2,"ferreiro",0).setOrigin(.5,1).setScale(.2023).setDepth(A[1]).play("ferreiro-idle");
s.f.on("animationrepeat",()=>{if(this.area==="in"){this.__sparks(A[0]+4,A[1]-22,6);window.__advancedAudio?.playMetalClang?.("E5")}});this.__apzBrokk()}
/* ── Brokk, o aprendiz resgatado nas Cavernas Dorf, trabalha ao lado da fornalha ── */
__apzBrokk(){if(!this.fromForest)return;const st=window.__apzGet?.(this);if(!st||st.s!==3||!this.textures.exists("aprendiz"))return;const F=this.M.interior.spots.forge,x=F[0]+30,y=F[1]+20;const b=this.apzB={x,y,s:this.add.sprite(x,y,"aprendiz",50).setOrigin(.5,1).setScale(.49).setDepth(y).setFlipX(!0)};this.anims.exists("aprendiz-idle")&&b.s.play("aprendiz-idle");const L3=__L3,lines=[L3("Ainda sonho com aquele salão. Obrigado por descer até lá.","I still dream about that hall. Thank you for coming down.","Aún sueño con ese salón. Gracias por bajar hasta allí."),L3("As runas do martelo fui eu que gravei. O mestre só esquentou o ferro!","I carved the runes on the hammer. The master just heated the iron!","Las runas del martillo las grabé yo. ¡El maestro solo calentó el hierro!"),L3("Achei um veio azul tão puro lá embaixo… mas desta vez fico na forja.","I found such a pure blue vein down there… but this time I'm staying at the forge.","Encontré una veta azul tan pura allá abajo… pero esta vez me quedo en la forja.")];this.inters.push({area:"in",id:"brokk",x,y:y-6,r:26,label:"BROKK",desc:L3("Conversar","Chat","Conversar"),act:()=>{this.__apzN=((this.__apzN??-1)+1)%lines.length;this.anims.exists("aprendiz-talk")&&b.s.play("aprendiz-talk",!0);this.__say(x,y-40,lines[this.__apzN],3000,"#bcd4ff","male");this.time.delayedCall(3000,()=>b.s.active&&this.anims.exists("aprendiz-idle")&&b.s.play("aprendiz-idle",!0))}})}
/* ── O Aprendiz do Ferreiro: pedido, agradecimento e luto (estado por herói em dorf-caves.js) ── */
__apzSmith(){if(!this.fromForest)return!1;/* Modo Infinito não tem missões: o ferreiro não fala do Brokk */const g=window.__apzGet,st=g?g(this):null;if(!st)return!1;if(this.__apzTalking)return!0;const s=this.smith,L3=__L3;const seq=(lines,ex,then)=>{this.__apzTalking=!0;s.talk=1e9;s.f.play("ferreiro-talk",!0);this.__hubDlg(lines.map((t,k)=>({t,e:ex[k]||"talk"})),()=>{this.__apzTalking=!1;s.talk=.01;then?.()})};const shop=()=>{this.__forgeWeaponsShop(!0);this.__resumeSmith=!0};if(st.mourn){if(!this.__apzMournSeen){this.__apzMournSeen=!0;this.events.once("shutdown",()=>{const c=window.__apzGet(this);c.mourn=0;window.__apzSet(this,c)})}seq([L3("O Brokk… não volta mais. Eu nunca devia ter deixado ele descer sozinho.","Brokk… isn't coming back. I should never have let him go down alone.","Brokk… no va a volver. Nunca debí dejarlo bajar solo."),L3("Hoje a forja fica fria. Volte outro dia.","The forge stays cold today. Come back another day.","Hoy la forja se queda fría. Vuelve otro día.")],["sadness","sadness"]);return!0}if(!st.s){window.__apzSet(this,{...st,s:1});seq([L3("Antes de você comprar qualquer coisa… preciso de um favor.","Before you buy anything… I need a favor.","Antes de que compres nada… necesito un favor."),L3("Meu aprendiz, o Brokk, desceu às Cavernas Dorf atrás de um veio puro de cobalto e não voltou.","My apprentice, Brokk, went down into the Dorf Caves after a pure cobalt vein and never came back.","Mi aprendiz, Brokk, bajó a las Cavernas Dorf tras una veta pura de cobalto y no volvió."),L3("Se encontrar ele lá embaixo, traga de volta por um portal branco. Eu pago bem.","If you find him down there, bring him back through a white portal. I pay well.","Si lo encuentras allá abajo, tráelo de vuelta por un portal blanco. Pago bien.")],["calm","sadness","talk"],()=>{this.__apzBanner(L3("NOVA MISSÃO: O APRENDIZ DO FERREIRO","NEW QUEST: THE BLACKSMITH'S APPRENTICE","NUEVA MISIÓN: EL APRENDIZ DEL HERRERO"));shop()});return!0}if(st.s===3&&st.thanks){window.__apzSet(this,{...st,thanks:0});seq([L3("Brokk! Você trouxe ele vivo… obrigado, de verdade.","Brokk! You brought him back alive… thank you, truly.","¡Brokk! Lo trajiste con vida… gracias, de verdad."),L3("Forjamos juntos o Martelo Rúnico de Brokk; está na armaria. E daqui pra frente, conserto pela metade do preço.","Together we forged Brokk's Runic Hammer; it's in the armory. And from now on, repairs are half price.","Juntos forjamos el Martillo Rúnico de Brokk; está en la armería. Y de ahora en adelante, reparo a mitad de precio.")],["special","smile"],shop);return!0}return!1}
__apzBanner(msg){try{const cam=this.cameras.main,t=this.add.text(cam.width/2,90,msg,{fontFamily:"'Cinzel', Georgia, serif",fontSize:"12px",fontStyle:"bold",color:"#ffd27a",stroke:"#000",strokeThickness:4}).setOrigin(.5).setScrollFactor(0).setDepth(99999);this.tweens.add({targets:t,alpha:0,y:70,delay:3400,duration:900,onComplete:()=>t.destroy()})}catch(e){}}
__smithTick(dt){const s=this.smith;if(!s)return;const P=this.M.interior.smith;
if(s.talk>0){s.talk-=dt;if(s.talk<=0&&!this.panel){s.f.play("ferreiro-idle",!0)}return}
s.x=P.anvil[0];s.y=P.anvil[1]-20}
__smithTalk(){if(this.__apzSmith?.())return;if(this.__hubDlgO)return;const s=this.smith,L3=__L3;s.talk=1e9;s.f.play("ferreiro-talk",!0);
if(this.__alDisc()&&!this.__alDiscTold){this.__alDiscTold=!0;this.__hubDlg([{e:"smile",t:L3("A Alline me contou o que você fez pelos gatos. A próxima peça da armaria sai com trinta por cento de desconto.","Alline told me what you did for the cats. Your next piece from the armory comes with thirty percent off.","Alline me contó lo que hiciste por los gatos. Tu próxima pieza de la armería tiene treinta por ciento de descuento.")}],()=>{this.__forgeWeaponsShop();this.__resumeSmith=!0});return}
this.__hubDlg([{e:Math.random()<.5?"smile":"talk",t:[L3("Aço bom pede fogo paciente. Em que posso ajudar?","Good steel needs patient fire. How can I help?","El buen acero pide fuego paciente. ¿En qué te ayudo?"),L3("Traga fragmentos e eu deixo sua lâmina digna do Abismo.","Bring fragments and I'll make your blade worthy of the Abyss.","Trae fragmentos y haré tu hoja digna del Abismo.")][Math.floor(Math.random()*2)]}],()=>{this.__forgeWeaponsShop();this.__resumeSmith=!0})}
/* ── caixa de fala com retrato (Rafael, o ferreiro): avança com clique, Enter/Espaço/E/Z ou A do controle ── */
__hubDlg(lines,done){if(this.__hubDlgO){this.__hubDlgO.destroy();this.__hubDlgO=null}const L=(lines||[]).filter(l=>l&&l.t);if(!L.length){done?.();return}this.__busy=!0;const d=_/2,px=16,py=st-92,pw=_-32,ph=82,F="Georgia, 'Times New Roman', serif";const o=this.__hubDlgO=this.add.container(this.__ox,this.__oy).setDepth(9805).setScrollFactor(0).setScale(this.__us);const dim=this.add.rectangle(d,st/2,_*1.3,st*1.3,0,.25).setInteractive();o.add(dim);let bg;this.textures.exists("ui2-win")?(bg=this.add.image(px-4,py-4,"ui2-win").setOrigin(0).setDisplaySize(pw+8,ph+8)):(bg=this.add.graphics(),bg.fillStyle(1315091,.95).fillRoundedRect(px,py,pw,ph,8),bg.lineStyle(1,9053216,.9).strokeRoundedRect(px,py,pw,ph,8));o.add(bg);const gl=this.add.image(px+52,py-6,"light").setBlendMode(j.BlendModes.ADD).setScale(.55).setAlpha(.3).setTint(16766336);const por=this.add.image(px+8,py+ph-2,"__DEFAULT").setOrigin(0,1).setScale(.78);const nm=this.add.text(px+118,py+10,"",{fontFamily:F,fontStyle:"bold",fontSize:"12px",color:"#f2d9a0",stroke:"#120a08",strokeThickness:3});const tx=this.add.text(px+118,py+28,"",{fontFamily:F,fontSize:"11px",color:"#ece2cc",lineSpacing:3,wordWrap:{width:pw-134},stroke:"#0a0806",strokeThickness:2});const hint=this.add.text(px+pw-10,py+ph-8,"▼",{fontFamily:F,fontSize:"10px",color:"#c9a24a"}).setOrigin(1,1);o.add([gl,por,nm,tx,hint]);this.tweens.add({targets:hint,alpha:.25,duration:500,yoyo:!0,repeat:-1});let i=-1,full="",shown=0,ev=null,closed=!1,pv=!0;const SP={rafael:["RAFAEL","ferreiro"],alline:["ALLINE","alline"]};const show=()=>{i++;if(i>=L.length){end();return}const ln=L[i],sp=ln.name?[ln.name,ln.por||"__none"]:(SP[ln.who||"rafael"]||SP.rafael),k=sp[1]+"-p-"+(ln.e||"talk");nm.setText(sp[0]);this.textures.exists(k)?por.setTexture(k).setVisible(!0):por.setVisible(!1);full=ln.t;shown=0;tx.setText("");try{window.__dubHas?.(full)&&window.__dub?.(full)}catch(_){}ev?.remove?.();const e2=this.time.addEvent({delay:16,loop:!0,callback:()=>{if(closed||ev!==e2){e2.remove();return}shown=Math.min(full.length,shown+2);tx.setText(full.slice(0,shown));shown>=full.length&&(e2.remove(),ev=null)}});ev=e2};const next=()=>{if(closed)return;if(ev){ev.remove();ev=null;tx.setText(full);return}show()};const end=()=>{if(closed)return;closed=!0;try{window.__dubStop?.()}catch(_){}ev?.remove?.();this.input.off("pointerdown",tap);this.input.keyboard?.off("keydown",kh);this.events.off("update",pad);o.destroy();this.__hubDlgO=null;this.time.delayedCall(160,()=>{this.__busy=!1;done?.()})};const kh=e=>{["Enter"," ","e","E","z","Z"].includes(e.key)&&next()};const pad=()=>{let g=null;try{g=Array.from(navigator.getGamepads?.()??[]).find(q=>q&&q.connected)}catch(_){}const a=!!(g&&(g.buttons[0]?.pressed||g.buttons[1]?.pressed));a&&!pv&&next();pv=a};const tap=()=>next();this.input.on("pointerdown",tap);this.input.keyboard?.on("keydown",kh);this.events.on("update",pad);this.events.once("shutdown",()=>{closed=!0;this.input.off("pointerdown",tap);this.input.keyboard?.off("keydown",kh);this.events.off("update",pad);this.__hubDlgO=null});show()}
/* ── Alline (dos gatos) e os gatos dela: depois da missão moram no Refúgio — ela dentro da forja, eles pela vila ── */
__alDisc(){try{return!!window.__gtDiscKey&&localStorage.getItem(window.__gtDiscKey(this))==="1"}catch(_){return!1}}
__alPrice(p){return this.__alDisc()?Math.round(p*.7):p}
__allineInit(){this.alCats=[];if(!window.__gtDone?.(this))return;const L3=__L3;if(this.textures.exists("alline")){const x=1286,y=204,a=this.add.sprite(x,y,"alline",0).setOrigin(.5,1).setScale(.2473).setDepth(y);this.anims.exists("alline-idle")&&a.play("alline-idle");this.alline={s:a,x,y};const lines=[["Os gatos adoraram o Refúgio. O Carvão já dorme em cima da bigorna quando ela esfria.","The cats love the Refuge. Carvão already sleeps on the anvil once it cools down.","A los gatos les encanta el Refugio. Carvão ya duerme sobre el yunque cuando se enfría.","smile"],["O Rafael finge que é durão, mas é ele quem dá peixe escondido pros gatos.","Rafael pretends to be tough, but he's the one sneaking fish to the cats.","Rafael finge ser duro, pero es él quien les da pescado a escondidas a los gatos.","special"],["Cuida bem do Ollie lá fora. E volta inteiro, viu?","Take good care of Ollie out there. And come back in one piece, okay?","Cuida bien a Ollie allá afuera. Y vuelve entero, ¿sí?","talk"]];this.inters.push({area:"in",id:"alline",x,y:y-8,r:36,label:"ALLINE",desc:L3("Conversar","Chat","Conversar"),act:()=>{if(this.__hubDlgO)return;this.__alN=((this.__alN??-1)+1)%lines.length;const l=lines[this.__alN];a.setFlipX(this.playerX<x);this.anims.exists("alline-talk")&&a.play("alline-talk",!0);this.__hubDlg([{who:"alline",e:l[3],t:L3(l[0],l[1],l[2])}],()=>a.active&&this.anims.exists("alline-idle")&&a.play("alline-idle",!0))}})}for(const[tex,nm,hx,hy]of[["gato-a","MEL",480,470],["gato-d","CARVÃO",566,436]]){if(!this.textures.exists(tex))continue;const c={s:this.add.sprite(hx,hy,tex,0).setOrigin(.5,1).setScale(.22).setDepth(hy),x:hx,y:hy,hx,hy,t:1+Math.random()*3,tgt:null,tex};c.s.play(tex+"-idle");this.alCats.push(c);this.inters.push({area:"out",id:"cat-"+tex,x:0,y:0,r:22,dyn:()=>c,label:nm,desc:L3("Fazer carinho","Pet","Acariciar"),act:()=>{c.tgt=null;c.t=3;c.s.play(tex+"-idle",!0);this.__say(c.x,c.y-22,L3("Miau!","Meow!","¡Miau!"),1400,"#ffd27a");this.game.audioEngine?.sfx?.("sfx-dog-happy")}})}}
__allineTick(dt){for(const c of this.alCats||[]){c.t-=dt;if(c.tgt){const dx=c.tgt[0]-c.x,dy=c.tgt[1]-c.y,l=Math.hypot(dx,dy),sp=40*dt;if(l<=sp||c.t<-10){c.tgt=null;c.t=2+Math.random()*5;c.s.play(c.tex+"-idle",!0)}else{const nx=c.x+dx/l*sp,ny=c.y+dy/l*sp;if(this.__solidOut(nx,ny)){c.tgt=null;c.t=1.5;c.s.play(c.tex+"-idle",!0)}else{c.x=nx;c.y=ny;c.s.setFlipX(dx<0);c.s.anims.currentAnim?.key!==c.tex+"-walk"&&c.s.play(c.tex+"-walk",!0)}}}else if(c.t<=0){const a=Math.random()*Math.PI*2,r=30+Math.random()*90;c.tgt=[c.hx+Math.cos(a)*r,c.hy+Math.sin(a)*r*.6];c.t=0}c.s.setPosition(c.x,c.y).setDepth(c.y)}
if(this.alline&&this.__hubDlgO==null&&this.area==="in")this.alline.s.setFlipX(this.playerX<this.alline.x)}
/* ── curtidor: trabalha no varal, larga a faca, descansa e volta ── */
__hunter(){const p=this.M.spots.hunter;const h=this.hunter={s:this.add.sprite(p[0],p[1]+2,"vh-hunter-tans",0).setOrigin(.5,1).setDepth(p[1]).play("vh-ht"),state:"tans",t:6+Math.random()*4,talk:0}}
__hunterTick(dt){const h=this.hunter;if(!h)return;if(h.talk>0){if(h.state==="tans"&&!h.paused){h.paused=!0;h.s.anims.pause()}h.talk-=dt;h.talk<=0&&(h.paused=!1,h.s.anims.resume());return}h.t-=dt;if(h.t>0)return;
if(h.state==="tans"){h.state="leave";h.s.play("vh-hlv");h.s.once("animationcomplete",()=>{h.state="rest";h.t=2+Math.random()*2.5})}else if(h.state==="rest"){h.state="take";h.s.play("vh-htk");h.s.once("animationcomplete",()=>{h.state="tans";h.t=7+Math.random()*5;h.s.play("vh-ht")})}}
__girl(){/* a aprendiz do pacote de arte não faz parte do jogo: não aparece mais */}
/* ── cão: passeia pela praça, senta, olha o herói ── */
__dog(){const P=this.M.dog,p=P[0];this.dog={s:this.add.sprite(p[0],p[1],"vh-dog",24).setOrigin(.5,.85).setDepth(p[1]).play("vh-di-d"),x:p[0],y:p[1],state:"sit",t:2,tgt:null}}
__dogTick(dt){this.__allineTick?.(dt);const d=this.dog;if(!d)return;d.t-=dt;const near=this.area==="out"&&Math.hypot(this.playerX-d.x,this.playerY-d.y)<70;
if(d.state==="sit"){if(near){const f=Math.abs(this.playerX-d.x)>Math.abs(this.playerY-d.y)?this.playerX<d.x?"l":"r":this.playerY<d.y?"u":"d";d.s.anims.currentAnim?.key!=="vh-di-"+f&&d.s.play("vh-di-"+f,!0)}if(d.t<=0){const P=this.M.dog;d.tgt=Math.random()<.25&&this.area==="out"?[this.playerX+j.Math.Between(-30,30),this.playerY+j.Math.Between(10,26)]:P[Math.floor(Math.random()*P.length)];d.state="walk"}}
else{const dx=d.tgt[0]-d.x,dy=d.tgt[1]-d.y,l=Math.hypot(dx,dy),sp=46*dt;if(l<=sp||d.t<-12){d.state="sit";d.t=2.5+Math.random()*4;const f=Math.abs(dx)>Math.abs(dy)?dx<0?"l":"r":dy<0?"u":"d";d.s.play("vh-di-"+f,!0)}else{const nx=d.x+dx/l*sp,ny=d.y+dy/l*sp;if(this.__solidOut(nx,ny)){d.state="sit";d.t=1.5}else{d.x=nx;d.y=ny;const f=Math.abs(dx)>Math.abs(dy)?dx<0?"l":"r":dy<0?"u":"d";d.s.anims.currentAnim?.key!=="vh-dw-"+f&&d.s.play("vh-dw-"+f,!0)}}}d.s.setPosition(d.x,d.y).setDepth(d.y)}
__solidOut(x,y){const M=this.M,g=M.g,r=M.coll[Math.floor(y/g)];return!r||r[Math.floor(x/g)]!=="0"}
update(i,t){const e=Math.min(t/1e3,.05),inp=this.game.inputManager;if(!this.panel&&!this.__busy){let g=null;try{g=navigator.getGamepads?.()?.[0]||Array.from(navigator.getGamepads?.()??[]).find(p=>p&&p.connected)}catch(_){}const st=!!g&&!!g.buttons[9]?.pressed,sl=!!g&&!!g.buttons[8]?.pressed;st&&!this.__stPv&&this.__pzOpen();sl&&!this.__slPv&&!this.__hubDlgO&&this.__invHub?.();this.__stPv=st;this.__slPv=sl}else if(this.panel){this.__slPv=!0}else if(this.panel&&!this.__pz)this.__stPv=!0;if(this.__pz&&!this.panel)this.__pz=null;if(this.__hs&&!this.panel)this.__hs=null;this.__swingCd=(this.__swingCd||0)-e;this.__comboT=(this.__comboT||0)-e;
if(this.__resumeSmith&&!this.panel){this.__resumeSmith=!1;this.smith.talk=.01}
this.__combatTick(e);if(this.panel){this.__padPanel()}let vx=0,vy=0;this.__mr=0;if(!this.panel&&!this.__busy){inp?.update();const k=inp?.keyboardAxis()??{x:0,y:0},a0=inp?.axis()??{x:0,y:0},a=this.__joy?.on?this.__joy.ax:a0,m=Math.hypot(a.x,a.y)>Math.hypot(k.x,k.y)?a:k;/* p216.106: corrida no Refúgio com a regra da fase — teclado corre; analógico/toque anda com pouca inclinação e corre acima de ~60% */if(Math.hypot(m.x,m.y)>.15){const __M=Math.hypot(m.x,m.y);this.__mr=m===k?1:__M<.62?Math.max(.34,__M*.7):1;vx=m.x/__M*this.__mr;vy=m.y/__M*this.__mr;this.path=null;this.pending=null}
else if(this.path&&this.path.length){const[tx,ty]=this.path[0],dx=tx-this.playerX,dy=ty-this.playerY,d=Math.hypot(dx,dy);if(d<3){this.path.shift();if(!this.path.length){this.path=null;if(this.pending){const o=this.pending;this.pending=null;const tt=o.dyn?.(),ox=tt?tt.x:o.x,oy=tt?tt.y:o.y;Math.hypot(ox-this.playerX,oy-this.playerY)<o.r+20&&this.__do(o)}}}else{vx=dx/d;vy=dy/d;this.__mr=1}}
inp?.justDown("INTERACT")&&this.tryInteract();inp?.justDown("ATTACK")&&this.__attack();inp?.justDown("DASH")&&this.__dash();for(let k=0;k<4;k++)inp?.justDown("ABILITY_"+(k+1))&&this.__ability(k)}
const sp=(this.__mr>.6&&!(this.__dashT>0)?168:96)*(this.__form?.speed||1);if(this.__dashT>0){this.__dashT-=e;vx=this.__dashV.x*3.2;vy=this.__dashV.y*3.2}if(vx||vy){const nx=this.playerX+vx*sp*e,ny=this.playerY+vy*sp*e,px=this.playerX,py=this.playerY;const __pf=(this.__pfree||this.__free);__pf.call(this,nx,this.playerY)&&(this.playerX=nx);__pf.call(this,this.playerX,ny)&&(this.playerY=ny);if(this.path){Math.hypot(this.playerX-px,this.playerY-py)<sp*e*.2?(this.__stuck=(this.__stuck||0)+e):(this.__stuck=0);if(this.__stuck>.45){const o=this.pending;this.path=null;this.pending=null;this.__stuck=0;if(o){const tt=o.dyn?.(),ox=tt?tt.x:o.x,oy=tt?tt.y:o.y;Math.hypot(ox-this.playerX,oy-this.playerY)<o.r+20&&this.__do(o)}}}Math.abs(vx)>Math.abs(vy)?this.facing={x:Math.sign(vx),y:0}:this.facing={x:0,y:Math.sign(vy)}}
this.fakeBody.velocity.x=vx*sp;this.fakeBody.velocity.y=vy*sp;
/* porta da forja: entra andando para cima; sai andando para baixo */
const M=this.M,D=M.house.door;if(this.area==="out"){const nd=Math.abs(this.playerX-D[0])<14&&this.playerY<D[1]+3&&vy<-.3;nd&&!this.__busy&&this.__enter();const open=Math.hypot(this.playerX-D[0],this.playerY-D[1])<44||!!this.__portaNpc;if(open!==this.doorOpen){this.doorOpen=open;const f=(this.house.anims.currentFrame?.index??1)-1;this.house.play({key:open?"vh-house-o":"vh-house-c",startFrame:f%12})}}
else{const X=M.interior.door;Math.abs(this.playerX-X[0])<14&&this.playerY>X[1]-8&&vy>.3&&!this.__busy&&this.__leave()}
this.rig.container.setPosition(this.playerX,this.playerY).setDepth(this.playerY);this.rig.update(e,{x:this.playerX,y:this.playerY,facing:this.facing,body:this.fakeBody,dead:!1,invuln:0,moveRatio:this.__dashT>0?null:(this.fakeBody.velocity.x||this.fakeBody.velocity.y)?(this.__mr||1):0});
this.__smithTick(e);this.__hunterTick(e);this.__herbTick(e);this.__dogTick(e);this.__heroesTick(e);
/* dica e balão de interação */
const o=this.panel||this.__hubDlgO?null:this.nearestStation();if(o){const tt=o.dyn?.(),x=tt?tt.x:o.x,y=tt?tt.y:o.y,key=inp?.device==="touch"?__L3("toque","tap","toca"):inp?.label?.("INTERACT")||"[E]";this.prompt.setText(`${key} ${o.desc}`).setPosition(x,Math.max(y-(o.id==="door"?30:o.id==="portal"?92:o.id==="smith"?40:o.id==="herb"?60:46),this.cameras.main.worldView.y+this.cameras.main.worldView.height*.255)).setVisible(!0);this.hint.setText(`${o.label} — ${o.desc}`)}else{this.prompt.setVisible(!1);this.hint.setText(this.area==="in"?__L3("Converse com o ferreiro ou saia pela porta","Talk to the blacksmith or leave through the door","Habla con el herrero o sal por la puerta"):__L3("Ande pela vila e chegue perto de algo para interagir","Walk around the village and get close to something to interact","Camina por la aldea y acércate a algo para interactuar"))}
for(const l of this.labels){const d=Math.hypot(l.x-this.playerX,l.y-this.playerY);l.setAlpha(d<70?0:d<200?.95:.6)}}
/* ── combate de treino: ataque básico, 4 habilidades, esquiva e números de dano ── */
__abil(){return(this.classDef.abilities||[]).slice(0,4).map(id=>Ye[id]).filter(Boolean)}
__base(magic){const b=this.classDef.baseStats||{},up=this.meta?.upgrades?.MIGHT??0;return Math.max(1,(magic?(b.magicDamage||b.damage):b.damage)||1)+up}
__roll(mult,magic){const b=this.classDef.baseStats||{},crit=Math.random()*100<(b.critChance??5)+(this.meta?.upgrades?.PRECISION??0)*2,v=this.__base(magic)*(mult??1)*(.88+Math.random()*.24)*(crit?(b.critMult??1.6):1)*(this.__form?.dmg||1);return{v:Math.max(1,Math.round(v)),crit}}
__target(range=220){if(this.area!=="out")return null;let best=null,bd=range;for(const d of this.dummies||[]){const k=Math.hypot(d.x-this.playerX,d.y-14-this.playerY);k<bd&&(bd=k,best=d)}return best}
__aim(){const t=this.__target();if(t){const dx=t.x-this.playerX,dy=t.y-14-(this.playerY-10),l=Math.hypot(dx,dy)||1;Math.abs(dx)>Math.abs(dy)?this.facing={x:Math.sign(dx),y:0}:this.facing={x:0,y:Math.sign(dy)};return{x:dx/l,y:dy/l,t}}const f=this.facing||{x:0,y:1};return{x:f.x,y:f.y,t:null}}
__dmgText(x,y,r,col){const t=this.add.text(x+j.Math.Between(-7,7),y,r.crit?r.v+"!":String(r.v),{fontFamily:"'Courier New', monospace",fontSize:r.crit?"14px":"11px",fontStyle:"bold",color:r.crit?"#ffd24a":col||"#ffffff",stroke:"#1a120c",strokeThickness:3}).setOrigin(.5).setScale(.75).setDepth(9500);this.tweens.add({targets:t,y:y-22,alpha:0,duration:800,ease:"Cubic.easeOut",onComplete:()=>t.destroy()})}
__hitDummy(d,r,col){if(!d?.active)return;this.game.audioEngine?.sfx(r.crit?"sfx-heavy-smash":"sfx-hit");this.tweens.killTweensOf(d);d.angle=0;this.tweens.add({targets:d,angle:{from:Math.sign(d.x-this.playerX||1)*14,to:0},duration:420,ease:"Elastic.easeOut"});d.setTint(16764108);this.time.delayedCall(90,()=>d.active&&d.clearTint());this.__dmgText(d.x,d.y-46,r,col);
for(let i=0;i<5;i++){const p=this.add.rectangle(d.x,d.y-24,2,2,13608024).setDepth(d.y+1);this.tweens.add({targets:p,x:p.x+j.Math.Between(-16,16),y:p.y+j.Math.Between(-10,14),alpha:0,duration:420,onComplete:()=>p.destroy()})}
this.__total=(this.__total||0)+r.v;this.__combo=(this.__comboT>0?(this.__combo||0):0)+1;this.__comboT=1.8;this.__comboTxt&&this.__comboTxt.setText(this.__combo>1?`${this.__combo}× COMBO  ·  ${__L3("dano total","total damage","daño total")} ${this.__total}`:"").setAlpha(1);this.__combo===10&&this.__say(d.x,d.y-60,__L3("Combo de 10! O boneco pede arrego.","10-hit combo! The dummy begs for mercy.","¡Combo de 10! El muñeco pide clemencia."),2200,"#ffd24a")}
__area2(x,y,rad,mult,magic,col){let n=0;for(const d of this.dummies||[])if(this.area==="out"&&Math.hypot(d.x-x,d.y-14-y)<rad+8){this.__hitDummy(d,this.__roll(mult,magic),col);n++}return n}
__ring(x,y,rad,c,dur=380){const g=this.add.graphics().setDepth(y+2).setBlendMode(j.BlendModes.ADD);g.lineStyle(2,c,.85).strokeCircle(x,y,rad*.3);g.fillStyle(c,.18).fillCircle(x,y,rad*.3);g.x=x;g.y=y;g.setPosition(0,0);this.tweens.addCounter({from:.3,to:1,duration:dur,onUpdate:tw=>{const v=tw.getValue();g.clear();g.lineStyle(2,c,.85*(1.2-v)).strokeCircle(x,y,rad*v);g.fillStyle(c,.16*(1.2-v)).fillCircle(x,y,rad*v)},onComplete:()=>g.destroy()});this.__glowOnce(x,y,rad/120,c)}
__glowOnce(x,y,s,c){const o=this.add.image(x,y,"light").setScale(s).setBlendMode(j.BlendModes.ADD).setTint(c).setAlpha(.6).setDepth(9002);this.tweens.add({targets:o,alpha:0,scale:s*1.4,duration:420,onComplete:()=>o.destroy()})}
__shoot(dx,dy,pr,mult,magic,opt={}){const tex=pr?.texture&&this.textures.exists(pr.texture)?pr.texture:"light",x0=this.playerX+dx*10,y0=this.playerY-12+dy*6,sp=(pr?.speed??380),max=(pr?.maxDist??260),col=pr?.tint??16777215;
const o=this.add.image(x0,y0,tex).setDepth(this.playerY+3).setRotation(Math.atan2(dy,dx));tex==="light"?o.setScale(.08).setBlendMode(j.BlendModes.ADD).setTint(col):pr?.tint&&o.setTint(col);pr?.light&&this.__glowOnce(x0,y0,.15,col);
let dist=0,pierce=opt.pierce??pr?.pierce??0;const hit=new Set,step=()=>{if(!o.active)return;const d=sp*.016;o.x+=dx*d;o.y+=dy*d;dist+=d;
for(const dm of this.dummies||[]){if(hit.has(dm)||this.area!=="out")continue;if(Math.abs(dm.x-o.x)<10&&o.y>dm.y-40&&o.y<dm.y-4){hit.add(dm);const ex=pr?.explosion?.radius;if(ex){this.__ring(o.x,o.y,ex,col);this.__area2(o.x,o.y,ex,mult,magic)}else this.__hitDummy(dm,this.__roll(mult,magic));if(pierce--<=0){o.destroy();return}}}
if(dist>=max||this.__solid(o.x,o.y+10)&&dist>20){pr?.explosion?.radius&&(this.__ring(o.x,o.y,pr.explosion.radius,col),this.__area2(o.x,o.y,pr.explosion.radius,mult,magic));o.destroy();return}this.time.delayedCall(16,step)};step()}
__attack(){if(this.panel||this.__busy||this.__atkCd>0)return;const C=this.classDef,ranged=C.attackType==="projectile",a=this.__aim();this.__atkCd=ranged?.38:.34;try{this.rig.playAttack()}catch(e){}
if(ranged){this.game.audioEngine?.sfx(C.basicProjectile?.damageType==="magical"?"sfx-weapon-staff":"sfx-weapon-bow");const bp=C.basicProjectile||{};this.time.delayedCall(90,()=>this.__shoot(a.x,a.y,bp,1,bp.damageType==="magical"))}
else{this.game.audioEngine?.sfx("sfx-sword-swing");this.time.delayedCall(110,()=>{const fx=this.playerX+a.x*18,fy=this.playerY-10+a.y*14;this.__sparks(fx,fy,4,16777215);for(const d of this.dummies||[])this.area==="out"&&Math.hypot(d.x-fx,d.y-16-fy)<30&&this.__hitDummy(d,this.__roll(1,!1))})}}
__dash(){if(this.panel||this.__busy||this.__dashCd>0)return;const f=this.facing||{x:0,y:1};this.__dashCd=.75;this.__dashT=.16;this.__dashV={x:f.x,y:f.y};this.game.audioEngine?.sfx("sfx-dash");try{this.rig.spawnAfterimage?.()}catch(e){}for(let i=0;i<6;i++){const p=this.add.rectangle(this.playerX+j.Math.Between(-6,6),this.playerY-2,2,2,13421772).setAlpha(.7).setDepth(this.playerY-1);this.tweens.add({targets:p,y:p.y-6,alpha:0,duration:320,onComplete:()=>p.destroy()})}}
__ability(k){if(this.panel||this.__busy)return;const A=this.__abil()[k];if(!A)return;this.__cd=this.__cd||[];if((this.__cd[k]||0)>0){this.game.audioEngine?.sfx("sfx-ui-error");return}
this.__cd[k]=Math.max(1.2,(A.cooldown??4)*.5);this.__cdMax=this.__cdMax||[];this.__cdMax[k]=this.__cd[k];const magic=A.damageType==="magical",col=A.tint??A.projectile?.tint??(magic?9089279:16765514),a=this.__aim(),t=a.t,px=this.playerX,py=this.playerY-12,mult=A.damageMult??1;
A.sound&&this.game.audioEngine?.sfx(A.sound);const nm=this.add.text(this.playerX,this.playerY-48,(St?St(`ab.${A.id}`,A.name):A.name).toUpperCase(),{fontFamily:"'Courier New', monospace",fontSize:"9px",fontStyle:"bold",color:"#"+col.toString(16).padStart(6,"0"),stroke:"#120c08",strokeThickness:3}).setOrigin(.5).setScale(.7).setDepth(9500);this.tweens.add({targets:nm,y:nm.y-14,alpha:0,delay:500,duration:600,onComplete:()=>nm.destroy()});
const ty=A.type;try{magic?this.rig.playCast(col,280):this.rig.playAttack()}catch(e){}
if(ty==="projectile"||ty==="beam"||ty==="orb")this.time.delayedCall(100,()=>this.__shoot(a.x,a.y,A.projectile||{tint:col,speed:420,maxDist:260},mult,magic,{pierce:ty==="beam"?5:void 0}));
else if(ty==="multi-projectile"){const n=A.count??3,sp=A.spread??.25,ang=Math.atan2(a.y,a.x);for(let i=0;i<n;i++){const an=ang+(i-(n-1)/2)*sp;this.time.delayedCall(100,()=>this.__shoot(Math.cos(an),Math.sin(an),A.projectile||{tint:col},mult,magic))}}
else if(ty==="aoe-self"||ty==="repulse"||ty==="smoke"||ty==="aoe-status"){const r=A.radius??64;this.__ring(px,py+8,r,col);this.__area2(px,py+8,r,mult,magic,"#"+col.toString(16).padStart(6,"0"))}
else if(ty==="aoe-point"||ty==="telegraph-aoe"||ty==="corpse-explosion"){const r=A.radius??52,x=t?t.x:px+a.x*80,y=t?t.y-14:py+a.y*60,dl=ty==="telegraph-aoe"?520:160;const w=this.add.graphics().setDepth(y);w.lineStyle(1.5,col,.7).strokeCircle(x,y,r);this.time.delayedCall(dl,()=>{w.destroy();this.__ring(x,y,r,col);this.__area2(x,y,r,mult,magic,"#"+col.toString(16).padStart(6,"0"))})}
else if(ty==="melee-heavy"||ty==="backstab"||ty==="shadow-strike"||ty==="execute"||ty==="blink"||ty==="dash"||ty==="mark"){if(t&&(ty!=="melee-heavy"||Math.hypot(t.x-px,t.y-py)<120)){const bx=t.x-Math.sign(t.x-this.playerX||1)*16,by=t.y+2;if(this.__free(bx,by)){this.__sparks(this.playerX,this.playerY-12,8,col);this.playerX=bx;this.playerY=by}}else if(ty==="dash"||ty==="blink"){this.__dashT=.2;this.__dashV={x:a.x,y:a.y}}this.time.delayedCall(120,()=>{const x=this.playerX+a.x*16,y=this.playerY-12;this.__ring(x,y,30,col,260);this.__area2(x,y,32,ty==="execute"||ty==="backstab"?mult*1.3:mult,magic,"#"+col.toString(16).padStart(6,"0"))})}
else if(ty==="summon"||ty==="multi-summon"||ty==="eagle"){const n=ty==="multi-summon"?3:2;for(let i=0;i<n;i++){const o=this.add.image(px+j.Math.Between(-14,14),py-10,"light").setScale(.12).setBlendMode(j.BlendModes.ADD).setTint(col).setDepth(9003);const tgt=this.__target(260);this.tweens.add({targets:o,x:tgt?tgt.x:px+a.x*90,y:tgt?tgt.y-20:py+a.y*70,duration:420+i*140,ease:"Cubic.easeIn",onComplete:()=>{o.destroy();tgt&&this.__hitDummy(tgt,this.__roll(mult*.6,magic),"#"+col.toString(16).padStart(6,"0"))}})}}
else if(ty==="shapeshift"){const d=Math.min(A.duration??5,6);this.__form={speed:A.speedMult??1,dmg:A.damageMult??1,t:d};try{A.form&&this.rig.setSkin?.({sheet:`mk4b-${this.classDef.id.toLowerCase()}-${A.form}`})}catch(e){}this.__ring(px,py+8,40,col,500)}
else{this.__ring(px,py+8,36,col,500);try{this.rig.setTintAll?.(col);this.time.delayedCall(600,()=>this.rig.clearTintAll?.())}catch(e){}}}
__combatTick(e){this.__atkCd=(this.__atkCd||0)-e;this.__dashCd=(this.__dashCd||0)-e;if(this.__cd)for(let k=0;k<4;k++)this.__cd[k]=Math.max(0,(this.__cd[k]||0)-e);
if(this.__form){this.__form.t-=e;if(this.__form.t<=0){this.__form=null;try{this.rig.setSkin?.({sheet:`mk4b-${this.classDef.id.toLowerCase()}`})}catch(err){}}}
if(this.__comboT<=0&&this.__comboTxt?.alpha>0){this.__comboTxt.setAlpha(Math.max(0,this.__comboTxt.alpha-e*1.5));this.__comboTxt.alpha<=0&&(this.__total=0)}
for(const b of this.__abBtns||[]){const c=this.__cd?.[b.k]||0,m=this.__cdMax?.[b.k]||1;b.cover.setScale(1,c>0?c/m:0);b.txt.setText(c>0?Math.ceil(c):"")}if(this.__dashBtn){const c=Math.max(0,this.__dashCd||0);this.__dashBtn.cover.setScale(1,c>0?c/.75:0)}const ui=this.scene.get("HubUI"),touch=!!ui?.touchOn?.();this.__bar&&this.__bar.setVisible(!touch&&!this.panel)}
__combatHud(){const A=this.__abil(),sz=26,gap=5,keys=["1","2","3","4"];this.__abBtns=[];const bar=this.__bar=this.add.container(0,0);this.hud.add(bar);
this.__comboTxt=this.add.text(_-14,52,"",{...Le,fontSize:"10px",color:"#ffd24a",stroke:"#120c08",strokeThickness:3}).setOrigin(1,0);this.hud.add(this.__comboTxt);
const items=[...A.map((d,k)=>({k,icon:d.icon,key:keys[k],fn:()=>this.__ability(k)})),{icon:"icon-touch-attack",lab:"⚔",key:"ESP",fn:()=>this.__attack()},{icon:"icon-touch-dash",lab:"»",key:"SHF",fn:()=>this.__dash()},{lab:"!",key:"E",fn:()=>this.tryInteract()}];
const W0=items.length*sz+(items.length-1)*gap+10,x0=_/2-W0/2,y=st-24,bg=this.add.graphics();bg.fillStyle(657411,.78).fillRoundedRect(x0-4,y-sz/2-5,W0+8,sz+16,6);bg.lineStyle(1,9136704,.7).strokeRoundedRect(x0-4,y-sz/2-5,W0+8,sz+16,6);bar.add(bg);
items.forEach((it,i)=>{const x=x0+5+sz/2+i*(sz+gap)+(i>=A.length?6:0),g=this.add.graphics();g.fillStyle(1316368,.95).fillRoundedRect(x-sz/2,y-sz/2,sz,sz,4);g.lineStyle(1.5,i<A.length?13216842:8355711,.95).strokeRoundedRect(x-sz/2,y-sz/2,sz,sz,4);bar.add(g);
if(it.icon&&this.textures.exists(it.icon)){const im=this.add.image(x,y,it.icon);im.setScale((sz-6)/Math.max(im.width,im.height));bar.add(im)}else bar.add(this.add.text(x,y,it.lab??"",{...Le,fontSize:"11px",color:"#e8dcc0"}).setOrigin(.5));
const cover=this.add.rectangle(x,y+sz/2-1,sz-2,sz-2,0,.62).setOrigin(.5,1).setScale(1,0);bar.add(cover);const txt=this.add.text(x,y,"",{...Le,fontSize:"10px",color:"#ffffff",stroke:"#000",strokeThickness:2}).setOrigin(.5);bar.add(txt);
bar.add(this.add.text(x,y+sz/2+5,it.key,{...Le,fontSize:"7px",color:"#ffd24a",stroke:"#000",strokeThickness:2}).setOrigin(.5));
const z=this.add.zone(x,y,sz+gap,sz+12).setInteractive({useHandCursor:!0});z.on("pointerdown",(p,lx,ly,ev)=>{ev?.stopPropagation?.();this.__uiTap=!0;it.fn()});bar.add(z);it.k!=null&&this.__abBtns.push({k:it.k,cover,txt});it.key==="SHF"&&(this.__dashBtn={cover,txt})})}
/* ── joystick na tela (toque) ── */
__joyInit(){this.__joy={on:!1,ax:{x:0,y:0},id:null};const g=this.__joyG=this.add.graphics();this.hud.add(g);g.setVisible(!1);
this.input.on("pointermove",p=>{const J=this.__joy;if(!J.on||p.id!==J.id)return;const z=this.cameras.main.zoom,sx=p.x/z/this.__us*1,sy=p.y/z/this.__us*1;const u=this.__scr(p),dx=u.x-J.cx,dy=u.y-J.cy,l=Math.hypot(dx,dy),m=Math.min(l,28);J.ax=l>3?{x:dx/l*m/28,y:dy/l*m/28}:{x:0,y:0};this.__joyDraw(J.cx+(l?dx/l*m:0),J.cy+(l?dy/l*m:0))});
const up=p=>{const J=this.__joy;if(J.on&&p.id===J.id){J.on=!1;J.ax={x:0,y:0};this.__joyG.setVisible(!1)}};this.input.on("pointerup",up);this.input.on("pointerupoutside",up)}
__scr(p){const c=this.cameras.main;return{x:p.x*_/c.width,y:p.y*st/c.height}}
__joyStart(p){return!1;const touch=p.wasTouch||this.game.inputManager?.device==="touch";if(!touch)return!1;const u=this.__scr(p);if(!(u.x<_*.38&&u.y>st*.42))return!1;const J=this.__joy;J.on=!0;J.id=p.id;J.cx=u.x;J.cy=u.y;J.ax={x:0,y:0};this.path=null;this.pending=null;this.__joyDraw(u.x,u.y);this.__joyG.setVisible(!0);return!0}
__joyDraw(kx,ky){const g=this.__joyG,J=this.__joy;g.clear();g.fillStyle(0,.28).fillCircle(J.cx,J.cy,30);g.lineStyle(1.5,13216842,.6).strokeCircle(J.cx,J.cy,30);g.fillStyle(13216842,.55).fillCircle(kx,ky,11)}
/* ── os outros heróis passeiam pelo Refúgio ── */
__heroesInit(){const L3=__L3,me=pe[this.game.registry.get("hub:classId")]?this.game.registry.get("hub:classId"):"WARRIOR";let slot=this.fromForest?this.retSlot:(this.game.registry.get("save:slot")??1),done=[];try{done=JSON.parse(localStorage.getItem("depthgate:portals:slot_"+slot)||"[]")}catch(e){}let fin=!1;try{const d=Dn(slot);fin=!!(d.ok&&(d.data.campaign?.completed||d.data.campaign?.levelId==="castle"))}catch(e){}
const H={WARRIOR:["castle",[404,330],L3("Sou Draven, descendente do Rei de Valdrak. Um dia volto ao castelo dos meus ancestrais — e fecho as portas que ele abriu.","I'm Draven, a descendant of the King of Valdrak. One day I'll return to my ancestors' castle — and shut the gates he opened.","Soy Draven, descendiente del Rey de Valdrak. Algún día volveré al castillo de mis antepasados y cerraré las puertas que él abrió."),L3("Você entrou no Castelo de Valdrak… viu o trono? Obrigado por levar um pouco de luz para a minha casa.","You entered Valdrak Castle… did you see the throne? Thank you for bringing some light into my home.","Entraste en el Castillo de Valdrak… ¿viste el trono? Gracias por llevar algo de luz a mi hogar.")],
BERSERKER:["vulcao",[588,462],L3("Akihiro, de Sakurajima, irmão mais velho de Hayato. Minha katana foi temperada na cinza do vulcão da minha terra.","Akihiro, of Sakurajima, Hayato's elder brother. My katana was tempered in the ash of my homeland's volcano.","Akihiro, de Sakurajima, hermano mayor de Hayato. Mi katana fue templada en la ceniza del volcán de mi tierra."),L3("Você cruzou o Vulcão de Cinzas. Agora entende por que meu clã jurou guardar aquelas forjas.","You crossed the Ash Volcano. Now you understand why my clan swore to guard those forges.","Cruzaste el Volcán de Cenizas. Ahora entiendes por qué mi clan juró guardar esas forjas.")],
ARCHER:["vulcao",[306,612],L3("Hayato, irmão de Akihiro. Treinei o arco no alto de Sakurajima, contra o vento de cinzas. Aqui o ar é calmo demais.","Hayato, Akihiro's brother. I trained the bow atop Sakurajima, against the ash wind. The air here is too calm.","Hayato, hermano de Akihiro. Entrené el arco en lo alto de Sakurajima, contra el viento de ceniza. Aquí el aire es demasiado tranquilo."),L3("Você enfrentou o Dragão Pálido? Minhas flechas ainda tremem só de lembrar daquela cratera.","You faced the Pale Dragon? My arrows still tremble just remembering that crater.","¿Enfrentaste al Dragón Pálido? Mis flechas aún tiemblan al recordar ese cráter.")],
ROGUE:["rio",[300,470],L3("Seris. Cresci entre contrabandistas nas Ilhas — e conheço o preço de cada segredo.","Seris. I grew up among smugglers on the Isles — and I know the price of every secret.","Seris. Crecí entre contrabandistas en las Islas — y conozco el precio de cada secreto."),L3("Você passou pelas Ilhas. Viu os barcos sem bandeira? É dinheiro da Ordem do Limiar.","You went through the Isles. Saw the flagless boats? That's Order of the Threshold money.","Pasaste por las Islas. ¿Viste los barcos sin bandera? Es dinero de la Orden del Umbral.")],
MAGE:["temple",[694,322],L3("Arthelia, da Academia de Dal-Vor, nas dunas de Ra-Khem. Os espelhos do templo me ensinaram a ler a luz.","Arthelia, of the Dal-Vor Academy, in the dunes of Ra-Khem. The temple mirrors taught me to read the light.","Arthelia, de la Academia de Dal-Vor, en las dunas de Ra-Khem. Los espejos del templo me enseñaron a leer la luz."),L3("Você esteve no Deserto Esquecido. O templo não era santuário… era uma cela. E você a abriu.","You were in the Forgotten Desert. The temple was no sanctuary… it was a cell. And you opened it.","Estuviste en el Desierto Olvidado. El templo no era un santuario… era una celda. Y la abriste.")],
DRUID:["ruins",[772,306],L3("Tharion, da Boêmia. As pedras das Ruínas têm os símbolos que meus ancestrais boios gravavam em Závist; ainda ouço as raízes debaixo do mármore.","Tharion, of Bohemia. The stones of the Ruins bear the signs my Boii ancestors carved at Závist; I still hear the roots beneath the marble.","Tharion, de Bohemia. Las piedras de las Ruinas tienen los signos que mis antepasados boyos tallaban en Závist; aún oigo las raíces bajo el mármol."),L3("Você pisou nas Ruínas Antigas. As raízes ficaram calmas desde então. Obrigado.","You walked the Ancient Ruins. The roots have been calm ever since. Thank you.","Pisaste las Ruinas Antiguas. Las raíces están tranquilas desde entonces. Gracias.")],
SHAMAN:["bosque",[262,352],L3("Araí, do Rio Negro. A mata dos meus avós está doente, e eu vou curá-la nem que leve a vida inteira.","Araí, of the Rio Negro. My grandparents' forest is sick, and I'll heal it even if it takes a lifetime.","Araí, del río Negro. El bosque de mis abuelos está enfermo, y lo curaré aunque me lleve toda la vida."),L3("Você libertou o Anhangá. Os espíritos do Bosque falam o seu nome com carinho agora.","You freed the Anhangá. The spirits of the Grove speak your name kindly now.","Liberaste al Anhangá. Los espíritus del Bosque dicen tu nombre con cariño ahora.")],
NECROMANCER:["morta",[452,620],L3("Valthor, da Floresta de Białowieża. Os mortos me contam segredos que os vivos preferiram esquecer.","Valthor, of the Białowieża Forest. The dead tell me secrets the living chose to forget.","Valthor, del bosque de Białowieża. Los muertos me cuentan secretos que los vivos prefirieron olvidar."),L3("Você atravessou a Floresta Morta. Os sussurros diminuíram… por enquanto.","You crossed the Dead Forest. The whispers have quieted… for now.","Cruzaste el Bosque Muerto. Los susurros se calmaron… por ahora.")],
HUNTER:["glacial",[822,522],L3("Kael, do Yukon, nas terras geladas do norte. Meu lobo sente falta da neve.","Kael, of the Yukon, in the frozen north. My wolf misses the snow.","Kael, del Yukón, en las tierras heladas del norte. Mi lobo extraña la nieve."),L3("Você derrubou o Golem de Gelo. Os lobos do norte voltaram a uivar — eu ouvi daqui.","You toppled the Ice Golem. The northern wolves howl again — I heard it from here.","Derribaste al Gólem de Hielo. Los lobos del norte volvieron a aullar — lo oí desde aquí.")]};
this.heroes=[];for(const id of fe){if(id===me||!H[id]||!pe[id])continue;const[home,pos,about,after]=H[id];let[x,y]=pos;for(let r=0;r<40&&!this.__free(x,y);r+=4){x+=r%8?4:-4;y+=2}
const rig=new Qe(this,pe[id],{x,y,scale:.6,isPreview:!0});rig.container.setDepth(y);const name=(__HN[id]??W(`class.${id}`)).toUpperCase(),col=__clsCol?.[id]??"#e8c873";const lb=this.add.text(x,y-13,name,{...Le,fontSize:"8px",color:col,stroke:"#120c08",strokeThickness:3}).setOrigin(.5,1).setScale(.62).setDepth(9100);this.labels.push(lb);
const visited=home==="castle"?fin:done.includes(home);const h={id,x,y,rig,face:{x:0,y:1},about,after,visited,n:0,body:{velocity:{x:0,y:0}}};this.heroes.push(h);
this.inters.push({area:"out",id:"hero-"+id,x,y,ay:y+14,r:30,label:name,desc:L3("Conversar","Talk","Hablar"),act:()=>this.__heroTalk(h)})}}
__heroTalk(h){const L3=__L3,first=h.n++%2===0,t=h.visited?(first?h.after:h.about):h.about;h.face={x:Math.sign(this.playerX-h.x)||1,y:0};this.__say(h.x,h.y-40,`${(__HN[h.id]??h.id).toUpperCase()}: ${t}`,3600,h.visited&&first?"#b8f0a0":"#fff3c4",/ROGUE|MAGE|SHAMAN/.test(h.id)?"female":"male")}
__heroesTick(e){for(const h of this.heroes||[]){if(!h.anda&&(this.area==="out"||h.y<700&&h.x>1100)&&Math.hypot(this.playerX-h.x,this.playerY-h.y)<60){const dx=this.playerX-h.x,dy=this.playerY-h.y;h.face=Math.abs(dx)>Math.abs(dy)?{x:Math.sign(dx),y:0}:{x:0,y:Math.sign(dy)}}h.rig.update(e,{x:h.x,y:h.y,facing:h.face,body:h.body,dead:!1,invuln:0})}}
/* ── Herborista: cabana, canteiro, estante e o caldeirão; loja de poções sem limite ── */
__herbInit(){const B=this.M.herb;if(!B||!this.textures.exists("vh-herb-hut"))return;const ADD=j.BlendModes.ADD;
this.add.image(B.hut[0],B.hut[1],"vh-herb-hut").setOrigin(.5,1).setDepth(B.hut[1]);this.add.image(B.bed[0],B.bed[1],"vh-herb-bed").setOrigin(.5,1).setDepth(B.bed[1]);this.add.image(B.shelf[0],B.shelf[1],"vh-herb-shelf").setOrigin(.5,1).setDepth(B.shelf[1]);
this.add.sprite(B.boiler[0],B.boiler[1],"vh-herb-caul",0).setOrigin(.5,1).setDepth(B.boiler[1]+1).play("vh-herb-c");const s=this.add.sprite(B.boiler[0]-14,B.boiler[1]+2,"elf-1",0).setOrigin(.5,1).setScale(.44).setDepth(B.boiler[1]).play("elf-1-idle");this.herb={s,x:B.boiler[0],y:B.boiler[1],hi:!1,bt:0,on:!0};
this.__glow(B.boiler[0],B.boiler[1]-20,.32,9101402,.32,900);this.__glow(B.hut[0]+14,B.hut[1]-24,.22,16764006,.18,1300)}
__herbTick(e){const h=this.herb;if(!h||this.area!=="out")return;const top=27;h.bt-=e;if(h.bt<=0){h.bt=.28+Math.random()*.3;const b=this.add.circle(h.x+j.Math.Between(-7,7),h.y-top,j.Math.Between(1,2),j.Math.RND.pick([9101402,11206570,7522632])).setDepth(h.y+1).setAlpha(.9);this.tweens.add({targets:b,y:b.y-14-Math.random()*12,x:b.x+j.Math.Between(-4,4),alpha:0,duration:900+Math.random()*500,onComplete:()=>b.destroy()})}
if(!h.hi&&!this.panel&&Math.hypot(this.playerX-h.x,this.playerY-h.y)<84){h.hi=!0;h.s&&h.s.play("elf-1-talk",!0);this.time.delayedCall(2800,()=>h.s&&h.s.play("elf-1-idle",!0));this.__say(h.x,h.y-38,__L3("Psst! Poções fresquinhas, direto do caldeirão!","Psst! Fresh potions, straight from the cauldron!","¡Psst! ¡Pociones frescas, recién salidas del caldero!"),2800,"#c8f0b0","female")}}
__hbPrice(k){return this.fromForest?{c:20,p:55,v:80,d:70,a:90}[k]:{c:4,p:9,v:14,d:12,a:15}[k]}
__hbStore(){if(!this.fromForest){const H=__hbELoad();return{h:H,money:Xe().fragments||0,run:0,max:0,end:!0,addRun:()=>{},pay:n=>{const m=Xe();if((m.fragments||0)<n)return!1;m.fragments-=n;tr(m);this.meta=m;this.fragText?.setText?.(`◆ ${m.fragments}`);__hbESave(H);return!0}}}const c=__cData(this);if(!c)return null;c.d.campaign??={};const ref=c.d.campaign.refuge??={upgrades:{}};ref.herb=Object.assign({c:0,p:0,v:0,d:0,a:0,s:"p"},ref.herb||{});const pl=c.d.player??={};return{h:ref.herb,money:pl.gold??0,run:pl.potions??0,max:5+(ref.upgrades?.SATCHEL??0),addRun:n=>{pl.potions=(pl.potions??0)+n},pay:n=>{c.d.player.gold=(c.d.player.gold??0)-n;try{localStorage.setItem(Wt("campaign",c.sl),JSON.stringify(c.d))}catch(e){return!1}this.game.registry.set("campaign:refuge",ref);return!0}}}
__herbShop(){if(this.panel||this.__busy)return;const L3=__L3,h=this.herb,t=[L3("Ervas frescas e um pouco de magia. Do que você precisa?","Fresh herbs and a little magic. What do you need?","Hierbas frescas y un poco de magia. ¿Qué necesitas?"),L3("Plantei essas flores em terra do Abismo. Curam melhor assim.","I planted these flowers in Abyss soil. They heal better that way.","Planté estas flores en tierra del Abismo. Curan mejor así."),L3("A dourada protege, mas não dura. Use na hora certa.","The golden one protects, but it doesn't last. Use it at the right moment.","La dorada protege, pero no dura. Úsala en el momento justo."),L3("A laranja acende a fúria; a azul devolve a magia na hora.","The orange one kindles fury; the blue one brings your magic right back.","La naranja enciende la furia; la azul devuelve la magia al instante.")];this.__hbN=(this.__hbN??-1)+1;h&&h.s&&h.s.play("elf-1-talk",!0);this.time.delayedCall(3200,()=>h&&h.s&&h.s.play("elf-1-idle",!0));h&&this.__say(h.x,h.y-38,t[this.__hbN%t.length],3200,"#c8f0b0","female");this.time.delayedCall(200,()=>this.__hsOpen())}
__hsOpen(){if(this.panel)return;const END=!this.fromForest;const L3=__L3,d=_/2,Y=6,HH=348,o=this.add.container(this.__ox,this.__oy).setDepth(9800).setScrollFactor(0).setScale(this.__us),bg=this.add.rectangle(d,st/2,_,st,328450,.78).setInteractive(),n=this.add.graphics();Dt(n,d-205,Y,410,HH);o.add([bg,n]);__winSkin(this,o,d-205,Y,410,HH,1)&&n.clear();
o.add(this.add.text(d,Y+18,"SARAH",la).setOrigin(.5));o.add(this.add.text(d,Y+36,L3("“Leve quantas precisar. O caldeirão nunca esvazia.”","“Take as many as you need. The cauldron never runs dry.”","“Lleva cuantas necesites. El caldero nunca se vacía.”"),{...Le,fontStyle:"italic",fontSize:"9px"}).setOrigin(.5));
const defs=(END?__HBK:["c",...__HBK]).map(k=>[k,__hbIcon(k),k==="v"?"#ffd24a":k==="p"?"#ff8ab4":k==="d"?"#ff8a4a":k==="a"?"#9ab4ff":"#ff9a9a",k==="c"?L3("Poção normal — vai direto para o slot 1.","Normal potion — goes straight to slot 1.","Poción normal — va directo a la ranura 1."):__hbDesc(k)]);
const rows=defs.map(([k,ic,col,desc],i)=>{const y=Y+50+i*34,box=this.add.graphics(),z=this.add.zone(d,y+15,380,32).setInteractive({useHandCursor:!0});const im=this.add.image(d-172,y+15,ic).setScale(1.1),nm=this.add.text(d-152,y+2,__hbName(k).toUpperCase(),{...ti,fontSize:"11px",color:col}),ds=this.add.text(d-152,y+16,desc,{...Le,fontSize:"8px",color:"#c9bfa4"}),pr=this.add.text(d+184,y+2,"",{...ti,fontSize:"11px"}).setOrigin(1,0),ow=this.add.text(d+184,y+16,"",{...Le,fontSize:"8px",color:"#a8c8a0"}).setOrigin(1,0);
z.on("pointerover",()=>{this.__hs&&(this.__hs.sel=i,this.__hsDraw())});z.on("pointerdown",(p,lx,ly,ev)=>{ev?.stopPropagation?.();if(!this.__hs)return;this.__hs.sel=i;this.__hsBuy()});o.add([box,im,nm,ds,pr,ow,z]);return{k,y,box,pr,ow,nm}});
const qy=Y+238,ql=this.add.text(d-46,qy,"◂",{...ti,fontSize:"14px"}).setOrigin(.5).setInteractive({useHandCursor:!0}),qr=this.add.text(d+46,qy,"▸",{...ti,fontSize:"14px"}).setOrigin(.5).setInteractive({useHandCursor:!0}),qt=this.add.text(d,qy,"",{...ti,fontSize:"12px",color:"#ffd24a"}).setOrigin(.5);Gt(ql,10,8);Gt(qr,10,8);ql.on("pointerdown",(p,x,y,e)=>{e?.stopPropagation?.();this.__hsQty(-1)});qr.on("pointerdown",(p,x,y,e)=>{e?.stopPropagation?.();this.__hsQty(1)});
const ql2=this.add.text(d,qy-14,L3("QUANTIDADE","QUANTITY","CANTIDAD"),{...Le,fontSize:"7px",color:"#a8a08a"}).setOrigin(.5),money=this.add.text(d,Y+260,"",{...ti,fontSize:"10px"}).setOrigin(.5),msg=this.add.text(d,Y+276,"",{...Le,color:"#8ae0b0"}).setOrigin(.5),tip=this.add.text(d,Y+292,L3("Equipe no inventário (aba POÇÕES) · beba com R (→ no controle)","Equip it in the inventory (POTIONS tab) · drink with R (pad →)","Equípala en el inventario (pestaña POCIONES) · bebe con R (→ en el mando)"),{...Le,fontSize:"7px",color:"#a8a08a"}).setOrigin(.5),back=this.add.text(d,Y+HH-14,W("hub.back"),{...ti,color:"#e08a7a"}).setOrigin(.5).setInteractive({useHandCursor:!0});Gt(back,16,10);back.on("pointerdown",(p,x,y,e)=>{e?.stopPropagation?.();this.closePanel()});
o.add([ql,qr,qt,ql2,money,msg,tip,back]);this.__fixScroll?.(o);this.panel=o;this.panelRows=null;this.__hs={sel:0,q:0,rows,qt,money,msg};this.__padPv={a:!0,x:!0,s:!0,u:!0,d:!0,l:!0,r:!0};this.__hsDraw();this.game.audioEngine?.sfx?.("sfx-ui-open")}
__hsDraw(){const H=this.__hs;if(!H)return;const S=this.__hbStore(),Q=[1,5,10][H.q],d=_/2;H.rows.forEach((r,i)=>{const on=i===H.sel,c=this.__hbPrice(r.k)*Q,ok=S&&S.money>=c;r.box.clear();r.box.fillStyle(on?3813406:2366992,on?.95:.7).fillRoundedRect(d-192,r.y,384,30,5);on&&r.box.lineStyle(1.5,16765514,.9).strokeRoundedRect(d-192,r.y,384,30,5);r.pr.setText(S?.end?`${c} ◆`:`${c} ${__L3("ouro","gold","oro")}`).setColor(ok?on?"#ffd24a":"#e8dcc0":"#e08a7a");r.ow.setText(r.k==="c"?__L3("slot 1: ","slot 1: ","ranura 1: ")+(S?`${S.run}/${S.max}`:"0"):__L3("na bolsa: ","in bag: ","en la bolsa: ")+(S?S.h[r.k]|0:0))});H.qt.setText(`x${Q}`);H.money.setText(S?.end?__L3(`Seus fragmentos: ◆ ${S.money}`,`Your fragments: ◆ ${S.money}`,`Tus fragmentos: ◆ ${S.money}`):__L3(`Seu ouro: ● ${S?.money??0}`,`Your gold: ● ${S?.money??0}`,`Tu oro: ● ${S?.money??0}`)).setColor("#f2d98a")}
__hsNav(k){const H=this.__hs;if(!H)return;H.sel=(H.sel+k+H.rows.length)%H.rows.length;this.game.audioEngine?.sfx?.("sfx-ui-tab");this.__hsDraw()}
__hsQty(k){const H=this.__hs;if(!H)return;H.q=Math.max(0,Math.min(2,H.q+k));this.game.audioEngine?.sfx?.("sfx-ui-tab");this.__hsDraw()}
__hsBuy(){const H=this.__hs;if(!H)return;const r=H.rows[H.sel],S=this.__hbStore(),L3=__L3;if(!S)return;let Q=[1,5,10][H.q];if(r.k==="c"){Q=Math.min(Q,S.max-S.run);if(Q<=0){this.game.audioEngine?.sfx?.("sfx-event-refuse");H.msg.setText(L3("O slot 1 já está cheio.","Slot 1 is already full.","La ranura 1 ya está llena.")).setColor("#e08a7a");return}}const c=this.__hbPrice(r.k)*Q;if(S.money<c){this.game.audioEngine?.sfx?.("sfx-event-refuse");H.msg.setText(S.end?L3("Fragmentos insuficientes.","Not enough fragments.","Fragmentos insuficientes."):L3("Ouro insuficiente.","Not enough gold.","Oro insuficiente.")).setColor("#e08a7a");return}
r.k==="c"?S.addRun(Q):S.h[r.k]=(S.h[r.k]|0)+Q;if(!S.pay(c)){H.msg.setText(L3("Não foi possível salvar.","Could not save.","No se pudo guardar.")).setColor("#e08a7a");return}this.game.audioEngine?.sfx?.("sfx-item-pickup");H.msg.setText(`+${Q} ${__hbName(r.k)}`).setColor(r.k==="v"?"#ffd24a":"#8ae0b0");this.refreshFragments();const h=this.herb;if(h)for(let i=0;i<6;i++){const b=this.add.circle(h.x+j.Math.Between(-8,8),h.y-28,2,r.k==="v"?16765514:r.k==="p"?16730730:9101402).setDepth(h.y+2).setBlendMode(j.BlendModes.ADD);this.tweens.add({targets:b,y:b.y-26-i*3,alpha:0,duration:700,delay:i*40,onComplete:()=>b.destroy()})}this.tweens.add({targets:r.nm,scale:{from:1.12,to:1},duration:220});this.__hsDraw()}

/* ── CONSERTO das peças do ferreiro (modo infinito): devolve a durabilidade (runs próprias de cada peça) por Pedra Cobalto ── */
__forgeRepairPanel(slot,weaponsList,getCoins,setCoins){
  if(this.panel)return;
  const L3=__L3,d=_/2,Y=12,HH=336,MX=id=>window.__forgeMaxRuns?.(id)??(window.__FORGE_MAX_RUNS||3);
  const o=this.add.container(this.__ox,this.__oy).setDepth(9800).setScrollFactor(0).setScale(this.__us);
  const bg=this.add.rectangle(d,st/2,_,st,328450,.82).setInteractive();
  const n=this.add.graphics();Dt(n,d-210,Y,420,HH);o.add([bg,n]);__winSkin(this,o,d-210,Y,420,HH,1)&&n.clear();
  o.add(this.add.text(d,Y+16,L3("CONSERTO NA FORJA","FORGE REPAIRS","REPARACIÓN EN LA FORJA"),{...ti,fontSize:"12px",color:"#9cc2ff"}).setOrigin(.5));
  o.add(this.add.text(d,Y+30,L3(`Cada peça do ferreiro aguenta um número próprio de runs. O conserto devolve a durabilidade toda.`,`Each blacksmith piece lasts its own number of runs. Repairing restores it fully.`,`Cada pieza del herrero dura sus propias runs. Reparar la restaura por completo.`),{...Le,fontSize:"8px",fontStyle:"italic",color:"#cbd5e1"}).setOrigin(.5));
  const coinT=this.add.text(d,Y+276,"",{...ti,fontSize:"11px",color:"#7fb2ff"}).setOrigin(.5);
  const msgT=this.add.text(d,Y+292,"",{...Le,fontSize:"9px",color:"#4ade80"}).setOrigin(.5);
  o.add([coinT,msgT]);
  let rows=[];
  const price=id=>weaponsList.find(w=>w.id===id)?.price||150;
  const own=()=>{
    const e=Nn(slot);if(!e.ok)return[];
    const P=e.data.player||{},FD=window.__forgeDurGet?.(slot)||{},out=[];
    const add=(it,where)=>{if(it&&Xt[it.id]?.uniqueForge)out.push({it,where,used:where==="broken"?MX(it.id):(FD[String(it.seed??0)]|0)})};
    Object.values(P.equipment||{}).forEach(it=>add(it,"equip"));(P.items||[]).forEach(it=>add(it,"inv"));
    (window.__forgeBrokenGet?.(slot)||[]).forEach(it=>add(it,"broken"));
    return out;
  };
  const cost=f=>Math.ceil(price(f.it.id)*0.15*f.used*(window.__apzGet?.(this)?.s===3?.5:1));
  const render=()=>{
    rows.forEach(r=>r.destroy());rows=[];
    const cur=getCoins();coinT.setText(`${L3("PEDRA COBALTO","COBALT STONE","PIEDRA COBALTO")}: ${cur} ◆`);
    const list=own();
    if(!list.length){const t=this.add.text(d,Y+130,L3("Você ainda não tem armas do ferreiro.","You don't own blacksmith weapons yet.","Aún no tienes armas del herrero."),{...Le,fontSize:"10px",color:"#a89878"}).setOrigin(.5);o.add(t);rows.push(t);return}
    list.slice(0,6).forEach((f,idx)=>{
      const MAXR=MX(f.it.id),ry=Y+44+idx*37,X=Xt[f.it.id]||{},left=Math.max(0,MAXR-f.used),c=cost(f);
      const box=this.add.graphics();box.fillStyle(0x0b1224,.7).fillRoundedRect(d-200,ry,400,34,4);box.lineStyle(1,left?0x2f56c8:0xb91c1c,.7).strokeRoundedRect(d-200,ry,400,34,4);
      const hd=this.textures.exists("items-hd")&&this.textures.get("items-hd").has(f.it.id),ic=hd?this.add.image(d-176,ry+16,"items-hd",f.it.id).setDisplaySize(32,32):this.add.image(d-176,ry+16,this.textures.exists(X.icon)?X.icon:"icon-sword").setScale(1.1);left||ic.setTint(0x777777);
      const nm=this.add.text(d-154,ry+4,String(X.name||f.it.id).toUpperCase(),{...ti,fontSize:"10px",color:left?"#e2e8f0":"#f87171"});
      const du=this.add.text(d-154,ry+19,left?`${"▮".repeat(left)}${"▯".repeat(MAXR-left)} ${left}/${MAXR} ${L3("runs","runs","runs")}`:L3("QUEBRADA","BROKEN","ROTA"),{...Le,fontSize:"8px",color:left?"#9cc2ff":"#f87171"});
      const parts=[box,ic,nm,du];
      if(f.used>0){
        const bt=this.add.text(d+186,ry+16,`${L3("CONSERTAR","REPAIR","REPARAR")} · ${c} ◆`,{...ti,fontSize:"10px",color:cur>=c?"#7fb2ff":"#64748b"}).setOrigin(1,.5).setInteractive({useHandCursor:!0});
        bt.on("pointerover",()=>bt.setColor("#ffffff"));bt.on("pointerout",()=>bt.setColor(getCoins()>=c?"#7fb2ff":"#64748b"));
        bt.on("pointerdown",()=>{
          const now=getCoins();
          if(now<c){msgT.setText(L3("Pedra Cobalto insuficiente!","Not enough Cobalt Stone!","¡Piedra Cobalto insuficiente!")).setColor("#f87171");this.game.audioEngine?.sfx?.("sfx-door-locked");return}
          setCoins(now-c);
          const FD=window.__forgeDurGet?.(slot)||{};FD[String(f.it.seed??0)]=0;window.__forgeDurSet?.(slot,FD);
          if(f.where==="broken"){
            window.__forgeBrokenSet?.(slot,(window.__forgeBrokenGet?.(slot)||[]).filter(b=>String(b.seed)!==String(f.it.seed)));
            const e=Nn(slot);if(e.ok){e.data.player=e.data.player||{};e.data.player.items=e.data.player.items||[];e.data.player.items.push({id:f.it.id,rarity:f.it.rarity||"UNIQUE",seed:f.it.seed??Date.now()});localStorage.setItem(Wt("endless",slot),JSON.stringify(e.data))}
          }
          this.forgeCoinHud?.active&&this.forgeCoinHud.setText(`◆ ${getCoins()}`);
          msgT.setText(L3(`${X.name||"Arma"} consertada! ${MAXR} runs de novo.`,`${X.name||"Weapon"} repaired! ${MAXR} runs again.`,`¡${X.name||"Arma"} reparada! ${MAXR} runs otra vez.`)).setColor("#4ade80");
          window.__advancedAudio?.playMetalClang?.("G5");this.game.audioEngine?.sfx?.("sfx-item-pickup");
          const I=this.M?.interior;if(I?.spots?.anvil)this.__sparks(I.spots.anvil[0],I.spots.anvil[1]-14,14);
          render();
        });
        parts.push(bt);
      }else parts.push(this.add.text(d+186,ry+16,L3("INTACTA","INTACT","INTACTA"),{...Le,fontSize:"9px",color:"#4ade80"}).setOrigin(1,.5));
      o.add(parts);rows.push(...parts);
    });
    this.__fn?.o===o&&this.__fnAuto(o,this.__fn.close,!0);
  };
  render();
  const bk=this.add.text(d-100,Y+HH-16,L3("◂ ARMARIA","◂ ARMORY","◂ ARMERÍA"),{...ti,fontSize:"10px",color:"#ffd24a"}).setOrigin(.5).setInteractive({useHandCursor:!0});
  bk.on("pointerdown",()=>{o.destroy();this.panel=null;this.__forgeWeaponsShop()});
  const cB=this.add.text(d+100,Y+HH-16,L3("✕ FECHAR","✕ CLOSE","✕ CERRAR"),{...ti,fontSize:"10px",color:"#d8cdb4"}).setOrigin(.5).setInteractive({useHandCursor:!0});
  cB.on("pointerdown",()=>{o.destroy();this.panel=null;this.__busy=!1});
  o.add([bk,cB]);this.panel=o;
  this.__fnAuto(o,cB);
}

__forgeWeaponsShop(fromSmith,mode){
  if(this.panel||this.__busy)return;
  const DATA=mode==="__data";if(DATA)mode=this.__ljMode0;   // p216.328: a loja nova (loja-nova.js) pede só as listas e a compra
  const arm=mode==="arm"&&!!window.__FARM,enc=mode==="enc"&&!!window.__encList;
  if(!fromSmith&&window.__apzGet?.(this)?.mourn){this.__apzSmith?.();return}
  const L3=__L3,d=_/2,Y=12,HH=336;
  if(mode==null&&window.__encUntold){try{window.__encDeaths?.(this,this.fromForest?this.retSlot:(this.game.registry.get("save:slot")??1))}catch(_){}const nw=window.__encUntold(this);if(nw.length){window.__encTold(this,nw.map(e=>e.id));try{const sm=this.smith,sx=sm?.f?.x??this.playerX,sy=(sm?.f?.y??this.playerY)-46,nm=nw.map(e=>L3(...e.name)).join(", ");this.__say(sx,sy,L3(`Ouvi falar do que você fez. Poucos chegam lá… Já tenho o molde pronto: ${nm}. Está nas ENCOMENDAS.`,`I heard what you did. Few get there… I already have the mold ready: ${nm}. It's under COMMISSIONS.`,`Oí lo que hiciste. Pocos llegan… Ya tengo el molde listo: ${nm}. Está en ENCARGOS.`),6800,"#ffd24a","male")}catch(_){}mode="enc"}}
  const enc2=mode==="enc"&&!!window.__encList;
  if(mode==null)try{const sm=this.smith,sx=sm?.f?.x??this.playerX,sy=(sm?.f?.y??this.playerY)-46;this.__say(sx,sy,L3("Só forjo com Pedra Cobalto. Essas armas são feitas dela, por isso são tão raras. E ela só existe nas Cavernas Dorf; o portal branco fica logo ali no canto.","I only forge with Cobalt Stone. These weapons are made of it, that's why they're so rare. And it's only found in the Dorf Caves; the white portal is right there in the corner.","Solo forjo con Piedra Cobalto. Estas armas están hechas de ella, por eso son tan raras. Y solo existe en las Cavernas Dorf; el portal blanco está ahí en la esquina."),6200,"#bcd4ff","male")}catch(_){}
  const o=this.add.container(this.__ox,this.__oy).setDepth(9800).setScrollFactor(0).setScale(this.__us);
  const bg=this.add.rectangle(d,st/2,_,st,328450,.82).setInteractive();
  const n=this.add.graphics();
  Dt(n,d-300,Y,600,HH);
  o.add([bg,n]);
  __winSkin(this,o,d-300,Y,600,HH,1)&&n.clear();

  const isCamp=this.fromForest;
  let slot=isCamp?this.retSlot:(this.game.registry.get("save:slot")??1);
  if(!isCamp&&!Nn(slot).ok){
    for(const s of [1,2,3,4]){if(Nn(s).ok){slot=s;break;}}
  }
  // durabilidade (modo infinito): runs usadas por arma do ferreiro, chave = seed do item
  const MX=id=>window.__forgeMaxRuns?.(id)??(window.__FORGE_MAX_RUNS||3);
  const ownedForge=()=>{
    if(isCamp)return[];
    const e=Nn(slot);if(!e.ok)return[];
    const P=e.data.player||{},FD=window.__forgeDurGet?.(slot)||{},out=[];
    const add=(it,where)=>{if(it&&Xt[it.id]?.uniqueForge)out.push({it,where,used:where==="broken"?MX(it.id):(FD[String(it.seed??0)]|0)})};
    Object.values(P.equipment||{}).forEach(it=>add(it,"equip"));
    (P.items||[]).forEach(it=>add(it,"inv"));
    (window.__forgeBrokenGet?.(slot)||[]).forEach(it=>add(it,"broken"));
    return out;
  };
  const getCoins=()=>{
    if(typeof window!=="undefined"&&typeof window.__getForgeCoins==="function"){
      return window.__getForgeCoins(this);
    }
    try{
      return Math.max(0,parseInt(localStorage.getItem("depthgate:forge_coins")||"0",10)||0);
    }catch(e){return 0;}
  };
  const setCoins=(val)=>{
    if(typeof window!=="undefined"&&typeof window.__setForgeCoins==="function"){
      return window.__setForgeCoins(val,this);
    }
    try{localStorage.setItem("depthgate:forge_coins",String(Math.max(0,val|0)));}catch(e){}
    return Math.max(0,val|0);
  };
  let curCoins=getCoins();

  const LX=d-300+14,LW=272,LC=d-150,RX=d+14,RW=272,RC=d+150;   // livro: lista na página da esquerda, a peça escolhida na da direita
  o.add(this.add.text(LC,Y+16,L3("FORJA ANCESTRAL","ANCIENT FORGE","FORJA ANCESTRAL"),{...ti,fontSize:"12px",color:"#ffd24a"}).setOrigin(.5));
  o.add(this.add.text(d,Y+30,(isCamp?L3("Forjadas em Pedra Cobalto, que só existe nas Cavernas Dorf · Quebram se morrer na run!","Forged from Cobalt Stone, found only in the Dorf Caves · Break if you die in a run!","Forjadas en Piedra Cobalto de las Cavernas Dorf · ¡Se rompen si mueres!"):L3("Forjadas em Pedra Cobalto · Resistem à morte · Cada peça dura um número de runs · Conserte aqui","Forged from Cobalt Stone · Survive death · Each piece lasts a set number of runs · Repair them here","Forjadas en Piedra Cobalto · Resisten la muerte · Cada pieza dura sus runs · Repáralas aquí")),{...Le,fontSize:"7px",fontStyle:"italic",color:"#f87171",align:"center",wordWrap:{width:LW}}).setOrigin(.5,0).setPosition(LC,Y+25));

  const weaponsList=[
    {id:"unique_forge_aegis",name:L3("Espada-Baluarte da Aurora","Aurora Bastion Edge","Espada Baluarte de la Aurora"),price:120,icon:"icon-dragon-sword",stats:"+15 DANO · +8 DEFESA · +4 VIDA · +18% BLOQUEIO",color:"#34d399"},
    {id:"unique_forge_eclipse",name:L3("Lâmina do Eclipse Negro","Dark Eclipse Blade","Hoja del Eclipse Oscuro"),price:140,icon:"icon-sword",stats:"+16 DANO · +22% CRÍTICO · +5 DANO MÁGICO",color:"#c084fc"},
    {id:"unique_forge_shadowfangs",name:L3("Presas do Vácuo Eterno","Fangs of the Void","Colmillos del Vacío"),price:150,icon:"icon-twin-fangs",stats:"+12 DANO · +35% CRÍTICO · +25 VEL · +12% ESQUIVA",color:"#38bdf8"},
    {id:"unique_forge_starfall",name:L3("Arco Estelar de Dorf","Dorf Starfall Bow","Arco Estelar de Dorf"),price:160,icon:"icon-long-bow",stats:"+18 DANO · +25% CRÍTICO · +40 ALCANCE",color:"#fbbf24"},
    {id:"unique_forge_cataclysm",name:L3("Machado do Cataclismo","Cataclysm Axe","Hacha del Cataclismo"),price:170,icon:"icon-axe",stats:"+24 DANO · +4 DEFESA · +15% CRÍTICO",color:"#f87171"},
    {id:"unique_forge_abyss_scepter",name:L3("Cetro da Ruína Astral","Astral Ruin Scepter","Cetro de la Ruina Astral"),price:180,icon:"icon-arcane-staff",stats:"+22 PODER MÁGICO · +35 MANA · -20% RECARGA",color:"#a855f7"}
  ];
  try{const ex=window.__arsList?.(this)||[];ex.length&&weaponsList.unshift(...ex)}catch(_){}
  if(window.__apzGet?.(this)?.s===3)weaponsList.push({id:"unique_forge_brokk",name:L3("Martelo Rúnico de Brokk","Brokk's Runic Hammer","Martillo Rúnico de Brokk"),price:150,icon:"icon-axe",stats:"+20 DANO · +6 DEFESA · +2 VIDA · +10% CRÍTICO",color:"#60a5fa"});
  // armaduras da forja: mudam o visual do herói (scripts/source/forge-armor.js)
  const armorsList=Object.entries(window.__FARM||{}).map(([id,a])=>({id,name:L3(...a.name),price:a.price,icon:Xt[id]?.icon||"icon-armor",tint:a.trim,stats:L3(a.st[0],a.st[1],a.st[1]),color:"#"+a.trim.toString(16).padStart(6,"0")}));
  // encomendas especiais: trancadas até o herói cumprir o feito (scripts/source/encomendas.js)
  const encList=(window.__encList?.(this)||[]).map(e=>({id:e.id,name:e.secret&&e.locked?"???":L3(...e.name),price:e.price,icon:e.icon,stats:e.locked?L3(...e.hint):L3(e.st[0],e.st[1],e.st[1]),color:e.locked?"#8a7f66":e.color,locked:e.locked,special:e.special,secret:e.secret,found:e.found}));
  for(const q of[...weaponsList,...armorsList,...encList])if(!q.locked&&window.__abTxt)q.stats=window.__abTxt(q.id,q.stats);   // p216.388: números reais da peça
  const list=enc2?encList:arm?armorsList:weaponsList;
  if(DATA){const L3b=L3;this.__ljCat0=mode;return{weaponsList,armorsList,encList,isCamp,slot,getCoins,setCoins,
    ownTxt:wp=>{const MAXR=MX(wp.id),own=ownedForge().filter(f=>f.it.id===wp.id);if(!own.length)return isCamp?["",""]:[`${L3b("DURA","LASTS","DURA")} ${MAXR} ${L3b("RUNS NO INFINITO","RUNS IN ENDLESS","RUNS EN EL INFINITO")}`,"#9cc2ff"];const f=own.sort((a,b)=>a.used-b.used)[0],left=Math.max(0,MAXR-f.used);return left?[`${L3b("VOCÊ TEM","OWNED","TIENES")} · ${left}/${MAXR} ${L3b("runs","runs","runs")}`,"#9cc2ff"]:[L3b("QUEBRADA · CONSERTE","BROKEN · REPAIR","ROTA · REPARA"),"#f87171"]},
    doBuy:wp=>{let cc=getCoins();const pr=this.__alPrice(wp.price);
      if(cc<pr){try{if(!this.__ljToldCob){this.__ljToldCob=1;const sm=this.smith,sx=sm?.f?.x??this.playerX,sy=(sm?.f?.y??this.playerY)-46;this.__say(sx,sy,L3b("Sem Pedra Cobalto, sem forja. Desça às Cavernas Dorf e minere os veios azuis.","No Cobalt Stone, no forging. Go down to the Dorf Caves and mine the blue veins.","Sin Piedra Cobalto, no hay forja. Baja a las Cavernas Dorf y mina las vetas azules."),4600,"#bcd4ff","male")}}catch(_){}
        return{ok:!1,msg:L3b("Pedra Cobalto insuficiente! Minere nas Cavernas Dorf.","Not enough Cobalt Stone! Mine it in the Dorf Caves.","¡Piedra Cobalto insuficiente! Mina en las Cavernas Dorf.")}}
      cc=setCoins(cc-pr);if(pr!==wp.price){try{localStorage.removeItem(window.__gtDiscKey(this))}catch(_){}}
      const it={id:wp.id,rarity:"UNIQUE",seed:window.__fjSd||Date.now(),uniqueForge:!0,breaksOnDeath:!0};
      if(isCamp){const c=__cData(this);if(c&&c.d){c.d.player=c.d.player||{};c.d.player.forgeCoins=cc;(c.d.player.items=c.d.player.items||[]).push(it);localStorage.setItem(Wt("campaign",c.sl),JSON.stringify(c.d))}}
      else{const e=Nn(slot);if(e.ok){e.data.player=e.data.player||{};e.data.player.forgeCoins=cc;(e.data.player.items=e.data.player.items||[]).push(it);localStorage.setItem(Wt("endless",slot),JSON.stringify(e.data))}}
      this.forgeCoinHud?.active&&this.forgeCoinHud.setText(`◆ ${cc}`);window.__advancedAudio?.playMetalClang?.("E5");
      const I=this.M?.interior;if(I?.spots?.rack)this.__sparks(I.spots.rack[0],I.spots.rack[1]-14,12);
      return{ok:!0,msg:isCamp?L3b(`Forjado: ${wp.name}! (Quebra se morrer na run)`,`Forged: ${wp.name}! (Breaks on death in run)`,`¡Forjado: ${wp.name}! (Se rompe si mueres)`):L3b(`Forjado: ${wp.name}! Dura ${MX(wp.id)} runs.`,`Forged: ${wp.name}! Lasts ${MX(wp.id)} runs.`,`¡Forjado: ${wp.name}! Dura ${MX(wp.id)} runs.`)}}}}
  const RH=list.length>6?27:30,RS=RH+2;
  // abas: ARMAS | ARMADURAS (toque, ou foco + A no controle)
  if(window.__FARM){
    const t3=!!window.__encList;
    const tab=(lbl,on,x,m)=>{const t=this.add.text(x,Y+56,on?`▸ ${lbl} ◂`:lbl,{...ti,fontSize:t3?(on?"9px":"8px"):on?"11px":"10px",color:on?"#ffd24a":"#d8cdb4",...(on?{}:{backgroundColor:"#1a120b",padding:{x:t3?5:8,y:3}})}).setOrigin(.5).setInteractive({useHandCursor:!0});
      on?(t.__fnSkip=1):t.on("pointerdown",()=>{o.destroy();this.panel=null;this.__forgeWeaponsShop(fromSmith,m)});o.add(t);return t};
    if(window.__encList){tab(L3("⚔ ARMAS","⚔ WEAPONS","⚔ ARMAS"),!arm&&!enc2,LC-90,"wpn");tab(L3("🛡 ARMADURAS","🛡 ARMOR","🛡 ARMADURAS"),arm&&!enc2,LC-4,"arm");tab(L3("📜 ENCOMENDAS","📜 COMMISSIONS","📜 ENCARGOS"),enc2,LC+90,"enc")}
    else{tab(L3("⚔ ARMAS","⚔ WEAPONS","⚔ ARMAS"),!arm,LC-66,"wpn");tab(L3("🛡 ARMADURAS","🛡 ARMOR","🛡 ARMADURAS"),arm,LC+66,"arm");}
  }
  const R0=window.__FARM?Y+70:Y+52;
  const goldText=this.add.text(LC,Y+HH-38,`${L3("PEDRA COBALTO","COBALT STONE","PIEDRA COBALTO")}: ${curCoins} ◆`,{...ti,fontSize:"10px",color:"#7fb2ff"}).setOrigin(.5);
  o.add(goldText);

  // ── página da direita: a peça escolhida, o herói vestindo (prévia) e o botão de forjar com confirmação ──
  const pName=this.add.text(RC,Y+16,"",{...ti,fontSize:"12px",color:"#ffd24a",align:"center",wordWrap:{width:RW}}).setOrigin(.5,0);
  const pIcon=this.add.image(RC-70,Y+104,"icon-sword").setVisible(!1);
  const pStats=this.add.text(RC,Y+160,"",{...Le,fontSize:"8px",color:"#e2e8f0",align:"center",wordWrap:{width:RW-10},lineSpacing:3}).setOrigin(.5,0);
  const pOwn=this.add.text(RC,Y+200,"",{...Le,fontSize:"8px",color:"#9cc2ff"}).setOrigin(.5,0);
  const forgeBtn=this.add.text(RC,Y+232,"",{...ti,fontSize:"11px",color:"#f6e7c8",backgroundColor:"#6e3b22",padding:{x:12,y:5}}).setOrigin(.5).setInteractive({useHandCursor:!0});
  const ask=this.add.text(RC,Y+234,"",{...Le,fontSize:"9px",color:"#3b2416",align:"center",wordWrap:{width:RW-10}}).setOrigin(.5).setVisible(!1);
  const yesBtn=this.add.text(RC-56,Y+254,L3("✔ FORJAR","✔ FORGE","✔ FORJAR"),{...ti,fontSize:"10px",color:"#f6e7c8",backgroundColor:"#2f5a2a",padding:{x:10,y:4}}).setOrigin(.5).setInteractive({useHandCursor:!0}).setVisible(!1);
  const noBtn=this.add.text(RC+56,Y+254,L3("✕ CANCELAR","✕ CANCEL","✕ CANCELAR"),{...ti,fontSize:"10px",color:"#f6e7c8",backgroundColor:"#6e3b22",padding:{x:10,y:4}}).setOrigin(.5).setInteractive({useHandCursor:!0}).setVisible(!1);
  const msgText=this.add.text(RC,Y+272,"",{...Le,fontSize:"8px",color:"#4ade80",align:"center",wordWrap:{width:RW-10}}).setOrigin(.5,0);
  o.add([pName,pIcon,pStats,pOwn,forgeBtn,ask,yesBtn,noBtn,msgText]);
  // prévia: o herói com a peça vestida (armadura muda o visual; arma, só o herói com o que já usa)
  let pv=null;
  const curEq=()=>{try{if(isCamp){const c=__cData(this);return{...(c?.d?.player?.equipment||{})}}const e=Nn(slot);return e.ok?{...(e.data.player?.equipment||{})}:{}}catch(_){return{}}};
  try{const cd=this.classDef||pe?.[this.heroId];if(cd){pv=new Qe(this,cd,{x:RC+56,y:Y+112,scale:1.9,isPreview:!0});pv.container.__noPaper=1;o.add(pv.container);
    const tick=(t,dt)=>{try{pv&&pv.container?.active&&pv.update(dt/1e3,null)}catch(_){}};this.events.on("update",tick);o.once("destroy",()=>{this.events.off("update",tick);pv=null})}}catch(_){pv=null}
  const showPv=wp=>{if(!pv)return;try{const eq=curEq();arm&&(eq.armor={id:wp.id,rarity:"UNIQUE",uid:"pv-"+wp.id,seed:1});pv.refreshEquipment({equipment:eq})}catch(_){}};

  let sel=0,confirming=!1;const rowsUi=[];
  const ownTxt=wp=>{const MAXR=MX(wp.id),own=ownedForge().filter(f=>f.it.id===wp.id);if(!own.length)return isCamp?["",""]:[`${L3("DURA","LASTS","DURA")} ${MAXR} ${L3("RUNS NO INFINITO","RUNS IN ENDLESS","RUNS EN EL INFINITO")}`,"#9cc2ff"];const f=own.sort((a,b)=>a.used-b.used)[0],left=Math.max(0,MAXR-f.used);return left?[`${L3("VOCÊ TEM","OWNED","TIENES")} · ${"▮".repeat(left)}${"▯".repeat(MAXR-left)} ${left}/${MAXR} ${L3("runs","runs","runs")}`,"#9cc2ff"]:[L3("QUEBRADA · CONSERTE","BROKEN · REPAIR","ROTA · REPARA"),"#f87171"]};
  const paintRight=()=>{
    const wp=list[sel];if(!wp)return;
    pName.setText(wp.name.toUpperCase()).setColor(wp.color);
    const hd=this.textures.exists("items-hd")&&this.textures.get("items-hd").has(wp.id);
    hd?pIcon.setTexture("items-hd",wp.id).setDisplaySize(52,52):pIcon.setTexture(this.textures.exists(wp.icon)?wp.icon:"icon-sword").setScale(2.2);
    pIcon.clearTint().setAlpha(1);wp.tint!=null&&!hd&&!/^farm-ic-/.test(wp.icon)&&pIcon.setTint(wp.tint);pIcon.setVisible(!0).setX(pv?RC-70:RC);
    wp.locked&&pIcon.setTint(0x000000).setAlpha(.82).setX(RC);pv?.container?.setVisible(!wp.locked);
    {const sl=wp.locked?[`🔒 ${wp.stats}`]:wp.stats.split(" · ");pStats.setText(sl.join("\n")).setLineSpacing(sl.length>3?1:3).setY(sl.length>3?Y+148:Y+160)}   // p216.128: 4+ atributos mais juntos, para não encostar no FORJAR
    const [ot,oc]=wp.locked||wp.special?[wp.locked?"":L3("ENTREGUE PELO FERREIRO","DELIVERED BY THE BLACKSMITH","ENTREGADO POR EL HERRERO"),"#4ade80"]:ownTxt(wp);pOwn.setText(wp.found&&!wp.locked?L3(...wp.found):ot).setColor(oc||"#9cc2ff").setY(pStats.y+pStats.height+6);{const lim=Y+232-14-4,ov=pOwn.y+(pOwn.text?pOwn.height:0)-lim;ov>0&&(pStats.y-=ov,pOwn.y-=ov)}
    forgeBtn.setText(wp.locked?L3("🔒 FEITO NECESSÁRIO","🔒 DEED REQUIRED","🔒 HAZAÑA NECESARIA"):wp.special?L3("✔ ENTREGUE","✔ DELIVERED","✔ ENTREGADO"):`${L3("FORJAR","FORGE","FORJAR")} · ${this.__alPrice(wp.price)} ◆`);
    showPv(wp);
  };
  const setConfirm=on=>{
    confirming=on;const wp=list[sel];
    forgeBtn.setVisible(!on);ask.setVisible(on);yesBtn.setVisible(on);noBtn.setVisible(on);
    on&&ask.setText(L3(`Forjar ${wp.name} por ${this.__alPrice(wp.price)} ◆?`,`Forge ${wp.name} for ${this.__alPrice(wp.price)} ◆?`,`¿Forjar ${wp.name} por ${this.__alPrice(wp.price)} ◆?`));
    for(const b of[forgeBtn,yesBtn,noBtn])b.input&&(b.input.enabled=b.visible);
    for(const r of rowsUi)r.z.input&&(r.z.input.enabled=!on);   // durante a pergunta, a lista não troca a peça
    this.__fnAuto(o,on?noBtn:cBtn,!0);fnHook();
    if(this.__fn){const want=on?yesBtn:forgeBtn,k=this.__fn.items.indexOf(want);k>=0&&(this.__fn.sel=k);this.__fnDraw()}
  };
  // controle: direita leva ao FORJAR (ou ao ✔/✕ da confirmação), esquerda volta para a peça escolhida
  const focusOn=b=>{const F=this.__fn;if(!F||F.o!==o)return;const k=F.items.indexOf(b);k>=0&&(F.sel=k,this.__fnDraw(),this.game.audioEngine?.sfx?.("sfx-ui-move"))};
  const fnHook=()=>{const F=this.__fn;if(!F||F.o!==o)return;F.lr=d=>{const cur=F.items[F.sel],isRow=rowsUi.some(r=>r.z===cur);
    if(confirming){focusOn(cur===yesBtn?noBtn:yesBtn);return}
    if(d>0&&isRow){focusOn(forgeBtn);return}
    if(d<0&&cur===forgeBtn){focusOn(rowsUi[sel]?.z);return}
    this.__fnNav(d)}};
  const select=(idx)=>{if(confirming)return;sel=idx;rowsUi.forEach((r,i)=>r.draw(i===sel));msgText.setText("");paintRight();this.game.audioEngine?.sfx?.("sfx-ui-tab")};
  const doBuy=(wp)=>{
      curCoins=getCoins();
      const wpPrice=this.__alPrice(wp.price);if(curCoins<wpPrice){
        msgText.setText(L3("Pedra Cobalto insuficiente! Minere nas Cavernas Dorf (portal branco à direita).","Not enough Cobalt Stone! Mine it in the Dorf Caves (white portal on the right).","¡Piedra Cobalto insuficiente! Mina en las Cavernas Dorf.")).setColor("#f87171");
        if(!o.__toldNoCobalt){o.__toldNoCobalt=!0;try{const sm=this.smith,sx=sm?.f?.x??this.playerX,sy=(sm?.f?.y??this.playerY)-46;this.__say(sx,sy,L3("Sem Pedra Cobalto, sem forja. Desça às Cavernas Dorf e minere os veios azuis.","No Cobalt Stone, no forging. Go down to the Dorf Caves and mine the blue veins.","Sin Piedra Cobalto, no hay forja. Baja a las Cavernas Dorf y mina las vetas azules."),4600,"#bcd4ff","male")}catch(_){}}
        this.game.audioEngine?.sfx?.("sfx-door-locked");
        return;
      }
      curCoins=setCoins(curCoins-wpPrice);if(wpPrice!==wp.price){try{localStorage.removeItem(window.__gtDiscKey(this))}catch(_){}o.__prTs?.forEach(([t,w])=>t.active&&t.setText(`${w.price} ◆`).setColor("#7fb2ff"))}
      if(isCamp){
        const c=__cData(this);
        if(c&&c.d){
          c.d.player=c.d.player||{};
          c.d.player.forgeCoins=curCoins;
          c.d.player.items=c.d.player.items||[];
          c.d.player.items.push({id:wp.id,rarity:"UNIQUE",seed:Date.now(),uniqueForge:!0,breaksOnDeath:!0});
          localStorage.setItem(Wt("campaign",c.sl),JSON.stringify(c.d));
        }
      }else{
        let e=Nn(slot);
        if(e.ok){
          e.data.player=e.data.player||{};
          e.data.player.forgeCoins=curCoins;
          e.data.player.items=e.data.player.items||[];
          e.data.player.items.push({id:wp.id,rarity:"UNIQUE",seed:Date.now(),uniqueForge:!0,breaksOnDeath:!0});
          localStorage.setItem(Wt("endless",slot),JSON.stringify(e.data));
        }
      }
      this.forgeCoinHud?.active&&this.forgeCoinHud.setText(`◆ ${curCoins}`);
      goldText.setText(`${L3("PEDRA COBALTO","COBALT STONE","PIEDRA COBALTO")}: ${curCoins} ◆`);
      msgText.setText(isCamp?L3(`Forjado: ${wp.name}! (Quebra se morrer na run)`,`Forged: ${wp.name}! (Breaks on death in run)`,`¡Forjado: ${wp.name}! (Se rompe si mueres en run)`):L3(`Forjado: ${wp.name}! Dura ${MX(wp.id)} runs.`,`Forged: ${wp.name}! Lasts ${MX(wp.id)} runs.`,`¡Forjado: ${wp.name}! Dura ${MX(wp.id)} runs.`)).setColor("#4ade80");
      window.__advancedAudio?.playMetalClang?.("E5");
      this.game.audioEngine?.sfx?.("sfx-item-pickup");
      const I=this.M?.interior;
      if(I?.spots?.rack)this.__sparks(I.spots.rack[0],I.spots.rack[1]-14,12);
      return !0;
  };
  forgeBtn.on("pointerdown",()=>{const w0=list[sel];if(w0?.locked||w0?.special){this.game.audioEngine?.sfx?.(w0.locked?"sfx-door-locked":"sfx-ui-tab");msgText.setText(w0.locked?L3("Ainda não. Cumpra o feito e eu forjo.","Not yet. Accomplish the deed and I'll forge it.","Todavía no. Cumple la hazaña y la forjo."):"").setColor("#f87171");return}if(!confirming){this.game.audioEngine?.sfx?.("sfx-ui-confirm");setConfirm(!0)}});
  noBtn.on("pointerdown",()=>setConfirm(!1));
  yesBtn.on("pointerdown",()=>{const wp=list[sel];setConfirm(!1);doBuy(wp);paintRight()});

  list.forEach((wp,idx)=>{
    const ry=R0+idx*RS;
    const box=this.add.graphics();
    const z=this.add.zone(LX+LW/2,ry+RH/2,LW,RH).setInteractive({useHandCursor:!0});
    const hd=this.textures.exists("items-hd")&&this.textures.get("items-hd").has(wp.id);
    const im=hd?this.add.image(LX+16,ry+RH/2,"items-hd",wp.id).setDisplaySize(24,24):this.add.image(LX+16,ry+RH/2,this.textures.exists(wp.icon)?wp.icon:"icon-sword").setScale(.9);
    wp.tint!=null&&!hd&&!/^farm-ic-/.test(wp.icon)&&im.setTint(wp.tint);
    wp.locked&&im.setTint(0x000000).setAlpha(.82);
    const nm=this.add.text(LX+34,ry+4,(wp.locked?"🔒 ":"")+wp.name.toUpperCase(),{...ti,fontSize:"9px",color:wp.color});
    const own=wp.locked||wp.special?"":ownTxt(wp)[0];
    const stT=this.add.text(LX+34,ry+16,wp.locked?(wp.secret?L3("Feito secreto","Secret deed","Hazaña secreta"):L3("Feito necessário · veja a pista","Deed required · see the hint","Hazaña necesaria · mira la pista")):wp.special?L3("Martelo eterno","Everlasting hammer","Martillo eterno"):own?own:wp.stats.split(" · ").slice(0,2).join(" · "),{...Le,fontSize:"7px",color:wp.locked?"#8a7f66":own?"#9cc2ff":"#e2e8f0"});
    const prT=this.add.text(LX+LW-4,ry+RH/2,wp.locked?"🔒":wp.special?"✔":`${this.__alPrice(wp.price)} ◆`,{...ti,fontSize:"10px",color:wp.locked?"#8a7f66":wp.special?"#4ade80":"#7fb2ff"}).setOrigin(1,.5);
    const draw=(on,hover)=>{box.clear();box.fillStyle(on?0x3d2818:0x1a120b,on?.92:hover?.8:.55).fillRoundedRect(LX,ry,LW,RH,4);box.lineStyle(on?1.5:1,on?0xffd24a:hover?0xb8862f:0x5a4832,on||hover?1:.5).strokeRoundedRect(LX,ry,LW,RH,4)};
    draw(idx===sel);
    z.on("pointerover",()=>draw(idx===sel,!0));
    z.on("pointerout",()=>draw(idx===sel));
    z.on("pointerdown",p=>{if(list.length>MAXV&&!this.__fnByPad){o.__drag={y:p.y,top,moved:0,idx};return}const pad=this.__fnByPad;select(idx);pad&&this.time.delayedCall(0,()=>focusOn(forgeBtn))});   // p216.128: com rolagem, o toque escolhe ao soltar (arrastar rola a lista)       // tocar escolhe e mostra; forjar só pelo botão, com confirmação (no controle, A leva o foco ao FORJAR)
    const parts=[box,im,nm,stT,prT,z];
    rowsUi.push({z,draw,parts,base:parts.map(p=>p.y)});
    z.__onFocus=()=>{if(o.__wheel)return;showRow(idx);!confirming&&sel!==idx&&select(idx)};   // controle: o cursor na peça já mostra a prévia
    wp.locked||wp.special||((o.__prTs=o.__prTs||[]).push([prT,wp]),this.__alDisc()&&prT.setColor("#4ade80"));
    o.add(parts);
  });
  // p216.58: lista com rolagem — nada passa por cima do saldo de Pedra Cobalto nem do rodapé
  const LB=Y+HH-50,MAXV=Math.max(1,Math.floor((LB-R0+2)/RS));let top=0;
  const sbT=this.add.graphics(),sbH=this.add.graphics();o.add([sbT,sbH]);
  const layout=()=>{const dy=-top*RS;rowsUi.forEach((r,i)=>{const vis=i>=top&&i<top+MAXV;r.parts.forEach((p,k)=>{p.setVisible(vis);p.y=r.base[k]+dy+(vis||p!==r.z?0:5000)})});
    sbT.clear();sbH.clear();if(list.length<=MAXV)return;const tx=LX+LW+5,th=MAXV*RS-2,hh=Math.max(14,th*MAXV/list.length),hy=R0+(th-hh)*top/(list.length-MAXV);
    sbT.fillStyle(0x1a120b,.45).fillRoundedRect(tx,R0,4,th,2);sbH.fillStyle(0xb8862f,1).fillRoundedRect(tx,hy,4,hh,2)};
  const showRow=i=>{const t0=top;if(i<top)top=i;else if(i>=top+MAXV)top=i-MAXV+1;top=Math.max(0,Math.min(top,Math.max(0,list.length-MAXV)));top!==t0&&layout()};
  const wheel=(p,ob,dx,dyw)=>{if(!o.active||!o.visible||confirming||list.length<=MAXV)return;const t0=top;top=Math.max(0,Math.min(list.length-MAXV,top+Math.sign(dyw)));if(top!==t0){layout();const F=this.__fn;if(F?.o===o){o.__wheel=1;this.__fnDraw();o.__wheel=0}}};
  this.input.on("wheel",wheel);o.once("destroy",()=>this.input.off("wheel",wheel));
  // p216.128: arrastar o dedo na lista rola (touch); toque sem arrastar escolhe a peça
  const dk=()=>(this.cameras.main.zoom||1)*(this.__us||1)*(o.scaleY||1);
  const dMove=p=>{const D=o.__drag;if(!D||!o.active||!o.visible||!p.isDown)return;const dy=(p.y-D.y)/dk();if(!D.moved&&Math.abs(dy)<6)return;D.moved=1;const t0=top;top=Math.max(0,Math.min(list.length-MAXV,D.top-Math.round(dy/RS)));if(top!==t0){layout();const F=this.__fn;if(F?.o===o){o.__wheel=1;this.__fnDraw();o.__wheel=0}}};
  const dUp=()=>{const D=o.__drag;o.__drag=null;if(!D||!o.active||!o.visible||D.moved||confirming)return;select(D.idx)};
  this.input.on("pointermove",dMove);this.input.on("pointerup",dUp);this.input.on("pointerupoutside",dUp);
  o.once("destroy",()=>{this.input.off("pointermove",dMove);this.input.off("pointerup",dUp);this.input.off("pointerupoutside",dUp)});
  layout();

  const bY=Y+HH-16;
  if(!isCamp){
    const rpBtn=this.add.text(LC-66,bY,L3("CONSERTAR","REPAIR","REPARAR"),{...ti,fontSize:"9px",color:"#9cc2ff"}).setOrigin(.5).setInteractive({useHandCursor:!0});
    rpBtn.on("pointerover",()=>rpBtn.setColor("#ffffff"));
    rpBtn.on("pointerout",()=>rpBtn.setColor("#9cc2ff"));
    rpBtn.on("pointerdown",()=>{o.destroy();this.panel=null;this.__forgeRepairPanel(slot,[...weaponsList,...armorsList,...encList.filter(e=>!e.special&&!e.locked)],getCoins,setCoins);});
    o.add(rpBtn);
  }
  const swBtn=this.add.text(isCamp?LC:LC+66,bY,L3("⚙ MELHORIAS","⚙ UPGRADES","⚙ MEJORAS"),{...ti,fontSize:"9px",color:"#8fd8ff"}).setOrigin(.5).setInteractive({useHandCursor:!0});
  swBtn.on("pointerover",()=>swBtn.setColor("#ffffff"));
  swBtn.on("pointerout",()=>swBtn.setColor("#8fd8ff"));
  swBtn.on("pointerdown",()=>{o.destroy();this.panel=null;this.openBlacksmith();});

  const cBtn=this.add.text(RC,bY,L3("✕ FECHAR","✕ CLOSE","✕ CERRAR"),{...ti,fontSize:"10px",color:"#d8cdb4"}).setOrigin(.5).setInteractive({useHandCursor:!0});
  cBtn.on("pointerover",()=>cBtn.setColor("#ffd24a"));
  cBtn.on("pointerout",()=>cBtn.setColor("#d8cdb4"));
  cBtn.on("pointerdown",()=>{if(confirming){setConfirm(!1);return}o.destroy();this.panel=null;this.__busy=!1;});

  o.add([swBtn,cBtn]);
  // ordem do foco no controle: abas, lista, botão de forjar, rodapé
  o.bringToTop(forgeBtn);o.bringToTop(yesBtn);o.bringToTop(noBtn);for(const b of[o.list.find(x=>x.type==="Text"&&/^(CONSERTAR|REPAIR|REPARAR)$/.test(x.text)),swBtn,cBtn])b&&o.bringToTop(b);
  this.__fixScroll?.(o);
  this.panel=o;
  showRow(sel);
  paintRight();
  setConfirm(!1);
  // abrir já com o foco na primeira peça da lista
  if(this.__fn){const k=this.__fn.items.indexOf(rowsUi[0]?.z);k>=0&&(this.__fn.sel=k,this.__fnDraw())}
  fnHook();
}
