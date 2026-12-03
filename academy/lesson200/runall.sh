cd /home/claude/academy && for s in hook plan ec2 wizard life ebs volumes s3 s3live backup bkplan mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson200 scene {} > lesson200/build_{}.log 2>&1'
python3 common/pipe.py lesson200 av > lesson200/av.log 2>&1
echo done > lesson200/ALLDONE
