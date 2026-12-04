import sys; sys.path.insert(0,'/home/claude/osi'); sys.path.insert(0,'/home/claude/academy/common')
import theme
from engine import *
GRN=(120,230,162); AMB=(245,189,66); VIO_=(176,140,255); RED=(255,110,110); BLU=(96,176,255)
from PIL import Image, ImageDraw
im=theme.backdrop().resize((1370,720)).convert('RGBA'); d=ImageDraw.Draw(im)
d.rounded_rectangle([50,40,900,100],radius=14,fill=BLU); d.text((72,50),'AZURE ENGINEERING  ·  LESSON 204',font=F('b',30),fill=(8,24,26))
d.text((50,150),'SECURE AZURE',font=F('x',90),fill=(255,255,255)); d.text((50,270),'ACCESS + NETWORK',font=F('x',76),fill=GRN)
d.rounded_rectangle([50,440,450,540],radius=26,fill=PANEL,outline=VIO_,width=7); d.text((78,466),'RBAC ROLES',font=F('x',44),fill=VIO_)
d.rounded_rectangle([474,440,874,540],radius=26,fill=PANEL,outline=AMB,width=7); d.text((502,466),'BUDGETS',font=F('x',46),fill=AMB)
d.rounded_rectangle([50,570,874,670],radius=18,fill=PANEL,outline=BLU,width=5); d.text((78,586),'+ VNETS AND NSG FIREWALL',font=F('b',44),fill=BLU)
d.rounded_rectangle([930,60,1330,250],radius=24,fill=PANEL,outline=GRN,width=6); d.text((955,78),'WHO CAN DO WHAT',font=F('b',30),fill=GRN); d.text((955,125),'RBAC',font=F('x',70),fill=(255,255,255)); d.text((955,205),'least privilege',font=F('b',28),fill=GRN)
d.rounded_rectangle([930,285,1330,445],radius=24,fill=PANEL,outline=VIO_,width=6); d.text((955,305),'SUBNETS',font=F('x',44),fill=VIO_); d.text((955,370),'private network',font=F('b',32),fill=(255,255,255))
d.rounded_rectangle([930,480,1330,670],radius=24,fill=PANEL,outline=RED,width=6); d.text((955,500),'NSG',font=F('x',80),fill=RED); d.text((955,605),'deny all inbound',font=F('b',30),fill=(255,255,255))
im.convert('RGB').save('/home/claude/academy/lesson204/thumb.jpg',quality=92); print('ok')
