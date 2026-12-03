import sys; sys.path.insert(0,'/home/claude/osi'); sys.path.insert(0,'/home/claude/academy/common')
import theme
from engine import *
GRN=(120,230,162); AMB=(245,189,66); VIO_=(176,140,255)
from PIL import Image, ImageDraw
im=theme.backdrop().resize((1370,720)).convert('RGBA'); d=ImageDraw.Draw(im)
d.rounded_rectangle([50,40,840,100],radius=14,fill=ACC); d.text((72,50),'CLOUD FUNDAMENTALS  ·  LESSON 197',font=F('b',30),fill=(8,24,26))
d.text((50,135),'IAM + VPC',font=F('x',130),fill=(255,255,255)); d.text((50,295),'EXPLAINED',font=F('x',96),fill=GRN)
d.rounded_rectangle([50,440,480,540],radius=26,fill=PANEL,outline=VIO_,width=7); d.text((78,466),'WHO MAY DO WHAT',font=F('x',32),fill=VIO_)
d.rounded_rectangle([504,440,934,540],radius=26,fill=PANEL,outline=AMB,width=7); d.text((532,466),'WHO CAN REACH WHAT',font=F('x',29),fill=AMB)
d.rounded_rectangle([50,590,934,670],radius=18,fill=PANEL,outline=ACC,width=5); d.text((78,606),'Users. Policies. Subnets. Firewalls.',font=F('b',44),fill=ACC)
def paste(path,box,scale,x0,y0):
    cap=Image.open(path).convert('RGB').crop(box); cap=cap.resize((int(cap.width*scale),int(cap.height*scale)),Image.LANCZOS)
    d.rounded_rectangle([x0-8,y0-8,x0+cap.width+8,y0+cap.height+8],radius=14,fill=(255,255,255),outline=ACC,width=5); im.paste(cap.convert('RGBA'),(x0,y0)); return y0+cap.height+8
C='/home/claude/academy/lesson197/caps/'
y=paste(C+'c02_policy_json.png',(293,372,720,690),0.74,1010,60)
y=paste(C+'c08_sim.png',(660,205,1442,390),0.41,1010,y+24)
paste(C+'v03_map.png',(636,320,1400,665),0.42,1010,y+24)
im.convert('RGB').save('/home/claude/academy/lesson197/thumb.jpg',quality=92); print('ok')
