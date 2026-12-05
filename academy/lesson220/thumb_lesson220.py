import sys; sys.path.insert(0,'/home/claude/osi'); sys.path.insert(0,'/home/claude/academy/common')
import theme
from engine import *
GRN=(120,230,162); AMB=(245,189,66); VIO_=(176,140,255); RED=(255,110,110); BLU=(96,176,255)
from PIL import Image, ImageDraw
im=theme.backdrop().resize((1370,720)).convert('RGBA'); d=ImageDraw.Draw(im)
d.rounded_rectangle([50,40,860,100],radius=14,fill=RED); d.text((72,50),'ANSIBLE  ·  LESSON 220',font=F('b',30),fill=(8,24,26))
d.text((50,125),'PLAYBOOKS',font=F('x',92),fill=(255,255,255)); d.text((50,245),'TASKS + HANDLERS',font=F('x',70),fill=RED)
for i,(t,c) in enumerate([('VARIABLES',BLU),('TEMPLATES',AMB),('HANDLERS',GRN),('--CHECK',VIO_)]):
    x=50+(i%2)*420; y=400+(i//2)*120
    d.rounded_rectangle([x,y,x+400,y+100],radius=24,fill=PANEL,outline=c,width=7); d.text((x+22,y+28),t,font=F('x',34),fill=c)
d.rounded_rectangle([50,650,874,705],radius=14,fill=PANEL,outline=(255,255,255),width=3); d.text((72,656),'Real run, twice',font=F('b',32),fill=(255,255,255))
d.rounded_rectangle([930,285,1330,445],radius=24,fill=PANEL,outline=AMB,width=6); d.text((955,300),'changed=3',font=F('x',58),fill=AMB); d.text((955,395),'run 1',font=F('b',30),fill=(255,255,255))
d.rounded_rectangle([930,480,1330,670],radius=24,fill=PANEL,outline=GRN,width=6); d.text((955,500),'changed=0',font=F('x',58),fill=GRN); d.text((955,605),'run 2',font=F('b',30),fill=(255,255,255))
im.convert('RGB').save('/home/claude/academy/lesson220/thumb.jpg',quality=92); print('ok')
