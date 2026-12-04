import sys; sys.path.insert(0,'/home/claude/osi'); sys.path.insert(0,'/home/claude/academy/common')
import theme
from engine import *
GRN=(120,230,162); AMB=(245,189,66); VIO_=(176,140,255); RED=(255,110,110); BLU=(96,176,255)
from PIL import Image, ImageDraw
im=theme.backdrop().resize((1370,720)).convert('RGBA'); d=ImageDraw.Draw(im)
d.rounded_rectangle([50,40,900,100],radius=14,fill=BLU); d.text((72,50),'AZURE ENGINEERING  ·  LESSON 208',font=F('b',30),fill=(8,24,26))
d.text((50,140),'FIX AZURE',font=F('x',100),fill=(255,255,255)); d.text((50,260),'FAILURES',font=F('x',100),fill=RED)
d.rounded_rectangle([50,430,450,540],radius=26,fill=PANEL,outline=AMB,width=7); d.text((72,442),'IDENTITY',font=F('x',52),fill=AMB); d.text((72,505),'the wrong role',font=F('b',24),fill=(255,255,255))
d.rounded_rectangle([474,430,874,540],radius=26,fill=PANEL,outline=VIO_,width=7); d.text((496,442),'NETWORK',font=F('x',52),fill=VIO_); d.text((496,505),'NSG rules',font=F('b',24),fill=(255,255,255))
d.rounded_rectangle([50,570,874,670],radius=18,fill=PANEL,outline=BLU,width=5); d.text((78,586),'COMPUTE  +  DEPLOYMENT',font=F('b',44),fill=BLU)
d.rounded_rectangle([930,60,1330,250],radius=24,fill=PANEL,outline=GRN,width=6); d.text((955,78),'METHOD',font=F('b',30),fill=GRN); d.text((955,125),'5 STEPS',font=F('x',60),fill=(255,255,255)); d.text((955,205),'read, find, fix',font=F('b',30),fill=(255,255,255))
d.rounded_rectangle([930,285,1330,445],radius=24,fill=PANEL,outline=AMB,width=6); d.text((955,305),'LAB',font=F('x',90),fill=AMB); d.text((955,395),'5 faults, scored',font=F('b',30),fill=(255,255,255))
d.rounded_rectangle([930,480,1330,670],radius=24,fill=PANEL,outline=RED,width=6); d.text((955,500),'REAL',font=F('x',80),fill=RED); d.text((955,605),'Azure portal demos',font=F('b',30),fill=(255,255,255))
im.convert('RGB').save('/home/claude/academy/lesson208/thumb.jpg',quality=92); print('ok')
