/* ══ Heróis andando para cima e para baixo ═══════════════════════════════════════════════════
   Folha extra "<classe>-pack-t<n>-dirs.png" (128×128 por quadro), 4 linhas × c colunas (13 na versão atual; 9 nas antigas):
   linha 0 de frente (descendo), 1 de costas (subindo), 2 diagonal de frente (↘), 3 diagonal de costas (↗);
   coluna 0 parado, colunas 1… caminhada (n[linha] quadros: 6 na 1ª versão, 8 no prompt v2). As diagonais para a esquerda usam o espelho.
   Ataque, esquiva, magia, dano, guarda e morte continuam com o desenho de perfil.
   p216.50: caminhadas refeitas e CORRIDA para baixo, para cima e nas diagonais: as folhas têm 8 linhas (4…7 = as
   mesmas direções correndo, usadas quando a força do movimento passa de 60%, como no perfil). Folhas antigas de
   4 linhas (armaduras únicas, cabeça descoberta) continuam andando. scripts/build_herois_dirs.py.
   p216.31: Guerreiro novo (PixelLab) com uma folha por camada de armadura (warrior-pack-t<n>-dirs.png).
   p216.28: diagonais ligadas (↘ linha 2, ↗ linha 3; para a esquerda espelha).
   p216.27: religado só para a Araí e o Druida novos (PixelLab), uma folha "<classe>-pack-dirs.png" para todas as
   camadas (f); feita por scripts/build_herois_dirs.py. */
const __HDIRS={warrior:{t:[0,1,2,3,4],n:[8,8,8,8,8,8,8,8],c:9},druid:{t:[0,1,2,3,4],n:[8,8,8,8,8,8,8,8],c:9,f:"druid-pack-dirs.png"},shaman:{t:[0,1,2,3,4],n:[8,8,8,8,8,8,8,8],c:9,f:"shaman-pack-dirs.png"},mage:{t:[0,1,2,3,4],n:[8,8,8,8,8,8,8,8],c:9,f:"mage-pack-dirs.png"},archer:{t:[0,1,2,3,4],n:[8,8,8,8,8,8,8,8],c:9,f:"archer-pack-dirs.png"},necromancer:{t:[0,1,2,3,4],n:[8,8,8,8,8,8,8,8],c:9,f:"necromancer-pack-dirs.png"},rogue:{t:[0,1,2,3,4],n:[8,8,8,8,8,8,8,8],c:9,f:"rogue-pack-dirs.png"},berserker:{t:[0,1,2,3,4],n:[8,8,8,8,8,8,8,8],c:9,f:"berserker-pack-dirs.png"},hunter:{t:[0,1,2,3,4],n:[8,8,8,8,8,8,8,8],c:9,f:"hunter-pack-dirs.png"}};
{const P0=bo.prototype.preload;bo.prototype.preload=function(){const r=P0.apply(this,arguments);try{const L=this.load,op=L.path;L.setPath("");
 for(const[c,o]of Object.entries(__HDIRS))for(const t of o.t){const k=`mk4b-${c}-t${t}-dirs`;this.textures.exists(k)||L.spritesheet(k,`assets/pixel-art/characters/${o.f??`${c}-pack-t${t}-dirs.png`}`,{frameWidth:128,frameHeight:128})}L.setPath(op)}catch(e){}return r}}
{const U0=Qe.prototype.update;Qe.prototype.update=function(i,t){const r=U0.apply(this,arguments);try{const m=this.mk2;if(!m||this.deadPose||window.__noHeroDirs)return r;
 let key=this.__dirK&&this.scene.textures.exists(this.__dirK)?this.__dirK:`${this.animPrefix}-dirs`;/* __dirK: herói morador do Refúgio (rotina-refugio.js) *//* p216.106: o herói do Refúgio usa a folha base (mk4b-<classe>), sem camada: cai na folha de direções da camada 0 */if(!this.scene.textures.exists(key)&&/^mk4b-[a-z]+$/.test(this.animPrefix))key=`${this.animPrefix}-t0-dirs`;if(!this.scene.textures.exists(key))key=__hdFall(this.scene.textures,this.animPrefix,"-dirs");if(!key){this.__hd=null;return r}
 const busy=this.attackState==="attack"||this.__skBusy||!!this.__skA||(t?.dashTimer??0)>0||this.castTimer>0||this.hurtAnimT>0||!!t?.guarding;if(busy){return r}
 const vx=t?.body?.velocity.x??0,vy=t?.body?.velocity.y??0,sp=Math.hypot(vx,vy),C=this.container;
 if(sp>20){const ax=Math.abs(vx)/sp,ay=Math.abs(vy)/sp,pr=this.__hd?.row,h=.07;
  /* troca de direção com folga, para não ficar piscando entre perfil/diagonal/frente no analógico */
  /* p216.28: de frente/costas (quase vertical), diagonais (entre ~22° e ~67° da vertical) e perfil (quase horizontal) */
  const wasV=pr===0||pr===1,wasD=pr===2||pr===3,vert=ax<(wasV?.38+h:.38),side=ax>(wasD?.92+h:pr==null?.92:.92-h),dg=!vert&&!side;
  /* soltar uma das duas teclas da diagonal dá um instante de lado: só vira perfil se durar mais de 0,12 s —
     mas só vindo da diagonal e para o MESMO lado; mudou de lado (ou vinha de frente/costas) vira na hora (p216.29) */
  if(side){this.__hdS=(this.__hdS||0)+i;if(!wasD||Math.sign(vx)!==this.__hd.sg||this.__hdS>.12){this.__hd=null;this.lastSideSign=Math.sign(vx)||this.lastSideSign;C.setScale(this.lastSideSign*Math.abs(C.scaleX),C.scaleY);return r}}
  else{this.__hdS=0;
  const row=vy>0?(dg?2:0):(dg?3:1),sg=dg?(vx<0?-1:1):(this.lastSideSign??1);row!==pr&&(this.__hdD=0);this.__hd={row,sg}}}
 else if(!this.__hd)return r;
 /* p216.428: a folha da Araí ganhou frente e costas-diagonal de verdade (8 quadros em todas as linhas) */
 const CF=__HDIRS[this.animPrefix.replace(/^mk4b-/,"").replace(/-.*$/,"")],NC=CF?.c??9,mr=t?.moveRatio!=null&&!((t?.dashTimer??0)>0)?t.moveRatio:Math.min(1,Math.max(0,(sp-150)/120)),
  /* p216.50: correndo (mesma regra do perfil: força do movimento > 60%) usa as linhas 4…7, se a folha tiver */
  run=sp>20&&mr>.6&&this.scene.textures.get(key).frameTotal-1>=8*NC,row=this.__hd.row+(run?4:0),{sg}=this.__hd,N=CF?.n?.[row]??6;
 /* um quadro a cada ~11 px andados (~14 quadros/s na velocidade normal); o desenho já tem o sobe-e-desce do corpo */
 sp>20?(this.__hdD=(this.__hdD??0)+sp*i):(this.__hdD=0);const k=Math.floor(this.__hdD/((run?16:11)*8/N))%N,
  /* p216.428: parado de frente, de costas ou na diagonal também respira (linha 8 da folha: 2 quadros por direção) */
  sop=sp<=20&&this.scene.textures.get(key).frameTotal-1>=9*NC,fr=sp>20?row*NC+1+k:sop?8*NC+row*2+(((this.__hdI=(this.__hdI??0)+i)%1.5)>.75?1:0):row*NC;sp>20&&(this.__hdI=0);
 m.anims.stop();m.setTexture(key,fr);m.y=this.__hdY||0;this.lastSideSign=sg;C.setScale(sg*Math.abs(C.scaleX),C.scaleY);
 /* poeira no momento em que o pé toca o chão (quadro 1 e metade do ciclo) */
 if(sp>20&&k!==this.__hdK&&(k===0||k===Math.round(N/2)))this.scene.effectsRef?.burstTinted(t.x+(k?4:-4),t.y+12,9076582,2);this.__hdK=sp>20?k:-1}catch(e){}return r}}

