cd /home/claude/academy && for s in hook plan rotate revoke vault store ci mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson226 scene {} > lesson226/build_{}.log 2>&1'
python3 common/pipe.py lesson226 av > lesson226/av.log 2>&1
echo done > lesson226/ALLDONE
