cd /home/claude/academy && for s in hook plan cert renew config apply leak recover mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson227 scene {} > lesson227/build_{}.log 2>&1'
python3 common/pipe.py lesson227 av > lesson227/av.log 2>&1
echo done > lesson227/ALLDONE
