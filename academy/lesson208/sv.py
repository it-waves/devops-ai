import sys,glob
from PIL import Image
name,suf=sys.argv[1],sys.argv[2]
f=[x for x in glob.glob('/tmp/claude-tool-results/*/*%s*.png'%suf)][0]
im=Image.open(f).convert('RGB')
if im.size[0]!=1568: im=im.resize((1568,round(im.size[1]*1568/im.size[0])),Image.LANCZOS)
bg=Image.new('RGB',(1568,778),(255,255,255)); bg.paste(im,(0,0))
bg.save('/home/claude/academy/lesson208/caps/%s.png'%name); print(name,im.size)
