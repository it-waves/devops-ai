cd /home/claude/academy && for s in hook plan roles rolerun collections colldemo become vault1 vault2 mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson221 scene {} > lesson221/build_{}.log 2>&1'
python3 common/pipe.py lesson221 av > lesson221/av.log 2>&1
echo done > lesson221/ALLDONE
