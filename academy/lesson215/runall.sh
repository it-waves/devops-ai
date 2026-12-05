cd /home/claude/academy && for s in hook plan workflow init apply state changes drift destroy mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson215 scene {} > lesson215/build_{}.log 2>&1'
python3 common/pipe.py lesson215 av > lesson215/av.log 2>&1
echo done > lesson215/ALLDONE
