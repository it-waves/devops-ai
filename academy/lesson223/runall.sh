cd /home/claude/academy && for s in hook plan labinfo start fix1 fix2 fix3 score evidence domain recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson223 scene {} > lesson223/build_{}.log 2>&1'
python3 common/pipe.py lesson223 av > lesson223/av.log 2>&1
echo done > lesson223/ALLDONE
