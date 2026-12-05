cd /home/claude/academy && for s in hook plan scenario getlab runsetup fix1 fix2 fix3 fix4 fix5 console evidence clean status mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson218 scene {} > lesson218/build_{}.log 2>&1'
python3 common/pipe.py lesson218 av > lesson218/av.log 2>&1
echo done > lesson218/ALLDONE
