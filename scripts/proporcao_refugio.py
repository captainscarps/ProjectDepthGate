#!/usr/bin/env python3
"""Mesma regra do proporcao.py para o Refúgio e os NPCs antigos: acha a cabeça em cada quadro (andar, trabalhar, falar) e só ela encolhe. --ok grava."""
import sys,json,glob,os,hashlib,numpy as np
from PIL import Image,ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import proporcao as P
N='assets/pixel-art/npc/';V='assets/pixel-art/valdrak/npc/'
G=[(N+'alline.png',120,180,0,37,.76),(N+'farias.png',192,192,0,37,.82),(N+'ferreiro.png',192,192,0,39,.8),(N+'maria.png',192,192,0,41,.76),(N+'sarah.png',128,128,0,27,.76),(N+'ziel.png',128,192,0,36,.88),(N+'aprendiz.png',92,66,0,17,.8)]
G+=[(N+f'elf-{i}.png',128,128,0,19,.76) for i in(1,2,3)]+[(N+f'peasant-{i}.png',128,128,0,19,.76) for i in(1,2,3,4)]
for f in sorted(glob.glob(V+'*.png')):
    b=os.path.basename(f)
    if 'menino' in b: continue
    G.append((f,128,128,0,17 if 'rapaz' in b else 19,.8 if 'rapaz' in b else .76))
def casa(a,t,ta,x0,y0,R):
    H,W=t.shape[:2]; best=(1e9,x0,y0); L=[(dx,dy) for dy in range(-R//2,R+1) for dx in range(-R,R+1)]
    p=np.pad(a.astype(np.float32),((R*2,R*2),(R*2,R*2),(0,0)))
    pes=ta.sum()
    for dx,dy in L:
        y,x=y0+dy+2*R,x0+dx+2*R
        if y<0 or x<0 or y+H>p.shape[0] or x+W>p.shape[1]: continue
        q=p[y:y+H,x:x+W]; e=(np.abs(q-t).sum(-1)*ta).sum()/pes+.25*(abs(dx)+abs(dy))
        if e<best[0]: best=(e,x0+dx,y0+dy)
    return best
if __name__=='__main__':
    M=json.load(open(P.MARCA)); prev=[]
    for f,w,h,k0,ch,k in G:
        if M.get(f)==hashlib.md5(open(f,'rb').read()).hexdigest() and '--x' not in sys.argv: continue
        A=np.array(Image.open(f).convert('RGBA')); c=A.shape[1]//w; b=A[k0//c*h:k0//c*h+h,k0%c*w:k0%c*w+w].copy(); t=P.topo(b); r=b[t:t+int(ch*.6),:,3]>0; xs=np.nonzero(r)[1]; cx=float(np.median(xs)); hw=min(ch*.62,max(cx-np.percentile(xs,2),np.percentile(xs,98)-cx)+1.5)
        x0,x1=max(0,int(cx-hw)),min(w,int(cx+hw)+1); T=b[t:t+ch,x0:x1].astype(np.float32); ta=np.where(T[...,3]>0,1.,.25); R=max(8,h//9); ruim=0; n=0
        for j in range(A.shape[0]//h*c):
            q=A[j//c*h:j//c*h+h,j%c*w:j%c*w+w]
            if not q[...,3].any(): continue
            e,x,y=casa(q,T,ta,x0,t,R); n+=1
            if e>250: # pose diferente (costas, abaixado): topo do desenho
                ruim+=1; ys=np.nonzero(q[...,3].any(1))[0]
                if ys[-1]-ys[0]<h*.3: continue
                y=ys[0]; x=int(np.median(np.nonzero(q[y:y+ch//2,:,3])[1])-(cx-x0))
            A[j//c*h:j//c*h+h,j%c*w:j%c*w+w]=P.cabeca(q.copy(),y+ch,x+(cx-x0),hw,k)
        g=Image.fromarray(A); o=f if '--ok' in sys.argv else '/tmp/audi/hx/'+f.replace('/','_'); os.makedirs('/tmp/audi/hx',exist_ok=True); (g.quantize(256,method=Image.FASTOCTREE,dither=Image.NONE)).save(o,optimize=True); print(os.path.basename(f),n,'pose diferente',ruim)
        if o==f: M[f]=hashlib.md5(open(f,'rb').read()).hexdigest()
    '--ok' in sys.argv and json.dump(M,open(P.MARCA,'w'),indent=1)
