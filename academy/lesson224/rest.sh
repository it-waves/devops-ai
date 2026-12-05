cd /home/claude/academy && for s in hook plan kinds test leak history paths scan after mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson224 scene {} > lesson224/build_{}.log 2>&1'
python3 common/pipe.py lesson224 av > lesson224/av.log 2>&1
echo done > lesson224/ALLDONE
