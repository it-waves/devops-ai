cd /home/claude/academy && for s in hook plan whymodules module modrun sources whyremote backend console locking mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson216 scene {} > lesson216/build_{}.log 2>&1'
python3 common/pipe.py lesson216 av > lesson216/av.log 2>&1
echo done > lesson216/ALLDONE
