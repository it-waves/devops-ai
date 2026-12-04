cd /home/claude/academy && for s in hook plan method symptoms dnsdemo vpclive fwlive tlsdemo exposure s3live look cleanup cleanlive mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson212 scene {} > lesson212/build_{}.log 2>&1'
python3 common/pipe.py lesson212 av > lesson212/av.log 2>&1
echo done > lesson212/ALLDONE
