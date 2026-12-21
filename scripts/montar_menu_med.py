#!/usr/bin/env python3
"""Montagem do conceito do menu medieval da Sarah (peças do PixelLab em scripts/art-src/loja-med) → /tmp/lojas/menu_pixellab.png"""
from PIL import Image, ImageDraw, ImageFont
import os
S='scripts/art-src/loja-med/'
def ld(n):
    p=Image.open(S+n+'.png').convert('RGBA'); return p.crop(p.getbbox())
def nine(img,w,h,b):
    W,H=img.size; o=Image.new('RGBA',(w,h))
    xs=[(0,b,0,b),(b,W-b,b,w-b),(W-b,W,w-b,w)]; ys=[(0,b,0,b),(b,H-b,b,h-b),(H-b,H,h-b,h)]
    for sx0,sx1,dx0,dx1 in xs:
        for sy0,sy1,dy0,dy1 in ys:
            o.alpha_composite(img.crop((sx0,sy0,sx1,sy1)).resize((dx1-dx0,dy1-dy0),Image.NEAREST),(dx0,dy0))
    return o
PX=lambda s:ImageFont.truetype('assets/fonts/PixelifySans.ttf',s)
INK=(52,34,22); GOLD=(236,196,96)
bg=Image.open('/tmp/lojas/sarah.png').convert('RGBA'); bg.alpha_composite(Image.new('RGBA',bg.size,(8,5,3,120)))
bg.alpha_composite(nine(ld('moldura'),262,122,20),(8,24))
d=ImageDraw.Draw(bg)
items=[('Vida',9,'i-vida'),('Escudo',14,'i-escudo'),('Fúria',12,'i-furia'),('Arcana',15,'i-arcana')]
carta=ld('carta').resize((54,66),Image.NEAREST); sel=ld('carta-sel').resize((54,66),Image.NEAREST)
for i,(n,p,ic) in enumerate(items):
    x=22+i*60; y=54
    bg.alpha_composite(sel if i==0 else carta,(x,y)); icon=ld(ic); bg.alpha_composite(icon,(x+27-icon.width//2,y+11))
    d=ImageDraw.Draw(bg); d.text((x+27-d.textlength(n,font=PX(9))/2,y+36),n,font=PX(9),fill=INK)
    tw=d.textlength(str(p),font=PX(9)); sx=x+27-(tw+9)/2
    d.polygon([(sx,y+50),(sx+3,y+46),(sx+6,y+50),(sx+3,y+54)],fill=(150,80,210)); d.text((sx+9,y+45),str(p),font=PX(9),fill=INK)
pl=ld('placa'); bg.alpha_composite(pl,(72,-16)); d=ImageDraw.Draw(bg)
t="BOTICA DA SARAH"; d.text((72+pl.width//2-d.textlength(t,font=PX(10))/2,13),t,font=PX(10),fill=GOLD)
bg.alpha_composite(nine(ld('detalhe'),108,126,12),(274,20)); d=ImageDraw.Draw(bg)
X=292
d.text((X,34),"Poção de Vida",font=PX(10),fill=INK); d.line((X,47,X+72,47),fill=(120,90,55))
bg.alpha_composite(ld('i-vida'),(X,52)); d.text((X+26,54),"Cura muita",font=PX(8),fill=INK); d.text((X+26,64),"vida.",font=PX(8),fill=INK)
d.text((X,86),"Qtd.",font=PX(8),fill=INK); d.text((X+30,84),"-  1  +",font=PX(10),fill=INK)
d.text((X,99),"Total",font=PX(8),fill=INK); d.polygon([(X+36,104),(X+39,100),(X+42,104),(X+39,108)],fill=(150,80,210)); d.text((X+46,98),"9",font=PX(10),fill=INK)
bg.alpha_composite(nine(ld('botao'),76,26,10),(X-4,110)); d=ImageDraw.Draw(bg)
t="COMPRAR"; d.text((X+34-d.textlength(t,font=PX(9))/2,117),t,font=PX(9),fill=GOLD)
bg.alpha_composite(ld('lacre'),(354,108))
bg.alpha_composite(nine(ld('fala'),372,56,14),(6,154)); d=ImageDraw.Draw(bg)
pt=Image.open('assets/pixel-art/npc/herborista-p-smug.png').convert('RGBA')
bg.alpha_composite(pt.crop((14,16,114,96)).resize((50,40),Image.NEAREST),(18,164))
d.text((78,167),"SARAH",font=PX(10),fill=GOLD); d.text((78,182),"A dourada protege, mas não dura. Use na hora certa.",font=PX(8),fill=(236,226,204))
bg.resize((1152,648),Image.NEAREST).convert('RGB').save('/tmp/lojas/menu_pixellab.png')
