cd /home/claude/academy && for s in hook plan iam polbuild rolecon rolelive wid sec ssmlive billed cleanup cleanlive mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson211 scene {} > lesson211/build_{}.log 2>&1'
python3 common/pipe.py lesson211 av > lesson211/av.log 2>&1
echo done > lesson211/ALLDONE
