import sys; sys.path.insert(0,'/home/claude/osi'); sys.path.insert(0,'/home/claude/academy/common')
import theme
from engine import *
GRN=(120,230,162); AMB=(245,189,66); VIO_=(176,140,255); RED=(255,110,110); BLU=(96,176,255)
from PIL import Image, ImageDraw
im=theme.backdrop().resize((1370,720)).convert('RGBA'); d=ImageDraw.Draw(im)
d.rounded_rectangle([50,40,860,100],radius=14,fill=BLU); d.text((72,50),'CLOUD SECURITY  ·  LESSON 211',font=F('b',30),fill=(8,24,26))
d.text((50,130),'LEAST',font=F('x',100),fill=(255,255,255)); d.text((50,245),'PRIVILEGE',font=F('x',100),fill=BLU)
d.rounded_rectangle([50,400,450,520],radius=26,fill=PANEL,outline=GRN,width=7); d.text((72,412),'IAM ROLE',font=F('x',50),fill=GRN); d.text((72,478),'no keys in code',font=F('b',24),fill=(255,255,255))
d.rounded_rectangle([474,400,874,520],radius=26,fill=PANEL,outline=VIO_,width=7); d.text((496,412),'SECRETS',font=F('x',50),fill=VIO_); d.text((496,478),'encrypted',font=F('b',24),fill=(255,255,255))
d.rounded_rectangle([50,550,874,670],radius=18,fill=PANEL,outline=AMB,width=5); d.text((78,566),'1 ACTION  ·  1 BUCKET',font=F('x',54),fill=AMB)
d.rounded_rectangle([930,60,1330,250],radius=24,fill=PANEL,outline=GRN,width=6); d.text((955,78),'BUILD IT',font=F('b',30),fill=GRN); d.text((955,125),'LIVE',font=F('x',70),fill=(255,255,255)); d.text((955,205),'real AWS console',font=F('b',30),fill=(255,255,255))
d.rounded_rectangle([930,285,1330,445],radius=24,fill=PANEL,outline=AMB,width=6); d.text((955,305),'FREE',font=F('x',90),fill=AMB); d.text((955,395),'then deleted',font=F('b',30),fill=(255,255,255))
d.rounded_rectangle([930,480,1330,670],radius=24,fill=PANEL,outline=RED,width=6); d.text((955,500),'NO',font=F('x',70),fill=RED); d.text((955,575),'ADMIN',font=F('x',70),fill=RED)
im.convert('RGB').save('/home/claude/academy/lesson211/thumb.jpg',quality=92); print('ok')
