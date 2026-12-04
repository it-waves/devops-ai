cd /home/claude/academy && for s in hook plan method setup setuplive ident identlive net netlive compute computelive deploy deploylive watch watchlive lab evidence cleanup cleanlive mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson208 scene {} > lesson208/build_{}.log 2>&1'
python3 common/pipe.py lesson208 av > lesson208/av.log 2>&1
echo done > lesson208/ALLDONE
