cd /home/claude/academy && for s in hook plan idem idemfix tomcat tomcatrun tomcatchg diag1 diag2 toolkit mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson222 scene {} > lesson222/build_{}.log 2>&1'
python3 common/pipe.py lesson222 av > lesson222/av.log 2>&1
echo done > lesson222/ALLDONE
