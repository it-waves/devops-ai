cd /home/claude/academy && for s in hook plan labinfo start fix1 fix2 fix3 score evidence domain recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson228 scene {} > lesson228/build_{}.log 2>&1'
python3 common/pipe.py lesson228 av > lesson228/av.log 2>&1
echo done > lesson228/ALLDONE
