cd /home/claude/academy && for s in hook plan secure dash net subnets wizard sg mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson199 scene {} > lesson199/build_{}.log 2>&1'
python3 common/pipe.py lesson199 av > lesson199/av.log 2>&1
echo done > lesson199/ALLDONE
