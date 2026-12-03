import sys; sys.path.insert(0,'/home/claude/osi'); sys.path.insert(0,'/home/claude/academy/common')
import theme
from engine import *
GRN=(120,230,162); AMB=(245,189,66); VIO_=(176,140,255)
from PIL import Image, ImageDraw
im=theme.backdrop().resize((1370,720)).convert('RGBA'); d=ImageDraw.Draw(im)
d.rounded_rectangle([50,40,840,100],radius=14,fill=ACC); d.text((72,50),'CLOUD FUNDAMENTALS  ·  LESSON 196',font=F('b',30),fill=(8,24,26))
d.text((50,135),'CLOUD',font=F('x',120),fill=(255,255,255)); d.text((50,285),'COMPUTING',font=F('x',96),fill=GRN)
d.rounded_rectangle([50,440,330,540],radius=26,fill=PANEL,outline=VIO_,width=7); d.text((84,466),'IaaS',font=F('x',50),fill=VIO_)
d.rounded_rectangle([352,440,632,540],radius=26,fill=PANEL,outline=AMB,width=7); d.text((388,466),'PaaS',font=F('x',50),fill=AMB)
d.rounded_rectangle([654,440,934,540],radius=26,fill=PANEL,outline=GRN,width=7); d.text((690,466),'S3·EC2',font=F('x',50),fill=GRN)
d.rounded_rectangle([50,590,934,670],radius=18,fill=PANEL,outline=ACC,width=5); d.text((78,606),'Models. Regions. Core services.',font=F('b',44),fill=ACC)
cap=Image.open('/home/claude/academy/lesson196/caps/c01_regions.png').convert('RGB').crop((1145,100,1448,690)); cap=cap.resize((int(cap.width*1.0),int(cap.height*1.0)))
x0,y0=1010,60; d.rounded_rectangle([x0-8,y0-8,x0+cap.width+8,y0+cap.height+8],radius=16,fill=(255,255,255),outline=ACC,width=5); im.paste(cap.convert('RGBA'),(x0,y0))
im.convert('RGB').save('/home/claude/academy/lesson196/thumb.jpg',quality=92); print('ok')
