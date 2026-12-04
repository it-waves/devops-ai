cd /home/claude/academy && for s in hook plan ingress ingdemo dns domdemo tls gateway gwdemo acr acrdemo cleanup cleandemo mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson206 scene {} > lesson206/build_{}.log 2>&1'
python3 common/pipe.py lesson206 av > lesson206/av.log 2>&1
echo done > lesson206/ALLDONE
