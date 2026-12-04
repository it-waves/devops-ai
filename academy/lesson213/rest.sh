cd /home/claude/academy && for s in hook plan scenario getlab runsetup fix1 fix2 fix3 fix4 fix5 rerun evidence clean status mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson213 scene {} > lesson213/build_{}.log 2>&1'
python3 common/pipe.py lesson213 av > lesson213/av.log 2>&1
echo done > lesson213/ALLDONE
