cd /home/claude/academy && for s in hook plan domain iam decide policy user sim roles vpc vlive routes layers sg mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson197 scene {} > lesson197/build_{}.log 2>&1'
python3 common/pipe.py lesson197 av > lesson197/av.log 2>&1
echo done > lesson197/ALLDONE
