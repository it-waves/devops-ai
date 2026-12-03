import sys; sys.path.insert(0,'/home/claude/osi'); sys.path.insert(0,'/home/claude/academy/common')
import theme
from engine import *
GRN=(120,230,162); AMB=(245,189,66); VIO_=(176,140,255)
from PIL import Image, ImageDraw
im=theme.backdrop().resize((1370,720)).convert('RGBA'); d=ImageDraw.Draw(im)
d.rounded_rectangle([50,40,900,100],radius=14,fill=ACC); d.text((72,50),'AWS ENGINEERING  ·  LESSON 199',font=F('b',30),fill=(8,24,26))
d.text((50,135),'SECURE AWS',font=F('x',120),fill=(255,255,255)); d.text((50,285),'MFA + VPC DESIGN',font=F('x',80),fill=GRN)
d.rounded_rectangle([50,420,480,520],radius=26,fill=PANEL,outline=VIO_,width=7); d.text((78,446),'ROOT LOCKED',font=F('x',32),fill=VIO_)
d.rounded_rectangle([504,420,934,520],radius=26,fill=PANEL,outline=AMB,width=7); d.text((532,446),'PRIVATE SUBNETS',font=F('x',30),fill=AMB)
d.rounded_rectangle([50,570,934,670],radius=18,fill=PANEL,outline=ACC,width=5); d.text((78,596),'+ WATCH THE NAT BILL',font=F('b',46),fill=ACC)
d.rounded_rectangle([990,60,1330,250],radius=24,fill=PANEL,outline=GRN,width=6); d.text((1015,78),'ROOT USER',font=F('b',32),fill=GRN); d.text((1015,125),'MFA ON',font=F('x',64),fill=(255,255,255)); d.text((1015,200),'never daily use',font=F('b',28),fill=GRN)
d.rounded_rectangle([990,285,1330,445],radius=24,fill=PANEL,outline=VIO_,width=6); d.text((1015,305),'PUBLIC',font=F('b',30),fill=VIO_); d.text((1015,350),'load balancer',font=F('x',44),fill=(255,255,255))
d.rounded_rectangle([990,480,1330,670],radius=24,fill=PANEL,outline=AMB,width=6); d.text((1015,500),'PRIVATE',font=F('b',30),fill=AMB); d.text((1015,545),'app + DB',font=F('x',60),fill=(255,255,255)); d.text((1015,620),'no route from internet',font=F('b',24),fill=GRN)
im.convert('RGB').save('/home/claude/academy/lesson199/thumb.jpg',quality=92); print('ok')
