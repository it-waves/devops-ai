cd /home/claude/academy && for s in hook plan envs workspaces secrets drift import console ci mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson217 scene {} > lesson217/build_{}.log 2>&1'
python3 common/pipe.py lesson217 av > lesson217/av.log 2>&1
echo done > lesson217/ALLDONE
