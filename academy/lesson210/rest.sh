cd /home/claude/academy && for s in hook plan ing albtypes alblive tls tlsdemo acm priv vpclive eplive rtlive cleanup cleanlive mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson210 scene {} > lesson210/build_{}.log 2>&1'
python3 common/pipe.py lesson210 av > lesson210/av.log 2>&1
echo done > lesson210/ALLDONE
