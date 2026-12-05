import sys; sys.path.insert(0,'/home/claude/osi'); sys.path.insert(0,'/home/claude/academy/common')
import theme
from engine import *
GRN=(120,230,162); AMB=(245,189,66); VIO_=(176,140,255); RED=(255,110,110); BLU=(96,176,255)
from PIL import Image, ImageDraw
im=theme.backdrop().resize((1370,720)).convert('RGBA'); d=ImageDraw.Draw(im)
d.rounded_rectangle([50,40,860,100],radius=14,fill=RED); d.text((72,50),'SECRETS  ·  LESSON 224',font=F('b',30),fill=(8,24,26))
d.text((50,125),'DELETED',font=F('x',86),fill=(255,255,255)); d.text((50,245),'IS NOT GONE',font=F('x',74),fill=RED)
for i,(t,c) in enumerate([('PASSWORDS',RED),('TOKENS',AMB),('KEYS',BLU),('GIT HISTORY',VIO_)]):
    x=50+(i%2)*420; y=400+(i//2)*120
    d.rounded_rectangle([x,y,x+400,y+100],radius=24,fill=PANEL,outline=c,width=7); d.text((x+22,y+28),t,font=F('x',32),fill=c)
d.rounded_rectangle([50,650,874,705],radius=14,fill=PANEL,outline=(255,255,255),width=3); d.text((72,656),'Real git + real scanner',font=F('b',32),fill=(255,255,255))
d.rounded_rectangle([930,285,1330,445],radius=24,fill=PANEL,outline=RED,width=6); d.text((955,300),'git log -S',font=F('x',46),fill=RED); d.text((955,380),'still finds it',font=F('b',30),fill=(255,255,255))
d.rounded_rectangle([930,480,1330,670],radius=24,fill=PANEL,outline=GRN,width=6); d.text((955,500),'detect-secrets',font=F('x',40),fill=GRN); d.text((955,605),'catches it',font=F('b',30),fill=(255,255,255))
im.convert('RGB').save('/home/claude/academy/lesson224/thumb.jpg',quality=92); print('ok')
