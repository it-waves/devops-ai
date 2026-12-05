import sys; sys.path.insert(0,'/home/claude/osi'); sys.path.insert(0,'/home/claude/academy/common')
import theme
from engine import *
GRN=(120,230,162); AMB=(245,189,66); VIO_=(176,140,255); RED=(255,110,110); BLU=(96,176,255)
from PIL import Image, ImageDraw
im=theme.backdrop().resize((1370,720)).convert('RGBA'); d=ImageDraw.Draw(im)
d.rounded_rectangle([50,40,860,100],radius=14,fill=VIO_); d.text((72,50),'TERRAFORM  ·  LESSON 214',font=F('b',30),fill=(8,24,26))
d.text((50,125),'INFRASTRUCTURE',font=F('x',84),fill=(255,255,255)); d.text((50,235),'AS CODE',font=F('x',120),fill=VIO_)
steps=[('PROVIDERS',BLU),('RESOURCES',AMB),('VARIABLES',GRN),('FMT + VALIDATE',RED)]
for i,(t,c) in enumerate(steps):
    x=50+(i%2)*420; y=400+(i//2)*120
    d.rounded_rectangle([x,y,x+400,y+100],radius=24,fill=PANEL,outline=c,width=7); d.text((x+24,y+24),t,font=F('x',38),fill=c)
d.rounded_rectangle([50,650,874,705],radius=14,fill=PANEL,outline=(255,255,255),width=3); d.text((72,656),'Real commands: init, plan, apply',font=F('b',32),fill=(255,255,255))
d.rounded_rectangle([930,285,1330,445],radius=24,fill=PANEL,outline=GRN,width=6); d.text((955,300),'1 FILE',font=F('x',70),fill=GRN); d.text((955,395),'1 command',font=F('b',30),fill=(255,255,255))
d.rounded_rectangle([930,480,1330,670],radius=24,fill=PANEL,outline=AMB,width=6); d.text((955,500),'FREE',font=F('x',90),fill=AMB); d.text((955,605),'no cloud needed',font=F('b',30),fill=(255,255,255))
im.convert('RGB').save('/home/claude/academy/lesson214/thumb.jpg',quality=92); print('ok')
