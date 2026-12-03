cd /home/claude/academy && for s in hook plan cost calc free tags budgets clean choose lab mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson198 scene {} > lesson198/build_{}.log 2>&1'
python3 common/pipe.py lesson198 av > lesson198/av.log 2>&1
echo done > lesson198/ALLDONE