/* p216.255: folha de direções que ainda não existe (cores de armadura, forja, variantes raras e lendárias são pintadas
   aos poucos depois de vestir; armadura única recarregando) → usa a folha de onde ela é pintada, em vez de deixar o herói
   deslizando de perfil para cima/baixo. "…-nh" (lendária) tenta antes a cabeça descoberta da classe. */
function __hdFall(T,p,suf){if(!p)return null;if(T.exists(p+suf))return p+suf;const m=/^mk4b-([a-z]+)/.exec(p);if(!m)return null;
 if(/-nh(-|$)/.test(p)&&T.exists(`mk4b-${m[1]}-nh${suf}`))return`mk4b-${m[1]}-nh${suf}`;
 for(let q=p.replace(/-[^-]+$/,"");q.length>m[0].length;q=q.replace(/-[^-]+$/,""))if(T.exists(q+suf))return q+suf;
 return T.exists(`mk4b-${m[1]}-t0${suf}`)?`mk4b-${m[1]}-t0${suf}`:null}

/* p216.428: a folha das direções do herói entra junto com a fase (antes era pedida só no primeiro quadro: por 1 a 2 s ele
   andava para cima e para baixo com o desenho de lado) */
{const P0=Sd.prototype.preload;Sd.prototype.preload=function(){const r=P0?.apply(this,arguments);try{const c=String(this.sys.settings.data?.classId||this.classId||"").toLowerCase();typeof __mmNeed==="function"&&__MM.cls.includes(c)&&__mmNeed(this,c)}catch(e){}return r}}
/* ferramenta interna (não aparece no jogo): __dirAudit.lista() diz, para cada folha em memória, quais direções existem e quantos quadros diferentes cada
   linha tem; __dirAudit.ver(cena, folha, linha) desenha a linha em laço ao lado do herói. A página completa fica em ferramentas/animacoes.html. */
try{window.__dirAudit={D:__HDIRS,lista(T=window.__DED_GAME.textures){return T.getTextureKeys().filter(k=>/^mk4b-.*-dirs$/.test(k)).map(k=>({k,linhas:Math.floor((T.get(k).frameTotal-1)/9)}))},cai:(p)=>__hdFall(window.__DED_GAME.textures,p,"-dirs")}}catch(e){}

/* p216.428: trocar de armadura parado de frente ou de costas: o quadro da folha de direções não existe na de perfil */
{const K0=Qe.prototype.setSkin;Qe.prototype.setSkin=function(i){try{const m=this.mk2;m&&i&&this.animPrefix!==i.sheet&&/-dirs$/.test(m.texture.key)&&this.scene.textures.exists(this.animPrefix)&&m.setTexture(this.animPrefix,0)}catch(e){}return K0.apply(this,arguments)}}
