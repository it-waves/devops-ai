import sys; sys.path.insert(0,'/home/claude/osi'); sys.path.insert(0,'/home/claude/academy/common')
import theme
from engine import *
GRN=(120,230,162); AMB=(245,189,66); VIO_=(176,140,255)
from PIL import Image, ImageDraw
im=theme.backdrop().resize((1370,720)).convert('RGBA'); d=ImageDraw.Draw(im)
d.rounded_rectangle([50,40,840,100],radius=14,fill=ACC); d.text((72,50),'CLOUD FUNDAMENTALS  ·  LESSON 198',font=F('b',30),fill=(8,24,26))
d.text((50,135),'CLOUD COST',font=F('x',120),fill=(255,255,255)); d.text((50,285),'TAGS + BUDGETS',font=F('x',80),fill=GRN)
d.rounded_rectangle([50,420,480,520],radius=26,fill=PANEL,outline=VIO_,width=7); d.text((78,446),'PRICE IT FIRST',font=F('x',32),fill=VIO_)
d.rounded_rectangle([504,420,934,520],radius=26,fill=PANEL,outline=AMB,width=7); d.text((532,446),'CLEAN UP AFTER',font=F('x',32),fill=AMB)
d.rounded_rectangle([50,570,934,670],radius=18,fill=PANEL,outline=ACC,width=5); d.text((78,596),'+ MASTERY LAB, 5 of 5',font=F('b',46),fill=ACC)
def paste(path,box,scale,x0,y0):
    cap=Image.open(path).convert('RGB').crop(box); cap=cap.resize((int(cap.width*scale),int(cap.height*scale)),Image.LANCZOS)
    d.rounded_rectangle([x0-8,y0-8,x0+cap.width+8,y0+cap.height+8],radius=14,fill=(255,255,255),outline=ACC,width=5); im.paste(cap.convert('RGBA'),(x0,y0)); return y0+cap.height+8
d.rounded_rectangle([990,60,1330,250],radius=24,fill=(255,255,255),outline=ACC,width=6); d.text((1015,78),'1 server',font=F('b',34),fill=(30,40,50)); d.text((1015,125),'$1.53',font=F('x',84),fill=(20,110,70)); d.text((1015,212),'per month',font=F('b',28),fill=(60,70,80))
d.rounded_rectangle([990,285,1330,445],radius=24,fill=PANEL,outline=VIO_,width=6); d.text((1015,305),'TAG',font=F('b',30),fill=VIO_); d.text((1015,350),'Owner = sam',font=F('x',44),fill=(255,255,255))
d.rounded_rectangle([990,480,1330,670],radius=24,fill=PANEL,outline=AMB,width=6); d.text((1015,500),'BUDGET',font=F('b',30),fill=AMB); d.text((1015,545),'$5 alert',font=F('x',60),fill=(255,255,255)); d.text((1015,620),'before the bill',font=F('b',28),fill=GRN)
im.convert('RGB').save('/home/claude/academy/lesson198/thumb.jpg',quality=92); print('ok')
