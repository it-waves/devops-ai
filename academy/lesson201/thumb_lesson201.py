import sys; sys.path.insert(0,'/home/claude/osi'); sys.path.insert(0,'/home/claude/academy/common')
import theme
from engine import *
GRN=(120,230,162); AMB=(245,189,66); VIO_=(176,140,255)
from PIL import Image, ImageDraw
im=theme.backdrop().resize((1370,720)).convert('RGBA'); d=ImageDraw.Draw(im)
d.rounded_rectangle([50,40,900,100],radius=14,fill=ACC); d.text((72,50),'AWS ENGINEERING  ·  LESSON 201',font=F('b',30),fill=(8,24,26))
d.text((50,150),'LOAD BALANCER',font=F('x',84),fill=(255,255,255)); d.text((50,270),'+ DNS + HTTPS',font=F('x',96),fill=GRN)
d.rounded_rectangle([50,440,450,540],radius=26,fill=PANEL,outline=VIO_,width=7); d.text((78,466),'ALB',font=F('x',44),fill=VIO_)
d.rounded_rectangle([474,440,874,540],radius=26,fill=PANEL,outline=AMB,width=7); d.text((502,466),'ROUTE 53',font=F('x',40),fill=AMB)
d.rounded_rectangle([50,570,874,670],radius=18,fill=PANEL,outline=ACC,width=5); d.text((78,596),'+ DOCKER IMAGES IN ECR',font=F('b',44),fill=ACC)
d.rounded_rectangle([930,60,1330,250],radius=24,fill=PANEL,outline=GRN,width=6); d.text((955,78),'ACM',font=F('b',32),fill=GRN); d.text((955,125),'FREE TLS',font=F('x',60),fill=(255,255,255)); d.text((955,200),'the padlock',font=F('b',28),fill=GRN)
d.rounded_rectangle([930,285,1330,445],radius=24,fill=PANEL,outline=VIO_,width=6); d.text((955,305),'TARGET GROUP',font=F('x',36),fill=VIO_); d.text((955,370),'health checks',font=F('b',30),fill=(255,255,255))
d.rounded_rectangle([930,480,1330,670],radius=24,fill=PANEL,outline=AMB,width=6); d.text((955,500),'ECR',font=F('x',64),fill=AMB); d.text((955,590),'push + pull images',font=F('b',30),fill=(255,255,255))
im.convert('RGB').save('/home/claude/academy/lesson201/thumb.jpg',quality=92); print('ok')
