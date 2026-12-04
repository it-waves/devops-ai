cd /home/claude/academy && for s in hook plan vmmodel vmlive disks disklive storage stordemo contdemo appsvc appdemo backup backupdemo cleanup cleandemo mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson205 scene {} > lesson205/build_{}.log 2>&1'
python3 common/pipe.py lesson205 av > lesson205/av.log 2>&1
echo done > lesson205/ALLDONE
