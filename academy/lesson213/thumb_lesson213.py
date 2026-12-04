import sys; sys.path.insert(0,'/home/claude/osi'); sys.path.insert(0,'/home/claude/academy/common')
import theme
from engine import *
GRN=(120,230,162); AMB=(245,189,66); VIO_=(176,140,255); RED=(255,110,110); BLU=(96,176,255)
from PIL import Image, ImageDraw
im=theme.backdrop().resize((1370,720)).convert('RGBA'); d=ImageDraw.Draw(im)
d.rounded_rectangle([50,40,980,100],radius=14,fill=BLU); d.text((72,50),'CLOUD SECURITY  ·  MASTERY LAB 213',font=F('b',30),fill=(8,24,26))
d.text((50,125),'FIX THE',font=F('x',100),fill=(255,255,255)); d.text((50,240),'EXPOSED NETWORK',font=F('x',84),fill=BLU)
steps=[('ROUTE',VIO_),('FIREWALL',AMB),('PUBLIC DATA',RED),('IAM',BLU)]
for i,(t,c) in enumerate(steps):
    x=50+(i%2)*420; y=380+(i//2)*130
    d.rounded_rectangle([x,y,x+400,y+110],radius=24,fill=PANEL,outline=c,width=7); d.text((x+24,y+26),t,font=F('x',48),fill=c)
d.rounded_rectangle([50,650,874,705],radius=14,fill=PANEL,outline=(255,255,255),width=3); d.text((72,656),'5 faults, 1 score, then clean up',font=F('b',32),fill=(255,255,255))
d.rounded_rectangle([930,285,1330,445],radius=24,fill=PANEL,outline=GRN,width=6); d.text((955,300),'0 → 5',font=F('x',84),fill=GRN); d.text((955,395),'of 5 checks',font=F('b',30),fill=(255,255,255))
d.rounded_rectangle([930,480,1330,670],radius=24,fill=PANEL,outline=AMB,width=6); d.text((955,500),'FREE',font=F('x',90),fill=AMB); d.text((955,605),'then deleted',font=F('b',30),fill=(255,255,255))
im.convert('RGB').save('/home/claude/academy/lesson213/thumb.jpg',quality=92); print('ok')
