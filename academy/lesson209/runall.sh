cd /home/claude/academy && for s in hook plan bound vnet vnetlive route routelive nsg nsglive nat natlive cleanup cleanlive mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson209 scene {} > lesson209/build_{}.log 2>&1'
python3 common/pipe.py lesson209 av > lesson209/av.log 2>&1
echo done > lesson209/ALLDONE
