cd /home/claude/academy && for s in hook plan declarative providers resources first graph awsdemo vars fmtval clean mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson214 scene {} > lesson214/build_{}.log 2>&1'
python3 common/pipe.py lesson214 av > lesson214/av.log 2>&1
echo done > lesson214/ALLDONE
