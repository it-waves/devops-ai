cd /home/claude/academy && for s in hook plan concepts inventory ssh adhoc modules facts cmdshell mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson219 scene {} > lesson219/build_{}.log 2>&1'
python3 common/pipe.py lesson219 av > lesson219/av.log 2>&1
echo done > lesson219/ALLDONE
