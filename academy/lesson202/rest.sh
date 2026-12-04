cd /home/claude/academy && for s in hook plan cw cwlive trail traillive secrets secretlive kms kmslive iac cfnlive mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson202 scene {} > lesson202/build_{}.log 2>&1'
python3 common/pipe.py lesson202 av > lesson202/av.log 2>&1
echo done > lesson202/ALLDONE
