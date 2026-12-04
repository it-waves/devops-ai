import sys; sys.path.insert(0,'/home/claude/osi'); sys.path.insert(0,'/home/claude/academy/common')
import theme
from engine import *
GRN=(120,230,162); AMB=(245,189,66); VIO_=(176,140,255); RED=(255,110,110)
from PIL import Image, ImageDraw
im=theme.backdrop().resize((1370,720)).convert('RGBA'); d=ImageDraw.Draw(im)
d.rounded_rectangle([50,40,900,100],radius=14,fill=ACC); d.text((72,50),'AWS ENGINEERING  ·  LESSON 203',font=F('b',30),fill=(8,24,26))
d.text((50,150),'TROUBLESHOOT',font=F('x',90),fill=(255,255,255)); d.text((50,270),'AWS FAILURES',font=F('x',90),fill=GRN)
d.rounded_rectangle([50,440,450,540],radius=26,fill=PANEL,outline=VIO_,width=7); d.text((78,466),'IAM DENIED',font=F('x',42),fill=VIO_)
d.rounded_rectangle([474,440,874,540],radius=26,fill=PANEL,outline=AMB,width=7); d.text((502,466),'NETWORK',font=F('x',44),fill=AMB)
d.rounded_rectangle([50,570,874,670],radius=18,fill=PANEL,outline=ACC,width=5); d.text((78,586),'+ MASTERY LAB: 5 OF 5',font=F('b',46),fill=ACC)
d.rounded_rectangle([930,60,1330,250],radius=24,fill=PANEL,outline=GRN,width=6); d.text((955,78),'5-STEP METHOD',font=F('b',32),fill=GRN); d.text((955,125),'FIX IT',font=F('x',66),fill=(255,255,255)); d.text((955,200),'read, check, test',font=F('b',28),fill=GRN)
d.rounded_rectangle([930,285,1330,445],radius=24,fill=PANEL,outline=VIO_,width=6); d.text((955,305),'COMPUTE',font=F('x',40),fill=VIO_); d.text((955,370),'+ DEPLOYMENT',font=F('b',34),fill=(255,255,255))
d.rounded_rectangle([930,480,1330,670],radius=24,fill=PANEL,outline=RED,width=6); d.text((955,500),'SCORED',font=F('x',60),fill=RED); d.text((955,590),'lab with check.sh',font=F('b',30),fill=(255,255,255))
im.convert('RGB').save('/home/claude/academy/lesson203/thumb.jpg',quality=92); print('ok')
