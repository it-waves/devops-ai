import sys; sys.path.insert(0,'/home/claude/osi'); sys.path.insert(0,'/home/claude/academy/common')
import theme
from engine import *
GRN=(120,230,162); AMB=(245,189,66); VIO_=(176,140,255); RED=(255,110,110); BLU=(96,176,255)
from PIL import Image, ImageDraw
im=theme.backdrop().resize((1370,720)).convert('RGBA'); d=ImageDraw.Draw(im)
d.rounded_rectangle([50,40,900,100],radius=14,fill=BLU); d.text((72,50),'CLOUD NETWORKING  ·  LESSON 212',font=F('b',30),fill=(8,24,26))
d.text((50,125),'TROUBLESHOOT',font=F('x',96),fill=(255,255,255)); d.text((50,235),'THE NETWORK',font=F('x',96),fill=BLU)
steps=[('1  DNS',BLU),('2  ROUTE',VIO_),('3  FIREWALL',AMB),('4  TLS',GRN)]
for i,(t,c) in enumerate(steps):
    x=50+(i%2)*420; y=380+(i//2)*130
    d.rounded_rectangle([x,y,x+400,y+110],radius=24,fill=PANEL,outline=c,width=7); d.text((x+24,y+22),t,font=F('x',52),fill=c)
d.rounded_rectangle([50,650,874,705],radius=14,fill=PANEL,outline=(255,255,255),width=3); d.text((72,656),'check in order, stop guessing',font=F('b',32),fill=(255,255,255))
d.rounded_rectangle([930,60,1330,250],radius=24,fill=PANEL,outline=RED,width=6); d.text((955,78),'FIX',font=F('b',30),fill=RED); d.text((955,120),'SSH',font=F('x',70),fill=(255,255,255)); d.text((955,200),'open to 0.0.0.0/0',font=F('b',28),fill=RED)
d.rounded_rectangle([930,285,1330,445],radius=24,fill=PANEL,outline=GRN,width=6); d.text((955,305),'REAL',font=F('x',70),fill=GRN); d.text((955,385),'AWS console',font=F('b',32),fill=(255,255,255))
d.rounded_rectangle([930,480,1330,670],radius=24,fill=PANEL,outline=AMB,width=6); d.text((955,500),'FREE',font=F('x',90),fill=AMB); d.text((955,605),'then deleted',font=F('b',30),fill=(255,255,255))
im.convert('RGB').save('/home/claude/academy/lesson212/thumb.jpg',quality=92); print('ok')
