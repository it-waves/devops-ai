cd /home/claude/academy && for s in hook plan alb elb dns route53 tls acm ecr ecrlive mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson201 scene {} > lesson201/build_{}.log 2>&1'
python3 common/pipe.py lesson201 av > lesson201/av.log 2>&1
echo done > lesson201/ALLDONE
