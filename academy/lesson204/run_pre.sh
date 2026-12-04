python3 -c "
import re,collections,sys
b=open('/home/claude/academy/lesson204/body.py').read(); d=[k for k,v in collections.Counter(re.findall(r\"c\\('(\\w+)'\",b)).items() if v>1]
print('DUPLICATE CUE IDS:',d) if d else None; sys.exit(1 if d else 0)" || exit 1
cd /home/claude/academy && cat lesson204/head.py lesson204/body.py lesson204/scenes.py > lesson204/video.py && python3 -c "
import sys;sys.argv=['x','/home/claude/academy/lesson204'];sys.path.insert(0,'/home/claude/academy/common');sys.path.insert(0,'/home/claude/academy/lesson204')
import video as V;print(len(V.SCENES),'scenes ok');print(sum(len(c[1].split()) for s,cs in V.SCENES for c in cs),'words')"
