cd /home/claude/academy && for s in hook plan config inject visible files identity scoped mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson225 scene {} > lesson225/build_{}.log 2>&1'
python3 common/pipe.py lesson225 av > lesson225/av.log 2>&1
echo done > lesson225/ALLDONE
