cd /home/claude/academy && for s in hook plan method iam iamlive net netlive compute computelive deploy deploylive watch watchlive lab evidence mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson203 scene {} > lesson203/build_{}.log 2>&1'
python3 common/pipe.py lesson203 av > lesson203/av.log 2>&1
echo done > lesson203/ALLDONE
