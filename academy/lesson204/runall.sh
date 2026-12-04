cd /home/claude/academy && for s in hook plan hier sublive rbac rbaclive budget budgetlive vnet vnetlive nsg nsglive nsgrule cleanup mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson204 scene {} > lesson204/build_{}.log 2>&1'
python3 common/pipe.py lesson204 av > lesson204/av.log 2>&1
echo done > lesson204/ALLDONE
