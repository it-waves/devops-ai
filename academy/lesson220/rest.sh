cd /home/claude/academy && for s in hook plan anatomy variables templates run1 run2 handlers safe mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson220 scene {} > lesson220/build_{}.log 2>&1'
python3 common/pipe.py lesson220 av > lesson220/av.log 2>&1
echo done > lesson220/ALLDONE
